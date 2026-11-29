# Cold pass — the board-check bar, the rule-copy report, the archive's rollback check, membership and the transcript review

**Board:** `docs/roadmap/160-doctrine-review-owed/1240-rule-4-cold-pass-queued-board-check-bar-membership-review-cadence.md`
**Status:** ACT 1 WRITTEN 2026-11-29 UTC; act 2 (reconcile) pending. Verdict below: **FAIL**, 1
MAJOR, 11 MODERATE, 8 minor, 3 notes (`CB1`–`CB23`); all findings are the principal's to decide.
Run on the Fable tier by a fresh reviewer under orchestrator session `419b4473` (off-tier; forms
no finding, writes no severity), in the principal's drain. Brief written 2026-11-14 UTC by
session `a2c067e3`, a headless Opus 5.5 brief-writer.

**Pass type:** code and doctrine cold pass, per `docs/method/REVIEW.md` rule 4 (floor checks, a
fleet gate and doctrine text that every child inlines are doctrine by function, rule 3).
**Tier:** Fable 5.1, the principal-named review tier, checked at selection by whoever takes the
pass. A session that cannot run on it stops (rule 4).
**Size of this pass:** large: about 2,900 changed lines over nine commits, two thirds of them
`tools/floor.py`, `sizescan.py`, `stampscan.py`, `pins.py`, `instruments/ccarchive` and their tests;
the rest doctrine across nine files, two of them stamped copies every child inlines.
**Why it earns a review:** The delta adds two dated gates that turn red across the fleet on
2026-12-09, a fleet-wide comparison of every child's copy of the floor, a tamper check on the one
archive that holds sessions already pruned from the machine, and a change to who counts as a child
at all. The worst failure is a check whose green is read as safe and is not: a rollback the archive
check adopts as current, or a drifted floor copy the report calls clean because it compares the
child against the wrong text. The second worst is the date itself: a gate that reds healthy repos,
or blocks nothing because nothing runs it.

## Spawn provenance

- **Author of the work under review:** a principal-opened Opus 5.5 queue run, session `722ac2e2`,
  2026-11-09, in its ruling round, and the Sonnet worker it dispatched for each commit (per the
  queue pointer). The author queued this pass and does not take it.
- **Who wrote this brief:** session `a2c067e3` (`claude-opus-5-5`), a headless brief-writer started
  2026-11-14 UTC by an estate health sweep, orchestrator session `58027096` (Opus), on the
  principal's instruction that a brief is written for every review known to be owed. Neither wrote
  any of this delta. **Off-tier for review, disclosed: the brief-writer forms no finding and writes
  no severity**, and stops after writing. It ran no review and used no Fable model.
- **Barred from running this pass:** session `a2c067e3` and session `58027096` (whoever writes a
  brief does not run it), and session `722ac2e2` with everything it started.
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from `58027096`: the
  item number, the pointer's opening sentence, and the rules of the sweep. It carried no framing of
  the work. The brief-writer had no contact with the author session or its workers.
- **Who reviews:** a fresh Fable 5.1 session started for this pass alone, by a session that passes
  rule 4's criterion. An orchestrator may hold the context partition and commit the records
  off-tier, only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict.
- ⚠️ **Brief-writer's exposure, disclosed** (rule-2 and author-account material met before writing):
  its launch prompt; `skills/review-brief/SKILL.md`; the queue pointer whole; **the five intent
  records whole** (`160/790`, `160/020`, `160/670`, `160/340`, `200/030`), which carry the prior
  verdicts' headline findings (HX, CM, HD, FV) and the author's account of each application;
  `420/030` whole; the last lines of `160/290`, `160/230`, `160/270` and `020/215`; every delta
  commit body-free through `tools/coldsweep.py --commit`, the doctrine, changelog, README and man
  page hunks in full and the code hunks in part; commit subjects through `git log`; and
  `docs/reviews/2026-11-09-0238-estate-root-reader-side-two-steps-cold.md` and its sibling whole (an
  unrun brief for another pass, read for house form). It opened **no prior verdict file and no
  delta commit's message body**. Its harness also loaded user-level and repo instruction files and
  a memory index, which hold private context this brief does not carry. Everything evaluative it
  formed is in the sibling.

## The acceptance test

The principal's words and answers, printed by these lines. Where the text is his own words it says
so; the rest are labels of options he picked, and the option text around them is the author's and
is barred until phase 2.

```
grep -o '"Bar it;' \
  docs/roadmap/160-doctrine-review-owed/790-rule-4-cold-pass-queued-sizescan-cold-content-hatches.md
grep -o '"Own or control"' \
  docs/roadmap/160-doctrine-review-owed/020-the-child-membership-work-locality-cycle-close.md
grep -o '"Add a local rollback check"' \
  docs/roadmap/160-doctrine-review-owed/670-rule-4-cold-pass-queued-ccarchive-hardening.md
grep -o -e '"The approve the report only option for 1 month and then we move to blocking per option 2"' \
  -e '"Bar both"' -e '"Require a stamp by 9 Dec"' \
  docs/roadmap/160-doctrine-review-owed/340-rule-4-cold-pass-queued-the-floor-verbatim-ruling.md
```

The `160/340` sentence beginning *"The approve the report only option"* is his own words; the other
four are answers. His own words on background jobs (`200/030`) are quoted in full in the delta
itself, `docs/method/TOOLBOX.md` § *Background jobs*, so they need no grep. The doctrine the delta
writes (`GUARDS.md`, `PROPAGATION.md`, `CONCURRENCY.md`, `TOOLBOX.md`, `man ccarchive`) states what
it takes these to authorise. Those statements are the author's claims to test.

## What the work is

Nine commits on `main`, landed 2026-11-09 (NZDT stamps; all UTC the same day):

- **`be217b1a`** — `scanners: bar sizescan's report-only lane, close the floor-stamp bypasses (160/790, 160/340)`.
- **`69fe9c3b`** — `doctrine: state the monthly transcript-mining pass; correct "no background jobs" (200/030)`.
- **`606e6dcf`** — `doctrine: membership is repos the principal owns or controls (160/020)`.
- **`169c194c`** — `changelog: the 160/790, 160/340, 160/020 and 200/030 applications`.
- **`7ba836a6`** — `ccarchive: a local rollback check; --rekey verifies first (160/670 HD1-HD3)`.
- **`4694ec4a`** — `pins: report each child's floor copy against the floor at its own pin (160/340 FV3, FV11)`.
- **`2dd4aafd`** — `doctrine: the floor copy and its sources agree; the fleet report named (160/340, 160/290, 160/230, 160/270, 020/215)`.
- **`4170a804`** — `floor: bar a disabled sizescan from 2026-12-09 too (160/340)`.
- **`d1189996`** — `pins: block an unstamped floor copy from 2026-12-09 (160/340)`.

`4170a804` and `d1189996` landed after the commit that queued this pass (`d98697bf`); the pointer
says the pass's delta includes them. `2dd4aafd` also applies findings from passes the pointer does
not name (`160/290`, `160/230`, `160/270` DR2, `020/215`, and `310/130`, `160/310` HF8 by their
doctrine); its paths are on the pointer's list, so all of it is in scope.

