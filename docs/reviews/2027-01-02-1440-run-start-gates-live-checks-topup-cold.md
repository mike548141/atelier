# Top-up cold pass — a run's start gates and the parked mark: the checks the first pass did not run (`160/1780`)

**Board:** `docs/roadmap/160-doctrine-review-owed/1780-rule-4-cold-pass-queued-run-start-gates-parked-asks-work-run.md`
**Status:** QUEUED, 2027-01-02 UTC — briefed, not started; waiting on the principal's approval of
the review tier, which a drain he orders gives. No pass, no review-tier model and no cold read has
been started.

**Where it runs:** laptop only

Briefed 2027-01-02 UTC by a headless Opus 5.6 brief-writer (transcript `7ef898b3`, messaging name
`atelier-8f`), started by a fleet health sweep, writing this brief only.

Started by: c569bb71-4321-4a72-949f-63b12b8cb34e

**Pass type:** a top-up, per `docs/method/REVIEW.md` § *The lifecycle* (*A degraded pass is never
silently accepted*), of a doctrine and code cold pass. It covers only the checks the first pass did
not run, and one judgement on whether that is enough.
**The first pass:** `docs/reviews/2026-11-29-1950-run-start-gates-parked-work-run-cold.md`: its
brief, both acts of its verdict (`SG1`–`SG19`), its folded sibling and its review log, in one file.
**Tier:** Fable, the newest version there is, checked at selection by whoever takes the pass. A
session that cannot run on it stops (rule 4).
**Effort:** `high`, named before the reviewer is spawned and read back from the reviewer's own
transcript before its verdict is accepted (§ *The reviewer's effort*).
**Finding prefix:** `LT` (`LT1`, `LT2`, …; no use in the repo when this brief was written). Confirm
it is still free and say so in the verdict. `SG` stays with the first pass's own findings.

## Why a top-up is owed, and a fact to weigh

The principal picked it on 2026-12-21, an answer to options a session wrote: *"Top-up live checks
only"*. His words beside it, verbatim: *"I find your sending review work to the API that it cant
possibly do a proper job of because it requires access to infomation and the ability to run things
that the API based cant do"*. His words on any top-up, 2026-10-28: *"Include in each one an ask of
the cold reviewer to decide if the "top-up" is good enough or I should be doing a "full re-run""*.

**The item gives a reason that the record only partly bears out.** It says the first pass "ran on
the API credit lane, which cannot read live systems or run commands outside its sandbox". What the
brief-writer found:

- The pass did run on that lane: its launch prompt says so.
- It ran on this laptop, in an ordinary worktree. Its reviewer's transcript holds 88 shell calls,
  and no result in it reports a sandbox or a denied network. One call was refused, a foreground
  `sleep`. Every step is recorded at effort `high`.
- Its ledger shows live reads: `ccopen` three ways, `ccclose --json`, `uptime`, both node suites.
- It did leave checks unrun, and named them (§ *Left out, and why*, `SG15`, and the reconcile's
  answer to sibling question 3). Those are the checks below.

So the gap is real and smaller than the item says. Test this account against the file yourself: it
bears on your last judgement, and it is the brief-writer's reading, not a finding.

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

- **Authors of the work under review:** session `b95c0d98` and its Sonnet worker, and session
  `523be3be`, as the first brief lists them.
- **The first pass:** briefed by `8a554ca5` and its worker; orchestrated by a headless session
  (`9e5f66ff`) that drain session `ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3` started; reviewed by a
  Fable subagent (`claude-fable-5-2`).
- **Who wrote this brief:** `7ef898b3` (Opus 5.6). It wrote no part of the subject or the first
  pass. **Off-tier for review, disclosed: it forms no finding and writes no severity**, ran no
  review, used no Fable model, and stops after writing.
- **Barred from running, orchestrating or instructing this pass:** every session named above and
  everything it started or instructed. `ae7a4122` is barred on a second ground: it put the
  degraded-pass account on the item, which is what your last judgement tests (`REVIEW.md`, *Who may
  orchestrate it*). Also barred: `79165f65`, which corrected that account and carried the findings
  forward; and `c569bb71-4321-4a72-949f-63b12b8cb34e`, which wrote the item's review-bar note and
  started this brief-writer, with every brief-writer that sweep started. Whoever takes the pass
  checks its own id against this list and says so in the claim.
- **Who reviews:** one fresh Fable session or subagent started for this pass alone, by a session
  that passes rule 4's criterion. An off-tier orchestrator may hold the context partition and commit
  the records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (path placeholders in this public repo).
- **Contact, disclosed (rule 4):** the brief-writer's only instruction was its launch prompt: the
  item quoted, the method, the landing steps, where the held sibling goes, and a note from the
  orchestrator (that this is an ordered top-up; that its scope is the checks the first pass marked
  as not run; that it runs on the laptop; that the effort is named; that you are asked whether the
  top-up is enough). That note also repeated the item's account of the lane, tested above. No author
  session contacted it.
- ⚠️ **Brief-writer's exposure, disclosed:** the whole first-pass file; item `160/1780` whole, its
  review-bar note included; `160/2010`, `320/760`, `320/1220` and `420/080`; the code of
  `ccopen`'s load and waiting reads; the changes on the subject's paths since the first pass; the
  first pass's launch prompt by search, and its transcripts by tool name, command, effort and error.
  It ran each check below once. Its harness also loaded user-level instruction files holding private
  context this brief does not carry. What its runs returned, and every question it formed, is in
  the held sibling.

## The subject, pinned

**Pinned at `a66974cb`** (`main`, 2027-01-02). The first pass judged `84ded72b`. Confirm your tree
holds the pin and see what has moved since:

```
git merge-base --is-ancestor a66974cb HEAD; echo "exit=$?"
git log --oneline a66974cb..HEAD -- instruments/ccopen instruments/ccclose instruments/ccfleet \
  instruments/man/ccopen.1 docs/method/session-open docs/method/CONCURRENCY.md docs/roadmap/README.md
```

The second line printed nothing when this brief was written. If it prints commits, whoever takes the
pass moves the pin to its own starting `HEAD` in its claim and lists them there.

**Between the two passes**, on what these checks touch: `9cc4ced7` gave `ccopen` an eleventh read,
which has its own queued pass (`160/2300`); `2ef9f318` added one sentence to the prompt's wait and
to `CONCURRENCY.md` (a session he has put in charge of the machine's load may say start), which its
item records as his own sentence. `readLoad` and `readWaiting` did not change, and no fix for an
`SG` finding was recorded. Confirm that before you lean on a first-pass result.

## The missing checks — run these, and only these

Each is named as the first pass's file names it. For each, decide what it can show before you run
it, then say which `SG` finding or "holds" it bears on. Run from your worktree root and read exit
codes explicitly. LT-a, LT-c and LT-d do not depend on each other and may run side by side; take
LT-b's readings when nothing of yours is running.

### LT-a. "`ccopen` with its fetch: NOT RUN live (`--no-fetch` used)"

The first pass was told to make no git write, and a fetch moves the shared remote refs. A scratch
clone removes the conflict: the fetch then writes only to the clone.

```
git clone -q --no-hardlinks . "<scratchpad>/real"
git -C "<scratchpad>/real" config core.hooksPath /dev/null
git -C "<scratchpad>/real" remote set-url origin "$(git remote get-url origin)"
git -C "<scratchpad>/real" update-ref refs/remotes/origin/main HEAD~20
"<scratchpad>/real/instruments/ccopen" --root "<scratchpad>/real" --json \
  > "<scratchpad>/real.json"; echo "exit=$?"
```

Print only `fetch.state` and the `load` and `waiting` reads' data: the other reads print titles and
other sessions' details. Re-derive the 🎯 count at the ref it read.

Then the case the live board cannot show, because it has never held a park. Under your scratchpad,
make a bare remote and a clone with a generated board (`docs/ROADMAP.md` whose first line is
`<!-- GENERATED by tools/board.py -->`, and one `🎯` item in a section folder of its roadmap store).
From a second clone, push a park on that item, then an answer. In the first clone, which knows of neither, run
`ccopen --json` three ways: with `--no-fetch`, with the fetch, and in a fresh copy with the remote
made unreachable. Compare the waiting read, its status mark and the closing verdict line each time.

*Bears on:* A3, `SG1`, `SG14`, and every live count the first pass recorded.

### LT-b. "An idle-machine baseline for the load threshold: NOT RUN, the machine was never idle"

`SG15` says what is missing: the reading with sessions open and idle, and whether "quiet" can be
reached in ordinary use. The reconcile adds that load average on macOS was "not measured as a
platform question". Three parts:

1. **Now.** At several points across your pass, one reading each, with what was running:

   ```
   uptime; instruments/ccfleet status --machine --json
   ```

   It gives load, CPU use and the CPU speed limit in one reading. Ask whether the load figure and
   the CPU figure tell the same story. Take a reading with the machine idle only if it is idle by
   itself: never stop, pause or wait out another session to get one. If it never is, say so.
2. **On record.** `ccfleet` writes a load reading at every start it makes, in `driver.log` in each of
   its kit folders. Your orchestrator gives you the folders. Apply the gate's own rule to them. This
   prints counts only; those logs name repos, so print nothing else from them:

   ```
   python3 - "<kit folder>" "<kit folder>" <<'PY'
   import pathlib, re, statistics, sys
   rows = []
   for d in sys.argv[1:]:
       for line in open(pathlib.Path(d, "driver.log"), errors="replace"):
           m = re.search(r"load ([\d.]+)/([\d.]+)/([\d.]+)", line)
           if m:
               rows.append(tuple(map(float, m.groups())))
   quiet = sum(1 for _, five, fifteen in rows if five < 12 and fifteen < 12)
   print(len(rows), "readings;", quiet, "quiet by the gate; median 5m",
         statistics.median(r[1] for r in rows) if rows else None)
   PY
   ```

   Say what those readings can and cannot stand for: when they were taken, and by what.
3. **The platform.** What does the number count on this system? Use the machine's own manual
   (`man getloadavg`, `man uptime`) and your readings, not memory.

*Bears on:* `SG15`, A2, the first pass's own assumption 4, and sibling questions 1 and 3.

### LT-c. "`quotescan`: NOT RUN, it scans commit messages, whose bodies are barred"

They were barred only until that pass's act 2, and it was not run then either. The seven commits are
the five the first brief lists and the two `SG16` added:

```
for c in dae1786d 3e12a29c 8fedad63 577d3337 85da9586 222aaf8c 3386186c; do
  python3 tools/quotescan.py --root . --range "$c^..$c"; echo "$c exit=$?"; done
python3 tools/quotescan.py --selftest
```

Read the tool's docstring for what a clean exit does and does not show. Then do by hand what it
cannot: for each of those commits that changed the prompt, set the words its message quotes beside
his words on `180/220`, `180/230` and `180/250`.

*Bears on:* `SG17`, `SG19` and the reconcile's test of each prompt edit against his words.

### LT-d. "`/security-review` (V6): discharged"

The first pass discharged it because its own worktree had to stay clean. In a scratch clone it has
something to read:

```
git clone -q . "<scratchpad>/sec"; B=$(git rev-parse dae1786d^)
git -C "<scratchpad>/sec" config core.hooksPath /dev/null
git -C "<scratchpad>/sec" checkout -q --detach "$B"
git diff "$B" 85da9586 -- instruments | git -C "<scratchpad>/sec" apply --index
git -C "<scratchpad>/sec" -c commit.gpgsign=false commit -qm "scratch: the instruments delta"
git -C "<scratchpad>/sec" update-ref refs/remotes/origin/main "$B"
git -C "<scratchpad>/sec" symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/main
git -C "<scratchpad>/sec" diff --stat origin/HEAD...
```

It reads the pending diff of the folder its session is in, not a path it is given. So run it only if
your working folder is that clone, and check the diff it reports is the one above. It is review
work, so it runs on your tier, by you. If you cannot put it there, discharge it in one line with
grounds and do that read by hand on this diff: what reaches a child process, what is printed from
the environment, the board and git, against the OWASP ASVS chapter on validation and encoding. Never
run it in a tree that holds this brief or its sibling uncommitted.

*Bears on:* lens 4, `SG8`, `SG9`.

## Scope

**In:** the four checks, whatever they show about the gate, the parked mark, the withdrawal or the
rename, and the judgement on the top-up. **Out, and stated as the narrowing it is:** a fresh read of
the seven commits; the two node suites, the ten mutations and the scratch-board probes, which the
first pass ran and recorded with their results; `9cc4ced7` and `2ef9f318`, except where one changes
what a check means. Run any of these again if a missing check gives you cause, and say why. A
non-goal that fences off the risk is a finding, and so is a check the first pass left out that is
not on this list: read its file for others.

**The four lenses** apply to what the checks touch: approach (is load against the core count the
right signal, now that it can be set beside measurements?), correctness, completeness (what else did
the first pass not run?), and security and privacy (LT-d). Work V1–V7 where a check bears on one and
discharge the rest in one line.

## Load-bearing assumptions to attack

- **A1.** A session that opens with a failed or skipped fetch is not misled about what he has parked
  or answered.
- **A2.** "Quiet" is reached in ordinary use on this machine, so the gate does not hold every run for
  four hours, and "busy" means that other sessions are working it hard.
- **A3.** Every prompt edit in the seven commits rests on words of his that its message or its item
  quotes faithfully.
- **A4.** The first pass's hand read of the security surface missed nothing a second method finds.
- **A5.** The checks it named as not run are all the checks it did not run.
- **A6.** Nothing that landed between `84ded72b` and the pin makes a first-pass result out of date.

## Live access: read-only

Reads of GitHub and of this machine are allowed. No push, no change to any setting, no write to
GitHub, and no fetch in your own worktree. Every clone, remote and planted board lives under your
scratchpad and is deleted when you finish. Never write a `💤 PARKED` line outside it. Stop only
processes you started, by the process id you recorded, never by name.

**NOT RUN, and not to be run:** any live write. No check here needs one.

## The verdict

1. **Per first-pass finding, `SG1` to `SG19`:** does the new evidence **confirm**, **change** (say
   how, severity included) or **refute** it? One that no check touches is marked "untouched". Do the
   same for A1 to A5 of the first brief, which that verdict calls holding or holding in part.
2. **New findings**, `LT1` on, each with its severity (MAJOR / MODERATE / minor / note), its class
   (issue, or which kind of risk; § *When a finding is fixed before use*), its evidence and the
   criterion that decides it, and a counselled fix beneath.
3. **One overall verdict** for the first pass and the top-up together: **Sound**, **Sound with
   findings** or **Not ready to use** (§ *The lifecycle* step 3), with counts.
4. **TOP-UP SUFFICES or FULL RE-RUN OWED**, with reasons. His bar, 2026-10-28, is *"a comparable
   quality outcome as if we ran the fable review on this laptop"*. Did where the first pass ran
   limit anything beyond these checks: what it chose to probe, what it could not see, what it took
   on trust? Say whether the account above in § *Why a top-up is owed* holds. **Name the anchoring:**
   you read its verdict first, so say how far that could have shaped yours. This is your judgement
   to give and the principal's to take.

Record your method beside them: what you examined, in what order, for which check, each with its
exact command or file and line and its result, and what you left out and why.

## House rules for this run

- Your review worktree is read-only to you except for THIS file. Name it in the verdict.
- Run the worktree's own copies (`python3 tools/<x>.py`, `instruments/<x>`), never an installed tool
  by bare name. Run anything heavy under `nice -n 10`, and check `uptime` first.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo is
  PUBLIC: quote no secret, email address, home path, private repo name or estate fact, and nothing
  from another session's transcript or log but a count.
- Rule 3: the subject is doctrine by function, so every finding is the principal's to decide, and
  the pass applies nothing. The prompt is his text: counsel on it says what he might change.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it, and says whether
  the failure was shown happening or is reasoned.

**Reviewer's start-up reading:** skip the session-log and hand-up pull request steps of the repo's
read order.

**The checklist line**, run from the worktree root:

```
python3 tools/checklist.py --root . \
  --brief docs/reviews/2027-01-02-1440-run-start-gates-live-checks-topup-cold.md \
  --commit dae1786d --commit 3e12a29c --commit 8fedad63 --commit 577d3337 --commit 85da9586 \
  --commit 222aaf8c --commit 3386186c
```

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's act-1 findings are committed -->

**Open from the start, a departure from rule 2 that a top-up cannot avoid:** the first pass's file,
whole. So are the three intent records (`180/220`, `180/230`, `180/250`) and the seven commits'
messages, which that pass already opened and LT-c needs.

Barred until act 1 is committed: `docs/sessions/`; every other file in `docs/reviews/`; every other
item under `docs/roadmap/` beyond its title, `160/1780`, `160/2010`, `320/1220`, `420/060` and
`420/080` above all; and `CHANGELOG.md`.

The held sibling, `2027-01-02-1440-run-start-gates-live-checks-topup-cold.deferred.md`, is kept
outside the tree and released to you once act 1 is committed. Do not look for it.

Sweep with `coldsweep`, never an exclusion of your own making:

```
python3 tools/coldsweep.py --root "<your worktree>" \
  --also-exclude docs/roadmap --also-exclude docs/reviews --also-exclude docs/sessions \
  --also-exclude CHANGELOG.md "<pattern>"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the pin and what moved, print the checklist, and read the first pass's file whole.
2. **Act 1.** Run the checks, then work A1–A6 and the four verdict items. Write each part down before
   the next. Append it below a `---` divider in this file, with your provenance repeated. The
   orchestrator commits it unrevised. That commit is the point after which barred material may be
   read.
3. **Act 2.** Read the released sibling and item `160/1780`. Append `### Reconcile`: say for each
   seeded question whether act 1 already answers it, mark any finding formed there as such, and
   restate verdict items 3 and 4. Never revise act-1 text.
4. **The effort is read back** (§ *The reviewer's effort*) before the verdict is accepted.
5. The sibling is folded in below the verdict, verbatim, and the held copy deleted once the fold is
   checked.
