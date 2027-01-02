# Cold pass at "high" effort — the whole of `publishscan`, and the ignore loader it shares through `allowmarker` (`160/2260`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2260-full-rerun-at-high-publishscan.md`
**Status:** QUEUED, 2027-01-02 UTC — briefed, not started; waiting on the principal's approval of
the review tier. No pass, no review-tier model and no cold read has been started.

Briefed 2027-01-02 UTC by a headless Opus 5.6 brief-writer (transcript `d0c8b617`, messaging name
`atelier-37`), started by a fleet health sweep, writing this brief only. It runs only in a drain
the principal orders.

Started by: c569bb71-4321-4a72-949f-63b12b8cb34e

**Pass type:** code and design cold pass, per `docs/method/REVIEW.md` rule 4. The subject is the
gate on what a repo may publish and the one reader of every scanner's exemption file. Both are
doctrine by function (rule 3), so every finding is the principal's to decide.
**Whole subject, not a delta.** Everything in the files and line ranges named below is in scope,
whoever wrote it and whenever it landed. The principal ordered this pass on 2026-12-20, so whether
it is owed is not a question for it.
**Tier:** Fable, the newest version there is, checked at selection by whoever takes the pass. A
session that cannot run on it stops (rule 4).
**Effort:** `high`, named before the reviewer is spawned and read back from the reviewer's own
transcript before its verdict is accepted (§ *The reviewer's effort*).
**Approval:** owed to the principal before the pass runs; this brief does not supply it.
**Finding prefix:** `PJ` (`PJ1`, `PJ2`, …; no use under `docs/`, `tools/` or `CHANGELOG.md` when
this brief was written). Confirm it is still free and say so in the verdict.
**Two earlier passes here both used the prefix `PF`.** Always write the item number with one:
`160/740 PF1` and `160/1850 PF1` are different findings.
**Size of this pass:** one reader, one undivided read: 877 lines of `publishscan.py` and 1,058 of
its tests; about 210 lines of `allowmarker.py` and 330 of its tests; the pages and callers below.

## The reviewer's effort

This pass exists to read the subject at a known effort, so a verdict whose effort was not read
back is not accepted.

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

- **Authors of the work under review:** many sessions, from 2026-07-29 to 2026-12-28. Named in the
  records the brief-writer read: `f8dd3843` (the fold), `b961d970` (the 2026-12-20 repairs) and
  `79165f65` (the 2026-12-27 repairs), with the workers each started. Earlier authors are in the
  session log without ids. That list was gathered from the records, not proved complete.
- **Who wrote this brief:** brief-writer `d0c8b617` (Opus 5.6). It wrote no part of the subject.
  **Off-tier for review, disclosed: it forms no finding and writes no severity**, ran no review,
  used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** every session named above and everything it
  started or instructed; any other session that wrote or instructed a commit on the subject's
  paths; `d0c8b617`; and `c569bb71-4321-4a72-949f-63b12b8cb34e`, which started it, with every
  brief-writer that sweep started. Whoever takes the pass checks its own id against this rule and
  says so in the claim.
- **Who reviews:** one fresh Fable session or subagent started for this pass alone, by a session
  that passes rule 4's criterion, and that has not reviewed this subject before. An off-tier
  orchestrator may hold the context partition and commit the records only if it forms no finding,
  writes no severity, and is disclosed in the claim, the pointer and the verdict, with its spawn
  prompt, barred-set choice and release message in the verdict's provenance (path placeholders in
  this public repo).
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its launch prompt:
  the item, its words, the method, the landing steps, where the held sibling goes, and a note from
  the orchestrator (that the principal ordered the pass; that `160/740`'s re-check joins it, naming
  its `PF1`; that the two `PF` sets are kept apart; that the effort is named), with rules on how the
  brief addresses the reviewer. No author session contacted it.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account and verdict material met before
  writing): the items `160/2260`, `160/1850`, `160/740` and `320/1290` whole; **the findings of both
  earlier passes in full**, with the brief half of `160/1850`'s; commit subjects on the subject's
  paths; one queued brief and its held sibling, for house form. It read the subject whole and ran
  probes of its own in scratch repos. Its harness also loaded user-level instruction files holding
  private context this brief does not carry. The claims and assumptions below were written after
  that reading and may overlap it; weigh them as possibly framed. What its probes returned, and
  every question it formed, is in the held sibling.

