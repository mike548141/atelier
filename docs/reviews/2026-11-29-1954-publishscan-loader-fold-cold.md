# Cold review — `publishscan`'s ignore loader folded into `allowmarker` (`160/1850`)

**Status: PASS RAN 2026-12-13 UTC — PASS-WITH-FINDINGS (0 MAJOR, 0 MODERATE, 6 minor, 4 notes;
`PF1`–`PF10`). Act 1 and the reconcile (act 2, no change) are written; the held sibling is folded
below the verdict and the review log appended. Every finding awaits the principal's decision.**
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

---

# Verdict — act 1 (cold; written before the held sibling or any barred record was opened)

**Overall: PASS-WITH-FINDINGS — 0 MAJOR, 0 MODERATE, 6 minor, 4 notes** (10 findings, `PF1`–`PF10`).
The fold is behaviour-preserving on every input this pass could build: `publishscan` exempts exactly
what it exempted at `a8ad814a^` and refuses with the same words, and no other scanner's reading
moved. The findings are about what the tests and the words around the fold can and cannot hold, not
about a path the gate now lets through. Every finding is the principal's to decide (rule 3); nothing
was applied.

## Provenance (V7)

- **Reviewer:** a fresh session on the review tier, model id `claude-fable-5-2` (Fable 5.2), started
  for this one pass. Tier was checked at selection by the orchestrator; this id is what ran.
- **Day:** 2026-12-13 UTC (act 1 started 03:05Z, written 03:32Z).
- **Tree:** review worktree `<worktree>`, detached at `6efd99d7`; clean at start (`git status --short`
  empty) and clean but for this file when act 1 was written.
- **Spawned by** headless orchestrator session `5b28b7e2-7e30-40ee-8b13-a41747fba4a1` (Opus 5.5),
  itself started by drain session `0c4e71bc-fe98-49a7-969d-5b0d98d7c08b` (Opus 5.5). Both are rule-4
  off-tier orchestrators: they hold the context partition, form no finding and write no severity.
  The spawn prompt states that the drain session wrote no brief and no delta and started no
  brief-writer. I was not started or instructed by brief-writer `8a554ca5` or its workers, nor by
  author session `f8dd3843` or anything it started; I cannot verify that from inside the session and
  record it as the spawn prompt's statement.
- **Authority to run:** the principal's drain order of 2026-12-13, as the spawn prompt quotes it:
  *"If we have a working and safe path to use API and/or batch API, there are any reviews that are
  suitable without reducing the integrity or quality of reviews. You can do those reviews using Batch
  and API from now for at least 100 dollars of API credit"*. This pass ran on the API-credit lane.
- **Contact:** none with the author, the brief-writer, or any session but the orchestrator's spawn
  prompt. No release message had arrived when act 1 was written.
- **Barred set honoured:** `docs/sessions/`, every prior verdict in `docs/reviews/`, every item under
  `docs/roadmap/160-doctrine-review-owed/`, the intent record `210/590`, and every commit message
  body. The held sibling was not in the tree and was not looked for.
- **What I read:** this brief, whole; `docs/method/REVIEW.md` lines 25–640; the delta through
  `tools/coldsweep.py --commit a8ad814a` (subject, stat, diff; no body); `tools/allowmarker.py` at
  HEAD lines 1–60 and 426–750 and its `DEFERMENT_FILES` table; `tools/publishscan.py` lines 1–60,
  275–323, 440–500, 505–523 and 590–675; `tools/report.py` lines 100–135; `tools/test_publishscan.py`
  lines 755–800 and a grep of its ignore-file lines; `tools/README.md` lines 1565–1596 and 3334–3475;
  `docs/method/GUARDS.md` lines 480–500 and 536–546; the pre-delta `tools/` tree as a scratch
  `git archive a8ad814a^ tools` (no message, no barred path); `git show --stat --format='%h %s'
  989be317` (subject and stat, no body: it touches five board files and nothing else).
- **Exposure, disclosed:** my harness loaded user-level and repo instruction files and a memory index
  before the brief; they hold private context this verdict does not carry, and nothing in them is an
  account of this delta. The git status shown at start-up carried five recent commit subjects, two of
  them a different pass's review records (its result line and finding count, no finding text). The
  delta's own docstrings name `210/590`, GA1, PA3, C1F3/PA4 and PL7; I read those names there and
  opened none of their records. The session log was not read.
- **Spawn prompt, quoted.** Home paths are replaced by the placeholders `<worktree>`, `<brief>`,
  `<review-log>` and `<user-config-dir>`, and one hardware detail of the shared machine by
  `<machine>`; the text is re-wrapped and otherwise unchanged.

