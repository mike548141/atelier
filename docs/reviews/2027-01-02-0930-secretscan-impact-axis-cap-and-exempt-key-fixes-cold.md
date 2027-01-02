# Cold pass — `secretscan`: what a credential opens, blocking findings past the cap, and the re-check of the exempt-file key fixes (`160/2290`, `160/1040`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2290-rule-4-cold-pass-queued-secretscan-impact-axis-and-cap.md`
**Status:** QUEUED, 2027-01-02 UTC — briefed, not started; waiting on the principal's approval of
the review tier. No pass, no review-tier model and no cold read has been started.

Briefed 2027-01-02 UTC by a headless Opus 5.6 brief-writer (transcript `b7c657f2`, messaging name
`atelier-d5`), started by a fleet health sweep, writing this brief only. It runs only in a drain
the principal orders.

Started by: c569bb71-4321-4a72-949f-63b12b8cb34e

**Pass type:** code and doctrine cold pass, per `docs/method/REVIEW.md` rule 4, with one re-check
inside it. The subject is the credential gate every adopting repo runs, which is doctrine by
function (rule 3), so every finding is the principal's to decide.
**One pass, two items.** `160/2290` (two changes landed 2026-12-27 UTC) and the re-check
`160/1040` is owed (two findings, repaired 2026-12-20) are one tool, so they are one brief and one
verdict (`REVIEW.md`, *One open pass per subject*).
**Tier:** Fable, the newest version there is, checked at selection by whoever takes the pass. A
session that cannot run on it stops (rule 4).
**Effort:** `high`, named before the reviewer is spawned and read back from the reviewer's own
transcript before its verdict is accepted (§ *The reviewer's effort*).
**Approval:** owed to the principal before the pass runs; this brief does not supply it.
**Finding prefix:** `SI` (`SI1`, `SI2`, …; no use under `docs/`, `tools/` or `CHANGELOG.md` when
this brief was written). Confirm it is still free and say so in the verdict. The earlier pass used
`XK`; keep its ids for its own findings.
**Size of this pass:** one reader, one undivided read: 243 lines of `impact.py`, 392 of its tests,
about 1,300 lines of `secretscan.py`, about 600 of its tests, the `impact` parts of `floor.py`, and
the pages below.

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

- **Authors of the work under review:** queue run `79165f65` and its workers (the impact axis and
  the cap, 2026-12-27 UTC); queue run `b961d970` and its workers (the exempt-file key repairs,
  2026-12-20 UTC); and `722ac2e2` with its worker, which wrote the exempt-file check those repairs
  changed (2026-11-06).
- **Who wrote this brief:** brief-writer `b7c657f2` (Opus 5.6). It wrote no part of the subject.
  **Off-tier for review, disclosed: it forms no finding and writes no severity**, ran no review,
  used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** every session named above and everything it
  started or instructed; any other session that wrote or instructed a commit on the subject's
  paths; `b7c657f2`; and `c569bb71-4321-4a72-949f-63b12b8cb34e`, which started it, with every
  brief-writer that sweep started. Whoever takes the pass checks its own id against this rule and
  says so in the claim.
- **Who reviews:** one fresh Fable session or subagent started for this pass alone, by a session
  that passes rule 4's criterion, and that has not reviewed this subject before (the earlier pass's
  reviewer included). An off-tier orchestrator may hold the context partition and commit the records
  only if it forms no finding, writes no severity, and is disclosed in the claim, the pointer and
  the verdict, with its spawn prompt, barred-set choice and release message in the verdict's
  provenance (path placeholders in this public repo).
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its launch prompt:
  the item and its words, `160/1040`'s repair notes quoted, the method, the landing steps, where the
  held sibling goes, and a note from the orchestrator (that the two owed passes make one brief; that
  `XK1` and `XK2` are confirmed inside it; who the authors are; that examples stay synthetic; that
  the effort is named), with rules on how the brief addresses the reviewer. No author session
  contacted it.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account and verdict material met before
  writing): the items `160/2290`, `160/1040`, `020/140` (its last third) and `320/1210`; **the
  earlier pass's brief and verdict, `XK1` to `XK12` in full**; one commit message body
  (`1a9b2f55`) and the `CHANGELOG.md` entry for it; the open question on `420/080` that bears on
  exempt files; subjects on the subject's paths; one queued brief and its held sibling, for house
  form. It read `secretscan.py`, `impact.py` and `test_impact.py` whole and ran probes of its own
  on synthetic data. Its harness also loaded user-level instruction files holding private context
  this brief does not carry. The claims and assumptions below were written after that reading and
  may overlap it; weigh them as possibly framed. What its probes returned, and every question it
  formed, is in the held sibling.

