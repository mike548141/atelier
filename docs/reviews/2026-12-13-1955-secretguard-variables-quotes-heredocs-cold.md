# Cold review — `secretguard` reads variables, quoted separators and heredocs a shell reads (`160/2090`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2090-rule-4-cold-pass-queued-the-secret-hook-reads-variables-quotes-and-heredocs.md`
**Status:** BRIEFED 2026-12-13 (UTC), queued. Waiting on the principal's approval of the review tier; not run.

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