Delta paths, read at each commit and at HEAD:

- `tools/floor.py`, `floorfleet.py`, `report.py`, `sizescan.py`, `stampscan.py`, `pins.py`,
  `allowmarker.py`, and `tools/test_` + each of those names (`test_allowmarker.py` exists but is
  not in the delta)
- `instruments/ccarchive`, `instruments/ccarchive.test.js`, `instruments/man/ccarchive.1`,
  `instruments/README.md`
- `docs/method/GUARDS.md`, `PROPAGATION.md`, `CONCURRENCY.md`, `GLOSSARY.md`, `TOOLBOX.md`,
  `00-APEX.md`, `AUTONOMY.md` (all under `docs/method/`)
- `docs/build/templates/CLAUDE.md`, `docs/build/templates/workflows/floor.yml`,
  `skills/session-onramp/SKILL.md`, `tools/README.md`, `.sizescanignore`, `CHANGELOG.md`

`tools/README.md`, `instruments/README.md` and `.sizescanignore` are outside the pointer's path list
and inside the commits, so they are named here. Two board files are in the commits and left out of
the default read: `docs/roadmap/210-instruments-open-features/190-ccarchive-remove-install-schedule.md`
(a dated correction, `69fe9c3b`) and
`docs/roadmap/020-policy-as-code-programme-five-tracks-mik/210-the-three-laws-and-the-zeroth-are-coming-out-o.md`
(`2dd4aafd`). Name one with `--path` only if your own judgement needs it, and disclose that you did.

First confirm the tree holds the delta, then read each commit body-free:

```
git merge-base --is-ancestor d1189996 HEAD; echo $?
for c in be217b1a 69fe9c3b 606e6dcf 169c194c 7ba836a6 4694ec4a 2dd4aafd 4170a804 d1189996; do
  python3 tools/coldsweep.py --root . --commit $c
done
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic (rule
1). With no `--path`, `coldsweep --commit` leaves the board store out, so these lines never show
the intent records.

Then see what has landed on those paths since. At writing, the line below lists twenty-one later commits,
among them `06248fba` (`floor disabled takes an end date`), `ba55be27` and the scanner-coverage
commits. Read anything that bears on this delta at HEAD the same way:

```
git log --oneline d1189996..HEAD -- tools/floor.py tools/floorfleet.py tools/report.py \
  tools/sizescan.py tools/stampscan.py tools/pins.py tools/allowmarker.py instruments/ccarchive \
  instruments/man/ccarchive.1 docs/method/GUARDS.md docs/method/PROPAGATION.md \
  docs/method/CONCURRENCY.md docs/method/GLOSSARY.md docs/method/TOOLBOX.md \
  docs/method/00-APEX.md docs/method/AUTONOMY.md docs/build/templates \
  skills/session-onramp/SKILL.md tools/README.md .sizescanignore
```

**This is an application review.** Rule 2 cannot be fully honoured: the delta's `CHANGELOG.md`
entries, docstrings and commit subjects carry finding IDs and answer labels from the passes it
applies (HX, FV, CM, HD, AK, RR, DR, LR, HF). Review the code and doctrine at HEAD and commit
findings first; open those verdicts after. The residual exposure is named here, not denied
(`REVIEW.md` § *Applying decisions to doctrine*).

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

- `sizescan` "enforces the board's design (a short main board, each item's detail in its own
  file)", so the principal's *"Never allow it"* bars its report-only form; "a specific 'never'
  beats the general 'declared and expiring'" (`GUARDS.md`).
- From 2026-12-09 an `advisory.sizescan` declaration, "in either spelling and however reasoned or
  dated", and a `disabled.sizescan` entry are config errors and the floor blocks; until then each
  works and every surface names the date (`floor.ADVISORY_BARRED_FROM`, `DISABLED_BARRED_FROM`,
  `floorfleet`, `--json` `barred_from`). "A repo with no board needs no entry: the check passes on
  an empty tree."
- "No marker and no ignore-file glob exempts" the cold-content gate; a glob over a roadmap "exempts
  nothing, and the run names it inert"; a roadmap under a store-named directory is not read and is
  counted.
- `report.safe_text` neutralises control and format characters in the completed-item listing; "the
  other scanners that echo tracked text still do not use it".
- `stampscan` identifies the floor "by the file the stamp's `source=` resolves to, not by how the
  path is spelled"; a `stampscan:allow` marker inside a floor stamp "is ignored"; "a
  `.stampscanignore` glob can still skip a whole file".
- `pins` compares each child's copy "with the floor *as it stood at that child's pin*", with the four
  placeholders put back; "report-only until 2026-12-09 and fails the fleet check from then", for
  `drift`, `unstamped`, `no-reference` and `malformed`; `skipped` and `unchecked` stay report-only.
- "A repo archived on GitHub is exempt": `pins` asks `gh repo view` "only from the date and only
  about a child that would otherwise fail; if that cannot be established the child is not exempt".
- "Nothing in the child's own CI" reaches a child's floor copy, since `stampscan` cannot resolve a
  child's `source=` (`PROPAGATION.md`).
- `ccarchive`: each save carries a save number "bound to that manifest by its own MAC"; "a number
  that does not check is never believed"; an index behind the local record, the same number over a
  different index, or a vanished index with a record is `rolled-back` and refused (exit 2) or
  reported (exit 1); a volume ahead of the record, or no record, "is adopted"; "it does not guard a
  machine whose own state directory is lost or written to".
- `--rekey` "checks the index under the old key and refuses anything but `verified` (exit 2, nothing
  minted or changed)"; `--accept-unverified` "is the deliberate clear and names the state it
  cleared"; "no sequence of rolls brings them all across under one key".
- Membership: "every repo the principal owns or controls, and works an agent in, is an atelier
  child"; a repo he neither owns nor controls "is outside the rule without a ruling"; exclusions are
  recorded "in the estate root's private records", and the rule makes membership "*decidable* …
  not *enumerable*" (`PROPAGATION.md`).
- "An exemption is re-tested when the rule it departs from moves" (`PROPAGATION.md`); a target with
  no queue falls back to the estate root's board, which "adds no permission to write into a repo"
  (`CONCURRENCY.md`).
- The mining pass runs "on the principal's word, about monthly", files board items and "proposes
  changes and never makes them"; "a cloud schedule would not reach the transcripts"
  (`PROPAGATION.md`, `TOOLBOX.md`).
- The floor region and the template stamp are "byte-identical"; the apex names the floor "by
  reference to `AUTONOMY.md` § *Always confirm*", which holds the list once; the onramp skill is "a
  one-line pointer instead of a third hand-kept copy".
- Census claims in `CHANGELOG.md`: two children declare `advisory.sizescan`; "no repo on the machine
  lists" `disabled.sizescan`.

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and live
behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in scope,
and a non-goal that fences off the risk is a finding.

**Non-goals:** findings the delta says are not yet decided or not applied (`160/670` HD4–HD16,
`160/340` FV4, FV6, FV8, FV9, the rest of `160/290`, `160/230` and `020/215`), except where the delta
claims otherwise; pass `160/1210`'s subject (the estate-root wording, the reader-side fix and the
two-step ask) beyond DR2 as `2dd4aafd` applies it; `13a5a6b2` (`115/020`), landed the same hour;
whether the principal's picks were the right ones, as distinct from whether the delta does what they
authorised; later commits on these paths except as they change this delta at HEAD.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else. Is
   this the right problem, solved at the right altitude and in the right shape, against the
   acceptance test? A dated gate is a design choice: test what it does on the day, to whom, and who
   runs it.
2. **Correctness & quality.** Re-drive the claims above. Record each overclaim against the text that
   makes it. Drive the dated gates on both sides of 2026-12-09 in a scratch copy rather than reading
   them.
3. **Completeness / harvest.** Every surface that states these behaviours (V3): `--help`, man page,
   README, docstrings, `--json`, the child template, the floor region and its stamped copy; one home
   (V4); no contradiction (V5). Find tests that would stay green on a broken delta by mutating a
   scratch copy.
4. **Security & privacy**, mandatory: at design altitude what this exposes, over-collects or leaks
   by weakness of design (a public parent that points at a private register; a pass that reads
   transcripts and files what it finds); at code altitude the likely vectors for its class
   (tamper and rollback of signed state, terminal-escape injection through echoed tracked text, path
   resolution and case-folding, subprocess calls), checked against an open catalogue (OWASP ASVS or
   the domain's equivalent). Aim `/security-review` at code only from a clean tree, as *House rules*
   says; weigh a clean pass over markdown as nothing.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, on 2026-11-14 UTC, from the worktree root,
except the `cd tools` line, and its results are held in the sibling. Read exit codes explicitly.
Check `uptime` first and run the heavy lines under `nice -n 10`, one at a time. Use the `python3`
first on the machine's `PATH` (3.14.6 when written); CI pins 3.12.

```
for t in sizescan stampscan floor pins floorfleet report; do python3 tools/$t.py --selftest; echo "$t $?"; done
cd tools && nice -n 10 python3 -m unittest test_floor test_floorfleet test_report test_sizescan \
  test_stampscan test_pins test_allowmarker; echo $?; cd ..