```text
You are the cold reviewer for one rule-4 review pass in the atelier repo (PUBLIC).

WHO YOU ARE
- Item: atelier `160/1850` — cold pass on `publishscan`'s ignore loader folded into `allowmarker`.
- Worktree (your review worktree): "<worktree>". Use absolute, double-quoted paths and
  `git -C "<worktree>"` everywhere; never `cd` in a way that leaves state (a `cd` inside a single
  compound command, as the brief's re-run lines show, is fine). Paths may contain spaces:
  double-quote every path in every shell command.
- Brief: "<brief>". Read it in full FIRST and follow it exactly (its scope, lenses, assumptions
  A1–A4, re-run obligation, house rules, barred reading, coldsweep command, process). Read
  `docs/method/REVIEW.md` for the verdict shape and the standing checklist V1–V7. Skip the
  session-log step of the repo's read order (barred by rule 2).

PROVENANCE (state it in your verdict)
- You run on the Fable tier, the newest version; state the exact model id you run as. Tier was
  checked at selection.
- You were spawned by headless orchestrator session 5b28b7e2-7e30-40ee-8b13-a41747fba4a1 (Opus
  5.5), itself started by drain session 0c4e71bc-fe98-49a7-969d-5b0d98d7c08b (Opus 5.5). Both are
  rule-4 off-tier orchestrators: they hold the context partition, form no finding and write no
  severity. Drain session 0c4e71bc-fe98-49a7-969d-5b0d98d7c08b wrote no brief and no delta, and
  started no brief-writer.
- Barred sessions per the brief: brief-writer `8a554ca5` and its workers, and author session
  `f8dd3843` with everything it started. You were not started or instructed by any of them.
- You run under the principal's drain order of 2026-12-13, verbatim: "If we have a working and safe
  path to use API and/or batch API, there are any reviews that are suitable without reducing the
  integrity or quality of reviews. You can do those reviews using Batch and API from now for at
  least 100 dollars of API credit". This pass runs on the API-credit lane.
- Quote this spawn prompt in your provenance with home paths replaced by placeholders (e.g.
  `<worktree>`, `<review-log>`).

THE PARTITION
The brief's deferred sibling was removed from the tree on purpose and is held by the orchestrator
outside the repo. Do NOT look for it in git history, other checkouts, worktrees, scratchpads, temp
dirs or `<user-config-dir>`. Honour every item on the brief's barred list until act 2. It will be
released to you by message after your act 1 is committed.

REVIEW LOG (the principal, 2026-11-16: a review's work must be open and checkable once it is
complete)
Keep a running work log at "<review-log>" — the one file outside the brief you may write. Commands,
files and evidence only. As you work, append: each step you took (the command run, or the file and
line range read) and what it showed; each candidate finding with that evidence and the rule or
requirement it breaks; each item you checked and found sound, with that evidence. Enough detail
that someone else could repeat the steps. It is the audit trail of the review and what you read
first if interrupted; the verdict itself goes only in the brief. No secrets or live captures in it.
Act 1 entries are written before the sibling is released. Also note in the log every tool call that
was refused by a hook or a settings deny rule (the tool, what it was for, and what you did
instead); a refusal does not stop the pass: rephrase, or mark that check NOT RUN with the reason.
If there were none, say so in the log at the end.

WHAT YOU MAY WRITE
Only the brief file (plus the review log above, and synthetic fixtures/scratch checkouts in your
own scratch dir, deleted when you finish). In the brief: act 1 below a `---` divider; update the
Status line (never "fold-in owed"); keep the file's column width (~100); absolute ISO 8601 dates
from `date -u` only; NZ English. Run `python3 "<worktree>/tools/datescan.py"` (and check its --help
for the args) on the brief before finishing each act. Verbatim source quotes that trip a scanner
take its allow marker; never edit a quote.

WHAT YOU MUST NOT DO
- No commit, no push, no write to GitHub. No other file in the repo is edited.
- LIVE SYSTEMS: read-only reads of live systems are allowed as the review needs them (the
  principal, 2026-11-09, verbatim: "reads of live systems is fine as needed, Reviews that need
  writes should be de-priortised"). A read means nothing on the target changes; if a verb's effect
  is unsure, treat it as a write. NO live writes of any kind; a check that would need one is marked
  NOT RUN with the reason. Allowlist fields before printing (provider reads can carry credentials);
  never dump a user, key or certificate object raw. Leave no captures in scratch.
- Use `/usr/bin/python3` or `python3` from the worktree's tools (macOS has no `timeout`). Never run
  an installed tool by bare name from PATH. Never print a secret. No GUI apps; never `open`
  anything.
- LOAD: several passes share this <machine> and the principal's instruction is to keep it from
  crashing. Check `uptime` first. Run any test suite under `nice -n 10`, one suite at a time,
  single process (no xdist, `-n auto`, or parallel runners), foreground with a long timeout; prefer
  targeted tests over whole suites.
- PUBLIC REPO: refer to the orchestrators by session id only. Never write a session NAME, the word
  for the estate's root repo, any private repo's name or path, a home path, or any estate fact.
  Child repos are reported by count only.

HOW TO FINISH
Act 1: append your verdict per the brief's Process (phase 1), finishing with the overall line. Then
end your reply with: verdict, tally, brief path, and the exact words "ACT 1 SAVED". Then stop and
wait; the orchestrator will commit act 1 and message you the held sibling's path.
Act 2 (only after that message): open only that one file plus the barred records as the brief's
phase 2 says; append `### Reconcile` beneath your verdict, never revising act-1 text; do NOT fold
the sibling text in yourself (the orchestrator folds it). Update the review log. End with "ACT 2
SAVED".
```

  The prompt is process only: paths, tools, the barred set, the deliverable's shape, release timing.
  It carries no question about the delta and no pointer to where a risk lives.

## Method

In this order, and why:

1. **Floor.** Confirmed the tree holds the delta (`git merge-base --is-ancestor 989be317 HEAD` → 0;
   the delta-path log of `a033f023..989be317` → `a8ad814a` alone), then read the diff body-free.
2. **My own load-bearing assumptions**, written to the review log before any probe (R1–R7 below).
3. **Differential test** (lens 2, A1, A2): the pre-delta `tools/` tree in a scratch directory beside
   the HEAD tree, the same corpus through both in separate processes, results compared byte for byte.
4. **The brief's re-run lines**, one at a time under `nice -n 10`, exit codes read directly.
5. **Command-line differential**: the old and the HEAD `publishscan` on one scratch git repository.
6. **Parameter combinations** (A3) and **where a glob can reach output** (A4).
7. **Mutation** (lens 3): 20 single-edit mutants of a scratch copy of HEAD's `tools/`, plus an
   unmutated control, each against `test_allowmarker`, `test_publishscan` and `--selftest`.
8. **Callers, mirror sites and docs** (V3–V5): the brief's `coldsweep` line, the README, the
   doctrine's table of lowerings.
9. **Live behaviour**: a read-only, counts-only comparison over the real `.publishscanignore` files in
   the local repos.

**Left out, and why.** No run on a real Windows host (none here): PL7's host-independence was checked
by patching `os.path.normcase` to fold case, which is what makes `fnmatch` fold there; marked a
simulation. No tracked path with invalid UTF-8 in its name (this host's filesystem refuses one):
`PF9` is by reading and is marked a risk. `/security-review` was **not run**: it reads the session's
pending diff, the delta is landed, and the only dirty file is this brief, over which a clean pass
weighs nothing; the code-altitude read was done by hand against the catalogue the brief names. The
whole test suite was not run (load); the two suites the delta touches were. `NEVER_PUBLISH` and the
marker review-by work are the brief's non-goals; I judge neither fences off the delta's risk.

**One process note.** The first mutation run was launched in the background by my mistake and was
killed at its time limit after 15 mutants and part of the 16th; I re-ran the control and mutants
16–20 in the foreground. Nothing else heavy ran beside either. No tool call was refused by a hook or
a deny rule.

Scratch names: `<scratch>` is a directory of my own under the system temp folder; `old/` is the
pre-delta tree, `harness/` the scripts named below.

## My assumptions, then the brief's (each damaged or confirmed)

| Id | Assumption | Probe | Result |
|---|---|---|---|
| R1 | The fold keeps every observable of the old loader, the exception's place in the class tree included | differential 1 | **Damaged, harmlessly**: results and messages identical; the base class moved (`PF7`) |
| R2 | The default loader, now read → split → join → re-parse, is the identity on the old path, line numbers included | differentials 1 and 2 | Confirmed |
| R3 | No second reader or matcher of `.publishscanignore` survives | grep of `publishscan.py`; coldsweep | Confirmed: two call sites of `load_ignores`, both through the fold; `_ignored` at three sites |
| R4 | Each strict parameter at the call site is held by a test that reds when it is dropped | mutants M1–M6 | **Damaged** for `case_sensitive` (`PF1`); confirmed for the other five |
| R5 | Commits after the pin did not change the loader or matcher | `diff` of the region `class IgnoreFileError` … `review-by`, `a8ad814a` vs HEAD | Confirmed: identical. `publishscan` reads no review-by (`PF4`) |
| R6 | Where the strict pre-check and the stanza grammar both run, they agree on what a glob line is | reading (both use `raw.strip()`, skip blank and `#` lines, split at the first `#`); combinations probe | Confirmed |
| R7 | Wherever `publishscan.py` is shipped, `allowmarker.py` ships beside it | README (the unit of reuse is `tools/`); local repos, counts only | Confirmed: 1 repo holds a copy, with the module beside it |
| A1 | `publishscan` at HEAD exempts what it did at `a8ad814a^`, same exception and message | differentials 1, 2; CLI differential; live read | Confirmed on result, message, exit code, stdout and stderr; the exception's **type** differs (`PF7`) |
| A2 | Every other scanner's reading is what it was | differentials 1, 2 over the default `load_ignore_globs`, `ignored`, `read_reasoned_lines`, `read_reasoned_parts`; all 12 default callers pass positional arguments only | Confirmed |
| A3 | No combination of the new parameters reads more loosely than its name implies | combinations probe, 22 files × 8 | Confirmed as worded; one separable switch re-admits what PA3 refused (`PF5`) |
| A4 | Nothing in a `.publishscanignore` reaches a terminal or log as a control sequence | route of a glob to output; CLI differential with ESC, U+009B, U+202E | Confirmed at the command line, by `report.broken`, not by the loader alone (`PF6`) |

## Every check, with its command and result

All from `<worktree>` unless a scratch path is named. Fixtures with control characters are shown
escaped.

**C1 — floor.** `git status --short` → empty. `git merge-base --is-ancestor 989be317 HEAD; echo $?` →
`0`. `git log --format='%h %ad %s' --date=short a033f023..989be317 -- tools/allowmarker.py
tools/publishscan.py tools/test_allowmarker.py` → `a8ad814a` only. The same log over
`989be317..HEAD` → `f5028334`, `64040380`, `3d5f09d5`, `8888bcc6`. `python3 tools/coldsweep.py --root .
--commit a8ad814a` → 3 files, +254 −49, body not printed, 0 barred files touched.

