# Cold review — `cclimitwatch`, the watcher that wakes the sessions a usage limit stopped (`160/2010`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2010-rule-4-cold-pass-queued-cclimitwatch.md`
**Status:** ACT 1 WRITTEN, 2026-12-20 — the cold reviewer's verdict is below the divider (Not
ready to use: 1 MAJOR, 5 MODERATE, 4 minor, 3 notes). Act 2, the reconcile, has not run.

Briefed 2026-12-06 UTC by a headless Opus 5.5 brief-writer (transcript `e542d24d`), started by a
fleet health sweep (orchestrator session `5ceec9c9`), writing this brief only. Fable-gated: it
runs only in a drain the principal approves.

**Pass type:** code cold pass, per `docs/method/REVIEW.md` rule 4 (the queue pointer's words).
An instrument that acts unattended: it decides from one CLI call that the budget is back, then
runs a headless model call with `bypassPermissions` that messages live sessions and tells them
to resume and spend. Findings are recorded; rule 3 decides who rules on them.
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the
pass. A session that cannot run on it stops (rule 4).
**Approval:** owed to the principal before the pass runs; this brief does not supply it.
**Where it can run:** any checkout of this repo for the code, tests and man page. The live reads
below (the machine's real transcripts and session registry, the installed `claude` CLI's flags)
need the principal's laptop; a sandboxed or cloud lane marks them NOT RUN with that ground.
**Size of this pass:** medium: a 586-line Python instrument, 499 lines of tests (37 tests), a
271-line man page, and one-line rows in four docs. It is never thinned to fit a budget.
**Finding prefix:** `LW` (`LW1`, `LW2`, …).

## Spawn provenance

- **Authors of the work under review:** queue run `73f853c9` (`atelier-19`, Opus 5.5
  orchestrating an Opus 5.5 worker, principal-opened, 2026-11-30 UTC) built and landed it
  (`8a8b8082`) and queued this pass without taking it. A child repo's session built the
  prototype it was ported from; that session is barred too.
- **Who wrote this brief:** headless brief-writer `e542d24d` (Opus 5.5), started by the fleet
  health sweep's orchestrator `5ceec9c9`. Neither wrote any part of the subject. **Off-tier for
  review, disclosed: the brief-writer forms no finding and writes no severity**, ran no review,
  used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** `73f853c9`, its workers and everything it
  started or instructed; the prototype's authoring session; `e542d24d` (this brief's writer) and
  `5ceec9c9`, which started it, with every brief-writer that sweep started.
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
  queue pointer `160/2010` whole (its bar answers, questions and test evidence, moved into the
  held sibling, not repeated here); the intent record `210/670` whole (the principal's words
  quoted below come from it; the authors' account in it is held back); the landing commit read
  body-free with `coldsweep`; one earlier brief, for house form, and `docs/reviews/` by `grep`
  only, to check no brief covers this subject. Its harness also loaded user-level and repo
  instruction files, which hold private context this brief does not carry. Everything
  evaluative it formed is in the held sibling.

## The acceptance test

The principal's words that bear on this pass, verbatim, 2026-11-27, as the intent record quotes
them:

- Commissioning it: *"can you set some kind of timer/watcher or something outside of the claude
  session that can check if the claude sessions have paused because they ran out of budget in
  about 3% remaining, and tell all the claude sessions what happended and to resume their work
  as planned"* · *"But obviously the watcher cant be a claude session itself as they will all
  stop when we run out of budget"*.
- On how it runs: *"I DO NOT WANT YOU DOING THINGS LIKE THAT you need a better way - for
  example you could use native sleep/wait commands in python, zsh, bash or whatever rather than
  messing up my macOS environment by installing geenric scripts as startup/login items"* · and
  *"So I specified I wanted time based and you did event based"*.

Judge the work against those words and against what it claims of itself (below): that it wakes
only sessions a usage limit stopped, only once the budget is really back, only once per stop,
never an exited session, and that it installs nothing that starts by itself.

## What the work is

One commit on `main`, read body-free:

| Commit | Subject | In scope |
|---|---|---|
| `8a8b8082` | `cclimitwatch: add a watcher that wakes the sessions a usage limit stopped` | `instruments/cclimitwatch`, `instruments/test_cclimitwatch.py`, `instruments/man/cclimitwatch.1`, its rows in `instruments/README.md` and `docs/method/TOOLBOX.md`, the count in `docs/build/REPO-STANDARD.md`, its `CHANGELOG.md` entry |

First confirm the tree holds the delta, then read it body-free:

```
git merge-base --is-ancestor 8a8b8082 HEAD || echo MISSING
python3 tools/coldsweep.py --root . --commit 8a8b8082
```

Plain `git show` is barred: it prints the message body (the author's account) before the diff,
and reading is atomic (rule 1). `coldsweep` leaves the board store out by default; do not name
the queue pointer or the intent record with `--path`. Judge the files as they stand at your
HEAD, not only the diff: when briefed (at `b2736be1`), the instrument, its tests and its man
page had no commit after `8a8b8082`; `instruments/README.md` and `CHANGELOG.md` had later
commits by other work (the CHANGELOG entry's date now reads 2026-11-30).

**What it was built against.** Claude Code's on-disk formats, read not owned: the transcript
JSONL under `<config>/projects/*/` (its `isApiErrorMessage` and `error` fields), the session
registry `<config>/sessions/<pid>.json` (`sessionId`, `name`, `pid`), and the CLI's `-p`,
`--tools`, `--strict-mcp-config`, `--no-session-persistence` and `--permission-mode` flags; the
`ListAgents` and `SendMessage` tools; atelier's id hook line (`tools/idhook.py`); and
`ccfleet resume`, which it says it leaves alone. Read each where the subject leans on it.

## The claims the work makes

Extracted from the code, man page and CHANGELOG entry, not evaluated. They are the authors'
claims to test, not settled scope. Name your own load-bearing assumptions first (lens 1).

- **Detection.** A stopped session is a top-level transcript, written in the last
  `--since-days` (default 3), whose last user or assistant entry is an assistant API-error entry
  with `error == "rate_limit"`; nothing else is. Subagent logs are not read.
- **Nothing spent when idle.** With no unwoken stop, no `claude` call is made.
- **The probe fails closed.** The budget is back only when the probe exits 0, its last non-blank
  stdout line is `OK`, and no limit wording (`LIMIT_WORDS`) appears in either stream; anything
  else is "wait". The probe has no tools, no MCP and keeps no transcript.
- **The relay's boundary is its tool list.** It runs with `--tools
  ListAgents,SendMessage,ToolSearch`, `--strict-mcp-config` and `bypassPermissions`, and can do
  nothing else.
- **Nothing read from a transcript steers the relay.** A name reaches the prompt only if it
  matches `NAME_OK`; a stop time only if it matches `STAMP_OK`.
- **Once per stop.** A stop recorded `SENT`, `NOT LISTED`, `NOT LIVE` or `NO NAME` is never
  messaged again; a relay with no verdict for a name is retried at most 3 times, then given up.
  A new stop of the same session is woken again. The man page concedes a relay that delivered
  but reported nothing readable can deliver twice.
- **An exited session is never messaged.** A registry record whose pid has ended marks the stop
  not live; a stop the registry does not know is left to the relay's `ListAgents`.
- **Installs nothing.** No launchd, login, background, cron or systemd item; one foreground
  process, time based, ended by Ctrl-C or a stop file newer than the watcher; one checker per
  state directory (an `flock`); `status` calls and writes nothing.
- **Docs.** The `--help` digest is a subset of the man page; the README, TOOLBOX and
  REPO-STANDARD rows and count are right.

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and
real behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is
in scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** `ccfleet resume` beyond the claim that this tool leaves it alone; the
end-of-session guard against startup items, which is a separate open part of `210/670` and not
built; `tools/idhook.py` beyond the line format this tool reads.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else.
   Among the places to look: that `rate_limit` on a transcript's last entry means the weekly or
   session usage limit and only that; that one CLI exit and one reply line can tell "budget
   back" from "refused" when the refusal's real output has never been seen; that a `--tools`
   list is a boundary under `bypassPermissions` when `ToolSearch` is on it; that the registry
   decides liveness for real stops on this machine; that "once per stop" holds across a crash or
   a kill at any point in a check; that a process the man page starts with `nohup … &` is
   outside the principal's rule on background items.
2. **Correctness & quality.** Drive `check_once` and `watch` on crafted configs (a real-shaped
   transcript copied into your scratchpad, a registry record with a live and a dead pid, a name
   with a near-miss suffix, a probe that prints a hook line before `OK`, a probe that exits 0
   with an empty reply, a relay that prints verdicts for some names only) with a stub `claude`
   of your own, never the real one. Kill a check between the relay's return and the state write
   and see what the next check does. Check `relay_verdict` against what a real Haiku relay is
   likely to print. Check the man page against the code line by line (exit codes, the files
   list, "status writes nothing").
3. **Completeness / harvest.** Every other text that describes this tool (V3, V4, V5): the
   README row and requirements paragraph, TOOLBOX, REPO-STANDARD's count, the CHANGELOG entry,
   `install` (does it pick the tool and page up). Prior art it should match or reuse: `ccfleet`'s
   reset handling and `resume`, `cclive`'s and `ccclose`'s reading of the same transcripts and
   registry (board `490/030` names one module that reads session transcripts as owed), and
   whether two readers of one format can now disagree on what a session is.
4. **Security & privacy**, mandatory. This repo is public. At design altitude: an unattended
   process that spends budget and tells sessions to proceed, with `bypassPermissions`; what a
   woken session then does with no one watching; what the log, `last.json` and `status` print
   (paths, session names, working directories) and where that can travel. At code altitude:
   prompt injection into the relay through any field read from a transcript, the registry or
   `message.txt`; whether `ToolSearch` can load any tool beyond the two named; the state
   directory's permissions; `--claude` and `$CCLIMITWATCH_CLAUDE` as an executable path; check
   against OWASP ASVS (V5 validation, V12 files) and the OWASP Top 10 for LLM applications
   (prompt injection, excessive agency) rather than memory. `/security-review` reads the
   session's pending diff, not a landed commit: discharge it in one line with grounds and do this
   lens by hand. Never run it with this brief dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran these once, 2026-12-06 03:07–03:14 UTC at
`b2736be1`, with Python 3.14.6, load average about 9 on 12 cores. Check `uptime` first: other
sessions run on this machine.

```
cd instruments && python3 -m unittest test_cclimitwatch
cd tools && python3 -m unittest test_allowmarker test_report test_templates test_floor test_indexscan
python3 tools/indexscan.py
python3 tools/linkscan.py
```

Observed: `test_cclimitwatch` ran 37 in 13.7 s, OK. The five `tools` modules ran 619 in 331 s,
OK. `indexscan` and `linkscan` each exited 0.

**Live reads**, read-only, on the principal's laptop:

- `claude --version` and `claude --help`, for the four flags the probe and relay pass. The
  brief-writer saw `2.1.332` and all four flags listed.
- `cclimitwatch status --since-days 30 --json --state-dir <a path in your scratchpad that does
  not exist>`: it reads the real transcripts and registry. The brief-writer ran it at 03:13 UTC
  and the scratch state directory was not created afterwards. Its counts are in the held
  sibling. Its output names sessions and working directories: cite counts and roles only.
- A sample of real `rate_limit` entries' shape (fields only, never message text), and of
  `<config>/sessions/*.json` (fields only).

**NOT RUN, and stay not run in the pass:** `once` or `watch` against the real config with the
real `claude` (it can relay, so it can message live sessions); any `SendMessage`; a real probe
(a `claude -p` call that spends budget; the principal's call, not the reviewer's). The probe's
output while the budget is really spent cannot be produced on demand; an impossibility claim
states its grounds. Judge those from the code, the stubs and any captured real output the
reviewer can find without writing anything.

## House rules for this run

- **Live systems:** read-only. No watcher, probe, relay or session started against the real
  config, no message sent, no edit to the real config, transcripts, registry or a held sibling;
  a check that needs a write is marked NOT RUN, with why. Copies go to your scratchpad and are
  deleted when the pass ends. No push beyond the orchestrator's own landing of the records, no
  write to GitHub.
- **Never print a secret** or any personal data. Transcripts carry private work: never quote
  their text; cite counts, field names and roles.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file and
  your review log. Other sessions and passes are live on this machine: touch nothing outside
  your worktree and scratchpad.
- One heavy process at a time, foreground, with a long timeout.
- This pass is pending while you run it: anything you write to a pointer or a commit subject
  before act 2 names the held sibling by count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at about 100 columns; NZ English. This
  repo is PUBLIC: quote no secret, email address, home path, private repo name or estate fact.
- Review deep, not fast: a finding needs a probe or a re-derived figure behind it, and says
  whether it is *reproduced* (an issue) or a *risk* (`REVIEW.md` § *When a finding is fixed
  before use*).

**Reviewer's start-up reading:** skip the session-log step of the repo's read order, whatever
your spawn prompt says; the log is on rule 2's barred list. If you met any of it anyway,
disclose what. Do not run `ccopen` at start-up: it prints session-file names.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material is held outside the repo under the rule-1 split and released only after the reviewer's act-1 findings are committed -->

Rule 2 bars until act 2: `docs/ROADMAP-DONE.md`, `docs/SESSIONS.md`, `docs/sessions/`, every
prior verdict in `docs/reviews/`, every item under `docs/roadmap/160-doctrine-review-owed/`
beyond its title (the queue pointer carries the authors' bar answers and questions), the
landing commit's message body, and beyond its first line:

- `docs/roadmap/210-instruments-open-features/670-a-watcher-that-wakes-sessions-a-usage-limit-stopped.md`

(the intent record, carrying the authors' account; the principal's words that bear on this pass
are quoted above from it). The board index, `docs/ROADMAP.md`, lists items by title; read no
further in it than a title. Do not read the authoring sessions' transcripts.

**This brief's held sibling is not in the tree.** Its file name is
`2026-12-06-0314-cclimitwatch-cold.deferred.md`. Whoever orchestrates the pass holds it outside
the repo and every worktree and releases it to you only after your act 1 is committed; by count
it holds 5 questions, 6 facts of the authors' account, 1 measured fact and 5 observations of the
brief-writer's. Never look for it in git history, other checkouts, scratchpads or temporary
directories. Run by hand with no orchestrator, you open it yourself, as a deliberate second act,
after act 1 is committed, and disclose when.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/210-instruments-open-features/670-a-watcher-that-wakes-sessions-a-usage-limit-stopped.md \
  --also-exclude docs/ROADMAP.md \
  "cclimitwatch|rate_limit|limit-watch"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Act 1.** Reproduce the floor first: the re-run lines, then the live reads. Work the lenses
and your own assumptions. Append your verdict below a `---` divider in THIS file: provenance
repeated (how you were spawned, your tier and the model you find yourself running as, any
orchestrator with its spawn prompt, what you read, the UTC day, the HEAD you pinned), per-lens
answers, V1–V7 each answered or discharged with grounds, each load-bearing assumption damaged
or confirmed with its probe, findings with stable IDs (prefix `LW`), severities (MAJOR /
MODERATE / minor / note) and the *reproduced* / *risk* label, an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts and the MAJOR count first, a re-run ledger, a
live-behaviour ledger (each NOT RUN with its grounds), the method record `REVIEW.md` § *The
lifecycle* requires, and a follow-up checklist. Then STOP: act 1 is committed, unrevised,
**before** the sibling is opened. Edit no other file.

**Act 2.** Open the sibling and the barred records; screen the landing commit's body. Append
`### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions,
the authors' account and the brief-writer's observations, any finding formed at reconcile
marked as such with an `LW` id after your last, and the overall line restated, MAJOR count
first. Never revise act-1 text. Then the sibling is folded in below the reconcile, minus
anything private it names (it says what).

Record every finding and apply none; rule 3 decides who rules on each. Counsel per finding is
welcome, labelled as counsel and kept beneath it. Under the overall verdict, say plainly in
three lines, for a reader deciding whether to start the watcher: whether a refused probe can be
read as "budget back"; whether a session that should stay stopped can be woken, or one woken
more than once; and whether anything it does starts by itself or outlives the principal's
stop.

---

## Verdict — act 1 (cold reviewer, 2026-12-20 UTC)

### Provenance

- **Reviewer:** a fresh Fable session started for this pass alone. Tier: Fable, the
  principal-named review tier. The model I find myself running as: `claude-fable-5-2`.
- **Spawned by** headless orchestrator session `d364f5ab-dccf-41e3-a766-d500e74fb4e0` (Opus 5.5),
  itself started by drain session `ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3` (Opus 5.5). Both are
  off-tier for review, disclosed: they hold the context partition and commit the records. Neither
  formed a finding or wrote a severity; every finding and severity below is mine. The spawn
  prompt says neither wrote the brief or any part of the subject and neither was started or
  instructed by a barred session; I cannot check that from inside the pass and repeat it as told.
- **Barred set, as the orchestrator gave it:** queue run `73f853c9` with its workers and
  everything it started; the prototype's authoring session in a child repo; brief-writer
  `e542d24d`; sweep orchestrator `5ceec9c9` and every brief-writer it started. None started or
  instructed me, by the spawn prompt.
- **Approval:** the principal's weekly drain order of 2026-12-20, as the spawn prompt quotes it.
- **Spawn prompt:** quoted whole at the foot of this act, each absolute path replaced by a named
  placeholder (`<WORKTREE>`, `<REVIEW_LOG>`). It is process only: paths, the partition, tools,
  load, the deliverable's shape. It carries no question about the delta. No release message
  exists yet; act 2 records it.
- **Contact:** none from any author, the brief-writer or any other session during act 1.
- **Claim commit:** `c2440b4f` on `main`. **HEAD pinned and reviewed:** `c2440b4f` (the claim
  commit itself). **Worktree:** `<WORKTREE>`, the pass's own, read-only to me but for this file.
- **UTC day:** 2026-12-20, 12:32 to 13:06.
- **The partition held.** I did not look for or open the held sibling. I did not read
  `docs/sessions/`, `docs/SESSIONS.md`, `docs/ROADMAP-DONE.md`, any prior verdict, any item under
  `docs/roadmap/160-doctrine-review-owed/`, the intent record `210/670`, the landing commit's
  body, or any authoring transcript. I skipped the session-log step and did not run `ccopen`.
- **Exposure, disclosed.** (1) My harness loaded user-level and repo instruction files and a
  memory index before the brief; they hold private context and no account of this subject. (2)
  The brief's `coldsweep` line returned matched lines from board items under
  `docs/roadmap/490-*` and from `docs/method/census/2026-12-13-1155-repeated-code.md`, neither
  on the barred list. I then read that census file's lines 236 to 252: another session's
  evaluative lines on this subject (that the probe can test a different account from the one a
  drain spends; that `ccfleet meter` answers "is the budget back" for free but reads only the
  weekly lines; that the launch module is a single point of failure). I met them after my
  assumptions were written and after my own read of `ccfleet`'s `read_usage`. They bear on LW4
  and LW13 only. (3) Real transcripts and the registry were read by script for counts, field
  names and masked templates; I saw no message text.

### What I reviewed, and where it differs from the brief

The brief was written at `b2736be1` and says the instrument had no commit after `8a8b8082`. At
my HEAD it has two: `c39e3768` (2026-12-14, the launch moved into `instruments/claudecall.py`)
and `5fac0716` (2026-12-15, the log reads moved into `instruments/ccstore.py`). The instrument is
563 lines, not 586. The brief says to judge the files as they stand at HEAD, so I did, and I read
both modules whole because the subject now runs through them. Where a finding exists only
because of a later commit, it says so (LW3 in part, LW10).

Read whole: `instruments/cclimitwatch`, `instruments/test_cclimitwatch.py`,
`instruments/man/cclimitwatch.1`, `instruments/claudecall.py`, `instruments/ccstore.py`. Read in
part: `instruments/ccfleet` (lines 36-52, 780-795, 1722-1760, 2976-3008), `instruments/cclive`
(14-30, 566-610), `instruments/cclive.test.js` (630-650), `tools/idhook.py` (by `grep`, the line
format and its header's note on names), `tools/titlehook.py` (header), `instruments/install` (by
`grep`), the rows in `instruments/README.md`, `docs/method/TOOLBOX.md`,
`docs/build/REPO-STANDARD.md` and `CHANGELOG.md`, `skills/review/run.md` (295-312, 346-356),
`docs/method/CONCURRENCY.md` (200-222, 597-624, 690-712), `docs/method/AUTONOMY.md` (215-235),
and `docs/method/REVIEW.md` for the rules of this pass. The landing commit's diff I took from
the files at HEAD; `c39e3768`'s diff on the instrument I read with `coldsweep --commit`.

### Method

In this order. The running log of every command and what it returned is the review log, which
is appended to this file at the fold.

1. Read the brief and the review rules. Confirmed the delta is in the tree.
2. Read the instrument once, then wrote my own load-bearing assumptions (A1 to A11 below) to
   the review log **before** reading the tests, the man page or anything else (lens 1). The
   brief's own lens 1 lists places to look, and I had read it: A1, A3, A4, A6, A7 and A10
   overlap that list. A2, A5, A8, A9 and A11 are not on it.
3. Read the two modules, the man page and the tests.
4. Live reads, read-only, by script: the real transcripts, registry, captured headless logs and
   the installed CLI's help. Counts, field names, enum values and masked templates only.
5. Re-ran the brief's lines.
6. Built a scratch harness (a synthetic config, a stub `claude`, the instrument loaded by path)
   and drove `find_stopped`, `check_once`, `watch` and the real script through it (probes P1 to
   P31 in the log). Nothing real was called or messaged.
7. Lens 3 and the standing checklist: the tree sweep, the sibling tools, the doctrine the wake
   message meets, OWASP's lists fetched from the source.
8. Wrote this verdict. Ran the repo's gates over this file.

Left out, and why: every NOT RUN in the live-behaviour ledger; `ccfleet resume` and the
end-of-session guard (the brief's non-goals, which I judge fair: neither fences off a risk this
tool carries); the board store beyond titles; a line-by-line review of `claudecall.py` and
`ccstore.py` as works of their own (they have their own landing commits; I read them for what
the subject leans on).

### Overall

**Not ready to use** (the brief's older word for this is FAIL): **1 MAJOR**, 5 MODERATE, 4
minor, 3 notes. The verdict word judges the work as it stands at HEAD, not the review, and not
the build as it stood on the day it landed: the MAJOR comes from how sessions are named on this
machine now.

What is sound: detection, the idle path, the probe's reading of a refusal, the handling of a
registered session that has exited, and the absence of any installer. What is not: who the wake
reaches.

For a reader deciding whether to start the watcher:

1. **Can a refused probe be read as "budget back"?** Not on the evidence I could gather. It
   needs exit 0, a last line that is just OK, and no limit wording; 29 captured real refusals
   all read as refused. But "back" is judged for the probe's model only, so it can be read as
   back for a session whose own limit is still out (LW4).
2. **Can a session that should stay stopped be woken, or one woken more than once?** Yes to
   both, as risks: a different session that holds the same name can get the wake (LW2), and a
   session can be woken at every check (LW4) or again after a lost state write (LW8). The
   commoner failure runs the other way: most live sessions cannot be reached at all (LW1).
3. **Does anything start by itself or outlive the principal's stop?** Nothing starts by itself.
   A check in flight does outlive the stop: the relay can start after `stop` is written, and a
   watcher that is killed leaves its relay running (LW3, reproduced).

### Lens 1 — my load-bearing assumptions, each damaged or confirmed

| # | Assumption the work rests on | Result | Probe |
|---|---|---|---|
| A1 | A last entry of `rate_limit` means a usage-limit stop and only that | **Confirmed** on real data, one limit kind only: 30 of 30 real entries are `usage_limit_reached`, HTTP 429, `seven_day` | live2; the tool's own `status` found the same 4 open stops as my scan |
| A2 | One probe speaks for every stopped session | **Damaged** by construction; not seen in 30 days of real stops | P11; LW4 |
| A3 | A refused probe never looks like OK | **Confirmed** | P4; 29 captured real refusals, live11 and live12 |
| A4 | The tool list is the boundary under `bypassPermissions` | **Not testable here**; unevidenced in the tree | NOT RUN; LW5 |
| A5 | The name addresses exactly the stopped session | **Damaged**, on real data | live5, live6, live8, live10, live13, P1, P2, P3, P19; LW1, LW2 |
| A6 | The registry decides liveness | **Holds** for a dead pid; **damaged at the edge** for a reused pid | tests; P30; LW11 |
| A7 | The state file makes "once per stop" true | **Damaged** at the edges | P6, P6b, P8, P8b, P28; LW8 |
| A8 | The relay's printed verdict is the truth | **Unevidenced**; real `SENT` means "in the inbox, not yet read" | live14; LW8 |
| A9 | Every woken session should resume, and will do the right thing | **In tension** with the house's own reset rule | LW6 |
| A10 | Nothing starts it or leaves it running | **Confirmed** for starting; **damaged** for stopping | P7, P8; LW3 |
| A11 | A format change fails closed | **Half true**: the harness changed how sessions are named, the tool sends no wrong message for it, but it closes the stop as handled | live10; LW1 |

### Findings

Each is labelled *issue* (I showed the failure happening, in the tool, by command) or *risk*
(not shown end to end). Counsel is mine, labelled, and decides nothing; rule 3 says who rules.

**LW1 — MAJOR · risk, of the silent kind · The name the relay is given is not the address of
most live sessions, and the miss is recorded as handled.**
The man page says a session "is addressed by its messaging name", taken from the registry "or,
failing that," from the id hook's line. The code does something narrower: `registry()` drops any
registry name that fails `NAME_OK` (line 172), and `find_stopped` then falls back to the name
printed when the session opened (line 197), even though the registry does know the session and
its current name. Evidence, all read-only:

- The registry on the review machine held 16 live interactive sessions. 11 of their names fail
  `NAME_OK`: every one has spaces, 6 are longer than 64 characters. `nameSource` is `auto` for 4
  and `hook` for 7; the 5 that pass are all `derived`. Of those 5, one no longer matches the
  name its transcript opened with. So for 12 of 16 live sessions the open-time name is not the
  current one.
- `tools/idhook.py` line 12 says it itself: "A name can change later; this shows it at open."
  `tools/titlehook.py`, this repo's own hook (landed 2026-11-29), sets a session's title to
  "<messaging name> · <label>", and that title is what the registry then holds as `name`: all
  7 `hook` names have that form.
- 204 real `ListAgents` results from the last 30 days hold 1,282 peer rows. By the CLI version
  on the record, the share listed under a name with spaces was 22 of 724 up to 2.1.336, and
  167 of 266 from 2.1.345 on (81 of the 292 rows whose record carries no version). A further
  233 rows carry names of the title hook's form.
- The harness refuses the old name. Of 175 real `SendMessage` calls since 2026-12-10 addressed
  to a bare derived-form name, 9 came back `"success":false` with "no agent is named" that
  name, offering the full titled name and its ref instead. The tool result is not flagged as an
  error; only its JSON says so.
- In the tool (P2): a live, registered session whose registry name is a title is sent to the
  relay under its open-time name. When the relay answers `NOT LISTED`, the stop is recorded
  done, never retried, the next check says "every stop already woken", and `status` prints
  "woken: NOT LISTED".

What the real relay does when its NAME is refused, I could not run: it may report `NOT LISTED`,
print nothing readable (three tries, then `GAVE UP`), or improvise with the name the harness
offers. None of those is the tool's design. Rule broken: V1, and the commission ("tell all the
claude sessions"). It is a risk because no real relay ran; it is of the silent kind because
normal use shows "woken". Part of this is the harness moving under the tool after it landed
(22 of 724 rows on the older versions). But the title hook landed the day before the tool, and
the fallback and the "woken" wording were there from the start.
*Counsel:* when the registry knows the session, never fall back; either pass the registry's
current name safely (the relay could be given the session id or the ref to match on, not free
text) or record the stop as unreachable in words that say so, and keep it open.

**LW2 — MODERATE · risk · A name is not a session: a wake can reach a session that never
stopped.**
The relay is told to message "each NAME below that ListAgents lists". Nothing ties the name to
the stopped transcript's session id. Three ways in, each shown at the tool's edge:

- *Reuse.* Names have the form `<word>-<2 hex>`. Over 30 days of real transcripts, 82 names
  were shared by more than one session (176 of 598 named sessions); in the last 3 days, one
  pair among 42. P1: an exited stopped session with no registry record, and a live session that
  never stopped registered under the same name, gives one target with that name; the stub relay
  answers `SENT` and the exited session is recorded `SENT`. The message would have gone to the
  live one. The registry was in hand and showed a different session id held the name.
- *One name, two stops.* P19: two stopped sessions with one name put two blocks for that name in
  one prompt, and both are recorded `SENT`.
- *The first match anywhere.* `name_in_transcript` takes the first "Messaging name: X" in the
  raw first 400 kB. P3: after a placeholder line, a prompt that quotes another session's line
  yields that other name; with no hook line, a tool result quoting this repo's own test file
  yields `demo-3c`. On real data I found none: all 598 matched lines carried the transcript's
  own id.

The message tells its reader to resume and to "carry on with what does not need" the user's
answer, so a wrong recipient is not harmless. Rule: the claim "an exited session is never
messaged" holds only in the letter; "nothing read from a transcript steers the relay" does not
hold for which session is addressed. *Counsel:* refuse a name the registry shows under another
session id; anchor the transcript match to the hook's own record and the transcript's own id.

**LW3 — MODERATE · issue (reproduced) · A check in flight outlives the stop.**
The man page says of `stop`: "A running watcher sees it within seconds, finishes nothing new and
exits." The stop file is read only between checks and while sleeping (lines 422, 436).

- P7, the real script with a stub: the probe takes 6 s; `stop` is written at 2.2 s; the relay
  **starts** at 6.9 s and completes; the watcher exits at 8.9 s. With the real limits
  (`PROBE_TIMEOUT_S` 180, `RELAY_TIMEOUT_S` 600) a wake can go out up to about 13 minutes after
  the principal's stop.
- P8: `SIGTERM` to the watcher 2.5 s into a 5 s relay. The watcher dies at once; the relay child
  runs on and finishes; no state is written; `watch.pid` is left behind; `status` says "not
  running" and "not yet woken" while a relay was delivering. Since `c39e3768` the child is
  started in a new session (`claudecall.py` line 37), so by my reading, not run, a closed
  terminal no longer takes the relay down with the watcher either. Ctrl-C does end the relay
  (P8b).

Rule: V1 and V5 (the page against the code), and the principal's test that nothing outlives his
stop. *Counsel:* look for the stop file between the probe and the relay, and say in the page
what a stop does to a check already running; decide whether a relay should survive its parent.

**LW4 — MODERATE · risk · One Haiku probe speaks for every stop.**
"Budget back" is one successful call on `--model haiku`. A session stopped on a limit that
Haiku is not under is told the budget is back when its own is not. It then stops again with a
new timestamp, which the state reads as a new stop, so it is woken again at the next check,
without bound. P11: six checks, six probes, six relays, seven `rate_limit` entries. Each round
spends a probe and a relay and adds to the session's transcript. That more than one weekly
meter exists is in this repo's own code (`ccfleet` 2935, 2984-3008: several "Current week"
meters, of which "all models" is one). I did not see it happen: all 30 real stops were
`seven_day`. The stop entry itself carries what would settle it: `quotaLimits.rateLimitType`
and `quotaLimits.resetsAt` are on 30 of 30 real entries, and the tool reads neither.
Rule: the claim "only once the budget is really back". *Counsel:* read the stop's own limit
type and reset time; do not probe before it; bound the wakes per session per period.

**LW5 — MODERATE · risk · security · The relay's boundary is asserted, not shown, and its
grant is wider than its job.**
The code comment (lines 267-269) says the tool list is the boundary and the permission mode
"only lets those three run". Nothing in the tree shows it: the tests check the argument list a
stub received. I could not run it (NOT RUN below). Three things make the unproven claim matter:

- The relay runs with `bypassPermissions`. The CLI has `--allowedTools`, which would let the
  named tools run unprompted without lifting every other check. If `--tools` ever means less
  than the comment believes, in this CLI or a later one, or through `ToolSearch`, nothing else
  stands behind it.
- The probe and the relay load every user-level setting source: instructions, hooks, plugins,
  allow rules. `ccfleet` records the hazard (lines 780-790: user-level settings "widen whatever
  the config narrows", found 2026-11-23, a week before this tool landed) and passes
  `--setting-sources` on every launch for that reason. This tool passes none. Hooks configured
  for interactive sessions run inside each unattended call.
- OWASP's LLM06:2025 Excessive Agency names "excessive permissions" as a root cause and
  "Minimize extension permissions" and "Complete mediation" as the answers (fetched, not
  recalled).

Rule: V1; lens 4. A wider grant than intended is one of the kinds fixed before use where it is
demonstrated; here it is not demonstrated either way. *Counsel:* one supervised relay call
with a prompt that tries to load a tool outside the list would settle it; whatever it shows,
ask for the narrowest mode that lets three tools run and leave user settings out.

**LW6 — MODERATE · risk · design · The wake tells every session to resume; the house's own
rule says a reset renews no approval.**
The default message says the budget is back, "Resume the work you were doing, as planned", and
to carry on past questions for the user. `skills/review/run.md` says a drain is resumed "after
the reset, on the principal's word only" and that holding that word is the session's.
`CONCURRENCY.md` says "Message is awareness; artefact is authority" and that a relayed ruling
"is awareness, not authority". No text in the tree says how a session treats a wake from this
tool, or how it knows the message is from the tool: any peer can send the same words. The tool
cannot tell a weekly reset from a session limit, though the entry says which, and all 30 real
stops here were the weekly one, the very boundary the drain rule names. The message's own clause
("keep to every rule and hold you were working under") is the only reconciliation, and it rests
on each receiver reading it that way. The principal commissioned "resume their work as
planned", so this may be exactly what he wants; it is his to say, with the reset rule in front
of him. Rule: V5. *Counsel:* state in the message which limit ended and that it renews no
approval; give the receiving side one line of doctrine.

**LW7 — minor · issue (reproduced) · "Woken" is said of sessions that were not.**
`woken()` is true for any stop marked done. So `status` prints "woken: NOT LISTED", "woken: NOT
LIVE", "woken: NO NAME" and "woken: GAVE UP", and a check that messaged nobody reports "every
stop already woken" (P2, P9). Rule: V1. It is what makes LW1 silent.

**LW8 — minor · risk · "Once per stop" holds only while one late write lands, and delivery is
taken on the relay's word.**
The state is written once, at the end of a check (`finish`, lines 299-303). Anything that ends
the check after the relay and before that write loses the record: a failed write (P6), a failed
log line (P6b), a kill (P8), Ctrl-C (P8b). The next check relays again if the transcript has
not moved. Two state directories over one transcript store each relay the same stop (P28).
`relay_verdict` does not read several forms a relay may well print ("Sent x", "SENT x [ref]",
"SENT x (delivered)", "NOT_LISTED x": P5), which costs up to three deliveries and then `GAVE
UP`. And `SENT` is the model's word: the harness's own success text says the message is "in
that session's inbox, not yet read". A `NOT LISTED` printed by a relay that could not load
`ListAgents` closes the stop for good. The man page concedes one of these paths. What limits
the harm: a wake that lands moves the transcript on, so that session is no longer a stop.
*Counsel:* write the state before and after the relay; confirm a wake by the transcript moving.

**LW9 — minor · issue (reproduced) · Exit codes disagree with the man page.**
The page gives 2 as "Another watcher holds the state directory" and 64 as a usage error. Every
`argparse` error exits 2 (`watch --every abc`, an unknown command, `status --since-days x`, an
unknown flag). An unwritable state directory ends in a traceback and exit 1, which the page
gives as "The Claude Code CLI could not be found". Rule: V5.

**LW10 — minor · issue · The installs-nothing test no longer sees what the tool starts.**
`InstallsNothing` bans words such as `setsid` and `os.fork` in the script's own text. Since
`c39e3768` the script starts its children through `claudecall.py`, which passes
`start_new_session=True`: the thing the banned word names. The test reads one file and passes
(P8 shows the child outliving its parent). A word list over one file was always a weak proof
of "installs nothing"; the later move made it weaker. Rule: lens 2, a test that cannot fail on
the behaviour it names.

**LW11 — note · The two readers of the registry now disagree, and so can two watchers.**
`cclive`'s reader drops a record whose pid belongs to a process that began after the session
registered; this tool's `registry()` calls any live pid a live session (P30). The agreement test
in `cclive.test.js` pins session, pid and liveness on a fixture with no reused pid, and
`cclive`'s header still calls its reader a copy. On the day, all 16 real records were live and
matched their file names, so nothing turned on it. Also: a relay sees only the peers of its own
config directory (a `ListAgents` call from this pass, under a non-default one, listed none of
the 16), while transcripts can be shared between two.

**LW12 — note · privacy and hygiene.**
The state directory is made 0700 but only the leaf: a new parent of `--state-dir` is 0755, and
`log.txt`, `last.json`, `state.json` and `stop` are 0644 (P15). The log and `status` hold session
names, session ids and working directories; the man page's own example sends that to a file in
the home directory; a retry logs the last 300 characters of the relay's output. The relay
prompt, with every name and the wake text, is an argument on the process list. `message.txt`
with a blank line or its own "NAME:" line breaks the prompt's block shape (P20); anyone who can
write the state directory sets what every stopped session is told, which is no more than a
session can already do with `SendMessage`. `--claude` and `$CCLIMITWATCH_CLAUDE` name an
executable run as the user, checked only for being an executable file: the usual trust in the
operator's own environment.

**LW13 — note · docs and harvest.**
The commit is dated 2026-11-30 UTC; the CHANGELOG says so; the man page's header and
`instruments/README.md` line 80 say 2026-12-01. `REPO-STANDARD.md` says "eight of atelier's
eleven paged instruments"; there are twelve pages now, by a later landing, not this one. The
probe is made before exited and nameless stops are sorted out, so a check with nobody to message
still probes (P29). A stopped session whose last entry is an unanswered task notification is
not seen as stopped (P31; once in real data, for 58 minutes). The man page's "Not proven: what
the probe prints while the budget really is used up" can now be answered from the 29 captured
refusals. The budget question has two homes, this probe and `ccfleet`'s free meter read; the
census of 2026-12-13 already records that, and why the probe stays.

### Lens 2 — the brief's claims, one by one

| Claim | Result |
|---|---|
| Detection | Holds, with one gap. Tests pass; real data agrees (A1). P31: a stop followed by a task notification the harness has not answered is not a stop to this tool. Of 12 real notifications after a stop, 10 met a second refusal within a second; one sat as the last entry for 58 minutes, a stopped session the tool would not have seen (LW13). |
| Nothing spent when idle | Holds (lines 305-306; test passes). A check with only exited or nameless stops does probe (LW13). |
| The probe fails closed | Holds (P4, live11 and live12). Its reach is LW4. |
| The relay's boundary is its tool list | Not shown (LW5). |
| Nothing read from a transcript steers the relay | Holds for the prompt's text (`NAME_OK`, `STAMP_OK`; the working directory is logged, never sent). Does not hold for who is addressed (LW2). |
| Once per stop | Holds on the tested path; not at the edges (LW8), and not against a session that stops again (LW4). |
| An exited session is never messaged | Holds where the registry still has the record (tests; lines 330-333). Where it has none, the name decides, not the session (LW2). |
| Installs nothing | Holds: no scheduler, login item or daemon call in the script or the module; started by hand. `status` wrote nothing on a real run. Stopping is LW3. `nohup … &` in the page's example is an ordinary process the operator starts, which the page says does not survive a log-out or a reboot; I read it as inside the principal's words, which name native sleep and wait as the better way. |
| Docs | The rows are present and say what the tool does; `--help` is a subset (test passes); `install` links the tool and the page. Dates and the count: LW13. Exit codes: LW9. The stop sentence: LW3. |

### Lens 3 — completeness and harvest

Mirror sites swept with `coldsweep` (the brief's line): README rows 51, 80 and 184, TOOLBOX 66,
REPO-STANDARD 287, CHANGELOG 796-806 and `install` all carry the tool; none is missing. Not
harvested: the stop entry's own reset time and limit type (LW4); `ccfleet`'s
`--setting-sources` precedent (LW5); `cclive`'s stricter registry read (LW11); the registry's
current name (LW1). `ccfleet resume` is left alone, as claimed: the tool starts no session in a
repo and touches no claim.

### Lens 4 — security and privacy

Done by hand. Design altitude: LW5 (grant), LW6 (what a woken session does unattended, and that
the wake cannot be told from any peer's message), LW2 (the wrong recipient), LW3 (action after
the stop). Code altitude: prompt injection through a name or stamp is closed by the two
patterns and their tests; through `message.txt` it is open to anyone who can already write the
state directory (LW12); `ToolSearch`'s reach is NOT RUN (LW5); file modes and the argument list
are LW12. Checked against OWASP's lists, fetched on the day and not recalled: the LLM list
(LLM01:2025 Prompt Injection, LLM06:2025 Excessive Agency) and ASVS 4.0.3. Against V5: 5.1.3
(allow-list validation) is met by `NAME_OK` and `STAMP_OK`; 5.3.8 (OS command injection) by an
argument list with no shell; 5.2.4 and 5.2.5 (no dynamic code, no template injection) by a
two-placeholder replace over validated values. Against V12: 12.3.1 to 12.3.5 (file names from
outside never steer the file system) hold, since a session id from a file name is only a key;
12.4.1 (limited permissions on what is stored) is LW12. `/security-review`: discharged, not
run. It reads the session's pending diff; the subject is a landed commit and the only dirty file
here is this brief.

### The standing checklist

- **V1** Claims stronger than their evidence: the boundary (LW5), the stop sentence (LW3),
  "woken" (LW7), "addressed by its messaging name" (LW1). The man page's "Not proven" note is
  the right shape and is now answerable (LW13).
- **V2** Re-run: the ledger below. Every line reproduced.
- **V3** Mirror sites: swept; none missing (lens 3).
- **V4** One fact, one home: the registry read has two homes that differ (LW11); the budget
  question has two, recorded by the census (LW13).
- **V5** Contradictions: page against code (LW3, LW9); the wake against the reset rule (LW6);
  dates (LW13). Cross-references: SEE ALSO names three pages that exist; "`ccfleet resume` does
  that" reaches `ccfleet`'s resume ("Finish a pass a usage limit cut off"), the rule it claims.
- **V6** Done by hand; `/security-review` discharged with grounds (lens 4).
- **V7** Provenance: in the brief, and repeated at the head of this act with the spawn prompt.

### Re-run ledger

HEAD `c2440b4f`, Python 3.14.6, 2026-12-20. Load average 10 to 57 while these ran.

| Line | Result |
|---|---|
| `cd instruments && python3 -m unittest test_cclimitwatch` | Ran 37 tests in 14.450 s, OK |
| `cd tools && python3 -m unittest test_allowmarker test_report test_templates test_floor test_indexscan` | Ran 648 tests in 639.778 s, OK (619 when briefed; later work added tests) |
| `python3 tools/indexscan.py` | exit 0 |
| `python3 tools/linkscan.py` | exit 0 (1,867 files, 1,911 links) |
| `git merge-base --is-ancestor 8a8b8082 HEAD` | present |

### Live-behaviour ledger

Read-only, on the principal's laptop. The scratch directory was deleted at the end of the act;
no real transcript was copied. The synthetic harness and its probe scripts are kept in the
review log so the probes can be run again.

| Read | Result |
|---|---|
| `claude --version`, `claude --help` | 2.1.332; all four flags listed, as briefed. Interactive sessions ran versions up to 2.1.353. |
| `cclimitwatch status --json --state-dir <absent>` on the real config | exit 0; 0 stops in 3 days; 4 in 30 days, all unknown to the registry, all named from the hook line, none woken; the state directory was not created |
| Real `rate_limit` entries, shape | 30 entries in 17 of 665 transcripts; fields as in A1 and LW4; the two limit wordings matched are "hit your" and "limit · resets" |
| What follows a real stop | 4 still last; 26 followed by a user-type entry (12 task notifications, 8 human, 6 unlabelled); 12 of those met a second refusal, all before the entry's own reset time |
| Registry, fields | 16 records; names as in LW1 |
| Real `ListAgents` and `SendMessage` results, masked | as in LW1 and LW8 |
| Captured headless refusals | 29; as in A3 |
| `ListAgents` from this session | one call; no peers listed under this session's config directory |

**NOT RUN, with grounds:**

- A real probe, a real relay, `once` or `watch` against the real config, any `SendMessage`:
  barred by the brief and the spawn prompt; each spends or messages. So LW1's last step (what a
  real relay does with a refused name), LW5's boundary and whether a queued wake rouses an idle
  stopped session are judged from the code, the stubs and captured real output.
- The probe's text-mode output at a real limit: cannot be produced on demand. The 29 captured
  refusals are JSON-mode output of other runs; I take them as strong, not exact.
- `/security-review`: discharged above.
- A stop on a model-specific limit: none exists in 30 days of real data to read.

### Follow-up checklist

Nothing here is applied; rule 3 decides who rules on each.

- [ ] LW1: decide how a session whose registry name is a title is addressed, or reported as
      unreachable; stop the fallback when the registry knows the session.
- [ ] LW2: tie the name to the session id before relaying.
- [ ] LW3: honour the stop between probe and relay; correct the page; decide the relay's fate
      when its parent dies.
- [ ] LW4: read the stop's limit type and reset time; bound repeat wakes.
- [ ] LW5: one supervised call to test the boundary; narrowest mode; leave user settings out.
- [ ] LW6: the principal's word on what a wake after a weekly reset licenses; one line of
      doctrine for the receiver.
- [ ] LW7 to LW10: wording, the state write, exit codes, the test.
- [ ] LW11 to LW13: notes, for the board at low priority.
- [ ] Outside this pass, for whoever owns it: the title hook turns the messaging name into a
      title, and bare names then stop resolving for every sender, not only this tool (LW1's
      evidence). I record it here and file nothing.

### The spawn prompt

Quoted whole, re-wrapped to this file's width, words unchanged, each absolute path under a home
directory replaced by `<WORKTREE>` or `<REVIEW_LOG>`.

```text
You are the cold reviewer for one rule-4 review pass in the atelier repo.

WHO YOU ARE AND WHAT YOU REVIEW
- Item: atelier board `160/2010`, the cold pass on `cclimitwatch`.
- Worktree (your review worktree, read-only to you except two files named below):
  `<WORKTREE>`. Use absolute paths and `git -C "<worktree>"`; never `cd`. Double-quote every path
  in every shell command (names may contain spaces).
- Brief: `<WORKTREE>/docs/reviews/2026-12-06-0314-cclimitwatch-cold.md`. Read it in full first and
  follow it: its scope, lenses, re-run obligation, live reads, NOT RUN list, house rules and
  process. Read `docs/method/REVIEW.md` in the worktree for the verdict shape, the standing
  checklist V1–V7 and the lifecycle method record. Skip the session-log step of the repo's read
  order (the log is on the brief's barred list) and do not run `ccopen`.

PROVENANCE (state it in your verdict)
- Tier: Fable, the principal-named review tier, checked at selection. State the exact model id
  you find yourself running as.
- You were spawned by headless orchestrator session d364f5ab-dccf-41e3-a766-d500e74fb4e0 (Opus
  5.5), itself started by drain session ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3 (Opus 5.5). Both are
  rule-4 off-tier orchestrators: they hold the context partition, commit the records, form no
  finding and write no severity. Neither wrote the brief or any part of the subject, and neither
  was started or instructed by a barred session. Your spawn prompt is this text; the orchestrator
  will record it in the fold.
- The brief's barred sessions, none of which started or instructed you: queue run `73f853c9` with
  its workers and everything it started; the prototype's authoring session in a child repo;
  brief-writer `e542d24d`; the sweep orchestrator `5ceec9c9` and every brief-writer it started.
- You run under the principal's weekly drain order, 2026-12-20 ~23:30 NZDT, verbatim: "Start
  with one review at a time for now but we will ramp that up shortly I think". That order is the
  review-tier approval the brief says is owed.
- Claim commit on main: `c2440b4f`. Pin the HEAD you review and name it.

THE PARTITION
The brief's held sibling (`2026-12-06-0314-cclimitwatch-cold.deferred.md`) was kept out of the
repo on purpose. Do not look for it in git history, other checkouts, scratchpads, temporary
directories or anywhere else. Do not read the brief's rule-2 barred records (listed in its
"Deferred reading" section) during act 1. The orchestrator releases the sibling to you by message
after your act 1 is committed.

WHAT YOU MAY WRITE
Only two files:
1. The brief file above: act 1 below a `---` divider, as the brief's Process section says; you
   may update its Status line (never to "fold-in owed"). Keep the file's own column width (about
   100), absolute dates only, ISO 8601 in your own prose, NZ English. Before finishing each act,
   run the repo's own gates over the brief file so the commit passes: `python3
   "<worktree>/tools/datescan.py" --help` and similar `--help` first to find their form, then
   datescan, spellscan, wrapscan and linkscan where they exist. Verbatim quoted source text may
   take the scanner's allow marker; never alter a quote.
2. Your review log at `<REVIEW_LOG>` (see REVIEW LOG).
Do not commit or push anything; the orchestrator commits. Edit no other file in the worktree.

LIVE SYSTEMS
Read-only reads of live systems are allowed as the review needs them (the principal, 2026-11-09,
verbatim: "reads of live systems is fine as needed, Reviews that need writes should be
de-priortised"). A read means nothing on the target changes; if a verb's effect is unsure, treat
it as a write. NO live writes of any kind: no watcher, probe, relay or `claude -p` call against
the real config, no `SendMessage`, no edit to the real config, transcripts or registry. A check
that would need a write is marked NOT RUN with the reason. The brief's own NOT RUN list stands.
Allowlist fields before printing: transcripts, the session registry and provider reads can carry
private work or credentials, so print field names, counts and roles only, never message text,
and never dump a user, key or certificate object raw. Copies of real data go to a scratch
directory of your own (for example under `/tmp/atelier-160-2010-review/`) and are deleted before
you finish each act; leave no live captures in scratch. Use `/usr/bin/python3` where the system
interpreter is wanted (macOS has no `timeout`; use Python's subprocess timeout). Never print a
secret. Open no GUI app.

MACHINE LOAD
Several passes run at once on this 16 GB laptop and the principal's instruction is to keep it
from crashing. Check `uptime` before heavy work. Run any test suite under `nice -n 10`, one suite
at a time, single process (no xdist, `-n auto` or parallel runners), in the foreground with a
long timeout. The brief's re-run lines are owed; beyond them prefer the targeted tests a finding
needs over whole suites.

REVIEW LOG
Keep a running work log at `<REVIEW_LOG>`, the one file outside the brief you may write.
Commands, files and evidence only. As you work, append: each step you took (the command run, or
the file and line range read) and what it showed; each candidate finding with that evidence and
the rule or requirement it breaks; each item you checked and found sound, with that evidence.
Enough detail that someone else could repeat the steps and reach the same verdict: what was
examined, in what order, for which lens, what was left out and why. It is the audit trail of the
review and what you read first if you are interrupted and resumed. The verdict itself goes only
in the brief. No secrets or live captures in it. It stays private while the pass runs and is
opened (appended to the brief) at the fold. Write your act 1 entries before the sibling is
released. If any tool call is refused (by a hook or a settings rule), note it in the log: the
tool, what it was for, and what you did instead; then carry on (rephrase, or mark the check NOT
RUN with the reason).

PUBLIC REPO
atelier is public. Refer to orchestrators by session id only. Never write a session NAME, a
private repository's name or path, a home-directory path, an email address, or any fact about the
principal's estate. Cite real transcripts and sessions by counts and roles only.

HOW TO FINISH ACT 1
Do the whole of act 1 as the brief describes, then stop. End your reply with: the overall verdict
line, the tally (MAJOR count first), the brief path, and the exact words "ACT 1 SAVED". Do not
open the sibling. Act 2 begins only when the orchestrator messages you with the held file's
path; act 2 then ends with "ACT 2 SAVED".
```

One departure from the spawn prompt, disclosed: the five-module test run could not be held in
the foreground (the harness caps a foreground command at ten minutes and the run took 10 min 40
s), so it ran as a background command, alone, and nothing heavy ran beside it.

**ACT 1 ENDS HERE.** Written 2026-12-20 UTC, before the held sibling or any barred record was
opened.
