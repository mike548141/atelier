# Cold review — the review drain's spend limits: `ccfleet drain --limit`, `--at-limit`, `--limit-fresh`, the live `limits` file and `ccfleet meter` (`160/2070`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2070-rule-4-cold-pass-queued-drain-spend-limits.md`
**Status:** ACT 1 SAVED, 2026-12-20 — the cold reviewer's act-1 verdict is written below (Sound
with findings: 0 MAJOR, 3 MODERATE, 11 minor, 8 notes). Act 2, the reconcile, waits on the release
of the held sibling (1 set of the author's account, 10 observations, by count). (Was: QUEUED,
2026-12-13, briefed, not started.)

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
