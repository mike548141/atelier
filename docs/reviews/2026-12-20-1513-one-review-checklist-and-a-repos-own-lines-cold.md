# Cold pass — the one list a reviewer works through, and the lines a repo may add to it (`200/060`, `200/080`) (`160/2190`)

**Status: ACT 1 SAVED 2026-12-27 UTC — the cold pass is running on Fable (`claude-fable-5-2`).
The reviewer's own findings are below the divider: Sound with findings, 0 MAJOR · 8 MINOR ·
3 NIT, before reconcile. Act 2 (the barred items, the held sibling, the reconcile and the
fold) has not run. Queued 2026-12-20 UTC; the principal approved the review tier with the
drain he ordered on 2026-12-27 UTC.**
Briefed 2026-12-20 UTC by a headless brief-writer (this brief-writer, transcript id `9ee8a99c`,
Opus 5.5), started by a fleet health sweep.
**Board:** `docs/roadmap/160-doctrine-review-owed/2190-one-review-checklist-and-a-repos-own-lines.md`

**Pass type:** code and doctrine cold pass, per `docs/method/REVIEW.md` rule 4: a new tool every
cold reviewer is told to run, a new block in every repo's floor config, and doctrine text in
`REVIEW.md`, `REPO-STANDARD.md`, the reviews template and the review skill that adds a rule
(a repo's line may add or tighten, never loosen; a loosening line does not bind and is a
finding).
**Tier:** Fable, the newest version, checked at selection by whoever takes the pass. A session
that cannot run on it stops (rule 4).
**Finding prefix:** `OL` (no use under `docs/reviews/` or `docs/roadmap/` when this brief was
written); confirm it is still free and say so in the verdict.
**Size of this pass:** medium. One code commit carries the weight: about 210 lines of
`tools/checklist.py`, about 245 of `tools/test_checklist.py`, about 90 of `tools/floor.py`, and
about 100 lines of doctrine and README across six files. One further `floor.py` hunk (three
lines, below) comes from an earlier commit. The rest is board files.

**Why it earns a review.** The skill now tells every brief-writer to put this script's command
in every brief, and every cold reviewer to work through what it prints. Its failures are
silent:
- **A line left out, and the review reads as complete.** A shared V-line, a repo's own line or
  a section of the brief that the script drops prints no error: the reviewer works a shorter
  list and calls it the whole one.
- **A repo's line that loosens a shared one.** The script cannot see words; the doctrine says
  such a line does not bind. Whether that is enough to stop a child quietly weakening the house
  checklist is a design question no test reds on.
- **A config error that passes, or a valid one refused.** The `checklist` block is parsed by
  `floor.py` on every commit in every repo that declares one. A parse that accepts a block
  which then never applies (a glob that matches nothing), or refuses a legitimate name, is
  either silent or a fleet-wide block.

The tests hold the shapes the builder thought of; atelier declares no line of its own, so
normal use here never reaches the local half.

## Spawn provenance

- **Author of the work under review:** queue run `4817868d` (Opus 5.5 orchestrating an Opus 5.5
  worker, worktree name `atelier-qr-4817-checklist`). The delta commits carry an Opus 5.5
  `Co-Authored-By` trailer (read with `git log -1
  --format='%(trailers:key=Co-Authored-By,valueonly)' <sha>`, which prints the trailer and no
  other part of the body).
- **Who wrote this brief:** this brief-writer (transcript id `9ee8a99c`, Opus 5.5), a headless
  session a fleet health sweep started in this repo's worktree. It wrote no part of the delta.
  **Off-tier for review, disclosed: the brief-writer forms no finding and writes no severity**,
  ran no review, used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** this brief-writer (`9ee8a99c`); queue run
  `4817868d`, its worker and everything it started or instructed; the session that started this
  brief-writer (below).
- Started by: 5ec7b52c
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its launch
  prompt (the item number, the method, landing steps, where the held sibling goes, and the
  pointer's first line, quoted as the words that make the review owed). It carried no framing of
  the delta beyond that. No author session contacted it.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (path placeholders in this public repo).
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch prompt; `CLAUDE.md`; the review skill's `brief.md`; `REVIEW.md` § *Whether work earns a
  review at all*; **the pointer `160/2190` whole; the intent items `200/060` and `200/080` whole,
  including the builder's 2026-12-14 notes (the build's choices, the measurement over this
  repo's briefs, what is not done, what no script holds) and the bar answers; the message body
  of `f8f1da65`, of `ba7cb05a` and of `e42459cc`**; the whole diff of `f8f1da65`; the
  `ba7cb05a` hunk of `tools/floor.py`; `200/050`'s landing note; the `160/2170` brief's section
  on its delta (for the overlap named below); a session log of 2026-12-14 (to find the author's
  worktree name); and, for house form, the `160/2180` fleet brief. Its harness also loaded
  user-level instruction files holding private context this brief does not carry. Everything
  evaluative it formed is in the held sibling.

## The acceptance test

Judge the work against what it was asked to do, not against the builder's account.

- **The ask (`200/060`, as it stood before the build; quoted because the item is barred
  below):** *"Per-change criteria (task-specific) + the invariant catalogue (loaded
  automatically) assemble into ONE checklist a verifier runs. The author need not remember the
  org rule — the catalogue enforces it unasked. Invariants are declarative rules with conditions
  (path globs, exemptions), e.g. "writes to `users` must go through the repository; exempt
  migrations; glob `src/**/*.go`"."* The same text said it *"waits on the 🎯 rulings above; the
  mining record's "how the registry would be checked" section holds the proposal"*.
