# Cold review — `conflictscan`'s tool-markup rule goes blocking (`160/1970`)

**Status: BRIEF ONLY — the review has NOT run.**
Briefed 2026-11-29 UTC by an Opus 5.5 subagent worker of headless work-run session ae8b85f3
(atelier-21) for the 2026-11-30 drain; Fable-gated.
**Board:** `docs/roadmap/160-doctrine-review-owed/1970-rule-4-cold-pass-queued-conflictscan-markup-blocks.md`

**Pass type:** code cold pass, per `docs/method/REVIEW.md` rule 4 (the queue pointer's own
words). `conflictscan` is a floor scanner every child runs on its pre-commit hook and in CI, so
turning a finding from advisory to blocking can red a child's next commit or CI run for a file it
may not touch: a gate whose exit code the whole estate reads, doctrine by function under rule 3.
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the pass.
A session that cannot run on it stops (rule 4).
**Size of this pass:** small: 39 lines added and 36 removed in a 934-line tool (two `blocks=False`
arguments dropped, a two-line render hint added, the selftest and the docstrings rewritten), 26/23
lines in its tests, 9/8 lines across three tests in `tools/test_floor.py`, 14/13 lines of README and
a 9-line changelog entry, in one commit. The one piece of evidence the flip rests on, the estate
probe, is not in the tree at all.

## Spawn provenance

- **Author of the work under review:** headless work-run session `a8aa51a3` (`atelier-50`, Opus
  5.5), 2026-11-29 UTC, per the queue pointer, which the review-drain session `3df9970b` started.
  It wrote the delta and queued this pass in the same commit. It does not take the pass.
- **Who wrote this brief:** an Opus 5.5 subagent worker of headless work-run session `ae8b85f3`
  (`atelier-21`), briefs only. Neither the worker nor its orchestrator wrote any part of the delta.
  **Off-tier for review, disclosed: the brief-writer forms no finding and writes no severity**,
  ran no review, used no Fable model, spawned no agent, and stops after writing.
- **Barred from running or orchestrating this pass:** `a8aa51a3` and everything it started or
  instructed (the author); `ae8b85f3` and all its workers, this brief-writer included (whoever
  writes a brief does not run it).
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its orchestrator
  `ae8b85f3`: the item numbers, the delta paths, the author's id, the landing commit to confirm,
  that the intent record's done-condition was an estate probe, and the house rules for writing a
  brief. It carried no framing of the delta. No author session contacted the brief-writer.