## The subject, pinned

**Pinned at `17e147fc`** (`main`, 2027-01-02). Confirm your tree holds it and that the subject has
not moved since:

```
git merge-base --is-ancestor 17e147fc HEAD; echo "exit=$?"
git log --oneline 17e147fc..HEAD -- tools/impact.py tools/test_impact.py tools/secretscan.py \
  tools/test_secretscan.py tools/floor.py docs/method/SECRETS.md docs/method/GUARDS.md \
  docs/build/REPO-STANDARD.md tools/README.md
```

The second line printed nothing when this brief was written. If it prints commits, whoever takes
the pass moves the pin to its own starting `HEAD` in its claim and lists them there, so that one
fixed commit is judged and the verdict names it.

**The landing commits:** `8c178e0d` (the cap, `320/1210`), `1a9b2f55` and `3bfde6ca` (the impact
axis, code and pages, `020/140` E6d, merged by `59682e5a`), `4e07d3f5` (`XK1` and `XK2`). Read one
with `python3 tools/coldsweep.py --root . --commit <sha>`, which prints its subject, stat and diff.
Plain `git show <commit>`, and `git log` with bodies, are barred until act 2: they print the
author's account before the diff (rule 1). For `4e07d3f5` add `--path tools`, because its diff also
touches `CHANGELOG.md`.

**The subject, judged as it stands at the pin:**

| What | Where |
|---|---|
| The declaration | `tools/impact.py` and `tools/test_impact.py`, every line |
| What it does to a finding | `tools/secretscan.py`: the module docstring on the three fields; lines 1003–1105 (the tiers, `severity_of`, `response_of`, `Finding`); `load_impacts`; `scan_lines` and `_dedupe_same_span` (1434–1653); `_scan_file`; `_noting_impact` to `scan_paths` (2247–2330); the report and `_main` (2389–2757) |
| The cap | `Tally.take_finding_slot`, `Tally.note_over_cap` and their fields; `_record`; `seen_before` in `_scan_file`; `_over_cap_places`; `beyond_finding_cap` in `--json`; tests `SeamAndCapThroughMain` and `PastTheFindingsCap` |
| The exempt-file key reader, which the re-check reads | the `115/380` comment to `exempt_key_hits` (1914–2236); tests `ExemptPrivateKeyBase` to `ExemptStaged` (2977–3418) |
| The floor's half | `tools/floor.py`: `impact` in the module docstring, `_load_impact`, `impact_note`, `Config.impact`, `Result.impact`, `render`, `declarations_report`, `render_declarations`, the two selftest cases; the entry in `tools/test_one_module.py` |
| What the pages say | `tools/README.md` § *Two responses*, § *Impact*, § *What an exemption still checks* and the two passages on the 50,000 cap; `docs/method/SECRETS.md` § *The boundary's posture*; `docs/method/GUARDS.md` on the response function; `docs/build/REPO-STANDARD.md`'s `impact.secretscan` passage |

**Read for the contract, not judged as the subject:** `tools/report.py` (the exit contract),
`tools/allowmarker.py`, `tools/namescan.py` (a second caller of `scan_lines`),
`.githooks/pre-commit` and `.github/workflows/floor.yml`; `docs/method/GUARDS.md` § *Provenance,
not direction*. A disagreement between one of these and the subject is a finding, whichever side
is wrong.

## The acceptance test

The impact axis was built to rulings the board records. The record paraphrases them, and is barred
until act 2, so they are restated here as it gives them (2026-07-28, 2026-07-29 and 2026-08-04):