**C2 — differential 1** (`<scratch>/harness/probe.py <tools> <out> <fixtures>`, run once per tree,
seeds 1850 and 590). Corpus: 66 hand-built ignore files (valid, bare, stanza-reasoned, glued `#`,
`#` after leading whitespace, CRLF, lone CR, NUL, VT, FF, `\x1c`–`\x1f`, DEL, `\x85`, U+2028, U+2029,
NBSP, U+3000, a BOM, U+009B, U+202E, invalid UTF-8 at four positions, empty reasons, doubled `#`) and
40,000 random byte strings over the same alphabet, each through `publishscan.load_ignores`, the
default `allowmarker.load_ignore_globs`, `read_reasoned_lines` and `read_reasoned_parts`; then an
absent file, a directory of the name, a dangling symlink, a symlink to a file, a symlink to a
directory and a mode-000 file; then 60,000 random (path, glob) pairs and a 23 × 27 hand grid (case
variants, directory prefixes, `**`, leading `/`, `!`, bracket classes, empty strings) through
`publishscan._ignored` and the default `allowmarker.ignored`. **281,589 cases a side.** `cmp` of the
two outputs: they differ only in the class line of the 32,203 raising `publishscan` cases — old
`['BadIgnoreFile', 'Exception', …]`, HEAD `['StrictIgnoreFileError', 'ValueError', 'Exception', …]`.
With that one name normalised by `sed`, `cmp` → identical. Every returned list and every message is
byte-identical.

**C3 — differential 2** (`probe2.py`, seed 210590). 40,000 line-structured files (1–5 lines, real
glob shapes with an injected control, `#` or BOM, 14 different line terminators, 5% with an invalid
byte) through `publishscan.load_ignores`, the default loader and `read_reasoned_lines`. `cmp` →
identical. Of the `publishscan` cases 25,401 hit the glued-`#` refusal, 9,814 another refusal and
4,785 returned (2,601 non-empty), so both branches were exercised.

**C4 — re-run ledger** (the brief's lines, at `6efd99d7`, 2026-12-13 UTC):

| Line | Brief's result at `78bf586e` | This pass |
|---|---|---|
| `cd tools && nice -n 10 python3 -m unittest test_allowmarker` | Ran 98 tests, OK | Ran 98 tests, OK, exit 0 |
| `cd tools && nice -n 10 python3 -m unittest test_publishscan` | Ran 60 tests, OK | Ran 60 tests in 43.3 s, OK, exit 0 |
| `nice -n 10 python3 tools/publishscan.py --selftest` | `publishscan selftest: OK` | `publishscan selftest: OK`, exit 0 |

All three reproduce. `git diff --stat a8ad814a^ HEAD -- tools/test_publishscan.py` is empty, so the
60 are the pre-delta witness unchanged.

**C5 — command-line differential** (`cli.py`). A scratch repository tracking `.env`, `.ENV`,
`sub/.env`, a `.mcp.json` one folder down and `ok.md`; 19 states of `.publishscanignore` (absent;
`.env # r`;
`.ENV # r`; `sub/ # r`; `sub/* # r`; `docs # r`; `*.env # r`; `* # r`; bare `.env`; `# why` above
`.env`; `.env#r`; `'\x1b[2J.env'` bare and reasoned with a second line `'.e\x00nv # r'`; `.env #`;
`'‮.env'`; `'\x9b2J.env'`; `'\xff.env # r'`; a directory; two globs joined by `'\x1c'`) × 6
argument sets (none, `--json`, `--history`, `--history --json`, `--warn`, `--staged`). Old and HEAD
compared on exit code, stdout bytes and stderr bytes: **114 runs, 0 differences.** `sub/ # r` and
`docs # r` exempt nothing on either side (no directory form), `.ENV # r` does not exempt `.env`.

**C6 — combinations** (`combos.py`): 22 files × the 8 settings of `same_line_reason`,
`refuse_glued_hash`, `strip_controls`. Three results worth stating: with `same_line_reason` alone,
`a#b.md # r` → `['a']`; `strip_controls` only ever tightened the stanza grammar (`'# why\n\x00\na.md\n'`
reads as two reasoned globs without it and as an unreasoned `a.md` with it, because the control-only
line becomes blank and ends the stanza); with `refuse_glued_hash` and no `strip_controls`,
`'a.md\x1f# r'` is accepted, because Python counts `\x1c`–`\x1f` as whitespace.

**C7 — a glob's route to output.** In `publishscan.py` the globs go to `_partition` and
`history_findings`, which only match; the one place a glob is printed is the `BadIgnoreFile` text,
through `report.broken` (lines 482–483 and 665–666), which drops
`[\x00-\x09\x0b-\x1f\x7f-\x9f‪-‮⁦-⁩]` (`tools/report.py` 103–104, 130–134). In C5
the exit-2 line for `'‮.env'` and `'\x9b2J.env'` printed neither character. At library level the
exception's own text keeps both (C2's hand cases).

**C8 — mutation** (`mutate.py`; each mutant is one string replaced once in a scratch copy). The
unmutated control M0 reds one test, `test_a_control_bearing_path_is_reported_clean`, because the
scratch copy is not inside a git repository; that error is in every row and is not counted.

| Mutant | Noticed by |
|---|---|
| M1 `publishscan` drops `same_line_reason` | both suites |
| M2 `publishscan` drops `refuse_glued_hash` | both suites |
| M3 `publishscan` drops `strip_controls` | `test_allowmarker` only (see `PF6`) |
| M4 `publishscan` drops `file_only` | `test_allowmarker` only |
| **M5 `publishscan` drops `case_sensitive=True`** | **nothing: all green** |
| M6 `publishscan` drops `directories=False` | `test_allowmarker` only |
| M7–M10 each loader default flipped to strict | `test_allowmarker` |
| **M11 `ignored` default `case_sensitive=True`** | **nothing** |
| M12 `ignored` default `directories=False` | `test_allowmarker` |
| M13 the empty-reason refusal removed | `test_allowmarker` |
| **M14 `StrictIgnoreFileError` based on `Exception`** | **nothing** |
| **M15 only a literal space counts before `#` (a tab is refused)** | **nothing** |
| **M16 `fnmatchcase` never used** | **nothing** |
| M17 DEL leaves the control set | both suites and `--selftest` |
| M18 the strict path skips the control strip | `test_allowmarker` |
| M19 the glued-`#` refusal removed | both suites |
| M20 the empty-reason message reworded | `test_allowmarker` |

**C9 — Windows simulation** (`winsim.py`, `os.path.normcase` patched to fold case). Old and HEAD:
`publishscan._ignored(".env", [".ENV"])` → False with and without the patch; default
`allowmarker.ignored(".env", [".ENV"])` → False without, True with, on both trees.

**C10 — callers** (the brief's `coldsweep` line, the pattern widened with `read_reasoned_parts`,
`am\.ignored` and `load_ignores\b`; 139 hits over 877 files, 1,129 barred files excluded, no
`--include-barred`). `allowmarker.load_ignore_globs(root, IGNORE_FILE)` and `allowmarker.ignored(rel,
globs)`, positional only, in `conflictscan`, `datescan`, `indexscan`, `leakscan`, `licenscan`,
`linkscan`, `pathscan`, `secretscan`, `sizescan`, `spellscan`, `stampscan`, `wrapscan`; the strict
keywords in `publishscan` alone; `read_reasoned_lines` in `signscan`; `read_reasoned_parts` in
`leakscan`. None needs a parameter it does not pass.

**C11 — live read, counts only** (`children.py`; nothing printed but counts, nothing written). Of 31
local repositories checked, this one included, 2 carry a `.publishscanignore`; the old and the HEAD
loader return the same list for both. 1 holds its own `tools/publishscan.py`, with `allowmarker.py`
beside it.

**C12 — review-by probe.** A scratch repository tracking `.env` with the ignore line `.env  # kept
for now, review-by: 2020-01-01` → HEAD `publishscan --root <it>` exits 0, prints the `suppressed:`
line and no `deferments:` line; `--json` has no `deferments` key.

**C13 — later commits.** `diff` of the text from `class IgnoreFileError` to the review-by banner,
`git show a8ad814a:tools/allowmarker.py` against HEAD → identical. The one later hunk in
`tools/test_allowmarker.py` adds `signscan` to `_LOADER_ONLY`.

## The claims, re-driven

