# Cold review — `publishscan`'s ignore loader folded into `allowmarker` (`160/1850`)

**Status: BRIEF ONLY — the review has NOT run.**
Briefed 2026-11-29 UTC by a subagent worker (Opus 5.5) of headless brief-writer 8a554ca5
for the 2026-11-30 drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1850-rule-4-cold-pass-queued-publishscan-loader-fold.md`

**Pass type:** code cold pass, per `docs/method/REVIEW.md` rule 4. `allowmarker` is the one module
every scanner reads its ignore files and markers through, and `publishscan` is the gate on what a
repo may publish; how an exemption is read is doctrine by function (rule 3).
**Tier:** the principal-named review tier (currently Fable), checked at selection by whoever takes
the pass; it runs only on his approval under the general review-tier hold. A session that cannot
run on it stops (rule 4). The item notes the pass may be batched with the next scanner cold pass;
a batch still gives this delta its own verdict.
**Size of this pass:** small: about 110 lines of `tools/allowmarker.py`, 63 of `tools/publishscan.py`
(mostly removed), 130 lines of tests, in one commit.

## Why it earns a review

The change moves a security gate's strict reading of its own exemption file into a shared module,
behind four new parameters, and touches the shared function every other scanner calls. Two worst
failures:

1. **`publishscan` reads its ignore file more loosely than before**: a glob without its reason on
   its own line, a `#` glued to a glob, a control character, or a case-folded or directory-prefixed
   match now exempts a path it did not, so a file that must never be published passes the gate.
2. **Another scanner reads its ignore file differently**, because the shared default path changed
   shape, so an exemption widens or narrows in a scanner nobody was looking at.

The tests that pin the parameters were written with the change; the old `test_publishscan`
assertions are the only independent witness, and normal use meets only well-formed files.

## Spawn provenance

- **Author of the work under review:** session `f8dd3843` (`atelier-31`, Opus 5.5, principal-opened
  by `/atelier:work run`) and the Sonnet worker it dispatched, which wrote it, per the item. The
  session queued this pass and neither briefs nor takes it.
- **Who wrote this brief:** an Opus 5.5 subagent worker of headless brief-writer session
  `8a554ca5`, started 2026-11-29 UTC by the principal's review drain to write briefs for owed
  passes. Neither the worker nor `8a554ca5` wrote any of this delta. **Off-tier for review,
  disclosed: the brief-writer forms no finding and writes no severity**, and stops after writing.
  It ran no review and used no Fable model.
- **Barred from running this pass:** session `8a554ca5` and its workers (whoever writes a brief does
  not run it), and session `f8dd3843` with everything it started.
- **Contact, disclosed (rule 4):** the worker's only instructions came from `8a554ca5`: the item
  numbers, the order, the rules of the brief-writing run, and one provenance correction (how to name
  the worker here). They carried no framing of the work. No contact with the author session.