- Impact may raise a finding's response and the tool never lowers one on its own. A high-confidence
  hit on something trivial blocks as before.
- Only the repo knows what a home-grown credential opens, so the repo declares it, through the
  repo-local floor file.
- Confidence and impact compute severity, and severity drives block or report. The old field named
  `severity` held confidence; it is renamed.
- Three levels: `estate`, `repo`, `local`; not declared is `repo`. Low confidence with `estate`
  blocks; low with `repo` or `local` is reported.
- In a public tree, class terms only: never detail of what the estate holds.

`GUARDS.md` § *Provenance, not direction* holds the principal's later words on lowering a response.
Judge the work against these, and judge separately whether they were the right thing to build.

## Why it earns a review

- **What rests on it:** the credential gate of every adopting repo, on the commit and in CI.
- **Worst failure:** a live key is let through with a clean line. That can happen because a finding
  that blocked now only reports, because a declaration looks live and matches nothing, because a
  blocking finding past the cap goes unnamed, or because a real key in an exempt file is not seen.
- **Why nothing else would show it:** each of those prints a clean or a familiar line, and a repo
  that declares nothing exercises none of the new code.

## The claims the work makes

Extracted from the code, tests and pages, not evaluated. They are the authors' claims to test, not
settled scope. Name your own load-bearing assumptions first (lens 1).

**The declaration**
- One function reads it for `secretscan` and `floor.py`, so the two cannot disagree about a good
  one.
- A bad one (level, guard, shape, a name given twice, a file that cannot be read) stops the scan and
  blocks the floor, and is never read as none.
- In a repo not declared private, a name made of anything but class words is refused. The list holds
  no product, place or person.
- It matches the name on a line in any spelling, and not inside another word. The higher of two
  wins.

**What it does**
- It only raises. It adds and removes no finding, and no finding answers below what its rule did
  before impact existed.
- `exempt-private-key` blocks only where the line it is reported at names an `estate` key.
- Severity and response are computed, so no call site can hold one its own fields do not give.
- Every plane reads the declaration the same way, from the working tree.
- The floor line, `--declarations` and `--json` count the names and never print one.
- What it cannot tell is listed in `tools/README.md` § *Impact*.

**The cap**
- Exemptions, vouched values and the same-token rule are applied before a finding is counted, on
  either side of the cap. Blocking and advisory findings have a cap each.
- A blocking finding past the cap is named by path, line and rule, and no file with one goes
  unnamed.
- A token seen in two windows of one overlong line is counted once.
- Memory and processor time stay bounded past the cap. No excerpt or value is kept there.

**The exempt-file key reader**
- A private key on one line is read in the form `json.dumps` writes, a Python `repr`, and literals
  joined by `+`, for every key form the README lists.
- The one-line search finds what the pattern it replaced found.
- Run time is linear in the line.
- The known gaps are stated, in one place.

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it.

- **A1.** No input exists whose response is weaker with this work than without it. Compare the pin
  with the tree before `8c178e0d`, over inputs you generate, with and without a declaration.
- **A2.** A repo that declares a key `estate` is protected for that key. Take the credentials such a
  key really holds, in the files they really sit in, and see which block.
- **A3.** A declaration that matches nothing can be told from one that works, by the person who
  wrote it.
- **A4.** The key name on the line is the right unit, against the rule, the path or the value.
- **A5.** The two readers agree on every file, the malformed and hostile ones included, and each
  failure is a refusal with a line a person can act on.
- **A6.** Class words in a public repo disclose nothing that helps an attacker, wherever the words
  end up: the file, the error text, the log of a public CI run.
- **A7.** What can excuse a finding (marker, vouched value, glob, the built-in carve-outs, the
  same-token rule, `--disable`) should still excuse one that was raised to a block. Judge each.
- **A8.** Every path into the scanner passes the declaration, or the page says it does not.
- **A9.** Past the cap, the report is one a person can act on, whatever mix of files, rules and
  levels fills it, in text and in `--json`.
- **A10.** The one-line reader sees a real key whatever else is on its line.
- **A11.** No line, in an exempt file or any other, makes the scan slow out of proportion to its
  length. Time each pattern on inputs built against it, doubling the length each time.