## The subject, pinned

**Pinned at `479e136b`** (`main`, 2027-01-02). Confirm your tree holds it and that the subject has
not moved since:

```
git merge-base --is-ancestor 479e136b HEAD; echo "exit=$?"
git log --oneline 479e136b..HEAD -- tools/publishscan.py tools/test_publishscan.py \
  tools/allowmarker.py tools/test_allowmarker.py tools/report.py
```

The second line printed nothing when this brief was written. If it prints commits, whoever takes
the pass moves the pin to its own starting `HEAD` in its claim and lists them there, so that one
fixed commit is judged and the verdict names it. To read any landing commit, use
`python3 tools/coldsweep.py --root . --commit <sha>`, which prints its subject, stat and diff. Plain
`git show <commit>`, and `git log` with bodies, are barred until act 2: they print the author's
account before the diff (rule 1).

**The subject (read whole, judged):**

| What | Where |
|---|---|
| `publishscan` | `tools/publishscan.py` and `tools/test_publishscan.py`, every line: the never-publish list, the matcher, the three planes (tracked, `--staged`, `--history`), the output, the selftest |
| The shared ignore loader | `tools/allowmarker.py` lines 413–623 (`IgnoreFileError` to `ignored`) and the module docstring's words on it (lines 1–70) |
| The loader's tests | `tools/test_allowmarker.py` lines 228–525 |
| What they say of themselves | `tools/README.md` § *`publishscan.py`* and its honest-limits paragraph on `publishscan`, and the **Ignore files** paragraphs of § *`allowmarker.py`* |

**Every caller of the loader is in scope for how it calls it:** `load_ignore_globs`, `ignored`,
`read_reasoned_lines`, `read_reasoned_parts` and `reasoned_parts_from_text`, across `tools/`. Find
them yourself; what each scanner then looks for is not this pass's.

**Read for the contract, not judged as the subject:** `tools/report.py` (the exit contract, what it
strips); `publishscan`'s entry in `tools/floor.py` and how the hook and CI planes run it
(`.githooks/pre-commit`, `.github/workflows/`); `docs/method/AUTONOMY.md`'s pre-flip gate bullets;
`docs/method/TOOLBOX.md` § *The command allowlist is part of this*;
`docs/build/REPO-STANDARD.md` § *The standard file set*; `docs/method/GUARDS.md` on reasoned
exemptions and the evidence window; `tools/flipcheck.py`'s docstring. A disagreement between one of
these and the subject is a finding, whichever side is wrong.

## Why it earns a review

The principal ordered it: the last pass here ran its reviewer at a lower effort than this one
names. What rests on the subject, and how it fails in silence:

- **`publishscan`** is the last mechanical check between a private file's path and a public repo,
  on every commit, in CI, and by hand before a private repo is made public. Its worst failure is a
  green line over a path that must not be published: a push cannot be taken back, and nobody looks
  behind a tick.
- **The ignore loader** decides what every path-exempting scanner does not read. Its worst failure
  is an exemption wider than the one written, in a scanner nobody was looking at, including the two
  that look for secrets and personal data.

Normal use meets well-formed files, ordinary names and healthy clones, so it shows neither.

## The claims the work makes

Extracted from the code, tests and README, not evaluated. They are the authors' claims to test, not
settled scope. Name your own load-bearing assumptions first (lens 1).

**The matcher and the list**
- Every pattern matches at any depth, with case folded; two globs match the basename alone.
- Each entry states its provenance, is reachable by its own fixture, and what was left out is
  listed once with its reason. It is a denylist, and a novel shape passes.