| Claim | Result | Evidence |
|---|---|---|
| 1. Six new parameters; every default is the old reading | **Holds** | C2, C3, C10; M7–M10, M12 red. The `case_sensitive` default is unobservable on this host (`PF1`) |
| 2. `publishscan`'s loader and matcher are thin calls; "nothing of that copy is left behind" | **Holds** | diff; `_strip_controls` stays for the git seam, which is not the loader |
| 3. `BadIgnoreFile` is an alias; messages byte for byte; stops at the first offending line | **Holds, with an unstated change**: the base class (`PF7`) | C2; `test_strict_stops_at_the_first_offending_line` |
| 4. Split first, then strip; downstream is control-free | **Holds for C0 and DEL**; "control-free" is that set only (`PF6`) | C2 (`'\x1c'`, `'\x0c'`, `'\x85'`, U+2028 cases), C7 |
| 5. `refuse_glued_hash` applies in either reason mode | **Holds** | C6 |
| 6. `fnmatchcase`; no directory-prefix form | **Holds** | C2 grid, C5, C9 |
| 7. `read_reasoned_lines` unchanged | **Holds** | C2, C3 (80,000 files, identical) |

## The four lenses

**1. Approach & assumptions.** Folding the copy is what the principal picked, and the fold is clean:
one grammar, one error type, one matcher, and a call site that reads as the list of what is strict
about this scanner. Four independent switches is a defensible shape under the module's own rule that
every difference is a parameter, and I found no combination that reads more loosely than its name
says. Its cost is that 2 of the 16 combinations are in use, and one unused combination quietly
re-admits what a ruling refused (`PF5`). On the bar: "byte-identical under the existing tests" is
weaker than the brief's own acceptance test, since the existing tests name the ignore file on 18 lines
and reach few malformed shapes. The bar was met and, as it turns out, so was the stronger
one: this pass's differential is the evidence for that, and the tree holds none of its own (`PF8`).

**2. Correctness & quality.** Claims 1–7 hold (table above). Two statements in the delta's text are
stronger than what the code does: `file_only`'s "only a regular file counts" (`PF2`) and
`strip_controls`' "cannot repaint a terminal" (`PF6`). One change is real and unstated: the strict
error is now a `ValueError` (`PF7`). No silent scope-cut found.

**3. Completeness / harvest.** No caller needs a parameter it lacks (C10). The strict grammar has
one home. The README was not swept (`PF3`). `publishscan` does not read review-by dates and nothing
says whether that is meant (`PF4`). Mutation found five survivors: three are one gap (`PF1`), one is
`PF7`, one is `PF10`.

**4. Security & privacy.** *Design altitude:* the exemption reader did not widen (A1) and the shared
default did not move (A2); both were tested, not read. The reader still fails closed: every refusal
is exit 2 on every plane, `--warn` included (C5). *Code altitude,* against the brief's catalogue:
**CWE-178** — the ignore match is case-sensitive on any host by construction (C9), though no test
would notice its loss on a POSIX host (`PF1`); **CWE-150 / ASVS V7 output encoding** — the only echo
of ignore-file text is neutralised at `report.broken` for C0, DEL, C1 and the bidi controls (C7), and
the loader's own strip is narrower than its words (`PF6`); **ASVS V5 input handling** — the grammar
is allow-by-shape with a loud refusal, and `errors="replace"` cannot raise, but folds every invalid
byte to one character on both the glob and the path side (`PF9`, a risk, old behaviour); **path
handling of the ignore file** — the name is a constant joined to the repository top, a directory
reads as no file, an unreadable file is exit 2, and a symlink is followed (`PF2`, old behaviour).
`/security-review`: discharged, grounds under *Method*. No secret or personal data is read or
printed by the delta.

## Standing checklist

- **V1 — no claim stronger than its evidence.** Three: `PF2`, `PF6`, and the module docstring's "pins
  every parameter combination" read against the new switches (`PF5`).
- **V2 — re-run recorded proofs.** The brief's three lines reproduce (C4). The delta records no
  "live-proven" claim of its own.
- **V3 — a changed rule swept to its mirror sites.** `tools/README.md` was not touched (`PF3`). No
  skill, template or child-facing text states the ignore grammar apart from it and the scanner's own
  help text, which is right (`publishscan.py` 517–522).
- **V4 — one fact, one home.** The strict grammar: one home. The control set: `publishscan` now
  aliases `allowmarker.C0_CONTROLS_RE`, which is one home for that pair; `floor.py` and `report.py`
  hold two wider sets of their own (`PF6`).
- **V5 — no internal contradiction.** `publishscan._strip_controls` says "Same rule, same spelling as
  `floor.py`'s `_strip_controls`"; `floor.py` 383 strips `[\x00-\x1f\x7f-\x9f]`, and the delta's new
  `test_c0_controls_regex_is_c0_and_del_only` pins that `\x80` survives here (`PF6`). Cross-references
  checked for the rule they reach: `load_ignores` → `allowmarker.load_ignore_globs` reaches the strict
  parameters it names; the loader docstring's "GUARDS.md rule (c)" was not re-traced beyond the
  doctrine's lowering table, which agrees that a glob carries a reason.
- **V6 — security & privacy.** Lens 4 above; `/security-review` discharged with grounds.
- **V7 — spawn provenance.** In the brief and repeated above, spawn prompt quoted.

## Findings

Severity is mine; each is marked **issue** (wrong as it stands) or **risk** (could go wrong), and
*reproduced* or *by reading*. Counsel sits beneath each, labelled.

**PF1 — minor, risk, reproduced. No test can notice the loss of `publishscan`'s case-sensitive
match on a POSIX host.** Mutants M5 (the call drops `case_sensitive=True`), M11 (the default flips)
and M16 (`fnmatchcase` never used) leave both suites and the selftest green (C8). The two assertions
that look like the pin, `assertFalse(publishscan._ignored(".env", [".ENV"]))` in the new
`test_publishscan_passes_its_strict_parameters` and at `test_publishscan.py` 360–361, pass either
way wherever `fnmatch` does not fold case, which is every host the floor runs on. The property was
as unpinned before the fold; what changed is that it is now one keyword whose omission still reads
as working code, and the new test's comment says it is pinned. Criterion: R4; the item's own claim
that the parameters are pinned by that test. Effect if lost: on a host that folds case, `.ENV  # r`
would exempt `.env`.
*Counsel:* one assertion under a patched `os.path.normcase` (C9 shows it discriminates) holds all
three mutants.

**PF2 — minor, issue (the words) and risk (the behaviour), reproduced. `file_only` does not mean
"only a regular file".** The new docstring says "only a regular file counts; anything else … reads
as no globs". `Path.is_file()` follows symlinks: a `.publishscanignore` that is a symlink to a file
is read (C2, the symlink-to-file case returns `['a.md']` on both trees). So the globs and their
reasons can sit in another file, which is not "where a reviewer reads it" in the sense the loader's
own messages use. Old behaviour, unchanged by the fold; the overclaim is new text. Bounded: the run
still prints its `suppressed:` count and the exempted paths.
*Counsel:* either say "a regular file, or a symlink to one", or refuse a symlink; the second is a
behaviour change and so the principal's.

**PF3 — minor, issue, by reading. `tools/README.md` was not swept.** Its *Ignore files* paragraph
(3413–3421) gives one grammar for "`.<scanner>ignore`" files read through this module: a trailing
reason or a stanza above, and "`g/` or a bare directory name `g` matches everything beneath it".
Since the fold the module also reads `.publishscanignore`, where neither is true, and the section
names none of the six parameters nor `StrictIgnoreFileError`. The `publishscan` section (1589–1596)
has the matching rule right and does not say the reason must sit on the glob's own line. Criterion:
V3, V5.

