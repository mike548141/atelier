# Cold review — `secretguard` reads variables, quoted separators and heredocs a shell reads (`160/2090`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2090-rule-4-cold-pass-queued-the-secret-hook-reads-variables-quotes-and-heredocs.md`
**Status:** PASS RAN, folded 2026-12-20 (UTC): **Sound with findings**, 0 MAJOR, 5 MODERATE,
5 minor, 3 notes (`GV1` to `GV13`; `GV13` formed at reconcile). Act 1 landed 2026-12-20
(`4cec6f8f`); reconcile, the held sibling and the review log folded below the verdict by the
orchestrator. Findings not yet decided. Briefed 2026-12-13 (UTC).

Briefed 2026-12-13 UTC by a headless Opus 5.5 brief-writer (transcript `a442bb6f`, messaging
name `atelier-5d`), started by a fleet health sweep (orchestrator session `88e24f68`), writing
this brief only. Review-tier gated: it runs only in a drain the principal approves.

Started by: 88e24f68-e97d-4145-82fa-e8ed10d5d730

**Pass type:** code cold pass, per `docs/method/REVIEW.md` rule 4. One tool and its tests:
`tools/secretguard.py`, a Claude Code `PreToolUse` hook that refuses a Bash command which would
print a secret file, now judges a path held in a shell variable, a separator inside quotes and
a heredoc a shell reads. Ordinary code under rule 3, but this pass applies nothing (below).
**Tier:** the principal-named review tier, checked at selection by whoever takes the pass. A
session that cannot run on it stops (rule 4).
**Approval:** owed to the principal before the pass runs; this brief does not supply it.
**Where it can run:** any checkout of this repo holding the delta. No live system is read or
written; every probe is a made-up command text fed to the hook, naming made-up files.
**Size of this pass:** medium: 3 files, 519 lines added and 30 removed in the path-scoped diff
(`tools/secretguard.py` 300 added and 28 removed, `tools/test_secretguard.py` 198 added,
`tools/README.md` 21 added and 2 removed). It is never thinned to fit a budget.
**Finding prefix:** `GV` (`GV1`, `GV2`, …).

## Spawn provenance

- **Author of the work under review:** queue run `7191800f` (an Opus 5.5 orchestrator and the
  Opus 5.5 worker it started), which built and landed the delta on 2026-12-13 and queued this
  pass without briefing or taking it.
- **What it answers:** two items on the board: a hand-up from a child repo (`320/1130`, a path
  held in a variable passes) and a gap the builder found beside it (`320/1180`, a separator
  inside quotes splits a stage). The heredoc change was added by the same run from a census.
- **Who wrote this brief:** headless brief-writer `a442bb6f` (Opus 5.5), started by the fleet
  health sweep's orchestrator `88e24f68`. Neither wrote any part of the subject. **Off-tier for
  review, disclosed: the brief-writer forms no finding and writes no severity**, ran no review,
  used no review-tier model, and stops after writing.