nice -n 10 node --test instruments/ccarchive.test.js; echo $?
mandoc -T lint -W style instruments/man/ccarchive.1; echo $?
nice -n 10 python3 tools/floor.py --plane ci --root .; echo $?
nice -n 10 python3 tools/pins.py --head; echo $?
```

`pins` reads the child repos on the machine, read-only; report them by count only, never by name or
path. `--head` keeps it offline; without it, `pins` runs `git fetch` in your own atelier checkout,
which is allowed. Children's pins are being bumped by other sessions, so its counts move; read them
as of your run. The `CHANGELOG.md` census claims and any other recorded figure you rely on are
recorded proofs (V2): re-run them read-only and by count. The brief-writer did not re-run those.

## House rules for this run

- **Live systems:** read-only reads as needed; no live writes. `pins` may call `gh repo view` (a
  read) for a child that would fail after the date; that is allowed. Never run `ccarchive` against
  a real archive, real key or real state directory: every `ccarchive` probe uses a scratch home and
  scratch volume under your scratchpad, through the test harness or explicit flags. A check that
  needs a live write is marked NOT RUN, with why. No push, no write to GitHub, no network service
  changed.
- **Never print a secret** or any personal data, and never read a session transcript's content to
  probe the mining-pass doctrine: it is doctrine only, with no code. Probes use scratch copies and
  synthetic fixtures under your scratchpad, deleted when you finish.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file. Other
  sessions may be live on this machine: touch nothing outside your worktree and scratchpad. Child
  repos are read-only and reported by count only, never by name or path.
- **Skip the session-log step of the read order** (`CLAUDE.md` step 4; `REVIEW.md` rule 2). If you
  read it anyway, disclose what you met.
- One heavy process at a time, foreground, with a long timeout. Never run an installed tool by bare
  name from `PATH`: use `python3 tools/<x>.py` or `instruments/<x>` from your worktree.
- `/security-review` reads the session's pending diff, not this delta. Aim it at the code by
  reproducing the diff in a scratch clone, or discharge it by grounds and do the code-altitude read
  by hand, never with this brief or its sibling dirty.
- This pass is pending while you run it: anything you write to the session log, the pointer or a
  commit subject before phase 2 names the sibling by file and count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo is
  PUBLIC: quote no secret, email address, private repo name or path, and do not join the estate
  root's name to what it holds.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the sibling .deferred.md under the rule-1 split, opened only after the reviewer's phase-1 findings are committed -->

Rule 2 bars until phase 2: `docs/ROADMAP-DONE.md`, `docs/SESSIONS.md`, `docs/sessions/`, every prior
verdict in `docs/reviews/`, this brief's sibling
`docs/reviews/2026-11-14-0052-floor-bars-copy-report-rollback-membership-cold.deferred.md` (a
held-back file; by count: 20 questions, 6 facts), every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title (the grep lines above excepted), every
delta commit's message body, and these intent records beyond their first line:

- `docs/roadmap/200-anti-slop-invariant-registry-promote-rec/030-r1-the-recurrence-count-has-to-become-mechanic.md`
- `docs/roadmap/020-policy-as-code-programme-five-tracks-mik/215-rule-4-cold-pass-queued-laws-removal.md`
- `docs/roadmap/310-pointing-up-the-child-to-parent-route/130-the-parent-holds-accommodations-the-child-cannot-inherit.md`
- `docs/roadmap/420-when-to-ask-mike-commissioned/030-what-the-722a-ruling-round-left-open.md`

`160/790`, `160/020`, `160/670`, `160/340`, `160/290`, `160/230`, `160/270` and `160/310` are under the
barred folder above. The delta's own docstrings, comments, READMEs, man page and `CHANGELOG.md`
entries carry the author's account of why; they are the delta, and reading the delta is never
barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/200-anti-slop-invariant-registry-promote-rec/030-r1-the-recurrence-count-has-to-become-mechanic.md \
  --also-exclude docs/roadmap/020-policy-as-code-programme-five-tracks-mik/215-rule-4-cold-pass-queued-laws-removal.md \
  --also-exclude docs/roadmap/310-pointing-up-the-child-to-parent-route/130-the-parent-holds-accommodations-the-child-cannot-inherit.md \
  --also-exclude docs/roadmap/420-when-to-ask-mike-commissioned/030-what-the-722a-ruling-round-left-open.md \
  'BARRED_FROM|COPY_BLOCKS_FROM|rolled-back|owns or controls|mining pass'
```

`--include-barred` only with disclosure in the verdict.

## Process

**Phase 1 (act 1).** Reproduce the floor first; work the lenses, your own assumptions and the re-run
list. Append your verdict below a `---` divider in THIS file: provenance repeated (how you were
spawned, your tier, any orchestrator, what you read, the UTC day), per-lens answers, V1–V7 each
answered or discharged with grounds, each load-bearing assumption damaged or confirmed with its
probe, a per-commit ledger (read body-free yes/no, findings by id), findings with stable IDs (prefix
`CB`: `CB1`, `CB2`, …) and severities (MAJOR / MODERATE / minor / note), an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts, a re-run ledger and a follow-up checklist. Then STOP:
act 1 is committed, unrevised, **before** the sibling is opened. Edit no other file.

