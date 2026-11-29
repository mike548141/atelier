# Cold pass — the board-check bar, the rule-copy report, the archive's rollback check, membership and the transcript review

**Board:** `docs/roadmap/160-doctrine-review-owed/1240-rule-4-cold-pass-queued-board-check-bar-membership-review-cadence.md`
**Status:** RUN. Act 1 written 2026-11-29 UTC; act 2 (reconcile) written and the sibling
folded 2026-11-29 UTC. Verdict: **FAIL**, 1 MAJOR, 12 MODERATE, 10 minor, 3 notes
(`CB1`–`CB26`; act 1 held 1/11/8/3, `CB1`–`CB23`, and reconcile added `CB24`–`CB26`); all
findings are the principal's to decide. Run on the Fable tier by a fresh reviewer under
orchestrator session `419b4473` (off-tier; forms no finding, writes no severity), in the
principal's drain. Brief written 2026-11-14 UTC by session `a2c067e3`, a headless Opus 5.5
brief-writer.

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
(a held-back file, now folded verbatim at the end of this file below the verdict; by count:
20 questions, 6 facts), every item under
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

### Reconcile

*Act 2, written 2026-11-29 UTC, after act 1 landed unrevised as commit `6f23fbf2`. No act-1
text above is changed. Findings formed here are marked as formed at reconcile.*

**Overall, restated: FAIL — 1 MAJOR, 12 MODERATE, 10 minor, 3 notes (26 findings).** No act-1
severity moved. Three findings were formed at reconcile: CB24 (MODERATE), CB25 and CB26 (minor).

#### Provenance for act 2

- Before opening anything: `git show 6f23fbf2:<this file>` compared with the working file,
  identical; the tree otherwise showed only the sibling's removal.
- Read at act 2: the held sibling whole (20 questions, 6 facts); the board item `160/1240`;
  the intent records `160/790`, `160/020`, `160/670`, `160/340`, `200/030` whole; `420/030`
  whole; the applied and answer lines of `160/290`, `160/230`, `160/270`, `160/310`, `020/215`
  and `310/130`; the ruling round's session record
  (`docs/sessions/2026-11-08-1059-ruling-round-722a.md`) whole; from three prior verdicts only
  the parts a finding needed (HD1–HD16 headings and HD1–HD3 in the archive verdict; CM1–CM2 in
  the membership verdict; HX1, its assumption 4 and FV3–FV10 in the sizescan and
  floor-verbatim verdicts); all nine delta commit bodies. No transcript was read.
- A usage limit cut the pass at about 22:06 UTC, during act 2 and before any reconcile text was
  written. On resume the reviewer read its own log, confirmed the brief still equalled
  `6f23fbf2`, and carried on. The release and resume messages are quoted below, each absolute
  path replaced by a named placeholder (`<HELD_COPY>`, `<REVIEW_LOG>`) and re-wrapped to this
  file's width with no word changed. Both are process only.
- The orchestrator does the fold; this reviewer moved and deleted nothing.

