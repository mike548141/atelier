# Cold review — the review drain's spend limits: `ccfleet drain --limit`, `--at-limit`, `--limit-fresh`, the live `limits` file and `ccfleet meter` (`160/2070`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2070-rule-4-cold-pass-queued-drain-spend-limits.md`
**Status:** QUEUED, 2026-12-13 — briefed, not started; waiting on the principal's approval of
the review tier. No pass has run.

Briefed 2026-12-13 UTC by a headless Opus 5.5 brief-writer (transcript `89c6a853`, messaging
name `atelier-5f`), started by a fleet health sweep (orchestrator session `02141608`), writing
this brief only. Review-tier gated: it runs only in a drain the principal approves.

Started by: 02141608-d21e-4abc-8c12-c43c5c21df28

**Pass type:** code and contract cold pass, per `docs/method/REVIEW.md` rule 4. One tool change
and the skill text that routes the principal's words to it: `instruments/ccfleet` gains spend
limits on `drain` (`--limit weekly=N%`, `weekly-to=N%`, `usd=N`; `--at-limit within|finish`;
`--limit-fresh`; a live `<kit_dir>/limits` file; exit code 6) and a `meter` command that reads
the weekly budget from the CLI's `/usage`. `skills/review/run.md` and `skills/review/plan.md`
now map his words to the flags. A skill is doctrine by function (`skills/review/brief.md`), so
findings on those two files are recorded and the principal rules on them (rule 3).
**Tier:** the principal-named review tier, checked at selection by whoever takes the pass. A
session that cannot run on it stops (rule 4).
**Approval:** owed to the principal before the pass runs; this brief does not supply it.
**Where it can run:** any checkout of this repo holding the delta. No live system is read or
written by the required lines; the one live read is optional and listed below.
**Size of this pass:** medium: 8 files, 813 lines added and 20 removed in the path-scoped diff,
of which `instruments/ccfleet` is 393 added and `instruments/test_ccfleet.py` 225; the rest is
the man page (136 changed lines), the two skills, `instruments/README.md`, the example config
and `CHANGELOG.md`. It is never thinned to fit a budget.
**Finding prefix:** `SL` (`SL1`, `SL2`, …).
**Runs beside:** `160/2060` (briefed 2026-12-11 and pinned to its own earlier delta) shares
`instruments/ccfleet`, `instruments/test_ccfleet.py`, `instruments/man/ccfleet.1`,
`instruments/ccfleet.example.json`, `instruments/README.md`, `skills/review/run.md` and
`CHANGELOG.md`. Judge only this delta in those files; a finding that belongs to `160/2060`'s
delta (the weekly `reset_utc`, `CCFLEET_RESET_AT`, the queue contract's `Started by:` and
per-drain seal) is noted as such, not widened into this one.

## Spawn provenance

- **Author of the work under review:** session `f19ce704` (`atelier-4e`, Opus 5.5), which built
  and landed the delta on 2026-12-12 and queued this pass without briefing or taking it.
- **What it answers:** a commission the principal gave that session on 2026-12-12, quoted in
  the intent record's open part (see *Deferred reading* for where to stop).
- **Who wrote this brief:** headless brief-writer `89c6a853` (Opus 5.5), started by the fleet
  health sweep's orchestrator `02141608`. Neither wrote any part of the subject. **Off-tier for
  review, disclosed: the brief-writer forms no finding and writes no severity**, ran no review,
  used no review-tier model, and stops after writing.