**Phase 2 (act 2).** Open the sibling and the barred records; screen the delta's commit bodies;
append `### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions
and the author's account, any finding formed at reconcile marked as such, and the overall line
restated. Never revise act-1 text. Then fold the sibling in below the reconcile and delete it.

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept beneath it.

---

# Verdict — act 1 (cold pass, written 2026-11-29 UTC, before the sibling was opened)

**FAIL — 1 MAJOR, 11 MODERATE, 8 minor, 3 notes (23 findings, `CB1`–`CB23`).**
The MAJOR and three of the MODERATE findings sit in one commit, `7ba836a6` (the archive's
rollback check). The other eight commits are PASS-WITH-FINDINGS taken alone. Every finding is the
principal's to decide (rule 3); nothing was applied.

## Provenance (rule 4, V7)

- **Reviewer:** a fresh session started for this pass alone. Model found at start: Fable 5.2
  (`claude-fable-5-2`). `REVIEW.md` rule 4 names the tier as "currently Fable", so the bar is met;
  this brief's header says "Fable 5.1" and the spawn prompt says tier `fable`. Disclosed, not
  hidden: the header's version is one behind the model that ran.
- **Spawned by:** the per-pass orchestrator, headless session `419b4473` (Opus 5.5, off-tier),
  which holds the context partition, forms no finding and writes no severity. It was started by
  drain session `3df9970b`, which wrote no brief and built nothing under review.
- **Barred set:** this brief bars `a2c067e3`, `58027096` and `722ac2e2` with everything it
  started. Neither `419b4473` nor `3df9970b` is on it, and no barred session started or
  instructed this one. No contact from any author session reached this pass.
- **Approval:** the spawn prompt states the principal approved this drain (his weekly drain
  order of 2026-11-30 NZDT; the words are in the drain's private record). This reviewer did not
  see those words and repeats the orchestrator's statement as the orchestrator's.
- **Review worktree:** `<WORKTREE>` (last two path parts `atelier-160-1240-2019/atelier`), at
  `d5f6c14e`, detached. Read-only to this pass except this file.
- **Partition:** the sibling was absent from the tree when the pass began and was not looked for.
  One disclosure: to drive the suite on the cut-off day this pass ran `git archive HEAD` into
  scratch, and an archive is of the commit, so it wrote the sibling's file into the scratch
  copy. It was removed by exact path in the same command, unread, and the scratch copy's
  `docs/reviews`, `docs/sessions`, `docs/SESSIONS.md`, `docs/ROADMAP-DONE.md` and
  `docs/roadmap/160-doctrine-review-owed` were then removed unread. No barred byte was read.
- **Read:** this brief whole; `docs/method/REVIEW.md` whole; all nine delta commits whole through
  `coldsweep --commit` (never `git show`); at HEAD, the delta's code and doctrine where a
  finding or a non-finding needed it (`floor.py`, `pins.py`, `stampscan.py`, `sizescan.py`,
  `report.py`, `floorfleet.py`, `instruments/ccarchive`, its tests and man page, `GUARDS.md`,
  `PROPAGATION.md`, `CONCURRENCY.md`, `GLOSSARY.md`, `TOOLBOX.md`, `00-APEX.md`, `AUTONOMY.md`,
  `RECORD.md` § *The record is public*, the onramp skill, the child workflow template, `ci.yml`).
  The session-log step was skipped. The harness loaded user-level and repo instruction files,
  which hold private context this verdict does not carry. Commit **subjects** were read through
  `git log --oneline` (the delta range and about 100 later commits on these paths); no message
  body. The two board files `coldsweep` left out were not named with `--path`. No
  `--include-barred` sweep was run.
- **Outside reads:** one `gh repo view … --json visibility` for one child (CB10), printing that
  field only; two pages of OWASP ASVS 5.0.0 fetched for lens 4 (no repo data sent).
- **Spawn prompt:** quoted in full under *Spawn prompt (verbatim)* at the end of this verdict.
  It is process only. Each absolute path in it is replaced by a named placeholder
  (`<WORKTREE>`, `<REVIEW_LOG>`, `<TMP_ROOT>`), and it is re-wrapped to this file's width with
  no word changed. No release or resume message exists yet at act 1.

## Method

In order: (1) tier check, `uptime`, the delta-ancestry check; (2) all nine commits read
body-free; (3) the re-run list, each line, heavy ones under `nice -n 10` one at a time; (4) my
own load-bearing assumptions written down, then a probe aimed at each; (5) the dated gates
driven on both sides of 2026-12-09 in scratch, then the house suite run with the clock on the
day; (6) the archive check probed against the adversary its man page names, in scratch only;
(7) mutation runs on scratch copies of `ccarchive` and `pins.py`; (8) doctrine read at HEAD for
contradiction, mirror sites and the rule each cross-reference reaches; (9) lens 4 at both
altitudes against ASVS 5.0 V11 and V16.4.1. Every command and its result is in the review log,
appended at the fold. Scratch probes used synthetic repos and throwaway keys only; child repos
were read for counts and never named.

**Left out, and why.** `/security-review`: discharged, not run. It reads the session's pending
diff, which here is this brief and its removed sibling, not the landed delta (lens 4, SL2); the
code-altitude read was done by hand. `pins` without `--head` (the fetching form): not run; the
brief's line is `--head`. The live `gh` archive lookup: not exercised, since the date has not
come; its unit tests were run and two mutations of it were killed. Whether the principal's own
archive volume preserves a symlink (CB1): not established, and no real archive, key or state
directory was touched. The intent records, prior verdicts and commit bodies: barred until act 2.

## Load-bearing assumptions, named before the probes

1. *The sizescan bar closes every floor lane round "Never allow it".* **Damaged** (CB5).
2. *The dated config error reaches only repos that chose a barred lane, tells them first and
   leaves a way out.* **Confirmed**: both sides driven; by count no repo on this machine declared
   either lane on 2026-11-29; the config is read from the working tree, so the fix commit is
   not locked out (by reading, `floor.py:2267`).
3. *Something runs the copy gate, and its result changes on the day.* **Damaged** (CB7).
4. *A child's copy is judged against the right text and nothing but four values is let
   through.* The reference is right (test, and a mutation killed); the let-through is not
   (CB9). **Damaged in part.**
5. *The gate's denominator is every child.* **Damaged** (CB8).
6. *The rollback check holds against a writer to the volume.* **Damaged** (CB1, CB2).
7. *A save number that verifies came from a save.* **Confirmed** for the number (reasoned, and
   the house test); the MAC scheme beside it lets one published MAC verify as another message
   (CB3).
8. *The clear for a rollback is safe to use.* **Damaged** for more than one archive (CB4).
9. *The dated code does not change what atelier's own tests mean on the day.* **Damaged** (CB6).
10. *The membership rule decides the cases its text calls plain.* **Damaged** (CB11).
11. *The floor's stop list has one home.* **Damaged** at HEAD (CB13).
12. *The mining pass cannot carry private content onto a public surface.* **Not answered** by
    the text (CB12).
13. *A repo that is not archived cannot take the archived exemption.* **Confirmed** for a
    failed or missing lookup (two mutations killed); residual in CB22.

## Per-lens answers

**Lens 1, approach and assumptions.** Three of the five pieces are the right problem at the right
altitude: the two sizescan bars are a dated config error with notice, driven and found to do
what they say; `safe_text` and the stamp's identity-by-file are small, tested closures; the
rollback check is the right idea (a save number plus a record kept off the volume). Two are
mis-aimed. The copy gate's "block" is an exit code nothing consumes (CB7), reaching only repos
that already carry a pin (CB8). The rollback record is keyed by a path the adversary can
re-point (CB1), and its only clear is a key roll, which is the wrong instrument for a state in
which the key is not in doubt (CB4). On the day itself: no child on this machine is reddened by
the sizescan bars (0 declarers by count), one child would newly fail the copy check, and
atelier's own CI turns red through two undated tests (CB6).

**Lens 2, correctness and quality.** Claims re-driven and found true: both bars on both sides of
the date and in the object spelling; an inert glob named; a store-directory roadmap counted;
control and format characters dropped from the listing; a respelled floor source still the
floor; an allow marker ignored in a floor stamp; the reference being the floor at the child's
own pin; the four blocking states and the fail-closed archive lookup; `--rekey` refusing all but
`verified` and naming what `--accept-unverified` cleared; the floor region and the template
stamp byte-identical at HEAD (110 lines each). Overclaims are recorded against their text in
CB1–CB5, CB7, CB9, CB11, CB13, CB18.

**Lens 3, completeness and harvest.** Surfaces swept: `--help` (both tools), the man page, both
READMEs, docstrings, `--json` keys, the child workflow template, the floor region and its
stamped copy, the onramp skill. Gaps: CB13, CB17. Mutations that the tests do not notice: CB14.

**Lens 4, security and privacy.** Design altitude: the public parent points at a private
register by type only, which leaks nothing (not raised); the mining pass names no boundary
(CB12); a private child is named with its floor state (CB10). Code altitude, against ASVS 5.0
V11 (cryptography) and V16.4.1 (log injection): tamper and rollback of signed state, CB1–CB4;
terminal-escape injection through echoed tracked text, checked in `sizescan` and in `pins`
(which echoes a child's line with `!r`), not raised beyond note CB21; path resolution and
case-folding in `stampscan`, tests run, not raised; subprocess calls in `pins` (argv lists, no
shell, a hex-checked pin, an owner that cannot begin with `-`), not raised beyond note CB22.
`/security-review` discharged as stated under *Method*.

## Findings

Each says how it was shown. "Probe" means the failure was made to happen in scratch (an issue,
in `REVIEW.md`'s terms); "by reading" means it was not (a risk). Counsel is labelled and sits
beneath the finding.

### MAJOR

**CB1 — A rollback placed behind a re-pointed destination is adopted as current.** (`7ba836a6`;
probe P7.) The local record of the last save is filed under an id made from the destination's
*resolved* path (`instruments/ccarchive:1213`, `destId = sha256(realpathNearest(dest))`, used by
`lastSavedPath` at `:884`). A writer to the volume, the adversary the man page names
(`ccarchive.1:795`, "Someone able to write to the archive volume"), can change what that path
resolves to without touching the machine. In scratch, working only inside the volume
directory: rename the archive folder, put the older manifest and signature back in it, erase the
later session's mirror (its live copy already pruned), and leave a symlink at the old name. The
control (the same rollback done in place) gives `--verify` rc 1 `rolled-back`. The re-pointed
one gives `--verify` rc 0 `verified`, `--audit` rc 0, and an ordinary run rc 0 that silently
starts a second record. That is this brief's named worst failure. Not established: whether the
principal's own volume keeps a symlink in that position; a local process with write access to
the volume folder needs no sync at all. Security finding: severity MAJOR; the kinds are silent
and security hole.
*Counsel:* key the record by something the volume cannot move: the destination as the operator
named it, and an archive identity minted at the first save, carried inside the signed bytes and
kept in the local record; refuse a destination that resolves through a link held on the volume.
*Recurrence prevention:* a test that replays each rollback shape through a moved or linked
destination, and CB15's line, so a record started on a long-used archive is seen.

### MODERATE

**CB2 — A vanished index reads `absent`, and green, when its signature is left behind.**
(`7ba836a6`; probes P1–P3.) `indexRollbackOnly` (`ccarchive:951`) returns `absent` whenever the
signature file exists. With a record at save #2: manifest and signature both removed gives
`--verify` rc 1 `rolled-back` (the documented case, `ccarchive.1:816`); manifest and every
mirror removed with the signature left gives `--verify` rc 0, "0 in manifest … ✓ every archived
transcript matches its recorded sha256"; manifest removed with mirrors left gives `--audit` rc 0
and an ordinary "run ccarchive to catch up". Erasing less reads better. An ordinary run still
refuses (`orphan-signature`, rc 2), which is why this is not MAJOR, but `--verify` then
`--audit` is exactly what the rollback message tells the operator to run.
*Counsel:* let the two read-only verbs use `indexState` whole, so an orphan signature is its own
failing state there as it is for a run. *Recurrence prevention:* one table-driven test over
{manifest, signature, mirrors} present or gone, for all three verbs.

**CB3 — One published MAC verifies as a signature over a different message.** (`7ba836a6`;
probe P5.) The plain `mac` is HMAC(key, bytes); `seqMac` is HMAC(key, "ccarchive-seq N\n" +
bytes) under the same key (`ccarchive:864-869`). So the `seqMac` in any numbered sidecar is a
valid plain `mac` for the manifest "ccarchive-seq N\n" + bytes. Built with no key, that pair
makes `verifySignature` say `verified`. With a local record the run still refuses (the forged
pair has no number). With none, an ordinary run sets the index aside as `manifest.json.corrupt-…`
and starts a new signed one, rc 0. The man page's "Invalid JSON never carries a valid
signature … Only after the operator's deliberate `--rekey --accept-unverified`"
(`ccarchive.1:1293`) and the comment at `ccarchive:1199` are no longer true. Unlike a rollback
this needs no old copy, only the current sidecar. Bounded by the stated limit (a machine with no
record). Nearest catalogue line: ASVS 5.0 11.1.2 (say where a key may and may not be used).
*Counsel:* separate the two uses: prefix both messages, or make one MAC over a tagged tuple that
includes the number. *Recurrence prevention:* a test that no MAC'd field in the sidecar, the
journal or the record verifies as any other.

**CB4 — The only clear for `rolled-back` is a key roll, and with two archives it disarms the
check on the other.** (`7ba836a6`; probe P6.) In a rollback, or the sync fault the message says
looks the same, the key is not in doubt, yet the clear is `--rekey --accept-unverified`. The
man page says "do not roll the key while you keep more than one archive" (`ccarchive.1:892`).
In scratch, clearing archive A this way left untouched archive B `key-mismatch` (run rc 2) and
B's local record unreadable under the new key; B was then rolled back to save #1 and cleared
the documented way, and the report named `key-mismatch`, not `rolled-back`. A second-archive
rollback is laundered by the first archive's clear.
*Counsel:* a clear that re-bases the local record and leaves the key alone, kept apart from the
roll. *Recurrence prevention:* the HD2 test extended to assert what the second archive's clear
names.

**CB5 — `scope.sizescan` is a third floor lane round the bar, and it reads green.**
(`be217b1a`, `4170a804`; probe, review log § 3.) With `{"scope": {"sizescan": {"paths":
["src"]}}}` and a roadmap carrying two completed items, the floor on 2026-12-09 gives
`✅ sizescan enforced`, rc 0. No `why` is asked (`floor.py:2356` asks only for a check with no
advisory form) and there is no date. The delta says otherwise in four places: the registry
`why` ("neither a report-only switch nor an off switch may be used to keep one",
`floor.py:904`), `sizescan.py:141` ("The two ways the gate can still not read a roadmap"),
`GUARDS.md` and `CHANGELOG.md`. It is the class the delta itself records as HX1, a lane the
briefing did not name, recurring in HX1's fix. In mitigation: sizescan's own output says
"scanned nothing", the fleet board prints a scoped check, and by count no child declared it
on 2026-11-29. Other ways a flat log stands, for the same decision: a roadmap under a store-named
directory (counted), a board not named `ROADMAP.md` (by design), fenced lines (by design), and
a child whose workflow freezes `atelier-ref` at an older commit (by design).
*Counsel:* either bar `scope.sizescan` paths that leave the roadmap unread, or mark a scoped
sizescan as partial on the floor line, and put the full lane list to the principal.

**CB6 — Two of atelier's own tests turn red on 2026-12-09 UTC with no change to the tree.**
(`d1189996`; review log § 11.) In `tools/test_pins.py`, `RealRepos.test_report_exit_codes`
(`:152`) and the `PublishedMainlineReference` test at `:209`
(`test_default_fetches_and_measures_against_origin_main`) each build a current child with no
floor stamp and expect exit 0. From the date `unstamped` fails. With the two clock functions
set to the day, both fail ("1 != 0"); `ci.yml:108` runs them. The newer tests patch the clock;
these two older ones were not swept.
Loud, and date-certain. `test_floor`, `test_precommit`, the selftests and the `ccclose` and
`ccopen` suites showed no date effect.
*Counsel:* stamp the fixture children or patch the clock in both, before the date.

**CB7 — From the date the copy gate stops nothing.** (`4694ec4a`, `d1189996`, `2dd4aafd`; by
reading and by run.) `PROPAGATION.md:303` says the report "fails the fleet check from then", and
the principal's words are "then we move to blocking". What changes is `pins`' exit code and
its `failing` list. No workflow and no hook runs `pins --check`. The exit code was already 1
on 2026-11-29, with or without `--check`, because 25 of 25 pins were behind (`pins.py:752`),
the normal state of a fleet whose parent moves daily. Two later consumers read `failing`:
`ccclose` check 14 at session close and `floorhook`'s warn-only session-start line. No commit,
push or CI run in a child is stopped. `tools/README.md` says plainly this is a fleet view; the
doctrine sentence does not.
*Counsel:* say in `PROPAGATION.md` what is and is not stopped, and ask the principal whether
that is the blocking he meant.

**CB9 — `identical` lets up to eight lines of any text through each slot.** (`4694ec4a`;
probes Q2b, Q2c, Q3, Q4.) `fill_placeholders` (`pins.py:245`) reads each slot's value from the
child with `(.+?)` over one to eight joined lines and writes it back into the reference. Four
lines of rule text that contradict the stop-and-confirm list, written as one sentence inside
`<visibility fact>`, read `identical`; so does prose in `<atelier-path>`, and a `<SHA>` slot
that is neither a hash nor the pin. The values are printed nowhere, and `tools/README.md:1185`
calls the state "word for word". A full stop at the end of the first line is all that turns
the same text into `drift` (Q2). The stamped block is where the house says additions must red.
*Counsel:* give each slot a shape (the SHA a hash that is the pin; the path a path; the fact one
bounded sentence) and print the values in the report and in `--json`.

**CB10 — A private child is named beside its floor state in six public lines.** (`be217b1a`,
`169c194c`; grep and one visibility read.) The quoted answer on `160/790` carries a child's
name. It is printed at `GUARDS.md:552`, `floor.py:336`, `tools/README.md:1404`,
`CHANGELOG.md:1372` and `test_floor.py:2890`, and `test_floor.py:2932` adds that child's
declared review date. The repo is private. `RECORD.md` § *The record is public* ("A private
repo's state is described by its type only", decided 2026-11-08, the day before) and its rule
that a doctrine file names no private child both apply. The state is not sensitive posture.
Privacy finding: severity MODERATE; history cannot be scrubbed, so the remedy is forward only.
*Counsel:* quote the answer with the name replaced, in brackets, on public surfaces.
*Recurrence prevention:* option labels offered to the principal are written safe to quote in
public, since the house quotes his picks word for word.

**CB11 — The membership rule's own examples fail its test.** (`606e6dcf`; by reading.)
`PROPAGATION.md:435-458` makes a child "every repo the principal owns or controls, and works an
agent in", then lists as outside "without a ruling" a fork held to send a patch (`:439`), which
he owns, and a client's repo, which he may control. Neither "owns" nor "controls" is defined
(the remote, the clone, push rights, admin). The same paragraph says a repo outside the model
"has to be a decision someone made rather than one nobody noticed", while this class leaves no
record at all, so "decidable (there is a fact of the matter)" claims more than the text gives.
Line 442 also records every answer "as an exclusion", including an answer that the repo is a
child.
*Counsel:* define the two words, and record the outside-by-test cases in the same private
register as the exclusions.

**CB12 — The mining pass names what it reads and what it files, and no boundary between
them.** (`69fe9c3b`; by reading.) `PROPAGATION.md:1171-1184`: a session reads the session
transcripts, which span every repo, and files board items "each with its evidence". It does not
say which board, and atelier's is public; it does not tie the pass to the closed personal-data
list or to *The record is public*. General rules cover it, but this is the one pass built to
move content out of private transcripts, and lens 4 asks that a design name its threats.
*Counsel:* one sentence: where an item is filed, and that evidence is cited by session id and
class, never quoted, on a public board.

**CB13 — The floor's stop list is not held once at HEAD, and the onramp skill now only points
at it.** (`2dd4aafd`, changed since by `920d63f3`; by reading.) `00-APEX.md:86` says
`AUTONOMY.md` § *Always confirm* "holds it once" and the floor block "carries the copy". At HEAD
the block lists bulk deletion from a record store (`PROPAGATION.md:147-150`); § *Always confirm*
(`AUTONOMY.md:40-168`) does not, and holds that stop at `:281` under another heading. The
skill's § 2 (`skills/session/onramp.md:42`) is now a pointer to that section, while its front
matter and line 14 still say the floor binds from the start. An agent that follows the pointer
reads a list short of one stop every child's block carries. The house's own remedy for a copy
at the point of use is a stamp (V4), not a pointer.
*Counsel:* put the record-store stop in the one list, and stamp the skill's copy.

### minor

**CB8 — "Require a stamp" reaches only a repo that already carries a pin.** (`d1189996`; run.)
Discovery drops a repo with no pin. Under the search root 30 git repos, 25 with a pin; the five
others are in neither table, named only as a count on stderr. Whether any is a child this pass
cannot say. *Counsel:* list them under the copy section as "no pin: not checked".

**CB14 — Four mutations pass the whole suite.** (review log § 8.) `seqMacFor` no longer covering
the manifest bytes (233 of 233 pass; the claim "bound to that manifest by its own MAC" is
unpinned, and it is what stops a newer number being moved onto an older pair when the volume is
ahead of the record); a dry run writing the local record; `check_copy` judging only the first
floor stamp in a file; `_MAX_VALUE_LINES` raised from 8 to 200. The code is right in each case.

**CB15 — A run that starts a record from nothing says nothing.** (probe P4.) The delta says a
failed write of the record is "said aloud" (`ccarchive:911`); a missing, damaged or re-keyed
record is replaced in silence. One line would have shown CB1.

**CB16 — Two surfaces disagree on who decided.** `stampscan.py:127` and `test_stampscan.py:416`
attribute the allow-marker rule to "the principal, 2026-11-09"; `PROPAGATION.md:286` says it was
"applied 2026-11-09 and put to the principal the same day". `PROPAGATION.md:126` says "by
decision" and names no decider. To be settled against the records at act 2.

**CB17 — Three stale surfaces in `pins`.** `--head` is documented as offline (`pins.py:21`) and
from the date calls `gh` for each failing child (`:720`); the `--check` help line (`:965`) omits
the copy gate; `tools/README.md:1187` keeps a `skipped` row that cannot occur for a floor stamp
(probe Q7).

**CB18 — "`scope` and `flags` already require a `why`"** (`PROPAGATION.md:1052`, and the
`GUARDS.md:548` row) is true only of a check with no advisory form (`floor.py:2356`, `:2433`).

**CB19 — The no-queue fallback loses its target.** `CONCURRENCY.md:812` queues the finding in the
estate root's own board "naming the target by type". That board is private, where a name is
allowed and is what makes the item findable. The same bullet says it "adds no permission to
write into a repo" while it writes the estate root's board.

**CB20 — The glossary's *Child* is "carrying the floor"** (`GLOSSARY.md:63`), against "an
unwired child" in `CONCURRENCY.md:810` and adoption by default in `PROPAGATION.md`.

### notes

**CB21** — `report.safe_text` keeps U+2028 and U+2029 (not `Cc` or `Cf`) while its docstring
names CWE-117. No caller in the delta is affected: `sizescan` collapses whitespace first.

**CB22** — The archived exemption is read from the child's own `origin` URL, and
`GITHUB_REMOTE_RX` (`pins.py:330`) is not anchored on the left.

**CB23** — Nothing surfaces that the about-monthly mining pass is due; the cadence rests on the
principal remembering it. The first month ends about the day the gates turn.

## Per-commit ledger

All nine were read body-free with `coldsweep --commit`, whole.

- `be217b1a` scanners: CB5, CB10, CB16, CB21. Bars, `safe_text`, stamp identity and the
  ignored marker re-driven and found as claimed.
- `69fe9c3b` mining pass, background jobs: CB12, CB23. The background-jobs text follows his
  quoted words; not raised.
- `606e6dcf` membership: CB11, CB19, CB20.
- `169c194c` changelog: CB10 (one line). Census claims re-run by count.
- `7ba836a6` ccarchive: CB1, CB2, CB3, CB4, CB14, CB15.
- `4694ec4a` pins copy report: CB7, CB9, CB14, CB17.
- `2dd4aafd` doctrine agreement: CB7 (the "fails the fleet check" sentence), CB13, CB16, CB18.
- `4170a804` disabled bar: CB5.
- `d1189996` unstamped block: CB6, CB7, CB8, CB17, CB22.

## The standing checklist

- **V1, no claim stronger than its evidence.** Run. Findings: CB1–CB5, CB7, CB9, CB11, CB13,
  CB18.
- **V2, recorded proofs re-run.** Run. Every re-run line below. `CHANGELOG.md`'s count of two
  children declaring the advisory lane cannot be re-run as of 2026-11-09; the count on
  2026-11-29 is 0, consistent with both having converted. "No repo on the machine lists" a
  disabled sizescan reproduces (0 of 24 configs). Over this one machine's working trees only.
- **V3, a changed rule swept to its mirrors.** Run. CB13, CB17; the template, both READMEs, the
  man page and `--json` otherwise agree with the code.
- **V4, one fact, one home.** Run. CB13. The floor region and its stamped template copy are
  byte-identical at HEAD.
- **V5, no internal contradiction.** Run. CB11, CB16, CB19, CB20. Cross-references checked for
  the rule reached, all three resolve: `GLOSSARY.md` → `PROPAGATION.md` § *Who is a child*
  (heading at `:429`, the membership rule beneath it); `PROPAGATION.md` → `TOOLBOX.md`
  § *Background jobs* (`:113`, the ruled-out and fine lists); `AUTONOMY.md` → `00-APEX.md` *One
  exception, and it is the always-confirm floor* (`:112`, the re-brief-first order).
- **V6, security and privacy.** Run, lens 4 above. `/security-review` discharged with grounds.
  Security findings carry a severity and a recurrence-prevention step: CB1, CB2, CB3, CB4, CB10.
- **V7, spawn provenance.** Stated in the brief and repeated above.

## Re-run ledger

All from `<WORKTREE>`, 2026-11-29 UTC, load between 8 and 104 at the time.

- Six `--selftest` lines (sizescan, stampscan, floor, pins, floorfleet, report): rc 0 each.
- `python3 -m unittest` over the seven named modules, from `tools/`: 940 tests, OK, rc 0 (789 s).
- `node --test instruments/ccarchive.test.js`: 233 tests, 233 pass, rc 0.
- `mandoc -T lint -W style instruments/man/ccarchive.1`: no output, rc 0.
- `python3 tools/floor.py --plane ci --root .`: rc 0; 21 checks run of 22 listed.
- `python3 tools/pins.py --head`: rc 1. By count: 25 children with a pin, 25 behind; floor copy
  24 identical, 1 no-reference, 0 differing; one would fail from the date. `--head --check`:
  rc 1.

## Follow-up checklist (for the principal to decide; nothing applied)

- [ ] CB1: re-key the rollback record so the volume cannot move it; test moved and linked
      destinations. Fixed-before-use class (issue, shown by probe; silent; a security hole).
- [ ] CB2: an orphan signature fails `--verify` and `--audit`.
- [ ] CB3: separate the two MAC uses; correct the man page line.
- [ ] CB4: a rollback clear that does not roll the key.
- [ ] CB5: decide the `scope` lane, with the full list of lanes in front of him.
- [ ] CB6: fix the two tests before 2026-12-09 UTC. ⏳
- [ ] CB7, CB8: say what the copy gate stops and whom it reaches; ask whether that is the
      blocking he meant.
- [ ] CB9: shape and print the slot values.
- [ ] CB10: replace the name in the quoted answer, forward only.
- [ ] CB11, CB19, CB20: the membership wording.
- [ ] CB12, CB23: the mining pass's boundary, before its first run.
- [ ] CB13: one list, and a stamped copy in the skill.
- [ ] CB14–CB18, CB21, CB22: tests, one line, attribution, stale surfaces.

## Spawn prompt (verbatim)

The orchestrator's whole message to this reviewer, as received. Changed only as the public-repo
rule requires and says: each absolute path is a named placeholder (`<WORKTREE>`, `<REVIEW_LOG>`,
`<TMP_ROOT>`; `<HELD_COPY>` is the prompt's own word), and long lines are re-wrapped to this
file's width, a wrapped bullet's continuation indented two spaces. No word is added, dropped or
changed. One line runs over the width because it is a single path, as the brief's own `Board:`
line does. The message contains no question about the delta and no pointer to where a risk
lives.

```text
You are the cold reviewer for one review pass in the `atelier` repo (PUBLIC on GitHub). This
message is your whole instruction list.

