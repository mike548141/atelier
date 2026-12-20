# Cold review — `secretguard` reads variables, quoted separators and heredocs a shell reads (`160/2090`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2090-rule-4-cold-pass-queued-the-secret-hook-reads-variables-quotes-and-heredocs.md`
**Status:** ACT 1 SAVED 2026-12-20 (UTC): **Sound with findings**, 0 MAJOR, 5 MODERATE, 5 minor,
2 notes (`GV1` to `GV12`). Act 2 (reconcile) pending; the held sibling (1 file) is not yet
opened. Briefed 2026-12-13 (UTC).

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

**This brief's held sibling is not in the tree.** Its file name is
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
