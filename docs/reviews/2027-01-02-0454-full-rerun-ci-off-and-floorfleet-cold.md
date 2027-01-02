# Cold pass at "high" effort — the `ci-off` declaration and how `floorfleet` reads it, as they stand (`160/2270`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2270-full-rerun-at-high-floorfleet-ruled-off.md`
**Status:** QUEUED, 2027-01-02 UTC — briefed, not started; waiting on the principal's approval of
the review tier. No pass, no review-tier model and no cold read has been started.

Briefed 2027-01-02 UTC by a headless Opus 5.6 brief-writer (transcript `ce37e210`, messaging name
`atelier-78`), started by a fleet health sweep, writing this brief only. It runs only in a drain
the principal orders.

Started by: c569bb71-4321-4a72-949f-63b12b8cb34e

**Pass type:** code and doctrine cold pass, per `docs/method/REVIEW.md` rule 4. The subject is an
exemption: a declaration a child repo writes takes its row out of the estate conformance job's
red. A gate's exemption is doctrine by function (rule 3), so every finding is the principal's to
decide.
**Whole subject, not a delta.** The declaration and everything in `floorfleet` that a declared row
passes through are in scope as they stand, whoever wrote them and whenever they landed. The
principal ordered this pass on 2026-12-20, so whether it is owed is not a question for it.
**Tier:** Fable, the newest version there is, checked at selection by whoever takes the pass. A
session that cannot run on it stops (rule 4).
**Effort:** `high`, named before the reviewer is spawned and read back from the reviewer's own
transcript before its verdict is accepted (§ *The reviewer's effort*).
**Approval:** owed to the principal before the pass runs; this brief does not supply it.
**Finding prefix:** `RD` (`RD1`, `RD2`, …; no use under `docs/reviews/`, `docs/roadmap/`, `tools/`
or `CHANGELOG.md` when this brief was written). Confirm it is still free and say so in the verdict.
**Size of this pass:** medium. `tools/floorfleet.py` is 2,558 lines and its test file 2,367. The
declaration's own code and tests are about 600 of those, and the rest is read for what it feeds
into a declared row. One undivided read.

## The reviewer's effort

This pass exists to read the subject at a known effort, so a verdict whose effort was not read
back is not accepted.

1. **Before the spawn**, the orchestrator sets the effort to `high` for the reviewer itself. A
   subagent on another model does not reliably take its parent session's setting. Say in the claim
   how it was set.
2. **After act 1 is saved, and again before the fold**, the orchestrator reads the effort each
   step recorded in the reviewer's own transcript
   (`<Claude config dir>/projects/<folder>/<session>/subagents/agent-<id>.jsonl`), which prints no
   message text:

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

   The brief-writer ran it on a past review-tier subagent's transcript (Claude Code 2.1.358): it
   printed the model and `high`. Every row must name the review-tier model and `high`. The output
   goes into the verdict's provenance as it stands.
3. **Any row at another effort, or with none recorded:** the verdict is not accepted. Stop, leave
   the records as they are, and put it to the principal on the item. Never relabel it.

## Spawn provenance

- **Authors of the work under review:** queue run `3649656e` and the worker it started built the
  declaration (`7e7b2ef6`, 2026-12-05 UTC). Queue run `79165f65` and its workers changed it
  (`cedf8904`, 2026-12-27 UTC), and landed other changes to `floorfleet.py` in the same run. The
  run-state reader and row model it rests on are older, by sessions this brief does not trace.
- **Who wrote this brief:** brief-writer `ce37e210` (Opus 5.6). It wrote no part of the subject.
  **Off-tier for review, disclosed: it forms no finding and writes no severity**, ran no review,
  used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** `3649656e` and `79165f65`, with everything
  each started or instructed; any other session that wrote or instructed a commit on the subject's
  paths; whatever session filed the `320/1010` hand-up; `ce37e210`; and
  `c569bb71-4321-4a72-949f-63b12b8cb34e`, which started it, with every brief-writer that sweep
  started. Whoever takes the pass checks its own id against this rule and says so in the claim.
- **Who reviews:** one fresh Fable session or subagent started for this pass alone, by a session
  that passes rule 4's criterion, and that has not reviewed this subject before. An off-tier
  orchestrator may hold the context partition and commit the records only if it forms no finding,
  writes no severity, and is disclosed in the claim, the pointer and the verdict, with its spawn
  prompt, barred-set choice and release message in the verdict's provenance (path placeholders in
  this public repo).
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its launch prompt:
  the item, its words, the method, the landing steps, where the held sibling goes, and a note from
  the orchestrator (that the principal ordered the pass; that several of the last pass's findings
  were repaired on 2026-12-27, so the code is briefed as it stands now; that the effort is named),
  with rules on how the brief addresses the reviewer. No author session contacted it.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): the items
  `160/2270`, `160/2050` and `320/1010` whole; the last pass's brief, verdict, reconcile and folded
  sibling; the body of `cedf8904`; part of one session file; the queued brief, pointer and held
  sibling for `160/2250`, for house form. Its harness also loaded user-level instruction files
  holding private context this brief does not carry. It drove some of the code offline to check
  what this brief says. The claims and lens prompts below were written after all that and may
  overlap it; weigh them as possibly framed. Everything evaluative it formed is in the held
  sibling.