- Stripping the controls from a path never makes a match the raw name missed.

**The planes**
- The tracked plane judges everything git tracks. The staged plane judges what this commit adds or
  renames in. Both read raw names, so no quoting hides one.
- `--root` inside the repo is rebased to the top and says so. A path argument is accepted and
  ignored.
- A tree that is not a git repository is a complete scan of nothing, exit 0, on those two planes;
  every other git failure is exit 2.
- `--history` judges every path added in any commit reachable from a branch, tag or
  remote-tracking ref, under both names of a rename and in a merge, and names the oldest commit
  that added it. It reads the clone, not the host, and says so.
- Local state that rewrites what the walk sees is switched off. A shallow clone, a non-repository
  and a git that broke halfway are each exit 2.
- Memory grows with the findings, never with the history.

**The hatch**
- Only a reasoned glob in the root `.publishscanignore` exempts a path, its reason is on its own
  line, and it sits where a reviewer reads it.
- What the hatch hid is counted, listed and never reported as clean.

**The loader**
- Every difference between scanners is a parameter that defaults to the older reading.
- No glob is accepted without a stated reason, in either form. An unreasoned one is exit 2.
- The strict reading never exempts a path other than the one written.
- `ignored` is `fnmatch`, not gitignore, and the README says each way the two differ.

**What a run prints**
- Nothing a repo supplies, by name, glob or git error, can repaint a terminal or a log.
- The remedy text is safe to paste and does what it says.
- Exit 0 means clean or `--warn`; the `--json` document says the same as the text.

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it.

- **A1.** The set of paths each plane reads is the set its question names. For each plane, find a
  state of the repo, the index, the clone, git's own configuration or the environment in which they
  differ.
- **A2.** Each exit 0 is a scan that happened. Enumerate every route to it, and try to reach one
  with a never-publish path present and unreported.
- **A3.** The never-publish list holds the shapes its own purpose calls for. Judge it against the
  question in the docstring (*what helps an attacker*), not only against the survey it came from,
  and judge it both ways: what it misses, and what it wrongly refuses
  (`REVIEW.md`, *A narrowing is judged both ways it can be wrong*).
- **A4.** Text that looks like a listed name to a person is treated as one by the matcher.
- **A5.** An exemption that counts is one a reviewer could have read.
- **A6.** "A stated reason" is a test the loader makes, not only a place it looks.
- **A7.** Each scanner that uses the default reading is as safe with it as `publishscan` is with the
  strict one. Six switches separate them: for each, is the looser side right for that scanner?
- **A8.** Every caller turns each way the loader can fail into exit 2 and a line, never into a
  clean run or a traceback.
- **A9.** The tests would notice. Break one thing at a time in a scratch copy and record which go
  red.
- **A10.** A reader of the docstring, the README and the gate bullet in `AUTONOMY.md` knows what a
  green `--history` run does not cover. Compare the three.
- **A11.** A path-only denylist with an ignore file is the right shape for this gate, and a second
  plane bolted to the same file is the right home for the pre-flip question.

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and
behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in
scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** the allow-marker grammar, the vouched-value reader, the `review-by` readers and the
census in `allowmarker.py`, beyond what they take from the loader or `ignored`; what any other
scanner looks for; `flipcheck`'s own reads; the wording of the pre-flip gate's other bullets; any
child repo's own ignore file.

## The four lenses

1. **Approach & assumptions.** Is *the path, never the contents* the right unit, and is a tick from
   it read as more than it is? Is one loader with four strictness switches, and a matcher with two,
   the right shape, when one caller sets them all? Is the pre-flip question answered in the right
   place, or split across tools so that no one run answers it?
2. **Correctness & quality.** Drive the tool; do not reason about it. Build synthetic repos under
   your scratchpad and run all three planes over each state A1 and A2 lead you to, in text and in
   `--json`. Generate ignore files and paths, and compare what the loader accepts, what `ignored`
   matches and what the words promise, for the strict and the default reading. Then mutate (A9).