```text
RELEASE for act 2 of atelier:160/1240: act 1 is committed and landed on the mainline unrevised
(commit 6f23fbf2). Act 2 may now read this one held file: <HELD_COPY> — and, as the brief's
Phase 2 allows, the barred records and the delta's commit bodies. Append `### Reconcile` beneath
your verdict in the brief file only, per the brief's Phase 2; never revise act-1 text. Do not
fold, move or delete the sibling or anything else: the orchestrator (session 419b4473) does the
fold. Keep your review log at the same path. This release message goes into your verdict's
provenance verbatim, with each absolute path replaced by a named placeholder (<HELD_COPY> for
the held file). Reply ending "ACT 2 SAVED".
```

```text
RESUME for act 2 of atelier:160/1240: the weekly usage limit cut you off at 22:06Z during act 2,
after ACT 1 SAVED and after the release; any turn you had in flight was lost. The budget has
reset and the principal has said, verbatim: "We hit the weekly budget limit - pick up where you
left off." That covers finishing this pass only. Read your own review log first (<REVIEW_LOG>),
then check the brief file's current state, and carry on from your own transcript: finish
`### Reconcile` beneath your verdict per the brief's Phase 2, never revising act-1 text, and do
not fold, move or delete anything (the orchestrator, session 419b4473, folds). Same rules as
before (Load, Live systems, public-repo placeholders). This resume message goes into your
verdict's provenance verbatim alongside the spawn prompt and the release message, with each
absolute path replaced by a named placeholder (<REVIEW_LOG> here). Reply ending "ACT 2 SAVED".
```

#### Against the sibling's questions

- **Q1, Q4 (can the record be silently reset; the adversary's boundary).** Yes: CB15 (a record
  started from nothing is silent) and CB1 (the volume writer can make the machine look for a
  different record). A second machine with no record adopts in silence, as the man page says.
  The stated boundary, a writer to the volume and not the machine, is the right one; the
  delta does not hold it (CB1, CB2).
- **Q2, Q7 (does the own-pin comparison hide drift).** No. Staleness is the pin table's lane,
  and each row says "floor moved since the pin" (20 of 25 rows on 2026-11-29); the doctrine
  says "verbatim at its pin, not at today's text". Q7's last part, text in a placeholder slot
  that changes a rule's meaning, is CB9, reached independently at act 1.
- **Q3, Q11 (what goes red on 2026-12-09, by count).** Child repos, sizescan bars: none (0
  declarers of either lane among 24 configs). Child repos, copy check: one, a pin with no
  floor text, the same single case the brief-writer saw on 2026-11-14. atelier itself: two
  tests in its own CI (CB6). The floor was not run over each child; the config census
  answers the question for the two bars, since only a declaring config changes on the date.
- **Q5 (what the clear leaves behind).** Probed at act 2. After a rollback is cleared with
  `--rekey --accept-unverified` the record and the sidecar hold a new number (3 after 2), a
  later `--verify` and `--audit` exit 0, and no file on the volume or in the state directory
  says a clear happened. **CB25, formed at reconcile**, below.
- **Q6 (a number that does not check).** Edited in place, or stripped, with a record:
  `rolled-back` (`unnumbered`). Stripped with no record: verified and adopted, the stated
  limit. A number far ahead cannot be made without the key. Not raised.
- **Q8, Q9 (who runs the gate; can the child fix it).** CB7, independently. The brief-writer's
  held fact (no `pins --check` in either workflows folder) matches. Each blocking state has a
  child-side fix; the one live case is cleared by a pin bump.
- **Q10 (the archive exemption).** Fail-closed, two mutations killed; the remote is the
  child's own and the pattern is unanchored (CB22); no argument can reach `gh`.
- **Q12 (is the gate the property he ruled on).** Not examined at act 1, and it should have
  been: `sizescan.py`'s docstring already said the gate enforces the board's design, and the
  claim was not driven. **CB24, formed at reconcile**, below.
- **Q13 ("a specific never beats the general").** One sentence in `GUARDS.md`, given as the
  reason for this bar and attributed to nobody. Not written as a standing rule. Not raised;
  if it is meant to bind future cases it needs his word.
- **Q14 (an end-dated `disabled.sizescan` after the date).** Driven at act 1: the bar's config
  error wins on 2026-12-09 whatever `review-by` says. Not raised.
- **Q15 (floor identity across filesystems).** A case-variant `source=` is the floor on a
  case-insensitive disk and a `missing-source` error on a case-sensitive one; neither is a
  green over a narrowed floor. `.stampscanignore` is the same skip one level up, and the docs
  name it as the lane left. Not raised.
- **Q16 (`safe_text` elsewhere).** `160/790` records no ruling on the other scanners. At HEAD
  five more modules call it (later commits). The residual at delta time was stated, not
  ruled. Not raised beyond CB21.
- **Q17 (membership).** CB11, independently. The fork example is the earlier reviewer's own
  (CM1, "a fork held to send a patch"), applied as written; the finding stands as a question
  for the principal on what "own" covers.
- **Q18 (the mining pass).** CB12 and CB23, independently.
- **Q19 (the copy and its sources).** Byte-identical at HEAD. The plugin's root is the repo
  root, so `docs/method/AUTONOMY.md` ships with the skill and the pointer resolves. CB13
  stands for the reason given there.
- **Q20 (the `.sizescanignore` comment).** Re-driven at act 2 with a real linked worktree
  under `.claude/worktrees/` carrying a completed item: `sizescan --check` clean, with the
  `.gitignore` entry and with it removed. The comment's claim holds.

The sibling's held facts agree with act 1's re-runs. The seven modules were 835 tests on
2026-11-14 and 940 on 2026-11-29, both OK; `pins --head` exit 1 both times.

#### Against the records and the author's account

- **CB1–CB4.** `160/670` says only HD1–HD3 were approved. None of HD4–HD16 (non-goals) is the
  subject of these findings. HD1's counsel offered "`--rekey`, or a named flag" for the
  clear; the delta took `--rekey`, and HD2 was applied "by the narrower option" (words in the
  man page). CB4 is where those two choices meet. The commit body names the adversary as
  "someone with write access to the iCloud folder, or … a sync fault", which is CB1's.
- **CB5.** Neither `160/790` nor `160/340` mentions `scope`. The earlier sizescan verdict
  found the advisory lane unnamed in the briefing (HX1); the briefing for "Bar both" then
  named a second lane and, on the record, not this third one. Stands, and see CB24.
- **CB7, CB8.** `160/340` gives option 2 as "block any repo whose copy differs", and his
  words as "then we move to blocking". The record's applied line says "report-only until
  2026-12-09, then blocking". Nothing in the records says what is blocked. Stands.
- **CB10.** The body of `be217b1a` repeats the quoted answer with the name, so the join is in
  git history as well as in the six lines. Forward-only remedy unchanged.
- **CB11.** His answer was "Own or control"; the record adds "with exclusions listed
  privately". The examples are from CM1. Stands.
- **CB12.** `200/030` records the approved option as act 1 read it, with no board named. His
  words on a cloud schedule were a question ("I dont' think cloud would work as it cant
  access things like transcripts?"); the doctrine states it as a fact. See CB26.
- **CB13.** The pointer is the "thin-anchor option" for AK2 and RR8. See CB26 on the record.
- **CB16, sharpened.** The session record says: "A worker applied one change he had not been
  asked about (a marker inside a floor stamp) … Disclosed and put to him; he confirmed it",
  and `160/340` records the confirmation as part of "Bar both". So `stampscan.py:127` named
  the principal as the source before he had been asked, and `PROPAGATION.md:286` was never
  brought up to his confirmation. On "by decision" (`PROPAGATION.md:126`): `160/310` says the
  narrower option was taken and is "**his to confirm**". The doctrine reads as settled; the
  record says it is not.
- **"Bar both".** `tools/README.md` says he was "asked whether to bar both lanes". On the
  record the two things barred were the allow-marker in a floor stamp and `disabled` on the
  board check, not the advisory and disabled lanes. A small misdescription; folded into CB16.
- **The date on the sizescan bars.** His answers carry no date for them; 2026-12-09 is the
  applier's month of notice, matched to the copy report's. The config error's "(the
  principal's ruling, 2026-11-09)" is about the bar. Not raised.
- **Commit-body claims.** Each code commit says its new tests fail before and pass after; not
  re-run as stated. `4694ec4a`'s "only drift ever blocks" was superseded by `d1189996`.

#### Findings formed at reconcile

**CB24 — MODERATE — formed at reconcile (sibling Q12). The barred check does not enforce what
the bar is said to protect.** `160/790` holds the principal's correction of 2026-11-09 in his
own words: he does not want the board "to be a single file", but a "tiered multi file design"
with detail in child files. The delta then says, in the config error a child will read, in
`GUARDS.md:552`, the registry, the README, the changelog and the commit body, that sizescan
"enforces the board's design, the main board a short list with each item's detail in its own
file". By probe it does not. A single-file roadmap of 604 lines, forty open items with twelve
lines of detail inline under each, passes: `✅ sizescan enforced`, and `✅ board enforced`
("not in scope — no docs/roadmap/ directory"), floor rc 0 with the clock on 2026-12-09. A split
board whose index holds one completed line fails. The gate tests for completed items on a file
named `ROADMAP.md`; the earlier verdict said as much (its assumption 4, "narrower than the
ruling's words"). The config error itself offers "harvest the completed items" as the
alternative to splitting, which keeps the single file. So after the date a child can remove
its entry, harvest, stay on one file and read green, and nothing on the floor checks the design
he asked for. His answer "Bar it" stands as his word; it was taken on a briefing that called
this "the board-design check". An issue, shown by probe; the kind is silent. *Why not MAJOR:*
no data or safety rests on it, and the remedy is a decision, not a repair.
*Counsel:* tell him plainly what the gate checks, and ask whether he wants a check for the
design itself (the `board` check already knows whether a split board exists) or the wording
brought down to what is checked. CB5's list of lanes belongs in the same ask.

**CB25 — minor — formed at reconcile (sibling Q5). The deliberate clear leaves no trace.**
After `--rekey --accept-unverified` on a rolled-back index, with the erased session's mirror
and live copy both gone, a later `--verify` and `--audit` exit 0 and nothing durable says that
an unverified index was accepted, when, or from which state. The report of that one command is
the only record. *Counsel:* keep the cleared state and its time in the local record and show
it on `--verify`.

**CB26 — minor — formed at reconcile. Three applications carry no word of his on their item,
and two attributions reach past his words.** `2dd4aafd` changed the floor region every child
inlines (AK1, AK3), made the skill a pointer (AK2, RR8), and rewrote the apex and `AUTONOMY.md`
(RR1, RR12); `160/290` and `160/230` say "applied 2026-11-09" and quote no answer, and
`310/130` likewise. The session record speaks of lists approved in bulk; if these were among
them the items do not say so, and rule 3 puts the decision with him. Separately, the delta
attributes the blocking of `no-reference` and `malformed` to "Require a stamp by 9 Dec", which
the record reads as "a live child with no stamp"; the one child that would fail on 2026-11-29
is in a state his words did not name. And his question about a cloud schedule is written into
doctrine as a fact. *Counsel:* put each to him once, and record his word on the item.

#### Follow-ups added at reconcile

- [ ] CB24: one ask, with CB5: what the gate checks, and whether the design itself gets a check.
- [ ] CB25: record the clear.
- [ ] CB26, CB16: his confirmation on HF8 and on the three applied sets; correct the two
      attributions and `PROPAGATION.md:286`.

---

## Deferred sibling, folded below the verdict (orchestrator, 2026-11-29)

The brief's held-back sibling,
`2026-11-14-0052-floor-bars-copy-report-rollback-membership-cold.deferred.md`, written
2026-11-14 UTC by the brief-writer, session `a2c067e3`. It was held outside the tree, in a
user-local store, from before the reviewer was spawned until act 1 was committed (`6f23fbf2`),
then released to the reviewer for act 2. Orchestrator session `419b4473` folds it here verbatim,
unedited, and removes the separate file; the brief's pointer to it above now points here.

# Held back — the board-check bar, the rule-copy report, the rollback check, membership, the transcript review

Opened only once the reviewer's own findings are durably written (`REVIEW.md` rule 1). A floor,
never a fence. Written by the brief-writer, session `a2c067e3`, which did not author the delta.

## The pointer's own questions

1. Can the rollback record be silently reset?
2. Does comparing a child to its own pin hide real drift?
3. What goes red on 2026-12-09?

## The brief-writer's questions

4. **The rollback record.** "A machine with no record … simply starts one", and "a volume ahead of
   the record … is adopted". Deleting or losing the 0600 record beside the key resets the check
   with no message. A second machine sharing the same synced archive has no record of the first's
   saves. Is the stated adversary (a writer to the volume, not the machine) the right boundary, and
   does any surface tell the user a record was started rather than continued?
5. `--rekey --accept-unverified` "is the deliberate clear" for `rolled-back`. After it, what does
   the record hold: the rolled-back save number or a new one? Is the clear itself recorded anywhere
   that a later `--audit` can see, or does the archive then read as sound with no trace?
6. "A number that does not check is never believed": drive a save number edited in place, a
   signature file with the number stripped (does it read as a pre-check archive and start a
   record?), and a number far ahead of the record (adopted, then every honest save is "behind").
7. **Comparing to the child's own pin.** A child that never bumps its pin compares clean against
   the text it copied, however far the floor has moved since. Is that drift hidden, or reported by
   the pin-staleness lane? Is the copy check then a test of the copy's fidelity only, and does the
   doctrine say so plainly? The four placeholders are "put back" before comparing: can a child
   carry text in a placeholder slot that changes a rule's meaning?
8. **Who runs the blocking gate.** `pins --check` is the "fleet check" that fails from 2026-12-09.
   Which CI job, hook or session start runs it? If nothing does, the "blocking" date blocks no
   commit and no merge; say what actually happens on the day.
9. `pins --check` already exits 1 for a stale pin. During a pin-bump sweep, does the copy gate add a
   failure a child can fix on its own, as the doctrine says ("each has a fix the child can make"),
   or one that only a parent-side change can clear (a pin to a commit with no floor text)?
10. **The archive exemption.** `gh repo view` runs from the date, for a child that would fail. In a
    run with no `gh` auth or no network the child "is not exempt": fail-closed, as wanted? Is the
    owner/name parsed from the child's remote, and can a crafted remote URL make it query a
    different repo, or pass an argument to `gh`?
11. **What goes red on 2026-12-09, by count.** Patch the dates (`floor._today`, `pins._utc_today`)
    in a scratch copy and run the floor over each child read-only, and `pins` over the fleet. How
    many children red, on which check, and does each red line say what to do? The `CHANGELOG.md`
    says two children declare `advisory.sizescan` and none lists `disabled`; re-count.
12. **The bar's grounds.** The principal clarified that *"Never allow it"* was about a single-file
    board (detail in child files, synopsis in the main board). `sizescan`'s cold-content gate
    flags completed `[x]` items on a hot-path roadmap. Are those the same property? Could a
    single-file board pass `sizescan` clean, or a multi-file board fail it? If they differ, the bar
    removes a lowering from a check that does not enforce what he said.
13. "A specific 'never' beats the general 'declared and expiring'" is new precedence doctrine. Is it
    grounded beyond this one case, and does it now bind every future "never" by default?
14. `06248fba` (after this delta) gave `disabled` an end date across the floor. Does that general
    rule and `DISABLED_BARRED_FROM` agree on a `disabled.sizescan` entry with an end date after
    2026-12-09? Which message wins?
15. **stampscan's floor identity.** Resolution by file: case-folding "where the filesystem agrees"
    differs between a case-insensitive laptop and Linux CI. Does a case-variant `source=` pass on
    one and red on the other? A symlink to the floor file? A `source=` that resolves outside the
    root? And the ignored allow-marker: is `.stampscanignore` (a whole-file skip, still open) the
    same bypass one level up?
16. `report.safe_text` covers one listing; "the other scanners that echo tracked text still do not
    use it". Which ones echo tracked text into a terminal or CI log, and is that an accepted
    residual anyone ruled on, or a known injection path left open?
17. **Membership.** "Owns or controls": is "control" defined anywhere? A client's repo "worked under
    the client's rules" is said to be outside, yet the principal may administer it. Exclusions live
    in "the estate root's private records": can a child, a reviewer or a tool check an exclusion
    exists, or is "decidable" true only for whoever can read the private record?
18. **The mining pass.** It reads every transcript and files board items. Into which repo's board?
    If any land in a public repo, what stops transcript content (private context, other repos'
    names, secrets pasted into sessions) from crossing over? Is "about monthly, on his word" a
    cadence anything tracks, or a statement no check can see kept?
19. **The floor copy and its sources.** `2dd4aafd` changed the floor region and the template stamp
    together. Run `stampscan` on the template; confirm byte-identity at HEAD, after the later
    commits. The onramp skill is now a pointer to `AUTONOMY.md`: is `AUTONOMY.md` bundled where the
    plugin installs, so the pointer resolves for an adopter with no atelier checkout?
20. The `.sizescanignore` comment now says the real protection against a sibling's nested worktree
    is `.gitignore` plus the walk's prune of directories carrying a `.git` file. Re-drive both with
    a nested worktree in a scratch clone.

## Facts held back

- **Re-run lines, 2026-11-14 UTC, machine load about 6 at the start, run from the worktree root
  (the `cd tools` line from `tools/`).** `python3` was 3.14.6. Every `--selftest` exit 0; the seven
  test modules, 835 tests in about 352 s, OK, exit 0; `ccarchive.test.js` 233 tests, 233 pass,
  exit 0; `mandoc -T lint -W style` exit 0; `floor.py --plane ci --root .` exit 0, `sizescan`
  enforced and clean, with `pathscan` warn-only findings.
- **`pins --head`:** exit 1 (stale pins, the pre-existing lane, while a pin-bump sweep was running
  in other sessions). Its floor-copy section: 0 of 22 copies differ; 1 more cannot be compared (a
  pin with no floor region) and "would fail from 2026-12-09 unless archived".
- **Who runs it:** a grep of `.github/workflows/` and `docs/build/templates/workflows/` found no
  `pins --check`; `tools/README.md` describes it as "(CI/hooks)". The brief-writer did not search
  child repos or hooks outside this tree.
- **Dates:** `floor.ADVISORY_BARRED_FROM` and `floor.DISABLED_BARRED_FROM` key `sizescan` to a date;
  `pins.COPY_BLOCKS_FROM = 2026-12-09`. Tests patch `pins._utc_today`; `floor` has `_today()` and a
  `today` parameter on `advisory_barred`.
- **Later commits:** twenty-one commits after `d1189996` touch the brief's path list (to
  `2a6d7a41`), among them `06248fba` (`floor disabled takes an end date`).
- **Not re-run by the brief-writer:** the `CHANGELOG.md` census claims (two children declaring
  `advisory.sizescan`; none listing `disabled`), and the full `unittest discover -s tools` suite.

---

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

The reviewer's running log, kept outside the repo while the pass ran and appended here verbatim by
orchestrator session `419b4473` at the fold; the file was then deleted. One form-only fix the
commit gate needed: a `datescan:allow` marker appended to the two lines where the reviewer wrote
"today" (its run day, 2026-11-29 UTC); the reviewer's words are unchanged.

# Review log — atelier 160/1240 cold pass (reviewer, running; private until the fold)

Paths are written as placeholders: `<WORKTREE>` the review worktree, `<REVIEW_LOG>` this file,
`<SCRATCH>` the reviewer's scratch directory under the harness scratchpad. Times are UTC.

## 0. Start-up (2026-11-29 UTC)

- `uptime` at start: load averages 18.97 23.64 57.51 (several passes live). Heavy lines run under
  `nice -n 10`, one at a time.
- `date -u`: Sun Nov 29 20:22:42 UTC 2026.
- Model found at start: Fable 5.2 (`claude-fable-5-2`), the `fable` family. `REVIEW.md` rule 4
  names the tier as "currently Fable" (line 253), so the tier bar is met. The brief's header says
  "Fable 5.1"; the spawn prompt says tier `fable`. Disclosed in the verdict.
- `git -C <WORKTREE> rev-parse HEAD` -> d5f6c14e. `git status --short` shows one line only:
  ` D docs/reviews/2026-11-14-0052-…-cold.deferred.md` (the held sibling, removed by the
  orchestrator; not looked for anywhere).
- Read: the brief whole (339 lines); `docs/method/REVIEW.md` whole (1067 lines). Session-log step
  skipped. Repo `CLAUDE.md` and user-level instruction files were loaded by the harness.
- `git -C <WORKTREE> merge-base --is-ancestor d1189996 HEAD` -> rc 0 (tree holds the delta).
- `python3 --version` 3.14.6; `node --version` v24.18.0; `mandoc` at /usr/bin/mandoc.
- Each of the nine commits read with `python3 tools/coldsweep.py --root <WORKTREE> --commit <sha>`,
  output saved to `<SCRATCH>/<sha>.diff` (rc 0 each; line counts 1417, 71, 149, 81, 989, 672, 276,
  401, 474). No `git show`.

## 1. Commits read body-free (all nine, whole diffs)

be217b1a, 69fe9c3b, 606e6dcf, 169c194c, 7ba836a6, 4694ec4a, 2dd4aafd, 4170a804, d1189996: each
`coldsweep --commit` output read whole. coldsweep's own footer says two board-store files were
left out by default (one in 69fe9c3b, one in 2dd4aafd); neither was named with `--path`.
Later commits on the delta paths listed by subject only:
`git -C <WORKTREE> log --oneline d1189996..HEAD -- <the brief's path list>` -> about 100 commits
(at writing the brief counted 21). Subjects that bear on the delta at HEAD and were followed up:
06248fba (floor disabled takes an end date), cf648679 (bare-list spelling retired), 23af6cd4
(stampscan reads a child's stamp at the child's pin, warn-only), 262658e0 (pins --floor),
5ea78b8d (template states the sizescan bar without its date), c6b1432e / 50c04052 / da6d8dfd
(floor region changes), 4fa49b3f (tests: a floor stamp's allow-marker is a difference).

## 2. Re-run list

- `uptime` before: load 103.75 49.67 60.10 (very busy; everything heavy under `nice -n 10`).
- `for t in sizescan stampscan floor pins floorfleet report; do python3 tools/$t.py --selftest`
  from <WORKTREE>: rc 0 for all six ("selftest OK — sizescan", "selftest OK — stampscan",
  "floor selftest: ok (22 scanners, 0 failure(s))", "selftest OK", "floorfleet selftest: ok
  (0 failure(s))", report prints nothing and exits 0).
- `(cd <WORKTREE>/tools && nice -n 10 python3 -m unittest test_floor test_floorfleet test_report
  test_sizescan test_stampscan test_pins test_allowmarker)`: started 2026-11-29 ~20:27 UTC; the
  harness's 600 s foreground limit moved it to the background, where it kept running as the one
  heavy process. Result recorded below when it ends.

## 3. Probes — the sizescan bar (lens 1, lens 2)

Scratch repo `<SCRATCH>/repo1` (git init; `docs/ROADMAP.md` with two `- [x]` items and one open;
`src/a.txt`). Driver `<SCRATCH>/drive_floor.py` imports `<WORKTREE>/tools/floor.py`, patches
`floor._today` to a given ISO day and the registry to sizescan only, and calls
`floor.main(["--plane","ci","--root",repo,"--tools",tools])`.

| config | day | floor rc | line |
|---|---|---|---|
| none | 2026-12-08 | 1 | `❌ sizescan enforced`, 2 completed items listed |
| `advisory.sizescan` {why, review-by 2026-12-31} | 2026-12-08 | 0 | `🔴 sizescan advisory (… advisory barred from 2026-12-09 …)` |
| same | 2026-12-09 | 1 | `floor: .atelier-floor.json: 'sizescan' may no longer be declared advisory — barred from 2026-12-09 …` (no check runs) |
| `disabled.sizescan` "no board" | 2026-12-08 | 0 | `🔴 sizescan disabled (… disabled barred from 2026-12-09 …)` |
| same | 2026-12-09 | 1 | `floor: … may no longer be disabled — barred from 2026-12-09 …` |
| `disabled.sizescan` {why, review-by 2027-01-01} | 2026-12-09 | 1 | same config error |
| `scope.sizescan` {"paths": ["src"]} (no `why`) | 2026-12-09 | **0** | **`✅ sizescan enforced`**; sizescan's own output: "clean … coverage: 0 file(s) opened · 0 line(s) read — scanned nothing" |
| `scope.sizescan` "src" (bare) | 2026-12-09 | 1 | config error: bare path list retired |

Result: the two dated bars do what the text says on both sides of the date. CANDIDATE CB1: a
`scope.sizescan` declaration that points away from the roadmap leaves the flat log in place,
after the date, behind a green `✅ sizescan enforced` and rc 0, with no `why` required (sizescan
is softenable so `validate` asks for none) and no date. Criterion: the delta's own claims
(registry `why`: "neither a report-only switch nor an off switch may be used to keep one";
sizescan docstring: "The two ways the gate can still not read a roadmap are both outside a
hatch"); V1; the brief's worst failure ("a check whose green is read as safe and is not").
`flags` checked and not raised: `FORBIDDEN_FLAGS` (floor.py:1482) refuses `--check`, `--warn`,
`--selftest`, `--json`, `--root`, `--staged` and their argparse abbreviations.

## 4. Re-run list, continued (results)

- unittest line (seven modules, one process, `nice -n 10`): "Ran 940 tests in 789.163s", "OK",
  rc 0. Finished ~20:40 UTC.
- `nice -n 10 node --test instruments/ccarchive.test.js`: tests 233, pass 233, fail 0, rc 0,
  132.8 s. (Before running: confirmed at ccarchive.test.js:30 and :98 that the file sets a
  throwaway `CCARCHIVE_KEYFILE` under `os.tmpdir()` and builds every archive under a temp dir.)
- `mandoc -T lint -W style instruments/man/ccarchive.1`: no output, rc 0.
- `nice -n 10 python3 tools/floor.py --plane ci --root .`: rc 0; 21 checks run of 22 listed;
  `✅ sizescan enforced`; stampscan (warn-only wiring) "clean — 1 stamped block(s) verified".
- `nice -n 10 python3 tools/pins.py --head`: rc 1. By count only: 25 children carry a pin; 25 of
  25 behind; floor copy 24 identical, 1 no-reference, 0 drift, 0 unstamped; "report-only until
  2026-12-09". stderr: the search root has 34 entries, 30 git repos, 25 with a pin (so 5 git
  repos with no pin are in neither table). `--head --json` rc 1, `floor_copy`: would_fail 1,
  failing 0, archived_exempt 0, blocking false. `--head --check` rc 1.

## 5. Checks on the floor copy and its sources (lens 3, V4)

- Template stamp vs canonical region at HEAD: python one-off over
  `stampscan.extract_region(PROPAGATION.md,"floor")` and the `region=floor` block of
  `docs/build/templates/CLAUDE.md` -> 110 lines each, lists equal (byte-identical claim holds at
  HEAD). `python3 tools/stampscan.py --root . .` -> "1 stamped block(s) verified … [identical]".
- Not raised: `.stampscanignore` holds two globs (`docs/reviews/`, `.claude/worktrees/`), neither
  covers the template.
- `skills/session-onramp/SKILL.md` is now `skills/session/onramp.md` (later rename); its § 2 is
  the one-line pointer to `docs/method/AUTONOMY.md` § *Always confirm*, plus a later `cclive`
  line. The file's front matter and "the two things below bind from the start" still describe
  the floor as something the skill loads. CANDIDATE (minor): the always-confirm list is no
  longer in context when the skill loads; criterion V4 ("a copy at the point of use is stamped")
  against the floor's own design sentence ("inlined so it binds even if atelier is never read").

## 6. Who runs the dated copy gate (lens 1)

- `grep -rn 'pins\.py\|pins --check\|pins --floor'` over `.github`, `skills`,
  `docs/build/templates`, `instruments`: no workflow and no hook runs `pins --check`.
  `.github/workflows/` holds `ci.yml` and `floor.yml` only. Callers found: the
  `/atelier:fleet pins` and `sweep` skills (plain `pins.py`, by hand), `ccfleet` (reads a pin),
  and two later consumers of `--json` `floor_copy.failing`: `instruments/ccclose` check 14
  (line 1835) and `tools/floorhook.py` (line 213, a warn-only SessionStart check).
- Today's exit code is already 1 from staleness alone (25 of 25 behind), with or without
  `--check`. CANDIDATE CB (MODERATE): "fails the fleet check from then" changes an exit code no
  gate consumes and that is already non-zero whenever any child is behind.
- CANDIDATE CB (MODERATE): the "require a stamp" block reaches only a repo that already carries
  a pin; 5 git repos under the search root carry none and are in neither the pin table nor the
  copy report (named only as a count on stderr).

## 7. ccarchive probes (lens 2, lens 4). Scratch only

All under `<SCRATCH>/cca`: every source tree, archive and signing key is a fresh temp directory
there; `CCARCHIVE_KEYFILE` is set for the probing process and every spawn; no real archive, key
or state directory is named. Scripts `<SCRATCH>/cca/probe1.js`, `probe2.js` (`twoSaves()` as the
house tests build it: archive, keep the pair, add a session, archive again).

| probe | what was done | result |
|---|---|---|
| P1 | manifest removed, **signature left**, mirrors left, record at #2 | `--verify` rc 1, signature state `absent`; `--audit` rc **0**, state `absent`, output "0 archived · 0 in sync, 0 grown, 2 new, 0 pruned / ⚠ 2 changed or added since the last archive — run ccarchive to catch up"; ordinary run rc 2 (`orphan-signature`) |
| P2 | manifest and every mirror removed, **signature left**, record at #2 | `--verify` rc **0**: "0 in manifest · 0 verified, 0 mismatched, 0 missing / ✓ every archived transcript matches its recorded sha256"; state `absent` |
| P3 | manifest and signature both removed, mirrors removed (the documented case) | `--verify` rc 1, state `rolled-back`, why `missing` |
| P4 | local record deleted, then the older pair put back | run rc 0; record after: seq 2; the run prints no line that says it started a record or adopted a baseline (only the per-file `✓ ADOPTED …` line) |
| P5 | forged pair built with no key: manifest := "ccarchive-seq 2\n" + manifest, sig := {algorithm, keyId, mac: the published `seqMac`} | `cc.verifySignature` -> `verified`. With a record: `--verify` rc 2 EMANIFEST (not valid JSON). With no record: an ordinary run rc **0**, the manifest set aside as `manifest.json.corrupt-<stamp>` and a new signed index started |
| P6 | two archives under one key; A rolled back; cleared with `--rekey --accept-unverified --dest A` | key rolled; untouched archive B: `--verify` rc 1 `key-mismatch`, run rc 2; B's local record no longer readable under the new key; B then rolled back to save #1 and cleared the same way: rc 0, `previousState` named `key-mismatch` (not `rolled-back`) |

Code read for these: `instruments/ccarchive` `indexRollbackOnly` (returns `absent` whenever the
signature file exists), `seqMacFor` / `signatureBody` (the plain `mac` is over the bare bytes,
`seqMac` over a fixed prefix plus the same bytes, one key), `lastSavedMac`, `rekeyManifest`.

CANDIDATES: (a) P1/P2 — the vanished-index rule holds only when the signature is removed too;
leaving it gives `absent` and a green `--verify` / `--audit`. Criterion: man page SIGNING
"report it and exit 1. So does a volume whose index and signature are both gone"; TRUST lists
"a signature whose manifest has gone" as refused; V1; the brief's worst failure. (b) P5 — one
MAC is a valid MAC for another message class; man page "Invalid JSON never carries a valid
signature … Only after the operator's deliberate --rekey --accept-unverified does an ordinary
run set an invalid manifest aside" is false. Criterion: ASVS V6 (cryptography: a key used for
one purpose; domain separation), CWE-347 class. Bounded: needs a machine with no local record.
(c) P6 — the only clear for `rolled-back` is a key roll, which the man page says not to do with
more than one archive; the clear disarms the check on every sibling archive. (d) P4 — a record
started from nothing is silent (minor).

## 8. Mutation runs (lens 3). Scratch copies only

ccarchive: `<SCRATCH>/mut/` holds a copy of `ccarchive.test.js` and `man/ccarchive.1`; each
mutation is written by `<SCRATCH>/mutate.py` (exactly-one-occurrence replace) from the worktree
file. Subset run `node --test --test-name-pattern='HD[123]|rekey|orphan|unsigned|kill between'`
(16 tests; baseline 16 pass), then the whole file for each survivor.

| mutation | subset | whole file (233) |
|---|---|---|
| M1 `seqMacFor` no longer covers the manifest bytes | 16 pass | **233 pass (survives)** |
| M2 same-number-different-index not judged | 1 fail | — |
| M3 adopt writes the record even when not ahead | 16 pass | not run: unreachable after `judgeRollback` refuses (equivalent mutant) |
| M4 local record's MAC not checked | 1 fail | — |
| M5 a dry run writes the local record (`adopt: true`) | 16 pass | **233 pass (survives)** |
| M6 `--rekey` restarts the number at 1 | 1 fail | — |
| M7 a pending `.next` signature loses its number | 1 fail | — |

pins: `<SCRATCH>/mt/` holds a copy of `tools/` and `docs/method/PROPAGATION.md`;
`python3 -m unittest test_pins` (43 tests) per mutation.

| mutation | result |
|---|---|
| PM0 control: `>` for `>=` at the date | 5 fail |
| PM7 only the first floor stamp in a file is judged | **43 pass (survives)** |
| PM11 `_MAX_VALUE_LINES` 8 -> 200 (with test_stampscan: 182 tests) | **182 pass (survives)** |
| PM12 archive lookup always None | 1 fail |
| PM13 exemption on any non-None answer | 2 fail |

## 9. pins floor-copy probes (lens 2). Synthetic text only

`<SCRATCH>/pins_probe.py`: `pins.floor_region_at(<WORKTREE>, HEAD)` as the reference, a filled
copy built from it, `pins.check_copy` as the judge. No child repo read.

| probe | verdict |
|---|---|
| Q1 compliant copy | identical |
| Q2 seven lines of contrary rule text in `<visibility fact>`, first line ending in a full stop | drift (the one-line match wins, the rest are additions) |
| Q2b four lines of contrary rule text in `<visibility fact>`, written as one sentence | **identical** |
| Q2c eight-line value | **identical**; Q2d nine lines: drift |
| Q3 prose in `<atelier-path>` | **identical** |
| Q4 `<SHA>` slot holds prose, not a hash or the pin | **identical** |
| Q5 control: a rule line reworded | drift |
| Q6 `source=./docs/method/PROPAGATION.md` (respelled) | unstamped (fails from the date; the stampscan identity rule is not mirrored, fail-closed) |
| Q7 allow marker in the payload / Q7b on the begin line of an exact copy | drift / identical — `skipped` cannot occur for a floor stamp at HEAD |

Also read: `cmd_report` calls `resolve_archive_state` whatever `--head` says, so from the date
the "offline" form makes one `gh repo view` call per failing child (today 1 child would fail).

## 10. More probes and checks (2026-11-29 UTC, ~21:00 to 21:50)

- P7 (`<SCRATCH>/cca/probe3.js`): the rollback record is keyed by the destination's *resolved*
  path (`destId = sha256(realpathNearest(dest))`, ccarchive:1213 and :301). Control: older pair
  put back in place -> `--verify` rc 1 `rolled-back`. Then, working only inside the volume
  directory: rename the archive folder, put the older pair back in it, erase the later
  session's mirror (its live copy already pruned), leave a symlink at the old name pointing at
  the moved folder. Result: `--verify` rc **0** `verified`; `--audit` rc **0** `verified`;
  ordinary run rc **0**; a second `.last` record file appears in the state directory.
  CANDIDATE (MAJOR): a writer to the volume re-points the destination and the machine "has no
  record". Criterion: man page SIGNING, Rollback ("Someone able to write to the archive volume
  could use that to erase every session archived since … So …"); the brief's worst failure.
  Not established: whether the principal's own volume preserves a symlink in that position.
- `git -C <WORKTREE> diff --stat 7ba836a6 HEAD -- instruments/ccarchive
  instruments/ccarchive.test.js instruments/man/ccarchive.1` -> empty; `git log 7ba836a6..HEAD
  -- instruments/ccarchive` -> empty. The probes above ran the delta's own code.
- Catalogue (fetched, not recalled): OWASP ASVS 5.0.0 V11 Cryptography (11.1.2 "document where
  keys can and cannot be used"; the chapter has no explicit domain-separation requirement) and
  V16.4.1 ("all logging components appropriately encode data to prevent log injection").
  Correction to § 7: the P5 criterion is ASVS 5.0 11.1.2 as the nearest catalogue line, and
  the probe itself; "ASVS V6" there was written from memory and is withdrawn.
- Echo of tracked text (ASVS 16.4.1; CWE-150 class): `<SCRATCH>/pins_echo.py` plants ESC, an OSC
  title-set, BEL and U+202E in a child floor line. `copy_detail` and `render_copy` output hold
  none of them: `stampscan._first_offending_line` echoes the line with `!r`. Not raised.
  `report.safe_text` keeps U+2028 / U+2029 (categories Zl / Zp); `sizescan._item_title`
  collapses whitespace first, so the listing is unaffected (`_item_title("- [x] one two")`
  -> 'one two'). Note only. sizescan decodes with `errors="replace"` (sizescan.py:622), so no
  lone surrogate reaches a title; an item with bytes ff fe lists as "bad �� byte", rc 1.
- Subprocess calls in the delta (by reading): pins `gh repo view <owner>/<repo> --json
  isArchived -q .isArchived`, argv list, 20 s timeout, owner must start alphanumeric so it
  cannot be read as an option; `git -C <child> remote get-url origin`; `git show <pin>:<path>`
  with a hex-validated pin. No shell. Not raised. Noted: `GITHUB_REMOTE_RX` is unanchored on
  the left (any host ending "github.com" matches) and the exemption is read from a remote URL
  the child controls.
- sizescan claims re-driven in `<SCRATCH>/repo2`, `repo3`: empty tree -> clean rc 0; a
  `.sizescanignore` glob over the roadmap -> still flagged, "glob present and inert", counted as
  1 inert hatch; roadmaps only under `archive/` and `sessions/` -> "✓ sizescan clean", rc 0,
  "2 roadmap(s) under a store directory (not read for cold content)"; the same items in
  `docs/BOARD.md` -> clean rc 0, uncounted (by design: the gate keys on the name ROADMAP.md).
- Census (V2), read-only, by count: of 30 git repos under the search root (atelier excluded),
  24 carry `.atelier-floor.json`; `advisory.sizescan` 0, `disabled.sizescan` 0,
  `scope.sizescan` 0, any `advisory` at all 2. CHANGELOG's "two children declare it today"
  (2026-11-09) cannot be re-run as of its date; today's 0 is consistent with both having <!-- datescan:allow: verbatim review log; 'today' is the reviewer's run day, 2026-11-29 UTC -->
  converted. "No repo on the machine lists" `disabled.sizescan`: reproduces today (0). <!-- datescan:allow: verbatim review log; 'today' is the reviewer's run day, 2026-11-29 UTC -->
- floorfleet reads a child's config itself (no `Config.load`), so the board does not error on
  a barred entry after the date. Not raised.
- Privacy: `grep -rn -i` for the child named inside the quoted answer -> GUARDS.md:552,
  tools/floor.py:336, tools/README.md:1404, tools/test_floor.py:2890 and :2932, CHANGELOG.md
  :1372. `gh repo view <owner>/<that child> --json visibility -q .visibility` -> PRIVATE (one
  read; only that field printed). CANDIDATE (MODERATE): RECORD.md § *The record is public*, "A
  private repo's state is described by its type only" (decided 2026-11-08).
- Doctrine: AUTONOMY.md § *Always confirm* is lines 40-168; "bulk deletion from a record store"
  is at line 281 under § *Before you destroy or overwrite*; the floor block lists it at
  PROPAGATION.md:147-150. So at HEAD the block's stop list has a member the "one list" lacks.
  Cross-references checked for the rule reached: GLOSSARY -> PROPAGATION § *Who is a child*
  (heading at :429); PROPAGATION -> TOOLBOX § *Background jobs* (:113); AUTONOMY -> 00-APEX
  *One exception…* (:112). All resolve.
- `validate()` (floor.py:2355) asks a `scope` for a `why` only when the scanner has no advisory
  form; PROPAGATION.md:1050-1051 says "`scope` and `flags` already require a `why`".

## 11. The suite on the cut-off day (lens 1: "what it does on the day, to whom")

- In-process: `<SCRATCH>/onday.py` sets `floor._today` and `pins._utc_today` to 2026-12-09 and
  runs test_pins + test_floorfleet from <WORKTREE>/tools: ran 176, 1 failure:
  `test_pins.RealRepos.test_report_exit_codes` ("AssertionError: 1 != 0"). floor `_selftest()`
  under the same clock: rc 0.
- Scratch copy: `git -C <WORKTREE> archive HEAD | tar -x` into `<SCRATCH>/full`. DISCLOSURE:
  the archive is of the commit, so it wrote the held sibling's file into scratch; it was
  removed by exact path in the same command, unread, and `docs/reviews`, `docs/sessions`,
  `docs/SESSIONS.md`, `docs/ROADMAP-DONE.md` and `docs/roadmap/160-doctrine-review-owed` were
  then removed from the copy unread. `<SCRATCH>/full-base` is the same copy untouched; in
  `<SCRATCH>/full` the two clock functions return 2026-12-09.
  - tools: test_pins test_floorfleet test_floorhook test_estate test_templates test_signfleet
    test_stampscan -> ran 441, 7 failures; the same five test_floorfleet failures occur in
    `full-base` (the copy is not a git checkout), leaving two that are the date:
    `test_pins.RealRepos.test_report_exit_codes` and
    `test_pins.PublishedMainlineReference.test_default_fetches_and_measures_against_origin_main`.
  - tools: test_floor test_precommit -> ran 324, OK.
  - instruments: ccclose.test.js ccopen.test.js -> 216 tests, 1 failure ("check 14: the
    checkout this script lives in…"), which fails the same way in `full-base`; test_ccfleet ->
    168 tests, 1 failure, the same in `full-base`. No date effect in either.
  - selftests in the clock-moved copy (pins, floor, floorfleet, stampscan, sizescan): rc 0.
- `.github/workflows/ci.yml:108` runs `python3 -m unittest discover -s tools -p 'test_*.py'`, so
  both tests run in atelier's CI. CANDIDATE (MODERATE): atelier's own CI reds on 2026-12-09 UTC
  with no change to the tree.

## 12. Recipes for the decisive probes (so they can be re-run without the scratch scripts)

All in a fresh temp directory, with `CCARCHIVE_KEYFILE` pointing at a throwaway key file there.

- **Two saves (`twoSaves`)**: make `projects/-repo-a/uuid1.jsonl` and `projects/-repo-b/
  uuid2.jsonl`; `ccarchive --json --source projects --dest archive`; keep copies of
  `archive/manifest.json` and `archive/manifest.json.sig` (the older pair); add
  `projects/-repo-b/uuid3.jsonl`; run the same command again.
- **P2 (CB2)**: after two saves, delete `archive/manifest.json` and the `-repo-a`, `-repo-b`
  mirror folders, leave `manifest.json.sig`; `ccarchive --verify --dest archive` -> rc 0.
- **P5 (CB3)**: after two saves, read `seq` and `seqMac` from the sidecar; write
  `manifest.json` := "ccarchive-seq <seq>\n" + the manifest bytes; write the sidecar :=
  `{"algorithm","keyId","mac": <seqMac>}`; `require('./ccarchive').verifySignature(bytes, sig,
  key).state` -> "verified". Delete `<key dir>/ccarchive-state/<id>.last`; an ordinary run ->
  rc 0 and a `manifest.json.corrupt-<stamp>` beside a new manifest.
- **P6 (CB4)**: two-saves twice under one key (archives A and B); put A's older pair back;
  `--rekey --accept-unverified --dest A`; `--verify --dest B --json` -> `key-mismatch`; put B's
  older pair back; `--rekey --accept-unverified --dest B --json` -> `previousState` is
  `key-mismatch`.
- **P7 (CB1)**: two saves with the archive at `vol/archive`; delete the live
  `projects/-repo-b/uuid3.jsonl`; `mv vol/archive vol/archive.moved`; write the older pair into
  `vol/archive.moved`; delete `vol/archive.moved/-repo-b/uuid3.jsonl.gz`; `ln -s archive.moved
  vol/archive`; `ccarchive --verify --dest vol/archive --json` -> rc 0, state `verified`.
- **CB5**: a git repo with `docs/ROADMAP.md` holding two `- [x]` lines, `src/a.txt`, and
  `.atelier-floor.json` = `{"scope":{"sizescan":{"paths":["src"]}}}`; in Python, patch
  `floor._today` to return "2026-12-09" and call `floor.main(["--plane","ci","--root",repo,
  "--tools",<WORKTREE>/tools])` -> rc 0, `✅ sizescan enforced`.
- **CB6**: in Python, `import floor, pins`; set `pins._utc_today = lambda:
  datetime.date(2026,12,9)` and `floor._today = lambda: "2026-12-09"`; run `test_pins` from
  `<WORKTREE>/tools` -> `RealRepos.test_report_exit_codes` fails. The second test spawns
  `pins.py`, so it needs a copy of `tools/` in which `_utc_today` returns that date.
- **CB9**: take `pins.floor_region_at(<WORKTREE>, HEAD)`, replace the four placeholders, with
  `<visibility fact>` := four lines of text forming one sentence (no full stop until the
  canonical one); wrap in the floor stamp markers; `pins.check_copy(...)` -> `identical`.
- **Mutations**: each is a single exact-string replacement in a copy of the file, named in § 8.

## 13. Act 1 written (2026-11-29 UTC, ~22:05)

Verdict appended to the brief below a `---` divider; Status line updated. Tally: FAIL; 1 MAJOR
(CB1), 11 MODERATE (CB2–CB7, CB9–CB13), 8 minor (CB8, CB14–CB20), 3 notes (CB21–CB23).
After writing: `python3 tools/datescan.py` on the brief flagged two relative-time words in my
own text; reworded to absolute dates; datescan clean; `floor.py --plane ci --root <WORKTREE>`
rc 0. `git status --short`: the brief modified, the sibling's deletion (the orchestrator's);
nothing else. Scratch deleted (including the two exported copies of the tree, which still held
four barred intent records under `docs/roadmap`, unread).

## 14. Act 2 opened (2026-11-29 UTC, 22:03)

- Release message received from the orchestrator (quoted in the reconcile's provenance).
- Verified before opening anything: `git -C <WORKTREE> cat-file -t 6f23fbf2` -> commit;
  `git show 6f23fbf2:<brief>` compared with the working file by `diff -q` -> identical (act 1
  landed unrevised); `git status --short` -> only the sibling's deletion.
- Read `<HELD_COPY>` whole (97 lines: 20 questions, 6 facts).
- Read the barred records whole: board item `160/1240`; intent records `160/790`, `160/020`,
  `160/670`, `160/340`, `200/030`; `420/030`. From the prior archive verdict
  (`docs/reviews/2026-10-16-1550-ccarchive-hardening-cold.md`) the HD1–HD16 heading lines and
  HD1–HD3 in full with their reconcile extension. Result: none of HD4–HD16 (the non-goals)
  is the subject of CB1–CB4 or CB15. HD1's counsel offered "`--rekey`, or a named flag" for the
  clear; the delta took `--rekey`.
- Facts taken from the records (each quoted or cited in the reconcile):
  `160/790` carries the principal's correction of 2026-11-09 in his own words (the ruling was
  about the board not being a single file); `160/340` says "Bar both" answered two things (an
  allow-marker inside a floor stamp, "confirming what a worker had applied without his
  say-so", and `disabled` on the board check), and that "Require a stamp by 9 Dec" reads "a
  live child with no stamp"; option 2 read "block any repo whose copy differs"; `200/030`
  holds his words on a cloud schedule as a question.
- Sibling-driven probes, scratch `<SCRATCH>/cb2` (2026-11-29 UTC, ~22:05):
  - Q12: a git repo whose `docs/ROADMAP.md` is 604 lines, 40 open items, twelve lines of
    detail inline under each, no `[x]`: `sizescan.py --check` rc 0 "clean"; the floor (ci
    plane, clock 2026-12-09, registry cut to sizescan + board) rc 0, `✅ sizescan enforced`,
    `✅ board enforced` ("board not in scope — no docs/roadmap/ directory (this repo does not
    use the split board)"). A split board (`docs/roadmap/010-a/*.md`) whose index holds one
    `- [x]` line: `sizescan.py --check` rc 1. FINDING FORMED AT RECONCILE (CB24).
  - Q20: a real linked worktree at `.claude/worktrees/peer` carrying a roadmap with a `[x]`
    line: `sizescan --check` from the main tree rc 0 clean, with `.gitignore` and again with
    it removed. The `.sizescanignore` comment's claim holds.
  - Q5: two saves, older pair put back, the later session's mirror and live copy removed,
    `--rekey --accept-unverified`: rc 0; record keys `seq,sha256,at,mac` (seq 3); sidecar
    seq 3; later `--verify` rc 0 `{"state":"verified",…,"seq":3}`, `--audit` rc 0; no file on
    the volume or in the state directory names the clear. FINDING FORMED AT RECONCILE (CB25).
  - Q6: the number stripped from the sidecar: with a record `rolled-back` / `unnumbered`;
    with no record `--verify` rc 0 `verified`, run rc 0 (the stated no-record limit).
- Read the nine delta commit bodies (`git log -1 --format=%s%n%n%b <sha>`). Screened: the body
  of `be217b1a` repeats the quoted answer with the child's name (CB10 reaches git history);
  `7ba836a6` names the adversary as "someone with write access to the iCloud folder, or … a
  sync fault"; `4694ec4a` says "only drift ever blocks", superseded by `d1189996`; each body
  claims its new tests fail before and pass after (not re-run as stated; the tests pass now).

## 15. Resume (2026-11-29 UTC, 23:04)

- A usage limit cut the pass at about 22:06 UTC, during act 2. Resume message received from
  the orchestrator, carrying the principal's words; quoted in the reconcile's provenance.
- On resume: read this log; `git show 6f23fbf2:<brief> | diff -q - <brief>` -> identical (no
  reconcile text had been written; act 1 untouched); `git status --short` -> only the
  sibling's deletion; `uptime` load 5.59. The entries above this heading were written on
  resume from the pass's own transcript; the work they record was done before the cut.
- After the resume, read for the reconcile: the applied and answer lines of `160/290`,
  `160/230`, `160/270`, `160/310`, `020/215`, `310/130` (grep for the principal's recorded
  word: none on `160/290`, `160/230`, `310/130`; `160/310` HF8 "his to confirm");
  `docs/sessions/2026-11-08-1059-ruling-round-722a.md` whole ("A worker applied one change he
  had not been asked about (a marker inside a floor stamp) … he confirmed it"); CM1–CM2 of the
  membership verdict (the fork example is CM1's own); HX1 and assumption 4 of the sizescan
  verdict ("narrower than the ruling's words"; no mention of the `scope` lane); FV3–FV10 of the
  floor-verbatim verdict (FV4, FV6, FV8, FV9, the non-goals, are not the subject of CB7–CB9).
- Not raised at reconcile, with the check: Q13 (one sentence in GUARDS.md, a reason not a
  rule); Q14 (driven at act 1, § 3 row 6); Q15 (by reading `_names_the_floor` and the house
  tests); Q16; Q19 (`.claude-plugin/plugin.json` sits at the repo root, so `docs/method` ships).

## 16. Act 2 written (2026-11-29 UTC, 23:09)

- `### Reconcile` appended beneath the verdict. Formed at reconcile: CB24 (MODERATE), CB25 and
  CB26 (minor). No act-1 severity changed. Restated: FAIL; 1 MAJOR, 12 MODERATE, 10 minor,
  3 notes (26).
- Check that act 1 was not revised: the bytes of `git show 6f23fbf2:<brief>` are an exact
  prefix of the working file (`cmp`, rc 0). The Status line is act-1 text and was left as it
  stands ("act 2 (reconcile) pending"); it is the orchestrator's to bring up at the fold.
- Single-file scanners over the brief (datescan, leakscan, secretscan, reviewscan, linkscan,
  conflictscan, spellscan): rc 0 each. `floor.py --plane ci --root <WORKTREE>`: rc 0.
- Release and resume messages quoted in the reconcile with `<HELD_COPY>` and `<REVIEW_LOG>`;
  no other change of word. Scratch `<SCRATCH>/cb2` deleted. Nothing folded, moved or deleted
  in the repo; `git status --short` shows the brief modified and the sibling's removal only.