## The subject, pinned

**Pinned at `479e136b`** (`main`, 2027-01-02). Confirm your tree holds it and that the subject has
not moved since:

```
git merge-base --is-ancestor 479e136b HEAD; echo "exit=$?"
git log --oneline 479e136b..HEAD -- tools/floorfleet.py tools/test_floorfleet.py tools/floor.py \
  tools/README.md docs/method/GUARDS.md docs/build/templates/CONTRIBUTING.md skills/fleet/sweep.md
```

The second line printed nothing when this brief was written. If it prints commits, whoever takes
the pass moves the pin to its own starting `HEAD` in its claim and lists them there, so that one
fixed commit is judged and the verdict names it.

**The subject (read whole, judged):**

| What | Where |
|---|---|
| The declaration: its parser, its row fields, its verdict | `tools/floorfleet.py`: `CI_OFF_*`, `_real_date`, `_ci_off`, `_today`, `_days_over`, `_read_declarations`, `ChildFloor` (`ok`, `green`, `red_states`, `ruled_off`, `holds`) |
| The reads that produce the states it can cover | the same file: `classify`, `_read_local`, `_slug`, `_gh_run`, `_read_remote_slug_result`, `_read_remote`, `_gh_json`, `classify_run`, `read_run`, `_floor_unread`, `evaluate` |
| What the board, `--json` and the exit code say of it | the same file: `_cut`, `_ci_off_line`, `render`, `_selftest`, `build_parser`, `main` |
| Its manual and every text that describes it | the module docstring (RUN STATES, RULED OFF, Exit codes, WHAT THIS CANNOT SEE); `tools/README.md` § *`ci-off`*; `tools/floor.py`'s docstring where it names the key; the `ci-off` passage in `docs/build/templates/CONTRIBUTING.md`; the `ci-off` and *does not call the floor* rows in `docs/method/GUARDS.md`; `skills/fleet/sweep.md`, *What healthy means here* item 2 and its survey step |
| Its tests | `tools/test_floorfleet.py`: `RuledOffTest`, `RunStatusTest`, `GhReadTest`, `ControlCharacterTest` |

**Read for the contract, not judged as the subject:** the rest of `tools/floorfleet.py`;
`floor.strip_controls` and `floor.ISO_DATE_RE` in `tools/floor.py`; `GUARDS.md` § *Ruled
2026-11-09: a repo may lower a check's response, declared and expiring*;
`docs/method/CONVENTIONS.md` on dates; GitHub's own documentation for the Actions permissions,
workflows, runs and contents endpoints. A disagreement between one of these and the subject is a
finding, whichever side is wrong.

**The intent it was built against** is the hand-up in `320/1010`. Its top part is open to you; the
rest is the author's account and is barred until act 2. This prints only the open part:

```
sed '/✅ \*\*Done/,$d' docs/roadmap/320-child-filed-findings-via-pointing-up/1010-hand-up-conformance-job-cannot-record-a-ruled-actions-off.md
```