3. **Completeness / harvest.** The list against real tools' machine-local files as they are today,
   other coding agents' included. Every caller of the loader and what it passes (V3). One home for
   each rule (V4); docstrings, README, registry entry and doctrine pages agree (V5). Every flag,
   exit code and `--json` key is documented and tested.
4. **Security & privacy**, mandatory. Treat the repo as written by someone who wants a path to pass:
   names, globs, git configuration, refs, attributes, links, nested repos, the environment a hook
   inherits. Then the other way: what the tool's own output or this public repo's text discloses.
   Check the likely vectors against open catalogues (OWASP Top 10 and ASVS; CWE-150, CWE-178,
   CWE-176, CWE-59, CWE-78, CWE-426), not from memory. Confirm the subject names no private repo,
   host, client, person or estate fact (`docs/PERSONAL-DATA.md`). `/security-review` reads a pending
   diff and this pass has none: aim it at the Python files by adding them to an empty scratch repo,
   or discharge it in one line with grounds. Never run it with this brief or its sibling dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## The fix to confirm: `160/740` `PF1`

`160/740`'s owed re-check joins this pass. It is **act 2 work**: a prior verdict may not be opened
before act 1 is committed. In act 1, judge `--history` and every text about it as you judge the rest.

In act 2, open `docs/reviews/2026-10-16-1551-pre-flip-gate-history-cold.md`, find `PF1`, and say
whether it is **fixed as counselled, fixed another way, partly fixed or not fixed**, with the
evidence. The fix is `848ab382`. Say separately whether what the finding was about is now safe to
rely on. Break the fix in a scratch copy and see its test fail. The same item also names repairs of
`PF2`, `PF3`, `PF6`, `PF7`, `PF8`, `PF12`, `PF13` and `PF14` (`42fb4a33`): confirm those the same
way, so the item holds one answer. Write each as `160/740 PFn`.

Then `160/1850`'s repairs, `PF1`, `PF2`, `PF3`, `PF5` and `PF6` (`09587489`), in <!-- leakscan:allow:nz-phone: a commit id, not a phone number -->
`docs/reviews/2026-11-29-1954-publishscan-loader-fold-cold.md`, each written as `160/1850 PFn`.

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once on 2027-01-02 UTC at `479e136b`, from the
worktree root, with Python 3.14.6 on `PATH` and git 2.50.1; its results are in the held sibling.
Read exit codes explicitly. Check `uptime` first and run one suite at a time, in the foreground,
with a long timeout.

```
(cd tools && nice -n 10 python3 -m unittest test_publishscan); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_allowmarker); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_ignore_deferments); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_report); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_mixed_root); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_precommit); echo "exit=$?"
python3 tools/publishscan.py --selftest; echo "exit=$?"
/usr/bin/python3 tools/publishscan.py --selftest; echo "exit=$?"
python3 tools/publishscan.py --root .; echo "exit=$?"
python3 tools/publishscan.py --root . --staged; echo "exit=$?"
python3 tools/publishscan.py --root . --history; echo "exit=$?"
python3 tools/checklist.py --root . \
  --brief docs/reviews/2027-01-02-0447-full-rerun-publishscan-and-its-ignore-loader-cold.md \
  --commit 848ab382 --commit 42fb4a33 --commit 09587489; echo "exit=$?"  # leakscan:allow:nz-phone: a commit id, not a phone number
```

The last line is the reviewer's checklist: work through what it prints. Its three commits are the
fixes to confirm; the subject itself is not a landing. The whole `tools/` suite was not run by the
brief-writer; CI runs it at the landing commit.

Every "measured", "found" and "survey" in the code's comments, and every memory figure in the tests,
is a recorded proof in scope (V2). Re-drive each that can be, and list those that cannot with the
reason.