**PF4 — minor, risk, reproduced. A `review-by` date in `.publishscanignore` is read by nothing, and
nothing says so.** C12: a date six years lapsed prints no line. The README's "Twelve scanners read
it" lists exactly the twelve default callers of the loader; `publishscan`, now the thirteenth
caller, is neither included nor stated as left out, and `DEFERMENT_FILES` has no row for it. The
doctrine makes a date on a glob optional (`GUARDS.md` 536–540), so this breaks no rule; but a reader
who dates an exemption on the publication gate, as the README invites for every ignore file, gets
silence where every sibling gives a 🟡. Criterion: lens 3 (the brief's own question); V3.
*Counsel:* decide it either way and write the answer in both places.

**PF5 — minor, risk, reproduced. The PA3 refusal is separable from the strict reading, and the
combination that drops it is untested.** `load_ignore_globs(…, same_line_reason=True)` without
`refuse_glued_hash` reads `a#b.md # r` as the glob `a` (C6): the exemption "for a different path
than written" that PA3 refused, in the mode built for the publication gate. No caller passes that
combination; no test covers `same_line_reason` alone, and the module docstring's "pins every
parameter combination" now covers a surface where 4 of 16 are pinned. Criterion: A3's spirit; V1.
*Counsel:* have `same_line_reason` imply the glue refusal, or say in its docstring line that it does
not.

**PF6 — minor, risk, reproduced at library level. `strip_controls` promises more than C0.** Its
docstring: "so a glob echoed in an error cannot repaint a terminal". It drops `[\x00-\x1f\x7f]`; a
C1 CSI (U+009B) and the bidi overrides pass into the glob and into `str(StrictIgnoreFileError)`
(C2). `publishscan` is safe because `report.broken` strips them later (C7), not because of this
switch, and the one end-to-end test of the echo asserts on ESC, which `report.broken` also strips,
so it cannot tell whether the ingest strip ran (M3 is caught by the unit test only). The fold gave
the narrow set a shared name and a test that pins `\x80` as kept, while `publishscan`'s docstring
still calls it the "same rule" as `floor.py`'s, which strips C1 (V5). Three sets now exist for one
purpose. A later caller that prints the exception itself inherits the gap. Criterion: V1, V5, A4.
*Counsel:* state the set in the docstring and name `report.broken` as the neutraliser, or widen the
set; widening changes which globs match, so it is the principal's.

**PF7 — note, issue, reproduced. The strict error changed base class and name without a word.**
`BadIgnoreFile` was a direct subclass of `Exception`; it is now `StrictIgnoreFileError(ValueError)`
(C2), and `BadIgnoreFile.__name__` reads differently in a traceback. Claim 3 speaks of messages only.
Nothing in the tree catches `ValueError` around the loader, so no behaviour moved; no test pins the
base either way (M14).

**PF8 — note, risk, by reading. The tree holds no evidence of the equivalence the fold claims.** The
new tests pin the parameters' meanings; the old tests are the only independent witness and reach few
malformed inputs. Equivalence to `a8ad814a^` was the acceptance test and is shown by this pass's
differential (C2, C3, C5), which lives in a scratch directory. Criterion: lens 1; the acceptance
test.
*Counsel:* nothing to build unless the loader is refactored again; then a differential against the
prior revision is the cheap proof.

**PF9 — note, risk, by reading; NOT RUN on a real path (this filesystem refuses the name).**
`errors="replace"` on the ignore file and on git's paths maps every invalid byte to U+FFFD, so a
glob written with one invalid byte matches a path with any other. Old behaviour, unchanged.

**PF10 — note, risk, reproduced. What counts as the space before `#` is unpinned.** M15 (a tab
before `#` refused) stays green. The rule is `str.isspace()`, so a tab, NBSP, U+3000 and, without
`strip_controls`, `\x1c`–`\x1f` all count (C6). Same as the old loader.

## Per-commit ledger

| Commit | Read body-free | Findings |
|---|---|---|
| `a8ad814a` | yes (`coldsweep --commit`) | `PF1`–`PF10` |
| `989be317` | subject and stat only; board files, not opened | none |
| `f5028334`, `64040380`, `3d5f09d5`, `8888bcc6` | subjects; the loader region by `diff` (unchanged), one test hunk | none (`PF4` touches their surface) |

## Follow-up checklist (for the principal's decision; nothing applied)

- [ ] `PF1` — pin the case-sensitive match so a POSIX run can fail on it.
- [ ] `PF2` — `file_only`: fix the words, or refuse a symlink.
- [ ] `PF3` — sweep `tools/README.md` (the ignore-file paragraph and the `publishscan` hatch).
- [ ] `PF4` — rule whether `publishscan` reads `review-by`; record the answer in the README.
- [ ] `PF5` — tie the glue refusal to `same_line_reason`, or document that it is separate.
- [ ] `PF6` — state or widen the control set; correct "same rule as `floor.py`".
- [ ] `PF7`–`PF10` — notes: record, or fold into the above.
- [ ] Reviewer's scratch directory is deleted at the end of act 2.

**Overall: PASS-WITH-FINDINGS — 0 MAJOR, 0 MODERATE, 6 minor, 4 notes.**

### Reconcile

*Act 2, 2026-12-13 UTC, same reviewer (`claude-fable-5-2`). Written after act 1 was committed as
`eb2e95b7`; no act-1 text is revised.*

**Release message, quoted** (from orchestrator session `5b28b7e2-7e30-40ee-8b13-a41747fba4a1`; the
held file's path replaced by `<held-copy>`; re-wrapped, otherwise unchanged):

```text
Act 1 is committed and on origin/main as eb2e95b7, unrevised. Act 2 may begin: you may now read
this one held file, the brief's deferred sibling: "<held-copy>". Per the brief's phase 2, you may
also now open the barred records and screen the commits' message bodies. Append `### Reconcile`
beneath your verdict in the brief (never revise act-1 text), with per-finding notes against the
sibling's questions and the author's account, any finding formed at reconcile marked as such, and
the overall line restated. Do NOT fold the sibling text in yourself; the orchestrator folds it.
Same rules as before: write only the brief and your review log, no commit or push, nice -n 10
single-process tests, public-repo wording, run datescan on the brief, delete your scratch
directory when done, record any refused tool call (or "none") in the log. End with "ACT 2 SAVED".
```

It is process only. Before opening anything I confirmed `eb2e95b7` exists and is HEAD's first
commit above the claim (`git log --format='%h %s' -3`) and that the tree was clean.

**Opened in act 2, in this order:** the held sibling (4 facts, 8 questions); the message body of
`a8ad814a` (`git log -1 --format=%B`); the item `160/1850`; the intent record `210/590`, whole; the
bodies of `f5028334`, `64040380`, `3d5f09d5`, `8888bcc6`, screened by `grep` for `publishscan`,
`load_ignore_globs` and `strict` (one hit, an importer-census remark; nothing on the loader); the
verdict that holds PA3 and PA4 (`2026-08-03-0649-publishscan-application-cold.md`, lines 88–108 and
148–158); a `grep` for C1F3 and PL7 in their two verdicts (heading lines only); a `grep` for
`symlink` across the `publishscan` verdicts. The GA1 pass was located by `grep` and not read
further: the principal's pick on it is already quoted in the brief and nothing in this pass turns
on its text. The session log was not opened; no finding needed it.

**Three checks added at reconcile** (each prompted by a sibling question):

- **RC-a (Q3).** `grep` for `import publishscan` and for calls of its `load_ignores`, `run`, `main`
  or `_ignored` across `tools/`, `instruments/` and `skills/`, tests and the tool itself left out →
  no hit. Nothing imports the scanner in-process, so no outer `except ValueError` exists to swallow
  the strict error.
- **RC-b (Q5).** A scratch root with a directory named as the ignore file, old tree and HEAD:
  `wrapscan` → exit 2, "cannot read …: Is a directory", both; `datescan` → the same, both. Two of
  the twelve default callers sampled; the other ten were not run, and the differential (C2) shows
  the loader raises the same `IsADirectoryError` for all of them on both trees.
- **RC-c (Q6).** `allowmarker.ignored(…, case_sensitive=True, directories=True)` on six pairs: a
  file under a folder matches the glob naming that folder, with or without its trailing slash,
  one level down or two (True, True); the same file does not match when the folder's case
  differs on either side (False, False); the folder's own name does not match its slash form
  (False); a folder whose name merely starts with the glob does not match (False). The unused
  combination is right: the directory form under `fnmatchcase`.

**Against the author's account** (the commit body, the item, the intent record's done note). The
account claims what claims 1–3 of the brief carry, and act 1 confirmed each. Three points:

- "All default off/as before, so the other scanners read exactly as they did" — confirmed (A2).
- "with the same messages" — confirmed; the account, like the docstrings, is silent on the base
  class (`PF7` stands).
- "`test_allowmarker` pins each new parameter on its own, the publishscan wiring" — true for five
  of the six wiring values; `case_sensitive` is not pinned on a POSIX host (`PF1` stands, and this
  sentence is the claim it is recorded against). The done note's "about 14 new tests" matches the
  diff (14 new test methods).
- The intent record's bar, "byte-identical under the existing tests", was met, and so was the
  stronger one the brief set (`PF8` stands as a note).

**Against the sibling's facts and questions.**

| Sibling | Act-1 answer | Change |
|---|---|---|
| F1 (the item's own question) | A1 and A2 confirmed; PA3, C1F3/PA4 and PL7 refusals byte for byte (C2, C3, C5, C9) | none |
| F2, Q1 (the discarded `out`; constrain or test the combinations?) | Seen in act 1 (C6, R6) and judged dead work, not a defect: the check loop and the stanza parser agree on what a glob line is. The trap I found is the neighbouring one, `same_line_reason` without the glue refusal (`PF5`). | `PF5` widened in scope by one sentence: its counsel (tie or test) covers F2's combination too. Severity unchanged |
| F3 (split, join, split again) | Confirmed the identity by 80,000 files, line numbers included (R2) | none |
| F4, Q7 (review-by) | `PF4`, reproduced (C12) | none; the sibling's fact and my finding agree |
| Q2 (does a form feed split a line, old and new?) | Yes on both: `'a.md # r\x0cb.md # q\n'` reads as two entries on the old tree and at HEAD (C2 hand cases for `\x0b`, `\x0c`, `\x1c`–`\x1e`). Unchanged behaviour; a glob cannot hold those characters after the strip in any case | none |
| Q3 (`ValueError`; is anything swallowed?) | `PF7`; no `except ValueError` in `publishscan.py` | RC-a closes the `floor.py` and skills half: nothing imports it in-process. `PF7` stays a note |
| Q4 (`filename` echoed; glob stripped in every message path?) | Same string at the one call site (C5 stderr bytes identical). All three strict messages are built after the strip; the glued-`#` message echoes no glob at all (C7) | none |
| Q5 (directory under the default; exit 2 everywhere?) | Loader raises `IsADirectoryError` as before (C2) | RC-b: exit 2 on the two callers sampled, old and new. Not a finding |
| Q6 (the unused matcher combination) | Not probed in act 1 beyond one test line | RC-c: right. Not a finding |
| Q8 (three spellings of the control rule) | `PF6` and V4/V5: they are not one rule in three spellings but three different sets, and "same rule as `floor.py`" is false | none |

The sibling raised nothing act 1 had missed as a defect; Q5 and Q6 were gaps in my probing and are
now run. Act 1 found five things the sibling did not ask about: `PF1`, `PF2`, `PF3`, `PF9`, `PF10`.

**Against the prior rulings.**

- **PA3** was ruled as *reject a glob containing `#`*, on the ground that "a silent rewrite of a
  security exemption is the wrong failure direction". That is the direction `PF5`'s combination
  takes, so `PF5` stands as written; no caller reaches it.
- **C1F3 / PA4** were ruled "STRIP C0 CONTROLS AT PARSE". So the C0-and-DEL set is the ruled set,
  not an oversight, and the counsel under `PF6` to "widen the set" would reopen a ruling: I withdraw
  nothing from act 1, and add here that the part of `PF6` that stands on its own is the words (the
  docstring's "cannot repaint a terminal", and "same rule" as a `floor.py` set that has since grown
  to include C1) and the test that cannot see the ingest strip. Severity unchanged: minor.
- **PL7** concerns case variants of the *listed* names passing; the ignore side's case-sensitivity
  is the deliberate opposite, as the code comment says. `PF1` is about the test, and stands.
- No earlier `publishscan` verdict I searched treats a symlinked ignore file (the one `symlink` row
  found is about tracked symlinks named like listed files). `PF2` is not a re-raise of a ruled point.

**Per finding, after reconcile.**

| Id | Severity | After reconcile |
|---|---|---|
| `PF1` | minor | stands; recorded against the commit body's "pins … the publishscan wiring" |
| `PF2` | minor | stands; not previously ruled |
| `PF3` | minor | stands |
| `PF4` | minor | stands; matches sibling F4/Q7 |
| `PF5` | minor | stands; counsel extends to F2's check-only combination |
| `PF6` | minor | stands on the words and the test; the set itself is as ruled (C1F3/PA4) |
| `PF7` | note | stands; RC-a shows nothing swallows it |
| `PF8` | note | stands |
| `PF9` | note | stands; still NOT RUN on a real path |
| `PF10` | note | stands |

No finding was formed at reconcile, none withdrawn, no severity changed. The scratch directory
(the pre-delta tree, the harness scripts and their outputs) was deleted at the end of this act; the
scripts' corpora and seeds are described under C2–C12 closely enough to rebuild them.

**Overall, restated: PASS-WITH-FINDINGS — 0 MAJOR, 0 MODERATE, 6 minor, 4 notes** (`PF1`–`PF10`).
With no MAJOR the cycle closes under the close rule once the principal has decided the ten.

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-13)

The brief-writer's held-back sibling (4 facts, 8 questions), folded here verbatim by headless
orchestrator session 5b28b7e2-7e30-40ee-8b13-a41747fba4a1 (Opus 5.5, off-tier; it forms no finding
and writes no severity), started by drain session 0c4e71bc-fe98-49a7-969d-5b0d98d7c08b. The sibling
was never committed to the tree: it was held outside the repo and every worktree from its writing
until the release, and released to the reviewer by message only after act 1 was committed
(`eb2e95b7`); the reconcile above answers it. Refused tool calls: none, the orchestrator's or the
reviewer's (the reviewer's log below records none in either act).

