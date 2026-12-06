# Cold review — `cclimitwatch`, the watcher that wakes the sessions a usage limit stopped (`160/2010`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2010-rule-4-cold-pass-queued-cclimitwatch.md`
**Status:** QUEUED, 2026-12-06 — briefed, not started; waiting on the principal's approval of
the review tier. No pass has run.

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