- **A12.** The tests would notice. Break one thing at a time in a scratch copy and record which go
  red.
- **A13.** A reader of `--json` written for the old `severity` is told, or fails loudly.

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and
behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in
scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** the detection rules themselves (which vendor formats, the entropy thresholds), except
where a declared key depends on them; the public-certificate carve-out (`160/1030`); the
vouched-value grammar; `floor.py` beyond its `impact` parts; whether `exempt-private-key` should
block, which is an open question of the principal's: report what bears on it, and decide nothing.

## The four lenses

1. **Approach & assumptions.** Is a second axis that reaches one low-confidence rule the right
   answer to a home-grown credential nobody's rule knows? What would a repo lose by naming the key
   a credential word instead? Do three levels earn their place when two behave alike? Is the floor
   file the right home?
2. **Correctness & quality.** Drive the tool; do not reason about it. Build synthetic repos under
   your scratchpad and run the tree and `--staged` planes and the floor, in text and `--json`,
   over each state A1 to A9 lead you to. Then the one-line reader (A10, A11). Then mutate (A12).
3. **Completeness / harvest.** Every caller of `scan_lines`, `Finding` and the declaration; every
   place that lists the keys of `.atelier-floor.json`, the three fields, the advisory tier or the
   cap (V3). One home for each rule (V4); docstrings, README, `SECRETS.md`, `GUARDS.md` and
   `REPO-STANDARD.md` agree (V5).
4. **Security & privacy**, mandatory. Treat the scanned text and the floor file as written by
   someone who wants a credential to pass or a gate to hang. Then the other way: what the output,
   the error text and a published declaration disclose. Check the likely vectors against open
   catalogues (OWASP Top 10 and ASVS; CWE-184, CWE-185, CWE-209, CWE-400, CWE-532, CWE-1333), not
   from memory. Confirm the subject names no private repo, host, client, person or estate fact
   (`docs/PERSONAL-DATA.md`), `CLASS_WORDS` and every test fixture included. `/security-review`
   reads a pending diff and this pass has none: aim it at the Python files by adding them to an
   empty scratch repo, or discharge it in one line with grounds. Never run it with this brief or
   its sibling dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## The fixes to confirm: `160/1040` `XK1` and `XK2`

This is the re-check `160/1040` is owed. It is **act 2 work**: a prior verdict may not be opened
before act 1 is committed. In act 1, judge the exempt-file reader and every text about it as you
judge the rest (A10, A11), so that your own view exists first.

In act 2, open `docs/reviews/2026-11-06-2027-secretscan-exempt-private-keys-cold.md`, find `XK1` and
`XK2`, and say of each whether it is **fixed as counselled, fixed another way, partly fixed or not
fixed**, with the evidence. The fix is `4e07d3f5`. Re-drive the finding's own probes, with real keys
made by `openssl` and `ssh-keygen` in your scratchpad, never printed. Say separately whether what
each finding was about is now safe to rely on. Break each fix in a scratch copy and see its test
fail.

The same item names repairs of `XK3`, `XK7`, `XK8`, `XK10`, `XK11`, `XK13`, `XK14`, `XK15` and
`XK16` (`9e0b25c5`): confirm those the same way, so the item holds one answer. `XK4`, `XK6`, `XK9`
and `XK12` are the principal's open choices: leave them.

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once on 2027-01-02 UTC at `17e147fc`, from the
worktree root, with Python 3.14.6 on `PATH`, system Python 3.9.6 and git 2.50.1; its results are in
the held sibling. One exception: `test_floor` was run as groups of its classes, all of them, and not
as the single line. Read exit codes explicitly. Check `uptime` first. `test_floor` runs long: send its
output to a file, and read its exit line from there.

