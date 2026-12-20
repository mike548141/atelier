# Cold review — the review drain's spend limits: `ccfleet drain --limit`, `--at-limit`, `--limit-fresh`, the live `limits` file and `ccfleet meter` (`160/2070`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2070-rule-4-cold-pass-queued-drain-spend-limits.md`
**Status:** PASS RAN AND FOLDED, 2026-12-20 — the cold reviewer's verdict and reconcile are
below: Sound with findings (PASS-WITH-FINDINGS in this brief's words), 0 MAJOR, 3 MODERATE, 12
minor, 10 notes (one minor and two notes formed at reconcile). The held sibling and the review
log are folded at the end. Findings are the principal's to decide; nothing is applied. (Queued
2026-12-13; act 1 committed at `d947fe65`.)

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

**This brief's held sibling is not in the tree.** (Since the pass ran it is folded verbatim at
the end, under *Deferred sibling, folded below the verdict*.) Its file name is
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

---

## Verdict — act 1 (cold reviewer, 2026-12-20 UTC)

**Overall: Sound with findings — 0 MAJOR, 3 MODERATE, 11 minor, 8 notes.** (In the words this
brief asks for, written the day the verdict words changed: PASS-WITH-FINDINGS. `REVIEW.md` § *The
lifecycle*, step 3.) The word judges the work: the limits do what the code says on every path I
could drive, and fail closed on every real meter failure I could construct. What is left to decide
is mostly where the tool's promise is wider than what it can keep, and three of those are material.

For the principal, deciding whether to trust it unwatched:

1. **Can a drain told "20%, no more" start a pass that takes it past 20%? Yes.** `within` starts
   a pass only when the meter's rise, one `pass_weekly` for each running pass and one more all
   fit, so it is exactly as good as `pass_weekly`, a number nothing measures for you (SL2; a low
   one ended at 6% on a 5% limit, C8). Other sessions' use while passes run lands on the same
   meter. Three more ways past: a standing `at_limit: finish` in the config (SL13, C3), a reset
   time written differently on a restart (SL3, C1), and anything that writes `{}` to the live
   file (SL5, C9). A resume, a fold and a pass run by hand are held by no limit (man 518). With
   an honest, high `pass_weekly` and none of those, it ended under (C7b).
2. **Does "finish" ever stop a running review? No.** Neither form does. A limit only stops new
   starts; the two places `ccfleet` ends a session (its time limit, a ^C to its own launcher) are
   not reached from the limit code (`instruments/ccfleet` 2075, 2088; nothing in 2920–3301 or the
   drain loop calls them).
3. **Can an unreadable or changed meter read as room? Not by any output the real CLI gave or any
   failure I could make it give.** Unreadable: the drain does not begin, or holds and then ends.
   Changed wording: unreadable. A fall: ends the drain. Three constructed exceptions, none seen
   live: text that carries the meter's line on a line of its own is taken as the meter whoever
   wrote it (SL12); the meter can be another account's than the sessions spend (SL12); and under
   `usd` a cost of `NaN` or below zero reads as room (SL11).
4. **Can reading the meter spend his budget? Not on the CLI this machine runs (2.1.332).** One
   live read, run as `ccfleet` runs it: 0 turns, 0 tokens, cost 0, no model named. Nothing checks
   that at run time, so a CLI version that sent `/usage` to the model would cost one small call a
   reading, and the drain would then refuse to begin (SL12).

### Provenance (rule 4; V7)

- **Reviewer:** a fresh session started for this pass alone, as a subagent of the per-pass
  orchestrator. **Model I find myself running as: Fable 5.2 (`claude-fable-5-2`)**, by the
  harness's own statement to me. Review tier: Fable, checked at selection by the drain launcher
  and by the orchestrator (their statement, in the spawn prompt).