If you want the two landings as diffs, read them body-free. Plain `git show` is barred: it prints
the author's account before the diff, and reading is atomic (rule 1).

```
python3 tools/coldsweep.py --root . --also-exclude CHANGELOG.md --commit 7e7b2ef6
python3 tools/coldsweep.py --root . --also-exclude CHANGELOG.md --commit cedf8904
```

**Runs beside.** `160/2250` is a briefed, unrun pass over `ccfleet` and the subject skills, which
include `skills/fleet/sweep.md`. It leaves `floorfleet` to this pass. Judge here only what that
file says about a ruled-off repo.

## Why it earns a review

The principal ordered it. What rests on the subject is the estate conformance job's red, the one
signal that a repo's floor is not running. Its worst failure is a repo whose CI has stopped, by
accident or through a wrongly accepted declaration, shown as ruled off. That gives a calm ⏸️ row
and exit 0, which looks like success until a review date the child itself chose. The opposite
failure also counts: a repo that is off by ruling and cannot be read as ruled off keeps the job
red every day and hides every real red behind it.

## The claims the work makes

Extracted from the code and the texts, not evaluated. They are the authors' claims to test, not
settled scope. Name your own load-bearing assumptions first (lens 1).

- A child declares `"ci-off": {why, ruled, review-by, covers}` in its own `.atelier-floor.json`.
  It is read through the same plane as the rest of its row, and no workflow is needed to read it.
- A valid, in-date declaration naming every red state the row reads shows `⏸️ ruled-off` with both
  dates, never ✅, is listed under *DECLARED RULED OFF*, and does not red `--check`, with or without
  `--status`. `--json` carries the same verdict as the exit code.
- The board says this is the child's own word and that no ruling was checked.
- It fails closed: no declaration, an unknown key, no `why`, an unreal date, a `ruled` after the
  UTC date, a `review-by` before `ruled`, an empty `covers` or a passed `review-by` leaves the row
  exactly as red as it was.
- `covers` takes only `absent`, `actions-off`, `no-runs` and `unregistered`, and each of those
  means CI is not running the floor. `failing`, `behind`, `no-result`, `running`, `unknown` and
  `vendored` can never be covered.
- A run listing or a `floor.yml` that could not be read is `unknown`, never `no-runs` or `absent`,
  so a failed read cannot be excused.
- Without the Administration permission a repo-level Actions switch reads as `no-runs`.
- The parent can never be ruled off its own board.
- A declaration that has stopped counting is never quiet, and its mark agrees with the exit status.
- `floor.py` ignores the key. `floorfleet.py --child .` is how a child checks a declaration as it
  is written.
- Child-written text cannot repaint the board or run on without limit.
- With no declaration anywhere, no exit code differs from what it was before the key existed.

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it.

- **A1.** Every path by which a row comes to read one of the four coverable states means that CI
  is not running the floor. Work from what GitHub returns, through `read_run`, `classify_run`,
  `classify` and `evaluate`, and not only from the state names.
- **A2.** A read that failed, or that returned less than the whole answer, never arrives as a
  coverable state, on any plane.
- **A3.** A repo that really is off by ruling, in each of the hand-up's two cases, reads exactly
  the states the docs tell it to name, and so reads ruled off.
- **A4.** The four outputs (row text, summary, `--json`, exit code) give one verdict for every
  combination of conformance state, run state, declaration state, plane and `--status`.
- **A5.** A file the child writes is a sound carrier for a ruling only the principal can make, and
  what the board prints claims no more than the tool knows.
- **A6.** "Dated" bounds the exemption.
- **A7.** A row that is not red stays visible enough that the exemption is looked at again before
  its date, by whoever reads the scheduled job or the fleet sweep.
- **A8.** The tests red when the exemption is widened, when it is narrowed, and when it is undone
  somewhere other than where its form stands.
- **A9.** Every text that describes the key says the same thing, and says what the code does now.

## Scope