# Deferred — seeded questions and facts for `2026-11-29-1954-publishscan-loader-fold-cold` (`160/1850`)

Open only after your act-1 findings are committed. Written by a subagent worker (Opus 5.5) of
headless brief-writer session 8a554ca5, 2026-11-29 UTC, at `78bf586e`. These are the brief-writer's
attack angles plus the author's own question from the item: a floor, never a fence. Each is a lead
to reconcile against, not a finding.

## Facts the brief-writer observed (4)

F1. The item's pass-type line asks: "does every scanner read its ignore file exactly as before, and
    does `publishscan` keep every refusal byte for byte (PA3, C1F3/PA4, PL7)."
F2. In `load_ignore_globs` at `a8ad814a`, when `refuse_glued_hash=True` and
    `same_line_reason=False`, the strict loop runs, builds `out`, and then discards it: the result
    comes from `_reasoned_lines_from_text("\n".join(lines))`. The loop is then a check only. No
    caller passes that combination.
F3. The default path now reads `splitlines()`, optionally strips controls, re-joins with `"\n"` and
    hands the text to `_reasoned_lines_from_text`, which splits again; before, it read the file
    through `read_reasoned_lines` directly. Line numbers and entries should match, since no split
    line holds a break character; that is the claim to test, not settled.
F4. `grep` for review-by or deferment handling in `tools/publishscan.py` at `78bf586e` finds none,
    and `5d68d780` ("read review-by deferments in eleven ignore-file scanners") does not touch
    `publishscan.py`.

## Seeded questions (8)

Q1. F2: is a parameter combination that builds a result and throws it away a latent trap for the
    next caller (A3)? Should the combinations be constrained, or each one tested?
Q2. With `strip_controls=True`, the strip happens after `splitlines`; a `\x1c`, `\x1d`, `\x1e`,
    `\x0b` or `\x0c` splits a line before it is stripped. Did the old `publishscan` loader split the
    same way (it also called `splitlines` first)? Does a form feed inside a glob now make two
    entries where the author meant one, in both old and new?
Q3. Does `StrictIgnoreFileError` subclass `ValueError` where the old `BadIgnoreFile` subclassed
    `Exception`? Does any `except` in `publishscan`, `floor.py` or a skill catch `ValueError` and now
    swallow a strict-grammar error that used to propagate as exit 2?
Q4. The old `publishscan` loader echoed `IGNORE_FILE` in messages; the new one echoes the
    `filename` argument. Same string at the one call site, but is the echoed glob still stripped of
    controls in every message path (claim 4)?