```
(cd tools && nice -n 10 python3 -m unittest test_impact); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_secretscan); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_report); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_one_module); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_floor); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_namescan); echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_memprobe); echo "exit=$?"
python3 tools/secretscan.py --selftest; echo "exit=$?"
/usr/bin/python3 tools/secretscan.py --selftest; echo "exit=$?"
python3 tools/floor.py --selftest; echo "exit=$?"
python3 tools/floor.py --declarations --root .; echo "exit=$?"
python3 tools/secretscan.py --root . --json > "<scratchpad>/tree.json"; echo "exit=$?"
python3 tools/secretscan.py --root . --staged; echo "exit=$?"
python3 tools/checklist.py --root . \
  --brief docs/reviews/2027-01-02-0930-secretscan-impact-axis-cap-and-exempt-key-fixes-cold.md \
  --commit 8c178e0d --commit 1a9b2f55 --commit 3bfde6ca --commit 4e07d3f5; echo "exit=$?"
```

The last line is the reviewer's checklist: work through what it prints. The whole `tools/` suite was
not run by the brief-writer; CI runs it at the landing commit.

Every "measured", "found" and "probed" in the code's comments, and every figure in the tests, is a
recorded proof in scope (V2). So are the two probes the items record, that adopting repos gave the
same exit codes before and after: re-drive them read-only on the repos available to you, reported by
count alone. List any proof that cannot be re-driven, with the reason.

**Live reads, all read-only:** adopting repos on this machine, by count alone, never a name, a
path or an excerpt.

**NOT RUN, and not to be run:** any push; a declaration, a planted key or any other file in a real
repo; an edit to a live hook or to user-level settings. Say in the verdict what each would have
shown.

## House rules for this run

- **Live systems:** read-only. A check that needs a write is marked NOT RUN, with why.
- **Never print a secret, and never write one down.** Build every token and key at run time, from
  the test module's helpers (`synthetic_private_der`, `pem_lines`, `py_fragments`, `b64`) or from
  random characters, under your scratchpad, and delete it when you finish. In the verdict,
  describe a shape in words: this file is scanned, and a pasted example is itself a finding.
- Your review worktree is read-only to you except for THIS file. Other sessions are live on this
  machine: touch nothing outside your worktree and scratchpad, and stop only processes you
  started, by the process id you recorded, never by name.
- Give a probe of slow input its own limit (`ulimit -t`), so a hang is a result and not a stall.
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
under `docs/roadmap/` beyond its title, `020/140`, `320/1210`, `115/380` and `160/1040` above all;
`docs/method/census/`; `CHANGELOG.md`, whose entries carry the authors' account of each change; and
every commit's message body.

The subject's own comments and tests cite earlier findings by id (`XK1`, `SP3`, `AB3`) and say why
the code is as it is. That is the subject, and reading it is never barred. Treat each as a claim,
and do not follow the id to its verdict before act 2.

The held sibling,
`2027-01-02-0930-secretscan-impact-axis-cap-and-exempt-key-fixes-cold.deferred.md`, is kept
outside the tree and released to you once act 1 is committed. Do not look for it.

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
2. **Act 1.** Name your own assumptions; then the declaration, what it does to a finding, the
   floor's half, the cap, the exempt-file reader, the pages; then the four lenses, A1–A13 and
   V1–V7. Write each part down before the next is opened. Findings are numbered `SI1`…, each with
   its evidence and a counselled fix, below a `---` divider in this file, with a provisional
   verdict. The orchestrator commits them unrevised. That commit is the point after which barred
   material may be read.
3. **Act 2.** Confirm the fixes above. Read the intent records (`020/140`'s E6d part, `320/1210`)
   and `CHANGELOG.md`'s entry for the impact axis, and say where the build and its record
   disagree. Then the released sibling: say for each seeded question whether act 1 already answers
   it, and add any finding it surfaces as formed at reconcile.
4. **The effort is read back** (§ *The reviewer's effort*) before the verdict is accepted.
5. Close with **Sound**, **Sound with findings** or **Not ready to use** (`REVIEW.md` § *The
   lifecycle* step 3): one verdict for the whole subject, with one line each for the impact axis,
   the cap and the `160/1040` re-check, naming each finding's class (issue, or which kind of risk)
   as § *When a finding is fixed before use* asks. Record your method beside the findings: what
   you examined, in what order, for which check, each with its exact command or file and line and
   its result, and what you left out and why.
6. The sibling is folded in below the verdict, verbatim, and the held copy deleted once the fold is
   checked.