- **Barred from running or orchestrating this pass:** `f19ce704` and everything it started or
  instructed; `89c6a853` (this brief's writer) and `02141608`, which started it, with every
  brief-writer that sweep started.
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its
  orchestrator: the item number, a quotation of the item's pointer, a note naming the landing
  commit `88e8b129`, that `f19ce704` built it and is barred, that a live drain is running on the
  machine (so no re-run line may touch a live kit directory, the live `limits` file or a running
  driver), the house rules for writing a brief and where the held sibling goes. No author
  session contacted the brief-writer.
- **Who reviews:** a fresh session on the review tier, started for this pass alone, by a session
  that passes rule 4's criterion. An off-tier orchestrator may hold the context partition and
  commit the records only if it forms no finding, writes no severity, and is disclosed in the
  claim, the pointer and the verdict, with its spawn prompt, barred-set choice and release
  message in the verdict's provenance (rule 4). Weigh that as part of V7.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): the
  queue pointer `160/2070` whole; the intent record `210/840` whole, its done note, the
  builder's calls and its bar answers included; the landing commit's message body (read through
  `git show --stat`, before the diff; a slip against rule 1's order, disclosed here); `160/2060`'s
  brief and the head of its held sibling, for house form. Its harness also loaded user-level and
  repo instruction files, which hold private context this brief does not carry. The lens
  prompts below were written after reading the author's account and may overlap it; weigh them
  as possibly framed. Everything evaluative the brief-writer formed is in the held sibling.

## What the work is

One commit, on `main`:

| Commit | Subject | Closes |
|---|---|---|
| `88e8b129` | `ccfleet: hold a review drain to a spend limit (210/840)` | `210/840` |

It also closes the intent record and lands this pass's queue pointer and the authoring
session's log; those three paths are barred until act 2 (below). When briefed (at `e8c7a990`),
no commit after `88e8b129` had touched an in-scope path.

Paths in scope: `instruments/ccfleet`, `instruments/test_ccfleet.py`,
`instruments/man/ccfleet.1`, `instruments/README.md`, `instruments/ccfleet.example.json`,
`skills/review/run.md`, `skills/review/plan.md`, `CHANGELOG.md`.

First confirm the tree holds the delta, then read it body-free:

```
git merge-base --is-ancestor 88e8b129 HEAD || echo MISSING
git diff 88e8b129~1 88e8b129 -- <the paths above>     # the whole delta; a range diff prints no message
python3 tools/coldsweep.py --root . --commit 88e8b129  # subject, stat and diff; never the body
git log --oneline 88e8b129..HEAD -- <the paths above>  # any later change to judge as it stands
```

Plain `git show` and `git log` with bodies are barred: they print the message body (the
author's account) before the diff, and reading is atomic (rule 1). `coldsweep` leaves the board
store and the session log out by default; do not name the queue pointer or the intent record
with `--path`. Judge the code as it stands at your HEAD, and say if a later commit has moved it.

**What it was built against.** The principal's commission (open to you at the top of
`210/840`); `ccfleet drain` as it stood: the headroom gate and its live `<kit_dir>/gate` file,
the live ceiling `<kit_dir>/max`, the stop file, the reset and the launched list keyed by it,
`pass_history` (the cost history `plan` reads), the session logs' `total_cost_usd`, the exit
codes 0–5 and 64; the CLI's `-p /usage` output, whose text the meter parses; `skills/review/run.md`
as it stood (pace a drain to the reset by the ceiling).

## The claims the work makes

Extracted from the code's docstrings, the man page, `instruments/README.md`, the skills and
`CHANGELOG.md`, not evaluated. They are the author's claims to test, not settled scope. Name
your own load-bearing assumptions first (lens 1).

**The limits**
- `--limit weekly=20%`: points of the weekly meter risen since the count began; the meter is the
  whole account's, so others' use counts too. `weekly-to=85%`: no pass starts past that meter
  reading. `usd=50`: what sessions logged in this `kit_dir` since the count began cost, by
  `total_cost_usd` (list price). Every limit set must have room before a pass starts.
- `--at-limit within` (default) starts a pass only if spent + one whole pass per running pass +
  the new one fit; it tapers and ends under. `finish` starts until the limit, then finishes what
  runs, and can end over. Neither ever stops a running pass.
- `within` needs a per-pass cost: `limits.pass_weekly` (no default; a weekly limit kept within
  is refused without it, exit 64) and `limits.pass_usd` (default: the dearest completed pass in
  the kit's history). A session that ended without its cost counts at one `pass_usd`.
- A config, `--limit` and the live file are checked by one function, so all three mean one
  thing; a `--limit` replaces the config's limit of that kind; `weekly*` above 100, a
  non-positive, non-number or unknown key is refused.
- Exit 6: a spend limit left room for no pass, in a drain that started nothing. A drain that
  started some and then met a limit exits 0.
- A dry drain prints the limits and applies none.

**The meter**
- Read by `claude -p /usage`, which the CLI answers itself: no model is called, it costs
  nothing. Run with the sessions' binary and environment, so it reads the account they spend.
- Whole percent only, so a weekly limit is good to about a point. Read again after each start
  or end, and at least every five minutes while the drain waits.
- Unreadable never reads as room: a drain does not begin (exit 1), and one under way holds its
  starts, then ends after five failed readings in a row. A meter that falls is a new week and
  ends the drain.
- `ccfleet meter` prints one line per meter; exits 1 when no weekly figure can be read.

**The count and the live file**
- Where the count began is kept beside the launched list (`launched-*.txt.limits.json`), one
  per budget week: a restarted drain counts on and never takes its share twice; an unreadable
  count refuses the drain rather than starting fresh; `--limit-fresh` starts a new count.
- `<kit_dir>/limits` holds the whole set as JSON while the driver runs and is re-read before
  each start; `{}` lifts them; a bad file changes nothing and is logged; a limit set mid-run
  counts from then. A fold, a resume and a pass run by hand are not held by a limit.

**The skills**
- `run.md` § *A limit on the spend* maps four phrasings of the principal's to the flags, says a
  `usd` limit on a subscription is notional and never credit spent, that `--limit-fresh` is only
  for a new grant in his words, and that the report carries the drain's `LIMITS AT THE END` line.
- `plan.md` shows where a named amount falls in the ranking, using `ccfleet meter`.

## Scope

The widest the work admits: whether a spend limit is the right answer to the commission and is
read the way he meant it, the design, the code, the tests, the man page, the skills that turn
his words into flags, and the behaviour against the real CLI. The lenses organise it; they do
not bound it. Anything not named a non-goal is in scope, and a non-goal that fences off the risk
is a finding.

**Non-goals:** `ccfleet`'s behaviour as it stood before this delta, except where the delta
relies on it or alters it; `160/2060`'s delta; the API-credit route outside `ccfleet` and the
load, heat and pace governor, both named open elsewhere in the intent record (but whether
leaving them out leaves his commission half-met without saying so is in scope).

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything
   else. Among the places to look: that `claude -p /usage` is answered by the CLI and never
   reaches a model, for every CLI version a drain may meet, and what the code does if a version
   passes `/usage` to the model as a prompt instead (the argv names a model); that the text
   `Current week (all models): N% used` is stable, and that "all models" is the meter his
   words mean when the review tier has its own weekly meter beside it; that "20% of the weekly
   budget" means the whole account's rise since the drain began, not the drain's own spend;
   that a restart within a budget week should count on, and that the launched list's key is the
   right home for that; that never stopping a running pass is compatible with "no more"; that
   `pass_weekly`, a number the operator measures, is knowable well enough to keep `within`
   honest; that `total_cost_usd` in a session's log counts everything the session cost,
   subagents included.
2. **Correctness & quality.** Drive the real functions, do not reason about them. Through the
   test file's fake `claude` (`FAKE_METER`) or a stand-in script like the re-run below, try to
   make a drain start a pass a limit should have refused: a meter that reads the same across a
   start (the meter lags the spend), a meter that rises between two starts inside one stagger,
   `max_concurrent` above one under `finish`, a meter line for "all models" missing but the
   review tier's present, a `/usage` JSON whose `result` is not a string, a meter that falls by
   one point (rounding) rather than a reset, a meter at 100, `weekly=0.5`, `usd=$50`,
   `weekly=20` without `%`, `--limit weekly=20% --limit weekly=30%`, a live file that sets a
   limit mid-run after the run began with none and with a resumed count, a live file deleted
   mid-run, a `launched-*.limits.json` from an earlier budget week's key, a session log with a cost and no
   `.end`, a log stamped before `since`, a hand `ccfleet run` in the same `kit_dir` during the
   drain (does `usd` count it, and should it), `pass_history` empty under `usd` `within`. Then
   the too-tight direction: a drain with room that must start, a `finish` drain that must reach
   its limit, a `weekly-to` at exactly the reading. Check the tests red on each way each change
   can be wrong (`REVIEW.md` § *A narrowing is judged both ways*): break `verdict` to ignore
   `out`, `refresh` to never re-read, `Limits.__init__` to start fresh on an unreadable count,
   and record which tests red.
3. **Completeness / harvest.** Every place the drain's stop conditions and exit codes are
   listed (`--help`, the module docstring, the man page's *drain*, *EXIT STATUS* and options,
   `instruments/README.md`, `run.md` step 3 and § *Lessons paid for*, `plan.md`, any other
   skill or method text that names `ccfleet drain`'s exits), and whether each now carries exit 6
   and the limit (V3, V4, V5); every reader of the launched list's key and whether the
   `.limits.json` beside it is cleaned, kept or orphaned with it; whether a `drive` or a fleet
   sweep that a principal holds to "20%" has any route, and whether the records say not;
   whether `run.md`'s table covers the phrasings his commission actually used, and whether its
   `usd` line is consistent with the intent record's open part.
4. **Security & privacy**, mandatory. `read_meter` runs the configured `claude_bin` with the
   sessions' environment and parses its output: check what a crafted or failing output can do
   (a huge stdout, a JSON object that is not a dict, text that forges a `Current week` line from
   another source), and whether the meter's argv, environment or working directory can leak a
   credential or load settings, hooks or MCP servers the config means to withhold. The live
   `<kit_dir>/limits` file and the `.limits.json` count are control inputs: check who can write
   them, what a malformed or hostile value does (`check_limits` on `NaN`, `1e308`, a bool, a
   nested object), and whether the log lines echo anything private. This repo is public:
   confirm the diff, man page, skills, changelog and commit subject name no private repo, host,
   client, person or estate fact (`docs/PERSONAL-DATA.md`), and that `ccfleet.example.json`'s
   new values are fictional. Aim `/security-review` at the in-scope Python diff
   (`instruments/ccfleet`) as the floor under this lens, not a discharge of it; its markdown
   exclusion makes it blind to the man page and skills. Never run it with this brief dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, 2026-12-13 between 00:53 and 01:05 UTC
at `e8c7a990`, from the repo root unless the line says otherwise, on Python 3.14.6, with other
sessions and a live review drain running on the machine (load about 10 on 12 cores at the
start, 6 at the end). Check `uptime` first.

**Clear the inherited `ccfleet` variables first.** A session that `ccfleet` launched inherits
`CCFLEET_CONFIG` (the live drain's config), `CCFLEET_RESET_AT` and `CCFLEET_RESULTS_DAY`; this
brief's writer did. Any `ccfleet` call or test run without them cleared can read the live config
and its live `kit_dir`. Every line below clears them; keep it that way, and say in the verdict
that you did.

```
cd instruments && env -u CCFLEET_CONFIG -u CCFLEET_RESET_AT -u CCFLEET_RESULTS_DAY -u CCFLEET_BY python3 -m unittest test_ccfleet.SpendLimits
cd instruments && env -u CCFLEET_CONFIG -u CCFLEET_RESET_AT -u CCFLEET_RESULTS_DAY -u CCFLEET_BY python3 -m unittest test_ccfleet
```

A stand-in kit for the command-line paths, built in your scratchpad (`$S`): a `claude` stand-in
that answers any call by printing `{"type":"result","result":"<the text in $STANDIN_METER>"}`,
a meter text file holding `Current week (all models): 34% used · resets Dec 14 at 12pm\nCurrent
week (Fable): 3% used`, and a config holding only `kit_dir`, `repos_root`, `worktrees_root`
(three empty directories under `$S`), `default_model` and `claude_bin` (the stand-in). Then:

```
run() { env -u CCFLEET_CONFIG -u CCFLEET_RESET_AT -u CCFLEET_RESULTS_DAY -u CCFLEET_BY \
  STANDIN_METER="$S/meter.txt" python3 instruments/ccfleet --config "$S/config.json" --by standin "$@"; echo "rc=$?"; }
run meter
run drain --limit weekly=150% --dry-run
run drain --limit bogus=1 --dry-run
```

Observed:

- `test_ccfleet.SpendLimits`: 17 tests, OK (73 s).
- `test_ccfleet`: 217 tests, OK (532 s, a loaded machine). One `KEPT worktree … contains
  modified or untracked files` line prints mid-run from a test's temporary directory; the run
  is OK.
- `meter` with the stand-in: `week (all models): 34% used` and `week (Fable): 3% used`, exit 0.
  With the meter text `Please log in`: `unreadable: claude /usage shows no weekly budget: 'Please
  log in'`, exit 1.
- `drain --limit weekly=150%` and `--limit bogus=1`: each refused, `--limit takes weekly=20%,
  weekly-to=85% or usd=50, not '…'`, exit 64, before the driver needs a queue. A dry drain's
  limit line needs a configured queue; `test_a_dry_drain_names_the_limits_and_counts_nothing`
  drives it.

The work's claims of a limit that "never bites" being caught by its own tests, and of tests in
both directions, are claims: re-derive them by breaking each part (lens 2) and recording which
tests red.

**Live reads:** optional, read-only, and **not run by this brief-writer**: its orchestrator
allowed stand-in commands only, with a live drain on the machine. The real `claude -p /usage`,
as `read_meter` runs it, is the one way to test the meter's text and the "calls no model, costs
nothing" claim against the CLI rather than a fake. If you run it, run it once, from a temporary
`kit_dir` with the variables above cleared (never through the live config), record the CLI
version, the exit, whether the JSON shows any model usage or cost, and quote no account detail
beyond the meter lines' shape. If the review tier's own spend is at stake, say so and skip it.
**Live writes:** none, NOT RUN and not owed. Never start a drain against a live config, never
write a live `<kit_dir>/limits`, `max`, `gate` or stop file, and never signal a running driver.

## House rules for this run

- **Live systems:** none written. No push beyond the orchestrator's own landing of the records,
  no write to GitHub.
- **A live drain may be running on the machine.** Touch no `kit_dir` but a temporary one of your
  own; stop only processes you launched, by the PID you recorded; never `pkill` or `killall`.
- **Never print a secret** or any personal data; this repo is PUBLIC. Quote no secret, email
  address, home path, private repo name or estate fact.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file,
  your review log and throwaway probe files in your scratchpad.
- One heavy process at a time, foreground, with a long timeout (`test_ccfleet` takes minutes).
- This pass is pending while you run it: anything you write to a pointer or a commit subject
  before act 2 names the held sibling by count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at about 100 columns; NZ English.
- Review deep, not fast: a finding needs a probe, a constructed case or a re-derived count
  behind it, and says whether it is *reproduced* (an issue) or a *risk* (`REVIEW.md` § *When a
  finding is fixed before use*).

**Reviewer's start-up reading:** skip the session-log step of the repo's read order, whatever
your spawn prompt says; the log is on rule 2's barred list. If you met any of it anyway,
disclose what. Do not run `ccopen` at start-up: it prints session-file names.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material is held outside the repo under the rule-1 split and released only after the reviewer's act-1 findings are committed -->

Rule 2 bars until act 2: `docs/ROADMAP-DONE.md`, `docs/sessions/` (the authoring session's
`2026-12-12-0820-drain-spend-limits.md` among them), every prior verdict and brief in
`docs/reviews/` other than this file (earlier passes on `ccfleet` and `160/2060`'s brief
included), every item under `docs/roadmap/160-doctrine-review-owed/` beyond its title (the queue
pointer carries the author's account of the pass), the message body of `88e8b129`, and, in the
intent record below, everything from its `✅ **Built` paragraph on: the author's account, the
builder's calls and its bar answers.

- `docs/roadmap/210-instruments-open-features/840-a-review-drain-held-to-a-spend-limit.md`

Above that line, the principal's commission, verbatim, is open to you and is the intent you
judge against. The board index, `docs/ROADMAP.md`, lists items by title; read no further in it
than a title. `docs/roadmap/320-child-filed-findings-via-pointing-up/980-*` (the governor) was
edited by the same commit; its open part above any `210/840` note is context, the note is the
author's account. Do not read the authoring session's transcript.

**This brief's held sibling is not in the tree.** Its file name is
`2026-12-13-0104-drain-spend-limits-cold.deferred.md`. Whoever orchestrates the pass holds it
outside the repo and every worktree and releases it to you only after your act 1 is committed;
by count it holds 1 set of the author's account and 10 observations of the brief-writer's.
Never look for it in git history, other checkouts, scratchpads or temporary directories. Run by
hand with no orchestrator, you open it yourself, as a deliberate second act, after act 1 is
committed, and disclose when.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/210-instruments-open-features/840-a-review-drain-held-to-a-spend-limit.md \
  --also-exclude docs/ROADMAP.md \
  "limits|/usage|pass_weekly|pass_usd|at.limit|limit-fresh|ccfleet meter|EXIT_LIMIT"
```

The intent-record exclusion bars the record whole from the sweep; read its open part above the
line named above by hand, stopping there. `--include-barred` only with disclosure in the
verdict.

## Process

**Act 1.** Reproduce the floor first: the re-run lines. Work the lenses and your own
assumptions. Append your verdict below a `---` divider in THIS file: provenance repeated (how
you were spawned, your tier and the model you find yourself running as, any orchestrator with
its spawn prompt, what you read, the UTC day, the HEAD you pinned), per-lens answers, each
constructed case with the exact probe and its result, V1–V7 each answered or discharged with
grounds, each load-bearing assumption damaged or confirmed with its probe, findings with stable
IDs (prefix `SL`), severities (MAJOR / MODERATE / minor / note) and the *reproduced* / *risk*
label, an overall PASS / PASS-WITH-FINDINGS / FAIL line with counts and the MAJOR count first,
a re-run ledger, the method record `REVIEW.md` § *The lifecycle* requires, and a follow-up
checklist. Then STOP: act 1 is committed, unrevised, **before** the sibling is opened. Edit no
other file.

**Act 2.** Open the sibling and the barred records; screen `88e8b129`'s message body. Append
`### Reconcile` beneath your verdict, with per-finding notes against the author's account and
the brief-writer's observations, any finding formed at reconcile marked as such with an `SL` id
after your last, and the overall line restated, MAJOR count first. Never revise act-1 text.
Then the sibling is folded in below the reconcile, minus anything private it names (it says
what).

Record every finding and apply none to the skills: those are doctrine by function, and the
principal rules on each after a plain-language account (rule 3). Findings on the tool's code
alone are ordinary code under rule 3, but this pass applies nothing either; the fixes are the
next session's. Counsel per finding is welcome, labelled as counsel and kept beneath it. Under
the overall verdict, say plainly in four lines, for the principal deciding whether to trust it
unwatched: whether a drain told "20%, no more" can start a pass that takes it past 20%; whether
"finish" ever stops a running review; whether an unreadable or changed meter can ever read as
room; and whether reading the meter can itself spend his budget.