Q5. `file_only=False` (the default) lets a directory named like the ignore file raise on read: is
    that the behaviour every other scanner had, and is the exit code 2 everywhere?
Q6. `ignored(..., directories=True)` with `case_sensitive=True` is a combination no caller uses: is
    it right (`g.rstrip("/") + "/*"` under `fnmatchcase`)?
Q7. F4: should `publishscan` read review-by deferments, or is its stricter grammar a reason it does
    not? Is either stated in one home?
Q8. Claim 2 says nothing of the copy is left behind; `_strip_controls` and `CONTROL_CHARS_RE`
    still live in `publishscan.py` (the latter now aliased to `allowmarker`), used for git output
    and stderr, and its docstring names a `floor.py` twin. Three spellings of one rule: is that one
    fact with stamped copies, or a second source (V4)?

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

# Review log — atelier 160/1850 cold pass (publishscan loader fold)

Reviewer model: claude-fable-5-2. Act 1 started 2026-12-13T03:05Z.

## Act 1

- 03:05Z `uptime` → load 5.27 6.13 8.06. `date -u` → 2026-12-13T03:05:30Z.
- Read brief `docs/reviews/2026-11-29-1954-publishscan-loader-fold-cold.md` lines 1–276 (whole).
- Read `docs/method/REVIEW.md` lines 25–640 (rules 1–4, lenses, re-run, V1–V7, lifecycle). Session-log
  step of the read order skipped (rule 2). Not read: docs/sessions, prior verdicts, 160-* items, 210/590.
- `git status --short` → clean. `git rev-parse HEAD` → 6efd99d7. `git merge-base --is-ancestor 989be317 HEAD` → 0.
- `git log --format='%h %ad %s' --date=short a033f023..989be317 -- <3 delta paths>` → a8ad814a only.
- `git log ... 989be317..HEAD -- <delta paths + test_publishscan.py>` → 8888bcc6, 3d5f09d5, 64040380, f5028334 (subjects only).
- `python3 tools/coldsweep.py --root . --commit a8ad814a` → subject, stat (3 files, +254 −49), diff; body not printed;
  0 barred files touched.

### My own load-bearing assumptions (named before any probe; lens 1)
- R1. The fold preserves every observable of the old loader, including the exception's place in the
  class hierarchy (old `BadIgnoreFile(Exception)`; new alias of `StrictIgnoreFileError(ValueError)`), not
  only its message.
- R2. The default path of `load_ignore_globs` (now read → splitlines → join → re-parse) is the identity on
  what the old `read_reasoned_lines(path)` path did, line numbers included.
- R3. No second read site of `.publishscanignore` or second matcher survives (selftest, other tools).
- R4. The new tests can fail: each strict parameter at the publishscan call site is pinned by a test that
  reds when it is dropped.
- R5. Commits after the pin did not change the loader/matcher so publishscan silently gained or lost a
  behaviour (review-by deferments).
- R6. Where the strict pre-check and the default stanza grammar both run (`refuse_glued_hash` alone), they
  agree on what a glob line is.
- R7. Every place that ships or copies `publishscan.py` also ships `allowmarker.py` (it is a new import).
- Read `tools/publishscan.py` grep of loader/matcher/except sites, then lines 440–500 and 590–675 (both
  entry points: `run` catches NotARepo, BadIgnoreFile, RuntimeError, OSError in that order; `run_history`
  catches NotARepo, (BadIgnoreFile, RuntimeError), OSError). No `except ValueError` in the file.
- Read `tools/allowmarker.py` at HEAD lines 426–750 (IgnoreFileError, StrictIgnoreFileError, read_reasoned_*,
  load_ignore_globs, ignored, review-by reader).