The widest the work admits: whether a child-written exemption is the right answer to the hand-up
at all, the design of the key, the code, the tests, the docs and template text, and its behaviour
on a real estate run. The lenses organise it; they do not bound it. Anything not named a non-goal
is in scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** `floorfleet`'s discovery, hook and commit-message columns, the parent-boundary row,
the advisory, disabled, scope, flags and deferment lines, and the term-list footer, except where
one changes what a declared row reads, what is said about it, or the exit code; the children's own
declarations, which each child adds in its own session; the estate's scheduled job itself, which
runs outside this repo.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else.
   Is a declaration the child carries the right answer to what the hand-up saw, against the other
   shapes it could take? Does the exemption meet the 2026-11-09 rule on lowering a check's
   response, as `GUARDS.md` states it, and is that the right rule for a control of this reach?
2. **Correctness & quality.** Drive the real functions; do not reason about them. Stub `gh` at
   `_gh_run` or `_gh_json`, not above them, so that the reads are inside the test, and build the
   responses from GitHub's documented shapes: success, empty, partial, refused, rate-limited, not
   found, and one call answering differently from the next. Enumerate the rows, then try to get
   `holds` to return True for a repo whose floor ran and failed, or whose state nobody read, and to
   return False for one that is off by ruling. Cover every malformed declaration you can build.
   Judge the exemption both ways it can be wrong (`REVIEW.md` § *A narrowing is judged both ways*).
   Then break one thing at a time in a scratch copy and record which tests go red.
3. **Completeness / harvest.** Compare every text in the subject table with the code and with each
   other (V3, V4, V5). Find every reader of `floorfleet`'s board or `--json` in this repo and say
   what each does with a ruled-off row. Follow the commands the docs and the fleet sweep give, as
   written, and see whether they show what the text says they show. Say whether both of the
   hand-up's cases are closed.
4. **Security & privacy**, mandatory. Treat the declaration as the authorisation surface: who can
   write one, on which branch or plane, and what is checked against only asserted. Treat its text
   as untrusted input that reaches a terminal, a job log and JSON, keys and error messages
   included. Check the likely vectors against open catalogues (OWASP Top 10, ASVS), not from
   memory. This repo is public: confirm the subject names no private repo, host, client, person or
   estate fact (`docs/PERSONAL-DATA.md`), and that no example invites one. `/security-review` reads
   a pending diff and this pass has none: aim it at the Python file by adding it to an empty
   scratch repo, or discharge it in one line with grounds. Weigh a clean pass over markdown as
   nothing. Never run it with this brief or its sibling dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## The repairs to confirm

This is **act 2 work**: a prior verdict may not be opened before act 1 is committed.

`160/2050` is the last pass on this subject. Its twelve findings are `CO1`–`CO12`, in
`docs/reviews/2026-12-06-0424-floorfleet-ci-off-ruled-off-cold.md`. Its item says `CO1` (the wording
half), `CO3`, `CO4`, `CO6`–`CO10` and `CO11` were repaired in `cedf8904`, and that each is owed a
re-check. In act 2, say of each whether it is **fixed as counselled, fixed another way, partly
fixed or not fixed**, with the evidence, and break each repair in a scratch copy to see whether a
test fails. The item says `CO5` and the template halves of `CO6` and `CO8` are held, and that
`CO12` needed no change; it records nothing for `CO2`. Say of each of those whether it still
stands at the pin. Name each by its id in the verdict, so the item holds one answer.

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once on 2027-01-02 UTC at `479e136b`, from the
worktree root, with Python 3.14.6 on `PATH`; its results are in the held sibling. Read exit codes
explicitly. Check `uptime` first, and run one suite at a time in the foreground, each to its end.

```
(cd tools && nice -n 10 python3 -m unittest test_floorfleet.RuledOffTest); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_floorfleet); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_allowmarker); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_report); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_templates); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_flipcheck); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_subject_skills); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_floor); echo "exit=$?"
python3 tools/floorfleet.py --selftest; echo "exit=$?"
python3 tools/checklist.py --root . --commit 7e7b2ef6 --commit cedf8904 \
  --brief docs/reviews/2027-01-02-0454-full-rerun-ci-off-and-floorfleet-cold.md
```