- **Who reviews:** a fresh session on the review tier, started for this pass by a session that
  passes rule 4's criterion. An orchestrator may hold the context partition and commit the records
  off-tier, only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch brief; `REVIEW.md` rules 1–4 and the standing checklist; the brief skill; two prior briefs
  for house form (brief halves only); the item `160/1850` whole (its pass-type line names what the
  author asks hardest; that is carried in the sibling, not here); the intent record `210/590`
  whole, **including its done note** (the author's account); the delta's `allowmarker.py` and
  `publishscan.py` diffs read with `git show --format=` (no message body); the pre-delta
  `read_reasoned_parts`; commit subjects through `git log`; two greps of `publishscan.py` and the
  loader; the results of the re-run lines below. It did **not** open any prior verdict, the session
  log, or the commit's message body. Its harness also loaded user-level and repo instruction files,
  which hold private context this brief does not carry. Everything evaluative it formed is in the
  held sibling.

## The acceptance test

The principal's pick on the GA1 finding, 2026-11-24, as the intent record quotes it: *"Make it one
module (Recommended)"*; the intent record's instruction under that pick, "keeping every current
refusal and message byte-identical under the existing tests", and its alternative, "if a parameter
cannot carry it, record in `allowmarker`'s docstring why this copy stays". `allowmarker`'s own
docstring rule (every difference is a parameter, never a default). `docs/method/GUARDS.md` rule (c)
on reasoned exemptions, and the rulings the strict reading carries (PA3 of 2026-08-03, C1F3/PA4,
PL7), as `publishscan.py`'s own text cites them. The fold is right when `publishscan`'s behaviour
on every ignore file, valid or not, is what it was at `a8ad814a^`, and every other scanner's is
too.

## What the work is

- **`a8ad814a`** — `tools: fold publishscan's ignore loader into allowmarker`, on `main`,
  2026-11-25 UTC.
- **`989be317`** — `board 210/580, 210/590: close both; queue their cold passes as 160/1840,
  160/1850`, the pointer's own landing; it touches the board only. The item's delta, "every commit
  on `main` after `a033f023` up to and including the commit that lands this pointer", is pinned
  here as `a033f023..989be317`, which holds `a8ad814a` alone on the delta's paths.

Delta paths: `tools/allowmarker.py`, `tools/publishscan.py`, `tools/test_allowmarker.py`.

First confirm the tree holds the delta, then read it body-free:

```
git merge-base --is-ancestor 989be317 HEAD; echo $?
git log --format='%h %ad %s' --date=short a033f023..989be317 -- tools/allowmarker.py \
  tools/publishscan.py tools/test_allowmarker.py
python3 tools/coldsweep.py --root . --commit a8ad814a
```

Plain `git show` is barred: it prints the message body (the author's account) before the diff, and
reading is atomic (rule 1). For the "before" side, read `git show a8ad814a^:tools/publishscan.py`
and `git show a8ad814a^:tools/allowmarker.py` (file contents at a revision print no message).
Since the pin, several commits have touched `allowmarker.py` (among them `f5028334`, `64040380`,
`3d5f09d5`, `8888bcc6`, on line-marker review-by dates); read them only as far as they change the
loader or the matcher this delta built:

```
git log --format='%h %ad %s' --date=short 989be317..HEAD -- tools/allowmarker.py \
  tools/publishscan.py tools/test_allowmarker.py
```

## The claims the delta makes

Extracted from the delta's docstrings and comments, not evaluated here. They are the author's
claims to test, not settled scope. Name your own load-bearing assumptions first (lens 1).

1. `load_ignore_globs` gains `same_line_reason`, `refuse_glued_hash`, `strip_controls` and
   `file_only`; `ignored` gains `case_sensitive` and `directories`. "Every one defaults to the
   reading the other scanners had, so none of them moved."
2. `publishscan`'s loader and matcher are now thin calls with its strict values, and "nothing of
   that copy is left behind".
3. `BadIgnoreFile` is an alias of `allowmarker.StrictIgnoreFileError`, whose messages are the old
   ones byte for byte; the strict loader stops at the first offending line.
4. `strip_controls`: lines are split first, then C0 controls and DEL dropped, "so a control
   character that `str.splitlines` treats as a break still breaks", and everything downstream
   (the glob matched, the glob echoed in an error) is control-free.
5. `refuse_glued_hash` "applies to any line that carries a `#` after a glob, in either reason
   mode".
6. `case_sensitive=True` matches with `fnmatchcase`; `directories=False` drops the
   directory-prefix form, "so only a glob that matches the whole path exempts it".
7. `read_reasoned_lines` is unchanged in behaviour (it now delegates to a text-level helper).

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and live
behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in scope,
and a non-goal that fences off the risk is a finding.

**Non-goals:** `publishscan`'s `NEVER_PUBLISH` list and its other checks; the later review-by work
on line markers, except where it changes this loader. **Every caller of `load_ignore_globs`,
`ignored` and `read_reasoned_lines` is in scope** for claim 1 and claim 7, not only `publishscan`.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else. Is
   one function with four strictness switches the right shape, against a second function, given
   that only one caller sets them and some combinations are never used? Is "byte-identical under
   the existing tests" a strong enough bar for a security gate's exemption reader?
2. **Correctness & quality.** Re-drive claims 1–7 by differential test: build a corpus of ignore
   files (valid, unreasoned, stanza-reasoned, glued `#`, `#` at column 0 after whitespace, CRLF,
   NUL, form feed, `\x1c`–`\x1e`, `\x85`, U+2028, invalid UTF-8, a directory of the ignore file's
   name, an absent file) and paths (case variants, directory prefixes, `**`, leading `/`), and run
   both the pre-delta and HEAD `load_ignores` and `_ignored` of `publishscan`, and the pre-delta and
   HEAD default `load_ignore_globs` and `ignored`, over all of them. Every difference in result,
   exception type or message is a finding or needs a reason. Record each overclaim against the text
   that makes it.
3. **Completeness / harvest.** Every caller of the changed functions at HEAD, and whether any now
   needs a parameter it does not pass (V3); one home for each piece of the strict grammar (V4); the
   docstrings and `tools/README.md` on ignore files agree (V5). Whether `publishscan` should read
   the review-by deferments the other ignore-file scanners now read, or is stated not to. Mutate
   scratch copies (flip a default, drop a refusal) to find tests that stay green.
4. **Security & privacy**, mandatory. At design altitude: an exemption reader that widens silently
   is a publication hole on every repo that runs `publishscan`; a shared default that moves is a
   hole in every scanner at once. At code altitude: control-character and terminal-escape handling
   in echoed globs, encoding handling (`errors="replace"`), path handling of the ignore file,
   checked against an open catalogue (OWASP ASVS V5 input handling and V7 log/output encoding;
   CWE-150 escape sequence injection; CWE-178 case sensitivity). Aim `/security-review` at the code
   only from a clean tree, as *House rules* says; weigh a clean pass over markdown as nothing.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Load-bearing assumptions to attack

Falsifiable; damage each with a probe or confirm it by re-driving it.

- A1. For every input, `publishscan` at HEAD exempts exactly the paths it exempted at
  `a8ad814a^`, and raises the same exception with the same message where it raised.
- A2. For every input, every other scanner's ignore reading at HEAD is what it was at
  `a8ad814a^`.
- A3. No combination of the new parameters that a future caller could pass reads an ignore file
  more loosely than its name implies.
- A4. Nothing a `.publishscanignore` contains can reach a terminal or log as a control sequence.

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, on 2026-11-29 UTC, at `78bf586e`,
single-process under `nice`; its observed results:

```
cd tools && nice -n 10 python3 -m unittest test_allowmarker   # Ran 98 tests, OK
cd tools && nice -n 10 python3 -m unittest test_publishscan   # Ran 60 tests, OK
nice -n 10 python3 tools/publishscan.py --selftest            # "publishscan selftest: OK"
```

Check `uptime` first (other passes share this machine), run one heavy line at a time, and read exit
codes explicitly. The differential test in lens 2 is yours to build; the brief-writer did not run
one.

## House rules for this run

- **Live systems:** read-only reads of live systems as needed; no live writes. A check that needs a
  write is marked NOT RUN, with why. No push, no write to GitHub, no network service changed.
- **Never print a secret** or any personal data. Fixtures are synthetic, under your scratchpad,
  deleted when you finish. A fixture that carries control characters is printed escaped
  (`repr`), never raw, in your verdict and your terminal.
- Name your own review worktree in the verdict (as a placeholder). It is read-only to you except for
  THIS file. Other sessions may be live on this machine: touch nothing outside your worktree and
  scratchpad. Child repos are read-only and reported by count only, never by name or path.
- One heavy process at a time, foreground, with a long timeout. Never run an installed tool by bare
  name from `PATH`: use `python3 tools/<x>.py` from your worktree. A scratch checkout of
  `a8ad814a^` for the "before" side is sanctioned.
- `/security-review` reads the session's pending diff, not this delta. Aim it at the code by
  reproducing the diff in a scratch clone, or discharge it by grounds and do the code-altitude read
  by hand, never with this brief or its sibling dirty.
- This pass is pending while you run it: anything you write to a commit subject before phase 2
  names the sibling by count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at about 100 columns; NZ English. This repo
  is PUBLIC: quote no secret, email address, home path, private repo name or estate fact.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it, and says whether it
  is *reproduced* or a *risk*.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order, whatever your
spawn prompt says; the log is on rule 2's barred list. If you met any of it anyway, disclose what.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material is held outside the repo under the rule-1 split and released only after the reviewer's act-1 findings are committed -->

Rule 2 bars until phase 2: `docs/sessions/`, every prior verdict in `docs/reviews/` (the GA1 pass
`160/060` and the passes that ruled PA3, C1F3/PA4 and PL7 included), every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title (this pass's item included: its pass-type
line carries the author's own questions), the commits' message bodies, and beyond its first line:

- `docs/roadmap/210-instruments-open-features/590-publishscan-keeps-its-own-ignore-loader.md`
  (the intent record; its done note carries the author's account; the principal's words it holds
  that bear on this pass are quoted above)

The board index, `docs/ROADMAP.md`, lists items by title; read no further in it than a title.

**This brief's held-back sibling is not in the tree.** Whoever orchestrates the pass holds it
outside the repo and every worktree, and releases it to you only after your act 1 is committed; by
count it holds 8 questions and 4 facts. Never look for it in git history, other checkouts,
scratchpads or temporary directories. Run by hand with no orchestrator, you open it yourself, as a
deliberate second act, after act 1 is committed, and disclose when.

The delta's own docstrings, comments and tests carry the author's account of why; they are the
delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/210-instruments-open-features/590-publishscan-keeps-its-own-ignore-loader.md \
  "load_ignore_globs|StrictIgnoreFileError|BadIgnoreFile|read_reasoned_lines|allowmarker.ignored"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Phase 1 (act 1).** Reproduce the floor first; work the lenses, your own assumptions, A1–A4 and the
re-run list. Append your verdict below a `---` divider in THIS file: provenance repeated (how you
were spawned, your tier, any orchestrator with its spawn prompt and release message quoted with
paths replaced by placeholders, what you read, the UTC day), per-lens answers, V1–V7 each answered or
discharged with grounds, each load-bearing assumption damaged or confirmed with its probe, a
per-commit ledger (read body-free yes/no, findings by id), findings with stable IDs (prefix `PF`:
`PF1`, `PF2`, …) and severities (MAJOR / MODERATE / minor / note), an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts, a re-run ledger and a follow-up checklist. **Record your
method beside them** (`REVIEW.md` § *The lifecycle*): what you examined, in what order, for which
check, what you left out and why; every check with its exact command or file and line and its
result; for every finding and non-finding, the evidence and the criterion that decides it. Then
STOP: act 1 is committed, unrevised, **before** the sibling is opened. Edit no other file.

**Phase 2 (act 2).** Open the sibling and the barred records; screen the commits' bodies; append
`### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions and the
author's account, any finding formed at reconcile marked as such, and the overall line restated.
Never revise act-1 text. Then fold the sibling in below the reconcile.

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept beneath it.