**Live reads, all read-only:** `git ls-remote` on this repo's own `origin`, if A10 or the `PF1`
check needs the host's refs; public documentation of what a host keeps and what other tools write.
Child repos are read-only and reported by count alone.

**NOT RUN, and not to be run:** any push, tag, ref or visibility change on a real remote; `gh` calls
that write; a planted file in any real repo; an edit to a live hook or to user-level settings. Say
in the verdict what each would have shown.

## House rules for this run

- **Live systems:** read-only. A check that needs a write is marked NOT RUN, with why.
- **Never print a secret.** Fixtures are synthetic, live under your scratchpad, and are deleted when
  you finish. Print a control or look-alike character escaped (`ascii()`), never raw.
- Your review worktree is read-only to you except for THIS file. Other sessions are live on this
  machine: touch nothing outside your worktree and scratchpad, and stop only processes you
  started, by the process id you recorded, never by name.
- A linked worktree shares its configuration, refs and hooks with the primary checkout. Probe git
  configuration, replace refs and grafts in scratch repos only, never in the worktree.
- Run the worktree's own copies (`python3 tools/<x>.py`), never an installed tool by bare name.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo is
  PUBLIC: quote no secret, email address, home path, private repo name or estate fact.
- Rule 3: the findings are the principal's to decide; nothing is applied by the pass.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it, and says whether
  the failure was shown happening or is reasoned.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order; the log is on
rule 2's barred list. Skip the hand-up pull request step too.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's act-1 findings are committed -->

Barred until act 1 is committed: `docs/sessions/`; every other file in `docs/reviews/`; every item
under `docs/roadmap/` beyond its title; `docs/method/census/`, whose pages list defects others
found in these files; `CHANGELOG.md`, whose entries carry the authors' account of each change; and
every commit's message body.

The subject's own comments and tests cite earlier findings by id (`PL7`, `PA3`, `160/740 PF2`) and
say why the code is as it is. That is the subject, and reading it is never barred. Treat each as a
claim, and do not follow the id to its verdict before act 2.

The held sibling, `2027-01-02-0447-full-rerun-publishscan-and-its-ignore-loader-cold.deferred.md`,
is kept outside the tree and released to you once act 1 is committed. Do not look for it.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root "<your worktree>" \
  --also-exclude docs/roadmap \
  --also-exclude docs/reviews \
  --also-exclude docs/method/census \
  --also-exclude docs/sessions \
  --also-exclude CHANGELOG.md \
  "<pattern>"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the pin and the empty since-line, reproduce the re-run lines, and print the checklist.
2. **Act 1.** Name your own assumptions; then `publishscan`, the loader, its callers, the pages; then
   the four lenses, A1–A11 and V1–V7. Write each part down before the next is opened. Findings are
   numbered `PJ1`…, each with its evidence and a counselled fix, below a `---` divider in this file,
   with a provisional verdict. The orchestrator commits them unrevised. That commit is the point
   after which barred material may be read.
3. **Act 2.** Confirm the fixes above. Say which findings of the two earlier passes still stand in
   the code at the pin, and which of yours they already held; `160/470` and `160/1220` point at two
   older passes on the same file. Say also whether `160/1850`'s verdict would have been different at
   this effort: what it missed, or that it missed nothing you could find. Then the released sibling:
   say for each seeded question whether act 1 already answers it, and add any finding it surfaces
   as formed at reconcile.
4. **The effort is read back** (§ *The reviewer's effort*) before the verdict is accepted.
5. Close with **Sound**, **Sound with findings** or **Not ready to use** (`REVIEW.md` § *The
   lifecycle* step 3), one verdict for the whole subject with one line each for `publishscan`'s
   floor planes, `--history` and the loader, naming each finding's class (issue, or which kind of
   risk) as § *When a finding is fixed before use* asks. Record your method beside the findings:
   what you examined, in what order, for which check, each with its exact command or file and line
   and its result, and what you left out and why.
6. The sibling is folded in below the verdict, verbatim, and the held copy deleted once the fold is
   checked.