- **Orchestrator:** headless Opus 5.5 session `6f3f7f7e` (off-tier, disclosed). It holds the
  context partition, commits the records, forms no finding and writes no severity. It was started
  for this pass by drain session `ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3`, which wrote no brief,
  started no brief-writer and built none of the work under review (the orchestrator's statement).
- **Barred-set choice** (the orchestrator's, quoted in the spawn prompt below): the brief bars
  `f19ce704` and everything it started or instructed, `89c6a853` (the brief-writer), and
  `02141608` with every brief-writer that sweep started. Neither the orchestrator nor the drain
  session is any of those, and neither was started or instructed by one. I was started and
  instructed by none of them. No author session contacted me.
- **Approval:** the principal approved this pass as part of a weekly review drain, given on
  2026-12-20 at about 23:30 NZDT, widened at about 00:10 NZDT on 2026-12-21 (the orchestrator's
  statement; I hold no other record of it).
- **Spawn prompt:** quoted verbatim at the foot of this act, with each absolute path replaced by
  a named placeholder (`<WORKTREE>`, `<REVIEW_LOG>`). I checked it against rule 4's test: it is
  process only (paths, tools, the barred set, the deliverable's shape, release timing) and holds
  no question about the delta and no pointer to where a risk lives.
- **Worktree:** `<WORKTREE>`, the pass's own, at **HEAD `fcab3f18`** (pinned for this act),
  detached, clean when I began. Read-only to me but for this file. The UTC day: 2026-12-20.
- **Weighing the brief's own exposure (V7).** The brief-writer read the author's account before
  writing the lens prompts and said so. I named my own assumptions before working its prompts
  (below). Its prompts did point at where SL1, SL2, SL3 and SL7 were found; SL4, SL6, the exit
  code half of SL8, SL11's cost values, SL12's settings copy and SL14 sit where none pointed.

**What I read.** The brief whole; `REVIEW.md` whole; the delta, body-free, by `coldsweep --commit
88e8b129` (subject, stat and the 8-file diff, 1,159 lines, all of it); the intent record's lines
1–14 only (title and commission), stopping before the `Built` paragraph; at HEAD,
`instruments/ccfleet` 2920–3301 and 3510–3771 whole and the helpers they call (`session_env`,
`session_argv`, `session_files`, `launched_path`, `resolve_reset_text`, `read_log_json`, `number`,
`pass_history`, `Watch`, `Pacing`'s head, `kit_denies`), `instruments/claudecall.py` whole,
`skills/review/run.md` and `plan.md` whole, the man page's *Spend limits*, *STOPPING*, *EXIT
STATUS* and the head of *THREATS*, the test file's fakes and helpers and the `SpendLimits` class,
`skills/fleet/plan.md` step 3, `docs/PERSONAL-DATA.md`'s head, `ECONOMICS.md`'s draw-down passage.

**What I did not read, and what I met anyway (rule 2 disclosures).**

- Not read: `docs/sessions/`, `docs/ROADMAP-DONE.md`, any other file in `docs/reviews/`, any item
  under `docs/roadmap/160-…/`, the intent record from its `Built` paragraph on, the message body
  of `88e8b129`, the governor item's `210/840` note, the held sibling. I did not run `ccopen`.
- Met: (a) the harness showed me five recent commit **subjects** at start, two beginning
  `sessions:`; no session file's content. (b) `/security-review`'s injected context printed four
  commit messages **with bodies** (`aeac3493`, `266177dc`, `8e0ae587`, `2d64cbfc`: commits on the
  remote mainline ahead of this worktree). They record other passes on other subjects
  (concurrency wording, a board note); one names `ccfleet` only to say it and `ccopen` read
  different load figures. None concerns this delta. They steered nothing. (c) One search used a
  hand-written exclusion instead of `coldsweep` (`grep -rl … | grep -v …`): names only, nine
  files, none barred, no barred content shown; not repeated. (d) The brief's sweep hit three lines
  of the governor item (`320/980`); I filtered that file out of the saved output unread. (e) The
  sweeps printed single lines of other, unbarred board items and census files; nothing in them is
  an account of this delta. (f) My harness also loaded user-level and repo instruction files,
  which hold private context this verdict does not carry.

### Method record

In order. Every command and result is in the review log, appended below at the fold.

1. Brief, then `REVIEW.md`. `uptime` (load 32, three times the brief-writer's), ancestry check,
   the body-free diff, the later commits on the in-scope paths (subjects only).
2. **The delta has moved since it was briefed.** `instruments/ccfleet` has 13 later commits. Four
   touch this code: `c6ffe4bd` (adds `limits.finish_by`, `--finish-by`, `Limits.pace` and
   `check_finish`), `e5919845` (splits `read_usage` out of `read_meter`, `METER_RX` also captures
   the reset text, a meter cache for `status`), `c39e3768` (the meter call now goes through
   `claudecall.call`), `5fac0716`. I judged the limits **as they stand at HEAD** and say where a
   behaviour is a later commit's. `finish_by` and `status` are other deltas; I did not review them.
3. Named my own load-bearing assumptions (next section), then the re-run lines, then probes of the
   real functions: 5 in-process probe files and 18 command-line probes through the suite's own
   fake `claude` and fake queue, one live read, 31 mutations of a scratch copy. Then lens 3's
   sweeps, lens 4 by hand with `/security-review` and the repo's two scanners under it, V1–V7.
4. **Left out, and why:** `finish_by`/`pace` and `ccfleet status` (later deltas); a live drain,
   any live `kit_dir`, any live write (barred); how the two weekly meters move against real spend,
   and whether the meter lags spend (each needs a real pass's spend to see: NOT RUN, see below).

### Re-run ledger

Every `ccfleet` call and test run cleared `CCFLEET_CONFIG`, `CCFLEET_RESET_AT`,
`CCFLEET_RESULTS_DAY` and `CCFLEET_BY`. My shell did inherit `CCFLEET_CONFIG` (name checked, value
never printed). No `kit_dir` was touched but temporary ones of my own. Test runs were niced, one
process, one at a time.

| # | Line | Result |
|---|---|---|
| R1 | `test_ccfleet.SpendLimits` | 17 tests, OK, 105 s (load 23). Reproduces. |
| R2 | `test_ccfleet` (whole) | **260 tests, 259 pass, 1 fail**, 781 s. The fail is `FleetClose.test_ccclose_is_run_in_order_niced…`, "20 not greater than 20: run under nice": this session already runs at niceness 10, my run rules add 10 more, and 20 is the ceiling, so the test's "the stub ran nicer than I do" cannot hold. Re-run alone without the extra nice: OK. It is the `close` command's test (`4c087911`), not this delta's (N4). The `KEPT worktree` line printed once, as the brief said. Run detached, since the harness caps a foreground command at 600 s. |
| R3 | stand-in `meter` | `week (all models): 34% used`, `week (Fable): 3% used`, rc 0; with `Please log in`: `unreadable: …`, rc 1. Reproduces. |
| R4 | stand-in `drain --limit weekly=150% --dry-run`, `--limit bogus=1 --dry-run` | Each refused with the `--limit takes …` line, rc 64. Reproduces. |
| R5 | the optional live read, once | CLI 2.1.332, rc 0 in 5.6 s; `num_turns` 0, `total_cost_usd` 0, `duration_api_ms` 0, every token count 0, `modelUsage` `{}`, a `local_command` key; the text holds `Current week (all models): NN% used · resets <when>` and `Current week (Fable): NN% used · resets <when>`. Run from an empty temporary `kit_dir`, output allowlisted, nothing kept; the directory was still empty after and no transcript folder was made. The review tier's own spend was not at stake (the call names `haiku` and called nothing). |

### My load-bearing assumptions, named first, each damaged or confirmed

| # | The work assumes | Probe | Result |
|---|---|---|---|
| A1 | `claude -p /usage` is answered by the CLI at no cost | R5 | **Confirmed on 2.1.332.** Unguarded for any other version: nothing reads `num_turns`, `total_cost_usd` or `local_command` (SL12). |
| A2 | "the weekly budget" is the `all models` meter | R5; the suite's own fixture text | **Damaged.** The CLI prints a second weekly meter for the review tier. The limit never reads it (SL1). |
| A3 | the whole account's rise is the right count for "use up to 20%" | reading; man 426–428, `run.md` 237–239 | Confirmed as the safe side, and said plainly in both: the drain's own spend can only be less. |
| A4 | the meter shows spend soon enough, and whole percent is enough | none possible without spend | **Not tested** (NOT RUN below). `within` holds each running pass at a whole pass on top of the meter, so lag *during* a pass is covered; lag *after* one is not. The fake meter moves when a pass starts, so no test models lag (N2). |
| A5 | `pass_weekly` is knowable well enough to keep `within` honest | C4, C8; sweep for any instrument that records the meter per pass | **Damaged** (SL2). |
| A6 | a restart in the same budget week finds the same count | C1, C1b | **Damaged**: the key is the reset's text (SL3). |
| A7 | never stopping a pass is compatible with "no more" | reading; `run.md` 233–236 | A choice, said openly in the skill; his to confirm (N7). |
| A8 | `total_cost_usd` holds everything a session cost, subagents included | not testable without a real session log, and the live kit is barred | **Not verified by me.** The code's comment says `modelUsage` sums to it, subagents included; R5's JSON carries a `subagent_stats` key, which is consistent and proves nothing. |
| A9 | `usd` answers "a dollar limit of API credits" | reading the commission against `run.md` 231, 240–243 | **Damaged in part** (SL10). |
| A10 | the meter is the account the sessions spend | P3's argv against `session_argv` | **Damaged where a settings file sets the account** (SL12). |
| A11 | the count and the live file are written only by the tool and its operator | `kit_denies`, *THREATS* | True of the code; any same-user process can write them (SL5, SL11). |

### The four lenses

**1. Approach and assumptions.** A spend limit on starts is a right answer to the commission's
first example: his words set two forms, and the tool has both. Three of its assumptions do not
hold as stated (A2, A5, A6: SL1, SL2, SL3) and one holds only in part (A9: SL10). The reading of
"20% of the weekly budget" as the whole account's rise is the cautious one and is said in the
man page and the skill. The choice never to stop a running pass is stated openly; it is a choice
about his words "no more" and is his to confirm (N7). The governor and the API-credit route are
named non-goals; the first has since been built, by a later commit's subject (`c6ffe4bd`), the
second is SL10's question.

**2. Correctness and quality.** Driven, not read. The decision (`Limits.verdict`), the count, the
live file and the meter parser did what the code says on every probe. Where behaviour departs
from what the *text* says: SL3 (share taken twice), SL4 (a live tightening lost), SL6 (a negative
end line), SL7 (a mid-run limit counted from an earlier drain), SL8 (exit 6 for an unreadable
meter), SL11 (`NaN` reads as room), SL13 (the last of two wins). The too-tight direction: a drain
with room starts (C3, C7b, R1), a `finish` drain reaches its limit (C6a: ten passes to exactly
US$100; R1), `weekly-to` at exactly the reading stops and `within` allows a pass that lands
exactly on the limit (T3). The tests red on 27 of my 31 breakages, the brief's three among them;
the four that survive are SL14.

**3. Completeness / harvest.** Exit 6 and the limit are in `--help`, the module docstring, the
man page's `drain` and options, `instruments/README.md` and `run.md` step 3; they are **not** in
the man page's *EXIT STATUS* (SL8). A sibling skill still says no instrument reads the weekly
meter (SL9). The count file is never cleaned and never orphaned harmfully: nothing globs
`launched-*`, the only readers of the key are `drain` and `status`, and a dry drain makes no count
(N5). A `drive` or a fleet sweep held to "20%" has no route; the tool's text says limits are
`drain`'s, the fleet skills say nothing (SL9). `run.md`'s table covers both of his phrasings of
the first example; its `usd` row is wider than his second (SL10).

**4. Security and privacy.** Design altitude: the delta adds one new outbound act (running the
configured `claude` binary for `/usage`) and two new control inputs (`<kit_dir>/limits`, the count
file). The call: argv is a list with no shell, names no credential, runs in `kit_dir` with the
sessions' environment, loads `project,local` settings only and no MCP server (`--strict-mcp-config`
with no config), so nothing the config withholds from a session is loaded for the meter. It gets
*less* than a session does, which is SL12's point: no user-settings copy. A crafted output cannot
do more than be read as a number or refused (P3: a 30 MB result parsed in 0.9 s; every non-dict,
non-string and reworded shape refused; a line forged on its own line accepted, SL12). The control
files are same-user files; that is the tool's existing trust model for `max`, `gate` and `stop`,
now carrying a spend grant (SL5, SL11). Log lines echo up to 200 characters of the CLI's own text
when the meter is unreadable, into `driver.log` and the terminal: account wording perhaps, no
credential. **Public-repo check:** `tools/leakscan.py` over the eight in-scope files: all
accepted, three older allow-markers, nothing live; `tools/secretscan.py`: clean. The diff, man
page, skills, changelog entry and commit subject name no private repo, host, client or person;
the example config's new value is a number (N8). **`/security-review`:** aimed at the in-scope
Python diff in a scratch repo whose only pending change was `instruments/ccfleet` at `88e8b129`
over its parent (this worktree has nothing pending, so the scanner's own diff was empty); I worked
its three phases myself rather than spawn its sub-tasks, because findings are formed on the review
tier only. No finding at its bar. Its exclusions (markdown, hardening, same-user files) make that
result empty for the man page, the skills and the control-file question: weigh it as nothing there.
No confirmed security finding, so no severity-and-recurrence pair is owed; SL5 says why it is a
risk and not a hole.

### Constructed cases

In-process probes drive HEAD's functions with the meter mocked or a stand-in script; command-line
probes run the real `ccfleet drain` through the suite's fake `claude` and fake queue. Files:
`<SCRATCH>/probe/p1.py`–`p4.py`, `test_probe.py`, `live.py`, `mutate.py`; exact output in the log.

| # | Case | Result |
|---|---|---|
| P1 | meter flat across starts | `within` (5%, pass 2): go, go, hold at 2 running. `finish`: go at any number running; only the ceiling bounds it. As documented. |
| P2 | meter rises between two starts | re-read on the changed (running, started) pair: stop. With nothing changed the reading stands until `METER_EVERY`. As claimed. |
| P6 | meter falls one point (35→34) | stop, "a new week". A restart stops again until the meter is back at its peak. `status` prints "-1% … used" (SL6). |
| P7 | meter at 100 | `weekly=20` counted from 90: **go**, both forms (N1). `weekly_to=100`: stop. |
| T3 | `weekly-to` at exactly the reading | stop. `within` with 34+2 against 36: go; against 35: stop. |
| P8 | `weekly=0.5` | accepted; `finish` stops at the first point of rise. |
| P10a | limit set mid-run, no earlier count | counts from then. |
| P10b | limit set mid-run on a resumed count | counted from the earlier drain: stop at once (SL7). |
| P10c | lifted with `{}`, set again | counts from the drain's first reading (SL7). |
| P11 | live file deleted, emptied, `null` | last good set stays. A duplicate JSON key: the last wins. |
| — | `check_limits` on `NaN`, `±Infinity`, `1e309`, bool, string, list, object, 0, negative, `null`, over 100 | all refused. `usd=1e308` and `pass_weekly=101` accepted (harmless). |
| — | `--limit` forms | `weekly=0.5`, `usd=$50`, `weekly=20` accepted; `usd=5%`, `weekly=$20`, `inf`, a pass key, a bare key refused. |
| — | count file | only `since`'s shape is checked: a non-string `since`, or `weekly_from`/`peak` of the wrong type: `TypeError`, a traceback; `weekly_from` 1000: "-966% … used", go (SL11). |
| P3 | `/usage` shapes against a stand-in | refused: no `all models` line (tier's present), `result` null/list/dict/number, top-level list or string, empty, a brace before the JSON, text after it, indented, ANSI-prefixed, `1000%`, `34.5%`, `<1%`, other wording. Accepted: `rc=1` or `is_error` with a good line; a model-style answer with the line on its own line (SL12); two `all models` lines (last wins). |
| D1–D4 | dollars | a cost with no `.end` counts; a log stamped before `since` does not; a resume's and a fold's logs count; a hand run still going counts at one pass. |
| D5–D6 | a log whose cost is `NaN`, or negative | `NaN`: verdict **go**, "US$nan spent"; negative subtracts (SL11). |
| C1 | restart with the reset written a minute later | "counting from", **2 more passes** on a spent 3% share (SL3). C1b: no `reset_utc`, one count per UTC day. |
| C2 | `--limit weekly=20% --limit weekly=30%` | 30, silently (SL13). |
| C3 | config `at_limit: finish`, the skill's "no more" row | ran as `finish`, ended "6% … limit 5% (OVER)" (SL13). |
| C4 | the "no more" row, no `pass_weekly` | rc 64, "…needs limits.pass_weekly…, or --at-limit finish" (SL2). |
| C5 | `usd` kept within, no `pass_usd`, no history | rc 64, names `limits.pass_usd`. As claimed. |
| C6b | a hand `ccfleet run` in the kit between two drains | counted: drain 2 opened at US$20 and exited 6. |
| C7 / C7b | three at once | `finish`: 3 started, 6% of 5%, OVER. `within`: 2 started, 4%. |
| C8 | `within`, `pass_weekly` 0.5, a pass really moves 2 | 3 started, "6% … limit 5% (OVER)" (SL2). |
| C9 | another process writes `{}` to the live file mid-run | all 10 queued passes started; no `LIMITS AT THE END` line; the lift is only in `driver.log` (SL5). |
| C10a | no room at the start | rc 6. As claimed. |
| C10b | meter unreadable after the opening, before any pass | held 246 s, five retries, then **rc 6**, "limit: weekly meter unreadable" (SL8). |
| C11 | limit tightened live to 1%, then the same command again | run 1 stopped at 2%; the restart ran at 20% again and started **9 more** (SL4). |
| C12 | `--dry-run` with an unreadable meter and no `pass_weekly` | rc 0, prints the limits line: a rehearsal does not say the real run would be refused (N6). |
| C14 | the meter falls 90→2 mid-drain | ends "a new week"; "LIMITS AT THE END: -88% of the weekly budget used…" (SL6). |

### Mutations: which tests red

Thirty-one single breakages (M1 to M32; no M10 was written), each applied to a scratch copy of
`instruments/ccfleet` at HEAD (the copy unbroken ran green first, M0), `test_ccfleet.SpendLimits`
(17 tests) run against the copy each time. M1, M2 and M3 are the three the brief names. Test names
are given without `test_`. The four survivors were then run against `Governing`, `Config` and
`HelpAndManual` as well (last column).

| # | Breakage | `SpendLimits` tests that red | Other classes |
|---|---|---|---|
| M1 | verdict ignores what is still out (running passes not held at a pass each) | 1: `what_runs_is_held_at_a_whole_pass` | not run |
| M2 | refresh never re-reads the meter after the first reading | 7: `a_meter_ceiling_counts_from_zero_not_from_the_start`, `a_meter_that_fell_is_a_new_week`, `a_restarted_drain_counts_on_and_a_fresh_one_does_not`, `the_meter_is_read_again_only_when_something_changed_or_it_is_old`, `what_runs_is_held_at_a_whole_pass`, `within_a_weekly_share_starts_only_what_fits`, `within_never_passes_the_limit` | not run |
| M3 | an unreadable count starts a fresh one | 1: `a_count_that_cannot_be_read_is_not_a_fresh_one` | not run |
| M4 | boundary: stop only when used > limit (not >=) | 1: `a_meter_ceiling_counts_from_zero_not_from_the_start` | not run |
| M5 | a fallen meter is not a new week (verdict's check off) | 1: `a_meter_that_fell_is_a_new_week` | not run |
| M6 | an unreadable meter reads as 0 | 2: `a_limit_that_cannot_be_kept_starts_nothing`, `an_unreadable_meter_holds_then_ends_the_drain` | not run |
| M7 | sessions that ended without a cost count nothing | 1: `a_session_that_never_said_its_cost_is_counted_at_a_pass` | not run |
| M8 | the count is never saved | 3: `a_count_that_cannot_be_read_is_not_a_fresh_one`, `a_limit_set_mid_run_counts_from_then`, `a_restarted_drain_counts_on_and_a_fresh_one_does_not` | not run |
| M9 | a limit with no room exits 0, not 6 | 2: `a_meter_ceiling_counts_from_zero_not_from_the_start`, `a_restarted_drain_counts_on_and_a_fresh_one_does_not` | not run |
| M11 | a drain begins though the meter cannot be read | 1: `a_limit_that_cannot_be_kept_starts_nothing` | not run |
| M12 | --limit-fresh is ignored (always counts on) | 2: `a_count_that_cannot_be_read_is_not_a_fresh_one`, `a_restarted_drain_counts_on_and_a_fresh_one_does_not` | not run |
| M13 | the meter is re-read by age only, not when a pass started or ended | 7: `a_meter_ceiling_counts_from_zero_not_from_the_start`, `a_meter_that_fell_is_a_new_week`, `a_restarted_drain_counts_on_and_a_fresh_one_does_not`, `the_meter_is_read_again_only_when_something_changed_or_it_is_old`, `what_runs_is_held_at_a_whole_pass`, `within_a_weekly_share_starts_only_what_fits`, `within_never_passes_the_limit` | not run |
| M14 | a limit set mid-run counts from the drain's start, not from then | 1: `a_limit_set_mid_run_counts_from_then` | not run |
| M15 | the dollar count ignores where the count began | 2: `a_limit_set_mid_run_counts_from_then`, `a_session_that_never_said_its_cost_is_counted_at_a_pass` | not run |
| M16 | within behaves as finish (the fit check never fires) | 3: `a_dollar_limit_reads_no_meter_and_sums_the_sessions`, `what_runs_is_held_at_a_whole_pass`, `within_never_passes_the_limit` | not run |
| M17 | the live file is never re-read | 3: `a_limit_set_mid_run_counts_from_then`, `the_live_file_is_the_whole_set_and_a_bad_one_changes_nothing`, `what_runs_is_held_at_a_whole_pass` | not run |
| M18 | weekly counts from zero (behaves as weekly_to) | 5: `a_restarted_drain_counts_on_and_a_fresh_one_does_not`, `the_meter_is_read_again_only_when_something_changed_or_it_is_old`, `what_runs_is_held_at_a_whole_pass`, `within_a_weekly_share_starts_only_what_fits`, `within_never_passes_the_limit` | not run |
| M19 | weekly_to counts from the start (behaves as weekly) | 2: `a_meter_ceiling_counts_from_zero_not_from_the_start`, `the_live_file_is_the_whole_set_and_a_bad_one_changes_nothing` | not run |
| M20 | a dry drain applies and counts the limits | **none: all 17 pass** | none red (31 tests) |
| M21 | the live file is left behind at the end | 1: `within_a_weekly_share_starts_only_what_fits` | not run |
| M22 | a /usage with no all-models line reads as 0% used | 2: `a_limit_that_cannot_be_kept_starts_nothing`, `the_meter_command` | not run |
| M23 | a session whose launcher died (no cost, no end, not running) counts nothing | 1: `a_session_that_never_said_its_cost_is_counted_at_a_pass` | not run |
| M24 | an unreadable meter holds for ever, never ends the drain | 1: `an_unreadable_meter_holds_then_ends_the_drain` | not run |
| M25 | a bad live file lifts the limits instead of keeping the last good set | 1: `the_live_file_is_the_whole_set_and_a_bad_one_changes_nothing` | not run |
| M26 | percentages above 100 are accepted | **none: all 17 pass** | none red (31 tests) |
| M27 | --limit does not replace the config's limit (flags ignored) | 7: `a_dollar_limit_reads_no_meter_and_sums_the_sessions`, `a_dry_drain_names_the_limits_and_counts_nothing`, `a_limit_that_cannot_be_kept_starts_nothing`, `a_meter_ceiling_counts_from_zero_not_from_the_start`, `a_restarted_drain_counts_on_and_a_fresh_one_does_not`, `within_a_weekly_share_starts_only_what_fits`, `within_never_passes_the_limit` | not run |
| M28 | at the end the meter is not read again (the end line shows the last reading) | **none: all 17 pass** | none red (31 tests) |
| M29 | under usd, cost still out for running passes is ignored (out = 0 for dollars only) | 1: `a_session_that_never_said_its_cost_is_counted_at_a_pass` | not run |
| M30 | within with nothing running holds instead of ending the drain | 2: `a_dollar_limit_reads_no_meter_and_sums_the_sessions`, `within_never_passes_the_limit` | not run |
| M31 | zero, negative, NaN and infinite limits are accepted (only the type is checked) | **none: all 17 pass** | none red (31 tests) |
| M32 | an unknown limits key is accepted | 2: `a_limit_that_cannot_be_kept_starts_nothing`, `the_live_file_is_the_whole_set_and_a_bad_one_changes_nothing` | not run |

27 of 31 red at least one test; 4 survive (M20, M26, M28, M31): SL14. M1 reds one in-process
test and no command-line test, since every command-line test runs one pass at a time. M11 and
M30 red by a test timing out (the drain holds where it should end), not by an assertion.

### The standing checklist

- **V1, no claim stronger than its evidence.** Four claims are: "tapers and ends under it" (man
  477; docstring 231–232, 3035) against C8, where `run.md` 233–236 says the true thing (SL2);
  "never takes its share twice" (man 504; docstring 3041) against C1 (SL3); "a limit set mid-run
  counts from then" (ccfleet 3194, and the test of that name) against P10b (SL7); "so it reads the
  account they spend" (docstring 2988–2989) against the argv (SL12). "Calls no model, costs
  nothing" is confirmed for one CLI version and stated for all.
- **V2, re-run every recorded proof.** R1–R5. The one proof the work states as fact about the
  world, that `/usage` calls no model, I re-ran live (R5). Reproduces.
- **V3, a changed rule swept to every mirror.** Two missed: the man page's *EXIT STATUS* (SL8) and
  `skills/fleet/plan.md` step 3 (SL9). Swept and found current: `--help`, the module docstring,
  man `drain`, options, config and files, `README.md`, `run.md` steps 1, 3 and close 7, `plan.md`.
- **V4, one fact, one home.** The limits are told in the man page (the reference), the module
  docstring (the digest `--doc` prints), the class docstring, the README row, the changelog and
  the skill. That is the house's two-register shape, and I found no second *source*: the copies
  agree with each other except where SL2's "ends under" and the skill's "not a guarantee" differ.
- **V5, no internal contradiction.** That one (SL2). Also `--help`'s "from now" beside "a
  restarted drain counts on" (true together only for a first run; the changelog says both), and
  exit 6's stated meaning against C10b (SL8). Cross-references checked for the rule reached:
  `run.md` step 1 → § *A limit on the spend* (holds the table); man options → *Spend limits*
  (holds each flag's meaning); `plan.md` → `ccfleet meter` (exists, prints the meter);
  man FILES → both files (as the code names them).
- **V6, security and privacy.** Lens 4 above, with the scanner's reach stated.
- **V7, spawn provenance.** In the brief and repeated above, with the spawn prompt below. The
  off-tier orchestrator is disclosed in both; I cannot see the claim or the pointer (the item is
  barred to me until act 2), so that third disclosure is checked at reconcile.

### Findings

Severity, then class (`REVIEW.md` § *When a finding is fixed before use*): an **issue** is shown
happening by a probe here; a **risk** is not. Findings on `skills/` are doctrine by function: the
principal rules (rule 3). Nothing is applied by this pass. Counsel is labelled and sits beneath.

**SL1 — MODERATE — risk. The limit reads one of two weekly meters, and nobody asked which one
"the weekly budget" is.** `/usage` prints `Current week (all models)` and, beside it, a weekly
meter for the review tier alone (R5, live; the suite's own fixture text has both lines).
`METER_ALL = "all models"` (ccfleet 2935) is the only one read (3211); the tier's is parsed and
dropped. A drain's reviewers run on that tier, so their spend moves both meters, at rates I could
not see. If the tier's meter is the tighter, a drain "held to 20%" can run it to its end while
the limit still reads room; the passes then die on a usage limit, which is the old stop (three
unclean ends), not this one. The drain's opening and closing lines never print the tier's meter;
only `ccfleet meter` does. Neither the man page nor `run.md` says a second meter exists.
*Evidence that would raise it:* both meters read before and after one real pass. *Criterion:* lens
1, a load-bearing assumption named and not established; V1 does not apply (nothing is claimed).
> Counsel: his to say which meter his words mean. If either may bind, the cheap form is a limit
> that names its meter and an opening line that prints both.

**SL2 — MODERATE — issue (C4, C8), on the tool and the skill. "No more" rests on `pass_weekly`,
and nothing says where that number comes from.** (a) `run.md`'s row for "up to 20% of the weekly
budget, no more" is `--limit weekly=20%`; on a config without `limits.pass_weekly` that command
is refused, rc 64 (C4), and `run.md` never mentions `pass_weekly`. The refusal's own words offer
"or --at-limit finish", his *other* form, to a session whose rule 1 says a mechanical choice
takes the sensible default. (b) The number is "yours to measure" (docstring 234; man 484–486; the
example config says "measure it, err high" and ships `1.5`), on a meter that shows whole percent
for the whole account, with no instrument that records a reading per pass: the driver log holds
the meter at the opening, at the end and when it cannot be read. (c) One number stands for passes
whose cost varies; dollars default to the dearest past pass, the meter has no such floor. (d) With
a low one the drain ends over (C8), and the man page and docstrings say flatly that `within`
"tapers and ends under it" where the skill says "not a guarantee" (V1, V5). *Criterion:* lens 1
(A5), lens 2, V1.
> Counsel: the skill row should carry `pass_weekly`'s source and forbid `finish` as a fallback;
> the drain could log the meter at each start and end, which is the measurement.

**SL3 — MODERATE — issue (C1). "Never takes its share twice" holds only while the reset is
written the same way.** The count sits beside the launched list (ccfleet 3060), whose name is the
resolved `reset_utc` text, or the UTC day when no reset is set (3461–3470). Two runs of one
command with the reset written a minute apart: the second opened "counting from" and started two
more passes on a spent share. With no `reset_utc`, every UTC day is a new count (C1b). The only
tell is "counting from" where "counting on from" was due. `run.md` step 1 has each drain's session
set `reset_utc`; the man page (503–504) and the class docstring (3040–3042) state the promise with
no condition. *Criterion:* lens 2, not-holding and silent (`REVIEW.md` § *A narrowing is judged
both ways*); V1. No test reds on it: the one restart test pins the reset text.
> Counsel: key the count on something a reset typo cannot move (the meter's own reset text, which
> `e5919845` now captures, or one count file per `kit_dir` that carries its week), or refuse a
> limited drain that finds another count file younger than a week.

**SL4 — minor — issue (C11), on the skill. A limit tightened mid-drain is gone after a restart.**
`run.md` 246–247 says he changes a limit mid-drain by editing `<kit_dir>/limits`; rule 4 of the
same file says a drain is started again after a reboot. `Limits.__init__` rewrites the live file
from the command and config (3088–3089) and `close` removes it (3296–3300). C11: 20% tightened
live to 1% stopped at 2%; the same command again ran at 20% and started nine more. The tool is
honest that the file lives with the driver; the skill does not say the new figure must go on any
restart's command. *Criterion:* lens 2; V5 between two of the skill's own lines.

**SL5 — minor — risk. Anything running as the user can lift the limit, and the drain's own output
then says nothing.** `{}` in `<kit_dir>/limits` lifts every limit, by design. The file is
writable by any same-user process, the passes the drain starts among them, and `run.md`'s own
lessons say those read text others can write; `kit_denies` (1123–1131) denies reading two other
folders and no write. C9: with the file lifted mid-run all ten queued passes ran, stdout held no
`LIMITS AT THE END` line (3731 prints it only while a limit is on) and the change stood only in
`driver.log`. `run.md` close 7 has the report carry that line; absent, nothing prompts a word.
*Why a risk and not a hole:* a process that can write the file can already spend the budget
directly, so no boundary is crossed; what is lost is the trace. The man page's *THREATS* does not
name the kit's control files. *Criterion:* lens 4, design altitude.
> Counsel: print the end line whenever a limit was on at any time in the run, with each live
> change; that costs two lines and closes the silent half.

**SL6 — minor — issue (C14, P6). After the meter falls, the closing line reports a negative
spend.** `refresh` leaves the count alone on a fall (3217–3218), so `status` computes the new
reading minus the old start: "LIMITS AT THE END: -88% of the weekly budget used since the count
began, limit 20%", never `OVER`, never "unknown". `run.md` 236 says to report that line as it
stands. A restart opens with the same negative figure. *Criterion:* lens 2, V1 (a figure the tool
cannot know, printed as known).

**SL7 — minor — issue (P10b, P10c). "A limit set mid-run counts from then" is true only for a
first drain of the week that began with none.** The reset of `since` needs `not self.resumed` and
no `weekly_from` (3193). On a resumed count a mid-run 10% was judged against the earlier drain's
start and stopped at once at "50% … used"; after a lift and a re-set it counted from the drain's
first reading. Both are the tight side and loud. The claim is the code comment at 3194 and a test
name; the man page does not make it. *Criterion:* lens 2, V1.

**SL8 — minor — issue. Exit 6 is missing from the man page's *EXIT STATUS*, and means more than
it says.** `sed -n '/^\.SH EXIT STATUS/,/^\.SH ENVIRONMENT/p' instruments/man/ccfleet.1 | grep
'^\.B'` lists 0, 1, 2, 3, 4, 5 and 64, at `88e8b129` and at HEAD; nor does that section's 1 or 64
mention a limit that cannot be kept. And 6 is returned for any `limit:` stop before a pass has
ended (3769): C10b's "weekly meter unreadable" and a fallen meter both exit 6, "a spend limit left
room for no pass". *Criterion:* V3, V5.

**SL9 — minor — issue (by sweep), on skills. Two sibling texts were not swept, and one new line
asks for a sum it gives no way to do.** (a) `skills/fleet/plan.md` 111–122 still says "no
instrument reads the plan's weekly meter" and has the share worked out from two hand readings;
`ccfleet meter` reads it now. (b) `skills/review/plan.md` 119–122 says to show where a named share
of the weekly budget "falls in the ranking". The plan's estimates are dollars; turning points of
the meter into reviews needs `pass_weekly` or the fleet plan's calibration, and the line names
neither. (c) A sweep (`drive`) held to "20%" has no route. The tool says limits are `drain`'s; the
fleet skills do not say a sweep cannot be held to an amount. *Criterion:* V3, V1, lens 3.

**SL10 — minor — risk, on the skill. The `usd` row is wider than his words, and his second
example is met only where an API key pays for `ccfleet`'s own sessions.** His words: "a dollary
limit of API credits to use instead of a % of weekly budget". `run.md` 231 maps "up to $50" to
`--limit usd=50` with no condition; 240–243 then say truly that this is his money only where a
key or credit pays, and that a separate credit route "keeps its own cap: set that cap from his
words". So on a subscription the row holds the drain to a notional US$50 he did not ask about,
and the credits he did name are capped by nothing this delta built. The item is ticked done.
Whether its record says the credit route is left open is behind the bar until act 2. *Criterion:*
lens 1 (A9), lens 3.
> Counsel: condition the row ("where a key or credit pays for these sessions"), and say in one
> line which tool caps the credit route.

**SL11 — minor — risk (constructed inputs). Two things that cannot be measured read as room.**
(a) `number()` (3816) takes any float, so a session log whose `total_cost_usd` is `NaN` makes the
sum `NaN` and every comparison false: verdict go, "US$nan spent" (D5); a negative cost subtracts
(D6). (b) The count file is checked for the shape of `since` only (3068): `weekly_from` 1000 reads
as "-966% … used" and go; a `since` in the future counts no dollar; a wrong type is an uncaught
`TypeError`, a traceback where the docstring promises the refusal (it does not start fresh, so
that promise holds in substance). Both files are written by the CLI and the tool; I could make
neither happen without writing the bad value myself. *Criterion:* the work's own rule, "Anything
that cannot be measured never reads as room" (3246); lens 4's control inputs.

**SL12 — minor — risk. Three ways the meter can be other than the work says, none seen live.**
(a) Sessions are launched with a copy of the user-level settings, `env` and `apiKeyHelper` kept
(`WIDENING_KEPT`, 542–553; `session_argv` 1949–1951), and with the config's `settings`; the meter
call gets neither (P3's argv: no `--settings`). Where either sets the account, sessions spend one
and the meter reads another, against "so it reads the account they spend" (2988–2989). (b) Nothing
checks that the read cost nothing: `num_turns`, `total_cost_usd` and `local_command` are all in
the answer (R5) and unread, and `rc` and `is_error` are ignored (P3). (c) The parser takes the
line from any text in `result` (P3), so a CLI that handed `/usage` to the model would be refused
only as long as the model does not echo the line. *Criterion:* lens 1 (A1, A10), lens 4, V1.

**SL13 — minor — issue (C2, C3). What the command leaves unsaid can loosen it.** (a) The same
kind twice: the last wins, with no word (`cfg["limits"].update`, 5512), so a looser second value
replaces a tighter first. `--help` says "repeatable; the first one met holds", which is about
different kinds. (b) `--at-limit` unset keeps the config's: with a standing `at_limit: finish`
the skill's "no more" row runs as `finish` and ended over (C3). The opening line does say
"at the limit: finish". *Criterion:* lens 2; for (b), the skill row (rule 3).
> Counsel: the "no more" row could pass `--at-limit within` outright.

**SL14 — minor — issue (M20, M26, M28, M31). Four breakages pass the tests, and two of them are
the value checks a limit's meaning rests on.** `test_a_limit_that_cannot_be_kept_starts_nothing`
runs eight bad `--limit` values and expects rc 64 for each, but its config has no pass cost, so
every one of those commands is refused with rc 64 for *that* whether or not the value is bad. With
`check_limits`' range test removed (M31: zero, negative, `NaN` and infinite accepted) or its cap
at 100 removed (M26), all 17 tests pass. The stake is real for `NaN`: a `NaN` limit compares false
both ways, so it would read as no limit. `test_a_dry_drain_names_the_limits_and_counts_nothing`
passes when a dry drain *does* build and count the limits (M20), because its command would be
refused in a real run and it does not look at the exit code. Nothing reds when the closing read
is dropped (M28). *Criterion:* `REVIEW.md` § *A narrowing is judged both ways*: a guard no test
reds on can be undone unseen; a wrong test verifies nothing.

**Notes** (no decision owed; each is a fact a later hand may want).

- **N1.** At a meter of 100% a `weekly` limit with room still says go (P7). The drain then leans
  on the old stop. With the meter in hand, 100 could end it.
- **N2.** Tests. The fake meter moves when a pass *starts*, by a fixed step, at one pass at a
  time, so no test models lag, overlap at the command line (M1 reds one in-process test and no
  command-line one) or a pass that costs other than its estimate. The fake's `/usage` shape was
  pinned to the real CLI by no test; R5 confirms it today.
- **N3.** `ccfleet status` (`e5919845`, a later delta) shows the meter and no limit in force, so
  the hourly update `run.md` step 3 now asks for says nothing of the limit. Not this delta's.
- **N4.** `FleetClose.test_ccclose_is_run_in_order_niced…` fails when the suite itself runs at
  the nice ceiling (R2). Not this delta's; a drain's reviewers are told to nice their test runs.
- **N5.** One `launched-*.txt.limits.json` is left per reset key, for good, as the launched lists
  are. Small, and nothing reads a stale one.
- **N6.** Small wording. The log's "weekly meter unreadable (6 of 5)" (the closing read, C10b);
  `run.md` 236 "the drain's last line says `OVER`" (the last line is `DRAIN EXIT`); the changelog's
  "counts on from its first start" (it is the first limited drain's *opening*, started or not);
  D9's "a session ended without its cost" for one still running; a `--dry-run` prints the limits
  and does not say the real run would be refused (C12), which is what "applies none" means.
- **N7.** Never stopping a running pass is a choice about "no more". The skill says it plainly
  and `REVIEW.md` § *A pass the allowance cuts off* already has a pause for the other choice.
  His to confirm; I found no place it was put to him in what is open to me.
- **N8.** The fixture's meter text ("resets Dec 14 at 12pm", 34% and 3%) reads like a real reading
  copied in. The reset time is in his own quoted commission, so nothing new is published. The
  example config's `pass_weekly: 1.5` is a plausible value an adopter may keep unmeasured (SL2).

### Checked and not raised

- A hand `ccfleet run`, a resume and a fold in the same kit are counted by `usd` (C6b, D2, D4).
  The man page says "the sessions logged in this `kit_dir`"; it is the cautious side.
- `finish` with a ceiling above one starts until the meter shows the limit, so it can end several
  passes over (P1, C7). Documented as "can end over".
- A meter one point down ends the drain and holds a restart until the reading is back (P6). Tight
  and loud; the CLI's meter is a fixed week, so a fall that is not a reset should not occur.
- The unseal is not called when a limit is refused at the opening (C4): the comment says the
  seal stands for the corrected command, and the suite pins it.
- Reads of the meter: after every start or end, and five-minutely otherwise (P2, P2b), as the man
  page says. A reading can be up to five minutes old only while nothing has started or ended.
- A partly written live file is refused and the last set kept (seen in C9's log).
- The meter call's working directory, environment and argv (lens 4).

### NOT RUN / NOT DONE

- **NOT RUN: how the two weekly meters move under real review spend, and whether the meter lags
  spend** (A2, A4). Each needs a real pass's spend and readings around it; a live drain and any
  spend of the review tier's budget for a probe are outside what this pass may do. SL1 and A4
  stand as risks for that reason.
- **NOT RUN: `total_cost_usd` against a real session log with subagents** (A8). The only real
  logs are in the live `kit_dir`, which is barred.
- **NOT DONE as the scanner prescribes: `/security-review`'s sub-tasks.** Worked inline, on the
  review tier, for the reason given under lens 4.
- No live write of any kind was made or needed.

### Follow-up checklist

- [ ] The principal: which weekly meter "the weekly budget" names (SL1).
- [ ] The principal: the skill findings, each after a plain-language account (rule 3): SL2 (a),
      SL4, SL9, SL10, SL13 (b); and N7's choice.
- [ ] Issues, fixed and proven before the limit is next relied on (his call under rule 3 where
      a skill is touched): SL2, SL3, SL4, SL6, SL7, SL8, SL9, SL13, SL14.
- [ ] Risks, to the board at low priority with the evidence that would raise each: SL1 (two
      readings of both meters across a pass), SL5 (a lifted limit that went unreported), SL10 (a
      "$50" run on a subscription), SL11 (a log or count file found holding such a value), SL12
      (a config whose settings set the account; a CLI version whose `/usage` shows turns or cost).
- [ ] N3 and N4 to whoever holds `status` and `close`.
- [ ] At reconcile: the claim's and the pointer's disclosure of the off-tier orchestrator (V7);
      whether the intent record says the credit route is left open (SL10); whether N7's choice was
      put to him.

### The spawn prompt (verbatim; each absolute path replaced by a named placeholder)

Quoted whole so a reader can check that the orchestrator formed no finding. I replaced every
absolute path with `<WORKTREE>` or `<REVIEW_LOG>` and changed nothing else.

~~~text
You are the cold reviewer for one rule-4 review pass in the atelier repo: board item `atelier:160/2070` (the review drain's spend limits: `ccfleet drain --limit`, `--at-limit`, `--limit-fresh`, the live `limits` file and `ccfleet meter`).

WHERE: your worktree is `<WORKTREE>`. Use absolute paths and `git -C "<WORKTREE>"` everywhere; never `cd` in a way that leaves you elsewhere (a subshell `( cd ... && ... )` for a brief line that says "cd instruments" is fine). Double-quote every path in a shell command, since a path may hold a space.

THE BRIEF: `<WORKTREE>/docs/reviews/2026-12-13-0104-drain-spend-limits-cold.md`. Read it in full first and follow it; use `docs/method/REVIEW.md` (in the worktree) for the verdict's shape, rules 1–4, the standing checklist V1–V7 and the lifecycle's method record.

START-UP READING: skip the repo's session-log step (`docs/sessions/`), whatever the repo's CLAUDE.md read order says: the log is on REVIEW.md rule 2's barred list, and the brief says so too. Do not run `ccopen`. Honour every other item on the brief's barred list until act 2. If you meet barred material anyway, disclose what.

PROVENANCE (put this in your verdict's provenance):
- Review tier: Fable, checked at selection by the drain launcher and by this orchestrator.
- You were spawned by the per-pass orchestrator, headless Opus 5.5 session 6f3f7f7e (off-tier). It holds the context partition, commits the records, forms no finding and writes no severity. It was started for this pass by drain session ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3, which wrote no brief, started no brief-writer and built none of the work under review.
- Barred-set choice: the brief bars `f19ce704` and everything it started or instructed, `89c6a853` (the brief-writer), and `02141608` with every brief-writer that sweep started. Neither this orchestrator nor the drain session is any of those, and neither was started or instructed by one. You were started and instructed by none of them.
- The principal approved this pass as part of a weekly review drain, given on 2026-12-20 at about 23:30 NZDT (widened at about 00:10 NZDT on 2026-12-21).
- Quote this spawn prompt verbatim in the provenance (or attach it as a section), and later the act-2 release message and any resume message, so a reader can check that the orchestrator formed no finding. The repo is PUBLIC: in each quoted message, replace every absolute path with a named placeholder (`<WORKTREE>` for the worktree path, `<REVIEW_LOG>` for the review log path, `<HELD_COPY>` for the held sibling's path, `<SCRATCH>` for any scratch directory), and say in the verdict that you did.

THE MODEL YOU RUN AS: state in the verdict's provenance the model you find yourself running as. If that is not Fable, stop at once, review nothing, and tell me so in your reply.

THE PARTITION: the brief's held sibling was removed from the tree on purpose. Never look for it in git history, other checkouts, scratchpads or temp directories. I release it to you after act 1 is committed.

THE REVIEW LOG: a review earns trust only if its method can be checked. Keep a running log at `<REVIEW_LOG>` (outside the repo, so it survives a reboot; create it, since it does not exist yet): each check and its result, with the exact command or file and line; each candidate finding with its evidence and the criterion that decides it; each point checked and not raised. Enough for a third party to re-run the method and reach the same verdict. Keep the wording to checks and evidence. No secrets or live captures in it. If you are ever revived mid-pass, read your own log first. Until act 2 is saved, no other session reads, edits or comments on it; at the fold I append it verbatim to the review under "Review log (reviewer, verbatim; private while the pass ran, opened at the fold)" and delete the file.

WHAT YOU MAY WRITE: the review log, throwaway probe files in your own scratch directory, and otherwise only the brief file: your act 1 below a `---` divider, an updated Status line, the file's own column width (about 100), absolute dates from `date -u`.

LIVE SYSTEMS: read-only reads only as the review needs them. A verb of unsure effect counts as a write. No live write of any kind: a check that needs one is NOT RUN, with the reason. Follow the brief's rules on clearing the inherited `CCFLEET_*` variables on every `ccfleet` call and test run, and on touching no `kit_dir` but a temporary one of your own. Allowlist fields before printing anything from a provider read, since such reads can carry credentials, and leave no captures in scratch.

LOAD: several passes run at once on this machine. Run any test suite under `nice -n 10`, one suite at a time, single process (no parallel runners), foreground with a long timeout, and prefer the targeted tests a finding needs over the whole suite. The brief's re-run lines (the full `test_ccfleet` suite included) are still owed: run them, under `nice -n 10`.

THE WHOLE REVIEW: do every part the brief and REVIEW.md ask for, in full, in both acts: each file read whole where the brief says to read it, each re-run line run, each lens and V1–V7 worked, each break-the-code probe in lens 2 done. Nothing is skipped, sampled or cut short to finish sooner. A part that truly cannot be done is named NOT DONE, with the reason, beside the verdict, never left for a reader to infer.

WHAT YOU MUST NOT DO: commit or push (I commit); open GUI apps; print a secret; write to a live system; edit any file other than the brief and your log.

PUBLIC REPO: refer to orchestrators by session id only; never write a private repo's name or path, a home path, or any personal or estate fact.

HOW TO FINISH ACT 1: once your act-1 verdict is saved in the brief, stop and reply with the overall verdict line, the tally (MAJOR count first), the brief's path, and the words "ACT 1 SAVED". Then wait: I will commit act 1 and send you the release for act 2. Act 2 (per the brief's Process section: `### Reconcile` beneath your verdict, never revising act-1 text) ends with your reply "ACT 2 SAVED".
~~~

Two departures from the spawn prompt's run rules, both disclosed above: the full suite and the
mutation runs ran detached (one process, niced, nothing else heavy beside them), because the
harness ends a foreground command at 600 s; and the first three probe files made their temporary
kit directories in the system temp directory before I pointed `TMPDIR` at scratch (all removed).

*End of act 1. Stopped here; the held sibling and the barred records are unread.*

### Reconcile

*Act 2, 2026-12-20 UTC, by the same reviewer (Fable 5.2, `claude-fable-5-2`). Nothing above this
heading was changed: act 1 stands as committed at `d947fe65`, which I checked is byte-identical
to what I wrote before opening anything.*

**Overall, restated: Sound with findings — 0 MAJOR, 3 MODERATE, 12 minor, 10 notes.** Act 1's
fourteen findings all stand. One finding (SL15, minor) and two notes (N9, N10) were formed at
reconcile and are marked so. No severity moved. The four plain answers under the verdict stand
as written.

**What act 2 opened, in order.** The held sibling, whole (97 lines: 1 set of the author's
account, 10 observations); the intent record `210/840` from its `Built` paragraph on; the queue
pointer `160/2070`, whole; the authoring session's log, whole (41 lines); the message body of
`88e8b129`; the governor item `320/980` from its `210/840` note to its end; the brief-writer's
own session record (35 lines). Then two sweeps with `coldsweep --include-barred` (disclosed, as
the tool asks), for the delta's own terms and for the two earlier orders the intent record
quotes. The first led me to passages of two sibling verdicts of this same drain, read for the
lines named below and no further: `2026-12-06-0150-drain-gate-result-keys-close-proofs-cold.md`
(DG10 to DG12) and `2026-12-06-0314-cclimitwatch-cold.md` (LW4 and its exposure note); and to
board item `210/350`'s lines on its cap. The same sweep printed one matched line each of three
other records (an older economics verdict, a queue run's session file, the brief-writer's own);
none bears on a finding. Not read: any other verdict or brief, the rest of the session log, the
authoring session's transcript.

**The release message** (verbatim; the one absolute path replaced by `<HELD_COPY>`):

~~~text
Act 1 of 160/2070 is committed and landed on main as d947fe65, so act 2 may begin now. Act 2 may now read the held sibling, this one file and no other copy: `<HELD_COPY>`. The brief's other barred records (the intent record's part from its "✅ **Built" paragraph on, the 160/2070 queue pointer, the authoring session's log, the message body of 88e8b129, and the rest of rule 2's list as the brief names it) open with it, per the brief's Process section. Append `### Reconcile` beneath your verdict in the brief and never revise act-1 text. Keep your review log going. This release message goes into your provenance verbatim, with each absolute path replaced by a named placeholder (`<HELD_COPY>` for the held sibling's path). Do not fold the sibling into the brief yourself: I do that after you finish. Same rules as before: no commit or push, no live write, edit only the brief and your log, tests under `nice -n 10`. Reply "ACT 2 SAVED" when done.
~~~

It is process only: where the sibling is, what opens with it, the shape of this section. It asks
nothing about the delta and names no finding. No resume message was sent.

**V7, the third disclosure.** The pointer's claim line (2026-12-20T12:47Z) names the off-tier
orchestrator `6f3f7f7e`, what it does and does not do, the drain session that started it, and
"one fresh Fable subagent" as reviewer. Claim, pointer and verdict now all carry it. Satisfied.

**V2 at reconcile: the author's own live check, re-run.** The session log records one: "Against
the real meter with an empty queue and nothing to start: a 20% limit opened at 0% used, and a
`weekly-to=30%` limit refused to start at a reading of 34%, exit 6." I ran the same shape: a
temporary kit, a queue that offers nothing, the real `claude` for the meter, every percentage
masked on the way out. `--limit weekly-to=1% --at-limit finish`: opened "(OVER)", ended "DRAIN
EXIT: limit: N% on the weekly meter, limit N%", nothing started. `--limit weekly=20% --at-limit
finish --limit-fresh`: opened, ended "DRAIN EXIT: queue empty". **Reproduces**, with one gap in my
own run: my masking pipe lost the two exit codes, so the 6 is read from the exit line, which is
the line C10a exited 6 on. That made six more `/usage` reads than the one the brief's optional
line speaks of; R5 had shown each costs nothing. The temporary kit is removed. See N9 for what
the run showed on the way.

**Against the author's account.**

- *"Calls no model and cost US$0 when run on 2026-12-12."* R5 agrees, eight days on, on 2.1.332.
- *"Unreadable, it never reads as room."* Holds for the meter (P3, C10b, M6, M11, M22). SL11 is
  the exception I could build, and it is in the dollar count, not the meter.
- *"So a crash cannot hand it the share twice."* True of a crash with the config untouched (the
  suite's restart test). SL3 is a restart with the reset written otherwise, or no reset set.
- *The builder's calls.* (1) A limit never kills a pass: the record grounds it in his words of
  2026-11-23, quoted there, and labels it the builder's call. That answers act 1's N7 in part: it
  was not put to him for this commission, and it rests on earlier words of his that I cannot
  check, since the sweep finds them nowhere else in the tree. (2) The share is the whole
  account's rise: as A3. (3) A restart counts on: SL3. (4) `weekly-to` from his 2026-12-06 order:
  cited in the record, not quoted, and found nowhere else in the tree. None of the four is the
  choice of *which meter*: SL1 was not among the calls the builder knew it was making.
- *"Not covered, and open elsewhere: the API-credit route."* This answers the question SL10 left
  for reconcile: the record does say so. Its "home here is `350`" is `210/350`, an open item,
  which holds a cap of its own. So his second example is not half-met in silence; it is declared
  out, with a home. SL10 stands as written for the skill's table row, which still maps "up to
  $50" to the flag with no condition.
- *"Any limit on a fleet sweep (`drive`), stay with `320/980`."* See SL15.
- *Worst failure, "the limit silently never bites", and the bug the tests caught* (the meter not
  re-read with one pass at a time). M2 and M13 are that bug put back: seven tests red on each.
  The bar's third answer, "the tests fake the meter's text and each pass's cost", is exact, and
  N2 and SL14 are what follows from it.
- *"Not checked: a real drain under a limit… How far the meter lags… is not measured."* The same
  two things are my NOT RUN. Nobody has yet seen this limit hold a real drain: the author did
  not, the brief-writer did not, and I may not. A4 and SL2 rest there.

**Against the brief-writer's ten observations.**

| # | Observation | Act 1 |
|---|---|---|
| 1 | the meter's argv names a model; a model's reply with the line would parse | SL12 (b), (c); P3 built the reply; R5 shows today's CLI does not call one. Agrees. |
| 2 | only `all models` is read; the tier's meter can run out under the limit | SL1. Agrees; formed apart (A2, from R5 and the fixture), though the lens prompt pointed there. |
| 3 | *EXIT STATUS* has no 6 | SL8, which adds that 6 is also returned for an unreadable meter (C10b). |
| 4 | each start or end runs `/usage` in the main loop, up to 120 s | True by reading (`refresh` at 3210, `METER_TIMEOUT`). **Not raised:** the cost is a late poll, never a wrong start; the live read took 5.6 s. I did not probe a slow CLI. |
| 5 | `finish` can start several passes before the meter moves | Checked and not raised (P1, C7): documented as "can end over". Agrees it may be several passes; A4. |
| 6 | a one-point fall ends the drain | Checked and not raised (P6); SL6 is what the closing line then prints. |
| 7 | unended sessions count as lost; counted but not held | D4, D9, C6b; not raised; N6 carries D9's wording. |
| 8 | the count is keyed by `reset_utc`, else the UTC day; the files are never removed | SL3 (C1 adds the changed reset text), N5. |
| 9 | the live file is rewritten at start; a mid-run limit counts from then only on a fresh count | SL4 and SL7. |
| 10 | a launched session inherits the live config's path | Outside this delta, as it says. I did inherit `CCFLEET_CONFIG` and cleared it on every call. One edge inside the delta: `ccfleet meter` run by such a session without `--config` reads through the live config; it writes nothing. |

Nine of the ten sit on ground act 1 covered; the fourth is the one I had not weighed, and I leave
it not raised with the grounds above.

**Per finding.**

- **SL1** stands, MODERATE, risk. The author's calls do not touch it. One piece of evidence
  from a sibling verdict, which I did not verify: LW4 of the `cclimitwatch` pass says all 30 real
  usage-limit stops it counted were of one limit type (`seven_day`). If that type is the
  all-models week, the meter that has bound so far is the one the limit reads. It lowers the
  odds and leaves the question: the tier's meter exists, and LW4 is the same fact seen from the
  wake-up side. The two belong in one ask to him.
- **SL2** stands, MODERATE. The author's record confirms `pass_weekly` was never measured.
- **SL3** stands, MODERATE.
- **SL4** and **SL5** stand, minor. The drain-gate pass of this same drain found the same two
  shapes on the live *gate* file, independently: DG11 ("a live tightening dies with the driver")
  and DG12 ("who may change the gate is not stated anywhere"). Three live files (`max`, `gate`,
  `limits`) share one design, and two passes have now each found it on one. The asks belong
  together.
- **SL6**, **SL7**, **SL8**, **SL9 (a) and (b)** stand, minor.
- **SL9 (c)**: act 1 said the fleet skills do not say a sweep cannot be held to an amount. That
  stands. The board did say it, and no longer holds it: SL15.
- **SL10** stands, minor, narrowed as above.
- **SL11**, **SL12**, **SL13**, **SL14** stand, minor.
- **N7** is answered in part, as above. **N8**: the session log confirms the fixture's 34% was
  the real reading that day.

**Formed at reconcile.**

**SL15 — minor — issue (by reading), formed at reconcile. The deferred "limit on a fleet sweep"
has lost its home.** The intent record closes `210/840` with "any limit on a fleet sweep
(`drive`), stay with `320/980`". `320/980` is now ticked done: its closing note (2026-12-13)
records the governor for both loops and the taper for a drain, and no spend limit for `drive`,
and `ccfleet drive` takes no `--limit` at HEAD. A sweep of the board index for a sweep item
naming a limit, budget, spend, amount or meter finds none, and nothing under `docs/roadmap`,
`skills` or `ccfleet` pairs `drive` with `--limit`. So a thing the record says is open elsewhere
is open nowhere. *Criterion:* V5 (a cross-reference is checked for the rule it reaches);
`REVIEW.md` on a deferred half ("not dropped… its own pointer").
> Counsel: one board item, or a line on `210/840` saying it is dropped and by whose word.

- **N9 (formed at reconcile).** The limit is asked only when the machine's gate would let a
  start go (ccfleet 3662–3663). In my live re-run the load was about 24 against a default gate of
  24, and a drain whose limit was already passed sat "holding starts: load …" for over five
  minutes, neither starting nor ending, until I opened its own temporary gate; then it ended at
  once on the limit. No budget is at stake, since nothing starts. A session waiting on the
  driver's exit waits, and the log says load, not limit.
- **N10 (formed at reconcile).** `--finish-by`, `Limits.pace` and `check_finish` were added to
  this same class a day after the brief pinned its delta (`c6ffe4bd`), and `320/980` records them
  `review: not warranted`. They re-read the meter on their own schedule and set how many passes
  run under a limit. I did not review them (act 1, method 2 and 4). Named so that nobody takes
  this pass as covering them.

**Follow-up checklist, as it now stands.** Act 1's list holds, with: SL15 added to the issues;
SL1 put to him beside LW4; SL4 and SL5 put to him beside DG11 and DG12; the reconcile lines of
act 1's list discharged (the orchestrator's disclosure: present; the credit route: declared out,
home `210/350`; the choice never to stop a pass: the builder's call on his earlier words).

*End of act 2. The fold of the held sibling and of the review log is the orchestrator's.*

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-20)

The text below is the brief's held sibling, `2026-12-13-0104-drain-spend-limits-cold.deferred.md`,
copied verbatim. Its brief-writer (`89c6a853`) saved it outside the repo and every worktree when
the brief was written; it was never committed. The per-pass orchestrator (headless session
6f3f7f7e, under drain session ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3) held it there unread,
released its path to the reviewer only after act 1 was committed and landed at `d947fe65`, and
folds it here after act 2 was saved. The orchestrator formed no finding and wrote no severity.

# Held sibling — `2026-12-13-0104-drain-spend-limits-cold.md` (`160/2070`)

Held back from the reviewer until act 1 is committed (`REVIEW.md` rule 1). Written 2026-12-13
UTC by headless brief-writer `89c6a853` (Opus 5.5, `atelier-5f`), started by a fleet health
sweep (orchestrator `02141608`). Off-tier: none of this is a finding or a severity; it is
material for act 2.

**Private, never folded in:** nothing below names a person, a private repo, a host or a home
path. Fold all of it in as it stands.

## Deferred — the author's account (1 set)

From the intent record `210/840`'s done note, the queue pointer `160/2070` and `88e8b129`'s
message body (read, disclosed in the brief). By session `f19ce704` (`atelier-4e`, Opus 5.5),
2026-12-12.

1. **`210/840`, spend limits on a drain.** Built: `--limit weekly=20%`, `weekly-to=85%`,
   `usd=50`; `--at-limit within` (default, a pass starts only if it fits) or `finish` (start
   until the limit, then finish what runs); neither stops a running pass. The weekly meter is
   read by `claude -p /usage`, "which calls no model and cost US$0 when run on 2026-12-12";
   `ccfleet meter` prints it. Unreadable, it "never reads as room". A restarted drain counts on
   from its first start that budget week, "so a crash cannot hand it the share twice";
   `--limit-fresh` is for a new grant.
   **The builder's calls, not his words** (as the record labels them): a limit never kills a
   pass, after his 2026-11-23 words ("Once a review is started we will finish that review"), so
   "no more" is kept by not starting one that may not fit; the weekly share is the whole
   account's rise since the drain began, since the meter does not split it by session; a
   restarted drain counts on from the first start that budget week; `weekly-to` was added beside
   his two, from his 2026-12-06 order to keep 15% back until a set hour.
   **Not covered, open elsewhere:** the API-credit route is not `ccfleet`'s (the adopter's own
   lane carries a dollar cap; home `350`); the load, heat and taper governor, and any limit on a
   fleet sweep (`drive`), stay with `320/980`.
   *Commitment:* a drain left unwatched stops at the amount the principal named. *Worst
   failure:* the limit silently never bites, and a drain meant to take 20% takes the week. "The
   build's own tests caught one such: with one pass at a time the meter was never read again."
   *Why the floor misses it:* the tests fake the meter's text and each pass's cost; the real
   text is the CLI's and can change.
   The commit body adds: the changelog's adopter action (set `limits.pass_weekly`, measured,
   erring high); `review run` and `review plan` map his words to the flags.

## Deferred — the brief-writer's observations (10)

Formed while reading the delta, before writing the brief; some shaped the lens prompts. Each is
an observation with its evidence, not a finding.

1. **The meter's argv names a model.** `read_meter` runs `claude -p /usage --model haiku
   --output-format json …` (`instruments/ccfleet`, `read_meter`). "Calls no model" holds only
   while the CLI intercepts `/usage` in print mode. A CLI that passed `/usage` to the model as a
   prompt would spend, and its free-text reply would be parsed by `METER_RX`; a reply that
   happened to contain `Current week (all models): N% used` would read as a meter. The tests
   fake the CLI, and the brief-writer did not run the real one (stand-ins only, by its
   orchestrator's rule).
2. **Only the "all models" line is consulted.** `METER_ALL = "all models"`; the parser collects
   every `Current week (<x>)` line, and the test fixture carries a `Current week (Fable)` line,
   but `Limits.refresh` reads only `found[METER_ALL]`. A drain whose passes run on a tier with
   its own weekly meter can exhaust that meter while the all-models figure is under the limit.
   Whether "20% of the weekly budget" means the all-models meter is an interpretation the code
   makes silently.
3. **The man page's EXIT STATUS section has no exit 6.** `instruments/man/ccfleet.1` §
   *EXIT STATUS* (from line 2475) lists 0, 1, 2, 3, 4, 5 and 64 at the delta's head; the man
   page's *drain* entry, `--help`, the module docstring, `instruments/README.md` and
   `CHANGELOG.md` do name 6. In the docstring's exit list, 6 sits between 4 and 5.
4. **Each start or end triggers a synchronous `claude -p /usage`.** `refresh` re-reads whenever
   `(running, started)` differs from the last reading, and `verdict` runs inside the drain's
   main loop; `METER_TIMEOUT` is 120 s. A slow CLI stalls the loop (and its polling of running
   passes) for up to two minutes per start or end.
5. **Under `finish`, the meter lags the spend.** A started pass shows on the meter only as it
   spends. With `max_concurrent` above one and a stagger of 90 s, `finish` can start several
   passes before the meter moves, so "can end over" may mean several whole passes over, not one.
   `within` covers this with one whole pass per running pass; `finish` has no such hold.
6. **A one-point fall ends the drain as "a new week".** `verdict` returns stop whenever
   `meter < peak`. A meter that dips by a point (rounding, a recalculation) would end a drain
   mid-week. Loud, not silent, but a false stop.
7. **Unended sessions not in `running` count as lost.** In `counts`, `lost = ended +
   max(0, unended - running)`: a session log in the `kit_dir` with no `.end` and no cost that is
   not one of this driver's running passes (a hand `ccfleet run`, a pass from before a restart
   still running) is counted at one `pass_usd`, and with no `pass_usd` known the drain stops
   ("a session ended without its cost"). The `usd` sum also counts every command's sessions in
   the `kit_dir` since `since` (the docstring says so), while the man page says a fold, a resume
   and a pass run by hand are "not held by a limit": counted, but not held.
8. **The count lives beside a launched list keyed by `reset_utc`, else by UTC day.**
   `launched_path` uses `launched-reset-<reset>.txt` when a reset is set, otherwise
   `launched-<YYYY-MM-DD>.txt`. With no reset configured, the "one per budget week" count is one
   per UTC day, so a drain restarted the next day starts a fresh count. The `.limits.json` files
   are not removed by anything the brief-writer found.
9. **The live file is rewritten at start and removed at end.** `Limits.__init__` always writes
   `<kit_dir>/limits` (as `{}` when no limit is on) and `close()` removes it, so an operator's
   mid-run edit lasts only for that driver, as the man page says ("while the driver runs").
   A limit set mid-run counts from then only if the count was not resumed and no meter baseline
   was taken (`reload`).
10. **The inherited environment points at the live config.** This brief-writer, launched by
    `ccfleet`, inherited `CCFLEET_CONFIG`, `CCFLEET_RESET_AT` and `CCFLEET_RESULTS_DAY`.
    `load_config` falls back to `CCFLEET_CONFIG` when `--config` is absent, so a launched session
    that runs `ccfleet meter` or a test that omits `--config` reads the live drain's config. The
    brief's re-run lines clear the variables; whether a reviewer, or any launched session, is
    warned of this elsewhere is outside this delta (it may belong to `160/2060`'s, which added
    `CCFLEET_RESET_AT`).

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

The Fable reviewer's running log, kept outside the repo while the pass ran and appended here
verbatim by the orchestrator at the fold. The file outside the repo is deleted.

# Review log: atelier 160/2070 (drain spend limits cold pass), reviewer's own, private while the pass runs

Started 2026-12-20T12:49Z (date -u). Model as found: Fable 5.2 (claude-fable-5-2), per the harness's
own statement to the reviewer. Worktree: <WORKTREE>. HEAD at start: fcab3f18.

## Start-up
- Read the brief whole (375 lines): docs/reviews/2026-12-13-0104-drain-spend-limits-cold.md.
- Did not read docs/sessions/, did not run ccopen. The harness showed five recent commit subjects
  at start (fcab3f18, dd5bfef6, e7acadd2, 465223bc, fecde462): subjects only, two of them `sessions:`
  subjects; no session file content met.
- git status: clean at start.
- Read docs/method/REVIEW.md whole (1135 lines) for rules 1-4, lenses, V1-V7, lifecycle, issue/risk.
  Verdict words: REVIEW.md lifecycle step 3 says new verdicts from 2026-12-13 use Sound / Sound with
  findings / Not ready to use; the brief (written 2026-12-13) asks PASS / PASS-WITH-FINDINGS / FAIL.
  I will give the new word and name the brief's equivalent beside it.

## Delta confirmation (2026-12-20T12:5xZ)
- `uptime`: load averages 31.91 22.92 20.12 (the brief-writer saw about 10 falling to 6). Python 3.14.6.
- `git merge-base --is-ancestor 88e8b129 HEAD` -> ancestor (no MISSING).
- `git diff --stat 88e8b129~1 88e8b129 -- <8 paths>`: 8 files, 813 insertions, 20 deletions; ccfleet 404
  changed lines, test_ccfleet.py 225. Matches the brief's size line.
- `python3 tools/coldsweep.py --root . --commit 88e8b129`: subject, stat, diff of 8 files; body not
  printed; 4 board-store files and 1 session file left out by default. Read the whole 1159-line output.
- `git log --oneline 88e8b129..HEAD -- <paths>` (subjects only): the delta HAS been moved since the
  brief was written. instruments/ccfleet: 13 later commits (2026-12-14/15), test_ccfleet.py 8,
  man page 7, README 18, example config 1, run.md 5, plan.md 0. The ones that touch the limits code:
  c6ffe4bd (320/980: adds limits.finish_by, --finish-by, Limits.pace/check_finish, check_limits takes
  finish_by), c39e3768 (490/020: read_meter now goes through claudecall.call), e5919845 (320/1150:
  read_usage split out of read_meter, METER_RX also captures "resets", status's meter cache),
  5fac0716 (ccstore). I judge the limits as they stand at HEAD fcab3f18 and name the later commit
  where a behaviour is its, not 88e8b129's.
- Read the intent record's open part by hand: lines 1-14 of 210/840 (title + the principal's commission),
  stopped before line 15 (the Built paragraph), found by `grep -n -m1` for its marker without printing it.
- DISCLOSURE (rule 2, sweep): one command used a hand-written exclusion, not coldsweep:
  `grep -rn "launched-\|limits\.json" -l . | grep -v "^./.git/\|docs/sessions\|docs/reviews\|docs/roadmap\|ROADMAP"`.
  It was `-l` (file names only) and its output named 9 files, none barred
  (docs/method/census/…, instruments/*). No barred content or barred file name was shown. Not repeated;
  sweeps from here use tools/coldsweep.py.

## Code read (HEAD fcab3f18), instruments/ccfleet
- Read whole: lines 2920-3301 (spend limits: constants, check_limits, parse_limit, read_meter, read_usage,
  spent_usd, class Limits), 3510-3771 (drain), 1959-1965 (session_env), 2112-2117 (save_json),
  3461-3470 (launched_path), 3804-3817 (read_log_json, number), 3866-3955 (pass_history),
  instruments/claudecall.py whole.
- Also read whole: skills/review/run.md (448 lines, HEAD), skills/review/plan.md (148 lines, HEAD),
  man page § Spend limits (HEAD lines 421-518), § EXIT STATUS (2861-2975), § STOPPING (2508-2546),
  instruments/test_ccfleet.py lines 1-167 and 363-470 (the fakes and EndToEnd helpers); the SpendLimits
  class is unchanged since 88e8b129 (`git diff 88e8b129 HEAD -- instruments/test_ccfleet.py` shows no hunk
  inside it; a `Governing(SpendLimits)` class was added after it by c6ffe4bd).

## Re-run ledger
- R1 `cd instruments && env -u CCFLEET_CONFIG -u CCFLEET_RESET_AT -u CCFLEET_RESULTS_DAY -u CCFLEET_BY
  nice -n 10 python3 -m unittest test_ccfleet.SpendLimits` -> Ran 17 tests in 105.163s, OK (load ~23).
  My shell DID inherit CCFLEET_CONFIG (name checked with `env | grep '^CCFLEET_' | cut -d= -f1`; value
  not printed); every ccfleet call and test run below clears the four variables.
- R2 the whole `test_ccfleet` suite: started 2026-12-20T12:56:04Z, niced, one process. The harness
  caps a foreground command at 600 s and the brief-writer saw 532 s at a third of this load, so it runs
  detached (one process, output to <SCRATCH>/full-suite.txt); only reading and light in-process probes
  ran beside it. Result recorded below when it ends.

## Sweeps (coldsweep)
- The brief's sweep line, run as written -> 311 hits over 949 files, 1162 excluded as barred. It hit
  docs/roadmap/320-…/980-… (3 lines), whose 210/840 note the brief calls the author's account: I
  filtered that file's lines out of the saved output before reading it and have not read them.
- `coldsweep … "4 queue empty|queue empty,|3 reset|reset reached|private name or unfilled|exits 4|exit 4|EXIT_EMPTY|stops on:|until the queue|spend limit"`
  (plus --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up) -> the homes of the exit
  list and stop conditions: ccfleet module docstring 456-457 (has 6), --help 5382-5383 (has 6),
  man `drain` 823-825 and 857-858 (has 6), instruments/README.md:49 (has 6), run.md 175-176 (has "a spend
  limit"). man § EXIT STATUS: `sed -n '/^\.SH EXIT STATUS/,/^\.SH ENVIRONMENT/p' | grep '^\.B'` lists
  0 1 2 3 4 5 64 only -> NO entry for 6, at 88e8b129 and at HEAD. Candidate SL (V3).
- `coldsweep … --also-exclude docs/roadmap "ccfleet drain|…drive|drain --max|weekly budget|20%"` ->
  skills/fleet/plan.md:111-122 (step 3, written 2026-12-01) still says "no instrument reads the plan's
  weekly meter" and derives a share by hand calibration; `ccfleet meter` now reads it. Candidate SL (V3/V5).
  skills/fleet/sweep.md and briefs.md run `ccfleet drive`, which takes no --limit; neither says a sweep
  cannot be held to an amount.

## Probes, in-process (HEAD's functions, meter mocked or a stand-in script; no real claude; temp kit dirs)
Files: <SCRATCH>/probe/p1.py, p2.py, p3.py, run as `env -u CCFLEET_… nice -n 10 python3 pN.py <WORKTREE>/instruments/ccfleet`.
(p1-p3 made their temp kit dirs with tempfile's default, the system temp dir, prefix `slprobe-`; I removed
all 28 afterwards and point TMPDIR at scratch from here on.)
- P1 flat meter across starts. within weekly=5 pass_weekly=2: verdict(0,0) go, (1,1) go, (2,2) hold.
  finish weekly=5: go at 0..5 running (the meter is the only brake; the ceiling bounds it). As documented.
- P2 meter 34 -> 40 between two starts: second verdict re-reads (changed (running, started)) and stops.
  P2b nothing started/ended: second call keeps the reading (34) until METER_EVERY, then stops. As claimed.
- P6 fall by one point (35 -> 34): stop, "the weekly meter fell from 35% to 34%: a new week".
  status(0) then prints "-1% of the weekly budget used since the count began, limit 20%" (a negative
  spend, never OVER). A restart while the meter is still 34 opens with that negative line and stops
  again; once the meter is back at 36 it goes. Candidate SL (end line after a fall).
- P7 meter at 100: weekly=20 counted from 90 -> go in both modes (10 used); weekly_to=100 -> stop.
- T3 weekly_to=34 at 34 -> stop; within pass 2: 34+2=36 vs limit 36 -> go; vs 35 -> stop.
- P8 weekly=0.5 finish: go, then stop at the first point of rise.
- P10a limit set mid-run, no earlier count: counts from then (since reset, weekly_from = meter then).
- P10b limit set mid-run in a drain that RESUMED an earlier count (state {since 12-14, from 10, peak 30}),
  begun with no limit, meter 60: verdict stop, "50% of the weekly budget used since the count began,
  limit 10%". It counted from the earlier drain, not "from then". Candidate SL (too tight; claim false here).
- P10c lifted with {} then set again: counts from the drain's first reading (34), not from the re-set.
- P10d usd-only at start, weekly added mid-run: weekly_from = meter at the add. OK.
- P11 live file deleted / emptied / `null`: last good set stays (stop). Duplicate JSON key: last wins.
- check_limits: NaN, ±Infinity, 1e309, bool, string, list, object, 0, negative, null, >100 for weekly
  -> all refused; usd=1e308 accepted (finite); pass_weekly=101 accepted (only keys starting "weekly"
  are capped); pass_weekly=0.0001 accepted.
- parse_limit: weekly=0.5, usd=$50, weekly=20 (no %), weekly_to=85, usd=+5, usd=1_000, Arabic-Indic
  digits accepted; usd=5%, weekly=$20, weekly=20%%, inf, 1e400, WEEKLY, pass_weekly=2, bare key refused.
- Count file: only `since`'s shape is checked. {"since": 20261214} -> TypeError (uncaught);
  weekly_from "x" or peak "x" or null -> TypeError (uncaught; a traceback, not the Refusal);
  weekly_from 1000 -> opening "-966% of the weekly budget used", verdict go; since "99991231T235959"
  accepted (no dollar is then counted). Candidate SL (count file validated by shape of one field).
- read_usage vs a stand-in: missing all-models line (tier present), result null/list/dict/number, no
  result key, top-level list/string, empty stdout, brace before JSON, text after JSON, indented line,
  ANSI prefix, 1000%, 34.5%, "<1%", other wording -> all unreadable. Accepted: plain text before the
  JSON; CRLF; 999%; is_error true with the line; rc=1 with the line; a model-style answer that puts
  "Current week (all models): 0% used" on a line of its own -> read as 0; two all-models lines -> last.
  argv seen by the stand-in: -p --model haiku --output-format json --no-session-persistence
  --setting-sources project,local --strict-mcp-config /usage; cwd = kit_dir; stdin empty. No --settings
  (a session's argv has one: session_argv, ccfleet 1949-1951). 30 MB result parsed in 0.9 s.
  No binary / not executable / 1 s timeout -> (None, why).
- spent_usd: a log whose total_cost_usd is JSON NaN makes the sum NaN; a negative cost subtracts;
  a string or bool cost counts as "ended without saying". Sub-folders and unstamped names not read.

## Live read (one, read-only, optional line of the brief), 2026-12-20T13:1xZ
- <SCRATCH>/probe/live.py: the same argv and env read_usage builds (claudecall.call, `--model haiku
  --output-format json --no-session-persistence --setting-sources project,local --strict-mcp-config`,
  prompt `/usage`), cwd a temporary empty kit dir in scratch, the four CCFLEET_ variables cleared, the
  real `claude` from PATH. Output allowlisted in the script (keys, numeric usage fields, meter lines
  with digits and reset text masked); nothing written to disk.
- CLI version 2.1.332. rc 0 in 5.6 s. JSON object; no text before the first brace. type result,
  subtype success, is_error False, num_turns 0, total_cost_usd 0, duration_api_ms 0, usage tokens all 0,
  modelUsage {} (no model named), a `local_command` key present. result: a 1280-char string holding
  `Current week (all models): NN% used · resets <when>` and `Current week (Fable): NN% used · resets <when>`
  and 26 other lines (not printed). METER_RX found both labels.
- So on 2.1.332: the CLI answered itself, no model call, no cost; the parser's text matches; the review
  tier has a weekly meter of its own beside "all models".
- Side effects checked: the temp kit dir was still empty (removed it); no projects folder was made for it.

## /security-review (lens 4's floor)
- Worktree clean and brief unedited at the time (`git status --short` empty). The worktree has nothing
  pending (HEAD is behind the remote mainline, no local commits), so the scanner's own diff was EMPTY.
- DISCLOSURE: the skill's injected context printed four commit messages WITH bodies (aeac3493, 266177dc,
  8e0ae587, 2d64cbfc: commits on the remote mainline ahead of my HEAD). They are records of other
  passes on other subjects (concurrency doctrine wording, a board note); one names ccfleet only to say
  it and ccopen read different load figures. None concerns 88e8b129, the spend limits or this pass.
  They steered nothing; I name them because rule 2 asks for disclosure of anything met.
- To aim the scanner at the delta I built a scratch repo (<SCRATCH>/secrev) whose base commit is
  instruments/ccfleet at 88e8b129~1 and whose only pending change is that file at 88e8b129 (393+/11-),
  and worked the skill's three phases against that diff myself. I did NOT spawn its sub-tasks: a
  sub-agent's model is not guaranteed to be the review tier, and findings are formed on that tier only.
- Result at the scanner's bar (confidence >= 0.8, its exclusions applied): no finding. argv is a list,
  no shell; claude_bin and kit_dir come from the operator's config; JSON only, no pickle/yaml/eval; the
  count and live file paths are built from kit_dir and a `safe()`d tag; nothing secret is written.
  Its exclusions (markdown, hardening, same-user files) make it blind to the man page, the skills and
  the control-file question, which lens 4 carries by hand.

## Re-run ledger, continued
- R2 result: `Ran 260 tests in 781.452s`, FAILED (failures=1), 259 pass. (217 when briefed; later commits
  added tests.) The one failure: `FleetClose.test_ccclose_is_run_in_order_niced_json_against_each_repos_checkout`,
  "AssertionError: 20 not greater than 20 : run under nice". Cause checked: this session already runs at
  niceness 10 (`python3 -c "import os; print(os.nice(0))"` -> 10), so the `nice -n 10` my run rules add
  puts the suite at 20, the ceiling, and the test's "the stub ran at a higher niceness than I do" cannot
  hold. Re-run of that one test without the extra nice (still at 10): Ran 1 test, OK. Not this delta's
  code or tests (the `close` command, 4c087911, 2026-12-01). Recorded as a note, not a finding on 88e8b129.
  The `KEPT worktree … contains modified or untracked files` line printed once, as the brief said it would.
- R3 the stand-in kit (<SCRATCH>/standin: a claude stand-in printing {"type":"result","result":<meter text>},
  config with kit_dir, repos_root, worktrees_root, default_model, claude_bin):
  `meter` -> "week (all models): 34% used" / "week (Fable): 3% used", rc=0; with "Please log in" ->
  "unreadable: claude /usage shows no weekly budget: 'Please log in'", rc=1;
  `drain --limit weekly=150% --dry-run` -> "--limit takes weekly=20%, weekly-to=85% or usd=50, not 'weekly=150%'", rc=64;
  `drain --limit bogus=1 --dry-run` -> same refusal naming 'bogus=1', rc=64. All as the brief observed.
- `python3 tools/checklist.py --brief <brief> --commit 88e8b129`: 7 shared lines, 0 local, 2 brief sections
  (checked first that it reads the commit with `--name-only --format=`, so no body is printed).

## Probes, dollars (<SCRATCH>/probe/p4.py, TMPDIR in scratch)
- D1 cost 10 (ended) + cost 7 (no .end) counted, 400 stamped before `since` not: (17.0, 0, 0).
- D2 a resume log (3) and a fold log (2) in the kit are counted too: 22.0.
- D3 within usd=50 pass 15: 22 spent, 0 running -> go; 1 running (52) -> hold.
- D4 a hand run still going in the same kit, drain running 0: counted as spent at one pass (37.0);
  with one drain pass running whose log is not there yet, it is taken for that pass (22.0 + 15 out).
- D5 a log whose total_cost_usd is JSON NaN: counts -> used nan; verdict -> ('go', ''); status "US$nan spent".
  A cost that cannot be a number of dollars reads as room. Candidate SL.
- D6 a negative cost subtracts: 60 + (-30) = 30 -> go under usd=50.
- D7 Infinity -> stop. D8 finish, no pass_usd, no history, one ended without cost -> stop (as documented).
- D9 finish, no pass_usd, no history, ANOTHER session merely running in the kit, drain running 0 -> stop,
  "a session ended without its cost…" (it has not ended).

## Probes, command line (<SCRATCH>/probe/test_probe.py: a subclass of the suite's SpendLimits, so the real
## `ccfleet drain` runs against the suite's fake claude and fake queue in a temp kit). 18 probes, all ran.
- C1 two runs of `drain --limit weekly=3% --at-limit finish`, reset_utc "2999-01-01T00:00" then
  "2999-01-01T00:01": run 1 started 2 (limit met); run 2 opened "counting from" (not "counting on") and
  started 2 MORE. Two count files in the kit, one per reset text. The share was taken twice. Candidate SL.
- C1b with no reset_utc the launched list (so the count) is per UTC day: launched-2026-12-15.txt / -16.txt.
- C2 `--limit weekly=20% --limit weekly=30% --dry-run` -> rc 0, `DRY limits: {"weekly": 30.0}`; no warning.
- C3 config limits {at_limit: finish, pass_weekly: 2} + the skill's "no more" row (`--limit weekly=5%`):
  opened "at the limit: finish", started 3, ended "6% … limit 5% (OVER)". Candidate SL (skill row).
- C4 the same row on a config with no pass_weekly: rc 64, "a weekly limit kept within needs
  limits.pass_weekly (what one pass costs), or --at-limit finish"; nothing started; seal left standing.
- C5 `--limit usd=50` with no pass_usd and no history: rc 64, names limits.pass_usd.
- C6b drain 1 (usd=25, pass 12) ran one pass (US$10); a hand `ccfleet run` in the same kit (US$10);
  drain 2 opened "US$20.00 spent … counting on" and exited 6. The hand run is counted.
- C7 finish, 3 at once, slow passes: started 3, ended 6% of 5% (OVER). The fake meter moves when a pass
  STARTS, so no test or probe through it shows lag. C7b within: started 2, ended 4%.
- C8 within with pass_weekly 0.5 while a pass really moves the meter 2: started 3, ended "6% … limit 5% (OVER)".
- C9 another process writes {} to <kit>/limits mid-run: all 10 queued passes started; stdout carries the
  opening line and "DRAIN EXIT: queue empty" and NO "LIMITS AT THE END" line; the lift is only in driver.log.
- C10a no room at the start (weekly-to=36%, meter 50): rc 6.
- C10b meter readable at the opening, unreadable from then: held 246 s, five retries a minute apart, then
  rc 6 with "DRAIN EXIT: limit: weekly meter unreadable" (log also shows a "6 of 5" from the end read).
  Exit 6 is documented as "a spend limit left room for no pass". Candidate SL (minor).
- C11 `--limit weekly=20% --at-limit finish`, tightened live to 1% -> stopped at 2% after 1 pass. The
  same command run again: "counting on", limit 20% again, started 9 more. A live tightening does not
  outlive the driver. Candidate SL.
- C12 `--dry-run` with a meter that cannot be read and no pass_weekly: rc 0, prints the limits line.
- C13 meter command: as R3.
- C14 the meter falls 90 -> 2 mid-drain: "DRAIN EXIT: limit: the weekly meter fell from 90% to 2%: a new
  week" and "LIMITS AT THE END: -88% of the weekly budget used since the count began, limit 20%".

## Mutations (started 2026-12-20T13:18Z): <SCRATCH>/probe/mutate.py copies instruments/ and skills/ to scratch,
## breaks one thing in the COPY of ccfleet (each pattern asserted to match HEAD exactly once), runs
## test_ccfleet.SpendLimits against the copy, records the reds. Results below when done.
- First attempt INVALID and discarded: the scratch copy held instruments/ and skills/ but not tools/, and
  ccfleet loads tools/filewalk.py at start, so every command-line test failed for that reason alone
  (seen at once: 10 tests red on each of the first three mutations, 30 s a run). I stopped that run by
  its task id, added tools/ to the copy and an unbroken baseline (M0) that must be green first.
- M0 baseline in the copy: Ran 17 tests, OK (three times: 85 s, 96 s, 107 s).
- 31 mutations (M1-M9, M11-M32; no M10 was written), one at a time, niced, each pattern asserted to
  match HEAD exactly once. Result files <SCRATCH>/mut-results-main.txt, -extra.txt, -others.txt; the
  per-mutation list of red tests is the table in the verdict, generated from those files by script.
  27 red at least one SpendLimits test. 4 survive, all 17 passing: M20 (a dry drain applies and counts
  the limits), M26 (percentages above 100 accepted), M28 (no closing re-read), M31 (zero, negative, NaN,
  infinite limits accepted). The four were then run against test_ccfleet.Governing, .Config and
  .HelpAndManual (31 tests): none red there either.
- Why M26 and M31 survive (checked): test_a_limit_that_cannot_be_kept_starts_nothing loops eight bad
  --limit values expecting rc 64, on a config with no pass cost; C4 and C5 show any weekly or usd limit
  kept within is refused with rc 64 on such a config, bad value or not. Why M20 survives: that test's
  command (`--limit weekly=5% --dry-run`, no pass_weekly) raises the same refusal before any file is
  written when Limits is built, and the test reads stdout and the kit folder, not the exit code.
- <SCRATCH>/probe/p5.py: a NaN limit forced past check_limits: weekly_to=50 at meter 99 -> stop;
  weekly_to=NaN at meter 99 -> ('go', ''). The stake behind M31. Candidate SL14 (tests).
- The brief's three: M1 (verdict ignores `out`) reds test_what_runs_is_held_at_a_whole_pass only (no
  command-line test, each runs one pass at a time); M2 (refresh never re-reads) reds 7; M3 (a fresh
  count on an unreadable one) reds test_a_count_that_cannot_be_read_is_not_a_fresh_one only.

## Other checks
- Which process ends a session: `grep -n "kill_group\|os.kill\|\.terminate()\|\.kill()\|send_signal" instruments/ccfleet`
  -> 2075 (the per-session time limit), 2088 (^C to the launcher), 2647 (os.kill(pid, 0), a liveness
  test). None is reached from Limits or from drain's limit stop; Watch.hung (3343-3360) gives up waiting,
  it does not kill. So neither form stops a running pass.
- Control files: kit_denies (1123-1131) denies Read of <kit>/settings and <kit>/sessions only. man THREATS
  (sed of the section, grep for limits|kit_dir|max|gate|stop file|meter|/usage) names none of the kit's
  control files and not the meter call.
- Sessions keep user-level `env` and `apiKeyHelper` (WIDENING_KEPT 542-553) through `--settings <copy>`
  (session_argv 1949-1951); read_usage passes no --settings (2991-2994; P3's argv). Candidate SL12.
- Public-repo check: `python3 tools/leakscan.py <the 8 in-scope files>` -> all accepted, nothing live,
  3 by allow-marker (email x2, nz-address x1); `python3 tools/secretscan.py <6 files>` -> clean, 4 advisory.
- Other homes of the weekly meter: board item 210/770 (not barred) records "whole-percent weekly meters"
  and "a limit shared with other surfaces", and that how the limits are metered is unverified; man
  `status` (later delta) gives "one figure per model group". skills/fleet/plan.md:111-122 as above.
- `ccfleet status` code (4653-5130) reads no <kit>/limits and prints no limit (grep for "limits" path:
  only 3059). Later delta; note N3.
- Line numbers cited in the verdict checked with sed against HEAD (ccfleet 234, 542, 1949-1951, 2935,
  2988-2989, 3035, 3041, 3060, 3068, 3088, 3193-3194, 3211, 3217, 3246, 3296, 3731, 3769, 3816, 5512;
  man 426-428, 477, 484-486, 503-504, 518; run.md 231, 233-248).

## Findings as written to the brief (act 1)
SL1 MODERATE risk (two weekly meters); SL2 MODERATE issue (pass_weekly, "no more"); SL3 MODERATE issue
(count keyed by reset text); SL4 minor issue (live tightening lost on restart); SL5 minor risk (live lift
leaves no trace); SL6 minor issue (negative closing line); SL7 minor issue (mid-run limit on a resumed
count); SL8 minor issue (EXIT STATUS lacks 6; 6 for unreadable meter); SL9 minor issue (two sibling skill
texts, sweeps); SL10 minor risk (usd row and "API credits"); SL11 minor risk (NaN cost, count file);
SL12 minor risk (meter account, no zero-cost check, forged line); SL13 minor issue (same kind twice;
config at_limit); SL14 minor issue (four surviving breakages). Notes N1-N8. Overall: Sound with
findings, 0 MAJOR, 3 MODERATE, 11 minor, 8 notes.
Not raised, with grounds: usd counting hand runs/resumes/folds (documented, cautious side); finish ending
several passes over with a ceiling above one (documented); a one-point fall ending the drain (tight, loud);
the seal standing after an opening refusal (pinned by test); meter read cadence (as documented); a partly
written live file refused (C9 log); the meter call's cwd, env, argv.

## Act 1 saved
- 2026-12-20T14:27Z: act 1 written to the brief below a `---` divider; Status line updated. Edits to the
  tree: that one file only (`git status --short` shows it alone).
- Floor scanners run over the brief after writing (read-only): reviewscan (1 brief keeps deferred material
  out), leakscan clean, secretscan clean, datescan clean, linkscan clean, attribscan clean; spellscan and
  wrapscan skip the file by their ignore lists; pathscan, when aimed at the file by name, reports
  `docs/ROADMAP-DONE.md` does not exist at two lines (the brief's own line 311 and my line 455, both
  naming the barred list; record files are outside pathscan's default scope).
- `docs/ROADMAP-DONE.md` therefore does not exist in this tree; nothing there to have read.
- Scratch: deleted the saved sweep output that held the three unread lines of the governor item.
  No live capture was ever written to disk.

## Appendix: the probe files, verbatim (so the method can be re-run)
Each takes paths as arguments; none holds a path, a secret or a capture.

### <SCRATCH>/probe/p1.py

~~~python
"""In-process probes of Limits (HEAD), meter mocked. No claude is run, no live kit touched."""
import importlib.machinery, importlib.util, json, os, sys, tempfile, shutil, time
from unittest import mock
TOOL = sys.argv[1]
sys.path.insert(0, os.path.dirname(TOOL))
ld = importlib.machinery.SourceFileLoader("ccfleet", TOOL)
cf = importlib.util.module_from_spec(importlib.util.spec_from_loader("ccfleet", ld)); ld.exec_module(cf)

def mk(meter=34, fresh=False, kit=None, launched=None, **limits):
    kit = kit or tempfile.mkdtemp(prefix="slprobe-")
    os.makedirs(os.path.join(kit, "logs"), exist_ok=True)
    cfg = {"kit_dir": kit, "limits": cf.check_limits(limits), "claude_bin": "/nonexistent/claude"}
    readings = list(meter) if isinstance(meter, list) else None
    def read(_cfg):
        v = (readings.pop(0) if len(readings) > 1 else readings[0]) if readings else meter
        return ({"all models": v}, "") if v is not None else (None, "gone")
    p = mock.patch.object(cf, "read_meter", read); p.start()
    lim = cf.Limits(cfg, launched or os.path.join(kit, "launched-x.txt"), fresh)
    lim._p, lim._kit, lim._readings = p, kit, readings
    return lim

def done(lim):
    lim._p.stop()

def show(tag, v):
    print(f"{tag}: {v}")

# P1 meter reads the same across starts (lag)
lim = mk(weekly=5, pass_weekly=2, meter=34)
show("P1 within, flat meter, verdict(0,0)", lim.verdict(0, 0))
show("P1 within, flat meter, verdict(1,1)", lim.verdict(1, 1))
show("P1 within, flat meter, verdict(2,2)", lim.verdict(2, 2))
done(lim)
lim = mk(weekly=5, at_limit="finish", meter=34)
show("P1 finish, flat meter, verdicts 0..5 running", [lim.verdict(n, n)[0] for n in range(6)])
done(lim)

# P2 meter rises between two starts with no end between
lim = mk(weekly=5, at_limit="finish", meter=[34, 34, 40])
show("P2 finish, verdict(0,0)", lim.verdict(0, 0)); show("P2 finish, after one start, meter now 40", lim.verdict(1, 1))
done(lim)
# P2b meter rises with nothing started or ended: reading stands up to METER_EVERY
lim = mk(weekly=5, at_limit="finish", meter=[34, 34, 40])
a = lim.verdict(1, 1); b = lim.verdict(1, 1)
show("P2b same (running, started) twice; second call re-read?", (a, b, lim.meter))
lim.read_at -= cf.METER_EVERY
show("P2b after METER_EVERY", (lim.verdict(1, 1), lim.meter))
done(lim)

# P6 meter falls by one point
lim = mk(weekly=20, at_limit="finish", meter=[35, 34])
show("P6 fall by one point", lim.verdict(0, 0))
show("P6 status after the fall", lim.status(0))
kit, launched = lim._kit, lim.state_path[:-len(".limits.json")]
show("P6 state on disk", open(lim.state_path).read().strip())
done(lim)
try:
    lim2 = mk(weekly=20, at_limit="finish", meter=34, kit=kit, launched=launched)
    show("P6 restart while meter still 34: opening", lim2.opening())
    show("P6 restart while meter still 34: verdict", lim2.verdict(0, 0))
    done(lim2)
except BaseException as e:
    show("P6 restart raised", repr(e))
lim3 = mk(weekly=20, at_limit="finish", meter=36, kit=kit, launched=launched)
show("P6 restart once meter is back to 36", (lim3.opening(), lim3.verdict(0, 0)))
done(lim3)

# P7 meter at 100
lim = mk(weekly=20, pass_weekly=2, meter=[90, 100])
show("P7 weekly=20 within, from 90, meter now 100", lim.verdict(0, 0))
done(lim)
lim = mk(weekly=20, at_limit="finish", meter=[90, 100])
show("P7 weekly=20 finish, from 90, meter now 100", lim.verdict(0, 0))
done(lim)
lim = mk(weekly_to=100, at_limit="finish", meter=[99, 100])
show("P7 weekly_to=100 finish, meter 100", lim.verdict(0, 0))
done(lim)

# T3 weekly-to exactly at the reading
lim = mk(weekly_to=34, at_limit="finish", meter=34)
show("T3 weekly_to=34 finish at meter 34", lim.verdict(0, 0)); done(lim)
lim = mk(weekly_to=36, pass_weekly=2, meter=34)
show("T3 weekly_to=36 within pass 2 at meter 34 (34+2=36)", lim.verdict(0, 0)); done(lim)
lim = mk(weekly_to=35, pass_weekly=2, meter=34)
show("T3 weekly_to=35 within pass 2 at meter 34 (34+2=36>35)", lim.verdict(0, 0)); done(lim)

# P8 weekly=0.5
lim = mk(weekly=0.5, at_limit="finish", meter=[34, 34, 35])
show("P8 weekly=0.5 finish", [lim.verdict(0, 0), lim.verdict(1, 1)]); done(lim)
~~~

### <SCRATCH>/probe/p2.py

~~~python
"""In-process probes 2: the live file, the count, check_limits, spent_usd, read_usage. Meter mocked or a stand-in script."""
import importlib.machinery, importlib.util, json, os, sys, tempfile, stat, traceback
from unittest import mock
TOOL = sys.argv[1]
sys.path.insert(0, os.path.dirname(TOOL))
ld = importlib.machinery.SourceFileLoader("ccfleet", TOOL)
cf = importlib.util.module_from_spec(importlib.util.spec_from_loader("ccfleet", ld)); ld.exec_module(cf)

def wr(p, t):
    with open(p, "w") as f: f.write(t)

def mk(meter=34, fresh=False, kit=None, launched=None, **limits):
    kit = kit or tempfile.mkdtemp(prefix="slprobe-")
    os.makedirs(os.path.join(kit, "logs"), exist_ok=True)
    cfg = {"kit_dir": kit, "limits": cf.check_limits(limits), "claude_bin": "/nonexistent/claude"}
    readings = list(meter) if isinstance(meter, list) else None
    def read(_cfg):
        v = (readings.pop(0) if len(readings) > 1 else readings[0]) if readings else meter
        return ({"all models": v}, "") if v is not None else (None, "gone")
    p = mock.patch.object(cf, "read_meter", read); p.start()
    try:
        lim = cf.Limits(cfg, launched or os.path.join(kit, "launched-x.txt"), fresh)
    except BaseException:
        p.stop(); raise
    lim._p, lim._kit = p, kit
    return lim

def show(tag, v): print(f"{tag}: {v}")
def attempt(tag, fn):
    try: show(tag, fn())
    except BaseException as e: show(tag + " RAISED", f"{type(e).__name__}: {e}")

# P10a: run began with none, no earlier count; limit set mid-run
lim = mk(meter=[50, 60])
show("P10a no limit", lim.verdict(2, 5))
wr(lim.path, json.dumps({"weekly": 10, "at_limit": "finish"}))
show("P10a limit set mid-run (meter 50 at set, then 60)", (lim.verdict(2, 5), lim.state))
lim._p.stop()

# P10b: an earlier drain this week left a count (from 10, peak 30); new drain begins with NO limit; limit set mid-run
kit = tempfile.mkdtemp(prefix="slprobe-"); launched = os.path.join(kit, "launched-reset-x.txt")
wr(launched + ".limits.json", json.dumps({"since": "20261214T000000", "weekly_from": 10, "peak": 30}))
lim = mk(meter=60, kit=kit, launched=launched)
show("P10b resumed, no limit now", (lim.resumed, lim.verdict(1, 1)))
wr(lim.path, json.dumps({"weekly": 10, "at_limit": "finish"}))
show("P10b limit of 10 set mid-run at meter 60", (lim.verdict(1, 1), lim.state))
lim._p.stop()

# P10c: begun with weekly=20 (from 34), lifted with {}, set again later at meter 50
lim = mk(weekly=20, at_limit="finish", meter=[34, 34, 50, 50])
show("P10c start", lim.verdict(0, 0))
wr(lim.path, "{}"); show("P10c lifted", lim.verdict(1, 1))
wr(lim.path, json.dumps({"weekly": 20, "at_limit": "finish"}))
show("P10c set again at meter 50", (lim.verdict(2, 2), lim.state))
lim._p.stop()

# P10d: begun with usd only, weekly added mid-run
lim = mk(usd=50, at_limit="finish", meter=[70, 71])
wr(lim.path, json.dumps({"usd": 50, "weekly": 5, "at_limit": "finish"}))
show("P10d usd then weekly added mid-run", (lim.verdict(0, 0), lim.state))
lim._p.stop()

# P11: live file deleted mid-run
lim = mk(weekly_to=30, at_limit="finish", meter=34)
os.remove(lim.path); show("P11 live file deleted", lim.verdict(0, 0)); lim._p.stop()
# P11b: live file emptied (zero bytes), and whitespace
lim = mk(weekly_to=30, at_limit="finish", meter=34)
wr(lim.path, ""); show("P11b live file empty", lim.verdict(0, 0))
wr(lim.path, "null"); show("P11b live file null", lim.verdict(0, 0))
wr(lim.path, '{"weekly_to": 30, "at_limit": "finish", "weekly_to": 99}'); show("P11b duplicate key, last wins", (lim.verdict(0, 0), lim.now))
lim._p.stop()

# check_limits on hostile values
for v in ("NaN", "Infinity", "-Infinity", "1e308", "1e309", "true", "false", '"20"', "[20]", '{"a":1}', "0", "-5", "100", "100.0001", "0.0001", "null"):
    try:
        d = json.loads('{"weekly": %s}' % v)
        attempt(f"check_limits weekly={v}", lambda: cf.check_limits(d))
    except ValueError as e:
        show(f"check_limits weekly={v} JSON refused", e)
for d in ({"usd": 1e308}, {"usd": float("nan")}, {"pass_usd": True}, {"pass_weekly": 101}, {"pass_weekly": 0.0001}, {"at_limit": "Within"}, {"at_limit": None}, {"at_limit": ["within"]}, {"weekly ": 20}, [], None, "x", {1: 2}):
    attempt(f"check_limits {d!r}", lambda: cf.check_limits(d))

# parse_limit forms
for t in ("weekly=0.5", "usd=$50", "weekly=20", "weekly=20%", "weekly-to=85%", "weekly_to=85", "usd=5%", "weekly=$20", "weekly=20%%", "weekly==20", "WEEKLY=20%", "weekly=1e2%", "weekly=inf", "usd=1e400", "usd=0x10", "usd= 50 ", " usd = 50", "usd=50usd", "usd=1_000", "weekly=٢٠%", "pass_weekly=2", "at_limit=finish", "usd", "=5", "usd=-0", "usd=+5"):
    attempt(f"parse_limit {t!r}", lambda: cf.parse_limit(t))

# The count file: hostile or odd contents
def count(text, **kw):
    kit = tempfile.mkdtemp(prefix="slprobe-"); launched = os.path.join(kit, "launched-reset-x.txt")
    wr(launched + ".limits.json", text)
    lim = mk(kit=kit, launched=launched, **kw)
    out = (lim.opening(), lim.verdict(0, 0), lim.state); lim._p.stop(); return out
for text in ('{"since": 20261214}', '{"since": "20261214T000000", "weekly_from": "x"}', '{"since": "20261214T000000", "peak": "x"}',
             '{"since": "20261214T000000", "weekly_from": 1000}', '{"since": "20261214T000000", "weekly_from": -1000}',
             '{"since": "20261214T000000", "weekly_from": 30, "peak": 1}', '{"since": "20261214T000000", "weekly_from": null, "peak": null}',
             '{"since": "99991231T235959"}', '{"since": "20261214T000000", "peak": 34}'):
    attempt(f"count file {text}", lambda: count(text, weekly=20, at_limit="finish", meter=34))
~~~

### <SCRATCH>/probe/p3.py

~~~python
"""Probes 3: read_usage against a stand-in `claude` (a script in scratch that prints what a file holds), and spent_usd."""
import importlib.machinery, importlib.util, json, os, sys, tempfile, time
from unittest import mock
TOOL = sys.argv[1]
sys.path.insert(0, os.path.dirname(TOOL))
ld = importlib.machinery.SourceFileLoader("ccfleet", TOOL)
cf = importlib.util.module_from_spec(importlib.util.spec_from_loader("ccfleet", ld)); ld.exec_module(cf)
def wr(p, t):
    with open(p, "w") as f: f.write(t)
def show(tag, v): print(f"{tag}: {v}")

d = tempfile.mkdtemp(prefix="slprobe-")
kit = os.path.join(d, "kit"); os.makedirs(os.path.join(kit, "logs"))
standin = os.path.join(d, "claude")
wr(standin, f"#!{sys.executable}\nimport os, sys, json\nopen(os.environ['STANDIN_ARGV'], 'w').write(json.dumps({{'argv': sys.argv[1:], 'cwd': os.getcwd(), 'stdin': sys.stdin.read()}}))\nsys.stdout.write(open(os.environ['STANDIN_OUT']).read())\nsys.stderr.write(os.environ.get('STANDIN_ERR', ''))\nsys.exit(int(os.environ.get('STANDIN_RC', '0')))\n")
os.chmod(standin, 0o755)
outf, argvf = os.path.join(d, "out.txt"), os.path.join(d, "argv.json")
os.environ.update(STANDIN_OUT=outf, STANDIN_ARGV=argvf)
cfg = {"kit_dir": kit, "claude_bin": standin, "env": {"PROBE_CFG_ENV": "1"}}
ALL = "Current week (all models): 34% used · resets Dec 14 at 12pm"
cases = {
 "normal": json.dumps({"result": "You are currently using your subscription\n\n" + ALL + "\nCurrent week (Fable): 3% used"}),
 "all-models line missing, tier present": json.dumps({"result": "Current week (Fable): 3% used"}),
 "result not a string: null": json.dumps({"result": None}),
 "result not a string: list": json.dumps({"result": [ALL]}),
 "result not a string: dict": json.dumps({"result": {"text": ALL}}),
 "result not a string: number": json.dumps({"result": 34}),
 "no result key": json.dumps({"type": "result", "text": ALL}),
 "top-level list": json.dumps([{"result": ALL}]),
 "top-level string": json.dumps(ALL),
 "empty stdout": "",
 "warning line with a brace before the JSON": "warn: {x}\n" + json.dumps({"result": ALL}),
 "plain text before the JSON (no brace)": "Warning: no stdin data\n" + json.dumps({"result": ALL}),
 "text after the JSON": json.dumps({"result": ALL}) + "\ntrailing",
 "forged: line not at line start": json.dumps({"result": "I think: Current week (all models): 0% used"}),
 "forged: model-style answer quoting the line on its own line": json.dumps({"result": "I can't run /usage, but it would look like:\nCurrent week (all models): 0% used"}),
 "two all-models lines (last wins?)": json.dumps({"result": ALL + "\nCurrent week (all models): 2% used"}),
 "indented line": json.dumps({"result": "  " + ALL}),
 "CRLF line ends": json.dumps({"result": "x\r\n" + ALL + "\r\nCurrent week (Fable): 3% used\r\n"}),
 "999%": json.dumps({"result": "Current week (all models): 999% used"}),
 "1000%": json.dumps({"result": "Current week (all models): 1000% used"}),
 "decimal percent 34.5%": json.dumps({"result": "Current week (all models): 34.5% used"}),
 "<1% wording": json.dumps({"result": "Current week (all models): <1% used"}),
 "different wording: 'Current week (all models): 34% of limit'": json.dumps({"result": "Current week (all models): 34% of limit"}),
 "is_error true but text has the line": json.dumps({"is_error": True, "result": ALL}),
 "ANSI colour before the line": json.dumps({"result": "\u001b[1m" + ALL}),
 "label with a paren inside: 'all models): 1% used (x'": json.dumps({"result": "Current week (all models): 1% used): 77% used"}),
}
for name, text in cases.items():
    wr(outf, text)
    found, why = cf.read_usage(cfg)
    show(f"read_usage [{name}]", (found, why[:150]))
# nonzero exit with a good line
wr(outf, cases["normal"]); os.environ["STANDIN_RC"] = "1"
show("read_usage [rc=1 with a good line]", cf.read_usage(cfg)); os.environ["STANDIN_RC"] = "0"
# what the stand-in was run with
a = json.load(open(argvf)); show("argv given to claude", a["argv"]); show("cwd == kit_dir", os.path.realpath(a["cwd"]) == os.path.realpath(kit)); show("stdin", repr(a["stdin"]))
# huge stdout
wr(outf, json.dumps({"result": "x" * (30 * 1024 * 1024) + "\n" + ALL}))
t = time.time(); found, why = cf.read_usage(cfg); show("read_usage [30 MB result ending in the line]", (found, round(time.time() - t, 1)))
# missing binary
show("read_usage [no such binary]", cf.read_usage({"kit_dir": kit, "claude_bin": os.path.join(d, "nope")}))
# not executable
ne = os.path.join(d, "notexec"); wr(ne, "x"); show("read_usage [not executable]", cf.read_usage({"kit_dir": kit, "claude_bin": ne}))
# timeout: stand-in that sleeps
slow = os.path.join(d, "slow"); wr(slow, "#!/bin/sh\nsleep 5\n"); os.chmod(slow, 0o755)
t = time.time(); show("read_usage [timeout 1 s]", (cf.read_usage({"kit_dir": kit, "claude_bin": slow}, timeout=1), round(time.time() - t, 1)))

# spent_usd
logs = os.path.join(kit, "logs")
def session(name, cost, ended=True, at="20990101T000000", raw=None):
    p = os.path.join(logs, f"{name}-{at}.json")
    wr(p, raw if raw is not None else (json.dumps({"total_cost_usd": cost}) if cost is not None else ""))
    if ended: wr(p + ".end", "END")
session("a", 10); session("cost-no-end", 7, ended=False); session("before", 400, at="20200101T000000")
session("string-cost", None, raw=json.dumps({"total_cost_usd": "12.5"})); session("bool-cost", None, raw=json.dumps({"total_cost_usd": True}))
session("neg-cost", None, raw=json.dumps({"total_cost_usd": -100})); session("nan-cost", None, raw='{"total_cost_usd": NaN}')
wr(os.path.join(logs, "old-name-no-stamp.json"), json.dumps({"total_cost_usd": 1000}))
wr(os.path.join(logs, "resume-alpha-010-1-20990101T000001.json"), json.dumps({"total_cost_usd": 3}))
os.makedirs(os.path.join(logs, "sub")); wr(os.path.join(logs, "sub", "x-20990101T000000.json"), json.dumps({"total_cost_usd": 5000}))
show("spent_usd since 2026", cf.spent_usd({"kit_dir": kit}, "20261214T000000"))
~~~

### <SCRATCH>/probe/p4.py

~~~python
"""Probes 4: the dollar count, piece by piece, and what a NaN or negative cost does to the verdict."""
import importlib.machinery, importlib.util, json, os, sys, tempfile
from unittest import mock
TOOL = sys.argv[1]
sys.path.insert(0, os.path.dirname(TOOL))
ld = importlib.machinery.SourceFileLoader("ccfleet", TOOL)
cf = importlib.util.module_from_spec(importlib.util.spec_from_loader("ccfleet", ld)); ld.exec_module(cf)
def wr(p, t):
    with open(p, "w") as f: f.write(t)
def show(tag, v): print(f"{tag}: {v}")
def kitdir():
    k = tempfile.mkdtemp(prefix="slprobe-"); os.makedirs(os.path.join(k, "logs")); return k
def session(kit, name, cost=None, ended=True, at="20990101T000000", raw=None):
    p = os.path.join(kit, "logs", f"{name}-{at}.json")
    wr(p, raw if raw is not None else (json.dumps({"total_cost_usd": cost}) if cost is not None else ""))
    if ended: wr(p + ".end", "END")
def lim(kit, **limits):
    cfg = {"kit_dir": kit, "limits": cf.check_limits(limits), "claude_bin": "/nonexistent"}
    l = cf.Limits(cfg, os.path.join(kit, "launched-x.txt")); l.state["since"] = "20261214T000000"; return l

k = kitdir(); session(k, "a", 10); session(k, "cost-no-end", 7, ended=False); session(k, "before", 400, at="20200101T000000")
show("D1 cost 10 ended + cost 7 with no .end + 400 before since", cf.spent_usd({"kit_dir": k}, "20261214T000000"))
session(k, "resume-alpha-010-1", 3, at="20990101T000001"); session(k, "wt-0101-in", 2, at="20990101T000002")
show("D2 plus a resume log (3) and a fold log (2)", cf.spent_usd({"kit_dir": k}, "20261214T000000"))
l = lim(k, usd=50, pass_usd=15)
show("D3 verdict within usd=50 pass 15, 22 spent, 0 running (22+15=37)", l.verdict(0))
show("D3 verdict, 1 running (22+15+15=52)", l.verdict(1))
session(k, "hand-run-still-going", None, ended=False)
show("D4 a hand run still going in the same kit, drain has 0 running: counts", l.counts(0))
show("D4 same, drain has 1 running of its own whose log is not there yet: counts", l.counts(1))

k = kitdir(); session(k, "a", 45); session(k, "nan", raw='{"total_cost_usd": NaN}')
l = lim(k, usd=50, pass_usd=15)
show("D5 45 spent + a log whose cost is NaN: counts", l.counts(0)); show("D5 verdict", l.verdict(0)); show("D5 status", l.status(0))
k = kitdir(); session(k, "a", 60); session(k, "neg", -30)
l = lim(k, usd=50, pass_usd=15)
show("D6 60 spent + a log whose cost is -30: verdict", (l.counts(0), l.verdict(0)))
k = kitdir(); session(k, "a", 45); session(k, "inf", raw='{"total_cost_usd": Infinity}')
l = lim(k, usd=50, at_limit="finish")
show("D7 cost Infinity: verdict", (l.counts(0), l.verdict(0)))

# usd finish with no pass_usd and no history, and a session with no cost
k = kitdir(); session(k, "cut", None)
l = lim(k, usd=50, at_limit="finish")
show("D8 finish, no pass_usd, no history, one ended without cost", l.verdict(0))
k = kitdir(); session(k, "other-running", None, ended=False)
l = lim(k, usd=50, at_limit="finish")
show("D9 finish, no pass_usd, another session running in the kit, drain running 0", l.verdict(0))
~~~

### <SCRATCH>/probe/p5.py

~~~python
"""Probe 5: what a NaN limit would do if check_limits let one through (the stake behind M31)."""
import importlib.machinery, importlib.util, os, sys, tempfile
from unittest import mock
TOOL = sys.argv[1]; sys.path.insert(0, os.path.dirname(TOOL))
ld = importlib.machinery.SourceFileLoader("ccfleet", TOOL)
cf = importlib.util.module_from_spec(importlib.util.spec_from_loader("ccfleet", ld)); ld.exec_module(cf)
kit = tempfile.mkdtemp(prefix="slprobe-"); os.makedirs(os.path.join(kit, "logs"))
with mock.patch.object(cf, "read_meter", lambda cfg: ({"all models": 99}, "")):
    lim = cf.Limits({"kit_dir": kit, "limits": {"weekly_to": 50, "at_limit": "finish"}, "claude_bin": "x"}, os.path.join(kit, "launched-x.txt"))
    print("weekly_to=50 at meter 99:", lim.verdict(0, 0))
    lim.now = {"weekly_to": float("nan"), "at_limit": "finish"}
    with open(lim.path, "w") as f: f.write('{"weekly_to": 50, "at_limit": "finish"}')  # keep reload from changing it back
    lim.reload = lambda: None
    print("weekly_to=NaN at meter 99 (forced past check_limits):", lim.verdict(0, 0))
~~~

### <SCRATCH>/probe/test_probe.py

~~~python
"""Command-line probes, driven through the test file's own fakes (fake claude, fake queue, temp kit).
Each `test_` prints what the real `ccfleet drain` did; the asserts only keep the probe honest about
what it set up. Run from <WORKTREE>/instruments with this folder on sys.path."""
import json, os, subprocess, sys, threading, time, unittest
import test_ccfleet as T
cf, wr, rd = T.cf, T.wr, T.rd


def note(tag, v):
    print(f"\n[{tag}] {v}", flush=True)


class Probe(T.SpendLimits):
    for _n in [n for n in dir(T.SpendLimits) if n.startswith("test_")]:
        locals()[_n] = None
    del _n

    def lines(self, r, *starts):
        return [l for l in r.stdout.splitlines() if l.startswith(starts)]

    # C1: the count is keyed by the launched list, which is keyed by the reset text
    def test_c1_count_key_follows_reset_text(self):
        args = ("drain", "--limit", "weekly=3%", "--at-limit", "finish")
        self.cfg["reset_utc"] = "2999-01-01T00:00"; self.write_cfg()
        r1 = self.cli(*args); n1 = len(self.calls())
        self.cfg["reset_utc"] = "2999-01-01T00:01"; self.write_cfg()   # the same week, a reset written one minute later
        r2 = self.cli(*args); n2 = len(self.calls())
        note("C1", f"run 1 rc={r1.returncode} started {n1}; run 2 (reset text changed by a minute) rc={r2.returncode} "
                   f"started {n2 - n1} more; opening 2: {self.lines(r2, 'limits:')}; kit files: "
                   f"{sorted(f for f in os.listdir(self.kit) if 'limits' in f)}")

    def test_c1b_no_reset_keys_by_utc_day(self):
        cfg = {"kit_dir": self.kit}
        a = cf.launched_path(cfg)
        with T.mock.patch.object(cf, "now_utc", lambda: T.dt.datetime(2026, 12, 15, 0, 5, tzinfo=T.dt.timezone.utc)):
            b = cf.launched_path(cfg)
        with T.mock.patch.object(cf, "now_utc", lambda: T.dt.datetime(2026, 12, 16, 0, 5, tzinfo=T.dt.timezone.utc)):
            c = cf.launched_path(cfg)
        note("C1b", f"no reset_utc: launched list on 12-15 {os.path.basename(b)}, on 12-16 {os.path.basename(c)}")

    # C2: the same kind given twice
    def test_c2_same_kind_twice(self):
        r = self.cli("drain", "--limit", "weekly=20%", "--limit", "weekly=30%", "--dry-run")
        note("C2", f"rc={r.returncode} {self.lines(r, 'DRY limits')} stderr={r.stderr.strip()[:200]!r}")

    # C3: config says finish; the command gives only --limit (the skill's "no more" row)
    def test_c3_config_at_limit_finish_and_no_more_row(self):
        self.cfg["limits"] = {"at_limit": "finish", "pass_weekly": 2}; self.write_cfg()
        r = self.cli("drain", "--limit", "weekly=5%")
        note("C3", f"rc={r.returncode} started {len(self.calls())}; {self.lines(r, 'limits:', 'LIMITS', 'DRAIN EXIT')}")

    # C4: the skill's "no more" row on a config with no pass_weekly
    def test_c4_no_more_row_without_pass_weekly(self):
        r = self.cli("drain", "--limit", "weekly=20%")
        note("C4", f"rc={r.returncode} started {len(self.calls())}; stderr={r.stderr.strip()[:300]!r}; "
                   f"unseal called: {os.path.exists(os.path.join(self.tmp, 'unseal.log'))}; "
                   f"kit: {sorted(os.listdir(self.kit))}")

    # C5: usd within, no pass_usd and no history
    def test_c5_usd_within_no_history(self):
        self.env["FAKE_METER"] = ""
        r = self.cli("drain", "--limit", "usd=50")
        note("C5", f"rc={r.returncode} started {len(self.calls())}; stderr={r.stderr.strip()[:300]!r}")

    # C6: a hand `ccfleet run` in the same kit_dir is counted by usd
    def test_c6_hand_run_counts_under_usd(self):
        self.env["FAKE_METER"] = ""
        self.cfg["limits"] = {"pass_usd": 12}; self.cfg["reset_utc"] = "2999-01-01T00:00"; self.write_cfg()
        r0 = self.cli("drain", "--limit", "usd=100", "--at-limit", "finish", "--max", "1")
        n0 = len(self.calls())
        # ten passes at 10 each reach 100; now a fresh week-count where hand runs come first
        note("C6a", f"drain to usd=100 finish: rc={r0.returncode} started {n0}; {self.lines(r0, 'LIMITS', 'DRAIN EXIT')}")

    def test_c6b_hand_run_between_drains(self):
        self.env["FAKE_METER"] = ""
        self.cfg["limits"] = {"pass_usd": 12}; self.cfg["reset_utc"] = "2999-01-01T00:00"; self.write_cfg()
        wr(os.path.join(self.tmp, "queue.txt"), "alpha 010/0 docs/brief.md\n")
        r1 = self.cli("drain", "--limit", "usd=25")
        time.sleep(1.1)
        h = self.cli("run", "beta", "--prompt", self.prompt)       # a hand run, same kit_dir: 10 more
        time.sleep(1.1)
        wr(os.path.join(self.tmp, "queue.txt"), "alpha 010/0 docs/brief.md\nalpha 010/1 docs/brief.md\n")
        r2 = self.cli("drain", "--limit", "usd=25")
        note("C6b", f"drain 1 rc={r1.returncode} {self.lines(r1, 'LIMITS')}; hand run rc={h.returncode}; "
                    f"drain 2 rc={r2.returncode} {self.lines(r2, 'limits:', 'LIMITS', 'DRAIN EXIT')}; sessions run {len(self.calls())}")

    # C7: finish with a ceiling above one and a meter that moves only when a pass has STARTED (the fake's
    # model), passes slow: how far past the limit the drain ends
    def test_c7_finish_with_three_at_once(self):
        self.env.update(FAKE_SLEEP="1.5")
        self.cfg["max_concurrent"] = 3; self.write_cfg()
        r = self.cli("drain", "--limit", "weekly=5%", "--at-limit", "finish")
        note("C7", f"rc={r.returncode} started {len(self.calls())}; {self.lines(r, 'LIMITS', 'DRAIN EXIT')}")

    def test_c7b_within_with_three_at_once(self):
        self.env.update(FAKE_SLEEP="1.5")
        self.cfg["max_concurrent"] = 3; self.cfg["limits"] = {"pass_weekly": 2}; self.write_cfg()
        r = self.cli("drain", "--limit", "weekly=5%")
        note("C7b", f"rc={r.returncode} started {len(self.calls())}; {self.lines(r, 'LIMITS', 'DRAIN EXIT')}")

    # C8: a pass that costs more than the estimate, kept `within`
    def test_c8_within_with_a_low_estimate(self):
        self.cfg["limits"] = {"pass_weekly": 0.5}; self.write_cfg()    # the meter really moves 2 a pass
        r = self.cli("drain", "--limit", "weekly=5%")
        note("C8", f"rc={r.returncode} started {len(self.calls())}; {self.lines(r, 'LIMITS', 'DRAIN EXIT')}")

    # C9: the live file lifted mid-run by another process
    def test_c9_live_file_lifted_mid_run(self):
        self.env.update(FAKE_SLEEP="0.8")
        live = os.path.join(self.kit, "limits")

        def lift():
            for _ in range(600):
                if os.path.exists(live):
                    time.sleep(0.3); wr(live, "{}"); return
                time.sleep(0.05)
        t = threading.Thread(target=lift); t.start()
        r = self.cli("drain", "--limit", "weekly=5%", "--at-limit", "finish")
        t.join()
        log = rd(os.path.join(self.kit, "driver.log"))
        note("C9", f"rc={r.returncode} started {len(self.calls())} of 10 queued; stdout limit lines: "
                   f"{self.lines(r, 'limits:', 'LIMITS', 'DRAIN EXIT')}; driver.log: "
                   f"{[l for l in log.splitlines() if 'limits' in l]}")

    # C10: exit codes at a limit
    def test_c10_exit_codes(self):
        wr(self.meter, "50")
        r = self.cli("drain", "--limit", "weekly-to=36%", "--at-limit", "finish")
        note("C10a", f"no room at the start: rc={r.returncode}; {self.lines(r, 'limits:', 'LIMITS', 'DRAIN EXIT')}")

    def test_c10b_meter_unreadable_after_the_start(self):
        # readable when the drain opens, unreadable from then on, before any pass has started
        self.cfg["queue"]["next"] = [self.queue, "next", "{LAUNCHED}"]; self.write_cfg()
        flag = os.path.join(self.tmp, "second")
        wrap = os.path.join(self.tmp, "claude2")
        wr(wrap, f"#!{sys.executable}\nimport os, sys\nif '/usage' in sys.argv:\n    if os.path.exists({flag!r}):\n        print('{{\"result\": \"Please log in\"}}'); sys.exit(0)\n    open({flag!r}, 'w').close()\nos.execv({self.claude!r}, [{self.claude!r}] + sys.argv[1:])\n")
        os.chmod(wrap, 0o755)
        self.cfg["claude_bin"] = wrap; self.write_cfg()
        with T.mock.patch.object(cf, "METER_RETRY", 0):
            pass
        t = time.time()
        try:
            r = subprocess.run([sys.executable, T.TOOL, "--config", self.cfgpath, "--by", "orch-1", "drain", "--limit",
                                "weekly=5%", "--at-limit", "finish"], capture_output=True, text=True, env=self.env, timeout=420)
            note("C10b", f"rc={r.returncode} after {time.time() - t:.0f} s; started {len(self.calls())}; "
                         f"{self.lines(r, 'limits:', 'LIMITS', 'DRAIN EXIT')}; log: "
                         f"{[l for l in rd(os.path.join(self.kit, 'driver.log')).splitlines() if 'meter' in l]}")
        except subprocess.TimeoutExpired:
            note("C10b", "still holding after 420 s (5 retries a minute apart were expected to end it)")

    # C11: a restart loses a live edit
    def test_c11_restart_after_a_live_tightening(self):
        self.cfg["reset_utc"] = "2999-01-01T00:00"; self.write_cfg()
        self.env.update(FAKE_SLEEP="0.8")
        live = os.path.join(self.kit, "limits")

        def tighten():
            for _ in range(600):
                if os.path.exists(live):
                    time.sleep(0.2); wr(live, json.dumps({"weekly": 1, "at_limit": "finish"})); return
                time.sleep(0.05)
        t = threading.Thread(target=tighten); t.start()
        r1 = self.cli("drain", "--limit", "weekly=20%", "--at-limit", "finish"); t.join()
        n1 = len(self.calls())
        r2 = self.cli("drain", "--limit", "weekly=20%", "--at-limit", "finish")   # the same command again
        note("C11", f"run 1 (20%, tightened live to 1%): rc={r1.returncode} started {n1}, {self.lines(r1, 'DRAIN EXIT')}; "
                    f"restart with the original command: rc={r2.returncode} started {len(self.calls()) - n1} more, "
                    f"{self.lines(r2, 'limits:', 'DRAIN EXIT')}")

    # C12: a dry drain with a limit that could not be kept
    def test_c12_dry_with_unkeepable_limit(self):
        wr(self.meter, "Please log in")
        r = self.cli("drain", "--limit", "weekly=5%", "--dry-run")
        note("C12", f"rc={r.returncode} {self.lines(r, 'DRY limits')}; stderr={r.stderr.strip()[:200]!r}")

    # C13: meter command shapes
    def test_c13_meter(self):
        r = self.cli("meter"); note("C13", f"rc={r.returncode} {r.stdout!r}")
        wr(self.meter, "Please log in"); r = self.cli("meter"); note("C13", f"rc={r.returncode} {r.stdout!r}")

    # C14: the end line when the week turned over mid-drain
    def test_c14_end_line_after_a_new_week(self):
        self.env.update(FAKE_SLEEP="1.0", FAKE_METER_STEP="0")
        wr(self.meter, "90")

        def turn():
            for _ in range(600):
                if os.path.exists(os.path.join(self.tmp, "claude.log")):
                    time.sleep(0.2); wr(self.meter, "2"); return
                time.sleep(0.05)
        t = threading.Thread(target=turn); t.start()
        r = self.cli("drain", "--limit", "weekly=20%", "--at-limit", "finish"); t.join()
        note("C14", f"rc={r.returncode} started {len(self.calls())}; {self.lines(r, 'limits:', 'LIMITS', 'DRAIN EXIT')}")


if __name__ == "__main__":
    unittest.main(verbosity=1)
~~~

### <SCRATCH>/probe/live.py

~~~python
"""One live, read-only /usage read, run exactly as ccfleet's read_usage runs it, from a temporary kit_dir.
Prints an allowlist only: no account detail, nothing kept on disk."""
import importlib.machinery, importlib.util, json, os, re, shutil, sys, time
TOOL, KIT = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.dirname(TOOL))
ld = importlib.machinery.SourceFileLoader("ccfleet", TOOL)
cf = importlib.util.module_from_spec(importlib.util.spec_from_loader("ccfleet", ld)); ld.exec_module(cf)
claude = shutil.which("claude")
print("claude on PATH:", bool(claude))
cfg = {"kit_dir": KIT, "claude_bin": claude}
t = time.time()
rc, out, err = cf.claudecall.call(
    cfg["claude_bin"], ["--model", "haiku", "--output-format", "json", "--no-session-persistence",
                        "--setting-sources", cf.SETTING_SOURCES, "--strict-mcp-config"],
    "/usage", cf.METER_TIMEOUT, cwd=cfg["kit_dir"], env=cf.session_env(cfg))
print("rc:", rc, "seconds:", round(time.time() - t, 1), "stdout bytes:", len(out), "stderr bytes:", len(err))
try:
    j = json.loads(out[out.index("{"):])
except ValueError:
    print("no JSON on stdout; first 0 chars shown (withheld)"); sys.exit(0)
print("text before the first brace:", len(out[:out.index("{")]), "chars")
print("top-level type:", type(j).__name__)
if isinstance(j, dict):
    print("keys:", sorted(j))
    for k in ("type", "subtype", "is_error", "num_turns", "total_cost_usd", "duration_ms", "duration_api_ms", "stop_reason"):
        print(f"  {k}: {j.get(k)!r}")
    u = j.get("usage")
    if isinstance(u, dict):
        print("  usage (numbers only):", {k: v for k, v in u.items() if isinstance(v, (int, float))})
    mu = j.get("modelUsage")
    print("  modelUsage:", ({k: {kk: vv for kk, vv in v.items() if isinstance(vv, (int, float))} for k, v in mu.items()} if isinstance(mu, dict) else repr(mu)))
    text = j.get("result")
    print("  result type:", type(text).__name__, "chars:", len(text) if isinstance(text, str) else None)
    if isinstance(text, str):
        for line in text.splitlines():
            if re.match(r"^Current (week|session)", line):
                print("   LINE:", re.sub(r"\d", "N", re.sub(r"resets .*", "resets <when>", line)))
            else:
                print(f"   <other line, {len(line)} chars>")
        found, why = (lambda f: f)(None), ""
        m = {mm.group(1): "N" for mm in cf.METER_RX.finditer(text)}
        print("  METER_RX labels found:", sorted(m), "| has 'all models':", cf.METER_ALL in m)
~~~

### <SCRATCH>/probe/mutate.py

~~~python
"""Mutation runs: copy instruments/ + skills/ to scratch, break one thing in the COPY of ccfleet, run the
SpendLimits class against the copy, record which tests red. The worktree is never edited.
usage: mutate.py <WORKTREE> <SCRATCH_MUT_DIR> <results.txt> [classes...] [--only M1,M2]"""
import os, re, shutil, subprocess, sys, time
W, MUT, OUT = sys.argv[1:4]
rest = sys.argv[4:]
only = None
if "--only" in rest:
    i = rest.index("--only"); only = set(rest[i + 1].split(",")); rest = rest[:i] + rest[i + 2:]
classes = rest or ["test_ccfleet.SpendLimits"]
SRC = os.path.join(W, "instruments", "ccfleet")
M = [
 ("M1 verdict ignores what is still out (running passes not held at a pass each)",
  'and used + out + one > limit:', 'and used + one > limit:'),
 ("M2 refresh never re-reads the meter after the first reading",
  'if age < (METER_RETRY if self.fails else METER_EVERY) and (self.fails or changed == self.seen):', 'if True:'),
 ("M3 an unreadable count starts a fresh one",
  '''                raise Refusal(EXIT_SETUP, f"{self.state_path}: cannot read where this week's limit began "
                                          f"counting ({e}); --limit-fresh starts a new count")''',
  '''                self.state = {}'''),
 ("M4 boundary: stop only when used > limit (not >=)", '            if used >= limit:\n                return "stop", self.line(k, used, limit)',
  '            if used > limit:\n                return "stop", self.line(k, used, limit)'),
 ("M5 a fallen meter is not a new week (verdict's check off)", '            if self.meter < self.state["peak"]:\n                return "stop"', '            if False:\n                return "stop"'),
 ("M6 an unreadable meter reads as 0", 'self.meter = found[METER_ALL] if found else None', 'self.meter = found[METER_ALL] if found else 0'),
 ("M7 sessions that ended without a cost count nothing", 'lost = ended + max(0, unended - running)', 'lost = 0'),
 ("M8 the count is never saved", '    def save(self):\n        save_json(self.state_path, self.state)', '    def save(self):\n        return'),
 ("M9 a limit with no room exits 0, not 6", '        return EXIT_LIMIT\n', '        return 0\n'),
 ("M11 a drain begins though the meter cannot be read", '            if self.needs_meter() and self.meter is None:\n                raise Refusal(EXIT_SETUP, f"the weekly meter cannot be read',
  '            if False:\n                raise Refusal(EXIT_SETUP, f"the weekly meter cannot be read'),
 ("M12 --limit-fresh is ignored (always counts on)", '        if not fresh:\n            try:\n                with open(self.state_path', '        if True:\n            try:\n                with open(self.state_path'),
 ("M13 the meter is re-read by age only, not when a pass started or ended",
  'if age < (METER_RETRY if self.fails else METER_EVERY) and (self.fails or changed == self.seen):', 'if age < (METER_RETRY if self.fails else METER_EVERY):'),
 ("M14 a limit set mid-run counts from the drain's start, not from then",
  'if began and self.on() and not self.resumed and "weekly_from" not in self.state:', 'if False:'),
 ("M15 the dollar count ignores where the count began", 'if not m or "T".join(m.groups()) < since:', 'if not m:'),
 ("M16 within behaves as finish (the fit check never fires)", '.get("at_limit", "within") == "within" and used + out + one > limit:', '.get("at_limit", "within") == "never" and used + out + one > limit:'),
 ("M17 the live file is never re-read", '    def reload(self):\n        try:', '    def reload(self):\n        return\n        try:'),
 ("M18 weekly counts from zero (behaves as weekly_to)", 'used = self.meter if k == "weekly_to" else self.meter - self.state["weekly_from"]', 'used = self.meter'),
 ("M19 weekly_to counts from the start (behaves as weekly)", 'used = self.meter if k == "weekly_to" else self.meter - self.state["weekly_from"]', 'used = self.meter - self.state["weekly_from"]'),
 ("M20 a dry drain applies and counts the limits", 'limits = None if dry else Limits(cfg, launched, limit_fresh)', 'limits = Limits(cfg, launched, limit_fresh)'),
 ("M21 the live file is left behind at the end", '    def close(self):\n        try:\n            os.remove(self.path)', '    def close(self):\n        try:\n            pass'),
 ("M22 a /usage with no all-models line reads as 0% used",
  '    if METER_ALL not in found:\n        return None, f"claude /usage shows no weekly budget: {str(text).strip()[:200]!r}"',
  '    if METER_ALL not in found:\n        return {METER_ALL: {"used_pct": 0, "resets": None}}, ""'),
 ("M23 a session whose launcher died (no cost, no end, not running) counts nothing", 'lost = ended + max(0, unended - running)', 'lost = ended'),
 ("M24 an unreadable meter holds for ever, never ends the drain", 'return ("stop" if self.fails >= METER_TRIES else "hold"), "weekly meter unreadable"', 'return "hold", "weekly meter unreadable"'),
 ("M25 a bad live file lifts the limits instead of keeping the last good set",
  '                say(self.cfg, f"limits file {self.path} refused ({e}); keeping {self.now}")\n                self.said_bad = str(e)\n            return',
  '                say(self.cfg, f"limits file {self.path} refused ({e}); keeping {self.now}")\n                self.said_bad = str(e)\n            self.now = {}\n            return'),
 ("M26 percentages above 100 are accepted", "        elif k.startswith(\"weekly\") and v > 100:", "        elif False:"),
 ("M27 --limit does not replace the config's limit (flags ignored)", '            cfg["limits"].update(parse_limit(t) for t in a.limit)', '            [parse_limit(t) for t in a.limit]'),
 ("M28 at the end the meter is not read again (the end line shows the last reading)", '            limits.read_at = None\n            limits.refresh()', '            pass'),
 ("M29 under usd, cost still out for running passes is ignored (out = 0 for dollars only)", "rows.append((k, used, self.now[k], running * (one or 0), one))", "rows.append((k, used, self.now[k], (0 if k == 'usd' else running * (one or 0)), one))"),
 ("M31 zero, negative, NaN and infinite limits are accepted (only the type is checked)", 'elif number(v) is None or not 0 < v < float("inf"):', 'elif number(v) is None:'),
 ("M32 an unknown limits key is accepted", "    if odd:\n        raise ValueError(f\"unknown key {', '.join(odd)}\")", "    if False:\n        raise ValueError(f\"unknown key {', '.join(odd)}\")"),
 ("M30 within with nothing running holds instead of ending the drain", '                if not running:\n                    return "stop", why', '                if False:\n                    return "stop", why'),
]
src = open(SRC, encoding="utf-8").read()
for name, old, new in M:
    assert src.count(old) == 1, (name, src.count(old))
if os.path.exists(MUT):
    shutil.rmtree(MUT)
os.makedirs(MUT)
shutil.copytree(os.path.join(W, "instruments"), os.path.join(MUT, "instruments"), ignore=shutil.ignore_patterns("node_modules", "__pycache__", "browser-fetch"))
shutil.copytree(os.path.join(W, "skills"), os.path.join(MUT, "skills"))
shutil.copytree(os.path.join(W, "tools"), os.path.join(MUT, "tools"), ignore=shutil.ignore_patterns("__pycache__"))
env = {k: v for k, v in os.environ.items() if not k.startswith("CCFLEET_")}
env["TMPDIR"] = os.path.join(os.path.dirname(MUT), "tmp")
os.makedirs(env["TMPDIR"], exist_ok=True)
with open(OUT, "a") as out:
    out.write(f"# classes: {' '.join(classes)}; started {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}\n")
    for name, old, new in [("M0 baseline: the copy unbroken (must be all green)", "", "")] + M:
        tag = name.split()[0]
        if only and tag not in only and tag != 'M0':
            continue
        with open(os.path.join(MUT, "instruments", "ccfleet"), "w", encoding="utf-8") as f:
            f.write(src.replace(old, new) if old else src)
        t = time.time()
        r = subprocess.run(["nice", "-n", "10", sys.executable, "-m", "unittest", *classes], cwd=os.path.join(MUT, "instruments"),
                           env=env, capture_output=True, text=True)
        bad = re.findall(r"^(FAIL|ERROR): (\S+)", r.stderr, re.M)
        tail = r.stderr.strip().splitlines()[-1] if r.stderr.strip() else ""
        ran = re.search(r"^Ran (\d+) tests", r.stderr, re.M)
        out.write(f"{name}\n    -> {'NO TEST REDS' if not bad else 'reds: ' + ', '.join(f'{k} {n}' for k, n in bad)}"
                  f"  [{ran.group(0) if ran else 'no Ran line'}; {tail}; {time.time() - t:.0f} s]\n")
        out.flush()
    out.write("# done\n")
shutil.rmtree(MUT)
~~~

# ACT 2 (reconcile)

- 2026-12-20T14:30Z: release message received from the orchestrator (quoted in the verdict's provenance,
  paths replaced). Before opening anything: `git cat-file -t d947fe65` -> commit; subject "reviews: act 1 of
  the 160/2070 cold pass on the drain's spend limits"; 1 file, 583 insertions, 2 deletions; it is on
  origin/main; `git diff --quiet d947fe65 -- <brief>` -> no difference from my working copy, so act 1 is
  committed as I wrote it. The worktree's HEAD is now d947fe65.
- Opening now, in this order: the held sibling at <HELD_COPY>; the intent record 210/840 from its Built
  paragraph on; the queue pointer 160/2070; the authoring session's log; the message body of 88e8b129;
  the governor item's 210/840 note.
- Read whole: the held sibling (97 lines; 1 set of the author's account, 10 observations); 210/840 lines
  15-42; the pointer 160/2070 (its claim line of 2026-12-20T12:47Z names the off-tier orchestrator and a
  fresh Fable subagent: V7's third disclosure is present); docs/sessions/2026-12-12-0820-drain-spend-limits.md
  (41 lines); `git log -1 --format=%B 88e8b129`; 320/980 lines 40-76; the brief-writer's session record
  docs/sessions/2026-12-13-0052-brief-160-2070-drain-spend-limits.md (35 lines).
- The author's recorded live check (session log, "Checked"): "a 20% limit opened at 0% used, and a
  weekly-to=30% limit refused to start at a reading of 34%, exit 6", against the real meter with an
  empty queue. RE-RUN (V2): a temporary kit in scratch, config with the real claude as claude_bin, a
  queue script that offers nothing (`take` is /usr/bin/false, no repo exists), governor off; output
  piped through sed so every percentage prints as N% and the stamp as <stamp>.
  `drain --limit weekly-to=1% --at-limit finish` -> "limits: N% on the weekly meter, limit N% (OVER); at
  the limit: finish; counting from <stamp>Z" / "LIMITS AT THE END: N% on the weekly meter, limit N% (OVER)"
  / "DRAIN EXIT: limit: N% on the weekly meter, limit N%".
  `drain --limit weekly=20% --at-limit finish --limit-fresh` -> opening line, "LIMITS AT THE END: N% of the
  weekly budget used since the count began, limit N%", "DRAIN EXIT: queue empty".
  Reproduces. GAP IN MY RUN: the exit codes were lost (my `${PIPESTATUS[0]}` is empty under zsh), so 6 and 4
  are read from the DRAIN EXIT lines (the same lines exited 6 in C10a and 4 by ccfleet 3765-3766).
  Six /usage reads in all (opening, first verdict, closing, twice). No session was started (kit/logs
  empty; no worktree made). The kit was removed.
- Seen on the way (N9): the first of those drains did not end for over 5 minutes. driver.log: "holding
  starts: load 23.9/22.9/24.1 …" against the default gate max_load 24. The limit is asked only after the
  gate lets a start go (ccfleet 3662-3663), so a drain already over its limit idled. I wrote a wide-open
  gate to ITS OWN temporary <kit>/gate; it ended at once on the limit. (My config also set poll_seconds
  0.2, which made that idle loop busier than a real one; it ran about 6 minutes.)
- `ls docs/roadmap | grep '^350'` -> section 350 is another subject; "its home here is 350" in 210/840 is
  item 210/350 ("An API-credit cold-pass instrument", open, index line 358), which holds a cap of its own
  (its lines 14-15, 58). So the credit route is declared out, with a home.
- 320/980 is ticked [x]; its closing note (line 52 on, 2026-12-13) records the governor for drive and
  drain and `--finish-by` for a drain, "review: not warranted", and no spend limit for drive.
  `grep -n -i sweep docs/ROADMAP.md | grep -i "limit\|budget\|spend\|amount\|meter"` -> nothing;
  `grep -rn -i "…drive.*--limit\|--limit.*drive…" docs/roadmap instruments/ccfleet skills` -> nothing;
  ccfleet usage line 154: `drive JOBS [--max N] [--serial-per-repo] [--day …] [--dry-run]`. SL15.
- `coldsweep --include-barred` (DISCLOSED in the verdict) for the delta's terms: hits outside the files
  already read, by file: 2026-12-06-0314-cclimitwatch-cold.md 3, 2026-12-06-0150-drain-gate-…-cold.md 2,
  and one line each in three other records (an older economics verdict, a queue run's session file, the
  brief-writer's record), 320/980, 320/1150, a census file, AUTONOMY.md. Read: the drain-gate verdict's
  Status and lines 876-896 (DG10-DG12) and 1526-1536; the cclimitwatch verdict's Status, 334-344, 524-536
  (LW4), 1236-1243. Nothing else of either.
- `coldsweep --include-barred "Once a review is started|keep 15% back|15% back"` -> no hit outside 210/840
  and this brief: the two earlier orders the record cites are in no other file of the tree.
- 2026-12-20T14:4xZ: `### Reconcile` appended beneath act 1; Status line updated. Check that act 1 is
  untouched: `git diff d947fe65 -- <brief> | grep '^-'` shows only the four old Status lines removed.
  Scanners over the brief: reviewscan, leakscan, secretscan, datescan, linkscan clean; attribscan flagged
  one sentence of mine in the reconcile ("His ruling on the two…"), reworded, then clean.
- Reconcile result: SL1-SL14 stand, no severity moved; SL15 (minor) and N9, N10 formed at reconcile.
  Overall: Sound with findings, 0 MAJOR, 3 MODERATE, 12 minor, 10 notes.