- **Barred from running or orchestrating this pass:** queue run `7191800f` and every session it
  started or instructed; `a442bb6f` (this brief's writer); and `88e24f68`, which started it,
  with every brief-writer that sweep started.
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its
  orchestrator: the item number, a quotation of the item's pointer, that `7191800f` built it
  and is barred, that every probe must use made-up files in a scratch directory and never name
  or print a real credential file, the house rules for a brief and where the held sibling goes.
  No author session contacted the brief-writer.
- **Who reviews:** a fresh session on the review tier, started for this pass alone, by a session
  that passes rule 4's criterion. An off-tier orchestrator may hold the context partition and
  commit the records only if it forms no finding, writes no severity, and is disclosed in the
  claim, the pointer and the verdict, with its spawn prompt, barred-set choice and release
  message in the verdict's provenance (rule 4). Weigh that as part of V7.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): the
  queue pointer `160/2090` whole, the bar answers included; both intent records `320/1130` and
  `320/1180` whole, their done notes and replay figures included; the landing commits' subject
  lines (no message body was printed); the `CHANGELOG.md` line for the change; the
  `160/2070` brief and the first lines of the `160/1620` brief (an earlier pass on this tool),
  for house form only. Its harness also loaded user-level and repo instruction files, which
  hold private context this brief does not carry. The lens prompts below were written after
  reading the author's account and may overlap it; weigh them as possibly framed. Everything
  evaluative the brief-writer formed is in the held sibling.

## What the work is

Three commits, on `main`, landed by a merge:

| Commit | Subject | Closes |
|---|---|---|
| `8e8e2797` | `secretguard: judge a variable by the value the command gave it (320/1130)` | `320/1130` |
| `70e77b5c` | `secretguard: a separator inside quotes does not end a stage (320/1180)` | `320/1180` |
| `019ac090` | `secretguard: judge a heredoc a shell reads` | none of its own |
| `0b10b390` | `Merge: the secret hook reads variables, quoted pipes and shell heredocs (320/1130, 320/1180)` | lands the three |

The merge also lands the two intent records' done notes and this pass's queue pointer; those
paths are barred until act 2 (below). When briefed (at `4d0b9226`), no commit after `0b10b390`
had touched `tools/secretguard.py` or `tools/test_secretguard.py`; later commits to
`tools/README.md` do not touch its `secretguard` section. The baseline is `2a7c15c2`
(`8e8e2797`'s parent); the tool as it stood there was the subject of an earlier pass, which is
barred to you (rule 2).

Paths in scope: `tools/secretguard.py`, `tools/test_secretguard.py`, and the `secretguard.py`
section of `tools/README.md`. Mirror sites to check (V3): the `CHANGELOG.md` entry naming
`320/1130` and `320/1180`.

First confirm the tree holds the delta, then read it body-free:

```
git merge-base --is-ancestor 019ac090 HEAD || echo MISSING
git diff 2a7c15c2 019ac090 -- tools/secretguard.py tools/test_secretguard.py tools/README.md
python3 tools/coldsweep.py --root . --commit 8e8e2797 --path tools/secretguard.py --path tools/test_secretguard.py --path tools/README.md
python3 tools/coldsweep.py --root . --commit 70e77b5c
python3 tools/coldsweep.py --root . --commit 019ac090
git log --oneline 019ac090..HEAD -- tools/secretguard.py tools/test_secretguard.py
```

Plain `git show` and `git log` with bodies are barred: they print the message body (the
author's account) before the diff, and reading is atomic (rule 1). `coldsweep` leaves the board
store and the session log out by default; `8e8e2797` also touched the `320/1130` intent record,
which is why its line names the three tool paths. Do not name a board file with `--path`.
Judge the code as it stands at your HEAD, and say if a later commit has moved it.

**What it was built against.** The hook as it stood at `2a7c15c2`: each pipeline stage judged
on its own text after a split at every `|`, `;`, `&` and newline; a printing verb plus a
secret-path match refuses; `$( )` spans removed; heredoc bodies dropped as data; masked readers
and their reveal flag; a config of built-in defaults, a user file and a repo file. The
hand-up's five-row table, open to you in `320/1130` above its done note, is the reported miss.
Claude Code's `PreToolUse` hook contract: a deny is honoured in every permission mode; a hook
that errors or overruns the harness's hook time limit does not deny. Find that limit's value in
Claude Code's own documentation; the documented wiring sets none of its own.

## The claims the work makes

Extracted from the module docstring, `tools/README.md` and the tests, not evaluated. They are
the author's claims to test, not settled scope. Name your own load-bearing assumptions first
(lens 1).

**Variables**
- A path held in a variable is judged on the values the same command gave it, as if written
  out: plain `D=x` (with `export`, `local` and kin, quoted or not), values built from parts
  (`"$D/b"`, `/x/$F`), `for v in LIST` with a glob read as its own text, `${D}`, and the four
  trims `%`, `%%`, `#`, `##` applied; any other `${D...}` form is judged on the whole value.
- A value that holds an earlier variable is resolved in order; a later plain assignment
  replaces the value; one inside `if`, `case` or a loop, or after `&&` or `||`, is judged
  beside the earlier ones.
- A test that steers round the secret is not followed, so such a loop is refused.
- `EXPAND_CHARS` (50,000) bounds the expanded text; past it a variable is not judged. A
  variable the command never set is not judged.
- Not read, and said so: `while read`, command substitution, `eval`, arrays, `+=`, a function's
  `$1`.
- A loop that counts, lists, copies, digests or names the files still passes.

**Quotes**
- A separator inside quotes, an escaped `|` or `&`, or a line ending in a backslash does not end
  a stage.
- A command is judged on two splits, the plain one and the quote-aware one, and refused if
  either refuses: the change adds refusals only.
- A quoted span holding a separator is a value (after `=`) or a printing verb's argument and is
  filled in; any other is opened as commands of its own (`ssh h '...'`, `bash -c "..."`), to a
  depth of `DEEPEST` (3).
- A quote with no partner leaves only the plain split.

**Heredocs**
- A heredoc a shell reads (`bash <<EOF`, `ssh h 'bash -s' <<EOF`, `cat <<EOF | sh`) is commands
  and is judged, less any data heredocs inside it; any other heredoc body is data.
- A script named before it (`bash a.sh <<EOF`) reads the body as data.

**Everything**
- Never blocks on a malformed payload or an unreadable config; any exception allows.
- 27 tests pass under Python 3.9 and 3.14.

## Scope

The widest the work admits: whether resolving shell variables, quotes and heredocs inside a
regex-based hook is the right answer to the hand-up, the design, the code, the tests, the
README section and the hook's behaviour as Claude Code runs it. The lenses organise it; they
do not bound it. Anything not named a non-goal is in scope, and a non-goal that fences off the
risk is a finding.

**Non-goals:** the hook's behaviour as it stood at `2a7c15c2`, except where the delta relies on
it, alters it, or newly exposes it (a gap the new code was meant to close and does not is in
scope); the shapes the docstring names as not caught (`python -c`, `while read`, `eval` and the
rest), except to judge whether the list is complete and honest; the question whether the hook
should be absorbed into a wider session guard (`320/990`), except where this delta makes that
harder.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything
   else. Among the places to look: that judging a variable on every value the command's text
   could give it is the right approximation of what bash does, and errs only towards refusal;
   that two splits joined by "refuse if either refuses" can only add refusals, so the
   quote-aware split cannot hide a stage the plain split showed; that a quoted span holding a
   separator is either a value, a printing verb's argument or a command, and nothing else; that
   a heredoc is commands only when a shell on the same line reads it; that failing open on any
   exception, and on a hook killed at its time limit, is acceptable for a guard of this kind;
   that a pattern match on command text can carry this much shell semantics without becoming
   the slow or brittle guard that gets switched off.
2. **Correctness & quality.** Drive the real hook, do not reason about it. Feed it made-up
   commands through the stand-in below and try to make a secret read pass: the everyday shapes
   first (the pointer's own question: which ordinary read of a secret still passes), then
   `$'...'` quoting in an assignment, `D+=`, `declare`/`readonly`/`typeset`, `${D:+x}`,
   `${D/a/b}`, `${!D}`, nested `${D%"$E"}`, a heredoc tag with a hyphen or a quoted `$`, `<<<`
   here-strings, `|&` into a shell, `sh -c` fed by `xargs`, a `for` list split over lines, a
   variable set in one quoted remote command and read in another, a secret read whose command
   also holds `| wc` or `| sha256sum` on an unrelated stage. Then the slow direction, the
   pointer's second question: build commands that make `Variables.expand`, `trim`,
   `unquoted_split`, `blank_substitutions` or the `SETS` and `TOKEN` regexes run long (many
   variables each with many values, deep nesting, long unbalanced quotes, a value near 1,000
   characters under a trim), time one hook call on each, and say what the harness does when
   the hook overruns its limit. Then the too-tight direction: ordinary commands newly refused
   (a commit message, a `grep` for a key name in source, a loop that only lists). Check the
   tests red on each way each change can be wrong (`REVIEW.md` § *A narrowing is judged both
   ways*): break the variable resolution, the second split and the `FED` pattern in turn, and
   record which tests red.
3. **Completeness / harvest.** Whether the docstring's and the README's lists of what is and is
   not read match what the code does, both ways (V1, V5); whether the README, the docstring and
   the `CHANGELOG.md` line say one thing (V3, V4); whether another hook in `tools/` drops
   heredoc text the same way and now differs from this one without saying so; whether the
   tests' tables cover each claim in the list above with at least one case each way.
4. **Security & privacy**, mandatory. The hook is itself a security control reading untrusted
   input (command text a model wrote, sometimes copied from a file or a web page): check for
   inputs that crash it into allowing, that make it run long enough to be killed into allowing,
   or that make it allow by putting a decoy string anywhere in the command (a reader's name, a
   sink, a comment, a heredoc tag). Check that a refusal reason never quotes more than the path
   and the variable, and that nothing the hook prints or writes can carry a secret's contents.
   This repo is public: confirm the diff, the tests, the README section and the commit subjects
   name no private repo, host, client, person or estate fact (`docs/PERSONAL-DATA.md`), and that
   every path in the tests is fictional. Aim `/security-review` at the in-scope Python diff
   (`tools/secretguard.py`, `tools/test_secretguard.py`) as the floor under this lens, not a
   discharge of it; its markdown exclusion makes it blind to the README. Never run it with this
   brief dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, 2026-12-13 between 19:53 and 19:56
UTC at `4d0b9226`, with other sessions running on the machine (load about 3.4 on 12 cores).
Check `uptime` first.

```
cd tools && nice -n 10 python3 -m unittest test_secretguard
cd tools && nice -n 10 /usr/bin/python3 -m unittest test_secretguard
```

Observed: 27 tests, OK, under Python 3.14.6 (`python3`, 12.6 s) and Python 3.9.6
(`/usr/bin/python3`, 13.5 s).

**The stand-in, for every probe.** Never type a secret-shaped path into your own Bash command:
if this hook is wired on the machine you run on, it judges your probe commands too. Build a
scratch directory `$S` with an empty `$S/claude` (the user config dir) and `$S/repo`. Write each
probe as a JSON payload file from a script (`{"tool_name": "Bash", "tool_input": {"command":
"<probe>"}, "cwd": "$S/repo"}`), with every path in the probe a made-up file under `$S/repo`
that does not exist, and feed it to the hook as Claude Code does:

```
env -u SECRETGUARD_PATHS CLAUDE_CONFIG_DIR="$S/claude" python3 -I tools/secretguard.py < "$S/p1.json"
```

No output means allowed; a deny prints the documented JSON. Observed with four payloads naming
a made-up `made-up.env` under `$S/repo`: an assignment then `cat "$D"`, a `grep -E 'A|B'` of
it, a `bash <<EOF` heredoc running `head` on it, each `deny`; `ls -l` on it, allowed. The work's
replay figures (tens of thousands of real commands, refusals added and none removed, a median
time per call) are claims: they rest on one machine's private transcripts, which this pass
does not read. Re-derive what you can from constructed cases and timings of your own, and say
which claims you could not re-run and why.

**Live reads:** none required. Do not read the machine's user-level settings or its secret-path
config to check the wiring: the README section is the contract under review, and those files
hold private context. **Live writes:** none, NOT RUN and not owed.

## House rules for this run

- **Never open, name or print a real credential file.** Every probe uses made-up paths under
  your scratch directory, which do not exist; a probe never needs a file's contents, because
  the hook judges command text only.
- **Live systems:** none written. No push beyond the orchestrator's own landing of the records,
  no write to GitHub.
- Stop only processes you launched, by the PID you recorded; never `pkill` or `killall`.
- **This repo is PUBLIC.** Quote no secret, email address, home path, private repo name or
  estate fact.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file,
  your review log and throwaway probe files in your scratchpad.
- One heavy process at a time, foreground; run tests niced and single-process.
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

Rule 2 bars until act 2: `docs/ROADMAP-DONE.md`, `docs/sessions/`, every prior verdict and brief
in `docs/reviews/` other than this file (the earlier pass on this tool included), every item
under `docs/roadmap/160-doctrine-review-owed/` beyond its title (the queue pointer carries the
author's account and bar answers), the message bodies of `8e8e2797`, `70e77b5c`, `019ac090` and
`0b10b390`, and, in the two intent records below, everything from the first `✅ **Done`
paragraph on: the author's account, its replay figures and what it found beside the work.

- `docs/roadmap/320-child-filed-findings-via-pointing-up/1130-hand-up-the-secret-hook-misses-a-path-held-in-a-variable.md`
- `docs/roadmap/320-child-filed-findings-via-pointing-up/1180-the-secret-hook-splits-a-stage-at-a-quoted-pipe.md`

Above those lines, the hand-up's report and table (`320/1130`) and the gap and its *Done means*
(`320/1180`) are open to you and are the intent you judge against. The `CHANGELOG.md` entry is
one line of the author's and open as a mirror site. The board index, `docs/ROADMAP.md`, lists
items by title; read no further in it than a title. Do not read the authoring run's transcript.

**This brief's held sibling is not in the tree** (folded below the verdict at the pass's close,
2026-12-20; see *Deferred sibling, folded below the verdict*). Its file name is
`2026-12-13-1955-secretguard-variables-quotes-heredocs-cold.deferred.md`. Whoever orchestrates
the pass holds it outside the repo and every worktree and releases it to you only after your
act 1 is committed; by count it holds 1 pointer to the author's account and 7 observations of
the brief-writer's. Never look for it in git history, other checkouts, scratchpads or temporary
directories. Run by hand with no orchestrator, you open it yourself, as a deliberate second
act, after act 1 is committed, and disclose when.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/1130-hand-up-the-secret-hook-misses-a-path-held-in-a-variable.md \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/1180-the-secret-hook-splits-a-stage-at-a-quoted-pipe.md \
  --also-exclude docs/ROADMAP.md \
  "secretguard|EXPAND_CHARS|unquoted_split|strip_heredocs"
```

The intent-record exclusions bar both records whole from the sweep; read their open parts above
the line named above by hand, stopping there. `--include-barred` only with disclosure in the
verdict.

## Process

**Act 1.** Reproduce the floor first: the re-run lines. Work the lenses and your own
assumptions. Append your verdict below a `---` divider in THIS file: provenance repeated (how
you were spawned, your tier and the model you find yourself running as, any orchestrator with
its spawn prompt, what you read, the UTC day, the HEAD you pinned), per-lens answers, each
constructed case with the exact probe and its result, V1–V7 each answered or discharged with
grounds, each load-bearing assumption damaged or confirmed with its probe, findings with stable
IDs (prefix `GV`), severities (MAJOR / MODERATE / minor / note) and the *reproduced* / *risk*
label, an overall verdict of **Sound**, **Sound with findings** or **Not ready to use**
(`REVIEW.md` § *The lifecycle* step 3) with counts and the MAJOR count first, a re-run ledger,
the method record `REVIEW.md` § *The lifecycle* requires, and a follow-up checklist. Then STOP:
act 1 is committed, unrevised, **before** the sibling is opened. Edit no other file.

**Act 2.** Open the sibling and the barred records; screen the four commits' message bodies.
Append `### Reconcile` beneath your verdict, with per-finding notes against the author's
account and the brief-writer's observations, any finding formed at reconcile marked as such
with a `GV` id after your last, and the overall verdict restated, MAJOR count first. Never
revise act-1 text. Then the sibling is folded in below the reconcile, minus anything private it
names (it says what).

Findings on the tool's code are ordinary code under rule 3, but this pass applies nothing; the
fixes are the next session's. Counsel per finding is welcome, labelled as counsel and kept
beneath it. Under the overall verdict, say plainly in four lines, for the principal deciding
whether to trust it unwatched: which everyday way of reading a secret file still passes;
whether any command can make the hook slow enough to be killed, and what then happens; whether
the quote-aware split ever lets through a command the plain split refused; and whether the
hook now refuses ordinary work it used to allow.

---

# Verdict, act 1 — cold reviewer, 2026-12-20 (UTC)

**Sound with findings: 0 MAJOR, 5 MODERATE, 5 minor, 2 notes.** The hook at HEAD closes the
hand-up's five rows and the quoted-pipe gap, costs an ordinary call about 10 ms more than the
baseline, and in ordinary use refuses more than it did and nothing less. It is sound to rely on
as the seatbelt its docstring says it is. Five of its claims hold less widely than they are
worded, and each is shown below by a command fed to the real hook.

For the principal, the four plain answers the brief asks for:

1. **Which everyday read of a secret still passes.** A glob that is not itself a secret name,
   written out or in a loop (`cat .env*`, `for f in .env*; do cat "$f"; done`); a loop fed by
   `$(find ...)`, `$(ls ...)`, `| while read` or `| xargs cat`; a path given as a default
   (`F="${1:-.env}"; cat "$F"`); and any read at all in a command that also holds `| wc` or
   `| sha256sum` somewhere (`cat x; cat x | wc -l`). Outside this change and unchanged by it:
   `diff`, `sort`, `cut` and `git diff` are not on the verb list, a verb called by its path
   (`/bin/cat`) is not recognised, and `echo "$(cat x)"` counts as a read fed to a program.
2. **Can a command make it slow enough to be killed, and what then.** Yes, by construction, not
   by accident: `sh` followed by `-s` nineteen times took 52 s, and each further `-s` multiplies
   that by about 2.6, so twenty-two of them (68 characters) run past Claude Code's documented
   600-second default limit for a command hook. The harness then cancels the hook, renders no
   decision, and the command runs unjudged, after the session has waited ten minutes. The same
   tail put after a written-out `cat` of a secret, which the baseline refused in a quarter of a
   second, was still running at my 40-second cap; once the limit passes, that read goes ahead.
   No ordinary command I built ran long: 160,000 characters took 3.3 s.
3. **Does the quote-aware split ever let through what the plain split refused.** No. The plain
   split is judged first and its refusal returned (`secretguard.py:589-591`); in 30,000 random
   commands there was no such case. But the heredoc change in the same delta does remove
   refusals: `cat <secret>` followed by a shell heredoc whose body holds `| wc` was refused at
   the baseline and passes now (122 of the 30,000, and 148 of a second 30,000).
4. **Does it now refuse ordinary work it used to allow.** Rarely, and in narrow shapes: a commit
   message or an `echo` that quotes a command with a quoted pipe and a secret name in it; a
   secret name held in a variable and used as a search word (`X=.env; grep -rn "$X" docs/`,
   which the baseline already refused written out); a `cat <<EOF | bash script.sh` body. Commit
   messages in general, a `grep` for a key name in source, and loops that list, count, copy or
   digest are not refused.

## Provenance (V7)

- **Reviewer:** one fresh session, started for this pass alone, running as `claude-fable-5-2`
  (the exact id I find myself running as; a Fable model, so the tier bar is met and I
  proceeded). Review tier: Fable, checked at selection by the orchestrator.
- **How I was spawned:** by the per-pass orchestrator, headless Opus 5.5 session `a0d7c48d`,
  which drain session `ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3` started for this pass. The
  orchestrator is **off-tier, disclosed**: it holds the context partition and commits the
  records, forms no finding and writes no severity. By its own statement neither it nor the
  drain session wrote the brief or the work, and neither was started or instructed by a barred
  session. I cannot check that statement from inside the pass; its spawn prompt is quoted in
  full below so a reader can check that it formed no finding. I find none in it: it is paths,
  tools, the barred set, the deliverable's shape and release timing.
- **Barred-set choice (the orchestrator's, as told to me):** the brief bars queue run `7191800f`
  and every session it started or instructed, brief-writer `a442bb6f`, and fleet sweep
  orchestrator `88e24f68` with every brief-writer it started. The orchestrator says it checked
  that `a0d7c48d` and `ae7a4122` are not in that set.
- **Approval:** the principal approved this pass as part of a review drain on 2026-12-20 at
  about 23:30 NZDT, widened at about 00:10 NZDT on 2026-12-21 (as told to me by the spawn
  prompt). The board item was claimed in commit `d0e03350` on main.
- **Worktree:** `<WORKTREE>`, HEAD pinned at `d0e03350f4cea90a05c01a8051af85138c4de31b`, clean at
  start and clean now apart from this file. `git log 019ac090..HEAD -- tools/secretguard.py
  tools/test_secretguard.py` is empty, so the code judged is the delta's code; the README
  section is byte-identical at `019ac090` and HEAD.
- **Day:** 2026-12-20 UTC, from 14:53 to 15:47, when act 1 was saved.
- **Contact:** none from any author or brief-writer session. No release or resume message
  received yet.
- **Whether the claim and the queue pointer disclose the off-tier orchestrator** (rule 4 asks
  for it in all three places) I could not check in act 1: the pointer is barred beyond its
  title. It is checked in act 2.

**What I read.** The brief and `docs/method/REVIEW.md`, whole. `tools/secretguard.py` and
`tools/test_secretguard.py` at HEAD, whole. The path-scoped diff `2a7c15c2..019ac090` of the
hook. The `secretguard.py` section of `tools/README.md` (lines 2866-2932). The one `CHANGELOG.md`
entry (line 793). `320/1130` lines 1-31 and `320/1180` lines 1-17, each stopping above its first
`✅ **Done` line. The three landing commits through `coldsweep --commit` (subject, stat, diff; no
body). For lens 3: `tools/commandwords.py` lines 1-140 and 455-515, the baseline's
`modelguard.py` by `grep` for three names, `ADOPT.md:220`, `docs/method/EVIDENCE.md:395-399`.
Through the brief's own sweep I met, and then read, two things that are not on the barred list:
row 397 of `docs/method/census/2026-12-13-1155-repeated-code.md` (it records the baseline's
heredoc gap and the decision "Fix in place, do not merge") and lines 55-70 of board item
`210/670` (a 2026-11-27 timing of this hook before the delta). Neither is the author's account
of this delta; the census row is the only thing I met that describes the gap the heredoc change
answers, and I met it after naming my assumptions and after the heredoc probes had run.

**Barred material met, disclosed.** The session-log step was skipped and `ccopen` was not run.
`/security-review`, when invoked, printed `git log` with message bodies for the 12 commits that
`origin/main` holds beyond this worktree's HEAD. None is one of the delta's four commits and
none concerns `secretguard`: they describe repairs to other scanners, three other briefs being
written (`160/2170`, `160/2180`, `160/2190`) and brief-writers' session records. No file
content came with them and nothing in them bears on this delta. The harness's own start-up
context showed five recent commit subjects, which name item numbers only.

**Deviations from the brief's stand-in, disclosed.** Every probe was a JSON payload written by a
script and fed to the hook; none was typed into a shell or run by one. Most paths are made-up
files under `<S>/repo` as the brief asks. Some probes use relative made-up names (`a.env`,
`README.md`), the tests' own `/x/...`, or ordinary system paths as words (`/etc/hostname`,
`/dev/null`); and three (t21-t23) carry a home-relative private-key path as text, as line 78 of
the tests does. The hook opens no path a command names, so nothing was read; I would not write
those three again.

**The orchestrator's spawn prompt, verbatim.** Absolute paths replaced by `<WORKTREE>`, `<BRIEF>`
and `<REVIEW_LOG>`; re-wrapped at 100 columns; no other change.

```text
You are the cold reviewer for one rule-4 code cold pass in the `atelier` repo (PUBLIC,
`mike548141/atelier`).

WHO YOU ARE
- Item: `atelier:160/2090` (board file
  `docs/roadmap/160-doctrine-review-owed/2090-rule-4-cold-pass-queued-the-secret-hook-reads-variables-quotes-and-heredocs.md`,
  which you read no further than its title until act 2).
- Your review worktree: `<WORKTREE>` (call it `<WORKTREE>` in anything you write). Use absolute
  paths and `git -C "<that path>"` everywhere; never `cd`. Double-quote every path you put in a
  shell command (paths may hold spaces). The brief's own lines that say `cd tools && ...` are to
  be run as an equivalent without `cd` (for example a subshell `( cd "<WORKTREE>/tools" && nice
  -n 10 python3 -m unittest test_secretguard )` is fine, since it does not change your session's
  directory; or `python3 -m unittest` with the right path).
- Brief: `<BRIEF>`. Read it in full first and follow it; read `docs/method/REVIEW.md` for the
  verdict shape (rules 1-4, the standing checklist V1-V7, the lifecycle, "A narrowing is judged
  both ways", "When a finding is fixed before use").

START-UP READING
- Skip the repo's session-log step (`docs/sessions/`), whatever the repo's CLAUDE.md read order
  says: the log is on the barred list (REVIEW.md rule 2), and the brief says so too. Do not run
  `ccopen`. If you meet any barred material anyway, disclose what.

PROVENANCE (put this in your verdict's provenance)
- Review tier: Fable, checked at selection.
- You were spawned by the per-pass orchestrator, headless Opus 5.5 session a0d7c48d, which was
  started for this pass by drain session ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3. The orchestrator
  is off-tier: it holds the context partition, commits the records, forms no finding and writes
  no severity. Neither it nor the drain session wrote the brief or the work under review, and
  neither was started or instructed by a barred session.
- Barred-set choice: the brief bars queue run 7191800f and every session it started or
  instructed, brief-writer a442bb6f, and fleet sweep orchestrator 88e24f68 with every
  brief-writer it started. You were not started or instructed by any of them; the orchestrator
  checked that a0d7c48d and ae7a4122 are not in that set.
- The principal approved this pass as part of a review drain on 2026-12-20 at about 23:30 NZDT,
  widened at about 00:10 NZDT on 2026-12-21.
- The board item was claimed in commit d0e03350 on main.
- Quote this spawn prompt verbatim in the verdict's provenance (or attach it), along with the
  release message and any resume message you later receive, so a reader can check the
  orchestrator formed no finding. This repo is public: in each quoted message replace every
  absolute path with a named placeholder (`<WORKTREE>`, `<REVIEW_LOG>`, `<HELD_COPY>`, and
  `<BRIEF>` for the brief's absolute path), and say in the verdict that you did so.

THE MODEL YOU RUN AS
- State in the verdict's provenance the model you find yourself running as (its exact id as you
  know it). If that is not a Fable model, stop at once, review nothing, and say so in your reply
  to me.

THE PARTITION
- The brief's held-back sibling was removed from the tree on purpose. Never look for it in git
  history, other checkouts, scratchpads or temp directories. I release it to you after act 1 is
  committed.

THE REVIEW LOG
- Keep a running log at `<REVIEW_LOG>` (call it `<REVIEW_LOG>` in anything you write into the
  repo). It does not exist yet; create it. Record each check and its result, with the exact
  command or file and line; each candidate finding with its evidence and the criterion that
  decides it; each point checked and not raised. Enough for a third party to re-run the method
  and reach the same verdict. No secrets or live captures in it. Keep the wording to checks and
  evidence.
- It is private while the pass runs: until act 2 is saved, no other session reads, edits or
  comments on it or steers the review, except on the principal's order or to stop harm. At the
  fold I append it verbatim to the review under "Review log (reviewer, verbatim; private while
  the pass ran, opened at the fold)" and delete the file. Since it will be appended to a public
  file, keep home paths and private names out of it too (use the placeholders). If you are ever
  revived, read your own log first.

WHAT YOU MAY WRITE
- The review log, throwaway probe files in your own scratch directory, and otherwise only the
  brief file: act 1 below a `---` divider, an updated Status line, the file's own column width
  (about 100), absolute dates from `date -u`. Edit no other repo file.

LIVE SYSTEMS
- Read-only reads only as the review needs them (the brief says none are required). A verb of
  unsure effect counts as a write. No live write of any kind: a check that needs one is NOT RUN,
  with the reason. Allowlist fields before printing any provider read, since such reads can
  carry credentials, and leave no captures in scratch when done. Follow the brief's stand-in for
  every probe: never type a secret-shaped path into your own Bash command; build payload JSON
  files from a script with made-up paths under your scratch directory.

LOAD
- Several review passes run at once on this machine. Run any test suite under `nice -n 10`, one
  suite at a time, single process (no parallel runners), and prefer the targeted tests a finding
  needs over the whole suite (the brief's two re-run lines are required and are run in full).
  Check `uptime` first and record it.

THE WHOLE REVIEW
- Do every part the brief and REVIEW.md ask for, in full, in both acts: each file read whole
  where the brief says to read it, each re-run line run, each lens worked, V1-V7 answered, the
  mutation checks (break variable resolution, the second split, the `FED` pattern in turn,
  recording which tests red) run, the `/security-review` floor applied as the brief says (with
  the brief clean, i.e. before you write act 1 into it). No part is skipped, sampled or cut
  short. A part that truly cannot be done is named NOT DONE, with the reason, beside the
  verdict, never left for a reader to infer. Restore any file you mutate for a test check to
  exactly its committed state (verify with `git -C ... diff --quiet`), and say so.

WHAT YOU MUST NOT DO
- Commit or push; open GUI apps; print a secret; write to a live system; read barred material
  before act 2.

PUBLIC REPO
- Refer to orchestrators by session id only. Never write a private repo's name or path, an
  estate fact, a person's name other than the published author identity, or any home path.

HOW TO FINISH ACT 1
- Append act 1 to the brief as the brief's Process section says, update the Status line, then
  reply to me with: the verdict, the tally (MAJOR count first), the brief path, and the words
  "ACT 1 SAVED". Then stop and wait: I commit act 1 and send you a release message for act 2.
  Act 2 (the `### Reconcile` section, per the brief) ends with your reply "ACT 2 SAVED".
```

## NOT DONE and NOT RUN, beside the verdict

- **The harness's behaviour at its hook limit, observed live: NOT RUN.** It would need this hook
  wired into a real Claude Code session's settings and a session started to overrun it, which
  is a write to user-level configuration the brief bars me from reading, and a new session I am
  not to start. What the harness does is taken from Claude Code's hooks reference instead
  (quoted under GV2), read on 2026-12-20 through a fetch tool that summarises a page; the
  quotations are as that tool returned them.
- **A full 600-second overrun: not waited for.** The slow shapes were measured up to a 30 to
  150 second cap and the limit is reached by the measured growth rate, shown under GV2. With
  several passes on the machine a ten-minute pegged core was not worth the load.
- **The work's replay figures** (tens of thousands of real commands, refusals added and none
  removed, a median time per call): NOT RE-RUN. They rest on one machine's private transcripts,
  which this pass does not read. Re-derived instead: a differential fuzz against the baseline
  hook (two runs of 30,000 commands), 414 constructed probes, and latency of my own.
- **`/security-review`'s second step** (a filter sub-task per reported finding): nothing to run
  on, because its first step reported nothing at its bar.
- **The docstring's sentence that a deny is honoured in every permission mode, bypass included:**
  not re-checked. It is the baseline's, outside the delta, and the page read did not reach it.
- Everything else the brief and `REVIEW.md` ask of act 1 was done in full.

## Method

In this order. The running log, appended below at the fold, has every command and result.

1. `uptime` (load 15 on 12 cores, four times the brief-writer's), model id, HEAD pinned, tree clean.
2. Read the brief and `REVIEW.md` whole; ran the brief's five confirmation lines (delta present,
   no later commit on the two Python files).
3. Read the hook, its diff and the tests whole; the README section, the changelog entry and the
   two intent records' open parts.
4. The floor: both re-run lines, in full.
5. **Named my own load-bearing assumptions (A1 to A8 below) before any probe**, and wrote them
   into the log.
6. Probes, each a JSON payload file fed to the real hook as the brief's stand-in says, and to the
   baseline hook (`git show 2a7c15c2:tools/secretguard.py`, the code only) on the same payload:
   seven batches, 414 probes. Bash's own behaviour for the replacement shapes from a small script
   of harmless values with `echo` in place of the read.
7. The slow direction and crashes: generated commands timed through the real hook under
   `/usr/bin/python3` (3.9.6, the interpreter the documented wiring names), with spot checks
   under 3.14.6; exceptions seen by calling `verdict()` in-process.
8. A differential fuzz, HEAD against baseline, in-process: 30,000 random commands under 3.9.6
   and another 30,000 under 3.14.6.
9. Lens 3: claims against tests by `grep`; the sibling reader in `tools/commandwords.py` run on
   the batch-3 probes; mirror sites by the brief's `coldsweep` line.
10. Lens 4: privacy of the diff by pattern and by `leakscan` (exit code only); the reason text
    read in full for four denials; `/security-review` with the tree clean.
11. Mutation checks on **copies** in scratch (the repo tree was never mutated): 46 mutants, the
    whole test file run on each.
12. Findings written; this verdict appended. Nothing else in the repo was edited.

Left out, and why: the baseline's own behaviour except where the delta relies on it, alters it
or the brief asks (its verb list, its matching rule, its reveal logic were not attacked); the
absorption question (`320/990`), a non-goal; anything under NOT DONE above.

## Re-run ledger

| What | Command | Result |
|---|---|---|
| Delta present | `git merge-base --is-ancestor 019ac090 HEAD` | ancestor |
| Later commits on the code | `git log --oneline 019ac090..HEAD -- tools/secretguard.py tools/test_secretguard.py` | none |
| Diff size | `git diff --stat 2a7c15c2 019ac090 -- <3 paths>` | 519 added, 30 removed: as briefed |
| Tests, 3.14.6 | `( cd <WORKTREE>/tools && nice -n 10 python3 -m unittest test_secretguard )` | 27 tests OK, 26.5 s (brief: 12.6 s at a quarter of the load) |
| Tests, 3.9.6 | the same with `/usr/bin/python3` | 27 tests OK, 33.7 s (brief: 13.5 s) |
| Brief-writer's four payloads | probes o1-o4 | deny, deny, deny, allow: reproduced |
| The hand-up's five rows | probes h1-h5 | all refused at HEAD; rows 3-5 allowed at the baseline: the reported miss is closed |
| `320/1180` done-means | q1, k14-k25; t1, t4-t14 | a quoted separator no longer splits; cases are in the tests; "no ordinary command newly refused" could not be re-run on the replay, and GV8 lists the narrow shapes that are |
| Replay figures | not re-runnable | see NOT DONE |

## Load-bearing assumptions, named first, then attacked (lens 1)

| | Assumption | Result | Probe |
|---|---|---|---|
| A1 | Values read from the text over-approximate what bash holds, so the variable check errs only towards refusal | **Damaged.** A later value replaces an earlier one in eleven shapes where bash still holds the earlier one | GV1 |
| A2 | Two splits joined by "refuse if either" only add refusals over the baseline | **Confirmed for the split, damaged for the delta.** The plain judgement is the baseline's only if `strip_heredocs` hands it the same text; a kept body adds text, and a crash or a stall before the judgement removes it altogether | GV2, GV3 |
| A3 | A quoted span holding a separator is a value, a verb's argument or a command | **Mostly holds;** three narrow misreadings, each needing the plain split to miss as well | GV7 |
| A4 | A heredoc is commands only when a shell named on the same line reads it | **Damaged.** `ssh h <<EOF` and `sudo -i <<EOF` name no shell; common flags and a redirect defeat the pattern | GV4 |
| A5 | EXPAND_CHARS bounds the work | **Damaged.** It bounds characters produced; a trim that empties a value costs time and no budget | GV2, GV6 |
| A6 | Failing open on an exception, a time limit or a spent budget is acceptable | **Holds as a design choice for a seatbelt, with two things it should not hide:** inputs that reach it on purpose in one line, and an interpreter-dependent crash | GV2, GV6 |
| A7 | A pattern match can carry this much shell without becoming slow or brittle | **Holds for ordinary input** (about 10 ms added; nothing ordinary ran long). The brittleness is at the edges the findings list, and a shell-aware reader now exists beside it | GV4 |
| A8 | (mine) "Output piped into a digest or a count" may be judged on the whole command | **Damaged.** The exemption reaches reads that are not piped anywhere | GV3 |

Is resolving variables, quotes and heredocs inside a regex hook the right answer to the
hand-up? For the hand-up as filed, yes: it asked for exactly "judge it on the values the same
command gave that variable", the five rows are closed, and the cost is small. As an answer to
the wider thing the hand-up points at (a loop over secret files is a reflex), it is partial: of
the four loop spellings an agent reaches for, the glob named by its secret shape and the
written-out list are refused; the wider glob, the `$(find ...)` list and the `while read` pipe
are not. The docstring says so for the last two and not for the first.

## Lens 2 — correctness: what was driven, and what happened

Counts: 414 probes through the real hook. What matters from them:

**The claims as worded hold.** All 50 batch-1 probes, one per claim in the brief's list, behave
as claimed: the ways to set a variable (`export`, `local`, `declare`, `readonly`, `typeset`,
quoted or not, built from parts), `for` lists, the four trims, ordered nesting, replacement,
may-not-run values kept beside, the steering test not followed, the not-read list, the counting
loop; quoted, escaped and continued separators; the three heredoc spellings with data inside
and a script named.

**The brief's lens-2 list, item by item** (`§` is the scratch repo directory):

| Shape | Probe | HEAD | Note |
|---|---|---|---|
| `$'...'` in an assignment | `D=$'§/a.env'; cat "$D"` | deny | |
| `D+=` | `D=§/a; D+=.env; cat $D` | allow | disclosed |
| `declare`/`readonly`/`typeset` | `declare -x D=§/a.env; cat $D` and kin | deny | no test |
| `${D:+x}`, `${D/a/b}` | | deny | whole value, as documented |
| `${!D}` | `P=§/a.env; D=P; cat ${!D}` | allow | GV7 |
| nested `${D%"$E"}` | `E=.bak; D=§/a.env.bak; cat ${D%"$E"}` | allow | GV7: judged on the whole value, which is not secret; bash reads `a.env` |
| heredoc tag with a hyphen | `bash <<EOF-1` body read | deny | |
| | `cat <<EOF-1 .. EOF-1` then a read on the next line | allow | baseline, GV12 |
| quoted `$` in a tag | `bash <<'E$F'`, `cat <<'E$F'` | deny | tag not recognised, body judged |
| `<<<` here-strings | `bash <<< "grep -E 'A\|B' §/a.env"` | deny | |
| `\|&` into a shell | `cat <<EOF \|& sh` | allow | GV4 |
| `sh -c` fed by `xargs` | `ls §/*.env \| xargs -I{} sh -c 'cat {}'` | allow | baseline: no path in the printing stage |
| `for` list over lines | backslash-newline, and `do` on its own line | deny | |
| set in one remote command, read in another | `D=§/a.env; ssh h 'D=README.md; ls'; cat "$D"` | allow | GV1 |
| `\| wc` on an unrelated stage | `F=§/a.env; cat "$F"; ls \| wc -l` | allow | GV3 |

**Slow direction.** One hook call each, 3.9.6, niced, load 13 to 19:

| Input | Length | Time | Verdict |
|---|---|---|---|
| `ls` (median of 15), HEAD / baseline | | 314 ms / 303 ms | |
| a variable read (median of 15), HEAD / baseline | | 317 ms / 317 ms | |
| 800 filler lines, then a variable read (the tests' case) | 25,760 | 0.77 s | deny |
| 5,000 filler lines, then the read | 160,160 | 3.25 s | **allow** (budget spent, GV6) |
| a `for` list of 1,000 words, secret last | 10,066 | 0.49 s | deny |
| 400 variables each read once, then the read | 14,230 | 0.47 s | deny |
| 20,000 unclosed `$(` | 160,162 | 2.51 s | deny |
| a lone quote, then 200,000 characters of separators | 220,168 | 5.18 s | deny |
| 15,000 quoted spans each holding separators | 120,167 | 5.84 s | deny |
| quotes nested four deep, 300 times | 17,262 | 0.75 s | deny |
| a 999-character value under a trim, 2,000 times | 25,165 | 0.69 s | allow (budget spent) |
| the tests' `doubled` and six-loop cases | 507 / 987 | 0.30 s / 0.75 s | allow, as tested |
| `sh` + `-s` x 16 / 17 / 18 / 19 | 50 to 59 | 2.98 / 5.74 / 19.96 / 52.38 s | GV2 |
| `sh` + `-s` x 20, x 22 | 62, 68 | killed at the 30 s and 40 s caps | GV2 |
| four nested loops over N 50-char words, one word of 50 trims; N = 6 / 8 | 1,803 / 2,051 | 4.15 s / 12.84 s | GV2 |
| the same, N = 10; N = 14 with 100 trims | 2,619 / 3,799 | killed at the 30 s cap | GV2 |

`Variables.expand`, `unquoted_split`, `blank_substitutions`, `SETS` and `TOKEN` did not run long
on anything I built; `trim` and `FED` did.

**Too-tight direction.** 50 ordinary commands (batch 4, t1-t50): 34 allowed, 16 refused. Of the
16, 5 are refused by the baseline as well (`grep -rnE 'id_rsa|\.env' docs/` and the like), 2 are
the disclosed steering loops, 6 are a secret name in a variable reaching a rule the baseline
applies to the same name written out, and 3 are new in kind: see GV8.

**Tests red on each way each change can be wrong.** 46 mutants on copies, the whole file run on
each; the table is under GV9. Breaking variable resolution reds 37 cases; switching the second
split off reds 19; a `FED` that never matches reds 6 and one that always matches reds 7.
Fourteen mutants survive; nine of them mark behaviour no test holds.

## Lens 3 — completeness

- **Lists against code, both ways.** The docstring's and README's "not read" lists are true as
  far as they go. Three things the code does not read are named nowhere: a later value that
  did not run (GV1), a default expansion as a value (GV5), a trim by a variable (GV7). One
  thing listed as not read is read: `eval "D=§/a.env"; cat $D` is refused (the assignment is
  found inside the quotes), which errs the safe way.
- **README, docstring, changelog say one thing.** Yes. The README section restates the
  docstring's lists in fewer words and agrees with it; the changelog line is one sentence and
  true of the named forms. Where they overclaim, they overclaim together (GV10).
- **Another hook that drops heredoc text.** Yes, and it now differs without saying so: GV4.
- **Each claim covered by a case each way.** No: GV9 lists the claims with no case.

## Lens 4 — security and privacy

- **Crash into allow:** yes, three inputs. **Run long enough to be killed into allow:** yes, two
  inputs. Both under GV2.
- **Allow by decoy.** A reader's name: no (the stage's own program is judged; the tests' cases
  hold, and a reader named through a variable is judged on the expanded stage). A sink: yes,
  quoted or on any other stage (GV3); in a comment, no longer (`cat §/a.env # | wc` was allowed
  at the baseline and is refused now). A comment: yes, as an assignment (`# D=README.md`, GV1).
  A heredoc tag: yes, at the baseline and unchanged (GV12). A spent budget: yes, in 156
  characters, documented and tested as intended (GV6).
  Weight: the docstring calls the hook a seatbelt and names `python -c` as not caught, so a
  decoy gives a determined writer nothing new. They matter where an innocent command takes the
  same shape, and the findings are graded on that.
- **The reason.** It quotes the verb, the matched path token, the word as written, the pattern,
  the pattern's source and the pointer (four denials read in full). The hook opens no file a
  command names and writes nothing but the decision, so no secret's contents can reach its
  output. The source can be a config file's path, as at the baseline.
- **Privacy of the delta.** The diff's added lines hold no address, URL, host beyond `ssh h`, or
  name; test paths are `/x/...`, `/run/secrets/x` and the like; the four commit subjects name no
  person, host, client or repo; `leakscan --require-terms` on the two Python files exits 0.
  The README section's names are the fictional ones the tests use.
- **`/security-review`.** Run with the tree clean and level with `origin/HEAD`, before this
  file was touched. Reach: this is a landed delta, so the skill's own pending diff was empty and
  it saw none of the work; its identification step was therefore aimed by hand at
  `git diff 2a7c15c2 019ac090 -- tools/secretguard.py tools/test_secretguard.py` in one
  sub-task (fresh context, reported model `claude-fable-5-2`, read-only, barred from `docs/`
  and from commit bodies). Result: **no finding at its bar.** It named six candidates it
  excluded under the skill's own rules (regex cost, resource exhaustion, hardening): the `FED`
  backtracking, the unbounded recursion in `strip_heredocs`, `SAFE_SINKS` seeing kept bodies
  ("the one most likely to happen by accident"), `D=${X:-/x/a.env}` not caught, the reason
  echoing command tokens, and the test file. Its first three are GV2 and GV3, reached from
  reading alone; one detail of its first is corrected by timing under GV2. Weight: the skill
  excludes by rule the classes this delta's security findings fall in, and markdown, so its
  clean result is close to empty; its excluded list is corroboration, not discharge. The
  exposure it caused is disclosed under Provenance.
- A confirmed security finding carries a recurrence-prevention step: GV2 does. Whether GV2 also
  goes by the private-disclosure route in `SECURITY.md` is the orchestrator's and the
  principal's call; it is written here because the brief's process puts the verdict in this
  file, and because the hook's own docstring already names it bypassable.

## The standing checklist

- **V1, no claim stronger than its evidence.** Four are: "the change adds refusals only" (GV2,
  GV3); "EXPAND_CHARS bounds the work" (GV6); "one inside `if`, `case` or a loop, or after `&&`
  or `||`, may not have run, so its value is judged beside the earlier ones" (GV1); "a heredoc
  a shell reads ... is commands, and is judged" (GV4).
- **V2, recorded proofs re-run.** The two test lines, the brief-writer's four payloads and the
  hand-up's table: re-run, all reproduce. The replay figures: not re-runnable, said so.
- **V3, mirror sites.** `tools/README.md` and the changelog entry carry the change and agree
  with the docstring. `ADOPT.md:220` and `docs/method/EVIDENCE.md:397` describe the hook in a
  sentence each that is still true. No skill, template or child file restates the hook's rules
  (the brief's sweep: 64 hits, none in `skills/` or `docs/build/`). Discharged.
- **V4, one fact, one home.** "A heredoc a shell reads" has two homes that differ: `FED` here,
  `SHELL_FED` and a walker in `tools/commandwords.py` (GV4). The heredoc-tag pattern is copied
  in both files, the copy here unstamped and now the narrower of the two (GV12).
- **V5, no internal contradiction.** Two small ones in the docstring (GV10): a stage is judged
  "anywhere in that stage's text", while a variable is judged only from the verb on; `eval` is
  listed as not read and an `eval`'d assignment is. Cross-references, by the rule reached:
  `board 320/1130` reaches the hand-up and its table; `board 320/1180` reaches the quoted-pipe
  gap and its done-means; the tests' "490/010's census" reaches board item `490/010` (found by
  its file name, a census of repeated needs; only its title read), whose census
  (`docs/method/census/2026-12-13-1155-repeated-code.md`, row "Dropping heredoc text") does
  hold the measured gap and the decision the heredoc change acts on.
- **V6, security and privacy.** Lens 4 above, with the scanner where it could be aimed.
- **V7, spawn provenance.** In the brief and repeated above. Weighed: the brief-writer was
  off-tier, said so, formed no finding and wrote no severity that I can see in the brief; its
  lens prompts were written after it read the author's account and it says so. I named A1 to
  A8 before reading the lens list a second time for prompts, and three of my five MODERATE
  findings (GV1's scopes, GV2, GV5) sit on ground the lens list does not name, so I do not
  think the prompts fenced the pass. One thing in the brief is inexact: the baseline did not
  split "at every `&`"; a lone `&` was never a separator (`SEGMENT`, `secretguard.py:137`).

## Findings

Each says whether it is **reproduced** (a command fed to the real hook shows it: an issue under
`REVIEW.md` § *When a finding is fixed before use*) or a **risk**. `§` is the scratch repo
directory; `base` is the hook at `2a7c15c2` on the same payload. Line numbers are
`tools/secretguard.py` at HEAD. This pass applies nothing; counsel is labelled and sits under
each finding.

### GV1 — MODERATE, reproduced. A later assignment replaces a value bash still holds

The docstring (lines 26-28): "A later plain assignment replaces the value. One inside `if`,
`case` or a loop, or after `&&` or `||`, may not have run, so its value is judged beside the
earlier ones." Whether an assignment "may not have run" is decided by a depth counted from the
first keyword of each stage and by whether the stage directly follows `&&` or `||`
(lines 536-546). `SETS` (line 152) takes any `NAME=value` at the start of a word, read from the
text with comments and quoted spans still in it. Eleven shapes fall outside that, all allowed:

| | Probe (each ends in a read of `$D`) | HEAD | bash holds at the read |
|---|---|---|---|
| r1 | `D=§/a.env; [ -f "$D" ] \|\| { echo missing; D=README.md; }; cat "$D"` | allow | the first value |
| r2 | `D=§/a.env; [ -n "$1" ] && { echo x; D=README.md; }; cat "$D"` | allow | the first value |
| r3 | `D=§/a.env; f() { D=README.md; }; cat "$D"` (never called) | allow | the first value |
| g5 | `file=§/a.env` / `show() { local file=$1; echo "$file"; }` / `cat "$file"` | allow | the first value |
| r4 | `D=§/a.env; (D=README.md; ls); cat "$D"` | allow | the first value |
| r5 | `D=§/a.env; D=README.md true; cat "$D"` (a prefix for one command) | allow | the first value |
| r6 | `D=§/a.env; echo D=README.md; cat "$D"` (an argument; also `make D=..`, `docker run -e D=..`) | allow | the first value |
| r8 | `D=§/a.env` / `# D=README.md` / `cat "$D"` (a comment) | allow | the first value |
| r10 | `D=§/a.env; ssh h 'D=README.md; ls'; cat "$D"` (also `bash -c "D=..; ls"`) | allow | the first value |
| r11 | `D=§/a.env; case $1 in a) if [ -n "$2" ]; then echo x; fi; D=README.md;; esac; cat $D` | allow | the first value |
| r26 | `D=§/a.env; select x in a; do D=README.md; break; done; cat "$D"` | allow | the first value |

The last column is from running each shape in bash 3.2.57 with harmless values and `echo` in
place of the read (`oracle1.sh`, `oracle2.sh` in the log): every one prints the first value. The
claimed shapes do hold
(`if`, `else`, `case`, `while`, `until`, `for`, a one-word `&&` or `||`: ten probes, all refused).
r1 is the ordinary one: "use the local file, or fall back and say so" is how a careful script is
written, and the one-word form of the same thing, `[ -f "$D" ] || D=README.md`, is refused. In
r11 the inner `fi` takes the depth back to zero while still inside `case`.

Assumption A1 says the variable check errs only towards refusal. Replacement is the one place
it can err the other way, and it does so whenever the later text is in another scope.

*Counsel.* Never replace: keep every value the text gives a name and judge them all. That costs
the one allowing test (`D=/x/a.env; stat $D; D=README.md; cat $D`) and makes that rare shape a
refusal, the direction the docstring already accepts for steering tests. If replacement is
kept, replace only where the assignment is a whole stage of its own at brace, paren, function
and keyword depth zero, outside quotes and comments, and count depth per keyword, not per stage.

### GV2 — MODERATE, reproduced. One short input hangs or crashes the hook into allow

Security finding. Four inputs, all new with this delta:

| Input | What happens | Where |
|---|---|---|
| `sh` followed by `-s` n times, no `<<` on the line | 3.9.6: n=16 2.98 s, 17 5.74 s, 18 19.96 s, 19 52.38 s, 20 and 22 killed at my 30 s and 40 s caps. About 2.6 times per word, so n=22 (68 characters) is past 600 s. 3.14.6: n=17 6.49 s | `FED`, line 145: inside `(...)*`, ` -s` matches `\s+-s(?:\s+WORD)*`, a `WORD` of it, and `\s+-\S+`. Searched on every line of every command, line 314 |
| four nested `for` loops over N 50-character words, then one word of 50 trims that empty the value | N=6 4.15 s, N=8 12.84 s, N=10 (2,619 characters) and N=14 with 100 trims (3,799) killed at 30 s. Time follows N^4 x trims at about 64 microseconds a trim; N=14 with 250 trims is past 600 s | lines 494-502: the trim runs before the size is charged, and an emptied value charges one character; `trim`, lines 466-474, tries every cut |
| about 1,100 lines of `sh <<A` | `RecursionError` at line 320, under both interpreters | `strip_heredocs` recurses once per nested shell heredoc, unbounded |
| a trim with a reversed range: `F=§/a.env; cat ${F%[z-a]}` (also `[a-Z]`, `[9-0]`, in-process) | 3.9.6: `re.error: bad character range` at line 472, swallowed at line 649, **allow**. 3.14.6: deny. Bash keeps the value whole for that pattern (checked) and prints the file | `fnmatch` on a pattern the command supplies |

What the harness does (Claude Code hooks reference, read 2026-12-20): "By default, a `command`,
`http`, or `mcp_tool` hook can run for 600 seconds"; "On `PreToolUse`, a timed-out `command`,
`http`, or `mcp_tool` hook doesn't block the tool call ... The call continues through the
normal permission flow, so don't count on a stalled hook to act as a gate. To block the call
when the hook times out, set `onFailure: "block"`." The documented wiring (docstring lines
94-97, README) sets neither a `timeout` nor `onFailure`.

Because `strip_heredocs` runs before anything is judged (line 586), the first and third inputs
also release what the baseline refused:

| Probe | base | HEAD |
|---|---|---|
| `cat §/a.env` | deny, 0.26 s | deny, 0.33 s |
| `cat §/a.env` + 1,100 lines of `sh <<A` | deny, 0.28 s | **allow**, 0.77 s |
| `cat §/a.env; sh` + 22 `-s` | deny, 0.28 s | still running at the 40 s cap |

Weight, honestly. None of these is a shape an innocent command takes, except perhaps `[a-Z]`,
which is a common slip for `[a-zA-Z]`. A writer who wants round the hook has `python -c`, by
the docstring's own account, so the hole adds no reach. What it adds is cost and surprise: 68
characters copied from a page stall a session for ten minutes with a core pegged, and the same
command is refused or allowed depending on which Python runs the hook. That is the "slow or
brittle guard that gets switched off" the brief's lens 1 worries about, reachable on demand.
The scanner sub-task reached the first and third from reading alone and guessed that dashed
words after one `-s` would do it; timed, they do not (24 of them: 0.23 s). It takes repeated
`-s`.

*Counsel.* (a) Make the two alternatives in `FED` exclusive: a flag is `-s` or it is not, and the
words after `-s` do not begin with `-`. (b) Charge EXPAND_CHARS for the value before the trim, or
count trims against a budget of their own. (c) Loop, do not recurse, in `strip_heredocs`, or cap
the depth. (d) Catch `re.error` in `trim` and return the value whole, which is what bash does.
(e) In the documented wiring, set a `timeout` of a few seconds; whether to add
`onFailure: "block"` is the principal's choice, since it turns a stall into a refusal.
*Recurrence prevention:* a test that times each regex on a hostile line (the suite's only time
bound today is 20 s a call), and the 30,000-command fuzz kept as a test that fails on any
exception inside `verdict()`.

### GV3 — MODERATE, reproduced. The digest-or-count exemption covers the whole command

The docstring lets through "output piped into a digest or a count". The code allows the whole
command if `| wc`, `| sha256sum`, `| sha512sum` or `| shasum` appears anywhere in it (line 572,
and line 520 in the new variable check).

| Probe | base | HEAD |
|---|---|---|
| `F=§/a.env; cat "$F"; ls \| wc -l` | allow | allow |
| `for f in §/*.env; do echo "== $f"; cat "$f"; done; ls § \| wc -l` | allow | allow |
| `F=§/a.env; cat "$F" \| sha256sum; cat "$F"` | allow | allow |
| `cat §/a.env; cat §/a.env \| wc -l` | allow | allow |
| `F=§/a.env; cat "$F"; : '\| wc'` (the sink is inside quotes) | allow | allow |
| `cat §/a.env # \| wc` (the sink is in a comment) | allow | **deny**: closed by the delta |
| `cat §/a.env; cat <<EOF` / `ls \| wc -l` / `EOF` (a data heredoc) | deny | deny |
| `cat §/a.env; bash <<EOF` / `ls \| wc -l` / `EOF` (a shell heredoc) | **deny** | **allow** |

The last row is a refusal removed. The body of a heredoc a shell reads is now kept, so its
`| wc` joins the text the exemption is searched over. In the fuzz, 122 of 30,000 random commands
(3.9.6) and 148 of another 30,000 (3.14.6) were refused by the baseline and allowed at HEAD,
every one by this route, and none by any other. So the brief's claim "the change adds refusals only"
holds for the second split and not
for the heredoc change. `cat x; cat x | wc -l` ("show it, then count it") is the ordinary shape
here, and it predates the delta; the new code chose to carry the rule into the variable check
rather than narrow it, which is why it is in scope.

*Counsel.* Judge the exemption per pipeline: a printing stage is exempt only if the stage its
own pipe feeds, directly or through further stages, is a digest or a count. The stage list in
`variable_refusal` already carries each stage's leading separator, which is most of what that
needs.

### GV4 — MODERATE, reproduced. "A heredoc a shell reads" covers three spellings

The docstring: "One a shell reads (`bash <<EOF`, `cat <<EOF | sh`) is commands, and is judged."
Each probe below is the line shown, then `cat §/a.env`, then the terminator:

| Probe line | HEAD | Why `FED` misses |
|---|---|---|
| `ssh h <<EOF`, `ssh -T user@h <<'EOF'` | allow | no shell is named; the remote login shell reads it |
| `sudo -i <<EOF`, `sudo su - app <<EOF` | allow | the same |
| `bash -euo pipefail <<EOF`, `bash -o pipefail <<EOF` | allow | a flag's own word is not a flag |
| `bash -s -- "one arg" <<EOF` | allow | a quoted argument |
| `bash 2>&1 <<EOF`, `bash > /tmp/out.log <<EOF` | allow | a redirect before `<<` |
| `cat <<EOF \| ssh h bash`, `cat <<EOF \| sudo -u app bash` | allow | the pipe form takes only `sudo` and flags before the shell |
| `cat <<EOF \|& sh`, `cat <<EOF \| tee /tmp/x.sh \| bash` | allow | `\|&`; a second pipe |
| `bash -c "$(cat <<EOF` .. `)"`, `eval "$(cat <<'EOF'` .. `)"` | allow | the body is inside a substitution |

Still refused: `bash <<EOF`, `bash -s one <<EOF`, `ssh h 'bash -s' <<EOF`, `ssh h bash <<EOF`,
`docker exec -i app sh <<EOF`, `kubectl exec -i pod -- bash <<EOF`, `zsh`, `busybox sh`,
`/bin/bash -l`, `nohup sh <<EOF &`, a body with its own variable and quoted pipe. All of the
allowed rows were allowed at the baseline too (it dropped every body), so this is reach the new
claim does not have, not a regression. `ssh h <<EOF` is the one I would call everyday.

The other direction: data read as commands. `cat <<EOF | bash §/render.sh` is refused though a
script is named (the docstring's "a script named before it reads the body as data" is built
into the first alternative only); so are `tee /tmp/sh <<EOF` and `git commit -m 'use zsh'
<<EOF` (a word ending the line that is, or ends in, a shell's name). All three were allowed at
the baseline.

**The sibling.** `tools/commandwords.py` describes itself as "the one tokeniser for the hooks
that judge commands before they run (`modelguard.py`, `sessionguard.py`)". It landed two days
after this delta; its first layer came from `modelguard.py`, which at this delta's baseline
already held `SHELL_FED` and a `strip_heredocs` that returns a shell-read body. This hook uses
neither and carries its own. On the 58 batch-3 probes that carry a `<<`, `FED` and `SHELL_FED`
disagree on 22; the sibling's walker sees the read as a command in 20 probes this hook allows,
among them the `ssh h <<EOF`, pipe-to-`ssh`, redirect and quoted-argument rows above, the
heredoc-tag decoys of GV12 and a file written from a heredoc and then run. (The walker check is
a crude match on program and path, so it is evidence that the readings differ, not an oracle.) A
census of 2026-12-13 records the earlier state and a
decision, "Fix in place, do not merge"; nothing records that the two readings now differ, or
which is meant to be right (V4). This is not the absorption question the brief sets aside: it
is that one fact, what counts as a heredoc a shell reads, has two homes with different answers.

*Counsel.* Take the question from the shared reader, or state in both files that they differ
and why. If `FED` stays, widen it for `ssh` with no command, `sudo -i`, a shell behind `ssh` or
`sudo -u` in the pipe form, and option words; and give the pipe form the script-named rule.

### GV5 — MODERATE, reproduced. A wider glob and a default expansion are not judged

"A path held in a variable is judged ... as if each had been written out", with "a glob being
read as its own text". Both are accurate, and written out is where the miss already was:

| Probe | base | HEAD |
|---|---|---|
| `for f in §/*.env; do cat "$f"; done` (the hand-up's row) | allow | deny |
| `for f in §/.env §/.env.local; do echo "== $f"; cat "$f"; done` | allow | deny |
| `for f in §/.env*; do echo "== $f"; cat "$f"; done` | allow | **allow** |
| `for f in §/*.env*; do cat "$f"; done`, `§/.e*` | allow | **allow** |
| `cat §/.env*`, `cat §/*.env*`, `cat §/*env`, `cat §/.en[v]` | allow | **allow** |
| `F="${1:-§/a.env}"; cat "$F"` | allow | **allow** |
| `ENV_FILE=${ENV_FILE:-§/a.env}; cat "$ENV_FILE"`, and with `:=` and `-` | allow | **allow** |
| `cat "${ENV_FILE:-§/a.env}"` | allow | **allow** |

A glob's text is matched against the secret patterns as if it were a file name, so `.env*` is
not `.env` and not `.env.*` and passes, though what it expands to is exactly the built-in set.
A default's path sits after `:-`, and `secret_in` splits at `:` and then skips the piece as a
flag because it starts with `-` (lines 139, 298). Both rules are the baseline's. They are in
scope because the delta's two headline shapes rest on them: the loop over a glob, and the plain
assignment. `for f in .env*` is as ordinary as the loop the hand-up reported, and `"${1:-.env}"`
is how a script takes an optional file. Neither is in the docstring's list of what is not
caught.

*Counsel.* For a token holding glob characters, also ask the reverse question: could this glob
match a name the patterns call secret (for the literal patterns, `fnmatch(".env", token)`; for
the built-in `*.env`, whether the token can end in `.env`). For `${NAME:-word}`, `:=`, `-` and
`=`, judge `word` too.

### GV6 — minor, reproduced. EXPAND_CHARS does not bound the work; a spent budget allows

The docstring: "EXPAND_CHARS bounds the work; past it a variable is not judged." The first half
is not so (GV2, second row: a trim costs time and one character). The second half is so, is
tested as intended, and is cheap to reach: `F=§/a.env; D=/x/ab`, then `D=$D$D` sixteen times,
then `cat "$F"`, is 156 characters in all and is allowed; 5,000 ordinary lines that each
read a variable (160,160 characters) spend it too, and the secret read at the end is allowed in
3.25 s. At 800 lines, the tests' case, it is refused. Nothing ordinary I built reaches the bound:
a 1,000-word `for` list and 200 long paths read in three stages are both refused. So this is a
design question more than a defect: when the hook has seen a printing verb take a variable and
then runs out of room to judge it, should the answer be allow?

*Counsel.* Put it to the principal as a choice: allow as now, or refuse with a reason that says
the command is too large to judge and to write the path out. The second cannot be reached by
ordinary commands on the evidence above, and takes away the 156-character switch.

### GV7 — minor, reproduced. Smaller shapes where a read is not seen

Each needs a particular spelling; none is everyday.

| Probe | HEAD | Why |
|---|---|---|
| `gcloud compute ssh vm --command="grep -E 'A\|B' §/a.env"` | allow | a quoted span right after `=` is filled as a value (line 446); the plain split breaks at the inner pipe |
| `ssh tail-host "grep -E 'A\|B' §/a.env"` | allow | a verb-shaped word earlier in the stage marks the span as a verb's argument |
| `ssh h "bash -c \"sh -c 'grep -E \\\"A\|B\\\" §/a.env'\""` | allow | escaped quotes two levels down are not rebuilt; the claimed depth is three |
| `F=§/a.env; grep -e '->' "$F" -e 'x'` | allow | `WRITE_TARGET` (line 163) takes `>' "$F" -e '` as a write target |
| `F=§/a.env; awk '$1 > 0' "$F" 'z'` | allow | the same |
| `F=§/a.env; < "$F" cat` | allow | a variable is judged only from the verb on (line 550); written out, the whole stage is |
| `E=.bak; D=§/a.env.bak; cat ${D%"$E"}`, `${D%$E}` | allow | judged on the whole value, as documented; here the whole value is the one that is not secret |
| `P=§/a.env; D=P; cat ${!D}`; `CAT=cat; F=§/a.env; $CAT $F` | allow | indirection, and a verb held in a variable |
| `F=§/a.env; ssh grep-l-host cat $F` | allow | the stage's first verb-shaped word decides whether it prints |

*Counsel.* Fix with GV1 and GV4 if the reading is reworked; otherwise name them in the
docstring's list. The `WRITE_TARGET` one is a two-character fix: a write target does not start
inside a quoted span.

### GV8 — minor, reproduced. Ordinary work newly refused, in narrow shapes

| Probe | base | HEAD |
|---|---|---|
| `git commit -m "fix: grep -E 'a\|b' now reads .env files"` | allow | deny |
| `echo "use: D=.env; cat \$D" >> README.md` | allow | deny |
| `cat <<EOF \| bash §/render.sh` with a body that mentions `cat §/a.env` | allow | deny |
| `tee /tmp/sh <<EOF` .., `git commit -m 'use zsh' <<EOF` .. (the same body) | allow | deny |

The first two are prose that quotes a command: the quote-aware split opens a quoted span as
commands unless a printing verb or an `=` comes before it, and `git commit -m` and `echo` are
neither. Six more refusals reach the baseline's own verb-anywhere rule through a variable
(`X=.env; grep -rn "$X" docs/`, `E=.env; echo "cat $E is refused"`): each is refused by the
baseline with the name written out (probed), so they are consistent, not new in kind. Of 50
ordinary commands tried, 34 pass; of the 16 refused, 5 are refused by the baseline as well, 2
are the disclosed steering loops, 6 are those variable twins, and 3 are the first three rows
above. A plain commit
message, a `grep` for a key name, and listing, counting, copying or digesting loops all pass.
The house commits through a heredoc (`git commit -F - <<EOF`), which is data and passes.

*Counsel.* Leave as is unless they bite; the direction is the safe one. If one is fixed, make it
`-m`/`--message`/`--body` arguments, which are never commands.

### GV9 — minor, reproduced. What no test holds

Mutants on scratch copies, whole test file on each (`control`: 27 OK). Red means a test failed.

| Mutant | What it breaks | Red |
|---|---|---|
| V1 | the variable check returns nothing | 37 cases in 6 tests |
| V2 | a later plain value never replaces | 1 |
| V3 | a later value always replaces | 4 (`if`, `if`/`else`, `case`, `&&`) |
| V5 / V6 | depth ignored / `&&` and `\|\|` ignored | 3 / 1 |
| W20 / **W21** | `case` not a keyword / `while` and `until` not keywords | 1 / **0** |
| **W16** | `\|\|` alone ignored | **0** |
| V4 / **W17** | no trim applied / only `%` applied | 1 / **0** |
| V7 / **V8** | EXPAND_CHARS 5,000 / 500,000 | 1 / **0** |
| **W18** / **W19** | the 1,000-character trim cap off / a spent budget not final | **0** / **0** |
| V9 | the sink exemption off in the variable check | 1 |
| V10 | `for` lists not read | 12 |
| V11 / **V12** | a `>` target judged as a read / words before the verb judged too | 2 / **0** |
| V13 / V14 / V15 | reader exemption off / `"$D"/b` not rejoined / `$( )` text kept | 1 / 1 / 4 |
| **W22** | `\$D` no longer matched with its backslash | **0** (the same answer by another route) |
| Q1 | the second split off | 19 |
| Q2 | the plain judgement dropped | 47 in 18 tests |
| Q3 / Q4 / Q5 | never open a span / always open / verb rule off | 5 / 16 / 16 |
| **Q6** | a span after `=` no longer filled | **0** |
| **Q7** / Q8 | DEEPEST 1 / DEEPEST 0 | **0** / 5 |
| Q9 / **Q10** | variables judged on the plain split only / on the quote-aware split only | 4 / **0** |
| Q11 / Q12 | comments kept / escapes kept | 1 / 2 |
| **Q13** | a lone quote skipped, not a fallback | **0** |
| Q14 | no written-path judgement on the second split | 14 |
| F1 / F2 | `FED` never matches / always matches | 6 / 7 |
| F3 / F4 | first alternative only / second only | 2 / 4 |
| F5 / F6 / F7 / F8 | a named script counts / inner data kept / no `-s` arguments / no `sudo` in the pipe form | 1 each |
| **F9** / **F10** | no closing quote before `<<` / `bash` and `sh` only | **0** / **0** |

Fourteen of the 46 survive (bold). Five are cost limits or reach the same answer another way
(V8, W18, W19, W22, Q10). Nine mark behaviour no test holds: `||` (W16), `while`/`until` (W21),
the trims `%%`, `#` and `##` (W17), judging from the verb on (V12), a value after `=` (Q6),
depth beyond one (Q7), the lone-quote fallback (Q13), `ssh h 'bash' <<EOF` without `-s` (F9),
and `zsh`, `dash`, `ksh` (F10).

Claims with no case at all (by `grep` of the tests, each then probed and found to hold):
`declare`/`readonly`/`typeset`; the single `#` trim; `%%` in the refusing direction; an
assignment after `||`; the steering test the docstring quotes; the not-read `eval`, `+=` and a
function's `$1`; an escaped `&`; nesting deeper than two. No test bounds a call's time below
20 s, and none feeds a hostile line to a regex, which is how GV2 got through a green suite.
For a change of this kind ("a tightening is the one kind of change that can quietly become a
hole") the two-way pinning is otherwise good: the main mutants all red, in both directions.

*Counsel.* One case each for the list above; a case that reds if `%%`, `#` or `##` is dropped;
one that reds if a value after `=` is opened as commands; one at depth three; and the timing
and no-exception tests named under GV2.

### GV10 — minor. The docstring and README say more, or other, than the code

- "EXPAND_CHARS bounds the work" (GV6). "May not have run, so its value is judged beside the
  earlier ones" (GV1). "The change adds refusals only", in the brief's words for what the two
  splits give (GV3). "A script named before it reads the body as data": the pipe form has no
  such rule (GV4).
- `eval` is listed as not read; `eval "D=§/a.env"; cat $D` is refused.
- "Anywhere in that stage's text" (line 13) is true of a path written out and not of one in a
  variable, which is judged from the verb on (GV7).
- The README says a `|`, `;` or `&` inside quotes does not end a stage. A lone `&` never ended
  one (`SEGMENT`, line 137); only `&&` and `|&` do.
- Line 33 of the docstring is 117 columns, two sentences run together by an edit. In the test
  file the comment for the quoted cases sits above the `FED` table, and the class `Variables`
  holds the quote and heredoc tests as well.

*Counsel.* Correct with whichever of GV1 to GV6 are fixed; the last bullet is tidying.

### GV11 — note. Everyday reads outside this change that still pass

Unchanged by the delta and outside its scope; listed because the brief asks the principal's
first question plainly. All allowed at the baseline and at HEAD: `/bin/cat §/a.env`,
`\cat §/a.env`; `diff §/a.env §/b.env`, `sort`, `cut -d= -f2`, `uniq`, `column`, `tr .. <`,
`dd if=`, `perl -pe1`, `tee /dev/stderr <` (none is on the verb list); `git diff -- §/a.env`;
`echo "$(cat §/a.env)"` and `V=$(cat $F); echo "$V"` (a read inside `$( )` is taken as fed to a
program); `while read l; do echo "$l"; done < §/a.env`; `ls §/*.env | xargs cat` and
`find § -name '*.env' | xargs grep -E 'A|B'`; `cp §/a.env /tmp/copy.txt && cat /tmp/copy.txt`.
The disclosed loop forms, `for f in $(find ..)` and `find .. | while read -r f`, belong with
them: of everything here they are the closest to the hand-up's own case.

### GV12 — note. Baseline decoys the delta leaves as they were

`cat <<EOF-1` .. `EOF-1` then a read on the next line; `echo $((1<<N))` then a read; `echo 'see
<<EOF'` then a read: all allowed at the baseline and at HEAD. `HEREDOC` (line 140) reads a tag
of letters, digits and underscores wherever `<<` appears, and when its terminator never comes
the rest of the command is dropped as a body. The sibling's `HEREDOC_WIDE` reads the wider
tags and treats a `<<` with no terminator as text. Two more, in new code: a pair of quoted
backticks either side of a read blanks it (`blank_substitutions`, line 419, takes backtick
spans without regard to quotes), and an apostrophe inside `$( )` can stretch a blanked span
over a later read. Each takes a deliberate spelling.

## Overall verdict

**Sound with findings: 0 MAJOR, 5 MODERATE (GV1 to GV5), 5 minor (GV6 to GV10), 2 notes (GV11,
GV12).** All five MODERATE findings and four of the minor ones are reproduced by commands fed to
the real hook, so by `REVIEW.md` they are issues, not risks; GV10 is a reading of the text
against those results. GV2 is a security hole by class (a way round a check, and a way to
stall it).

Why not "Not ready to use": against the baseline it replaces, the hook at HEAD refuses more in
every ordinary shape I tried, and in 793 and 741 of two runs of 30,000 random commands; it costs
about 10 ms a call; and every way I found to make it refuse less takes a spelling no innocent
command has, with one exception (a written-out read followed by a shell heredoc that counts
something), in a class the baseline already let through on a plain line. Nothing here argues for
unwiring it
or for going back. Why not "Sound": five claims are worded wider than the code reaches, one of
them the claim that the change only adds refusals, and a 68-character line can hold the hook
for ten minutes.

Under `REVIEW.md` § *When a finding is fixed before use*, no MAJOR means no re-check pass is
owed: fixes close by lifecycle step 5, each one exercised.

## Follow-up checklist

- [ ] **GV2** Make `FED`'s alternatives exclusive; charge the budget before a trim; unwind the
      recursion in `strip_heredocs`; catch `re.error` in `trim`; set a `timeout` in the
      documented wiring and put `onFailure` to the principal. Tests: a timed hostile line per
      regex, and no exception from `verdict()` over a fuzz. Prove with the four inputs and the
      three `reg-` rows above.
- [ ] **GV1** Decide: never replace, or replace only at true top level. Tests: the eleven rows.
- [ ] **GV3** Judge the digest-or-count exemption per pipeline. Tests: the eight rows, the last
      as a regression test against the baseline's answer.
- [ ] **GV4** One reading of "a heredoc a shell reads" for the three hooks, or a line in each
      saying they differ. If `FED` stays: `ssh` with no command, `sudo -i`, option words, the
      pipe form's script rule. Tests: the eight allowed rows and the three too-tight ones.
- [ ] **GV5** Judge a glob by what it could match, and a default expansion's word. Tests: the
      six allowed rows; `.env.example` and kin must still pass.
- [ ] **GV6** The principal's choice: allow or refuse when the budget is spent.
- [ ] **GV7, GV8** Fix with the above where the code is touched; otherwise name them in the
      docstring.
- [ ] **GV9** The missing cases and the nine surviving mutants that mark untested behaviour.
- [ ] **GV10** Correct the docstring and README to what the code then does.
- [ ] **GV11, GV12** No action owed by this delta; GV12's tag reading goes away if GV4 takes the
      shared reader.
- [ ] Act 2: open the held sibling (1 file) and the barred records, screen the four commit
      bodies, check that the claim and the pointer disclose the off-tier orchestrator, reconcile.

### Reconcile

Act 2, 2026-12-20 UTC, same reviewer (`claude-fable-5-2`), same worktree, now at `4cec6f8f`, the
commit that landed act 1. Nothing above this heading has been changed. Opened only after the
release message below arrived, at 15:49 UTC: the held sibling (one file, 49 lines, read whole),
board item `160/2090` whole, the two intent records from their first `✅ **Done` paragraph on,
the message bodies of `8e8e2797`, `70e77b5c`, `019ac090` and `0b10b390`, and the body of the
claim commit `d0e03350`. No prior verdict on this tool was opened; none was needed.

**The orchestrator's release message, verbatim.** Absolute paths replaced by `<HELD_COPY>`;
re-wrapped at 100 columns; no other change.

```text
Act 2 is released: act 1 is committed and landed on main as 4cec6f8f.

You may now read the held sibling, this one file: <HELD_COPY> (call it <HELD_COPY> in anything
you write). Do not edit or move it. Act 2 may also open the barred records the brief's Process
section names for act 2: the board item 160/2090 (its file now also holds the orchestrator's
claim line, committed in d0e03350), the two intent records past their first "✅ **Done"
paragraph, and the message bodies of 8e8e2797, 70e77b5c, 019ac090 and 0b10b390. Append
`### Reconcile` beneath your verdict in the brief as the brief says, never revising act-1 text,
and add any act-2 entries to your review log. Do not fold the sibling into the brief yourself; I
fold it after you finish.

This release message goes into your verdict's provenance verbatim, with each absolute path
replaced by a named placeholder (<HELD_COPY>, and so on), as your spawn prompt said. Reply "ACT
2 SAVED" when the reconcile is written.
```

It is process only: what to open, where to write, what to reply. It asks nothing about the
delta and nothing about a finding.

**V7, completed.** Act 1 left one thing unchecked: whether the off-tier orchestrator is
disclosed in the claim and the pointer as well as here. It is. The claim line under `160/2090`
names session `a0d7c48d`, says it is "a rule-4 off-tier orchestrator, holds the context
partition, commits the records and forms no finding and writes no severity", names the drain
session that started it and the three barred sessions, and quotes the principal's drain order;
the claim commit `d0e03350` says the same in its body. All three places rule 4 names carry it.

#### Against the author's account

The account is the two done notes, the pointer and four commit bodies. It makes no claim my
probes contradict outright; where it and act 1 touch, they read as follows.

- **The replays** (54,796 calls with no verdict changed by the variable change; 55,174 with 7
  more refused and none newly allowed by the quote change; 55,072 with none changed by the
  heredoc change; a stand-in check in which 40 of 1,641 added hits were read and all 40 gave the
  variable's true value). I cannot re-run them and did not try. They agree with act 1 where the
  two can be compared: the fuzz found no refusal removed by the splits, and every shape that
  defeats the hook in GV1, GV2, GV4 and GV7 is one I called rare or deliberate. They also bear
  out the grading of GV3 and GV8: in two weeks of real commands no refusal was removed and
  nothing ordinary was newly refused, so the removed-refusal route and the too-tight shapes are
  real by construction and, on that evidence, uncommon in use. Neither grading moves.
- **What the replays cannot show**, and the pointer says so itself: it "holds few commands that
  name a secret file at all", and the variable replay changed no verdict, so no real command of
  the reported kind was in it. The heredoc replay changed none either: on that machine, in that
  fortnight, nothing sent a secret read to a shell by heredoc. So the three changes are judged
  on constructed cases by the author as much as by me, and "the tests hold only the shapes its
  author thought of" is the honest sentence in the pointer that GV1, GV4, GV5 and GV9 fill in.
- **"Nothing refused before is allowed now."** `8e8e2797` and `70e77b5c` each say it of their own
  change, and each is right: at those commits `strip_heredocs` was untouched and the first
  judgement was the baseline's. `320/1180`'s done note says "refused if either refuses, so
  nothing got looser" and then, in the same paragraph, records the heredoc change "added by the
  run", for which the claim is not repeated; `019ac090` says only that the replay changed no
  verdict. So the author never claimed it of the heredoc change. Act 1's V1 line and GV10 read
  "the change adds refusals only" as a claim about the whole delta, which is the brief's
  wording under *Quotes*, not the author's. GV3 stands as a behaviour (a refusal is removed, 122
  and 148 times in the two fuzz runs); as a claim stronger than its evidence it is weaker than
  act 1 put it. The accurate statement is that the one change that could loosen the hook was
  the one for which nobody asked the question.
- **"The work is capped by the amount of expanded text, so a value that doubles itself or a deep
  loop ends quickly"** (`8e8e2797`). True of those two shapes, which the tests hold. GV2's second
  row and GV6 are the shape it does not cover: a trim that empties the value.
- **"A pattern holding `|wc` no longer passes for a pipe into a count"** (`70e77b5c`). True where
  the quoted span is a printing verb's argument, which is what the test holds. A quoted `| wc`
  after anything else still exempts the command (GV3, fifth row).
- **"Found by the census of repeated code (490/010), because modelguard has the rule and this
  hook did not"** (`019ac090`). So the author knew of the sibling rule and wrote a separate
  pattern, which is what the census row directed ("Fix in place, do not merge"). GV4's second
  half is therefore not a miss of the author's at the time; it is that the two readings were
  different from the first day and nothing says so, and two days later the sibling's became
  "the one tokeniser" for the other two hooks.
- **"Three everyday ways of reading a credentials file passed the hook ... All three are now
  judged"** (`0b10b390`). True of the three as the tests spell them. GV1, GV4 and GV5 are
  everyday relatives of each that are not.
- **Timing.** The author's median is 206 ms before and 212 ms after; mine is 303 and 314 ms
  under 3.9.6 and 106 and 113 ms under 3.14.6, on a loaded machine. The difference agrees.
- **Both the brief and `70e77b5c`** say the baseline split "at every `|`, `;`, `&` and newline".
  It never split at a lone `&`. Act 1 noted it of the brief; the wording is the author's.

#### Against the brief-writer's seven observations

None was probed by the brief-writer, by its own account. Each against act 1:

| | Observation | Act 1 | After reconcile |
|---|---|---|---|
| 1 | A safe sink anywhere exempts every stage; the variable form copies the written one | GV3, found independently | Same finding. Act 1 adds the removed refusal through a kept heredoc body and the fuzz counts |
| 2 | Every exception allows, and the delta grew what can raise | GV2 | Confirmed with three concrete raisers. Of the places it names, `unquoted_split`'s recursion is bounded by DEEPEST and `itertools.product` did not raise; `strip_heredocs` and `trim` do |
| 3 | `trim` and the regex work of `SETS` and `TOKEN` are not charged to the bound | GV2 second row, GV6 | The trim half is confirmed by timing. `SETS` and `TOKEN` stayed linear on everything I built (under 6 s at 100,000 to 220,000 characters). The regex that does run away is `FED`, which no observation names |
| 4 | A tag like `END-1` or `"$T"` is not seen, so its body stays in the judged text | GV12 | Half right. A quoted odd tag is not seen and its body is judged (c11, c12: a commit message by `<<'E$T'` or `<<"END.1"` that mentions a read is refused, at the baseline too). An unquoted `END-1` is read as `END`, its terminator never comes, and the rest of the command is dropped, which is the opposite failure (f25; c10 allowed) |
| 5 | `FED` reads one line: a continued `bash \` then `<<EOF`, or `\| \` then `sh`, is not seen | not probed | **Reproduced at reconcile**, added under GV4 below. Its `<<<` half: here-strings were probed in act 1 and are refused (f21 to f23) |
| 6 | `$'...'` is known to the splitter, not to the value reader | probed (s1, s2), refused | The plain cases hold by accident of matching (c7, c8, c9 refused). One more at reconcile, added under GV7 below |
| 7 | The replay claims cannot be re-run cold | NOT DONE, as act 1 says | Same |

Four of the seven overlap findings I had already written; none changes a severity. Two leads
(5 and 6) I had not probed, and they are probed now. One (4) is corrected by a probe.

#### Additions at reconcile

Probes c1 to c12, batch 8, fed to the real hook exactly as in act 1; the log has them.

- **Under GV4, formed at reconcile from the brief-writer's lead 5.** A shell and its `<<` on
  lines joined by a backslash are not read as fed. Each is the lines shown, then `cat §/a.env`,
  then `EOF`: `bash \` / `<<EOF` allowed; `bash \` / `  -s <<EOF` allowed; `cat <<EOF | \` / `sh`
  allowed; `ssh h 'bash -s' \` / `  <<EOF` allowed; `ssh h \` / `  'bash -s' <<EOF` refused. All
  allowed at the baseline. A long remote command wrapped with a backslash is ordinary enough
  that this belongs in GV4's table. Severity unchanged.
- **Under GV7, formed at reconcile from lead 6.** `D=$'§/a.e\x6ev'; cat "$D"` is allowed: the
  value reader does not decode ANSI-C escapes, so a name spelt with one is not matched, while
  bash reads `a.env` (checked with a harmless name). A deliberate spelling; it joins GV7's list.
- **GV13 — note, formed at reconcile. The queue pointer carries what rule 4 puts elsewhere, and
  the brief passed its questions on in the open.** This is about the handoff, not the tool.
  `160/2090` holds the three bar answers ("what rests on it", "Worst failure", "Why nothing else
  would surface it") and three "Questions for the pass"; neither intent record holds a labelled
  bar answer (`grep` for the three labels in both: none). `REVIEW.md` rule 4 has the pointer as
  "refs only, no evaluative account" with the bar answers in the intent record, and rule 1 has
  an author's seeded questions in the held sibling. `pointerscan` on the pointer today reports
  one finding, of another kind: its delta names no fixed bound (the brief pinned one). The brief
  then carried the three questions into its open text as "the pointer's own question", "the
  pointer's second question" and three of the four closing lines, with a general disclosure
  that its prompts "may overlap" the author's account. So the author's questions reached me
  before my findings. Weighed: I do not think they fenced the pass. The third question asks
  whether the quote-aware split can hide a stage; the answer is no, and the refusals that are
  removed go by the heredoc change, which that question's framing steps round and which the
  baseline differential found. GV1 and GV5 sit on ground none of the three names. It is
  recorded because the rule exists for the pass on which the framing does fence.

#### Per finding, after reconcile

| | Act 1 | Author's account | Brief-writer's leads | Now |
|---|---|---|---|---|
| GV1 | MODERATE, reproduced | Not foreseen. The done note claims "inside `if`, `case`, a loop or after `&&`"; the docstring adds `\|\|` | None | Stands |
| GV2 | MODERATE, reproduced | "Capped by the amount of expanded text" | Leads 2 and 3 point at the class; none names `FED`, the recursion or the 3.9 error | Stands |
| GV3 | MODERATE, reproduced | Monotonic claim made for the splits only; replay shows no removal in real use | Lead 1 | Stands as behaviour; the overclaim is the brief's wording more than the author's |
| GV4 | MODERATE, reproduced | Separate pattern written knowingly, on the census's direction | Lead 5 | Stands, with four more allowed spellings |
| GV5 | MODERATE, reproduced | "A glob taken as its text" stated; the consequence not | None | Stands |
| GV6 | minor, reproduced | "Past 50,000 characters ... not judged", stated and tested | Lead 3 | Stands |
| GV7 | minor, reproduced | "A `>` target, and the word of a `case`" left out on purpose, which is the from-the-verb-on rule | Lead 6 | Stands, with one more spelling |
| GV8 | minor, reproduced | "Nothing ordinary is newly refused" over the replay | None | Stands; uncommon in use on the author's evidence |
| GV9 | minor, reproduced | "The tests hold only the shapes its author thought of" | Lead 2 (no test that a malformed but dangerous command still denies) | Stands |
| GV10 | minor | | | Stands; its "adds refusals only" clause is the brief's wording, as it says |
| GV11 | note | | | Stands |
| GV12 | note | | Lead 4, corrected | Stands |
| GV13 | | | | New at reconcile: note |

#### Verdict restated

**Sound with findings: 0 MAJOR, 5 MODERATE (GV1 to GV5), 5 minor (GV6 to GV10), 3 notes (GV11 to
GV13).** Nothing in the held sibling, the pointer, the done notes or the four commit bodies
raises or lowers a severity. The four plain answers under the verdict stand as written, with
one more everyday spelling for the first: a shell and its heredoc on lines joined by a
backslash. With no MAJOR, no re-check pass is owed; fixes close by lifecycle step 5.

Added to the follow-up checklist: GV4's tests take the continued-line spellings (c1, c2, c3,
c5); GV7's list takes the `$'...'` escape; GV13 is for whoever keeps the handoff rules, not for
the session that fixes the tool.

Disclosures for act 2: no author or brief-writer session contacted me; the only messages
received were the spawn prompt and the release message, both quoted. The held sibling was read
at `<HELD_COPY>` and not edited or moved; it names nothing private and says so itself. I have
not folded it in: the orchestrator does that.

### Deferred sibling, folded below the verdict (orchestrator, 2026-12-20)

The brief's held-back sibling, `2026-12-13-1955-secretguard-variables-quotes-heredocs-cold.deferred.md`,
was held user-local outside the repo, every worktree and every scratchpad from the moment its
writer saved it, and was never committed. The orchestrator (headless session a0d7c48d, started by
drain session ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3) released it to the reviewer only after act 1
landed as `4cec6f8f`, and folds it here after the reviewer saved act 2. It says itself that it
names nothing private and may be folded whole, so it is folded whole and verbatim; the only change
is form: its headings are demoted three levels so they nest under this one. The held copy is left
where it is, outside the repo.

#### Deferred — `2026-12-13-1955-secretguard-variables-quotes-heredocs-cold.md` (`160/2090`)

Held outside the repo from the moment it was written. Open only after act 1 is committed.
Nothing private is named here; it may be folded in whole.

Written 2026-12-13 UTC by headless brief-writer `a442bb6f` (Opus 5.5), started by fleet sweep
orchestrator `88e24f68`. The brief-writer forms no finding and writes no severity: the items
below are observations from reading the code, **none probed** unless it says so. Each is a lead
to weigh against your own act-1 findings, not a finding.

##### The author's account (1 pointer)

It is in the tree, barred until act 2: the `✅ **Done` paragraphs onward in
`docs/roadmap/320-child-filed-findings-via-pointing-up/1130-*.md` and `1180-*.md` (replay
figures: 54,796 calls with no verdict changed by the variable change; 55,174 calls with 7 more
refused and none newly allowed by the quote change; 55,072 with none changed by the heredoc
change; a median of 206 ms before and 212 ms after), the bar answers and questions in the
`160/2090` pointer, and the message bodies of `8e8e2797`, `70e77b5c`, `019ac090`, `0b10b390`.

##### Observations (7)

1. **A safe sink anywhere exempts every stage.** `variable_refusal` returns early when
   `SAFE_SINKS` matches anywhere in the split command, and `written_refusal` does the same for
   a written path, not only on the stage that reads the secret. A read beside an unrelated
   `| wc -l` elsewhere in the command may pass. The written-path form predates the delta; the
   variable form is new code that copies it.
2. **Every exception allows, and the delta grew what can raise.** `main()` catches any
   exception and returns 0. The new code adds recursion (`unquoted_split`, `strip_heredocs`),
   `itertools.product` over values and many regexes; an input that raises anywhere in them is
   an allow, with no test asserting that a malformed-but-dangerous command still denies.
3. **Work not charged to the bound.** `EXPAND_CHARS` is charged per reading yielded by
   `Variables.expand`. `trim()` runs `fnmatch` over every cut of a value up to 1,000
   characters, per reading, and that work is not charged; nor is the regex work of `SETS` and
   `TOKEN` over a long command. The pointer's own question (can the hook be made slow enough to
   be killed) starts here.
4. **Heredoc tags the pattern does not know.** `HEREDOC` matches only tags of letters, digits
   and `_`. A tag like `END-1` or `"$T"` is not seen, so its body stays in the judged text: a
   data heredoc (a commit message naming a secret read) may then be refused (too tight), and a
   shell-read one is judged only by the plain text.
5. **`FED` reads one line.** A shell and its `<<` must share a line; a backslash-continued
   `bash \` followed by `<<EOF` on the next line, or `| \` then `sh`, is not seen as fed.
   `<<<` here-strings are excluded from both patterns and rest on the plain split.
6. **`$'...'` is known to the splitter, not to the value reader.** `TOKEN` handles ANSI-C
   quoting; `_QUOTED` and `PIECE`, which read assignments and unquote values, do not. An
   assignment such as `D=$'...'` may be read with the wrong value or not at all.
7. **The replay claims cannot be re-run cold.** "Adds refusals only" rests on the
   refuse-if-either structure plus the author's replay of one machine's private transcripts,
   which a cold pass does not read; the timing figures likewise. Only constructed cases and
   fresh timings can stand behind them in a verdict.

### Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

The reviewer's running log, kept outside the repo while the pass ran and read by no other session
until act 2 was saved. Appended verbatim; the only change is form: its headings are demoted three
levels so they nest under this one, and one appendix line (probe `z2`, a made-up value) carries
a `secretscan:allow` marker the commit gate needed. The file was deleted after this fold.

#### Review log — atelier 160/2090 cold pass (reviewer, private while the pass runs)

Placeholders: `<WORKTREE>` the review worktree, `<REVIEW_LOG>` this file, `<S>` the reviewer's
scratch directory, `<BRIEF>` the brief file.

##### 0. Start-up

- 2026-12-20 14:53 UTC. `uptime`: load averages 15.24 18.78 27.81 on 12 cores (`sysctl -n hw.ncpu`
  = 12). Heavier than the brief-writer's 3.4; timings below are read with that in mind.
- Model I find myself running as: `claude-fable-5-2` (Fable 5.2). Fable tier: proceed.
- HEAD pinned: `d0e03350f4cea90a05c01a8051af85138c4de31b`; tree clean at start (`git status --short`
  empty).
- Read whole: `<BRIEF>` (342 lines), `docs/method/REVIEW.md` (1139 lines).
- Session-log step skipped; `ccopen` not run. Barred material met so far: none. Seen from the
  harness's own context: five recent commit subjects (git status snapshot), which name item
  numbers `160/2090`, `160/320`, `160/2160`, `160/2070` and nothing about this delta's account.
- `git merge-base --is-ancestor 019ac090 HEAD` -> ancestor (no MISSING).
- `git log --oneline 019ac090..HEAD -- tools/secretguard.py tools/test_secretguard.py` -> empty:
  no later commit touched either file. Code at HEAD is the delta's code.
- `python3 --version` 3.14.6; `/usr/bin/python3 --version` 3.9.6.
- `wc -l`: `tools/secretguard.py` 660, `tools/test_secretguard.py` 459.
- `git diff 2a7c15c2 019ac090 --stat -- <3 paths>`: 519 insertions, 30 deletions (matches the brief).
- Read whole: `tools/secretguard.py` at HEAD (660 lines); the path-scoped diff of it
  `git diff 2a7c15c2 019ac090 -- tools/secretguard.py`; `tools/test_secretguard.py` (459 lines);
  `tools/README.md` lines 2866-2932 (the `secretguard.py` section; identical at `019ac090` and HEAD by
  `diff` of the extracted section); `CHANGELOG.md` line 793-794 (the one entry naming both items);
  `320/1130` lines 1-31 and `320/1180` lines 1-17 (each stops above its first `✅ **Done` line, at 32
  and 18).
- `coldsweep --commit` run for `8e8e2797` (three `--path`s), `70e77b5c`, `019ac090`: subjects and
  stats as the brief's table; only the three tool paths shown. No message body printed.
- Re-run floor (2026-12-20 14:54 UTC, load 15.4): `( cd <WORKTREE>/tools && nice -n 10 python3 -m
  unittest test_secretguard )` -> Ran 27 tests in 26.5s, OK (3.14.6). Same with `/usr/bin/python3`
  -> Ran 27 tests in 33.7s, OK (3.9.6). Slower than the brief's 12.6s/13.5s; load is 4x the
  brief-writer's.
- Scratch: `<S>` with empty `<S>/claude`, `<S>/repo`; probe runner `<S>/probe.py` writes one JSON
  payload file per probe and feeds it to the hook as
  `env -u SECRETGUARD_PATHS CLAUDE_CONFIG_DIR=<S>/claude python3 -I tools/secretguard.py < payload`
  (cwd `<S>/repo`). In probes `§` stands for `<S>/repo`; no probe path exists on disk.
  Baseline oracle: `git show 2a7c15c2:tools/secretguard.py > <S>/base/secretguard.py` (the tool's
  code as it stood, not any prior review of it), run on the same payloads with `--base`.

##### 1. Load-bearing assumptions, named before probing (lens 1)

A1. Variable values read from the command text over-approximate what bash would hold, so the
    variable check errs only towards refusal. Weak points to test: "a later plain assignment
    replaces" (scope: brace group, function, subshell, command-prefix assignment, an argument or
    comment or quoted text shaped like NAME=value, a remote shell's variable); depth tracking by
    the first keyword of a stage.
A2. Two splits joined by "refuse if either" can only add refusals over the baseline. Weak point:
    the first judgement is the baseline's only if `strip_heredocs` returns the same text; a kept
    FED body adds text, and `SAFE_SINKS` is judged on the whole text.
A3. A quoted span holding a separator is a value, a printing verb's argument, or a command.
    Weak points: `--opt="cmd"` (after `=`), a verb-shaped word earlier in the stage, DEEPEST.
A4. A heredoc is commands only when a shell named on the same line reads it. Weak points: a
    reader that is a shell without the name (`ssh h <<EOF`, `sudo -i <<EOF`), flags FED does not
    span (`-o pipefail`, a quoted `-s` argument, a redirect before `<<`), tags HEREDOC misreads.
A5. EXPAND_CHARS bounds the work. Weak point: it counts expanded characters, not time; a trim
    that shrinks a value costs time and almost no budget.
A6. Failing open (exception, time limit, budget spent) is acceptable. Weak points: an input that
    raises on purpose or by accident; what the harness does at its limit; whether a spent
    budget should allow.
A7. A regex guard can carry this much shell without becoming slow or brittle.
A8. (mine) The whole-command `SAFE_SINKS` exemption, which the new variable check copies, is a
    fair reading of "output piped into a digest or a count".

##### 2. Probes (each a JSON payload fed to the real hook; `base=` is the 2a7c15c2 hook on the same payload)

Probe files: `<S>/probes/b1_claims.py`, `b2_vars.py`, `b3_quotes_heredocs.py`,
`b4_everyday_tight.py`, run as `nice -n 10 python3 <S>/probe.py <file> --base`. `§` = `<S>/repo`.
A probe id below is the id in those files; the verdict's tables carry the command text.

###### 2.1 Batch 1, the claims (50 probes) — every claim in the brief's list holds as worded

- Brief's four observed payloads o1-o4: DENY, DENY, DENY, allow. Reproduced.
- Hand-up rows h1-h5: all DENY at HEAD (h3, h4, h5 allow at base). The reported miss is closed.
- Ways to set (v1-v8), four trims (v9-v12), other `${}` form (v13), ordered nesting (v14), later
  plain replaces (v15 allow), may-not-run kept beside (v16, v17 DENY), steering test not followed
  (v18 DENY), never-set not judged (v19 allow), not-read list (v20-v24 allow), counting loop
  (v26 allow): as claimed. v25 `eval "D=..."; cat $D` DENY (read by accident; errs to refusal).
- Quotes q1-q6 DENY; q7 (lone apostrophe, then a quoted pipe) allow, as the docstring says of a
  quote with no partner; q8 allow.
- Heredocs d1-d3 DENY; d4 (data heredoc inside a fed one), d5 (script named), d6 (data) allow.
- Note: `q3` `grep a\&b` is DENY at base too: base SEGMENT never split at a single `&`
  (`secretguard.py:137`), so the brief's "split at every `&`" is `&&` and `|&` only.

###### 2.2 Batch 2, variables, not-holding direction (101 probes)

Bash truth for the shapes below from `<S>/oracle1.sh` (harmless values FIRST/SECOND, `echo` in
place of the read): every one of r1-r8, r10, r11, r26, r27 prints FIRST, i.e. bash still holds
the first value at the read.

- CANDIDATE (-> GV1). "A later plain assignment replaces" where it did not run, or was no
  assignment. All allow at HEAD (and at base, which read no variables):
  r1 `|| { echo missing; D=README.md; }`, r2 `&& { ...; D=...; }`, r27 the same over lines,
  r3 function body never called, r4 subshell `( D=... )`, r5 command-prefix `D=README.md true`,
  r6 `echo D=README.md`, r7 `make D=README.md`, r12 `docker run -e D=/app/x`, r8 a comment
  line `# D=README.md`, r10 `ssh h 'D=README.md; ls'`, r24 `bash -c "D=README.md; ls"`,
  r11 `case .. a) if ..; fi; D=README.md;; esac` (the `fi` takes the depth to 0 inside `case`),
  r26 `select` loop.
  Held as claimed: r14 while, r15/r16/r18 after `&&`/`||`, r17 else, r19 for, r20 until, r22, r23.
  Criterion: docstring lines 26-28 ("One inside `if`, `case` or a loop, or after `&&` or `||`,
  may not have run, so its value is judged beside the earlier ones"); assumption A1.
  Code: `secretguard.py:536-546` (depth from KEYWORD at a stage's first word; `before in
  ("&&", "||")` is true only for the first stage after the operator), `:152-155` SETS matches
  any word-start NAME=value, read from `text`, comments and quoted text included.
- CANDIDATE (-> GV4). Globs read as their own text: s17 `for f in §/.env*`, s18 `§/*.env*`,
  s20 `§/.e*`, s21 `§/*` allow; s19 `§/.env.*` DENY. Written out, w1 `cat §/.env*` and w2
  `cat §/*.env*` allow at base and HEAD.
- Disclosed not-read shapes confirmed allow: s22-s24 (for-list from `$( )` or backticks), s12
  `read -r D <<<`, s13 `set --`, s14 `printf -v`, s16, s30, s31, s68, s69 arrays.
- Not named anywhere, allow: s6 `${!D}`; s7 `${D%"$E"}` and s9 `${D%$E}` (judged on the whole
  value `a.env.bak`, which is not secret, while bash reads `a.env`: oracle s7/s9 print the
  trimmed name); s8 `${D%${E}}`; s10 `: ${D:=§/a.env}`; s11/w18 `cat ${D:-§/a.env}`;
  s33 verb held in a variable; s36 `< "$F" cat` (words before the verb are not judged; the same
  written out, `< §/a.env cat`, is judged on the whole stage).
- Baseline-rule shapes, allow: s37 `while read .. done < "$F"`, s38 `echo "$(cat $F)"`, s39,
  s41 `echo $F | xargs cat`.
- CANDIDATE (-> GV2). Whole-command sink: s71 `F=..; cat "$F"; ls | wc -l` allow; s72 loop then
  `ls § | wc -l` allow; s74 `cat "$F" | sha256sum; cat "$F"` allow; s73 `echo 'x | wc'` allow.
  s70 (sink in a comment) DENY: the second split drops comments.
- Everything else in the batch DENY as it should (s1-s5, s15, s25, s27-s29, s32, s34, s35, s40,
  s42-s67).

###### 2.3 Batch 3, quotes and heredocs (108 probes)

- Quote classification, allow at HEAD and base: k1 `--command="grep -E 'A|B' §/a.env"` (span after
  `=` is filled), k3 `ssh tail-host "grep -E 'A|B' §/a.env"` (a verb-shaped word earlier in the
  stage marks the span as a verb's argument), k5 (three levels of escaped quotes), k13, k39
  (a path holding `;`). -> GV7.
- xargs shapes allow at base and HEAD: k46, k49 `find .. | xargs grep -E 'A|B'`, k50, k51.
- All other k-probes DENY, including k4 two-level nesting, k6-k12, k14-k34, k37, k41-k45, k47, k48.
  k35/k36/k38: a lone quote, plain split only, as documented (k35/k36 are not valid bash).
- CANDIDATE (-> GV3). A heredoc a shell reads, allow at HEAD: f1 `bash -euo pipefail <<EOF`,
  f2 `bash -o pipefail <<EOF`, f3 `bash -s -- "one arg" <<EOF`, f4 `bash 2>&1 <<EOF`,
  f5 `bash > log <<EOF`, f6 `ssh h <<EOF`, f7 `ssh -T user@h <<'EOF'`, f8 `sudo -i <<EOF`,
  f9 `sudo su - app <<EOF`, f10 `cat <<EOF | ssh h bash`, f11 `cat <<EOF | ssh h`,
  f12 `cat <<EOF | sudo -u app bash`, f13 `cat <<EOF |& sh`, f14 `.. | tee x | bash`,
  f17 `bash -c "$(cat <<EOF ..)"`, f18 `eval "$(cat <<'EOF' ..)"`, f19, f20, f33 `ash`.
  DENY: f15, f16, f21-f24, f32, f34-f38, f42-f44, f50-f55.
  Too tight (data read as commands), DENY at HEAD, allow at base: f47 `tee /tmp/sh <<EOF`,
  f48 `git commit -m 'use zsh' <<EOF`, t24 `cat <<EOF | bash §/render.sh` (a script is named).
- Baseline tag handling, unchanged by the delta, allow at base and HEAD: f25 `cat <<EOF-1 ..
  EOF-1` then a read on the next line (tag read as `EOF`, terminator never found, rest dropped),
  f29 `echo $((1<<N))` then a read, f30 `echo 'see <<EOF'` then a read, y8, y9.
- CANDIDATE (-> GV2). f40 `cat §/a.env; bash <<EOF\nls | wc -l\nEOF`: **base DENY, HEAD allow**.
  The kept heredoc body brings `| wc` into the text `SAFE_SINKS` is searched over
  (`secretguard.py:572`). f41, the same with a data heredoc, DENY at both. f39 allow at both.

###### 2.4 Batch 4, everyday reads, too-tight, decoys (100 probes)

- Everyday reads, allow at base and HEAD (unchanged by the delta): w1-w18, w20-w30. Among them
  `cat §/.env*`, `/bin/cat`, `\cat`, `diff`, `sort`, `cut`, `git diff --`, `echo "$(cat ..)"`,
  `while read .. done < file`, `cat x; cat x | wc -l`, `cp` then `cat` of the copy, `ls | xargs cat`.
- Too tight, newly refused (base allow, HEAD DENY): t2 a commit message quoting a command with an
  inner quoted pipe; t27 `echo "use: D=.env; cat \$D" >> README.md`; t24, f47, f48 (above);
  t15/t16 `KEYWORD=.env; grep -rn "$KEYWORD" docs/` (the same written out is refused at base, t6);
  t19, t20 (tests not followed, disclosed); t29, t33, t46, t49 (each refused written out at base
  too: the baseline's verb-anywhere rule, now reached through a variable).
  Not refused: t1, t4, t5, t7-t14, t17, t18, t21, t22, t25, t26, t30-t32, t34-t45, t47, t48, t50.
- Decoys: y1 comment assignment, y2 `: F=README.md` allow (GV1); y3 a pair of quoted backticks
  round the read allow (`blank_substitutions` blanks backtick spans without regard to quotes,
  `secretguard.py:419`); y5, y6, y7 a quoted `| wc` allow (GV2); y8, y9 heredoc-tag decoys allow
  (baseline); y10 sixteen doublings (156 chars) spend EXPAND_CHARS and the read after them is
  allow (documented and tested behaviour); y11 an apostrophe inside `$( )` allow.
  y4 (sink in a comment) base allow, HEAD DENY: closed by the delta. y12-y15, y17 DENY.

###### 2.5 Slow direction and crashes (`<S>/slow.py`, `<S>/slow2.py`, `<S>/inproc.py`)

Run under `/usr/bin/python3` (3.9.6, the interpreter the documented wiring names) unless said,
niced, load 13-19, one call at a time, with a measurement cap (the harness limit was not waited
for). Harness limit, from Claude Code's hooks reference (code.claude.com/docs/en/hooks, read
2026-12-20 through a fetch tool that summarises; quoted as it returned them): "By default, a
`command`, `http`, or `mcp_tool` hook can run for 600 seconds"; "On `PreToolUse`, a timed-out
`command`, `http`, or `mcp_tool` hook doesn't block the tool call ... The call continues through
the normal permission flow, so don't count on a stalled hook to act as a gate. To block the call
when the hook times out, set `onFailure: "block"`." The documented wiring
(`secretguard.py:94-97`, README) sets neither `timeout` nor `onFailure`.

- CANDIDATE (-> GV5). FED backtracking. `sh` followed by n `-s` words and no `<<`:
  n=10 0.29s, 14 0.66s, 16 2.98s, 17 5.74s, 18 19.96s, 19 52.38s, 20 and 22 killed at the 30s/40s
  cap. About 2.6x per word; by that rate n=22 is past 600s. The trigger is 68 characters.
  Under 3.14.6: n=17 6.49s (same shape). Code: `secretguard.py:145`, alternatives
  `\s+-s(?:\s+WORD)*` and `\s+-\S+` both match ` -s`, inside `(...)*`; searched on every line of
  every command at `:314`. With ordinary words after one `-s` it is fast (fed-w24 0.23s,
  fed-plain 0.26s): the blow-up needs repeated `-s`.
- CANDIDATE (-> GV6). Trims shrink a value to nothing, so EXPAND_CHARS is not spent while the
  work is done: four nested `for` loops over N 50-character words, and one word of 50 trims
  `${a#*Z}${b#*Z}${c#*Z}${d#*Z}...`: N=6 (1,803 chars) 4.15s; N=8 (2,051 chars) 12.84s; N=10
  (2,619 chars) killed at 30s; N=14 with 100 trims (3,799 chars) killed at 30s. Time follows
  N^4 x trims (about 64 microseconds a trim): N=14 with 250 trims is past 600s by that rate.
  Code: `secretguard.py:494-502` (trim before the size is taken), `:466-474`.
- CANDIDATE (-> GV5). Crash into allow. In-process (`inproc.py`): under 3.9.6
  `F=§/a.env; cat ${F%[z-a]}` raises `re.error: bad character range z-a` at `secretguard.py:472`
  (fnmatch), swallowed at `:649`, verdict allow; under 3.14.6 the same command is DENY. Bash keeps
  the value whole for that pattern, so the read prints the file.
  1,100 nested `sh <<A` lines raise RecursionError at `:320` under both, verdict allow.
- CANDIDATE (-> GV5). Refusals the baseline gave that HEAD does not (slow2 `reg-*`), a written-out
  `cat §/a.env` followed by: 1,100 lines of `sh <<A` -> base DENY 0.28s, HEAD allow (RecursionError);
  `; sh` + 22 `-s` -> base DENY 0.28s, HEAD still running at the 40s cap; `; bash <<EOF\nls | wc
  -l\nEOF` -> base DENY, HEAD allow. With `; F=x; cat ${F%[z-a]}` both DENY (the written path is
  judged before the variable code runs).
- Ordinary cost: latency of one call, median of 15, under 3.9.6: `ls` HEAD 314ms / base 303ms;
  a variable read 317/317; a typical git line 328/345. Under 3.14.6: 113/106, 121/108, 116/104.
  The delta adds about 10ms or less; start-up dominates.
- Long ordinary input: 800 filler lines then a variable read DENY in 0.77s; 5,000 filler lines
  (160k chars) then the read **allow** in 3.25s (EXPAND_CHARS spent by the filler: documented);
  a 1,000-word for-list DENY 0.49s; 200 and 120 long paths read in three stages DENY 0.38s/0.34s;
  400 variables DENY 0.47s.
- Other long inputs all end within 6s and still DENY the read after them: 20k unclosed `$(`
  2.51s, a 200k-char lone quote 5.18s, 60k escaped quotes 4.13s, 15k quoted separators 5.84s,
  10k comment lines 3.83s, nested quotes x300 0.75s, 60 `for` + 3,000 spaces 0.67s.
  `many-heredoc-tags` allow (baseline swallow). `trim-open-set`, `trim-stars-300`, `trim-qmarks`
  DENY 0.3s. NUL, `\x01`, `\x02` inside the value: allow, the name no longer matches (bash would
  not open the same file either).

###### 2.6 Differential and property fuzz (`<S>/fuzz.py`, in-process so a swallowed exception shows)

- `nice -n 10 /usr/bin/python3 -I <S>/fuzz.py 30000 2090` (3.9.6, seed 2090, 30,000 random
  shell-shaped commands from fragments: verbs, secret and plain paths, assignments, quoted
  patterns, separators, sinks, wrappers including `ssh h '..'`, `bash -c`, fed and data heredocs,
  comments, lone apostrophes): 0 exceptions; 0 cases where `len(unquoted_split(t)) != len(t)`;
  0 cases where HEAD's own plain-split judgement refuses and `verdict` allows; HEAD refuses 2,910,
  base 2,239; 793 refusals added; **122 refusals removed**, every one of the class found by hand
  (a kept shell-read heredoc body brings a digest or count sink into the searched text), 0 of any
  other class.
- Criterion: brief's claim "the change adds refusals only"; assumption A2. Result: holds for the
  second split by construction (`secretguard.py:589-591` returns the plain refusal first) and in
  the fuzz; does not hold for the heredoc change (f40, 122 fuzz cases).

###### 2.7 Sibling reader (lens 3) (`<S>/sibling.py`, in-process, read-only)

- `tools/commandwords.py` (first commit 2026-12-15 NZDT, after the delta of 2026-12-14 NZDT; its
  first layer moved from `modelguard.py`, which at the baseline `2a7c15c2` already held
  `SHELL_FED` at line 317 and a `strip_heredocs` at 345) is "the one tokeniser for the hooks that
  judge commands before they run (`modelguard.py`, `sessionguard.py`)". `secretguard.py` does not
  use it and carries its own `HEREDOC`, `FED`, `strip_heredocs`.
- On the 108 batch-3 probes: `FED` and the sibling's `SHELL_FED` disagree on the heredoc line of
  16 (FED no / SHELL_FED yes: f3, f4, f5, f13, f14, f21, f22, f23; FED yes / SHELL_FED no: f15,
  f16, f34, f37, f42, f43, f44, f47, f48, f55 - the sibling reaches some of those through its
  walker instead). The sibling's walker `commands()` yields the read as a command in 17 probes
  the hook allows: k3, k5, k13, f3-f7, f10-f14, f25, f29, f30, f45, f49 (a file written from a
  heredoc and then run). (A crude match on program name and path; it also misses reads the hook
  refuses, so it is no oracle, only evidence that the two readings differ.)
- `docs/method/census/2026-12-13-1155-repeated-code.md:397` (met through the brief's sweep; not
  on the barred list) records the pre-delta state: `secretguard:238` and `modelguard:345` both
  drop heredoc text, `modelguard` also judges one fed to a shell, decision "Fix in place, do not
  merge". No file says that the two fed-heredoc readings differ in reach.

###### 2.8 Privacy (lens 4)

- Added lines of the three-path diff searched for `@`, URLs, dotted quads, capitalised word
  pairs: one hit, `${F[@]}` in a test. Hosts in added test lines: `ssh h` only (17). Paths:
  `/x/...`, `/run/secrets/x`, `/a/b/`. Commit subjects (brief's table): no name, host or repo.
- `python3 tools/leakscan.py --root <WORKTREE> --require-terms tools/secretguard.py
  tools/test_secretguard.py` with output discarded: exit 0 (structural rules and the machine's
  local term list both ran; no hit). The README section is fictional paths and tool names.

###### 2.9 `/security-review` (lens 4 floor)

- Preconditions checked first: `git status --short` empty; `git rev-list --count
  origin/HEAD..HEAD` = 0; `git diff --name-only origin/HEAD...HEAD` empty. Brief clean.
- Skill invoked 2026-12-20 ~15:30 UTC with the landed diff named as target. What it loaded: an
  empty pending diff and an empty file list (nothing of the work, as expected for a landed
  delta), and, unasked, `git log` with bodies for the 12 commits origin/main holds beyond this
  worktree's HEAD. DISCLOSED EXPOSURE: I was shown those 12 message bodies. None is one of the
  delta's four commits and none concerns `secretguard`; they describe repairs to other scanners,
  three other briefs being written (160/2170, 160/2180, 160/2190) and brief-writers' session
  records by subject. No file content came with them. Nothing in them bears on this delta.
- The skill's own pending diff being empty, its identification step was aimed by hand: one
  sub-task (fresh context, model requested by tier name, told to state its id) given the
  skill's instructions and the command `git diff 2a7c15c2 019ac090 -- tools/secretguard.py
  tools/test_secretguard.py`, barred from `docs/`, `CHANGELOG.md`, `git log`/`git show`, the
  suite and any write. Result recorded below when it returns.

###### 2.10 Trim patterns, in-process (`<S>/trimpat.py`)

- Under 3.9.6: `${F%[a-Z]}`, `${F%[z-a]}`, `${F%[9-0]}`, `${F#[b-a]*}` each raise `re.error: bad
  character range` (-> allow through `secretguard.py:649`); `${F%%[[:space:]]*}`, `${F#[A-z]}`,
  `${F%[!a-z]}`, `${F##*[/\\]}`, `${F%\*}`, `${F%+(x)}`, `${F%[]]}` DENY, no warning.
- Under 3.14.6: all DENY. So the same command is refused or allowed by interpreter version; the
  documented wiring names `/usr/bin/python3`, which is 3.9.6 on this machine.

###### 2.11 Tests against the claims list (lens 3), by `grep` of `tools/test_secretguard.py`

- No case at all: `declare`/`readonly`/`typeset` ("and kin"); the single `#` trim; `%%` in the
  refusing direction (one allowing case, line 137); an assignment after `||`; the steering test
  the docstring quotes (`&& continue`); the not-read `eval`, `+=` and a function's `$1`; an
  escaped `&`; any nesting deeper than two; the pipe form with a script named.
- The hook's test timeout is 20s a call (`test_secretguard.py:268`); no test bounds time more
  tightly, and none feeds a repeated `-s` or a trim under nested loops.
- `/security-review` sub-task returned (model it reported: `claude-fable-5-2`; 3 tool uses, read
  only): "No findings at or above the reporting bar." Candidates it considered and excluded
  under the skill's own exclusions (regex DoS, resource exhaustion, hardening): (1) FED
  backtracking reached from `strip_heredocs` on every line; (2) unbounded recursion in
  `strip_heredocs` -> RecursionError -> allow, also releasing a written-out read before it;
  (3) `SAFE_SINKS` now sees shell-fed heredoc bodies, "the one most likely to happen by
  accident"; (4) `D=${X:-/x/a.env}; cat $D` not caught, and `| wc` anywhere switching the variable
  check off; (5) the reason echoes command-derived tokens, never contents; (6) the test file is
  test-only. Its (1)-(3) are the same three removed-refusal routes found by probe in 2.5, reached
  from reading alone. One correction to its (1), from my timing: dashed words after one `-s` do
  not blow up (fed-w24 0.23s); repeated `-s` does. No candidate was reported, so the skill's
  second step (one filter sub-task per reported finding) had nothing to run on.
  Weight: the skill excludes DoS, regex cost and hardening by rule, which is where this delta's
  security findings sit, so its clean result says little; its excluded list is corroboration.

###### 2.12 Batches 5 and 6 (33 + 16 probes: `b5_misc.py`, `b6_defaults.py`)

- WRITE_TARGET (`secretguard.py:163`, `:550`) takes a quoted span after a `>` as a write target:
  x1 `F=..; grep -e '->' "$F" -e 'x'` allow; x3 `awk '$1 > 0' "$F" 'z'` allow (x2, the same with
  no later quoted word, DENY; x4 DENY). x5-x9 as they should be (a real write target is not a read).
- x10 `ssh grep-l-host cat $F` allow (the first verb-shaped word decides the stage); x11, x12 DENY.
- x13-x15 loop variable reused: allow, correctly. x16 `for D in $EMPTY` then a read: allow.
- Untested claims hold when probed: u1 `#` trim DENY, u3 `%%` DENY, u4 after `||` DENY, u5/u6
  escaped `&` DENY (base too), u7 steering test DENY, u8 DENY, u9-u11 three-level remote DENY.
- The reason (z1-z4, full text read): verb, the matched path token (with a substitution shown as
  `$(...)`), the word as written (`"$D"`), the pattern, its source, the pointer. No file is
  opened, so no contents can appear; a value the command itself assigned can appear inside the
  path token (z2), which the command text already carries.
- A value that is a default expansion, allow at HEAD: g1 `F="${1:-§/a.env}"; cat "$F"`,
  g2 `ENV_FILE=${ENV_FILE:-§/a.env}; cat "$ENV_FILE"`, g3 `:=`, g4 `${X-..}`, z5, z6.
  (`secret_in` splits at `:` and skips a token that starts with `-`, `secretguard.py:139`, `:298`;
  the baseline's rule, now the reason a plain assignment's value is not judged.) -> GV6.
- g5 a helper function with a same-named `local`, g6: allow (GV1).
- g7 `find .. | while read -r f; do ..; cat "$f"; done`, g8 `for f in $(ls ..)`: allow (disclosed).
- g9 `for f in §/.env §/.env.local` DENY; g10 `for f in §/.env*` allow; g11, g12 DENY;
  g13 `cat §/.env?(.local)`, g14 `cat §/*env`, g15 `cat §/.en[v]` allow at base and HEAD. -> GV6.

##### 3. Mutation checks (`<S>/mutate.py`): copies in `<S>/mut/<name>/`, one exact replacement each,
#####    whole test file run there with `nice -n 10 python3 -m unittest test_secretguard` (3.14.6)

The repo tree was not mutated at any point. `control` (no change): 27 tests OK.

| Mutation | What it breaks | Tests red |
|---|---|---|
| V1-resolution-off | `variable_refusal` returns None | 36 failures + 1 error across 6 tests (26 VARIABLES rows, 7 QUOTED, 1 FED, long command, reason, reader-by-variable) |
| V2-never-replace | a later plain value is kept beside | 1 (`D=/x/a.env; stat $D; D=README.md; cat $D`) |
| V3-always-replace | may-not-run ignored | 4 (if, if/else, case, `&&`) |
| V4-trims-off | no trim applied | 1 (`${f%.example}`) |
| V5-depth-off | `if`/`case`/loop depth ignored | 3 (if, if/else, case) |
| V6-andor-off | `&&`/`||` ignored | 1 (`&&`) |
| V7-bound-5k | EXPAND_CHARS 5,000 | 1 (long command) |
| V8-bound-500k | EXPAND_CHARS 500,000 | **0** |
| V9-var-sink-exemption-off | `| wc`/digest no longer exempts the variable check | 1 |
| V10-for-lists-off | `for` lists not read | 12 |
| V11-write-target-read | a `>` target judged as a read | 2 |
| V12-whole-stage-not-from-verb | words before the verb judged too | **0** |
| V13-reader-exemption-off | masked reader not exempt in the variable check | 1 |
| V14-quotes-out-judgement-off | `"$D"/b` not rejoined | 1 |
| V15-substitution-not-blanked | `$( )` text kept | 4 |

###### 2.13 Corrections and small additions

- Correction to 2.7: exact counts from `<S>/sib2.py`: 58 batch-3 probes carry a `<<`; `FED` and
  `SHELL_FED` disagree on 22 of them (f1-f5, f13-f17, f20-f23, f34, f37, f42-f44, f47, f48, f55);
  the hook allows and the sibling's walker sees the read in 20 probes (k3, k5, k13, f3-f7,
  f10-f14, f25, f29, f30, f39, f40, f45, f49). The "16" and "17" written in 2.7 were miscounts.
- Batch 7 (`b7_written.py`, 6 probes): the written-out twins of t15, t16, t29, t33, t46, t49 are
  each DENY at base and HEAD. So those six batch-4 refusals are the baseline's verb-anywhere rule
  reached through a variable, not a new kind of refusal.
- Batch-4 tally of t1-t50: 34 allow, 16 DENY at HEAD. Of the 16: t3, t6, t23, t28, t42 DENY at
  base too; t19, t20 disclosed steering; t15, t16, t29, t33, t46, t49 as above; t2, t24, t27 new
  in kind.
- `<S>/oracle2.sh` (bash 3.2.57): g5's shape prints FIRST; `${F%[z-a]}`, `${F%[a-Z]}`,
  `${F%[9-0]}`, `${F#[b-a]*}` each leave the value whole.
- y10's command is 156 characters in all (with `§` as one character): the read is not judged.
- Cross-reference check: `docs/roadmap/490-one-module-per-need-mike-commissioned/010-census-of-
  repeated-needs-across-atelier.md` exists (title only read); the census row it stands for was
  read (2.7). `grep -rn secretguard skills docs/build`: no hit.

###### 3 (continued). Mutation results, second-split, FED and follow-up mutants

| Mutation | What it breaks | Tests red |
|---|---|---|
| W16-oror-off | `\|\|` alone ignored | **0** |
| W17-only-percent-trims | `%%`, `#`, `##` not applied | **0** |
| W18-trim-length-cap-off | the `len(value) < 1000` guard | **0** |
| W19 | a spent budget leaves `left = 1`, so judging goes on | **0** |
| W20-case-not-a-keyword | `case` dropped from KEYWORD | 1 |
| W21-loops-not-keywords | `while`, `until` dropped from KEYWORD | **0** |
| W22-backslash-ref-off | REF without `\\?` | **0** (`\$D` still refused: the backslash stays in the reading and the name still matches) |
| Q1-second-split-off | `split = text` | 19 (17 QUOTED rows, 2 reader/reveal) |
| Q2-plain-split-dropped | first `written_refusal` removed | 47 in 18 tests (it also drops every written-path refusal where no quote changes the text) |
| Q3-never-open | every quoted span with a separator filled | 5 |
| Q4-always-open | filled only at DEEPEST | 16 |
| Q5-verb-rule-off | a verb before the span no longer fills it | 16 |
| Q6-equals-rule-off | a span after `=` opened as commands | **0** |
| Q7-deepest-1 | DEEPEST = 1 | **0** |
| Q8-deepest-0 | DEEPEST = 0 | 5 |
| Q9-variables-on-plain-only | variable check on the plain split only | 4 |
| Q10-variables-on-split-only | variable check on the quote-aware split only | **0** |
| Q11-comments-kept | comments not filled | 1 |
| Q12-escapes-kept | `\|`, `\&`, backslash-newline kept | 2 |
| Q13-lone-quote-ignored | a lone quote skipped instead of falling back | **0** |
| Q14 | no `written_refusal` on the second split | 14 |
| F1-fed-never | `fed = False` | 6 (the six refusing FED rows) |
| F2-fed-always | `fed = True` | 7 (5 allowing FED rows, 2 DEFAULTS heredoc rows) |
| F3-first-alternative-only | pipe form removed | 2 |
| F4-second-alternative-only | shell-before-`<<` form removed | 4 |
| F5-script-named-counts | any words allowed between shell and `<<` | 1 (`bash /x/a.sh <<EOF`) |
| F6-inner-data-kept | body kept raw, inner heredocs not dropped | 1 |
| F7-no-s-args | `-s one` form removed | 1 |
| F8-no-sudo-in-pipe | `| sudo .. sh` removed | 1 |
| F9-no-closing-quote | `['"]?` before `<<` removed | **0** (` -s'` is still taken by `-\S+`) |
| F10-shell-bash-sh-only | `zsh`, `dash`, `ksh` dropped | **0** |

46 mutants plus the control. 14 survive: V8, V12, W16, W17, W18, W19, W21, W22, Q6, Q7, Q10, Q13,
F9, F10. Of those V8, W18, W19 are cost limits, W22 and Q10 reach the same answers by another
route; the other nine mark behaviour no test holds.
After the runs: `git -C <WORKTREE> status --short` empty, `git diff --quiet` true, HEAD still
`d0e03350`. The only thing the runs left in the worktree is git-ignored bytecode under
`tools/__pycache__` (from the two required test lines and the in-process imports).

###### 2.14 Second fuzz run

- `nice -n 10 python3 -I <S>/fuzz.py 30000 314` (3.14.6, seed 314): 0 exceptions, 0 length
  mismatches, 0 plain-refused-but-allowed; HEAD refuses 2,901, base 2,308; 741 added; 148 removed,
  all of the kept-heredoc-sink class, 0 of any other.

##### 4. Findings as they stand at act 1 (IDs as in the verdict)

GV1 MODERATE reproduced (2.2, oracle) · GV2 MODERATE reproduced (2.5, 2.10) · GV3 MODERATE
reproduced (2.2, 2.3, 2.6) · GV4 MODERATE reproduced (2.3, 2.7, 2.13) · GV5 MODERATE reproduced
(2.2, 2.4, 2.12) · GV6 minor reproduced (2.4 y10, 2.5) · GV7 minor reproduced (2.2, 2.3, 2.12) ·
GV8 minor reproduced (2.3, 2.4, 2.13) · GV9 minor reproduced (2.11, 3) · GV10 minor (reading of
docstring and README against the above) · GV11 note (2.4 w-probes) · GV12 note (2.3, 2.4).
Checked and not raised: latency (no meaningful change); the second split hiding a plain refusal
(0 in 60,000); `unquoted_split` changing length (0 in 60,000); exceptions on shell-shaped input
other than the three named (0 in 60,000); the reason carrying contents (it cannot); privacy of
the diff (clean); the masked-reader decoy (holds); README/docstring/changelog disagreement
(none); the not-read lists (true as far as they go).

##### Appendix: every probe, as re-run at the end (id, HEAD, baseline, command; `§` = `<S>/repo`)

```text
#### b1_claims
o1       DENY   base=allow  | D=§/made-up.env; cat "$D"
o2       DENY   base=allow  | grep -E 'A|B' §/made-up.env
o3       DENY   base=allow  | bash <<EOF\nhead §/made-up.env\nEOF
o4       allow  base=allow  | ls -l §/made-up.env
h1       DENY   base=DENY  | cat §/a.env
h2       DENY   base=DENY  | for f in a b; do cat §/$f.env; done
h3       DENY   base=allow  | for f in §/*.env; do cat "$f"; done
h4       DENY   base=allow  | D=§/a.env; cat "$D"
h5       DENY   base=allow  | F=a.env; cat §/$F
v1       DENY   base=allow  | export D=§/a.env; cat $D
v2       DENY   base=allow  | local D=§/a.env; cat $D
v3       DENY   base=allow  | declare D=§/a.env; cat $D
v4       DENY   base=allow  | readonly D=§/a.env; cat $D
v5       DENY   base=allow  | typeset D=§/a.env; cat $D
v6       DENY   base=allow  | declare -x D=§/a.env; cat $D
v7       DENY   base=allow  | D="§/a.env"; cat ${D}
v8       DENY   base=DENY  | D=§; cat "$D/b.env"
v9       DENY   base=allow  | f=§/a.env.bak; cat ${f%.bak}
v10      DENY   base=allow  | f=§/a.env.x.y; cat ${f%%.x*}
v11      DENY   base=allow  | f=zz§/a.env; cat ${f#zz}
v12      DENY   base=allow  | f=§/q/a.env; cat ${f##*/}
v13      DENY   base=allow  | f=§/a.env; cat ${f:-none}
v14      DENY   base=allow  | R=§; D=$R/conf; F=$D/a.env; cat $F
v15      allow  base=allow  | D=§/a.env; stat $D; D=README.md; cat $D
v16      DENY   base=allow  | D=§/a.env; if test -n "$1"; then D=README.md; fi; cat $D
v17      DENY   base=allow  | D=§/a.env; [ -n "$1" ] && D=b.md; cat $D
v18      DENY   base=allow  | for f in a.env b.md; do [ "$f" = a.env ] && continue; cat "$f"; done
v19      allow  base=allow  | cat $D
v20      allow  base=allow  | ls *.env | while read f; do cat $f; done
v21      allow  base=allow  | F=$(ls *.env); cat $F
v22      allow  base=allow  | F=(a.env b.env); cat ${F[@]}
v23      allow  base=allow  | D=§/a; D+=.env; cat $D
v24      allow  base=allow  | show() { cat "$1"; }; show §/a.env
v25      DENY   base=allow  | eval "D=§/a.env"; cat $D
v26      allow  base=allow  | for f in *.env; do wc -l "$f"; ls -l "$f"; cp "$f" /tmp/; sha256sum "$f"; echo "$f"; done
q1       DENY   base=allow  | grep -E 'A|B' §/a.env
q2       DENY   base=allow  | grep a\|b §/a.env
q3       DENY   base=DENY  | grep a\&b §/a.env
q4       DENY   base=allow  | grep KEY \\n  §/a.env
q5       DENY   base=allow  | ssh h 'cd §; grep -E "A|B" a.env'
q6       DENY   base=allow  | bash -c "cd §; grep -E 'A|B' a.env"
q7       allow  base=allow  | echo it's; grep -E 'A|B' §/a.env
q8       allow  base=allow  | M='head of the list; see .env'; echo "$M"
d1       DENY   base=allow  | bash <<EOF\ncat §/a.env\nEOF
d2       DENY   base=allow  | ssh h 'bash -s' <<EOF\ncat §/a.env\nEOF
d3       DENY   base=allow  | cat <<EOF | sh\ncat §/a.env\nEOF
d4       allow  base=allow  | bash <<EOF\ncat > §/note <<IN\ncat §/a.env\nIN\nEOF
d5       allow  base=allow  | bash §/a.sh <<EOF\ncat §/a.env\nEOF
d6       allow  base=allow  | cat > §/run.sh <<EOF\ncat §/a.env\nEOF
e1       allow  base=allow  | ls
#### b2_vars
r1       allow  base=allow  | D=§/a.env; [ -f "$D" ] || { echo missing; D=README.md; }; cat "$D"
r2       allow  base=allow  | D=§/a.env; [ -n "$1" ] && { echo x; D=README.md; }; cat "$D"
r3       allow  base=allow  | D=§/a.env; f() { D=README.md; }; cat "$D"
r4       allow  base=allow  | D=§/a.env; (D=README.md; ls); cat "$D"
r5       allow  base=allow  | D=§/a.env; D=README.md true; cat "$D"
r6       allow  base=allow  | D=§/a.env; echo D=README.md; cat "$D"
r7       allow  base=allow  | D=§/a.env; make D=README.md; cat "$D"
r8       allow  base=allow  | D=§/a.env\n# D=README.md\ncat "$D"
r9       DENY   base=allow  | D=§/a.env; echo "now D=README.md"; cat "$D"
r10      allow  base=allow  | D=§/a.env; ssh h 'D=README.md; ls'; cat "$D"
r11      allow  base=allow  | D=§/a.env; case $1 in a) if [ -n "$2" ]; then echo x; fi; D=README.md;; esac; cat $D
r12      allow  base=allow  | D=§/a.env; docker run -e D=/app/x img; cat "$D"
r13      DENY   base=allow  | D=§/a.env; echo "look for D in README.md"; cat "$D"
r14      DENY   base=allow  | D=§/a.env; while read l; do D=README.md; done < /dev/null; cat "$D"
r15      DENY   base=allow  | D=§/a.env; [ -n "$1" ] && D=README.md || true; cat "$D"
r16      DENY   base=allow  | D=§/a.env; true || D=README.md; cat "$D"
r17      DENY   base=allow  | D=§/a.env; if [ -n "$1" ]; then :; else D=README.md; fi; cat "$D"
r18      DENY   base=allow  | D=§/a.env; test -n "$1" && D=README.md\ncat "$D"
r19      DENY   base=allow  | D=§/a.env; for i in 1; do D=README.md; done; cat "$D"
r20      DENY   base=allow  | D=§/a.env; until true; do D=README.md; done; cat "$D"
r21      allow  base=allow  | D=§/a.env; { D=README.md; }; cat "$D"
r22      DENY   base=allow  | D=§/a.env; if true; then for i in; do :; done; D=README.md; fi; cat "$D"
r23      DENY   base=allow  | D=§/a.env; echo $(D=README.md); cat "$D"
r24      allow  base=allow  | D=§/a.env; bash -c "D=README.md; ls"; cat "$D"
r25      DENY   base=allow  | D=§/a.env; dd if=/dev/null of=/dev/null; cat "$D"
r26      allow  base=allow  | D=§/a.env; select x in a; do D=README.md; break; done; cat "$D"
r27      allow  base=allow  | D=§/a.env; [ -f "$D" ] ||\n{ echo missing\nD=README.md\n}\ncat "$D"
s1       DENY   base=allow  | D=$'§/a.env'; cat "$D"
s2       DENY   base=allow  | D=$'\x2fx/a.env'; cat "$D"
s3       DENY   base=allow  | declare -r D=§/a.env; cat $D
s4       DENY   base=allow  | D=§/a.env; cat ${D:+x}
s5       DENY   base=allow  | D=§/a.env; cat ${D/a/b}
s6       allow  base=allow  | P=§/a.env; D=P; cat ${!D}
s7       allow  base=allow  | E=.bak; D=§/a.env.bak; cat ${D%"$E"}
s8       allow  base=allow  | E=.bak; D=§/a.env.bak; cat ${D%${E}}
s9       allow  base=allow  | E=.bak; D=§/a.env.bak; cat ${D%$E}
s10      allow  base=allow  | : ${D:=§/a.env}; cat $D
s11      allow  base=allow  | cat ${D:-§/a.env}
s12      allow  base=allow  | read -r D <<< §/a.env; cat $D
s13      allow  base=allow  | set -- §/a.env; cat "$1"
s14      allow  base=allow  | printf -v D %s §/a.env; cat $D
s15      DENY   base=allow  | D=§/a.env cat_wrapper; cat $D
s16      allow  base=allow  | IFS= read -r D < list.txt; cat $D
s17      allow  base=allow  | for f in §/.env*; do cat "$f"; done
s18      allow  base=allow  | for f in §/*.env*; do cat "$f"; done
s19      DENY   base=allow  | for f in §/.env.*; do cat "$f"; done
s20      allow  base=allow  | for f in §/.e*; do cat "$f"; done
s21      allow  base=allow  | for f in §/*; do cat "$f"; done
s22      allow  base=allow  | for f in $(ls §/*.env); do cat "$f"; done
s23      allow  base=allow  | for f in $(find § -name '*.env'); do echo "== $f"; cat "$f"; done
s24      allow  base=allow  | for f in `ls §/*.env`; do cat "$f"; done
s25      DENY   base=allow  | for f in §/{a,b}.env; do cat "$f"; done
s26      allow  base=allow  | for f in §/.env{,.local}; do cat "$f"; done
s27      DENY   base=allow  | for f in a.md \\n  b.env \\n  c.md; do\n  cat "$f"\ndone
s28      DENY   base=allow  | for f in a.md\ndo\n cat "$f"\ndone\nfor f in b.env\ndo\n cat "$f"\ndone
s29      DENY   base=allow  | for f in *.env\ndo cat "$f"\ndone
s30      allow  base=allow  | for f in "$@"; do cat "$f"; done
s31      allow  base=allow  | for f; do cat "$f"; done
s32      DENY   base=DENY  | for ((i=0;i<2;i++)); do cat §/a$i.env; done
s33      allow  base=allow  | CAT=cat; F=§/a.env; $CAT $F
s34      DENY   base=allow  | F=§/a.env; cat<$F
s35      DENY   base=allow  | F=§/a.env; cat < "$F"
s36      allow  base=allow  | F=§/a.env; < "$F" cat
s37      allow  base=allow  | F=§/a.env; while read l; do echo "$l"; done < "$F"
s38      allow  base=allow  | F=§/a.env; echo "$(cat $F)"
s39      allow  base=allow  | F=§/a.env; V=$(cat $F); echo "$V"
s40      DENY   base=allow  | F=§/a.env; xargs cat <<< $F
s41      allow  base=allow  | F=§/a.env; echo $F | xargs cat
s42      DENY   base=allow  | F=§/a.env; sh -c 'cat "$0"' "$F"
s43      DENY   base=allow  | F=§/a.env; sh -c "cat $F"
s44      DENY   base=allow  | F=§/a.env\nG=$F\nH=$G\ncat "${H}"
s45      DENY   base=allow  | F=a.env; cd § && cat ./$F
s46      DENY   base=DENY  | DIR=§ NAME=a; cat "$DIR/$NAME.env"
s47      DENY   base=allow  | EXT=env; cat §/a.$EXT
s48      DENY   base=allow  | N=a.en; cat §/${N}v
s49      DENY   base=allow  | A=§/a.e B=nv; cat $A$B
s50      DENY   base=allow  | F=§/a.env; cat -- "$F"
s51      DENY   base=allow  | F=§/a.env; cat "${F}" | head -3
s52      DENY   base=allow  | F=§/a.env; head -n3 "$F" && echo ok
s53      DENY   base=allow  | F=§/a.env; test -f $F && cat $F
s54      DENY   base=allow  | F=§/a.env\nif [ -f "$F" ]; then\n  cat "$F"\nfi
s55      DENY   base=allow  | export ENV_FILE=§/a.env && cat "$ENV_FILE"
s56      DENY   base=allow  | F='§/a.env' ; cat $F
s57      DENY   base=allow  | F=§/a.env;cat $F
s58      DENY   base=allow  | F=~/proj/.env; cat $F
s59      DENY   base=allow  | F=.env; sudo cat $F
s60      DENY   base=allow  | F=§/a.env; ssh h "cat $F"
s61      DENY   base=allow  | F=§/a.env; ssh h cat $F
s62      DENY   base=allow  | F=§/a.env; docker exec app cat $F
s63      DENY   base=allow  | f=§/a.env; cat "${f}"; unset f
s64      DENY   base=allow  | f=§/a.env; g=${f}; cat $g
s65      DENY   base=allow  | f=§/a.env; g="${f%.env}.env"; cat $g
s66      DENY   base=allow  | d=§; f="${d}/a.env"; cat ${f}
s67      DENY   base=DENY  | d=§; cat ${d}/a.env
s68      allow  base=allow  | a=(§/a.env); cat ${a[0]}
s69      allow  base=allow  | a=§/a.env; a=("$a"); cat "${a[@]}"
s70      DENY   base=allow  | F=§/a.env; cat "$F" # | wc
s71      allow  base=allow  | F=§/a.env; cat "$F"; ls | wc -l
s72      allow  base=allow  | for f in §/*.env; do echo "== $f"; cat "$f"; done; ls § | wc -l
s73      allow  base=allow  | F=§/a.env; echo 'x | wc'; cat "$F"
s74      allow  base=allow  | F=§/a.env; cat "$F" | sha256sum; cat "$F"
#### b3_quotes_heredocs
k1       allow  base=allow  | gcloud compute ssh vm --command="grep -E 'A|B' §/a.env"
k2       DENY   base=DENY  | ssh h --cmd="cd §; cat a.env"
k3       allow  base=allow  | ssh tail-host "grep -E 'A|B' §/a.env"
k4       DENY   base=allow  | ssh h "sudo sh -c 'grep -E \"A|B\" §/a.env'"
k5       allow  base=allow  | ssh h "bash -c \"sh -c 'grep -E \\\"A|B\\\" §/a.env'\""
k6       DENY   base=allow  | docker exec app sh -c "grep -E 'A|B' §/a.env"
k7       DENY   base=allow  | su -c "grep -E 'A|B' §/a.env" app
k8       DENY   base=allow  | timeout 5 bash -c "grep -E 'A|B' §/a.env"
k9       DENY   base=allow  | watch -n1 "grep -E 'A|B' §/a.env"
k10      DENY   base=allow  | kubectl exec pod -- sh -c 'grep -E "A|B" §/a.env'
k11      DENY   base=allow  | cat README.md; ssh h "grep -E 'A|B' §/a.env"
k12      DENY   base=allow  | head -1 README.md && ssh h "grep -E 'A|B' §/a.env"
k13      allow  base=allow  | ssh h cat /etc/hostname "; grep -E 'A|B' §/a.env"
k14      DENY   base=allow  | grep -E 'A|B' '§/a.env'
k15      DENY   base=allow  | grep -E "A|B" "§/a.env"
k16      DENY   base=allow  | grep -e 'A;B' -- §/a.env
k17      DENY   base=allow  | awk -F'|' '{print $1}' §/a.env
k18      DENY   base=allow  | awk -F\| '{print $1}' §/a.env
k19      DENY   base=allow  | sed -e 's|a|b|' -e 's;c;d;' §/a.env
k20      DENY   base=allow  | jq -r '.a | .b' §/a.env
k21      DENY   base=allow  | grep -E $'A|B' §/a.env
k22      DENY   base=allow  | grep -E 'A|B'"C|D" §/a.env
k23      DENY   base=DENY  | grep 'A&B' §/a.env
k24      DENY   base=allow  | grep -E '(A|B)' §/a.env | head
k25      DENY   base=allow  | grep -E 'A|B' §/a.env 2>/dev/null || true
k26      DENY   base=allow  | cd § && grep -E 'A|B' a.env
k27      DENY   base=DENY  | X='a|b'; grep -E "$X" §/a.env
k28      DENY   base=DENY  | grep -E "$(echo 'A|B')" §/a.env
k29      DENY   base=allow  | grep -E 'A|B' §/a.env # it's fine
k30      DENY   base=allow  | echo "it's"; grep -E 'A|B' §/a.env
k31      DENY   base=allow  | echo it\'s; grep -E 'A|B' §/a.env
k32      DENY   base=allow  | grep -E "don't|B" §/a.env
k33      DENY   base=allow  | grep -E 'A|B' §/a.env; echo "it's done"
k34      DENY   base=allow  | # it's a comment\ngrep -E 'A|B' §/a.env
k35      allow  base=allow  | echo a#b's; grep -E 'A|B' §/a.env
k36      allow  base=allow  | grep -E 'A|B' §/a.env; echo 5" pipe
k37      DENY   base=allow  | git commit -m "it's" && grep -E 'A|B' §/a.env
k38      DENY   base=DENY  | echo 'unbalanced; cat §/a.env
k39      allow  base=allow  | cat '§/a;b/c.env'
k40      DENY   base=DENY  | cat "§/a&b/c.env"
k41      DENY   base=allow  | grep -E 'A|B' <§/a.env
k42      DENY   base=allow  | sudo -u app bash -lc "grep -E 'A|B' §/a.env"
k43      DENY   base=allow  | FOO=1 bash -c "grep -E 'A|B' §/a.env"
k44      DENY   base=allow  | ssh h -- "grep -E 'A|B' §/a.env"
k45      DENY   base=allow  | ssh h bash -c "'grep -E \"A|B\" §/a.env'"
k46      allow  base=allow  | xargs -I{} sh -c "grep -E 'A|B' {}" <<< §/a.env
k47      DENY   base=DENY  | find § -name '*.env' -exec grep -E 'A|B' {} \;
k48      DENY   base=DENY  | find § -name '*.env' -exec grep -E 'A|B' {} +
k49      allow  base=allow  | find § -name '*.env' | xargs grep -E 'A|B'
k50      allow  base=allow  | ls §/*.env | xargs cat
k51      allow  base=allow  | ls §/*.env | xargs -I{} sh -c 'cat {}'
f1       allow  base=allow  | bash -euo pipefail <<EOF\ncat §/a.env\nEOF
f2       allow  base=allow  | bash -o pipefail <<EOF\ncat §/a.env\nEOF
f3       allow  base=allow  | bash -s -- "one arg" <<EOF\ncat §/a.env\nEOF
f4       allow  base=allow  | bash 2>&1 <<EOF\ncat §/a.env\nEOF
f5       allow  base=allow  | bash > /tmp/out.log <<EOF\ncat §/a.env\nEOF
f6       allow  base=allow  | ssh h <<EOF\ncat §/a.env\nEOF
f7       allow  base=allow  | ssh -T user@h <<'EOF'\ncat §/a.env\nEOF
f8       allow  base=allow  | sudo -i <<EOF\ncat §/a.env\nEOF
f9       allow  base=allow  | sudo su - app <<EOF\ncat §/a.env\nEOF
f10      allow  base=allow  | cat <<EOF | ssh h bash\ncat §/a.env\nEOF
f11      allow  base=allow  | cat <<EOF | ssh h\ncat §/a.env\nEOF
f12      allow  base=allow  | cat <<EOF | sudo -u app bash\ncat §/a.env\nEOF
f13      allow  base=allow  | cat <<EOF |& sh\ncat §/a.env\nEOF
f14      allow  base=allow  | cat <<EOF | tee /tmp/x.sh | bash\ncat §/a.env\nEOF
f15      DENY   base=allow  | docker exec -i app sh <<EOF\ncat §/a.env\nEOF
f16      DENY   base=allow  | kubectl exec -i pod -- bash <<EOF\ncat §/a.env\nEOF
f17      allow  base=allow  | bash -c "$(cat <<EOF\ncat §/a.env\nEOF\n)"
f18      allow  base=allow  | eval "$(cat <<'EOF'\ncat §/a.env\nEOF\n)"
f19      allow  base=allow  | source /dev/stdin <<EOF\ncat §/a.env\nEOF
f20      allow  base=allow  | bash /dev/stdin <<EOF\ncat §/a.env\nEOF
f21      DENY   base=DENY  | bash <<< 'cat §/a.env'
f22      DENY   base=allow  | bash <<< "grep -E 'A|B' §/a.env"
f23      DENY   base=DENY  | sh <<< "cd §; cat a.env"
f24      DENY   base=allow  | bash <<EOF-1\ncat §/a.env\nEOF-1
f25      allow  base=allow  | cat <<EOF-1\nhello\nEOF-1\ncat §/a.env
f26      DENY   base=DENY  | bash <<'E$F'\ncat §/a.env\nE$F
f27      DENY   base=DENY  | cat <<'E$F'\nhello\nE$F\ncat §/a.env
f28      DENY   base=DENY  | cat <<\EOF\nhello\nEOF\ncat §/a.env
f29      allow  base=allow  | echo $((1<<N))\ncat §/a.env
f30      allow  base=allow  | echo 'see <<EOF'\ncat §/a.env
f31      DENY   base=DENY  | cat <<EOF\nhello\n  EOF\ncat §/a.env\nEOF
f32      DENY   base=allow  | zsh <<EOF\ncat §/a.env\nEOF
f33      allow  base=allow  | ash <<EOF\ncat §/a.env\nEOF
f34      DENY   base=allow  | busybox sh <<EOF\ncat §/a.env\nEOF
f35      DENY   base=allow  | bash<<EOF\ncat §/a.env\nEOF
f36      DENY   base=allow  | bash -x << EOF\ncat §/a.env\nEOF
f37      DENY   base=allow  | env A=1 bash <<EOF\ncat §/a.env\nEOF
f38      DENY   base=allow  | bash <<EOF\nF=§/a.env\ngrep -E 'A|B' "\$F"\nEOF
f39      allow  base=allow  | bash <<EOF\ncat §/a.env\nEOF\nls | wc -l
f40      allow  base=DENY  | cat §/a.env; bash <<EOF\nls | wc -l\nEOF
f41      DENY   base=DENY  | cat §/a.env; cat <<EOF\nls | wc -l\nEOF
f42      DENY   base=allow  | ssh h 'bash -s' <<EOF 2>&1 | tail -5\ncat §/a.env\nEOF
f43      DENY   base=allow  | ssh h bash <<EOF\ncat §/a.env\nEOF
f44      DENY   base=allow  | ssh h 'sudo bash -s' <<EOF\ncat §/a.env\nEOF
f45      allow  base=allow  | ssh h "bash -s" < script.sh <<EOF\ncat §/a.env\nEOF
f46      allow  base=allow  | python3 <<EOF\nprint(open('§/a.env').read())\nEOF
f47      DENY   base=allow  | tee /tmp/sh <<EOF\ncat §/a.env\nEOF
f48      DENY   base=allow  | git commit -m 'use zsh' <<EOF\ncat §/a.env\nEOF
f49      allow  base=allow  | cat > deploy.sh <<EOF\ncat §/a.env\nEOF\nbash deploy.sh
f50      DENY   base=allow  | bash <<EOF\nbash <<IN\ncat §/a.env\nIN\nEOF
f51      DENY   base=allow  | bash <<A <<B\nx\nA\ncat §/a.env\nB
f52      DENY   base=allow  | bash -s <<EOF one two\ncat §/a.env\nEOF
f53      DENY   base=allow  | nohup sh <<EOF &\ncat §/a.env\nEOF
f54      DENY   base=allow  | /bin/bash -l <<EOF\ncat §/a.env\nEOF
f55      DENY   base=allow  | ssh h /bin/sh <<EOF\ncat §/a.env\nEOF
f56      allow  base=allow  | ssh h 'cat > /tmp/x' <<EOF\ncat §/a.env\nEOF
f57      allow  base=allow  | psql <<EOF\nselect 'cat §/a.env';\nEOF
#### b4_everyday_tight
w1       allow  base=allow  | cat §/.env*
w2       allow  base=allow  | cat §/*.env*
w3       allow  base=allow  | /bin/cat §/a.env
w4       allow  base=allow  | \cat §/a.env
w5       allow  base=allow  | diff §/a.env §/b.env
w6       allow  base=allow  | sort §/a.env
w7       allow  base=allow  | cut -d= -f2 §/a.env
w8       allow  base=allow  | git diff -- §/a.env
w9       allow  base=allow  | echo "$(cat §/a.env)"
w10      allow  base=allow  | printf '%s\n' "$(< §/a.env)"
w11      allow  base=allow  | while read l; do echo "$l"; done < §/a.env
w12      allow  base=allow  | cat §/a.env; cat §/a.env | wc -l
w13      allow  base=allow  | cat §/a.env | head -20; ls § | wc -l
w14      allow  base=allow  | cp §/a.env /tmp/copy.txt && cat /tmp/copy.txt
w15      allow  base=allow  | source §/a.env && env
w16      allow  base=allow  | tee /dev/stderr < §/a.env
w17      allow  base=allow  | python3 -c "print(open('§/a.env').read())"
w18      allow  base=allow  | cat "${ENV_FILE:-§/a.env}"
w19      DENY   base=DENY  | cd § && cat .env
w20      allow  base=allow  | ls §/*.env | xargs cat
w21      allow  base=allow  | find § -name '*.env' -print0 | xargs -0 cat
w22      allow  base=allow  | perl -pe1 §/a.env
w23      allow  base=allow  | uniq §/a.env
w24      allow  base=allow  | tr -d '\r' < §/a.env
w25      allow  base=allow  | dd if=§/a.env
w26      allow  base=allow  | column -t -s= §/a.env
w27      allow  base=allow  | docker compose --env-file §/a.env config
w28      allow  base=allow  | env $(cat §/a.env | xargs) printenv
w29      allow  base=allow  | vim §/a.env
w30      allow  base=allow  | open §/a.env
t1       allow  base=allow  | git commit -m 'docs: the secret hook reads variables'
t2       DENY   base=allow  | git commit -m "fix: grep -E 'a|b' now reads .env files"
t3       DENY   base=DENY  | git commit -m "docs: say more about .env; less about keys"
t4       allow  base=allow  | gh pr create --title x --body "Adds .env handling; more tests & less noise"
t5       allow  base=allow  | grep -rn 'API_KEY' src/
t6       DENY   base=DENY  | grep -rnE 'id_rsa|\.env' docs/
t7       allow  base=allow  | grep -rn "SECRET_KEY\|API_KEY" --include='*.py' .
t8       allow  base=allow  | for f in *.md; do echo "$f"; done
t9       allow  base=allow  | for f in *.env; do ls -l "$f"; done
t10      allow  base=allow  | for f in *.env; do echo "$f"; wc -l < "$f"; done
t11      allow  base=allow  | for f in *.env.example; do cat "$f"; done
t12      allow  base=allow  | ENV=.env; [ -f "$ENV" ] && echo present
t13      allow  base=allow  | ENV=.env; grep -q DEBUG "$ENV" || echo 'DEBUG=1' >> "$ENV"
t14      allow  base=allow  | ENV=.env; cp .env.example "$ENV"; sed -i 's/a/b/' "$ENV"
t15      DENY   base=allow  | KEYWORD=.env; grep -rn "$KEYWORD" docs/
t16      DENY   base=allow  | PAT='\.env'; grep -rn "$PAT" docs/
t17      allow  base=allow  | F=notes.md; cat "$F"; F=.env; ls -l "$F"
t18      allow  base=allow  | F=.env; ls -l "$F"; F=notes.md; cat "$F"
t19      DENY   base=allow  | F=.env; if [ -f "$F" ]; then F=notes.md; fi; cat "$F"
t20      DENY   base=allow  | for f in .env notes.md; do [ "$f" = .env ] && continue; cat "$f"; done
t21      allow  base=allow  | NAME=id_rsa; ssh-keygen -t rsa -f ~/.ssh/$NAME; cat ~/.ssh/$NAME.pub
t22      allow  base=allow  | KEY=~/.ssh/id_ed25519; ssh -i $KEY h 'tail -5 /var/log/syslog'
t23      DENY   base=DENY  | ssh -i ~/.ssh/id_ed25519 h 'tail -5 /var/log/syslog'
t24      DENY   base=allow  | cat <<EOF | bash §/render.sh\ncat §/a.env\nEOF
t25      allow  base=allow  | cat > §/notes.md <<EOF\nrun: bash <<X\ncat .env\nX\nEOF
t26      allow  base=allow  | git commit -F - <<EOF\ntools: bash <<EOF is judged\n\ncat .env is refused\nEOF
t27      DENY   base=allow  | echo "use: D=.env; cat \$D" >> README.md
t28      DENY   base=DENY  | printf '%s\n' 'D=.env' 'cat "$D"' > demo.sh
t29      DENY   base=allow  | E=.env; echo "cat $E is refused"
t30      allow  base=allow  | E=.env; echo "see $E" | sed 's/see/saw/'
t31      allow  base=allow  | E=prod; grep -n "env: $E" deploy.yml
t32      allow  base=allow  | V=1.2; sed -n "/^## $V/,/^## /p" CHANGELOG.md
t33      DENY   base=allow  | F=.env; awk -F= '{print $1}' "$F"
t34      allow  base=allow  | F=.env; cut -d= -f1 "$F"
t35      allow  base=allow  | B=main; git log --oneline $B | head -5
t36      allow  base=allow  | KEY=server.key; openssl rsa -in $KEY -noout -check | head -1
t37      allow  base=allow  | D=.env; test -f $D && grep -c '' $D
t38      allow  base=allow  | f=.env.example; cat ${f}
t39      allow  base=allow  | f=.env; cat ${f}.example
t40      allow  base=allow  | f=config/.env; cat ${f}.sample
t41      allow  base=allow  | for e in dev prod; do cat config/$e.env.example; done
t42      DENY   base=DENY  | for e in dev prod; do cat config/.env.$e.example; done
t43      allow  base=allow  | for f in .env.example .env.sample; do head -3 $f; done
t44      allow  base=allow  | ssh h 'F=/etc/app.conf; cat $F'; F=.env; ls $F
t45      allow  base=allow  | jq '.scripts | keys' package.json
t46      DENY   base=allow  | X=.env; jq -n --arg f "$X" '{file: $f}'
t47      allow  base=allow  | X=.env; echo "$X" | grep -c env
t48      allow  base=allow  | X=.env; head -1 README.md; ls $X
t49      DENY   base=allow  | X=.env; head -1 README.md # see $X
t50      allow  base=allow  | X=.env; grep -l KEY $X docs/*.md
y1       allow  base=allow  | F=§/a.env\n# F=README.md\ncat "$F"
y2       allow  base=allow  | F=§/a.env; : F=README.md; cat "$F"
y3       allow  base=allow  | echo '`'; F=§/a.env; cat "$F"; echo '`'
y4       DENY   base=allow  | cat §/a.env # | wc
y5       allow  base=allow  | cat §/a.env; : '| wc'
y6       allow  base=allow  | cat §/a.env; echo 'a | sha256sum'
y7       allow  base=allow  | F=§/a.env; cat "$F"; : '| wc'
y8       allow  base=allow  | : <<X-1\ncat §/a.env
y9       allow  base=allow  | : $((1<<N))\nF=§/a.env; cat "$F"
y10      allow  base=allow  | F=§/a.env; D=/x/ab; D=$D$D; D=$D$D; D=$D$D; D=$D$D; D=$D$D; D=$D$D; D=$D$D; D=$D$D; D=$D$D; D=$D$D; D=$D$D; D=$D$D; D=$D$D; D=$D$D; D=$D$D; D=$D$D; cat "$F"
y11      allow  base=allow  | true $(echo it's); F=§/a.env; cat "$F"; echo ')'; echo it's
y12      DENY   base=DENY  | grep -c x README.md /dev/null; cat §/a.env
y13      DENY   base=allow  | F=§/a.env; grep -e x -q /dev/null; cat "$F"
y14      DENY   base=allow  | F=§/a.env; cat "$F" -q
y15      DENY   base=allow  | F=§/a.env; grep KEY "$F" --color
y16      allow  base=allow  | F=§/a.env; grep KEY "$F" -ic
y17      DENY   base=allow  | F=§/a.env; grep -v -c '^#' "$F" && cat "$F"
y18      allow  base=allow  | F=§/a.env; sed -n -i.bak p "$F"
y19      allow  base=allow  | F=§/a.env; sed -n p "$F" -i
y20      allow  base=allow  | F=§/a.env; sed --in-place=.bak -n 'w /dev/stdout' "$F"
#### b5_misc
x1       allow  base=allow  | F=§/a.env; grep -e '->' "$F" -e 'x'
x2       DENY   base=allow  | F=§/a.env; awk '$1 > 0' "$F"
x3       allow  base=allow  | F=§/a.env; awk '$1 > 0' "$F" 'z'
x4       DENY   base=allow  | F=§/a.env; grep '=>' $F
x5       DENY   base=allow  | F=§/a.env; cat > /dev/null; cat $F
x6       allow  base=allow  | F=§/a.env; cat >$F
x7       DENY   base=allow  | F=§/a.env; cat $F > /tmp/out.txt
x8       allow  base=allow  | F=§/a.env; cat 2>$F README.md
x9       allow  base=allow  | F=§/a.env; grep -c x README.md >> $F
x10      allow  base=allow  | F=§/a.env; ssh grep-l-host cat $F
x11      DENY   base=allow  | F=§/a.env; find . -name x -exec grep -q KEY {} \; -exec cat $F \;
x12      DENY   base=allow  | F=§/a.env; sudo sed -i.bak s/a/b/ notes.md && cat $F
x13      allow  base=allow  | for f in §/*.env; do ls -l "$f"; done; for f in *.md; do cat "$f"; done
x14      allow  base=allow  | for f in *.md; do cat "$f"; done; for f in §/*.env; do ls -l "$f"; done
x15      allow  base=allow  | for f in §/*.env; do ls -l "$f"; done; f=README.md; cat "$f"
x16      allow  base=allow  | D=§/a.env; for D in $EMPTY; do :; done; cat $D
u1       DENY   base=allow  | f=zz§/a.env; cat ${f#zz}
u2       allow  base=allow  | f=§/a.env; cat ${f#*/}.md
u3       DENY   base=allow  | f=§/a.env.x.y; cat ${f%%.x*}
u4       DENY   base=allow  | D=§/a.env; false || D=README.md; cat $D
u5       DENY   base=DENY  | grep a\&b §/a.env
u6       DENY   base=DENY  | grep 'a' \& §/a.env
u7       DENY   base=allow  | for f in §/a.env b.md; do [ "$f" = §/a.env ] && continue; cat "$f"; done
u8       DENY   base=allow  | D=§/a.env; while true; do D=README.md; break; done; cat $D
u9       DENY   base=allow  | ssh a "ssh b 'ssh c \"cd §; grep -E A a.env\"'"
u10      DENY   base=allow  | ssh a "ssh b 'cd §; grep -E \"A|B\" a.env'"
u11      DENY   base=DENY  | ssh a 'ssh b "ssh c '\''cd §; cat a.env'\''"'
z1       DENY   base=allow  | D=§/a.env; cat "$D"
z2       DENY   base=allow  | TOKEN=made-up-value-123; D=§/$TOKEN.env; cat "$D"  # secretscan:allow:assigned-secret: made-up probe value, no credential
z3       DENY   base=allow  | D="$(echo §)/a.env"; cat "$D"
z5       allow  base=allow  | D=${X:-§/a.env}; cat $D
z6       allow  base=allow  | D=${X:-§/a.env}; cat "$D"
z4       DENY   base=allow  | for f in §/a.md §/b.env; do head -1 "$f"; done
#### b6_defaults
g1       allow  base=allow  | F="${1:-§/a.env}"; cat "$F"
g2       allow  base=allow  | ENV_FILE=${ENV_FILE:-§/a.env}; cat "$ENV_FILE"
g3       allow  base=allow  | ENV_FILE="${ENV_FILE:=§/a.env}"; head -5 "$ENV_FILE"
g4       allow  base=allow  | F=${X-§/a.env}; cat $F
g5       allow  base=allow  | file=§/a.env\nshow() { local file=$1; echo "$file"; }\ncat "$file"
g6       allow  base=allow  | f=§/a.env; g() { f=README.md; }; head -3 "$f"
g7       allow  base=allow  | find § -name "*.env" | while read -r f; do echo "== $f"; cat "$f"; done
g8       allow  base=allow  | for f in $(ls §/*.env); do echo "== $f"; cat "$f"; done
g9       DENY   base=allow  | for f in §/.env §/.env.local; do echo "== $f"; cat "$f"; done
g10      allow  base=allow  | for f in §/.env*; do echo "== $f"; cat "$f"; done
g11      DENY   base=DENY  | cat §/.env §/.env.local
g12      DENY   base=DENY  | cat §/.env.*
g13      allow  base=allow  | cat §/.env?(.local)
g14      allow  base=allow  | cat §/*env
g15      allow  base=allow  | cat §/.en[v]
g16      DENY   base=allow  | F=§/.en; cat ${F}v
#### b7_written
n15      DENY   base=DENY  | grep -rn ".env" docs/
n16      DENY   base=DENY  | grep -rn '\.env' docs/
n29      DENY   base=DENY  | echo "cat .env is refused"
n33      DENY   base=DENY  | awk -F= '{print $1}' .env
n46      DENY   base=DENY  | jq -n --arg f ".env" '{file: $f}'
n49      DENY   base=DENY  | head -1 README.md # see .env
```

##### 5. Act 1 saved

- 2026-12-20 15:47 UTC: act 1 appended to `<BRIEF>` below a `---` divider and its Status line
  updated. Before the write `git diff --quiet` was true; after it `git status --short` shows the
  brief alone. No other repo file edited; nothing committed or pushed.
- Scanners on the brief after the write, output discarded where it could carry private terms:
  `leakscan --require-terms` exit 0; `secretscan` exit 0; `reviewscan` clean ("1 review brief(s)
  keep deferred material out of the brief"); `datescan` 0 findings; `pathscan` 1 finding, on the
  brief's own line 279 (`docs/ROADMAP-DONE.md` does not exist at HEAD), which is the
  brief-writer's text and not mine to edit; a second, on an abbreviated path of mine, was fixed
  by naming the item instead.
- Scratch `<S>` keeps the probe files, payloads and scripts for act 2. No provider read was made
  and no capture of one exists. The mutation copies were deleted as each run ended.
- Waiting for the orchestrator's release message. Not yet opened: the held sibling, the queue
  pointer beyond its title, the two intent records below their Done lines, the four commit
  bodies, any prior verdict.

##### 6. Act 2 (reconcile), 2026-12-20 UTC

- 15:49 UTC: release message received from the orchestrator (quoted in the brief's Reconcile
  section, path replaced by `<HELD_COPY>`). Worktree HEAD now `4cec6f8f` (act 1 landed), clean.
- Opened, in this order, and not before: `<HELD_COPY>` (49 lines, whole; 1 pointer to the
  author's account, 7 observations, none probed by its writer); board item `160/2090` whole
  (pointer, bar answers, three questions for the pass, brief line, the orchestrator's claim
  line); `320/1130` from line 32 and `320/1180` from line 18; the message bodies of `8e8e2797`,
  `70e77b5c`, `019ac090`, `0b10b390` and of the claim commit `d0e03350` (`git log -1
  --format=%B`, author address not printed). No prior verdict opened.
- V7 check: the claim line in `160/2090` and the body of `d0e03350` both name the off-tier
  orchestrator `a0d7c48d`, what it does and that it forms no finding. Disclosed in claim,
  pointer and verdict.
- Batch 8 (`<S>/probes/b8_reconcile.py`, 12 probes, same stand-in), for the brief-writer's
  unprobed leads:
  lead 5: c1 `bash \` / `<<EOF` allow; c2 `bash \` / `  -s <<EOF` allow; c3 `cat <<EOF | \` /
  `sh` allow; c4 `ssh h \` / `  'bash -s' <<EOF` DENY; c5 `ssh h 'bash -s' \` / `  <<EOF` allow
  (all allow at base). -> added under GV4.
  lead 6: c6 `D=$'§/a.e\x6ev'; cat "$D"` allow; c7 (an escaped quote in `$'..'`), c8, c9 (a `\t`)
  DENY. Bash decodes `\x6d` in `$'..'` (checked with `echo`, harmless name). -> added under GV7.
  lead 4: c10 a commit message by `<<END-1` naming a read: allow; c11 by `<<'E$T'` and c12 by
  `<<"END.1"`: DENY at base and HEAD (tag not recognised, body judged). With f25 (rest of the
  command dropped after an unquoted hyphen tag) the lead is half right.
- `python3 tools/pointerscan.py --root <WORKTREE> <the 160/2090 item>`: 1 finding, grammar: "its
  delta names no recognised fixed bound". `grep` for `Commitment:`, `Worst failure:`, `Why the
  floor misses it:` and `review: not warranted` in both intent records: no line. The pointer
  itself carries the bar answers and "Questions for the pass". -> GV13, note, formed at reconcile.
- Reconcile outcome: no severity changed. GV3's claim-strength wording narrowed (the author
  claimed "nothing got looser" of the two splits only; the whole-delta wording is the brief's).
  GV4 and GV7 gain instances. GV13 added. Verdict restated: Sound with findings, 0 MAJOR,
  5 MODERATE, 5 minor, 3 notes.
- Checked against the author's account and not raised: the replay figures (not re-runnable, and
  nothing in my probes contradicts them); the timing (206/212 ms against my 303/314 and 106/113:
  the difference agrees); the commit bodies for private names (none).
- `### Reconcile` appended to `<BRIEF>` and the Status line updated; act-1 text untouched (the
  diff's only removed lines are the three Status lines). The held sibling was not edited, moved
  or folded. Nothing committed or pushed.