The last line is the reviewer's checklist: work through what it prints. Every "found on its first
live run", "caught by" and "measured" in the code's comments is a recorded proof in scope where the
subject rests on it (V2). Re-drive each that can be, and list those that cannot with the reason.

**Live reads, all read-only and optional:** `gh api` GETs of the Actions permissions, workflows,
runs and contents endpoints on this public repo, to check the response shapes your stubs assume;
`floorfleet --status` against an estate checkout you control, to see real rows. From the second,
quote nothing beyond a row's class, name no repo and keep no capture. The brief-writer ran neither.
Synthetic fixtures are enough to close every lens.

**NOT RUN, and not to be run:** adding a declaration to a real repo; switching Actions or a
workflow off or on anywhere; anything that pushes, opens a pull request or writes to GitHub. Say in
the verdict what each would have shown.

## House rules for this run

- **Live systems:** read-only. A check that needs a write is marked NOT RUN, with why.
- **Never print a secret.** Allowlist the fields you print from any GitHub response.
- Your review worktree is read-only to you except for THIS file. Other sessions are live on this
  machine: touch nothing outside your worktree and scratchpad, and stop only processes you
  started, by the process id you recorded, never by name.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo is
  PUBLIC: quote no secret, email address, home path, private repo name or estate fact.
- Rule 3: the findings are the principal's to decide; nothing is applied by the pass.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order; the log is on
rule 2's barred list. Skip the hand-up pull request step too. Do not run `ccopen`: it prints
session-file names.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's act-1 findings are committed -->

Barred until act 1 is committed: `docs/sessions/`; every other file in `docs/reviews/`; every item
under `docs/roadmap/` beyond its title, except the open part of `320/1010` printed by the command
above; `docs/method/census/`; `CHANGELOG.md`, whose entries carry the authors' account of each
change; and every commit's message body.

The subject's own comments and tests cite earlier findings by id (`CO3`, `CO4`, `FS1`) and say why
the code is as it is. That is the subject, and reading it is never barred. Treat each as a claim,
and do not follow the id to its verdict before act 2.

The held sibling, `2027-01-02-0454-full-rerun-ci-off-and-floorfleet-cold.deferred.md`, is kept
outside the tree and released to you once act 1 is committed. Do not look for it.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root "<your worktree>" \
  --also-exclude docs/roadmap \
  --also-exclude docs/ROADMAP.md \
  --also-exclude docs/reviews \
  --also-exclude docs/method/census \
  --also-exclude CHANGELOG.md \
  "ci-off|ci_off|ruled.off|ruled_off|CI_OFF|red_states"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the pin and the empty since-line, reproduce the re-run lines, and print the checklist.
2. **Act 1.** Your own assumptions, then A1–A9, the claims, the four lenses and V1–V7. Findings are
   numbered `RD1`…, each with its evidence, whether it is *reproduced* (an issue) or a *risk*, and a
   counselled fix, below a `---` divider in this file, with a provisional verdict. The orchestrator
   commits them unrevised. That commit is the point after which barred material may be read.
3. **Act 2.** Confirm the repairs (above), and say which of your findings the last pass already
   held and which of its findings you did not reach. Then the released sibling: say for each seeded
   question whether act 1 already answers it, and add any finding it surfaces as formed at
   reconcile.
4. **The effort is read back** (§ *The reviewer's effort*) before the verdict is accepted.
5. Close with **Sound**, **Sound with findings** or **Not ready to use** (`REVIEW.md` § *The
   lifecycle* step 3), naming each finding's class (issue, or which kind of risk) as § *When a
   finding is fixed before use* asks. Under it, answer in three lines: can a repo whose CI stopped
   by accident read as ruled off; can a repo off by a real ruling read as ruled off by doing what
   the docs say; what, if anything, ties a declaration to a ruling. Record your method beside the
   findings: what you examined, in what order, for which check, each with its exact command or file
   and line and its result, and what you left out and why.
6. The sibling is folded in below the verdict, verbatim, and the held copy deleted once the fold is
   checked.