- coldsweep (brief's command, pattern widened with `read_reasoned_parts|am\.ignored|load_ignores\b`) → 139 hits /
  877 files, 1129 barred files excluded. Callers of `allowmarker.load_ignore_globs`: conflictscan, datescan,
  indexscan, leakscan, licenscan, linkscan, pathscan, secretscan, sizescan, spellscan, stampscan, wrapscan (12,
  all positional `(root, IGNORE_FILE)`), plus publishscan (strict). `allowmarker.ignored`: the same 12 with two
  positional args, plus publishscan. `read_reasoned_lines`: signscan:112. `read_reasoned_parts`: leakscan:1524.
- Scratch: `git archive a8ad814a^ tools | tar -x` into `<scratch>/old` (115 files; tools/ only, no barred path).
  `_strip_controls` body identical old vs HEAD (diff of the function text → same).
- DIFFERENTIAL 1 (`<scratch>/harness/probe.py`, seeds 1850 and 590): 66 hand-built ignore files + 40,000 random
  byte strings (alphabet: glob chars, `#`, space, tab, LF, CR, NUL, VT, FF, ESC, FS/GS/RS/US, DEL, NEL, U+2028,
  U+2029, NBSP, U+3000, BOM, U+009B, U+202E, invalid UTF-8) × {publishscan.load_ignores, default
  load_ignore_globs, read_reasoned_lines, read_reasoned_parts}; absent file, directory, dangling symlink,
  symlink to file, symlink to dir, mode-000 file; 60,000 random (path, glob) pairs + a 23×27 hand grid ×
  {publishscan._ignored, default ignored}. 281,589 cases each side. Result: the ONLY difference is the MRO of the
  strict exception: old `BadIgnoreFile → Exception`; HEAD `StrictIgnoreFileError → ValueError → Exception`
  (32,203 raising cases). With that name normalised, `cmp` → identical. Messages byte-identical.
- DIFFERENTIAL 2 (`probe2.py`, seed 210590): 40,000 line-structured files (1–5 lines; globs with injected
  controls/`#`; 14 line terminators; 5% invalid UTF-8) × {publishscan.load_ignores, default load_ignore_globs,
  read_reasoned_lines}. `cmp` → identical (class name normalised). 25,401 of the publishscan cases hit the
  glued-`#` refusal, 2,601 returned globs.
  → A1 confirmed on results and messages; A2 confirmed for the default loader, matcher and both readers.
  → CANDIDATE PF (R1): exception base class changed (Exception → ValueError); not carried by claim 3.
- RE-RUN (brief's three lines, at HEAD 6efd99d7, under `nice -n 10`, one at a time, exit codes read directly):
  `cd tools && python3 -m unittest test_allowmarker` → Ran 98 tests, OK, exit 0.
  `cd tools && python3 -m unittest test_publishscan` → Ran 60 tests in 43.3s, OK, exit 0.
  `python3 tools/publishscan.py --selftest` → "publishscan selftest: OK", exit 0.
- `git diff --stat a8ad814a^ HEAD -- tools/test_publishscan.py` → no change (the file is the pre-delta witness as is).
- CLI DIFFERENTIAL (`<scratch>/harness/cli.py`): scratch git repo tracking `.env`, `.ENV`, `sub/.env`,
  `docs/.mcp.json`, `ok.md`; 19 ignore-file states (absent, valid, case variant, `sub/`, `sub/*`, bare dir, `*`,
  bare glob, stanza-reasoned, glued `#`, ESC in glob, NUL in glob, empty reason, U+202E, U+009B, invalid UTF-8, a
  directory, FS-separated) × 6 argument sets (none, --json, --history, --history --json, --warn, --staged); old
  CLI vs HEAD CLI compared on (exit code, stdout bytes, stderr bytes) → 114 runs, 0 differences.
  Seen in passing: the exit-2 line for a glob holding U+202E or U+009B prints without them (report.broken).
- Read `tools/report.py` 100–135: `broken` → `strip_controls` drops `[\x00-\x09\x0b-\x1f\x7f-\x9f‪-‮
  ⁦-⁩]`. The only route a glob takes to output in publishscan is BadIgnoreFile → report.broken
  (grep of `globs` uses: `_partition`, `history_findings`, both match-only). → A4 confirmed at the CLI.
  Library level: `str(StrictIgnoreFileError)` keeps C1 and bidi characters (probe.py hand cases U+009B,
  U+202E: message carries them). → candidate note: `strip_controls` docstring claim is C0-only.
- COMBINATIONS (`<scratch>/harness/combos.py`): 22 tricky files × 8 combinations of same_line_reason /
  refuse_glued_hash / strip_controls. No combination returned a glob its switches' names say it refuses.
  `same_line_reason=True, refuse_glued_hash=False` on `a#b.md # r` → ['a'] (PA3's truncation, reachable by a
  caller that sets one switch without the other). `strip_controls` only ever tightened the stanza grammar
  (a control-only line becomes blank and ends the stanza). → A3 holds as worded; candidate minor on the
  separable PA3 switch.
- README: `tools/README.md` 1565–1596 (publishscan) and 3334–3470 (allowmarker, ignore files, review-by). The
  delta touched no README. The ignore-file paragraph (3413–3421) gives the stanza form and the `g/` directory form
  for "`.<scanner>ignore`" with no word that the module now also carries a strict reading; "Twelve scanners read
  [review-by]" lists the 12 default callers; publishscan is not named as left out. `DEFERMENT_FILES`
  (allowmarker.py:940) has 12 entries, no publishscan. GUARDS.md 536–540: a glob "stay[s an] acceptance: a
  reason, no end date", so a date on a glob is optional by doctrine.
- MUTATIONS started (`<scratch>/harness/mutate.py`, 20 single-edit mutants of a scratch copy of HEAD tools, each
  run against test_allowmarker, test_publishscan and --selftest). Launched in the background by mistake (meant
  foreground); nothing else heavy was run beside it.
- LIVE READ, counts only (`<scratch>/harness/children.py`; read-only, nothing printed but counts): of 31 local
  repos under the estate's repo folder (this one included), 2 carry a `.publishscanignore`; old and HEAD
  `load_ignores` return the same on both (2/2). 1 repo holds its own `tools/publishscan.py` and it has
  `allowmarker.py` beside it (0 copies without). → R7 confirmed locally.
- WINDOWS SIMULATION (`winsim.py`: `os.path.normcase` patched to lower-case, as `ntpath` does): old and HEAD
  `publishscan._ignored(".env", [".ENV"])` → False under the patch (host-independent, PL7 kept); default
  `allowmarker.ignored` → True under the patch on both (unchanged). → claim 6 confirmed; CWE-178 checked.
- REVIEW-BY PROBE: scratch repo, tracked `.env`, ignore line `.env  # kept for now, review-by: 2020-01-01` →
  HEAD `publishscan --root` exit 0, "clean", no `deferments:` line; `--json` has no `deferments` key (grep -c → 0).
  → candidate PF: a dated deferment in `.publishscanignore` is never reported, and nothing says so.
- Read `tools/test_publishscan.py` 755–800 (the repaint tests): the exit-2 test asserts ESC absent from stderr;
  `report.broken` strips ESC by itself, so that test cannot tell whether the ingest strip ran.
- Read `tools/publishscan.py` 275–312 and 505–523, `tools/allowmarker.py` 1–60 (module docstring: "pins every
  parameter combination").
- First mutation run was killed at the background time limit after M15 and part of M16 (my launch mistake);
  re-ran M0 (unmutated control) and M16–M20 in the foreground: exit 0 of the harness.
  Results: control M0 reds only `test_a_control_bearing_path_is_reported_clean` (scratch copy is not in a git
  repo; baseline, ignored). Caught: M1–M4, M6–M10, M12, M13, M17–M20. SURVIVORS (all green): M5 (publishscan drops
  case_sensitive=True), M11 (ignored default case_sensitive=True), M16 (fnmatchcase never used), M14 (strict
  error based on Exception), M15 (only a literal space counts before `#`).
  → PF1 (case-sensitivity unpinned on POSIX; criterion R4), PF7 (base class), PF10 (space rule unpinned).
- `diff` of `class IgnoreFileError`…review-by banner, `git show a8ad814a:tools/allowmarker.py` vs HEAD → identical.
  `git diff a8ad814a HEAD -- tools/test_allowmarker.py` → one hunk: `_LOADER_ONLY` gains `signscan`.
- `grep -n "_strip_controls\|CONTROL" tools/floor.py` → floor.py:383 `[\x00-\x1f\x7f-\x9f]` (C1 included);
  publishscan's `_strip_controls` docstring says "same rule" → V5 contradiction, in PF6.
- `git show --stat --format='%h %s' 989be317` → 5 board files only; none opened.
- Symlink-to-file case in differential 1 → `['a.md']` on both trees; `file_only` docstring says "only a regular
  file counts" → PF2.
- Findings written: PF1–PF6 minor, PF7–PF10 notes. Non-findings: A1, A2, claims 1–7, R2, R3, R5, R6, R7 (evidence
  in the verdict's check list C1–C13).
- Verdict drafted in `<scratch>/harness/verdict_act1.md`, appended to the brief below a `---` divider; Status line
  updated. Scanners over the brief: datescan clean (exit 0), wrapscan, leakscan, secretscan, spellscan,
  reviewscan, linkscan clean; pathscan flagged one fixture name in my own prose (a nested fixture path that
  reads as a repo path), reworded, then clean.
- `/security-review` NOT RUN: landed delta, only the brief dirty; discharged with grounds in the verdict.
- Tool calls refused by a hook or deny rule in act 1: none.
- Scratch directory kept for act 2 (old tree, harness, outputs; synthetic fixtures only, no live captures: the
  live read printed counts and stored nothing). To be deleted when act 2 ends.
- ACT 1 SAVED 2026-12-13T03:34Z. Sibling not yet released; no barred record opened.
- ACT 2 started 2026-12-13T03:33Z: release message received naming commit eb2e95b7 and the held sibling path <held-copy>.
- Confirmed `eb2e95b7` is a commit and sits above the claim (`git log --format='%h %s' -3`); tree clean.
- Opened the held sibling (`cat <held-copy>`): 4 facts, 8 questions.
- `git log -1 --format=%B a8ad814a` → the author's account; claims match the brief's claims 1–3.
- `cat` of item 160/1850 and of intent record 210/590 (whole).
- Bodies of f5028334, 64040380, 3d5f09d5, 8888bcc6 screened by grep (publishscan|load_ignore_globs|strict) →
  one hit, an importer-census remark; nothing on the loader.
- `grep -rln 'PA3|PA4|PL7|C1F3' docs/reviews` → 10 files; read `2026-08-03-0649-publishscan-application-cold.md`
  88–108, 148–158 (PA3 note and ruling: reject a glob containing `#`; PA4 folded into C1F3 "STRIP C0 CONTROLS AT
  PARSE"). grep heading lines for C1F3 and PL7 in their verdicts. `grep -rn symlink docs/reviews/*publishscan*` →
  only a row on tracked symlinks named like listed files; ignore-file symlink not previously treated.
- RC-a (Q3): grep for in-process importers/callers of publishscan in tools/, instruments/, skills/ (tests and
  the tool excluded) → none.
- RC-b (Q5): scratch root with directories named `.wrapscanignore` and `.datescanignore`; old and HEAD wrapscan
  and datescan → exit 2, "cannot read …: Is a directory" (4 runs). 2 of 12 default callers sampled.
- RC-c (Q6): `ignored(case_sensitive=True, directories=True)` on six pairs → True, False, False, True, False,
  False as expected for a case-sensitive directory form.
- `git diff a8ad814a^ a8ad814a -- tools/test_allowmarker.py | grep -c '^+    def test_'` → 14 (matches "about 14").
- Reconcile appended beneath the verdict; act-1 text untouched (`git diff eb2e95b7` shows one removed line, the
  Status line, which was updated). No finding formed, withdrawn or re-graded at reconcile.
- Scanners over the brief after act 2: datescan clean; pathscan flagged three fixture names in my RC-c wording,
  reworded in prose, then clean; leakscan, spellscan, secretscan, linkscan clean.
- Sibling NOT folded in by me (the orchestrator folds it). Session log never opened. GA1 verdict located, not read.
- Scratch directory deleted (`rm -rf <scratch>`; `ls -d` → no such file).
- Tool calls refused by a hook or deny rule in act 1 or act 2: none.
- ACT 2 SAVED 2026-12-13 UTC.