- **The ask (`200/080`, the open half):** *"Both layers, as proposed: an atelier-shared floor
  (fleet-wide, the current scanners) plus a repo-local append (a child's own conventions), same
  layering as doctrine — shared floor, local append, child may narrow-not-contradict."* And:
  *"the verifier/checklist layer (V1–V7 and a child's own review catalogue) has no such seam,
  and gets one only once "Codify V1–V7 as the always-loaded reviewer checklist" (above) decides
  what a checklist entry even is."* (`200/050` landed V1–V7 in `REVIEW.md` on 2026-10-05.)
- **The house frame:** `docs/method/00-APEX.md` (never a claim stronger than its evidence;
  honest about done versus stubbed); `REVIEW.md` rule 1 (the reviewer names its own assumptions
  first; the list is a floor) and rule 2 (what a reviewer never reads before phase 2), both of
  which the script says it honours; `REPO-STANDARD.md` § *Repo-craft conventions*, the
  `.atelier-floor.json` bullet, for the `local` seam this one copies.

## What the work is

The pointer names its delta as the paths `tools/checklist.py`, `tools/test_checklist.py`,
`tools/floor.py` ("the `checklist` block, and the one `secretscan` flag `320/140` bars there")
and `skills/review/brief.md`, over "the commit that builds `200/060`, up to and including the
commit that lands this pointer". Resolved by the brief-writer:

- **`f8f1da65`** — `tools: assemble one review checklist, and let a repo add its own lines`.
  All four delta paths. The same commit also changes `docs/method/REVIEW.md` (a paragraph,
  *One list, assembled*, inside § *The standing checklist*), `docs/build/REPO-STANDARD.md` (the
  `checklist` seam beside `local`), `docs/build/templates/docs/reviews/README.md` (the
  assumptions field gets its own `##` heading), `tools/README.md` (a `checklist.py` section and
  a pointer from the floor section), `CHANGELOG.md` and the two intent items. The doctrine and
  README hunks state the rule the code serves; they are part of the same commitment and in
  scope below.
- **`f019f76d`** — between the two; touches none of the paths above.
- **`7b1aedc7`** — the commit that lands the pointer; board, changelog and two doctrine files
  for other items (`PROPAGATION.md`, the `CLAUDE.md` template). Nothing in it is this delta.
- **`e42459cc`** (*"board: one open pass per subject for the three passes queued today"*) widened
  the pointer to "the one `secretscan` flag `320/140` bars there". That flag is `--value-entries`
  in `FORBIDDEN_FLAGS`, and it landed earlier, in **`ba7cb05a`** (`secretscan: vouch for one
  value where no marker can go (320/140)`): a three-line `tools/floor.py` hunk, plus a test in
  `tools/test_floor.py`, `test_secretscans_listing_mode_is_refused_however_it_is_spelled`. It is
  outside the pointer's own commit range, so it is named here. The `160/2170` brief
  (`docs/reviews/2026-12-20-1453-secretscan-vouched-value-digest-cold.md`) also puts that hunk
  in its scope. Judge it here as the pointer asks, and say in the verdict whether a `160/2170`
  verdict that already exists covers it; do not read that verdict before phase 2.
- **Later commits on the delta paths, at HEAD `4d1f930a`:** none on `tools/checklist.py` or
  `tools/test_checklist.py`. Four on `tools/floor.py` and `skills/review/brief.md`
  (`3e20988f`, `84efb49a`, `9e4b255d`, `6aadf82c`): the brief-writer read `git diff 7b1aedc7 HEAD
  -- tools/floor.py skills/review/brief.md` whole and found no changed line in the `checklist`
  block, `ReviewLine`, `_load_checklist`, `CHECKLIST_KEYS`, `SHARED_LINE_NAME`, the
  `FORBIDDEN_FLAGS` entry, or the skill's two `checklist.py` passages. The modules the script
  imports (`allowmarker`, `coldsweep`, `filewalk`, `fence`) and `REVIEW.md`'s checklist section,
  which it reads at run time, may have moved; review the subject as it runs at your HEAD.
  Re-run `git log --oneline 7b1aedc7..HEAD -- tools/checklist.py tools/test_checklist.py
  tools/floor.py skills/review/brief.md docs/method/REVIEW.md tools/allowmarker.py
  tools/coldsweep.py tools/filewalk.py tools/fence.py` and say in your scope line what you met.
- **No `checklist` block exists in this repo's `.atelier-floor.json`** at HEAD, so this repo's
  own runs exercise only the "None declared" path.

First confirm your tree holds the delta, then read it body-free:

```
for c in ba7cb05a f8f1da65 7b1aedc7 e42459cc; do git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
python3 tools/coldsweep.py --root . --commit f8f1da65 --path tools/checklist.py \
  --path tools/test_checklist.py --path tools/floor.py --path skills/review/brief.md \
  --path docs/method/REVIEW.md --path docs/build/REPO-STANDARD.md \
  --path docs/build/templates/docs/reviews/README.md --path tools/README.md
python3 tools/coldsweep.py --root . --commit ba7cb05a --path tools/floor.py --path tools/test_floor.py
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). Always pass `--path`: `f8f1da65` also edits the two intent items and the changelog,
and `ba7cb05a` carries `160/2170`'s subject.

## The claims the delta makes

Extracted from the delta's own text (code, docstrings, `tools/README.md`, `REVIEW.md`, the
skill, the tests), not evaluated here. They are the author's claims to test, not settled scope.
Name your own load-bearing assumptions first (lens 1).

1. `checklist.py` prints one list of three parts: V1 on, read from `REVIEW.md` § *The standing
   checklist* each time it runs; the repo's own lines from `.atelier-floor.json` `checklist`;
   and the brief's `##` sections whose heading says claims, assumptions, acceptance test or
   re-run, verbatim.
2. Any source it cannot read is exit 2 and no list, so a short list never reads as a whole
   one: a missing section, a bullet in the section that is not the next V-line, a malformed
   block, an unreadable commit, a brief with no claims or assumptions section.
3. It never reads a session log, a prior verdict, a commit message or a `.deferred.md` sibling
   (which `--brief` refuses), reads a brief only down to its divider or verdict, and reads a
   commit only for the paths it changed. The shared lines print without their grounding.
4. A repo line whose globs match no changed path is named as left out, with its globs; with no
   `--commit`, every line is listed.
5. `--commit` reads one commit against its first parent (a merge included), counts a rename's
   old name, and adds up across several `--commit`s; a range is not read as its tip.
6. Globs are read as an ignore file's are, case-sensitive, except that `**/` also matches no
   directory.
7. `--root` must be the repository's top; a root below it is refused.
8. `floor.py` parses the block so a malformed one blocks at commit and in CI: an unknown key, a
   missing or empty `rule` or `why`, an empty `paths` or `exempt`, and a glob that could never
   match (leading `/`, `./` or `!`, a `..` segment, surrounding space) are each refused.
9. The block only adds: a name that is a V-number, in any spelling and for any number (not
   only today's seven), is a config error. No block means no change anywhere.
10. A line whose words loosen a shared one cannot be caught by a script; the printed list tells
    the reviewer it does not bind and is a finding.
11. `rule` and `why` are "one line each" (`tools/README.md`).
12. It gates nothing: it is not a floor check.
13. The skill's instruction holds: a brief's assumptions under a `##` heading that says
    *claims* or *assumptions* are how the script finds them, and an exit 2 when the
    brief-writer runs it is the brief-writer's to fix.
14. `--value-entries` passed through a child's `flags` is refused however it is spelled, since
    it prints `.secretscanvalues` lines and exits 0 whatever it found (`ba7cb05a`).

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it. Probe the pure
functions with `python3 -c` from `tools/` (`checklist.shared_lines`, `brief_sections`,
`changed_paths`, `applies`, `render`; `floor._load_checklist`, `floor.Config.load`), and the
whole tool with throwaway repos and briefs under your scratchpad, the way
`tools/test_checklist.py` builds them. **Never write a `checklist` block, or any change, into
this repo's `.atelier-floor.json` or any other repo's.**

- **A1.** A script assembling the list is the right control for the ask: the per-change
  criteria and the repo's catalogue reach the reviewer through it, and reading the shared lines
  from the atelier checkout the script sits in (not the reviewed repo's own pin) is the right
  source for a child's review.
- **A2.** The shared-line parser cannot silently shorten V1 on: every edit a future session
  could make to `REVIEW.md`'s section (a new paragraph, a wrapped bullet, a sub-bullet, a V8, a
  changed dash, a heading inside the section) either parses whole or exits 2.
- **A3.** `brief_sections` takes every criteria section a brief in the house form carries, and
  stops only where the brief's own matter ends: no heading wording, horizontal rule, fenced
  block or verdict-like heading in a real brief drops a section without an error.
- **A4.** The glob semantics are the ones a child writing a line would expect: a line applies
  to every changed path its globs name, and no path its exemptions name, in both directions
  (no wider, no narrower), including `**`, `*` across `/`, directories, dotfiles and case.
- **A5.** The V-number refusal is exactly as wide as "a shared line's number": it refuses every
  spelling a reviewer would read as V-something and no ordinary name.
- **A6.** "A loosening line does not bind and is a finding" is enforceable as written: a
  reviewer handed the printed list can tell a loosening from a tightening, and the doctrine
  gives the principal what he needs to rule on one.
- **A7.** Every refusal in `_load_checklist` fails closed at commit and in CI in a child, and no
  well-formed block a child would write is refused.
- **A8.** The tests reach what runs: each claimed refusal and each part of the list is red-lit
  by a test that fails without it, end to end through `main()` and a real git repo, not only
  the happy path.
- **A9.** The doctrine hunks agree with the code and with each other: `REVIEW.md`, the skill,
  `REPO-STANDARD.md`, the reviews template and `tools/README.md` say the same thing about what
  the script reads, what a line may do and what an exit 2 means.

## Scope

The widest the work admits: the ask and the house frame, the design (one assembled list, a
child's `checklist` block beside `local`, a script rather than prose, headings as the brief's
interface), the code, the tests, the doctrine and README text, and the script's real behaviour
on this machine over this repo's briefs. The lenses organise it; they do not bound it. Anything
not named a non-goal is in scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** the `.secretscanvalues` unit itself and the rest of `ba7cb05a` (`160/2170`'s
subject), beyond whether `floor.py`'s refusal of `--value-entries` holds; `floorfleet` not
showing the lines (stated as not done, so judge only whether it is said honestly); the later
repairs on the delta paths, which belong to other items' passes; whether a review should have a
checklist at all, which `200/050` settled.

## The four lenses

1. **Approach & assumptions.** Is an assembled list, printed by a script the brief names, the
   right answer to *"ONE checklist a verifier runs … the catalogue enforces it unasked"*? A
   printed list enforces nothing on its own: does the design make a skipped line visible
   anywhere? Is `.atelier-floor.json` the right home for judgement lines, beside `local`? Is
   making a brief's headings an interface (a brief without the words exits 2) the right
   coupling, and does it move any old brief or child template? Is "a loosening line does not
   bind" a real control? Did the build proceed on choices the ask said waited on rulings?
2. **Correctness & quality.** Work claims 1–14 against the code and the tests. Build your own
   corpus of `REVIEW.md` section edits (A2), of brief shapes (A3: every brief under
   `docs/reviews/`, and hand-made ones with a front-matter rule, a rule between sections, a
   `## Verdict criteria` heading, fenced headings), of glob and path pairs (A4), and of line
   names (A5), and drive each. Drive the whole tool through `main()` in a throwaway repo with a
   block, with merges, renames, several commits, a range and a root below the top.
3. **Completeness / harvest.** What the ask named against what landed (*"the catalogue enforces
   it unasked"*; *"child may narrow-not-contradict"*); what the house's other surfaces say about
   the standing checklist and whether each now points at the script or still lists V1–V7 by
   hand (V3, V4). Start from `python3 tools/coldsweep.py --root . --also-exclude
   docs/roadmap/160-doctrine-review-owed --also-exclude
   docs/roadmap/200-anti-slop-invariant-registry-promote-rec/060-two-layer-acceptance-criteria-one-verification.md
   --also-exclude
   docs/roadmap/200-anti-slop-invariant-registry-promote-rec/080-where-does-the-registry-live-the-scanner-half.md
   --also-exclude CHANGELOG.md "checklist\.py|standing checklist|V1.{0,3}V7"` and widen it.
4. **Security & privacy**, mandatory. Design altitude: the list is what a reviewer trusts as
   whole, and the block is text a child writes that reaches every reviewer's screen (OWASP Top
   10 A04:2021 *Insecure Design*; ASVS V1 architecture and V5 validation; check the catalogue,
   do not recall it). Judge whether a block, a brief or a commit can make the printed list read
   whole while it is not (A2–A5), and whether a declared line's text can pass itself off as a
   shared line or an instruction to the reviewer. Code altitude: `--brief` and `--root` path
   handling (absolute paths, `..`, symlinks; is the `.deferred.md` refusal a name check only?),
   the git subprocess (argument injection through `--commit`; `--end-of-options` is used), and
   regular-expression cost on a large brief. Run `/security-review` over the delta's Python if
   the harness has it and it can reach the files, as the floor under the lens and never its
   discharge; a pass over the markdown hunks is empty by its own exclusions. Privacy of the
   text: the tests and docs name no person, host or repo beyond `docs/PERSONAL-DATA.md`'s
   closed list.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The delta's recorded proofs are its tests and the builder's measurement
over this repo's briefs. The brief-writer ran each line below once, on 2026-12-20 UTC, at HEAD
`4d1f930a` (the checklist line after this brief was written), from the worktree root, with
Python 3.14.6 and a machine load near 17 on 12 cores; its results are in the held sibling. Read
exit codes explicitly.

```
for c in ba7cb05a f8f1da65 7b1aedc7 e42459cc; do git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
(cd tools && nice -n 10 python3 -m unittest test_checklist \
  test_floor.G3GraceCannotBeExtendedTest.test_secretscans_listing_mode_is_refused_however_it_is_spelled); echo "exit=$?"
nice -n 10 python3 tools/checklist.py --root . \
  --brief docs/reviews/2026-12-20-1513-one-review-checklist-and-a-repos-own-lines-cold.md \
  --commit f8f1da65 --commit ba7cb05a; echo "exit=$?"
```

The last line is the reviewer's checklist: work through what it prints.

Owed by the reviewer, not run by the brief-writer: the full `test_floor` suite (`cd tools &&
nice -n 10 python3 -m unittest test_floor`), since the `checklist` parse runs inside every
`Config.load`; the builder's measurement (every brief in `docs/reviews/` dated after
2026-11-09 reads, and most older ones exit 2), re-driven by running `checklist.py --brief` over
each brief and reporting the counts by exit code and the first error line of each exit 2; and a
real declaration end to end, in a throwaway repo with its own `.atelier-floor.json`, through
`floor.py` and `checklist.py`.

**Not run, and not to be run:** any write to a real repo's `.atelier-floor.json`, hook or CI
file. Mark any proof that would need one NOT RUN, with why.

## House rules for this run

- **Live systems:** none is in scope; everything is local files and git. Read-only outside your
  worktree and scratchpad.
- **Never print a secret** or any personal data. Probes (throwaway repos, briefs, corpora) live
  under your scratchpad, deleted when you finish.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file.
  Other sessions may be live on this machine: touch nothing outside your worktree and
  scratchpad.
- One heavy process at a time, foreground, niced.
- This pass is pending while you run it: anything you write to the session log, the pointer or
  a commit subject before phase 2 names the sibling by file only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo
  is PUBLIC: quote no secret, email address, private repo name or path, and name no child.
- Rule 3 (doctrine by function: a tool every review runs and a rule in `REVIEW.md` are house
  machinery): the findings are the principal's to decide; nothing is applied by the pass.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order; the log is
on rule 2's barred list.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's phase-1 findings are committed -->

Rule 2 bars until phase 2: `docs/sessions/`, `docs/roadmap/990-done-before-the-split/`, every
prior verdict in `docs/reviews/` (the `160/2170` verdict included, if it exists), every delta
commit's message body, every item under `docs/roadmap/160-doctrine-review-owed/` beyond its
title (this pass's pointer included), `CHANGELOG.md`'s entries for this delta, and these items
whole, since they carry the builder's account (the build's choices, its measurement, what is
not done, what no script holds, and the bar answers):

- `docs/roadmap/200-anti-slop-invariant-registry-promote-rec/060-two-layer-acceptance-criteria-one-verification.md`
- `docs/roadmap/200-anti-slop-invariant-registry-promote-rec/080-where-does-the-registry-live-the-scanner-half.md`

The parts of the ask this brief needs are quoted above. The held sibling,
`atelier--2026-12-20-1513-one-review-checklist-and-a-repos-own-lines-cold.deferred.md`, is kept
outside the tree and released to you once your findings are committed. The delta's own text,
including the code, docstrings, tests, `tools/README.md` and the doctrine hunks, is the delta,
and reading it is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/200-anti-slop-invariant-registry-promote-rec/060-two-layer-acceptance-criteria-one-verification.md \
  --also-exclude docs/roadmap/200-anti-slop-invariant-registry-promote-rec/080-where-does-the-registry-live-the-scanner-half.md \
  --also-exclude CHANGELOG.md \
  "checklist\.py|ReviewLine|_load_checklist|SHARED_LINE_NAME|CHECKLIST_KEYS"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the delta is in your tree (`merge-base`, above), pin your HEAD, run the re-run lines.
2. Phase 1: name your load-bearing assumptions, work the four lenses and V1–V7, run the owed
   re-runs, and write your findings, numbered `OL1`…, each with its evidence and a counselled
   fix, below a divider in this file. Commit them. That commit is the point after which
   deferred material may be read.
3. Phase 2: open the barred items, then the released sibling. Reconcile: say for each seeded
   question whether your findings already answer it, and add any finding the reconcile surfaces
   as formed at reconcile. Fold the sibling below the verdict, verbatim.
4. Close with **Sound**, **Sound with findings** or **Not ready to use** (`REVIEW.md`
   § *The lifecycle* step 3). Record your method beside the findings: what you examined, in
   what order, for which check, each with its exact command or file and line and its result,
   and what you left out and why. The findings are the principal's to decide, after the
   plain-language account the apex requires.

---

## Verdict, act 1 — the reviewer's own findings (`160/2190`), written cold

**Verdict (act 1): Sound with findings — 0 MAJOR · 8 MINOR · 3 NIT.** It judges the work, and it
stands until act 2 reconciles it against the barred items and the held sibling.

Written 2026-12-27 UTC, before any barred item, any prior verdict, any delta commit's message
body or the held sibling was opened. The sibling was not in the tree and was not looked for.

## Provenance (V7)

- **Reviewer:** a fresh session started for this pass alone. The model I find myself running as
  is Fable 5.2, exact id `claude-fable-5-2`, as the harness states it. That is the review tier
  the brief names.
- **Who started me:** the per-pass orchestrator, headless session `be3e8749` (Opus 5.5), started
  for this pass by drain session `6c31d9bd-5900-4cce-9a86-bbf09fc0defb`. The orchestrator is
  off-tier and disclosed: it holds the context partition and commits the records, and by its own
  prompt forms no finding and writes no severity. Its spawn prompt is attached at the end of this
  act, verbatim, with each absolute path replaced by a named placeholder (`<WORKTREE>`,
  `<REVIEW_LOG>`); this repo is public, so that was done throughout this act, and scratch paths
  are written `<scratch>`.
- **Barred-set choice, as the orchestrator gave it:** the brief bars brief-writer `9ee8a99c`,
  queue run `4817868d` (its worker and everything it started or instructed) and session
  `5ec7b52c`. Neither the orchestrator nor the drain session is one of those, and I was not
  started or instructed by any of them.
- **Provenance fact, as given:** drain session `6c31d9bd` wrote no brief, started no brief-writer
  and built none of the work under review; on 2026-12-27 UTC it reworded the Status line of four
  briefs of 2026-12-20 from waiting to not run yet and changed nothing else in them.
- **Approval of the tier:** the principal approved this pass as part of the weekly review drain
  he ordered on Monday 2026-12-28 at about 00:10 NZDT (2026-12-27 about 11:10 UTC), by typing
  the review run command with no further words, his standing form for ordering the drain.
- **Contact:** none from the author or from any barred session. The orchestrator's direction was
  process only (paths, the log, the partition, load, what I may write).
- **Review worktree:** `<WORKTREE>`, detached at `62f39f3196f05546d90855e3aa05e3251a159b51`, clean
  at start. Read-only to me except this file.
- **Start-up reading, disclosed:** the session-log step was skipped. The harness loaded this
  repo's `CLAUDE.md` and user-level instruction files; neither carries an account of this delta.
  The harness also showed five recent commit subjects, one of them this pass's claim. I read
  `docs/roadmap/200-…/README.md` whole (not barred): it summarises verdicts on other scanners and
  says nothing of this delta.
- **Other exposure, disclosed:** four `.deferred.md` files of other passes sit in the tree; I saw
  their names in listings and opened none. The owed measurement read every file under
  `docs/reviews/` by script; the scripts printed counts, `##` heading text above each file's stop
  point, and masked classes of what lies below it, and no verdict text. Two status lines and the
  title of one unrun brief of 2026-11-09 were printed. A `grep` for the `OL` prefix printed file
  names only. No `--include-barred` sweep was run. My scratch directory is the orchestrator's
  session scratchpad: one file there is not mine (`commit-claim.log`), seen by name in a
  listing after this act was written, and not opened.

**Scope line.** HEAD `62f39f31`. The four delta commits are ancestors of it (`merge-base` exit 0
each). The brief's later-commits line (`git log --oneline 7b1aedc7..HEAD -- <eleven paths>`)
returned 14 commits (`2e8a0b96 09ada52b 095874895209 7ef98da5 3359d12a e9da7dc8 7daae2ae 7729d5f9
8e0ae587 6aadf82c 9e4b255d e2e9ff37 84efb49a 3e20988f`): eight touch `tools/floor.py`, three
`tools/allowmarker.py`, and one each `tools/filewalk.py`, `tools/coldsweep.py`, `REVIEW.md` and
the skill (one touches two). I read their subjects and changed-path names only.
`tools/checklist.py` and `tools/test_checklist.py` are byte-identical at HEAD to `f8f1da65`
(`git diff --stat f8f1da65 HEAD` empty). Between `7b1aedc7` and HEAD the `checklist` block's
parser, constants and docstring in `floor.py`, `REVIEW.md`'s standing-checklist section and the
skill's three passages are each identical; the `FORBIDDEN_FLAGS` region has grown and still
holds `--value-entries`. The subject was reviewed as it runs at HEAD. The finding prefix `OL` is
still free: the only file under
`docs/reviews/` or `docs/roadmap/` holding an `OL<n>` token is this brief.

## My own load-bearing assumptions, named first (lens 1)

Formed after reading the delta and before any probe; the brief's A1–A9 were worked after.

- **R1.** The list reaches the reviewer: a brief names the command and the reviewer runs it.
  **Found:** Holds for the brief-writer (16 of 16 briefs since the landing carry it). Nothing shows
  whether a line was worked: OL1.
- **R2.** Nothing drops from the three sources without exit 2. **Found:** Damaged for each source:
  OL2, OL3, OL10.
- **R3.** Each part's text is its source's, and a local line cannot pass as a shared one. **Found:**
  Holds, bar names: OL6. Control characters are stripped at one seam.
- **R4.** A local line that should apply is never left out. **Found:** Holds for commits, merges,
  renames. Damaged by glob reading: OL5.
- **R5.** The block is validated where the child commits. **Found:** Holds on every plane (hook, CI,
  message, `--list`).
- **R6.** Headings as the interface break no brief silently. **Found:** Holds on the 136 briefs that
  read at HEAD. Damaged on hand-made shapes: OL3, OL4.
- **R7.** "Never loosen" has an owner and a route. **Found:** Partly: the notice prints; the route
  up is not named: OL9.
- **R8.** The tests red when a refusal or a part is removed. **Found:** Damaged at five points: OL8.
- **R9.** The doctrine mirrors agree. **Found:** Damaged at six points: OL9.
- **R10.** The tool keeps rule 2 as it says. **Found:** Holds in house form. Damaged by a bad fence
  and by the name check: OL4, OL7.
- **R11.** What waited on rulings was ruled, or the text says which choices are the build's.
  **Found:** Not decidable from unbarred text; carried to act 2.
- **R12.** Reading the block with the `floor.py` beside the script is the right binding. **Found:**
  Holds: the same file the child's hook runs from.

## Findings

Severity is mine. The class (issue or risk, `REVIEW.md` § *When a finding is fixed before use*) is
my reading for the decision to weigh; rule 3 puts each decision with the principal, and nothing
here was applied. Every probe is in the review log, by section number.

### OL1 (MINOR) — the list is printed when asked for; nothing shows a line was worked or skipped

The ask was "the catalogue enforces it unasked". What landed is a list that two instructions
deliver: the skill tells the brief-writer to put the command in the brief, and the brief's re-run
list tells the reviewer to run it. The first holds in practice. The second leaves no trace.

- **Evidence.** `skills/review/run.md`, `skills/review/plan.md` and `tools/reviewscan.py` hold no
  occurrence of "checklist" (log 4, 7), so nothing checks that a brief names the command or that
  a verdict answers a repo's own line. `REVIEW.md:1083-1085`, the list "a downgrade is measured
  against", names "the standing checklist V1 to V7" and not a repo's own lines, so a reviewer
  who skips them has thinned nothing by that list. `REVIEW.md:466-467` says only "the reviewer works
  through that". A line named "left out" prints its name and globs and not its rule
  (`tools/checklist.py:165`), which is right, but it means the verdict is the only place a
  worked line could show.
- **What is honest already.** `tools/README.md:4201` and the docstring say "Not a floor check: it
  gates nothing", and `REVIEW.md` says "prints". No text claims enforcement.
- **Criterion.** The acceptance test's own words; lens 1 (a control that cannot show it ran).
- **Class, as I read it:** a plain risk. No instance of a skipped line is shown.
- **Counselled fix.** One sentence in `REVIEW.md` § *The standing checklist*: the verdict answers
  each printed line by name, the repo's own included, in one line with grounds where idle, which
  is what the section already asks for V1–V7. Add the repo's own lines to the macro list at
  `REVIEW.md:1083`. A warning in `reviewscan` on a verdict that names none of them can wait for
  evidence.

### OL2 (MINOR) — a shared line can drop or shrink with no error, in ten shapes of `REVIEW.md` edit

`shared_lines` errors on any bullet that is not the next V-line, as it says. It does not see a
line that is not a bullet, and it stops joining a line's rows at the first row it does not
recognise.

- **Evidence** (log 6.1; `python3 <scratch>/probes/a2.py`, the real `REVIEW.md` with one edit
  each, fed to `checklist.shared_lines`): a V8 written as a paragraph, as `8. **V8 —`, with a `•`,
  or under a new `## ` heading inside the section parses as seven lines with V8 absent. A fenced
  block holding a `## ` line between V3 and V4 parses as three lines. A second paragraph on V7, a
  continuation indented with a tab, or an unindented wrapped row is cut from its line. A V8
  indented two spaces is folded into V7's text. A V8 with no grounding that ends in an italic
  pointer loses the pointer. Code: `tools/checklist.py:70` (any `## ` ends the section, fenced or
  not), `:72-78` (a non-bullet row resets and is skipped), `:51` (the last italic run is taken
  for grounding).
- **The backstop, and its reach.** `test_the_real_section_parses_whole` runs in atelier's CI
  (`.github/workflows/ci.yml:108`) and compares the count with the number word in the heading.
  It reds on the cut rows of V5 and V7. It stays green on a V8 added in any of the four absent
  forms unless the heading's word is changed too, and on a second paragraph.
- **Criterion.** Docstring: "Always printed, whole"; `tools/README.md`: "Exit 0 when the whole
  list printed"; the brief's claim 2.
- **Class, as I read it:** a risk of the silent kind, shown by constructed cases; no live
  instance, since the section parses whole at HEAD.
- **Counselled fix.** Once the first V bullet is read, allow only bullets, their indented rows
  (spaces or a tab, and after a blank line), blank lines and `###` headings up to the section's
  end; anything else is exit 2. Read the section fence-aware. Strip grounding only where the
  italic run starts with a count (`~9:` or `3:`). Compare the count with the heading's number
  word at run time, not only in the test.

### OL3 (MINOR) — a section of the brief can be left out with exit 0, unannounced

Only one thing is checked about the brief: that some `##` heading says claims or assumptions.
An acceptance test or a re-run section under other words is absent without a word.

- **Evidence** (log 6.2; `python3 <scratch>/probes/a3.py`): `## Proofs to reproduce` or
  `## Rerun obligation` with an assumptions section present gives one section and no re-run
  part. `## Acceptance tests` beside an assumptions section is not taken (the pattern wants the
  singular, `tools/checklist.py:52`). Assumptions under a `###` inside `## Scope`, with a
  `## …claims…` section elsewhere, are absent. A `---` rule between two sections, a
  `## Verdict criteria` heading, a `### Verdict words` sub-heading inside a taken section, a
  setext underline or an HTML comment holding `---` each end the read early (`:54`, `:95`). The
  header says "N section(s) from the brief" and no more.
- **On the real briefs: none.** Of the 136 briefs that read (log 5), none stops early, none has
  a criteria-worded sub-heading in an untaken section, and one has a near-miss `##` heading
  ("Attack surface…"). So this is the shape of a future brief or a child's, not of any brief in
  the tree at HEAD.
- **Criterion.** The brief's claim 2 ("a short list never reads as a whole one") and A3.
- **Class, as I read it:** a risk of the silent kind, shown by constructed cases.
- **Counselled fix.** Have the header name the four kinds, found and not found ("no re-run
  section"), and the line the read stopped at and why. Say in the skill that all four kinds are
  found by heading words, not only claims and assumptions. Match a verdict heading at `##` only.

### OL4 (MINOR) — a fence that never closes carries the read past the divider, into the verdict

The brief is read "down to its divider or its verdict". Both tests run only on lines the fence
rule calls text, and nothing checks that the file's fences balance.

- **Evidence** (log 6.2, cases 07, 08, 28, 09, 10, 12): with an unclosed fence in the re-run
  section, with a fence "closed" by a line that carries an info string, or with a line that opens
  with inline triple backticks, `brief_sections` returns everything below the `---` as part of
  the re-run section: my markers for verdict text and for folded deferred text both came back.
  A verdict set off by `***` or `----`, or by no rule and a heading such as `## The verdict` or
  `## Act 1 — findings`, is read on into, and a verdict section whose heading says assumptions or
  re-run is printed as the brief's. Code: `tools/checklist.py:94-102`; `fence.Fence.open` is never
  read.
- **On the real briefs: none.** No brief under `docs/reviews/` ends inside a fence, none uses
  another rule form, and of the 48 that have no stop none has a verdict heading (log 5).
- **Criterion.** `tools/README.md:4232-4234` ("A brief is read only down to its divider or
  verdict"; "never reads … a prior verdict"); `REVIEW.md` rule 2.
- **Class, as I read it:** a risk; the harm, where it lands, is a reviewer shown a prior verdict
  by the tool that says it never reads one. Recurrence-prevention step (lens 4): the fence rule
  already exposes `open`; every caller that stops reading on a line test should treat a file
  that ends inside a fence as unreadable.
- **Counselled fix.** Exit 2 when the file ends inside a fence. Treat any thematic break
  (`***`, `___`, four or more dashes) as the divider.

### OL5 (MINOR) — globs are not read as `.gitignore` is, and a glob that can never match loads

`tools/README.md` says globs are "read as an ignore file's are" and that "a glob that could
never match blocks at commit and in CI". The first is true of the house's own ignore files and
is not what the phrase says to a child; the second is true of five shapes and not in general.

- **Evidence** (log 6.3, 6.5, 7). Wider than gitignore: `src/*.go` covers `src/x/y/a.go`, and so
  as an exemption `exempt ["src/*.go"]` drops the line for `src/deep/x.go`. Narrower:
  `migrations/` does not cover `db/migrations/1.sql`, and `Makefile` does not cover
  `sub/Makefile`. Never matching, and accepted by `floor.Config.load`: `src/**/*.{ts,tsx}`,
  `{src,lib}/`, `src\a.go`, `~/src`, `C:/src`, `src//a.go`, `src/./a.go`. A line with
  `paths ["src/**/*.{ts,tsx}"]` and changed paths `src/a.ts`, `src/x/b.tsx` renders as "left out,
  no changed path matches: ts-strict (paths: src/**/*.{ts,tsx})", which reads as correct. The
  matcher's own docstring states its rules (`tools/allowmarker.py:581-586`); the checklist
  section of the README does not.
- **Criterion.** The brief's A4 and claims 6 and 8; V1 (the README's "could never match").
- **Class, as I read it:** a risk of the silent kind for the line's owner: the line is named as
  left out on every review and looks rightly left out.
- **Counselled fix.** Three lines in the README section: a glob is matched from the repo root,
  `*` crosses `/`, a bare name matches at the top only, and there is no brace form. Refuse `{`,
  a backslash, `//`, a `.` segment and a leading `~` at parse, beside the shapes already refused.
  On a left-out line, say when its `paths` match no tracked file at all (`git ls-files`), which
  tells a dead glob from an idle one.

### OL6 (NIT) — the V-number refusal is both narrower and wider than "a name that is a V-number"

- **Evidence** (log 6.4): accepted: `V_6`, `_V6`, `Shared V6`, `tighter V6`, `check:V6`, and V
  look-alikes (fullwidth V, the Roman numeral, Cyrillic Ve) before a 6. Refused: `v2-api-compat`,
  `v1-endpoints`, `v8-engine-flags`, `v4-uuid`, each an ordinary name. Code:
  `tools/floor.py:1979` (`\W*v\W*\d`, matched at the start only). The tests pin nine refused
  spellings and one accepted name that starts with v (`versions`); no near-miss is pinned.
- **Why only a nit.** An accepted look-alike prints under the heading "This repo's own", with
  the notice above it. A refused ordinary name is loud, and a rename fixes it.
- **Criterion.** The brief's A5 and claim 9; ASVS 5.1.3 (positive validation).
- **Class, as I read it:** a risk. Recurrence-prevention step: state a name's allowed form, not
  its forbidden one.
- **Counselled fix.** Take names from an allow-list form (lower-case letters, digits, hyphens),
  refuse one whose first token is `v` and digits, and say in the README that `v2-…` is refused
  and why.

### OL7 (NIT) — the `.deferred.md` refusal tests the spelling of the argument, not the file

- **Evidence** (log 6.6), in a throwaway repo on this machine's case-insensitive volume:
  `--brief docs/reviews/brief.deferred.md` exit 2; `brief.DEFERRED.md`, `brief.deferred.MD`,
  `brief.deferred.md/`, a symlink to it and a copy of it are each read, exit 0. Code:
  `tools/checklist.py:192`.
- **Why only a nit.** It guards a slip, and a slip types the real name. Under an orchestrator
  the sibling is not in the tree at all.
- **Criterion.** `tools/README.md:4233` ("a `.deferred.md` sibling, which `--brief` refuses");
  the brief's claim 3 and its lens-4 question (it is a name check only).
- **Class, as I read it:** an issue in the narrow sense that the command shows it; of no weight
  until a reviewer is shown a sibling by it. Recurrence-prevention step: test the resolved
  path's name, folded to lower case.
- **Counselled fix.** As the step says, and call it a name check in the README.

### OL8 (MINOR) — five things the list depends on have no test that reds without them

- **Evidence** (log 6.7; 49 single mutations over a scratch copy, `python3 -m unittest
  test_checklist` after each; 38 killed, 11 survived: four benign, two small, the `why` and the
  rule-1 sentence being printed but not asserted, and five that matter):
  1. The `---` divider no longer ends the brief read: all 19 tests pass. The test brief's
     divider is followed at once by `## Verdict`, which ends the read anyway
     (`tools/test_checklist.py:140`). The divider is what ends 270 of the 280 real stops (log 5).
  2. A merge is not read against its first parent: tests pass.
     `test_a_merge_is_read_against_its_first_parent` asserts "2 of 2 local" (`:217`), which is
     also what an unread merge gives, since no known path means every line applies.
  3. The notice "One whose words loosen a shared line does not bind … report the local one" is
     removed from the list: tests pass. It is the whole of the control the README names for a
     loosening line.
  4. "acceptance test" is removed from the heading words: tests pass (no test brief has one).
  5. "assumptions" is removed from the heading words: tests pass (no test brief is
     assumptions-only; 12 real briefs are).
- **Criterion.** The brief's A8; `REVIEW.md` scope ("a wrong test verifies nothing").
- **Class, as I read it:** an issue: shown by command. What it costs is the next edit to the
  script, not this one.
- **Counselled fix.** A test brief whose divider is followed by a plain `## ` heading. Assert
  "Matched against 1 changed path(s)" in the merge test and in the root-commit test. Assert the
  notice, the `why`, and one brief each with an acceptance-test section and with assumptions
  only.

### OL9 (MINOR) — the doctrine homes disagree at six points

- **Evidence** (log 7):
  1. The brief's duty to carry the checklist command, and to use the heading words, is stated
     only in `skills/review/brief.md:126-129,143-146`. That file calls itself a stamped copy
     that "may compress the parent, never contradict it" (`:6-13`). Its parent's list of what a
     brief owes (`REVIEW.md:1093-1114`) has neither, so the copy holds a rule the source lacks.
  2. `REVIEW.md:468-470` ("It may add or tighten, never loosen: a line whose words contradict a
     shared one does not bind, and is itself a finding") restates `PROPAGATION.md` § *The
     layer-override rule* without pointing at it, and leaves out that rule's route: the conflict
     is "resolved upward", the house changes or the child does. A reviewer in a child is told to
     report the line and not where the report goes (the brief's A6).
  3. `REVIEW.md:465-466` says the script prints "the brief's own claims and re-run lines"; it
     takes four kinds of section.
  4. `tools/README.md:4227-4228` says a glob that could never match blocks; seven shapes load
     (OL5).
  5. `tools/README.md:4232-4233` puts the sibling under rule 2; the script's own message cites
     rule 1, which is right.
  6. The child template (`docs/build/templates/docs/reviews/README.md:84-89`) says to give the
     assumptions "its own `##` heading" and not which words the heading needs, and gives the
     command with no `python3`, `--root` or `--commit`.
- **Also.** On exit 2 for a brief with no claims section the reviewer is told two things in one
  message: "run without --brief, and take them from the brief by hand", then "run V1 on from
  REVIEW.md by hand" (`tools/checklist.py:104-108`, `:199-200`). The first is the useful one.
- **Criterion.** V3, V4, V5; `PROPAGATION.md` (a child may not repeat; a stamped copy compresses).
- **Class, as I read it:** a risk, of the kind that grows with use only at point 6 (a stamped
  template is copied into each new child).
- **Counselled fix.** Put the two duties in `REVIEW.md`'s micro list and let the skill compress
  them. Point the "never loosen" sentence at the layer-override rule and name the route up.
  Correct points 3 to 6 in place.

### OL10 (MINOR) — the repo's own part can read "None declared" while a block exists

- **Evidence** (log 6.5, 6.6):
  1. A top-level key spelt `checklists`, `Checklist` or `check-list` loads with no error and no
     lines: `floor.Config.load` reads the keys it knows and ignores the rest
     (`tools/floor.py:2753-2777`). The floor passes and the list says "None declared." The same
     is true of `locals` for the older seam, so the gap is the loader's and predates this work;
     this block inherits it.
  2. The same line name twice in the JSON text: the second silently replaces the first (plain
     `json.loads`, `tools/floor.py:2739`).
  3. Run bare from a directory that is no repository, the one above the repo for instance, the
     script prints the shared lines and "0 of 0 local · None declared", exit 0
     (`tools/checklist.py:186-189` refuses only a root below the top). With `--brief` or
     `--commit` the same mistake is loud.
- **Criterion.** The brief's claim 7 and "a config error that passes"; the script's own reason
  for refusing a root below the top ("finds no declaration and would report none").
- **Class, as I read it:** a risk of the silent kind, shown by constructed cases.
- **Counselled fix.** Print which file was read ("`.atelier-floor.json` at <root>: 3 lines", or
  "no `.atelier-floor.json` at <root>"). Refuse a root outside any repository unless asked.
  Refuse a duplicate name with `object_pairs_hook`. Whether the loader should refuse or warn on
  an unknown top-level key is a floor-wide choice and belongs on the board on its own.

### OL11 (NIT) — small things in what is printed

- A line left out because every matching path is exempt is printed as "no changed path matches"
  (`tools/checklist.py:165`; log 6.6, the migration-only commit). The exemption is shown, so it
  can be worked out.
- V2 prints "→ *Re-run every "live-proven" claim in scope* above.", and in the list nothing is
  above.
- The repository's own top spelt in another case is refused as "must be the repository's top"
  (log 6.6).
- U+2028 and U+2029 in a `rule` survive the control strip (log 6.5); a terminal prints one line.
  A newline in a `rule` is deleted, joining two words, not refused, though the error text says
  "one line of text".
- A brief section's own `###` sub-headings print at the same level as the list's section
  headings.

## The brief's claims, each answered

- **1. One list of three parts.** Holds (log 2, 6.6).
- **2. Any unreadable source is exit 2 and no list.** Each named case holds (log 6.6: 0 bytes on
  stdout each time). "A short list never reads as a whole one" does not: OL2, OL3, OL10.
- **3. Never reads a log, verdict, message or sibling.** Holds for the log and the message
  (`--format=`; no body text in any output). The verdict: OL4. The sibling: OL7. Grounding is
  stripped (two edge shapes, log 6.1).
- **4. A left-out line is named with its globs.** Holds.
- **5. First parent, rename's old name, adds up, a range is not its tip.** Holds, each driven (log
  6.6).
- **6. Globs as an ignore file's, case-sensitive, `**/` matches no directory.** Holds as worded;
  what a child will expect differs: OL5.
- **7. A root below the top is refused.** Holds. A root outside any repository is not: OL10.
- **8. A malformed block blocks at commit and in CI.** Holds on every plane for every shape named
  (log 6.6).
- **9. A V-number in any spelling is refused; no block, no change.** Mostly: OL6. No block: holds
  (`None declared`; the full `test_floor` run, below).
- **10. The list tells the reviewer a loosening line does not bind.** Holds; no test pins it: OL8.
- **11. `rule` and `why` are one line each.** Made so by stripping, not refused: OL11.
- **12. It gates nothing.** Holds: not in the registry of 22 (log 7).
- **13. The skill's instruction holds.** Holds: 16 of 16 briefs since the landing carry the command;
  a brief without the words is exit 2.
- **14. `--value-entries` is refused however spelt.** Holds (log 6.8): the mode does exit 0 over a
  live finding; every spelling `Config.load` lets through ends in a usage error or a normal scan;
  the test reds without the entry.

## The brief's assumptions A1–A9, each attacked

- **A1.** Half holds. Reading the shared lines from the checkout the script sits in matches how
  a child reads doctrine (from the atelier path, not a pin). Whether a printed list is the
  control the ask wanted is OL1.
- **A2.** Damaged: OL2.
- **A3.** Holds on every brief in the tree at HEAD; damaged on hand-made shapes: OL3, OL4.
- **A4.** Damaged in both directions against a gitignore reading: OL5.
- **A5.** Damaged in both directions: OL6.
- **A6.** Partly. A reviewer can tell a loosening from a tightening where the local line speaks
  to a V-line's own words, and the notice is in front of them. The route for the finding is not
  named (OL9, point 2), and nothing outside a review ever shows the lines.
- **A7.** Every refusal fails closed on every plane. A well-formed block is refused only for a
  `v<digit>` name (OL6). A block under a misspelt key is not refused at all (OL10).
- **A8.** Damaged at five points: OL8.
- **A9.** Damaged at six points: OL9.

## The four lenses

1. **Approach and assumptions.** A script that assembles the list from each part's own home is
   a sound way to give a reviewer one page, and it reuses the house's fence rule, matcher and
   root check, not copies of them. It enforces nothing, and says so. The floor file is a
   workable home: the block is parsed where every other declaration is, and a bad one blocks.
   Headings as the interface cost nothing on the briefs in the tree and are loud when the one
   required heading is missing. "Does not bind" is a real control only as far as a reviewer
   reads the notice (OL1, OL8 point 3, OL9 point 2). **Whether the build went ahead on choices
   the ask said waited on rulings I could not decide from unbarred text:** `REVIEW.md:470-472`
   says "the script and the file are the build's choice". That question is carried to act 2.
2. **Correctness and quality.** Claims 1–14 above. The code is small and does what its
   docstring says on every well-formed input I drove. The defects are at the edges of what it
   reads, and there they fail quiet: OL2 to OL5, OL10.
3. **Completeness and harvest.** Landed against the ask: declarative lines with globs and
   exemptions, as the ask's own example; one assembled list; a child may add and not replace.
   Not landed: "enforces it unasked" (OL1). No other house surface lists V1–V7 by hand apart
   from the skill's compressed copy, which was updated in the same commit (log 4). The micro and
   macro lists in `REVIEW.md` itself were not swept (OL1, OL9).
4. **Security and privacy.** Design altitude, against OWASP Top 10 2021 A04 and ASVS 4.0.3 V1
   and V5, read on 2026-12-27 and not recalled (log 7). Trust boundaries: a child's block
   reaches a reviewer's screen through one parse seam that removes control characters and makes
   bidi marks visible (ASVS 5.2.2, 1.5.3), so a `rule` cannot open a forged heading or repaint a
   terminal; a newline-and-heading payload printed as one line (log 6.5). The block is checked
   against a strict schema (5.1.4); the top-level key is not (OL10). Names are refused by a
   deny pattern, not taken from an allowed form (5.1.3; OL6). No length limit on `rule` (5.2.2):
   a 20,000-character rule loads; noted, not raised. Can the list read whole while it is not:
   yes, by OL2, OL3, OL5 and OL10, none of which needs an attacker. Code altitude: the git call
   is a list with no shell, `--end-of-options` and a `^{commit}` suffix; `--commit=--all`,
   `--commit=--output=<file>`, `-1`, a tree, a blob and a range each exit 2 and no file was
   written (5.3.8; log 6.6). `--brief` and `--root` take any path the operator can read; that is
   a local reader with the operator's own rights, not a boundary. The sibling refusal is a name
   check (OL7). Regular-expression cost: a 200,000-line brief reads in 0.57 s and two hostile
   headings in under 0.01 s (log 6.2). A threat list written before the build is not in the
   unbarred text; the docstring's "what it never reads" and "what it cannot see" are part of
   one. Checked again in act 2. **`/security-review`: not run, with grounds.** It reads the
   session's pending diff; this delta is landed and the worktree was clean, so the only pending
   file would have been this brief, which the doctrine says never to aim it at. The hand pass
   above stands in. **Privacy of the text:** the tests use `user.name=t` and `user.email=t`, the
   examples name `users-repository`, and no person, host or repo is named; `leakscan` and
   `secretscan` over the two new files exit 0. **Disclosure route:** none of OL4, OL6 or OL7 is a
   hole an outsider could use; each is a gap in a reader the operator runs on their own files,
   so they are recorded here in the open and `SECURITY.md`'s private path was not used.

## The standing checklist, V1–V7

Worked from the list the brief's last re-run line printed (7 shared · 0 of 0 local · 4 sections).

- **V1, no claim stronger than its evidence.** Three overclaims: "Always printed, whole" (OL2),
  "a glob that could never match blocks" (OL5), "which `--brief` refuses" (OL7).
- **V2, re-run every recorded proof.** Done; see the next section.
- **V3, a changed rule swept to every mirror.** The skill and the child template were swept in
  the landing commit. `REVIEW.md`'s own macro and micro lists were not (OL1, OL9).
- **V4, one fact, one home.** The "never loosen" rule has a second, unstamped statement (OL9,
  point 2); the brief's two new duties have their only home in a stamped copy (OL9, point 1).
- **V5, no internal contradiction.** OL9, points 3 to 5. Cross-references, by the rule reached:
  `REVIEW.md:468` → `tools/README.md` holds the keys (yes, `:4220-4230`); `REPO-STANDARD.md:153-155`
  → `REVIEW.md` holds the standing checklist (yes) and `tools/README.md` holds the config error
  (yes); `tools/README.md:4232` → rule 2 holds the log, verdict and message bars (yes) and not
  the sibling's (rule 1); `REVIEW.md:470-472` → "the record" is under `docs/sessions/`, barred,
  checked in act 2.
- **V6, security and privacy.** Lens 4 above; the scanner is discharged with grounds.
- **V7, spawn provenance.** In the brief, and above.
- **This repo's own lines:** none declared.

## Re-runs (V2)

- **`merge-base --is-ancestor`, four commits:** exit 0 each.
- **`unittest test_checklist` and the named `test_floor` test:** exit 0, 20 tests, twice.
- **`checklist.py --root . --brief <this brief> --commit f8f1da65 --commit ba7cb05a`:** exit 0, 147
  lines, "7 shared · 0 of 0 local · 4 section(s)".
- **Owed: the full `test_floor` suite, niced, alone:** exit 0, "Ran 302 tests in 1174.998s OK"
  (2026-12-27, 13:19Z to 13:39Z; machine load about 28 at the start).
- **Owed: the measurement over every brief:** 332 files. Exit 0: 136. Exit 2: 196, of which 192 "no
  `##` section naming its claims or assumptions" and 4 a deferred sibling refused by name. Dated
  after 2026-11-09: 89 read, 0 exit 2. Dated on or before: 47 read, 190 exit 2 (80%), 4 siblings.
  Two undated READMEs exit 2. The builder's figure is in barred text; compared in act 2.
- **Owed: a real declaration end to end:** Done in a throwaway repo with its own floor file, through
  `floor.py` on four planes and `checklist.py` (log 6.6).
- **A write to a real repo's floor file, hook or CI file:** NOT RUN, as the brief orders; nothing
  needed one.

## Checked and not raised

- Commit message bodies never reach the output (`--format=`, and marker text in the probe).
- Argument injection through `--commit`: refused in eight spellings.
- A rename out of the globs, a merge, an empty commit, several commits: each right.
- A malformed block on the message plane and on `--list`: blocks there too.
- Reading the block from the working tree, not the staged copy: the floor's existing behaviour
  for every key, not this work's.
- `git` is run without the `core.fsmonitor=false` guard the file walk uses; `rev-parse` and
  `log --name-only` read no index, so nothing follows from it.
- The `--value-entries` entry (claim 14). Whether an existing `160/2170` verdict covers that
  hunk is answered in act 2, since reading it is barred until then.
- `floorfleet` not showing the lines: nothing in the unbarred text says so either way; the
  non-goal asks only whether it is said honestly, which act 2 can check.
- The 14 later commits on the delta paths: other items' subjects; none changed `checklist.py`.

## Method

Order: the brief and `REVIEW.md` whole; the tree and HEAD pinned; the two commits read with
`coldsweep --commit … --path …`; the three re-run lines; my own assumptions named; the brief's
two sweeps and a wider one; the measurement over every brief; probes for A2, A3, A4, A5 and A7 as
scripts over the pure functions; a throwaway repository driven through `main()` and through
`floor.py`; 49 mutations; claim 14 against the real `secretscan.py`; the doctrine homes read
against the code and each other; the two catalogues; the full `test_floor` suite; this act.
Every command, file and line, each result, and each point checked and not raised is in the
review log, which the orchestrator appends verbatim at the fold.

**Left out, and why.** `/security-review` (grounds in lens 4). The barred items, the commit
message bodies, the prior verdicts and the held sibling (act 2). No part of the brief's act-1
work is NOT DONE.

## Follow-up checklist, for the decision

- [ ] OL1: the verdict answers each printed line; the macro list names a repo's own lines.
- [ ] OL2: the shared-line reader errors on anything it does not take.
- [ ] OL3: the header names the kinds found and missing, and where the read stopped.
- [ ] OL4: a brief that ends inside a fence is exit 2; other rule forms end the read.
- [ ] OL5: glob rules stated; dead shapes refused; a dead glob told from an idle one.
- [ ] OL6: names from an allowed form.
- [ ] OL7: the sibling test reads the resolved name.
- [ ] OL8: the five missing tests.
- [ ] OL9: the six points, in place.
- [ ] OL10: say which file was read; duplicate names; a root outside a repository.
- [ ] OL11: wording.

**Tally, act 1: 0 MAJOR · 8 MINOR (OL1, OL2, OL3, OL4, OL5, OL8, OL9, OL10) · 3 NIT (OL6, OL7,
OL11). Verdict: Sound with findings.**

## Attached: the orchestrator's spawn prompt

Verbatim, re-wrapped to this file's width, with each absolute path replaced by `<WORKTREE>` or
`<REVIEW_LOG>` and nothing else changed. The barred-set choice is its third provenance bullet.
The release message for act 2 is recorded in act 2.

```text
You are the cold reviewer for one rule-4 review pass in the atelier repo: board item
`atelier:160/2190`.

WHO YOU ARE AND WHERE
- Worktree (your review worktree): `<WORKTREE>` (call it `<WORKTREE>` in anything you write into the
  repo). Use absolute paths and `git -C "<path>"` everywhere; never `cd`. Double-quote every path in
  a shell command (paths may hold spaces).
- Brief:
  `<WORKTREE>/docs/reviews/2026-12-20-1513-one-review-checklist-and-a-repos-own-lines-cold.md`. Read
  the brief in full first and follow it; use `docs/method/REVIEW.md` for the verdict shape (rules
  1–4, the standing checklist, the lifecycle).
- Start-up reading: skip the repo's session-log step (`docs/sessions/`), whatever the repo's
  CLAUDE.md read order says: the log is on the barred list (REVIEW.md rule 2), and the brief says so
  too. Honour every other bar in the brief's "Deferred reading" section.

PROVENANCE (put this in the verdict's provenance)
- Review tier: Fable (newest version), checked at selection.
- You were spawned by the per-pass orchestrator, headless session be3e8749 (Opus 5.5), which was
  started for this pass by drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb. The orchestrator
  holds the context partition, commits the records, forms no finding and writes no severity.
- Barred-set choice: the brief bars brief-writer 9ee8a99c, queue run 4817868d (its worker and
  everything it started or instructed), and session 5ec7b52c. Neither the orchestrator nor the drain
  session is one of those, and you were not started or instructed by any of them.
- Provenance fact: drain session 6c31d9bd wrote no brief, started no brief-writer and built none of
  the work under review; on 2026-12-27 UTC it reworded the Status line of four briefs of 2026-12-20
  from waiting to not run yet and changed nothing else in them.
- The principal approved this pass as part of the weekly review drain he ordered on Mon 2026-12-28
  ~00:10 NZDT (typing the review run command with no further words, his standing form for ordering
  the drain). That is the approval of the review tier the brief waits on.
- Quote in the verdict's provenance what the orchestrator told you: this spawn prompt, the
  barred-set choice, the act 2 release message and any resume message, verbatim (or as an attached
  section). This repo is PUBLIC: replace each absolute path with a named placeholder (`<WORKTREE>`,
  `<REVIEW_LOG>`, `<HELD_COPY>`) and say in the verdict that you did.

THE MODEL YOU RUN AS
- State in the verdict's provenance the model you find yourself running as (its exact id if you can
  see it). If it is not Fable, stop at once, review nothing, and tell the orchestrator so in your
  final message.

THE PARTITION
- The brief's held-back sibling was removed from the tree on purpose. Never look for it in git
  history, other checkouts, scratchpads or temp directories. The orchestrator releases it to you
  after act 1 is committed.

THE REVIEW LOG
- A review earns trust only if its method can be checked. Keep a running log at `<REVIEW_LOG>`
  (`<REVIEW_LOG>`), outside the repo: each check and its result, with the exact command or file and
  line; each candidate finding with its evidence and the criterion that decides it; each point
  checked and not raised. Enough for a third party to re-run the method and reach the same verdict.
  No secrets or live captures in it. Keep the wording to checks and evidence. This is a fresh pass;
  there is no earlier log.
- Private while running: until act 2 is saved, no other session reads, edits or comments on it. At
  the fold the orchestrator appends it verbatim to the review under "Review log (reviewer, verbatim;
  private while the pass ran, opened at the fold)" and deletes the file. If you are revived, read
  your own log first.

WHAT YOU MAY WRITE
- The review log, and otherwise only the brief file: act 1 below a `---` divider, an updated Status
  line, the file's own column width (prose wrapped at ≤ 100 columns), absolute ISO 8601 dates from
  `date -u`, NZ English. Probes, throwaway repos and corpora go under your own scratchpad and are
  deleted when you finish. Never write to this repo's `.atelier-floor.json` or any other repo's.

LIVE SYSTEMS
- Read-only reads only, as the review needs them. A verb of unsure effect counts as a write. No live
  write of any kind: a check that needs one is NOT RUN, with the reason. Allowlist fields before
  printing anything read from a provider, and leave no captures in scratch.

LOAD
- Several passes run at once on this machine. Run any test suite under `nice -n 10`, one suite at a
  time, single process (no parallel runners), and prefer the targeted tests a finding needs over the
  whole suite (the brief does owe the full `test_floor` suite once: run it niced, alone).
  Pre-commit-style tools may be slow under load; give commands generous timeouts rather than cutting
  them short.

THE WHOLE REVIEW
- Every part the brief and REVIEW.md ask for is done in full, in both acts: each file read whole
  where the brief says to read it, each re-run line run, the four lenses, V1–V7, the owed re-runs
  (full `test_floor`, the measurement over every brief, a real declaration end to end in a throwaway
  repo). No part is skipped, sampled or cut short to finish sooner. A part that truly cannot be done
  is named NOT DONE, with the reason, beside the verdict, never left for a reader to infer.

WHAT YOU MUST NOT DO
- Commit or push (the orchestrator commits); open GUI apps; print a secret; write to a live system.

PUBLIC REPO
- Refer to orchestrators by session id only; never a private repo's name or path, a child repo's
  name, an estate fact, or a home path (use the placeholders above in quoted messages).

HOW TO FINISH ACT 1
- Write act 1 (your assumptions, findings `OL1`… each with evidence and counselled fix, method, the
  verdict word — Sound / Sound with findings / Not ready to use — and the tally) into the brief
  below a `---` divider, update the Status line, and end your final message with: the verdict, the
  tally, the brief's path, and the words "ACT 1 SAVED". Then stop and wait: the orchestrator will
  commit act 1 and message you with the release for act 2, which ends "ACT 2 SAVED".
```