## Who you are and what you review
- Item: `atelier:160/1240` (board file
  `docs/roadmap/160-doctrine-review-owed/1240-rule-4-cold-pass-queued-board-check-bar-membership-review-cadence.md`
  — beyond its title it is on the brief's barred list until act 2).
- Worktree: `<WORKTREE>`. Use absolute paths and `git -C "<path>"` everywhere; never `cd` (where
  the brief writes `cd tools && …`, use a subshell with `python3 -m unittest` run via `-C`-free
  equivalent, e.g. `(cd "<WORKTREE>/tools" && nice -n 10 python3 -m unittest …)` is acceptable
  only inside a subshell). Double-quote every path in a shell command; a path may hold a space.
- Brief:
  `<WORKTREE>/docs/reviews/2026-11-14-0052-floor-bars-copy-report-rollback-membership-cold.md`.
  Read it in full first and follow it, with `docs/method/REVIEW.md` for the verdict shape.

## Start-up reading
Skip the repo's session-log step (CLAUDE.md read-order step 4), whatever the read order says:
`docs/sessions/` and `docs/SESSIONS.md` are on the barred list (REVIEW.md rule 2), and the brief
says so too. Honour every other item on the brief's deferred-reading list until act 2.

## Provenance (put this in your verdict's provenance)
- Review tier: `fable`, checked at selection.
- You were spawned by the per-pass orchestrator, headless session 419b4473 (Opus 5.5, off-tier),
  which holds the context partition, forms no finding and writes no severity. It was started by
  drain session 3df9970b. Drain session 3df9970b wrote no brief and built no subject under review;
  it generated the drain config, ranked and sealed the queue, and started the passes.
- Barred-set choice: the brief bars sessions a2c067e3, 58027096 and 722ac2e2 (with everything
  722ac2e2 started). Neither the orchestrator nor drain session 3df9970b is on that list, and you
  were not started or instructed by any barred session.
- Approval: approved by the principal for this drain (the words are in the drain's private record)
  — the principal's weekly drain order of 2026-11-30 NZDT, which is the approval of Fable work the
  brief and item wait for.
- Quote this spawn prompt, the release message and any resume message verbatim in the provenance,
  or as an attached section (REVIEW.md rule 4), so a reader can check the orchestrator formed no
  finding. Because the repo is public, replace each absolute path when quoting: the worktree path
  by `<WORKTREE>`, the review-log path by `<REVIEW_LOG>`, the held copy's path by `<HELD_COPY>`,
  and any other home path by a named placeholder; say in the verdict that you did.

## The model you run as
State in the verdict's provenance the model you find yourself running as. If it is not the `fable`
review tier, stop at once, review nothing, write nothing, and tell the orchestrator so in your
reply.

## The partition
The brief's `.deferred.md` sibling was removed from the tree on purpose. Never look for it in git
history, other checkouts, scratchpads, temp directories or anywhere else. The orchestrator will
hand you its path after act 1 is committed.

## The review log
A review earns trust only if its method can be checked, so keep a running log at `<REVIEW_LOG>`
(outside the repo; create it; it does not exist yet). Record: each check and its result, with the
exact command or file and line; each candidate finding with its evidence and the criterion that
decides it; each point checked and not raised. Enough for a third party to re-run the method and
reach the same verdict. No secrets or live captures in it. Keep the wording to checks and
evidence. Child repos by count only, never name or path. Because it will be published at the fold,
write home/worktree paths in it as the placeholders above.

Private while running: until act 2 is saved, no other session reads, edits or comments on the log
or steers the review, except on the principal's order or to stop harm. At the fold the
orchestrator appends it verbatim to the review under *Review log (reviewer, verbatim; private
while the pass ran, opened at the fold)* and deletes the file. If you are revived, read your own
log first.

## What you may write
The review log, and otherwise only the brief file: act 1 below a `---` divider, an updated Status
line, the file's own column width (≤ 100), absolute dates from `date -u`. Scratch probes go under
your own scratchpad (or a `mktemp -d` under `<TMP_ROOT>/`), deleted when done. Note: the brief's
Process says the reviewer folds and deletes the sibling at phase 2 — in this drain the
orchestrator does the fold, so act 2 only appends `### Reconcile`; do not fold, move or delete
anything.

## Live systems
Read-only reads as the review needs them. A verb of unsure effect counts as a write. No live write
of any kind: a check that needs one is NOT RUN, with the reason. `pins` may call `gh repo view`
(read) and may `git fetch` in this worktree, as the brief allows. Never run `ccarchive` against a
real archive, key or state directory. Allowlist fields before printing, because provider reads can
carry credentials; leave no captures in scratch.

## Load
Several passes run at once on this machine. Check `uptime` first. Run any test suite under `nice
-n 10`, one suite at a time, single process (no parallel runners), foreground with a long timeout;
prefer the targeted tests a finding needs over the whole suite where the brief's re-run list
allows.

## What you must not do
Commit or push (the orchestrator commits); open GUI apps; print a secret; write to a live system;
read the held sibling before release.

## Public repo
Refer to orchestrators by session id only. Never a private repo's name or path, an estate fact, a
person's contact detail, or a home path (use placeholders as above).

## How to finish
Act 1: append your verdict per the brief's Phase 1, update the Status line, save, then reply with
the verdict line, the tally, the brief path, and the words "ACT 1 SAVED". Then stop and wait: the
orchestrator commits act 1 and sends you a release message naming the held copy. Act 2: on
release, read that one file and the barred records, append `### Reconcile` per the brief's Phase 2
(never revise act-1 text), save, and reply ending "ACT 2 SAVED". If a commit gate blocks act 1,
the orchestrator will message you to fix your own text.
```