- **The orchestrator's exposure, disclosed:** before briefing the worker, `ae8b85f3` read this
  queue pointer whole (it carries the author's questions) and the authoring session's file under
  `docs/sessions/` (the author's account, which states the estate-probe result). It passed none of
  that on beyond the item numbers, delta paths and the fact that the done-condition was a probe.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes rule
  4's criterion. An off-tier orchestrator may hold the context partition and commit the records
  only if it forms no finding, writes no severity, and is disclosed in the claim, the pointer and
  the verdict, with its spawn prompt, barred-set choice and release message in the verdict's
  provenance (rule 4). Weigh that as part of V7.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch prompt; the queue pointer `160/1970` whole (it carries the author's own questions and test
  evidence, moved into the held sibling, not repeated here); the **first line only** of the intent
  record `320/780`; the delta read body-free through `coldsweep`; the tool's README usage lines,
  the `conflictscan` entry of `tools/floor.py`'s registry and the setting paragraph of
  `tools/estate.py`; `git show --stat` and `--numstat` of the landing commit with a subject-only
  format; this repo's `.conflictscanignore` by line count; whether the installed plugin copy still
  carries the advisory arguments (a count). **It also wrote the sibling brief
  `2026-11-29-2100-modelguard-runners-cold.md` (`160/1960`) just before this one**, from the same
  author's other delta. It did **not** open any file under `docs/sessions/`, any prior verdict, the
  intent record past its first line, or the delta commit's message body, and it did not run the
  estate probe. Its harness also loaded user-level and repo instruction files, which hold private
  context this brief does not carry. Everything evaluative it formed is in the held sibling.

## The acceptance test

Judge the change against what it claims (docstrings, comments, README section, changelog, tests)
and against the condition its own intent record names for the flip: the estate is clean, so that a
blocking rule reds no child for a file it may not touch. That condition is a claim about every
repo in the estate, not about this tree; the delta asserts it ("a read-only probe of every repo
under the estate root now reads zero", "31 repos") and the tree holds no artefact of the probe.
Re-derive it (re-run obligation, below) before you rely on it. "Every repo" is an absolute claim
(V1): one child the probe could not have seen, or one that reads non-zero now, is a finding. The
flip must also be complete: no path in the tool, `floor.py`, `floorfleet` or the README may still
describe or treat a tool-markup finding as advisory, and the four conflict-marker shapes must be
unchanged.

## What the work is

- **`a436df73`** — `tools: conflictscan's tool-markup rule blocks, the estate reads clean
  (320/780)` (2026-11-30 09:18 +1300, i.e. 2026-11-29 20:18 UTC, on `main`).

Delta paths:

- `tools/conflictscan.py`, `tools/test_conflictscan.py`, three tests of `tools/test_floor.py`
  (class `AdvisoryCountContract`: `test_floors_pattern_matches_conflictscans_real_output`,
  `test_the_board_fails_on_tool_markup`,
  `test_a_conflict_marker_and_markup_fail_the_floor_together`, and the `_markup_repo` helper's
  docstring), the `conflictscan.py` section of `tools/README.md`, and the `conflictscan` entry at
  the top of `CHANGELOG.md`.

The commit also edits the board index, adds this pass's queue pointer and edits the intent record;
all three are barred until act 2 (they carry the author's questions and account).

First confirm the tree holds the delta, then read the commit body-free:

```
git merge-base --is-ancestor a436df73 HEAD; echo $?
python3 tools/coldsweep.py --root . --commit a436df73 --path tools/conflictscan.py \
  --path tools/test_conflictscan.py --path tools/test_floor.py --path tools/README.md \
  --path CHANGELOG.md
```

Plain `git show` is barred: it prints the message body (the author's account) before the diff,
and reading is atomic (rule 1).

Then see what has landed on those paths since, and read anything new the same way, only as far as
it bears on this delta: `git log --oneline a436df73..HEAD -- tools/conflictscan.py
tools/test_conflictscan.py tools/test_floor.py tools/README.md CHANGELOG.md` (empty when this
brief was written, at `63bfebb1`). The commit before it on `main`, `40b4c06b`, is the same
author's `modelguard` delta (its own pass, `160/1960`), not this one.

**Machine-local surface no other review will catch.** The flip reaches a child only through its
pinned copy of the floor, and reaches this machine's own wired hooks only through the installed
plugin copy. When briefed, the installed plugin copy's `tools/conflictscan.py` still carried the
advisory arguments (`blocks=False`, 3 occurrences), so nothing on this machine outside a checkout
at or past `a436df73` blocked on tool markup yet. Re-check it yourself, read-only; report counts,
never a path under the home directory.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

- "A line of the write tool's own markup saved into a file now blocks the commit and CI, like the
  four conflict-marker shapes."
- "A read-only probe of every repo under the estate root now reads zero" unexempted findings,
  "31 repos", on 2026-11-29.
- "The `conflictscan advisory:` count line still prints, always 0", "so `floor.py`'s count read
  keeps a known zero (the board's own count line did the same when its grace ended)".
- The flip is the two `blocks=False` arguments removed from `_tool_markup_finding`; the
  shapes matched, the anchoring and the exemption routes are unchanged.
- Exit codes: `0` clean, `1` conflict-marker or tool-markup findings, `2` usage or config error;
  the advisory tier "is empty since tool-markup blocks".
- A human render now tells the reader a tool-markup line is the write tool's own markup, to delete
  it, or exempt a frozen record by a reasoned glob.
- On the floor board a tool-markup finding now fails `conflictscan` (`❌ … enforced`, exit 1) on
  the CI plane.
- "Adopter action. At your next atelier pin bump, run `python3 tools/conflictscan.py` once. A
  finding is either a live leak to delete or a frozen record to exempt by a reasoned glob in
  `.conflictscanignore`."

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and live
behaviour, including the estate-wide condition the flip rests on. The lenses organise it; they do
not bound it. Anything not named a non-goal is in scope, and a non-goal that fences off the risk
is a finding.

**Non-goals:** the four conflict-marker shapes and the tool-markup matching rules themselves
(`320/200`, `320/490`), except as this delta changes or claims something
about them; the advisory tier's machinery in `floor.py` as it serves `secretscan` and `licenscan`,
except where the flip changes what it reads for `conflictscan`.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else.
   Is a one-off probe on one machine the right gate for a flip every child inherits at its next pin
   bump, given that a child's working tree, its CI checkout and its hook's staged diff are three
   different inputs? Is a count line kept at a constant 0 an honest signal or a dead one?
2. **Correctness & quality.** Re-drive each claim above with a probe in a scratch repo: each of the
   tool-markup shapes, alone and beside a conflict marker, through the whole-tree, `--staged`, path
   and `--json` modes, and through `floor.py` on its `hook` and `ci` planes; with an allow-marker
   and with an ignore glob. Check the exit code, the counts and the render each time against the
   claim. Record each overclaim against the text that makes it, including any claim no test pins.
3. **Completeness / harvest.** Every surface that says tool markup is advisory, or describes the
   advisory tier as holding it (V3): the module docstring and comments, the README section and its
   neighbours, `floor.py`'s registry and comments, `floorfleet`, the floor's own docs, the
   templates a child copies, the changelog's earlier `320/490` entry. One home for the exit-code
   contract (V4). Find tests that would stay green on a broken flip by mutating a scratch copy (put
   one `blocks=False` back; drop the render hint) and checking which rows go red.
4. **Security & privacy**, mandatory. At design altitude: the probe walks every repo in the estate,
   private ones included, and the claim about it is published in a public repo; what may the
   record of it say (a count, never a name, a path or a finding's excerpt), and does the delta's
   own text keep to that. Does a blocking finding's human and JSON output print an excerpt of a
   private file's line into a CI log a child publishes? At code altitude, the likely vectors for a
   scanner over untrusted files: an unbounded line or file, a slow regex, a path or symlink that
   leads outside the root, an exception that exits `0`; check them against an open catalogue (OWASP
   ASVS V5 and V12, or equivalent), not memory. `/security-review` reads the session's pending
   diff, not this landed commit: aim it only by reproducing the diff in a scratch clone from a clean
   tree, or discharge it in one line with grounds and do the code-altitude read by hand. Never run
   it with this brief dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once on 2026-11-29 UTC at `63bfebb1`, from
`tools/` in its worktree, under `nice`, single-process, with Python 3.14.6; results below. Check
`uptime` first: other passes run on this machine (load average about 19–29 on 12 cores when these
ran).

```
cd tools && nice -n 10 python3 -m unittest test_conflictscan
```

Observed: `Ran 92 tests`, `OK`, about 26 s (the tests print scanner output; read the summary
line).

```
cd tools && nice -n 10 python3 conflictscan.py --selftest
```

Observed: `selftest OK — conflictscan`, exit 0.

```
cd tools && nice -n 10 python3 -m unittest -k markup -k conflictscans_real_output test_floor
```

Observed: `Ran 3 tests`, `OK`, about 15 s: exactly the three delta tests of
`AdvisoryCountContract`.

```
cd tools && nice -n 10 python3 -m unittest -k conflictscan -k markup -k count -k advisory test_floor
```

Observed: `Ran 37 tests`, `OK`, about 153 s: the wider set around the count seam.

**The full `test_floor`**, run once because load allowed:

```
cd tools && nice -n 10 python3 -m unittest test_floor
```

Observed: `Ran 294 tests in 652.099s`, `OK`, exit 0, 2026-11-29 21:10–21:21 UTC.

**The full suite** is the orchestrator's to run before this brief lands (`CONCURRENCY.md`
§ *Orchestrated queue runs*); a reviewer may re-run it single-process if load allows:
`cd tools && nice -n 10 python3 -m unittest discover -p 'test_*.py'`.
Observed for the orchestrator (`ae8b85f3`, this line's runner under `CONCURRENCY.md`), once,
niced, single-process, from `tools/` at HEAD `9932edb1` (this brief uncommitted), 2026-11-29
21:22–21:52 UTC (load average about 16–21 at start): `Ran 3737 tests in 1818.888s`, `OK`,
exit 0.

**The estate probe**, the flip's done-condition. Re-derive it read-only, with a scratch script in
your scratchpad that prints **counts only**, never a repo name, a path or a line's content:

1. Resolve the estate root the way `tools/estate.py` does (`ATELIER_ESTATE_ROOT`, else the git
   config `hooks.atelierEstateRoot`); never write its value down.
2. Find the git repos under it. Count them at the depth the author's account names (3) and again
   with no depth limit, and count separately: checkouts whose `.git` is a file (worktrees), repos
   inside other repos, and repos the fleet tooling lists as children but the walk did not find.
3. For each repo, run **your worktree's** `python3 tools/conflictscan.py --root <repo> --json`
   (the whole-tree, CI shape; it reads the repo's own `.conflictscanignore` and allow-markers),
   with a timeout, and tally: exit codes (0, 1, 2, timeout); repos with one or more `tool-markup`
   findings and the total; repos with conflict-marker findings (already blocking, counted apart).
4. Also tally, by count, repos where a working-tree finding sits in a file git does not track, and
   repos whose own `.conflictscanignore` exempts tool markup by glob, since either changes what CI
   and the hook would see.

Write to no repo, run no repo's own hook or copy of the tool, and print nothing that names one. The
brief-writer did not run this.

## House rules for this run

- **Live systems:** read-only reads only. Never write to a child repo, the installed plugin copy
  or the user config dir; every probe that writes runs in a scratch repo in your scratchpad. A
  check that needs a live write is marked NOT RUN, with why. No push beyond the orchestrator's own
  landing of the records, no write to GitHub, and no CI run triggered anywhere.
- **Never print a secret** or any personal data. A child's finding is reported by count and kind
  only, never its excerpt, file or repo.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file and
  your review log. Other sessions and passes are live on this machine: touch nothing outside your
  worktree and scratchpad. Child repos are read-only and reported by count only, never by name or
  path.
- One heavy process at a time, foreground. Never run an installed tool by bare name from `PATH`:
  use `python3 tools/<x>.py` from your worktree.
- This pass is pending while you run it: anything you write to a pointer or a commit subject before
  act 2 names the held sibling by count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at about 100 columns; NZ English. This repo
  is PUBLIC: quote no secret, email address, home path, private repo name or estate fact beyond a
  count.
- Your own verdict text must not put the write tool's markup at the start of a line: this scanner
  now blocks it. Quote a tag inline, or with the scanner's allow-marker and a reason.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it, and says whether it
  is *reproduced* (an issue) or a *risk* (`REVIEW.md` § *When a finding is fixed before use*).

**Reviewer's start-up reading:** skip the session-log step of the repo's read order, whatever your
spawn prompt says; the log is on rule 2's barred list. If you met any of it anyway, disclose what.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material is held outside the repo under the rule-1 split and released only after the reviewer's act-1 findings are committed -->

Rule 2 bars until act 2: the session log `docs/sessions/` (the authoring session's file is
`docs/sessions/2026-11-29-1930-headless-work-run-four-tool-items.md`; it states the estate-probe
result), the retired done ledger and session index rule 2 also names (absent from the tree when
briefed; `coldsweep` leaves them out regardless), every prior verdict in `docs/reviews/`, every
item under `docs/roadmap/160-doctrine-review-owed/` beyond its title (the queue pointer carries
the author's questions and test evidence), the delta commit's message body, and beyond its first
line:

- `docs/roadmap/320-child-filed-findings-via-pointing-up/780-the-tool-markup-advisory-goes-blocking-once-the-estate-is-clean.md`
  (the intent record; the delta edits it, and its done note is the author's account of the probe)

The board index, `docs/ROADMAP.md`, lists items by title; read no further in it than a title.

**This brief's held sibling is not in the tree.** Whoever orchestrates the pass holds it outside
the repo and every worktree and releases it to you only after your act 1 is committed; by count it
holds 3 questions and 1 fact from the author, and 7 notes the brief-writer formed.
Never look for it in git history, other checkouts, scratchpads or temporary directories. Run by
hand with no orchestrator, you open it yourself, as a deliberate second act, after act 1 is
committed, and disclose when.

The delta's own docstrings, comments, tests, README section and changelog entry carry the
author's account of why; they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/780-the-tool-markup-advisory-goes-blocking-once-the-estate-is-clean.md \
  --also-exclude docs/ROADMAP.md \
  "tool-markup|tool markup|TOOL_MARKUP|blocks=False|advisory_count|conflictscan advisory"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Act 1.** Reproduce the floor first; work the lenses, your own assumptions and the re-run list.
Append your verdict below a `---` divider in THIS file: provenance repeated (how you were spawned,
your tier and the model you find yourself running as, any orchestrator with its spawn prompt, what
you read, the UTC day, the HEAD you pinned), per-lens answers, V1–V7 each answered or discharged
with grounds, each load-bearing assumption damaged or confirmed with its probe, a per-commit ledger
(read body-free yes/no, findings by id), findings with stable IDs (prefix `TK`: `TK1`, `TK2`, …),
severities (MAJOR / MODERATE / minor / note) and the *reproduced* / *risk* label, an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts and the MAJOR count first, a re-run ledger (the estate
probe's counts among it), a live-behaviour ledger (each NOT RUN with its grounds), the method record
`REVIEW.md` § *The lifecycle* requires, and a follow-up checklist. Then STOP: act 1 is committed,
unrevised, **before** the sibling is opened. Edit no other file.

**Act 2.** Open the sibling and the barred records; screen the delta commit's body. Append
`### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions and the
author's account, any finding formed at reconcile marked as such with a `TK` id after your last,
and the overall line restated, MAJOR count first. Never revise act-1 text. Then the sibling is
folded in below the reconcile.

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept beneath it. Under
the overall verdict, say plainly in two lines: whether any child would red on its next pin bump
because of this flip, by count, and whether the estate probe as re-derived supports the claim that
every repo read zero.
