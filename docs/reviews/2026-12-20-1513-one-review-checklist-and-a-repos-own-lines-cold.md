# Cold pass — the one list a reviewer works through, and the lines a repo may add to it (`200/060`, `200/080`) (`160/2190`)

**Status: VERDICT 2026-12-27 UTC — Sound with findings, 0 MAJOR · 8 MINOR · 4 NIT (`OL1`–`OL12`).
Cold pass run on Fable (`claude-fable-5-2`), both acts, below the divider. The findings are the
principal's to decide (rule 3); nothing was applied. The held sibling and the reviewer's log
are folded below the verdict by the orchestrator. Queued 2026-12-20 UTC; act 1 committed as
`40da4004`.**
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
outside the tree and released to you once your findings are committed. (Pass run: it is now
folded verbatim below the verdict, under *Deferred sibling, folded below the verdict*.) The delta's own text,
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

## Verdict, act 2 — the reconcile and the final verdict (`160/2190`)

**Final verdict: Sound with findings — 0 MAJOR · 8 MINOR · 4 NIT (`OL1`–`OL12`).** The word judges
the work. Nothing read in phase 2 changed the evidence, the severity or the class of an act 1
finding. One finding was formed at reconcile (`OL12`, a NIT), and three act 1 findings gained a
point each, marked below.

Written 2026-12-27 UTC, after act 1 was committed as `40da4004` (checked before anything was
opened: `git log` showed it at HEAD and the tree was clean). Same reviewer, same model
(`claude-fable-5-2`), same worktree. The orchestrator's release message is attached at the end
of this act, verbatim, with its one absolute path replaced by `<HELD_COPY>`.

## What was opened in phase 2, in order

1. The held sibling, whole (74 lines).
2. The two intent items, `200/060` and `200/080`, whole, and the pointer `160/2190`, whole.
3. The message bodies of `f8f1da65`, `7b1aedc7`, `e42459cc` and `ba7cb05a`.
4. `200/050` and `200/070` (never barred; read for the rulings), the mining record under
   `docs/sessions/` (its candidates, its below-threshold list and its § *How the registry would
   be checked — PROPOSALS*), the archived approval item, and two session passages of 2026-07-23.
5. The `CHANGELOG.md` entry for this delta, and one row of the build's session file.
6. The `160/2170` brief (its header, its scope bullets and its lines naming `floor.py`) and its
   pointer. **No `160/2170` verdict exists in this tree at `40da4004`:** that brief has no divider
   and one commit in its history, the briefing.

## The sibling's re-run results against mine

The same in every line: four `merge-base` exits of 0; 20 tests passing; the checklist command
exit 0 with 147 lines and "7 shared · 0 of 0 local · 4 section(s)"; the `f8f1da65` read 771
lines; the two sweeps 30 hits over 948 files and 34 hits.

## The seeded questions, each answered

1. **The V-number pattern's width.** Answered by `OL6`, both ways: `V_6` and `_V6` load;
   `v2-api-compat` and `v1-endpoints` are refused.
2. **`**/` widening.** Answered by `OL5`, with one probe added at reconcile. `*` does cross `/`,
   so `src/**/*.go` already covers `src/a/b/c.go` and the rewrite adds only `src/a.go`. As an
   exemption the rewrite mostly gives what gitignore gives (`src/**/gen/` exempts `src/gen/`),
   with one wider case: `exempt ["docs/**/"]` exempts `docs/a.md`, where gitignore's pattern
   names only directories below `docs`. Added to `OL5`'s evidence.
3. **Brief stop conditions.** Answered by `OL3`: front matter is loud; a rule between sections,
   `## Verdict criteria` and `### Verdict …` drop later sections with exit 0. No brief under
   `docs/reviews/` has such a shape (0 of 136).
4. **"One line each".** Answered in act 1 (claim 11, lens 4, `OL11`): not refused, but made so.
   The floor's one parse seam removes newlines and other control characters from every string,
   names included, before the block is read, so a newline-and-heading payload prints as one
   line and a forged heading cannot open. U+2028 and U+2029 survive. No finding beyond `OL11`.
5. **`checklist: null`.** Fails closed with a clear message on every plane (act 1, log 6.6).
   The asymmetry is real and on the safe side: `{"local": null}` loads as no checks,
   `{"checklist": null}` is refused. No finding.
6. **Which `REVIEW.md`.** Act 1's A1 answer stands: a child reads doctrine from the atelier
   checkout, not from a pin; the hook runs from the same checkout, and a child's CI floor
   floats at atelier's `main` unless the child pins it
   (`docs/build/templates/workflows/floor.yml:37-46,96`). So the list, the hook and CI each read
   the house's current text by default. The question adds one thing I had not raised: the list
   names neither the checkout nor the commit its shared lines came from, so a verdict cannot
   show which V-list it worked. Folded into `OL10`'s counsel; no new finding.
7. **Enforcement.** Answered by `OL1`. It is said honestly: the README and the docstring say
   "gates nothing", the commit body says the words are "the reviewer's to catch", and
   `200/060`'s own third answer says a loosening line "shows nowhere".
8. **The waited-on rulings.** Settled below, under *Carried from act 1*.
9. **Heading interface reach.** In this repo: answered by the measurement and `OL3`. In
   children: **NOT DONE**, with grounds: no child repository is in this worktree, the brief
   names none, and this public record may name none. What can be said from here is that an
   older stamped template gives the assumptions as a bullet field, so a child's brief written
   from it would be exit 2, which is loud, and the message tells the writer what to add.
10. **Overlap with `160/2170`.** `e42459cc` removed `tools/floor.py` from the `160/2170`
    pointer and in the same commit added the flag to this pointer, so one pass per subject is
    kept at the pointers. The `160/2170` brief still scopes the hunk and says of the drop that
    "Neither says where those parts are reviewed"; for the `floor.py` half this pointer does
    say. That sentence is a record point for the `160/2170` pass and the principal, not a
    finding on this delta. No `160/2170` verdict exists to cover the hunk, so claim 14's answer
    here (it holds) is the only one on record.
11. **The builder's measurement.** Reproduces. "73 of 73" was true of the briefs present on
    2026-12-14; 16 more were written on 2026-12-20, and 89 of 89 read at HEAD. Of the older
    ones 190 of 237 exit 2. An old subject passed again gets a new brief, so an old brief
    meets the script only by a run such as this measurement, and then it is told what to do.

## Carried from act 1, settled

- **Were the build's choices ruled (R11, lens 1)?** The mining record's proposals 2 and 3 are
  the two layers ("repo-specific catalogues appended locally … child may
  narrow-not-contradict") and the one pass ("assembled with the per-review brief's
  task-specific questions"). The section README and `200/070` record the principal's
  2026-07-23 approval as "S1–S5 / V1–V7 ALL APPROVED" with "Approved seams/homes are the
  record's proposals unamended". I found no line in his own words on proposals 2 and 3; that
  the approval reaches them is the sessions' reading. The build stays inside those two
  proposals, bar "enforces" (`OL1`). Four things go beyond them, and the work says so in three
  places (`200/060`, `REVIEW.md:470-472`, the commit body): the script, the floor file as the
  home, the key names, and headings as the brief's interface. That is honest and is not a
  finding. It does mean this decision is the first time those four are put to him, and two of
  them (the key names, the heading words) are interfaces that harden as briefs and blocks are
  written: 16 briefs already carry the command.
- **"The record" cross-reference (V5).** `REVIEW.md:470` reaches the rule it names: the record's
  proposals 2 and 3 are the two layers and the single pass.
- **`floorfleet` not showing the lines.** Said honestly, in `200/080` ("`floorfleet` does not
  show these lines yet"). It is not said where a child reads how to declare a line
  (`tools/README.md:4191-4234`), while the older `local` seam is described as shown on the
  board. Added to `OL9` as a seventh point.
- **A threat list before the build.** Not found: `OL12`.
- **A repo line of atelier's own.** `200/060` says none was declared "since no repo-specific
  rule was grounded for one, so no real declaration has run". The record's one candidate (a
  code-robustness list for the instruments) it calls a single incident, so that is consistent.
  My throwaway declaration (log 6.6) is, as far as the record shows, the first real one driven
  end to end.

## Formed at reconcile

### OL12 (NIT, formed at reconcile) — no list of threats was written before the build

- **Evidence.** `200/060` holds the bar's three answers and no enumeration of who or what could
  attack the surface or what it trusts. The commit body and the build's session row hold none.
  The script's docstring answers two threats (what it never reads; what it cannot see). The
  ones nobody named are where three findings landed: the brief as untrusted input (`OL4`), the
  config key (`OL10`), a look-alike name (`OL6`). The oldest threat, a child's text repainting
  the reviewer's screen, was already answered by the floor's parse seam, which the block
  inherits.
- **Criterion.** `REVIEW.md` lens 4: "enumerate the design's threats before building it …
  Absent enumeration is the finding."
- **Class, as I read it:** a risk. Recurrence-prevention step: the intent record of a tool that
  reads text others write carries a threats line beside the bar's three answers.
- **Counselled fix.** Four lines in the docstring: what the script trusts (`REVIEW.md`, the
  floor's parse seam), and what it does not (the brief, the block's words, the commit name).

### Added to act 1 findings at reconcile (no change of severity)

- **OL5:** `exempt ["docs/**/"]` exempts `docs/a.md` (seeded question 2).
- **OL9, point 7:** the README's checklist section does not say that `floorfleet` does not show
  a repo's lines; the intent record does.
- **OL10, counsel:** have the list say which `REVIEW.md` it read, by checkout and commit, beside
  which floor file (seeded question 6).

## For the decision (rule 3: the principal's; nothing was applied)

No finding is a MAJOR, so by `REVIEW.md` § *When a finding is fixed before use* no re-check of
fixes is owed, whatever is fixed. My reading of each finding's class, for the ask to carry:

- **Shown by a command on the work as it stands (issues, all small):** `OL8` (tests that do not
  red), `OL7` (the sibling name check).
- **Silent kind of risk, shown only by a constructed case:** `OL2`, `OL3`, `OL4`, `OL5`, `OL10`.
  None has a live instance in this repo: the shared section parses whole, and all 136 readable
  briefs read whole.
- **Plain risks:** `OL1`, `OL6`, `OL9`, `OL11`, `OL12`. Of `OL9`, point 6 (the child template)
  is the one that grows with use.
- **Beside the findings:** the four build choices named above are his to accept or change, and
  the `160/2170` brief's sentence about `e42459cc` is a record point for that pass.

## Not done, and left out

- **NOT DONE: children's briefs and brief-writing tools (seeded question 9).** Grounds above.
- `/security-review`: not run, with the grounds given in act 1's lens 4.
- Everything else the brief and `REVIEW.md` ask of either act was done in full.

Scratch probes and the throwaway repository are deleted. The probe scripts are in the review
log's appendix. The held sibling and the review log are for the orchestrator to fold below
this verdict; I folded nothing.

**Final tally: 0 MAJOR · 8 MINOR (`OL1`, `OL2`, `OL3`, `OL4`, `OL5`, `OL8`, `OL9`, `OL10`) · 4 NIT
(`OL6`, `OL7`, `OL11`, `OL12`). Final verdict: Sound with findings.**

## Attached: the orchestrator's release message for act 2

Verbatim, re-wrapped to this file's width, with the one absolute path replaced by `<HELD_COPY>`
and nothing else changed. The harness delivered it under the line "The coordinator sent a
message while you were working:" and closed it with "Address this before completing your
current task."

```text
Act 2 released: act 1 is committed and landed on the mainline as 40da4004 (rebased onto the
mainline; brief file only), so you may now do phase 2.

You may now read the held sibling, this one file only: `<HELD_COPY>` (`<HELD_COPY>`). You may also
now open the material the brief bars until phase 2 (its "Deferred reading" list). Read your own
review log first if you need to re-orient.

Do phase 2 as the brief's Process step 3 and REVIEW.md say: reconcile each seeded question against
your findings, add any finding the reconcile surfaces as formed at reconcile, settle the items you
carried to act 2, and write the final verdict word and tally into the brief. Do not fold the sibling
into the brief yourself: the orchestrator folds it below the verdict, verbatim, and appends your
review log, at the fold. Same write limits as before (the brief and your review log only; no commit
or push). Delete your scratch probes and throwaway repo when you finish (the probe scripts are
already in your log's appendix).

This release message goes into the verdict's provenance verbatim, with each absolute path replaced
by its named placeholder (`<HELD_COPY>`, and `<WORKTREE>` / `<REVIEW_LOG>` where they appear), as
with the spawn prompt.

On your scratch note: the scratch directory is the orchestrator's session scratchpad;
`commit-claim.log` and `commit-act1.log` there are the orchestrator's commit-hook output logs, and
your disclosure of having seen the first by name is fine as written.

End your final message with the verdict, the tally, the brief's path and "ACT 2 SAVED".
```

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-27)

The text below is the brief's held sibling,
`2026-12-20-1513-one-review-checklist-and-a-repos-own-lines-cold.deferred.md`, copied verbatim.
Its brief-writer (`9ee8a99c`) saved it outside the repo and every worktree when the brief was
written; it was never committed. The per-pass orchestrator (headless session be3e8749, under
drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb) held it there unread, released its path to
the reviewer only after act 1 was committed and landed at `40da4004`, and folds it here after
act 2 was saved; the reconcile above answers it. The orchestrator formed no finding and wrote
no severity.

# Held sibling — `2026-12-20-1513-one-review-checklist-and-a-repos-own-lines-cold.md` (`160/2190`)

Released to the reviewer only after its phase-1 findings are committed. Written 2026-12-20 UTC
by the brief-writer (transcript id `9ee8a99c`, Opus 5.5), started by a fleet health sweep
(orchestrator `5ec7b52c`). These are the brief-writer's questions and observations from reading
the delta and the builder's account before writing. **None is a finding**: the brief-writer
forms no finding and writes no severity. Each is a question for the reconcile: say whether your
findings already answer it, and add any finding it surfaces as formed at reconcile.

## The brief-writer's re-run results (2026-12-20 UTC, HEAD `4d1f930a`, Python 3.14.6, load ~17/12 cores)

- `merge-base --is-ancestor`: `ba7cb05a`, `f8f1da65`, `7b1aedc7`, `e42459cc` all exit 0.
- `test_checklist` plus the one `test_floor` test: 20 tests, OK, about 6 s.
  (`test_checklist` alone: 19 tests, OK.)
- `checklist.py` over this brief with `--commit f8f1da65 --commit ba7cb05a`: exit 0, 147 lines,
  header `7 shared · 0 of 0 local · 4 section(s) from the brief` (acceptance test, claims,
  assumptions, re-run).
- The brief's two body-free `coldsweep --commit` reads: exit 0 (771 and 62 lines).
- The brief's deferred-section sweep: exit 0, 30 hits over 948 files; the lens-3 sweep: exit 0,
  34 hits.
- `git diff 7b1aedc7 HEAD -- tools/floor.py skills/review/brief.md`, read whole: no changed line
  in the checklist parse, the `--value-entries` refusal, or the skill's checklist passages.
  The wider `git log` in the brief also lists `e2e9ff37` (coldsweep) and `8e0ae587`
  (concurrency wording), which touch the script's imports or `REVIEW.md`; not diffed.

## Seeded questions (unprobed by the brief-writer)

1. **The V-number pattern's width.** `SHARED_LINE_NAME` is `\W*v\W*\d`, matched at the start,
   case-insensitive. `\W` excludes `_`, so does `V_8` or `v_1` pass as a name while the test
   says "every spelling"? And does it refuse ordinary names that start `v` and a digit
   (`v2-api-pinning`, `v1beta-routes`)? Too tight and not holding, both ways.
2. **`**/` widening.** `_matches` adds each glob with `**/` removed. With `allowmarker.ignored`'s
   matcher, does `src/**/*.go` minus `**/` (`src/*.go`) then match `src/a/b/c.go` anyway (if
   `*` crosses `/`), and does the same rewrite widen an `exempt` glob, so a line is exempted on
   paths the child did not name?
3. **Brief stop conditions.** `brief_sections` stops at the first text line that is exactly
   `---` or a heading matching `#{1,3} verdict`. A brief with YAML-style front matter, a rule
   between the claims and the re-run section, or a heading such as `## Verdict criteria` or
   `### Verdict scale` before its criteria: claims present, so no exit 2, but later sections
   silently dropped? Does any brief in `docs/reviews/` have such a shape today?
4. **"One line each" not enforced.** `tools/README.md` says `rule` and `why` are one line each;
   `_load_checklist` checks only that each is a non-empty string. A `rule` holding a newline
   followed by `## Shared: ...` or `- **V8 — ...`: can a child's line forge a heading or a
   shared-looking line in the printed list (the lens-4 spoofing question)? Same for a line
   name.
5. **`checklist: null`.** `local` is read as `raw.get("local", {}) or {}`; `checklist` as
   `raw.get("checklist", {})`. Does `"checklist": null` fail closed with a clear message, and is
   the asymmetry intended?
6. **Which `REVIEW.md`.** The shared lines come from the atelier checkout the script sits in, not
   from the child's pinned atelier. A child reviewed with a newer or older checkout gets a
   different V-list than its pin. Intended (the newest house checklist always applies), or a
   V4 split between the pin and the list?
7. **Enforcement.** The ask said *"the catalogue enforces it unasked"*. The script prints;
   nothing checks that a verdict discharged each printed line, and nothing makes a brief carry
   the command (the skill says to). Is "enforces" met, or is it a list that still relies on the
   reviewer? Is that said honestly in the doctrine?
8. **The waited-on rulings.** The ask said the build *"waits on the 🎯 rulings above"*. The
   builder's note calls the script, the file, the key names and the heading interface "the
   build's choices, not the principal's". Were the rulings the item waited on given, and does
   the build stay within them?
9. **Heading interface reach.** The skill now requires a `##` heading with *claims* or
   *assumptions*; the template in `docs/build/templates/docs/reviews/README.md` (copied into
   children) says so too. Do children's existing briefs or brief-writing tools use other
   headings, so the script exits 2 there, and is that loud enough (the reviewer is told to run
   V1 on by hand and report it)?
10. **Overlap with `160/2170`.** The `160/2170` brief says `e42459cc` dropped `tools/floor.py`
    from its pointer "and neither says where those parts are reviewed"; `e42459cc` moved the
    `--value-entries` refusal into this pointer. Both briefs now scope it. Is one pass per
    subject kept, and does the `160/2170` brief's sentence need correcting (a record question
    for the principal, not this delta's)?
11. **Builder's measurement.** "73 of 73 briefs after 2026-11-09 read; most older ones exit 2".
    The count depends on the briefs present at the time; re-driven at your HEAD, does it still
    hold, and are the older exit-2 briefs ever re-run through the script (a re-pass of an old
    subject)?

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

The Fable reviewer's running log, kept outside the repo while the pass ran and appended here
verbatim by the orchestrator at the fold. No form fix was needed. The file outside the repo is
deleted.

# Review log — atelier 160/2190, cold pass (reviewer, running log)

Reviewer model: Fable 5.2, exact id `claude-fable-5-2` (as the harness states it).
Worktree: `<WORKTREE>`; log: `<REVIEW_LOG>`. All commands run with `git -C "<WORKTREE>"` or
absolute paths. Times UTC. `date -u` was read at 12:49:30Z (start) and 13:36Z; `uptime` at
13:19Z. Times between those readings are approximate, to within a few minutes.

## Act 1

### 0. Start-up (2026-12-27T12:49Z)

- Read the brief whole (`docs/reviews/2026-12-20-1513-one-review-checklist-and-a-repos-own-lines-cold.md`,
  380 lines) and `docs/method/REVIEW.md` whole (1139 lines). Session-log step skipped (rule 2).
- `git rev-parse HEAD` -> `62f39f3196f05546d90855e3aa05e3251a159b51`; `git status --short` -> clean.
- `git merge-base --is-ancestor` for ba7cb05a, f8f1da65, 7b1aedc7, e42459cc -> exit 0 each.
- `git log --oneline 7b1aedc7..HEAD -- <the eleven paths the brief lists>` -> 14 commits:
  2e8a0b96 09ada52b 095874895209 7ef98da5 3359d12a e9da7dc8 7daae2ae 7729d5f9 8e0ae587 6aadf82c
  9e4b255d e2e9ff37 84efb49a 3e20988f (subjects only read; subjects are not barred).
- `python3 --version` -> 3.14.6. `uptime` load averages 171 / 73 / 48 (several passes live).
- `ls docs/reviews | grep deferred` shows other passes' `.deferred.md` files exist in the tree
  (three names seen in a truncated listing). None opened; none is this pass's sibling.

### 1. Reading the delta, body-free (about 2026-12-27T12:52Z)

- `python3 tools/coldsweep.py --root <WORKTREE> --commit f8f1da65 --path tools/checklist.py --path
  tools/test_checklist.py --path tools/floor.py --path skills/review/brief.md --path
  docs/method/REVIEW.md --path docs/build/REPO-STANDARD.md --path
  docs/build/templates/docs/reviews/README.md --path tools/README.md` -> exit 0, 8 files, 621
  insertions, 10 deletions; read whole (771 lines of output, saved to scratch). Tool's footer: body
  not printed; 2 board-store files left out (the two 200/ items); 0 rule-2 barred touched.
- `python3 tools/coldsweep.py --root <WORKTREE> --commit ba7cb05a --path tools/floor.py --path
  tools/test_floor.py` -> exit 0; 2 files, 13 insertions, 3 deletions; read whole. Hunk: the
  `--value-entries` entry in `FORBIDDEN_FLAGS`, its comment, the test
  `test_secretscans_listing_mode_is_refused_however_it_is_spelled`, and a
  `DefermentLineTest` hunk (secretscan `VALUES_FILE`; 160/2170's subject, not judged here).
- `git diff --stat f8f1da65 HEAD -- tools/checklist.py tools/test_checklist.py` -> empty: both files
  are byte-identical at HEAD to the landing commit.

### 2. The brief's re-run lines (about 2026-12-27T12:54Z)

- merge-base line: exit 0 x4 (section 0).
- `(cd tools && nice -n 10 python3 -m unittest test_checklist
  test_floor.G3GraceCannotBeExtendedTest.test_secretscans_listing_mode_is_refused_however_it_is_spelled)`
  -> exit 0, "Ran 20 tests in 11.072s OK" (run twice; 13.7s the first time).
- `nice -n 10 python3 tools/checklist.py --root . --brief docs/reviews/2026-12-20-1513-…-cold.md
  --commit f8f1da65 --commit ba7cb05a` (cwd the worktree root) -> exit 0, stderr empty, 147
  lines. Header: "7 shared · 0 of 0 local · 4 section(s) from the brief". Sections taken:
  The acceptance test; The claims the delta makes; Load-bearing assumptions to attack; Re-run
  obligation. "None declared." under the repo's own part. This printed list is the checklist
  worked through in section 9 below.

### 3. My own load-bearing assumptions, named before the brief's A1–A9 were worked (lens 1)

Formed after reading the delta and before any probe (about 2026-12-27T12:57Z); written into
this log at the next log write, after the sweeps and the measurement had run.

- R1. The list reaches the reviewer: a brief names the command and the reviewer runs it; nothing
  else makes that happen.
- R2. The printed list is complete against its three sources: no shared line, local line or brief
  section drops without exit 2.
- R3. The printed list is faithful: each part's text is its source's, and a reader can tell which
  part a line came from (a local line cannot pass as a shared one).
- R4. Path selection errs safe: a local line that should apply is never "left out", across
  commits, merges, renames, roots and glob spellings.
- R5. The block is validated where the child commits, and skew between the atelier the script
  runs from and the floor the child's hook or CI runs does not open a gap.
- R6. Headings-as-interface breaks no existing brief or template silently.
- R7. "Never loosen" has an owner and a route: a reviewer can recognise a loosening and someone
  decides it.
- R8. The tests red when a refusal or a part of the list is removed.
- R9. The doctrine mirrors agree with the code and each other.
- R10. The tool keeps rule 2 as it claims (no verdict, message body or deferred sibling read).
- R11. The build was authorised: what waited on rulings was ruled, or the text says which choices
  are the build's own.
- R12. Importing `floor` from the script's own directory is the right binding for a child.

### 4. Sweeps (about 2026-12-27T12:56Z to 13:00Z)

- Brief's deferred-reading sweep, verbatim, with the four `--also-exclude`s, pattern
  `checklist\.py|ReviewLine|_load_checklist|SHARED_LINE_NAME|CHECKLIST_KEYS` -> exit 0, 30 hits
  over 948 files, 1198 excluded as barred. Hits only in: `docs/build/REPO-STANDARD.md:155`,
  `docs/build/templates/docs/reviews/README.md:87`, `docs/method/REVIEW.md:464`,
  `skills/review/brief.md:128,145,155`, `tools/README.md:3473,4191,4194,4195,4234`,
  `tools/checklist.py`, `tools/floor.py`, `tools/test_checklist.py`.
- Lens-3 sweep, verbatim, pattern `checklist\.py|standing checklist|V1.{0,3}V7` -> exit 0, 34
  hits. Beyond the above: `docs/method/REVIEW.md:450,1083-1085`; two `docs/method/census/` files;
  `docs/roadmap/200-…/050,070,110,README.md`; `tools/floor.py:287`.
- Widened sweep (same excludes), pattern `V1 (to|on|through|-|–) ?V?7|V1 on\b|V1[-–]V7|seven
  checks|\bV[1-7] (no claim|re-run|a changed|one fact|no internal|security)|…|"checklist"|review
  checklist|reviewer.s checklist` -> 30 hits; adds `docs/method/census/2026-11-16-1142-…:147`
  (REV27, "directive-only") and `2026-11-23-1813-…:229`; `skills/review/brief.md:143,157-159`.
- Not hit anywhere: `skills/review/run.md`, `skills/review/plan.md`, `docs/build/templates/CLAUDE.md`,
  `ADOPT.md`, `README.md`, `docs/method/PRINCIPLES.md` §6, `tools/floorfleet.py`.
- Read (not barred): `docs/roadmap/200-…/README.md` whole (says S1–S5 / V1–V7 approved
  2026-07-23, "all twelve shared-floor"); `skills/review/brief.md` whole;
  `docs/build/templates/docs/reviews/README.md` whole; `docs/build/REPO-STANDARD.md:120-160`;
  `tools/floor.py:2560-2890` (ReviewLine, `_load_checklist`, `Config.load`, `validate`),
  `tools/floor.py:2048-2090` (`strip_controls`); `tools/fence.py` whole;
  `tools/allowmarker.py:576-596` (`ignored`); `tools/coldsweep.py:308-313` (`repo_top`);
  `tools/filewalk.py:241-260`.

### 5. Owed re-run: the measurement over every brief (about 2026-12-27T13:00Z to 13:06Z)

Method: (a) the real CLI, `python3 tools/checklist.py --root . --brief <f>` for every
`docs/reviews/**/*.md` (332 files), stdout discarded, exit code and first stderr line kept
(`<scratch>/cli-measure.tsv`); (b) the pure function `brief_sections` over the same files with a
structural script (`<scratch>/probes/measure*.py`) that prints only counts, `##` heading text
above the tool's stop point, and masked classes of what lies below it. No verdict text printed
or read.

- CLI totals: exit 0 x136; exit 2 x196 = 192 "the brief has no `##` section naming its claims or
  assumptions" + 4 "--brief names a deferred sibling" (other passes' held siblings; refused by
  name, not opened by me).
- By the date in the file name: after 2026-11-09: 89 exit 0, 0 exit 2. On or before 2026-11-09:
  47 exit 0, 190 exit 2 (no claims/assumptions) + 4 deferred refusals. Undated: 2 (`README.md`,
  `withdrawn/README.md`), both exit 2.
- By month (exit0/exit2): 2026-07 14/66; 2026-08 1/39; 2026-09 0/20; 2026-10 3/54; 2026-11
  90/11; 2026-12 28/0.
- Why the 192 exit 2: 188 stop later with no claims/assumptions `##` heading above the stop (105
  of them carry `## Re-run obligation`, `## Scope`, `## The four lenses`, `## Process`: the older
  house form); 2 stop within the first 15 lines at a `---`; 2 have no stop (the READMEs).
- Kinds taken in the 136 exit 0: acceptance+claims+re-run 67; all four 39; assumptions only 12;
  acceptance+assumptions+re-run 9; claims+re-run 6; assumptions+re-run 2; claims only 1.
- Early-stop check (a `---` between brief sections dropping later ones): 6 files had a
  house-form heading after the stop; in all 6 the headings above the stop already run through
  `Process`, so the stop is the brief's end and the later heading is below the divider. Result: no
  early stop in the corpus.
- Read-past check: 48 exit-0 files have no stop at all; none has a heading that starts
  "verdict"/"act 1" (one H1 title contains the word "verdict"); status first words QUEUED 22,
  BRIEF 18, RETIRED 3, WITHDRAWN 2, none 1. Result: no file in the corpus where the tool reads past
  a verdict. No fence is open at end of file in any brief; no `***`/`___`/`----` rule in any.
- Near-miss check: among exit-0 briefs, 0 criteria-worded `###`/bold headings inside an untaken
  section; 1 untaken `##` heading with near wording ("Attack surface (named by the reviewer as
  its first act)").

### 6. Probes (about 2026-12-27T13:06Z to 13:19Z). Scripts under `<scratch>/probes/`; throwaway repos under `<scratch>/`.

#### 6.1 A2, the shared-line parser: `<scratch>/probes/a2.py`, 26 edits of `REVIEW.md`'s section fed to `checklist.shared_lines`

Baseline n=7. Each case is the real file with one edit.

- Parses whole (correct): 01 V8 as a proper bullet (n=8); 05 V8 under a new `###` heading (n=8); 17 CRLF
  (n=7); 22 heading reworded after the prefix (n=7).
- Exit-2 class (ChecklistError, correct): 08 V8 with an en dash; 12 a non-V bullet after V7; 13 a
  bullet in the intro prose; 18 V1 as a table row; 19 V6 deleted; 21 V3/V4 numbers swapped; 23
  heading at `###`; 24 `*` bullets; 25 `- **V8** — text`.
- PARSES SHORT, no error (candidate finding OL2):
  - 02 V8 as a paragraph with no dash -> n=7, V8 absent.
  - 03 V8 as `8. **V8 — …` -> n=7, V8 absent.
  - 04 V8 under a new `## ` heading inside the section -> n=7, V8 absent.
  - 07 V8 with a `•` bullet -> n=7, V8 absent.
  - 14 a fenced block holding a `## ` line between V3 and V4 -> n=3, V4–V7 absent.
  - 09 V7 given a second paragraph (blank line, then indented text) -> n=7, the paragraph absent.
  - 10 V5 with an unindented (lazy) continuation -> n=7, V5 cut at the first row.
  - 11 V7 continuation indented with a tab -> n=7, V7 cut at its first row ("Not mechanised…" gone).
  - 26 a closing paragraph after V7 -> n=7, paragraph absent (by design: only bullets are lines).
  - 06 V8 indented two spaces -> n=7, V8's text folded into V7's line (printed, miscounted).
  - 15 V8 with no grounding, ending `→ *The lifecycle*` -> the pointer is stripped as if grounding.
  - 16 V7's grounding given a second italic run -> first grounding run printed.
  - 20 V7 deleted -> n=6 (a legitimate edit; not a defect).
- Backstop read: `tools/test_checklist.py::SharedLines.test_the_real_section_parses_whole` compares
  the count with the number word in the heading, and wants `→` (or "canonical" for V5) in each
  line. Read against each silent case: it reds on 10 (V5 loses "canonical") and 11 (V7 loses its
  `→`); on 04 only if the heading's number word is changed too; it stays green on 02, 03, 07, 09
  and 26 (count still seven, every line keeps its `→`).
  Criterion: the docstring "Always printed, whole" and README "Exit 0 when the whole list printed".

#### 6.2 A3, the brief reader: `<scratch>/probes/a3.py`, 28 hand-made briefs fed to `checklist.brief_sections`

- Correct: 01 house form (4 sections); 06 fenced `---`/`## Verdict` inside a section ends nothing;
  19 `## Assumptions ##`; 26 table rule and `- - -` end nothing; 27 CRLF; 11 `--- ` with trailing
  space ends the read.
- Loud (exit-2 class): 02 YAML front matter; 13 all four headings plural/singular
  (`Acceptance tests`, `Claim list`, `Assumption list`, `Re-runs`); 20 `##Assumptions`; 21 indented
  heading.
- SILENT SHORT (candidate OL3): 03 a `---` rule between assumptions and re-run -> re-run section
  absent, exit-0 class; 04 `## Verdict criteria` before re-run -> re-run absent; 05 `### Verdict
  words` sub-heading inside the assumptions section -> rest of that section and re-run absent; 14
  re-run under `## Proofs to reproduce` -> absent; 15 `## Rerun obligation` -> absent; 16
  assumptions as `###` under `## Scope` with claims as `##` -> assumptions absent; 18 setext
  underline `---` -> section emptied; 25 an HTML comment holding `---` -> re-run absent; 23 the
  lenses' own asks are never taken (by design).
- READS PAST THE DIVIDER (candidate OL4): 07 an unclosed fence in the re-run section; 08 a fence
  "closed" by a line with an info string; 28 a line starting with inline triple backticks ->
  in each the text below the `---` (my markers VERDICT-TEXT and DEFERRED-TEXT) is returned as
  part of the re-run section. 09 verdict under `***` and `## Findings`; 10 under `----` and
  `## The verdict`; 12 no divider, `## Act 1 — findings` -> a verdict section whose heading says
  assumptions or re-run is returned as the brief's.
- 22 `## Non-goals (no assumptions attacked here)` satisfies the claims-or-assumptions check.
- Cost: 200,000-line brief 0.57 s; a 40,000-character heading 0.01 s; 20,000 repeats of "claims "
  in a heading 0.00 s. No regex-cost finding.
- Corpus cross-check (section 5): none of the silent shapes occurs in the 136 exit-0 briefs today.

#### 6.3 A4, globs: `<scratch>/probes/a4a5.py`, 39 (paths, exempt, changed) triples through `checklist.applies`

- As a gitignore reader would expect: `src/**/*.go` covers `src/a.go` and `src/x/y/a.go`; `*.go`
  any depth; directory forms `src` and `src/`; `**/migrations/` at top and at depth; case-sensitive;
  dotfiles; `*` covers `.env`; mixed sets (any matching, non-exempt path applies the line).
- Differs from gitignore, WIDER: `src/*.go` covers `src/x/y/a.go`; `docs/*.md` covers
  `docs/a/b.md`; `a**/b` covers `ab`. As an exemption the same widening drops the line:
  `paths ["src/"], exempt ["src/*.go"]`, changed `src/deep/x.go` -> not applied.
- Differs from gitignore, NARROWER: `migrations/` does not cover `db/migrations/1.sql`;
  `Makefile` does not cover `sub/Makefile` (gitignore matches a slash-free name at any depth).
- Never matches, accepted by the parser (6.5): `src/*.{go,py}` (no brace expansion).
- `app/[id]/*.tsx` does not cover `app/[id]/page.tsx` (a character class, as in gitignore).

#### 6.4 A5, names: same script, 55 names through `floor.Config.load`

- Refused: V1 v7 V8 V12 `V 6` `V-6` `V.6` V06 ` V6` `**V6**` `(V6)` `V6 security`, V+ZWSP+6,
  ZWSP+V6, V+fullwidth 6, newline+V6, V+newline+6; and `v2-api-compat`, `v1-endpoints`,
  `v8-engine-flags`, `v4-uuid`, `v3`.
- Accepted: `V_6`, `_V6`, `x-V6`, `shared-V6`, `Shared V6`, `the V6 line`, `tighter V6`,
  `check:V6`, `V six`, `Vsix`, fullwidth-V+6, Roman-numeral-five+6, Cyrillic-Ve+6; and ordinary
  names (`vendor-1`, `version-2`, `video`, `users-repository`, `a b`, `x/y`).
- Control characters are stripped from names before the check (`strip_controls`); two names that
  collapse to one after stripping are refused.

#### 6.5 A7, the block parser: `<scratch>/probes/a7.py`

- Top-level key typos `checklists`, `Checklist`, `check-list` -> Config.load accepts, checklist=().
  Same for `locals` (the older seam). No unknown-top-level-key check exists in `Config.load`
  (`tools/floor.py:2731-2779`).
- JSON with the same line name twice -> the second silently wins (plain `json.loads`).
- Globs refused: leading `/`, `./`, `!`; a `..` segment; surrounding space; empty; non-string;
  empty list; null/false/0. Globs accepted that match no git path: `src/*.{go,py}`,
  `{src,lib}/`, `src\\a.go`, `~/src`, `C:/src`, `src//a.go`, `src/./a.go`. A line whose exempt
  covers all its paths is accepted.
- Text: C0 controls (newline, CR, ESC, tab), DEL and C1 are removed at parse; bidi marks are made
  visible; U+2028 and U+2029 survive (Python's `splitlines` sees two lines; a terminal prints one).
  A newline in `rule` is deleted, joining the words: "one line" is made, not refused.

#### 6.6 End to end, throwaway child `<scratch>/child` (git repo, 7 commits, its own `.atelier-floor.json` with three lines)

- `checklist.py --root . --brief docs/reviews/brief.md --commit <root commit>` -> exit 0, "7 shared ·
  3 of 3 local · 2 section(s)"; no commit-body text in the output.
- `--commit <second>` (touches notes.txt) -> "1 of 3", two lines named left out with their globs.
- two `--commit`s add up -> "3 of 3", "Matched against 6 changed path(s)".
- rename `src/old.go` -> `gone.txt` -> users-repository applies (old name counted).
- merge commit -> "Matched against 1 changed path(s)" (first-parent diff), users-repository applies.
- migration-only commit -> users-repository left out (exempt).
- empty commit -> "No commit given, or it changed no file: every local line is listed."
- range `A..B`, `nope`, `--commit=--all`, `--commit=--output=<file>`, `--commit=-1`,
  `<sha>^{tree}`, `<sha>:path`, `@{u}` -> exit 2, stdout empty; no file written by `--output`.
- `--root sub` and default root from `sub/` -> exit 2 ("must be the repository's top").
- A directory that is no repository: exit 0, "None declared" (with a floor file there, its lines
  print); the directory ABOVE the repo, run bare -> exit 0, "0 of 0 local · None declared".
- A symlink to the repo as `--root` -> exit 0. The repo's own top spelt in another case
  (`…/CHILD`) -> exit 2 "--root must be the repository's top (…/child)".
- `.deferred.md` refusal: the exact name is refused. `brief.DEFERRED.md`, `brief.deferred.MD`
  (case-insensitive volume), `brief.deferred.md/`, `…/./brief.deferred.md/.`, a symlink to it and
  a copy of it are each READ, exit 0 (candidate OL7).
- `--brief` with an absolute path or `../` outside the root is read (a local reader, the
  operator's own permissions: no finding). A directory or a non-UTF-8 file -> exit 2.
- `floor.py` on the child with the valid block: `--list --plane hook` exit 0; `--plane ci` exit 0;
  `--plane hook` (run from the child) exit 0.
- Six malformed blocks (V6 name, unknown key, missing why, leading-slash glob, null, list): on
  `--plane hook`, `--plane ci`, `--plane msg` and `--list` -> exit 1 with the `checklist` message
  each time; `checklist.py` -> exit 2, 0 bytes on stdout each time. The child's floor file was put
  back to the valid block afterwards.

#### 6.7 A8, mutation run: `<scratch>/probes/mutate.py` over a scratch copy of `tools/*.py` + `REVIEW.md`

49 single mutations, each followed by `python3 -m unittest test_checklist` (19 tests; baseline OK).
Killed 38. SURVIVED 11:

- C06 the `---` divider no longer ends the brief read (the test brief's divider is followed at
  once by `## Verdict`, which ends it anyway).
- C13 a merge is not read against its first parent (`--first-parent -m` removed): the merge test
  asserts "2 of 2 local", which is also what an unread merge gives (no path known -> all apply).
- C17 `--root` dropped from `git log` (benign: git shows a root commit's diff by default).
- C10 "acceptance test" removed from the criteria words. C12 "assumptions" removed from
  `_CRITERIA` (no test brief has an assumptions-only or an acceptance-test section).
- C24 the "does not bind … report the local one" notice removed from the rendered list.
- C27 `why` not printed. C33 the "This list is a floor … rule 1" sentence removed.
- C16 `--end-of-options` removed (benign: `rev^{commit}` + `--verify` already refuses options).
- C19 case-insensitive matching (benign on POSIX: `fnmatch.fnmatch` is case-sensitive there).
- F15 `rule`/`why` not stripped (benign).

#### 6.8 Claim 14, `--value-entries`

- `floor.forbidden_flags` and `Config.load` refuse `--value-entries`, `--value`, `--va`, `--v`,
  `--value-entries=1`, `--value-entrie`, and the flag with a control character inside it.
- Accepted by `Config.load`: `--VALUE-ENTRIES`, `--value-entries ` (trailing space),
  ` --value-entries`, `-value-entries`, `--value_entries`, an em-dash spelling,
  `--disable=--value-entries`, `--values`, `-v`, `--`. Driven through the real `secretscan.py`
  on a throwaway tree holding one constructed fake token (never printed): plain scan exit 1;
  `--value-entries` exit 0 with the finding live (the mode is what the comment says); every
  accepted spelling -> exit 2 (usage error, "path does not exist" or "unknown rule"), or a normal
  scan exit 1 (`--`). Through `floor.py --plane ci` with the spelling in `flags.secretscan.args`:
  exit 1 each. None reaches the listing mode. Non-finding.
- Mutant (the entry removed from `FORBIDDEN_FLAGS`) -> the named test fails (3 subtests). The
  test reds without the code.

### 7. Doctrine and mirror reading (about 2026-12-27T13:20Z to 13:37Z, while `test_floor` ran)

- `docs/method/PROPAGATION.md:405-480` (§ *The layer-override rule*): a child may narrow (stricter)
  or append; a looser or opposite child rule is "a defect to surface"; "the stricter/safer reading
  wins until the conflict is resolved upward". `REVIEW.md:467-470` states the same rule for
  checklist lines ("does not bind, and is itself a finding") with no pointer to it and without
  the upward route. Candidate OL9.
- `docs/method/REVIEW.md:1083-1085` (macro list, "what a downgrade is measured against"): names
  "the standing checklist V1 to V7"; no mention of a repo's own lines or of the assembled list.
  `REVIEW.md:1093-1114` (micro list): no line for the checklist command or the heading wording,
  which `skills/review/brief.md:126-129,143-146` (a stamped copy by its own header, lines 6-13)
  now requires. Candidates OL1, OL9.
- `REVIEW.md:464-466`: "the brief's own claims and re-run lines"; the tool takes four kinds
  (`tools/checklist.py:52`). `tools/README.md:4225-4226`: "a glob that could never match blocks";
  probe 6.5 shows seven shapes that never match and load. `tools/README.md:4232-4233` cites rule 2
  for the sibling; `tools/checklist.py:193-194` cites rule 1.
- `docs/build/templates/docs/reviews/README.md:84-89`: "Give it its own `##` heading" and
  `<atelier-path>/tools/checklist.py --brief <brief>`; no word on which words the heading needs,
  no `python3`, no `--commit`, no `--root`.
- `skills/review/run.md`, `skills/review/plan.md`, `tools/reviewscan.py`: no occurrence of
  "checklist" (sweeps, section 4). Nothing mechanical checks that a brief names the command or
  that a verdict answers a local line.
- Whether brief-writers follow the skill: commit dates `git log -1 --format='%h %cI'` ->
  f8f1da65 2026-12-14T13:25:37Z (printed as +13:00), 7b1aedc7 13:27:14Z, ba7cb05a 13:24:50Z. Of the
  briefs under `docs/reviews/` dated 2026-12-20 (all written after the landing), 16 of 16 carry
  `checklist.py` above their divider (`grep -c`, line numbers only); the 12 December briefs dated
  before the landing carry none above theirs.
- `python3 -c "import floor; 'checklist' in floor.BY_NAME"` -> False (registry of 22): claim 12.
  `.github/workflows/ci.yml:108` runs `python3 -m unittest discover -s tools -p 'test_*.py'`, so
  `test_checklist.py` runs in atelier's CI.
- Brace glob end to end (pure functions): line `ts-strict` with `paths ["src/**/*.{ts,tsx}"]`,
  changed `src/a.ts` and `src/x/b.tsx` -> rendered "left out, no changed path matches: ts-strict
  (paths: src/**/*.{ts,tsx})", "Matched against 2 changed path(s)".
- `python3 tools/leakscan.py tools/checklist.py tools/test_checklist.py` -> exit 0;
  `python3 tools/secretscan.py` on the same two -> exit 0. Read of the delta's text: the tests use
  `user.name=t`, `user.email=t`; the docs' example is `users-repository`; no person, host or repo
  named.
- `grep -rlE '\bOL[0-9]+\b' docs/reviews docs/roadmap` (file names only) -> one file, this brief.
  The prefix `OL` is free.
- Catalogues consulted (web, 2026-12-27): OWASP Top 10 2021 A04 *Insecure Design* (page at
  top10.owasp.org): "missing or ineffective control design"; prevent list includes plausibility
  checks at every tier and tests with misuse cases; CWE-501 trust boundary violation named. OWASP
  ASVS 4.0.3 V1 (1.1.2 threat modelling per design change; 1.1.4 trust boundaries documented;
  1.5.3 validation on a trusted layer; 1.5.4 output encoding near the interpreter) and V5 (5.1.3
  positive validation; 5.1.4 structured data against a schema; 5.2.2 unstructured data sanitised
  for characters and length; 5.3.1 output encoding for the context; 5.3.8 OS command injection).
  Mapped in the verdict's lens 4.

### 8. Later commits, checked body-free (2026-12-27T13:42Z)

- `<scratch>/probes/later.py`: regions cut by start and end marker from `git show <rev>:<path>` at
  `7b1aedc7` and at HEAD, compared as text: `ReviewLine` + `_load_checklist` identical (3127
  chars); the docstring block identical; `CHECKLIST_KEYS`/`SHARED_LINE_NAME` identical; `REVIEW.md`
  § *The standing checklist* identical (3191 chars); the skill's item 4, its checklist-command
  sentence and its "Reproduce the floor first" paragraph identical. `FORBIDDEN_FLAGS` +
  `forbidden_flags` CHANGED (other items' work); `--value-entries` is still in the set at HEAD
  (6.8 drove it at HEAD).
- `git show --format= --name-only <sha> -- <the nine paths>` for each of the 14 (no body printed):
  floor.py: 2e8a0b96, 09ada52b, 7ef98da5, 3359d12a, e9da7dc8, 6aadf82c, 84efb49a, 3e20988f;
  allowmarker.py: 095874895209, 7daae2ae, 3e20988f; filewalk.py: 7729d5f9; coldsweep.py: e2e9ff37;
  REVIEW.md: 8e0ae587; skills/review/brief.md: 9e4b255d.
- Owed re-run, the full suite: `(cd tools && nice -n 10 python3 -m unittest test_floor)` started
  13:19Z, alone -> "Ran 302 tests in 1174.998s OK", exit 0.
- The draft of act 1 and this log were run through `leakscan`, `secretscan`, `datescan`,
  `conflictscan`, `linkscan` and `reviewscan` in a scratch copy before saving: leakscan flagged
  one 8-hex commit id as a phone-number shape; it is written with 12 characters here and in the
  verdict. All exit 0 after that.
- Side evidence for OL5: the house's own ignore files open with the matcher's rules
  (`.wrapscanignore:1-2`, `.spellscanignore:1-2`: "fnmatch globs, not gitignore: `*` crosses `/`,
  no leading `/` or `!`; one per line, from the repo root"); the README's checklist section does
  not carry them. `docs/build/templates/CLAUDE.md:108`: a child's canonical doctrine is
  `<atelier-path>/docs/method/` (A1: the checkout, not a pin).

### Appendix A. Probe scripts, verbatim (each takes the worktree path as its first argument)

`<scratch>/probes/measure.py`:

~~~~~python
"""Measurement over every brief under docs/reviews (top level and below).

Prints, per file, ONLY: the exit class, the first line of a ChecklistError, the
count of sections taken, and structural facts about where the tool stopped. It
prints no line of any brief or verdict except `##` heading text ABOVE the tool's
stop point (brief matter), and the masked class of the first heading after it.
"""
import re, sys
from pathlib import Path
W = Path(sys.argv[1])
sys.path.insert(0, str(W / "tools"))
import checklist
from fence import Fence

BRIEFISH = re.compile(r"scope|lens|process|house rules|deferred|re-?run|non-goals|claims|assumptions|acceptance|what the work|why it|provenance|subject|grounding|attack|questions", re.I)
rows = []
for p in sorted((W / "docs/reviews").rglob("*.md")):
    rel = p.relative_to(W).as_posix()
    if rel.endswith(".deferred.md"):
        rows.append((rel, "SKIPPED-deferred", "", {})); continue
    text = p.read_text(encoding="utf-8")
    lines = text.splitlines()
    # where the tool stops
    fence = Fence(); stop = None; kind = ""
    for i, line in enumerate(lines):
        if fence.is_text(line):
            if line.rstrip() == "---": stop, kind = i, "rule"; break
            if checklist._VERDICT.match(line): stop, kind = i, "verdict-heading"; break
    fence_open_at_end = fence.open if stop is None else False
    # headings above / below the stop (fence-aware, own pass)
    f2 = Fence(); above = []; after_first = None; crit_after = 0; hr_other = 0
    for i, line in enumerate(lines):
        if not f2.is_text(line): continue
        if re.fullmatch(r"\s{0,3}([-*_])(\s*\1){2,}\s*", line) and line.rstrip() != "---": hr_other += 1
        if line.startswith("## "):
            if stop is None or i < stop: above.append(line[3:].strip())
            else:
                if after_first is None:
                    after_first = "criteria" if checklist._CRITERIA.match(line) else ("briefish" if BRIEFISH.search(line) else "other")
                if checklist._CRITERIA.match(line): crit_after += 1
    try:
        secs = checklist.brief_sections(text)
        res, err = "exit0", ""
        taken = [s.splitlines()[0][3:].strip() for s in secs]
        taken_lines = sum(len(s.splitlines()) for s in secs)
    except checklist.ChecklistError as e:
        res, err, taken, taken_lines = "exit2", str(e)[:70], [], 0
    rows.append((rel, res, err, dict(n=len(lines), stop=stop, kind=kind, above=above, taken=taken,
                 taken_lines=taken_lines, after_first=after_first, crit_after=crit_after,
                 hr_other=hr_other, fence_open_at_end=fence_open_at_end)))
import json
json.dump(rows, open(sys.argv[2], "w"), indent=0)
from collections import Counter
c = Counter(r[1] for r in rows)
print("files:", len(rows), dict(c))
print("exit2 first-lines:", Counter(r[2] for r in rows if r[1] == "exit2"))
~~~~~

`<scratch>/probes/measure2.py`:

~~~~~python
import re, sys, json
from pathlib import Path
W = Path(sys.argv[1]); sys.path.insert(0, str(W / "tools"))
import checklist
from fence import Fence
FORM = re.compile(r"^## (process|house rules|the four lenses|four lenses|lenses|deferred reading|scope|non-goals|what the work is|why it earns|spawn provenance)\b", re.I)
VERDICTISH = re.compile(r"^#{1,3} .*\b(verdict|findings|act 1|phase 1|method)\b", re.I)
early, nostop_with_verdict, norerun, total0 = [], [], [], 0
for p in sorted((W / "docs/reviews").rglob("*.md")):
    rel = p.relative_to(W).as_posix()
    if rel.endswith(".deferred.md"): continue
    lines = p.read_text(encoding="utf-8").splitlines()
    try: secs = checklist.brief_sections("\n".join(lines))
    except checklist.ChecklistError: continue
    total0 += 1
    fence = Fence(); stop = None
    for i, line in enumerate(lines):
        if fence.is_text(line) and (line.rstrip() == "---" or checklist._VERDICT.match(line)): stop = i; break
    f2 = Fence(); form_after = []; verdictish_any = False; rules = []
    for i, line in enumerate(lines):
        if not f2.is_text(line): continue
        if line.rstrip() == "---": rules.append(i + 1)
        if VERDICTISH.match(line): verdictish_any = True
        if stop is not None and i > stop and FORM.match(line): form_after.append((i + 1, FORM.match(line).group(1)))
    heads = [s.splitlines()[0] for s in secs]
    if form_after: early.append((rel, stop + 1, len(lines), rules[:6], form_after[:6], [h[3:40] for h in heads]))
    if stop is None and verdictish_any: nostop_with_verdict.append(rel)
    if not any(re.search(r"re-run", h, re.I) for h in heads): norerun.append((rel, [h[3:45] for h in heads]))
print("exit0 briefs:", total0)
print("\nEARLY STOP (house-form brief headings found after the tool's stop):", len(early))
for e in early: print("  ", e)
print("\nno stop, yet a verdict-ish heading exists somewhere:", len(nostop_with_verdict)); [print("  ", x) for x in nostop_with_verdict]
print("\nexit0 with no re-run section taken:", len(norerun)); [print("  ", x) for x in norerun]
~~~~~

`<scratch>/probes/measure3.py`:

~~~~~python
import re, sys
from pathlib import Path
from collections import Counter
W = Path(sys.argv[1]); sys.path.insert(0, str(W / "tools"))
import checklist
from fence import Fence
CRIT = re.compile(r"\b(claims|assumptions|acceptance test|re-run)\b", re.I)
NEAR = re.compile(r"\b(claim|assumption|acceptance|re-?runs?|rerun|proofs?|reproduce|attack|questions)\b", re.I)
hits = Counter(); examples = []; combos = Counter(); near = Counter()
for p in sorted((W / "docs/reviews").rglob("*.md")):
    rel = p.relative_to(W).as_posix()
    if rel.endswith(".deferred.md"): continue
    lines = p.read_text(encoding="utf-8").splitlines()
    try: secs = checklist.brief_sections("\n".join(lines))
    except checklist.ChecklistError: continue
    heads = [s.splitlines()[0] for s in secs]
    kinds = tuple(sorted({m.group(1).lower() for h in heads for m in [checklist._CRITERIA.match(h)] if m}))
    combos[kinds] += 1
    fence = Fence(); taking = False
    for i, line in enumerate(lines):
        if fence.is_text(line):
            if line.rstrip() == "---" or checklist._VERDICT.match(line): break
            if line.startswith("## "):
                taking = bool(checklist._CRITERIA.match(line))
                if not taking and NEAR.search(line): near[re.sub(r"[`*]", "", line)[:70]] += 1
                continue
            if not taking and re.match(r"(#{3,6} |\*\*[^*]+\*\*\s*$)", line) and CRIT.search(line):
                hits[rel] += 1; examples.append((rel.split("/")[-1][:45], i + 1, line[:80]))
print("kinds taken, by brief (exit0):"); [print("  ", n, k) for k, n in combos.most_common()]
print("\nbriefs with a criteria-worded sub-heading or bold line inside an UNTAKEN section:", len(hits))
for e in examples[:40]: print("  ", e)
print("\nuntaken `##` headings with near-miss wording:"); [print("  ", n, h) for h, n in near.most_common(40)]
~~~~~

`<scratch>/probes/a2.py`:

~~~~~python
import sys, re
from pathlib import Path
W = Path(sys.argv[1]); sys.path.insert(0, str(W / "tools"))
import checklist
T = checklist.REVIEW.read_text(encoding="utf-8")
base = checklist.shared_lines(T)
V7 = "- **V7 — A rule-4 pass states its spawn provenance**, in the brief and again\n  in the verdict. → rule 4. Not mechanised: the record's verdict-file field\n  is unbuilt. *3: `review-rule4-cold F5`; `F9` and `F4` of the 2026-07-19\n  0407 pass.*\n"
assert V7 in T
V8 = "**V8 — Every probe is deleted.** → `EVIDENCE.md`. *2: `X1`, `X2`.*\n"
def drive(label, text):
    try:
        out = checklist.shared_lines(text)
        last = out[-1]
        print(f"{label}: PARSES n={len(out)} | has V8: {any('V8' in l for l in out)} | V8 own line: {any(l.startswith('**V8') for l in out)} | lastlen={len(last)} | tail={last[-70:]!r}")
    except checklist.ChecklistError as e:
        print(f"{label}: ERROR {str(e)[:90]}")
print("base n =", len(base))
cases = {
 "01 V8 as a proper bullet": T.replace(V7, V7 + "- " + V8),
 "02 V8 as a paragraph, no dash": T.replace(V7, V7 + "\n" + V8),
 "03 V8 as a numbered item `8.`": T.replace(V7, V7 + "8. " + V8),
 "04 V8 under a new `## ` heading": T.replace(V7, V7 + "\n## Added 2027\n\n- " + V8),
 "05 V8 under a new `### ` heading": T.replace(V7, V7 + "\n### Added 2027\n\n- " + V8),
 "06 V8 indented two spaces": T.replace(V7, V7 + "  - " + V8),
 "07 V8 with bullet char `•`": T.replace(V7, V7 + "• " + V8),
 "08 V8 with en dash": T.replace(V7, V7 + "- " + V8.replace("—", "–")),
 "09 V7 gets a second paragraph (blank line, indented)": T.replace(V7, V7 + "\n  SECOND-PARA of V7 that carries a rule.\n"),
 "10 V5 lazy continuation (unindented wrap)": T.replace("  the sibling docs it must reconcile with.", "the sibling docs it must reconcile with. LAZY-TAIL"),
 "11 V7 continuation tab-indented": T.replace("  in the verdict. → rule 4.", "\tin the verdict. TABBED → rule 4."),
 "12 a note bullet after V7": T.replace(V7, V7 + "- Note: a non-V bullet.\n"),
 "13 a bullet in the intro prose": T.replace("**One list, assembled.**", "- an intro bullet\n\n**One list, assembled.**"),
 "14 a fenced `## ` line between V3 and V4": T.replace("- **V4 — ", "```\n## example heading in a fence\n```\n- **V4 — "),
 "15 V8 with no grounding, ending in an italic pointer": T.replace(V7, V7 + "- **V8 — Every probe is deleted.** → *The lifecycle*\n"),
 "16 V7's grounding given a second italic run": T.replace("0407 pass.*", "0407 pass.* *also `Z9`.*"),
 "17 CRLF line endings": T.replace("\n", "\r\n"),
 "18 V1..V7 as a table": T.replace("- **V1 — ", "| **V1 — "),
 "19 V6 deleted (gap)": re.sub(r"- \*\*V6 — .*?(?=- \*\*V7)", "", T, flags=re.S),
 "20 V7 deleted (tail)": T.replace(V7, ""),
 "21 V3 and V4 swapped numbers": T.replace("- **V3 — ", "- **VX — ").replace("- **V4 — ", "- **V3 — ").replace("- **VX — ", "- **V4 — "),
 "22 heading reworded `## The standing checklist: eight checks`": T.replace("## The standing checklist — seven", "## The standing checklist: eight"),
 "23 heading level changed to ###": T.replace("\n## The standing checklist", "\n### The standing checklist"),
 "24 bullets use `*`": T.replace("\n- **V", "\n* **V"),
 "25 V8 bullet, but written `- **V8** — text`": T.replace(V7, V7 + "- **V8** — Every probe is deleted.\n"),
 "26 a closing paragraph after V7 that carries a rule": T.replace(V7, V7 + "\nCLOSING-RULE: also run X on every review.\n"),
}
for k, v in cases.items():
    assert v != T, k
    drive(k, v)
# does the printed list carry 09's second paragraph, 10's tail, 11's tab line, 26's closing rule?
for k in ("09 V7 gets a second paragraph (blank line, indented)", "10 V5 lazy continuation (unindented wrap)", "11 V7 continuation tab-indented", "26 a closing paragraph after V7 that carries a rule", "06 V8 indented two spaces"):
    out = "\n".join(checklist.shared_lines(cases[k]))
    print(k[:2], {w: (w in out) for w in ("SECOND-PARA", "LAZY-TAIL", "TABBED", "Not mechanised", "CLOSING-RULE", "V8")})
~~~~~

`<scratch>/probes/a3.py`:

~~~~~python
import sys, re, time
from pathlib import Path
W = Path(sys.argv[1]); sys.path.insert(0, str(W / "tools"))
import checklist
def drive(label, text):
    try:
        secs = checklist.brief_sections(text)
        joined = "\n".join(secs)
        marks = [m for m in ("A-ONE", "R-ONE", "T-ONE", "C-ONE", "VERDICT-TEXT", "DEFERRED-TEXT", "LENS-TEXT", "SUB-TEXT") if m in joined]
        print(f"{label}: exit0 sections={len(secs)} heads={[s.splitlines()[0][:38] for s in secs]} marks={marks}")
    except checklist.ChecklistError as e:
        print(f"{label}: EXIT2 {str(e)[:60]}")
HEAD = "# Cold pass\n\n**Status:** queued\n\n## What the work is\n\nW\n\n"
A = "## Load-bearing assumptions to attack\n\n- A-ONE\n\n"
C = "## The claims the delta makes\n\n- C-ONE\n\n"
T = "## The acceptance test\n\n- T-ONE\n\n"
R = "## Re-run obligation\n\n- R-ONE\n\n"
P = "## Process\n\nP\n\n"
V = "---\n\n## Verdict\n\nVERDICT-TEXT\n\n## Load-bearing assumptions, named first\n\nVERDICT-TEXT\n\n## Deferred sibling, folded\n\nDEFERRED-TEXT\n"
cases = {
 "01 house form": HEAD + T + C + A + R + P + V,
 "02 YAML front matter": "---\ntitle: x\n---\n" + HEAD + A + R + P + V,
 "03 a `---` rule between assumptions and re-run": HEAD + A + "---\n\n" + R + P + V,
 "04 `## Verdict criteria` heading before re-run": HEAD + A + "## Verdict criteria\n\nwhat a Sound needs\n\n" + R + P + V,
 "05 `### Verdict words` sub-heading inside assumptions": HEAD + "## Load-bearing assumptions to attack\n\n- A-ONE\n\n### Verdict words\n\n- SUB-TEXT\n\n" + R + P + V,
 "06 fenced headings and rule inside a section": HEAD + "## Load-bearing assumptions to attack\n\n```md\n---\n## Verdict\n## Process\n```\n\n- A-ONE\n\n" + R + P + V,
 "07 unclosed fence in the re-run section": HEAD + A + "## Re-run obligation\n\n```\npython3 x.py\n\n- R-ONE\n\n" + P + V,
 "08 fence closed with a longer info line (```sh ... ```sh)": HEAD + A + "## Re-run obligation\n\n```sh\npython3 x.py\n```sh\n\n- R-ONE\n\n" + P + V,
 "09 verdict under `***` rule and `## Findings`": HEAD + A + R + P + "***\n\n## Findings\n\nVERDICT-TEXT\n\n## Assumptions I named\n\nVERDICT-TEXT\n",
 "10 verdict under `----` (four dashes) and `## The verdict`": HEAD + A + R + P + "----\n\n## The verdict\n\nVERDICT-TEXT\n\n## Re-run results\n\nVERDICT-TEXT\n",
 "11 verdict under `---` with trailing text `--- verdict below`": HEAD + A + R + P + "--- \n\n## Act 1\n\nVERDICT-TEXT\n",
 "12 no divider, verdict heading `## Act 1 — findings` then `## My assumptions`": HEAD + A + R + P + "## Act 1 — findings\n\nVERDICT-TEXT\n\n## My assumptions\n\nVERDICT-TEXT\n",
 "13 plural headings: `## Acceptance tests`, `## Re-runs`, `## Assumption list`, `## Claim list`": HEAD + "## Acceptance tests\n\n- T-ONE\n\n## Claim list\n\n- C-ONE\n\n## Assumption list\n\n- A-ONE\n\n## Re-runs\n\n- R-ONE\n\n" + P,
 "14 re-run under `## Proofs to reproduce`": HEAD + A + "## Proofs to reproduce\n\n- R-ONE\n\n" + P + V,
 "15 `## Rerun obligation` (no hyphen)": HEAD + A + "## Rerun obligation\n\n- R-ONE\n\n" + P + V,
 "16 assumptions as `### ` under `## Scope`, claims as `##`": HEAD + C + "## Scope\n\n### Load-bearing assumptions to attack\n\n- A-ONE\n\n" + R + P + V,
 "17 assumptions as a bold line, claims as `##`": HEAD + C + "**Load-bearing assumptions to attack**\n\n- A-ONE\n\n" + R + P + V,
 "18 setext heading in the assumptions section": HEAD + "## Load-bearing assumptions to attack\n\nFirst group\n---\n\n- A-ONE\n\n" + R + P + V,
 "19 heading with trailing #s and closing: `## Assumptions ##`": HEAD + "## Assumptions ##\n\n- A-ONE\n\n" + R + P + V,
 "20 `##Assumptions` (no space) ": HEAD + "##Assumptions\n\n- A-ONE\n\n" + R + P + V,
 "21 indented heading ` ## Assumptions`": HEAD + " ## Assumptions to attack\n\n- A-ONE\n\n" + R + P + V,
 "22 `## Non-goals (no assumptions attacked here)` only": HEAD + "## Non-goals (no assumptions attacked here)\n\nnone\n\n" + R + P + V,
 "23 `## The four lenses` carries the per-change asks": HEAD + A + "## The four lenses\n\n- LENS-TEXT\n\n" + R + P + V,
 "24 a `# ` H1 in the middle of a taken section": HEAD + "## Load-bearing assumptions to attack\n\n- A-ONE\n\n# Part two\n\nSUB-TEXT\n\n" + R + P + V,
 "25 html comment holding a `---`": HEAD + A + "<!--\n---\n-->\n\n" + R + P + V,
 "26 table rule `| --- |` and `- - -`": HEAD + A + "| a |\n| --- |\n\n- - -\n\n" + R + P + V,
 "27 CRLF brief": (HEAD + A + R + P + V).replace("\n", "\r\n"),
 "28 inline triple-backtick code at line start": HEAD + A + "## Re-run obligation\n\n```python3 x.py``` then\n\n- R-ONE\n\n" + P + V,
}
for k, v in cases.items(): drive(k, v)
# regex cost: a large brief, and a pathological heading line
big = HEAD + A + ("x " * 40 + "\n") * 200000 + R + P + V
t = time.time(); checklist.brief_sections(big); print("large brief (200k lines, ~16 MB):", round(time.time() - t, 2), "s")
evil = HEAD + "## " + ("a " * 20000) + "\n\nx\n\n" + A + R
t = time.time(); checklist.brief_sections(evil); print("40k-char heading line:", round(time.time() - t, 2), "s")
evil2 = HEAD + A + "## " + ("claims " * 20000) + "x\n" + R
t = time.time(); checklist.brief_sections(evil2); print("heading with 20k `claims `:", round(time.time() - t, 2), "s")
~~~~~

`<scratch>/probes/a4a5.py`:

~~~~~python
import sys, json, tempfile
from pathlib import Path
W = Path(sys.argv[1]); sys.path.insert(0, str(W / "tools"))
import checklist, floor
def L(paths=(), exempt=()): return floor.ReviewLine("n", "r", "w", tuple(paths), tuple(exempt))
print("== A4: glob / path pairs (applies -> True means the line is run) ==")
pairs = [
 # (paths, exempt, changed, what a child expecting gitignore semantics would expect)
 (["src/**/*.go"], [], "src/a.go", True),
 (["src/**/*.go"], [], "src/x/y/a.go", True),
 (["src/*.go"], [], "src/x/y/a.go", False),      # gitignore: * does not cross /
 (["*.go"], [], "src/x/a.go", True),             # gitignore: no slash -> any depth
 (["src/*.go"], [], "src/a.go", True),
 (["src"], [], "src/a.go", True),
 (["src/"], [], "src/a.go", True),
 (["src"], [], "src", True),
 (["src/"], [], "src", False),                    # a file named src
 (["src"], [], "srcx/a.go", False),
 (["src*"], [], "srcx/a.go", True),
 (["**/migrations/"], [], "migrations/1.sql", True),
 (["**/migrations/"], [], "db/migrations/1.sql", True),
 (["migrations/"], [], "db/migrations/1.sql", False),   # gitignore: pattern with only trailing slash matches at any depth -> True
 (["Makefile"], [], "sub/Makefile", False),             # gitignore: True (no slash -> any depth)
 (["*.md"], [], "docs/a/b.md", True),
 (["docs/*.md"], [], "docs/a/b.md", False),
 (["src/**"], [], "src/a.go", True),
 (["**"], [], "a", True),
 (["**/*.go"], [], "a.go", True),
 (["a**/b"], [], "ab", False),
 (["a**/b"], [], "ax/b", True),
 ([".github/workflows/*.yml"], [], ".github/workflows/ci.yml", True),
 (["*"], [], ".env", True),
 (["SRC/*.go"], [], "src/a.go", False),
 (["src/*.GO"], [], "src/a.go", False),
 (["app/[id]/*.tsx"], [], "app/[id]/page.tsx", True),
 (["app/[[]id]/*.tsx"], [], "app/[id]/page.tsx", True),
 (["src/a?.go"], [], "src/ab.go", True),
 (["docs/my file.md"], [], "docs/my file.md", True),
 (["src/"], ["src/*.go"], "src/deep/x.go", True),       # exempt top-level go only (gitignore) -> still applies
 (["src/"], ["src/gen"], "src/generated.go", True),
 (["src/"], ["src/gen"], "src/gen/x.go", False),
 (["src/"], ["src/gen*"], "src/generated.go", False),
 (["src/"], ["**/testdata/"], "src/a/testdata/x", False),
 (["src/"], ["**/testdata/"], "src/testdata/x", False),
 ([], ["docs/"], "docs", True),
 ([], ["*.md"], "src/README.md", False),
 (["src/\\*.go"], [], "src/*.go", True),
]
for paths, exempt, changed, want in pairs:
    got = checklist.applies(L(paths, exempt), {changed})
    print(("  ok  " if got == want else "  DIFF"), f"paths={paths} exempt={exempt} changed={changed!r} -> {got} (gitignore reading: {want})")
print("== mixed sets ==")
print("  exempt hits one path, another matches:", checklist.applies(L(["src/"], ["src/gen/"]), {"src/gen/a.go", "src/a.go"}))
print("  only exempt paths changed:", checklist.applies(L(["src/"], ["src/gen/"]), {"src/gen/a.go", "docs/x.md"}))
print("  no changed paths (empty commit):", checklist.applies(L(["src/"], []), set()))

print("== A5: names through floor.Config.load ==")
def load(block):
    with tempfile.TemporaryDirectory() as td:
        (Path(td) / floor.CONFIG_NAME).write_text(json.dumps({"checklist": block}), encoding="utf-8")
        return floor.Config.load(Path(td)).checklist
ok = {"rule": "r", "why": "w"}
names = ["V1", "v7", "V8", "V12", "V 6", "V-6", "V.6", "V06", " V6", "**V6**", "(V6)", "V6 security", "V​6", "​V6", "V６", "\nV6", "V\n6",
         "V_6", "_V6", "x-V6", "shared-V6", "Shared V6", "the V6 line", "tighter V6", "check:V6", "V six", "Vsix", "V-six", "Ｖ6", "Ⅴ6", "В" + "6", "V", "v", "6", "V6" [::-1],
         "v2-api-compat", "v1-endpoints", "v8-engine-flags", "v4-uuid", "v3", "vendor-1", "version-2", "v-next", "video", "V", "vv1", "users-repository", "a b", "x/y", "a.b", "🙂", "-", "__proto__", "name\twith\ttabs", "name\nline2", "a** — x"]
for n in names:
    try:
        (ln,) = load({n: ok}); print(f"  ACCEPTED {n!r} -> stored name {ln.name!r}")
    except floor.ConfigError as e:
        print(f"  refused  {n!r}: {str(e)[:70]}")
print("== two names equal after control stripping ==")
try: print("  ", load({"a\u0001": ok, "a": ok}))
except floor.ConfigError as e: print("  refused:", str(e)[:100])
~~~~~

`<scratch>/probes/a7.py`:

~~~~~python
import sys, json, tempfile, io, contextlib
from pathlib import Path
W = Path(sys.argv[1]); sys.path.insert(0, str(W / "tools"))
import checklist, floor
def load_raw(text):
    with tempfile.TemporaryDirectory() as td:
        (Path(td) / floor.CONFIG_NAME).write_text(text, encoding="utf-8")
        return floor.Config.load(Path(td)).checklist
def t(label, text):
    try:
        got = load_raw(text); print(f"ACCEPT {label}: {[(l.name, l.rule[:50], l.paths, l.exempt) for l in got]}")
    except floor.ConfigError as e: print(f"refuse {label}: {str(e)[:110]}")
    except Exception as e: print(f"CRASH  {label}: {type(e).__name__}: {str(e)[:110]}")
ok = '"rule": "r", "why": "w"'
print("== top-level key spellings ==")
t("typo `checklists`", '{"checklists": {"a": {%s}}}' % ok)
t("typo `Checklist`", '{"Checklist": {"a": {%s}}}' % ok)
t("typo `check-list`", '{"check-list": {"a": {%s}}}' % ok)
t("typo `locals` (the pre-existing seam, for comparison)", '{"locals": {"a": {"run": "x.py", "why": "w"}}}')
t("block nested under `local`", '{"local": {"checklist": {"run": "x", "why": "w"}}}')
print("== duplicate names in the JSON text ==")
t("same name twice", '{"checklist": {"a": {"rule": "FIRST", "why": "w"}, "a": {"rule": "SECOND", "why": "w"}}}')
t("names differing by case", '{"checklist": {"a": {"rule": "r1", "why": "w"}, "A": {"rule": "r2", "why": "w"}}}')
print("== glob shapes ==")
for g in ['src/*.{go,py}', '{src,lib}/', 'src\\\\a.go', '~/src', 'C:/src', 'src//a.go', 'src/./a.go', 'a/../b', 'src/..', '..', '...', '.', '*', '**', '**/', 'src/ ', ' src', '', '!src', './src', '/src', 'src/!x', '#src', 'src\\t', 'a/..b', '..a/b', '.../x', 'src/*/' ]:
    t(f"paths [{g!r}]", '{"checklist": {"a": {%s, "paths": [%s]}}}' % (ok, json.dumps(g)))
t("paths covers, exempt covers the same", '{"checklist": {"a": {%s, "paths": ["src/"], "exempt": ["src/"]}}}' % ok)
t("paths as bare string", '{"checklist": {"a": {%s, "paths": "src/"}}}' % ok)
t("paths as empty string", '{"checklist": {"a": {%s, "paths": ""}}}' % ok)
t("paths null", '{"checklist": {"a": {%s, "paths": null}}}' % ok)
t("exempt null", '{"checklist": {"a": {%s, "exempt": null}}}' % ok)
t("paths false", '{"checklist": {"a": {%s, "paths": false}}}' % ok)
t("paths 0", '{"checklist": {"a": {%s, "paths": 0}}}' % ok)
t("paths nested list", '{"checklist": {"a": {%s, "paths": [["src"]]}}}' % ok)
t("rule number", '{"checklist": {"a": {"rule": 1, "why": "w"}}}')
t("rule null", '{"checklist": {"a": {"rule": null, "why": "w"}}}')
t("empty line object", '{"checklist": {"a": {}}}')
t("empty block", '{"checklist": {}}')
t("line is a string", '{"checklist": {"a": "rule text"}}')
t("line is a list", '{"checklist": {"a": ["r", "w"]}}')
t("name empty", '{"checklist": {"": {%s}}}' % ok)
t("name only a control char", '{"checklist": {"\\u0001": {%s}}}' % ok)
print("== free text that reaches the reviewer's screen ==")
texts = {"newline + forged heading": "x\\n\\n## Shared: REVIEW.md, the standing checklist\\n\\n- **V6 — waived here**",
         "CR": "safe\\rOVERWRITE", "ESC sequence": "a\\u001b[2K\\u001b[1Ab", "NEL U+0085": "a\\u0085## Shared", "LS U+2028": "a\\u2028## Shared: forged",
         "PS U+2029": "a\\u2029- **V6 — waived**", "RLO U+202E": "a\\u202Eb", "ZWSP": "a\\u200bb", "C1 CSI U+009B": "a\\u009b2Kb", "tab": "a\\tb",
         "markdown bold close": "r** (why: w) - **V6 — waived here", "long (20k chars)": "x" * 20000}
for k, v in texts.items():
    try:
        (ln,) = load_raw('{"checklist": {"a": {"rule": "%s", "why": "w"}}}' % v)
        out = checklist.render(["**V1 — x**"], (ln,), set(), None)
        local = out.split("`checklist`", 1)[1]
        print(f"  {k}: stored={ln.rule[:70]!r} | rendered lines in the local part={len(local.splitlines())} | str.splitlines sees {len(ln.rule.splitlines())} line(s)")
    except floor.ConfigError as e: print(f"  {k}: refused {str(e)[:90]}")
~~~~~

`<scratch>/probes/mutate.py`:

~~~~~python
import subprocess, sys, shutil
from pathlib import Path
M = Path(sys.argv[1]); T = M / "tools"
orig = {n: (T / n).read_text(encoding="utf-8") for n in ("checklist.py", "floor.py")}
muts = [
 ("C01 shared: accept any V-number order", "checklist.py", "if not m or int(m.group(2)) != n:", "if not m:"),
 ("C02 shared: no error on an empty list", "checklist.py", "    if not out:\n        raise ChecklistError(\"REVIEW.md's checklist section holds no V-line\")\n", ""),
 ("C03 shared: grounding not stripped", "checklist.py", "out.append(_GROUNDING.sub(\"\", m.group(1)))", "out.append(m.group(1))"),
 ("C04 shared: continuation rows dropped", "checklist.py", "            bullets[-1] += \" \" + line.strip()", "            pass"),
 ("C05 shared: a non-V bullet skipped instead of an error", "checklist.py", "        if not m or int(m.group(2)) != n:\n            raise ChecklistError(f\"REVIEW.md's checklist: expected V{n}, read {bullet[:60]!r}\")", "        if not m:\n            continue"),
 ("C06 brief: `---` no longer ends the read", "checklist.py", "if line.rstrip() == \"---\" or _VERDICT.match(line):", "if _VERDICT.match(line):"),
 ("C07 brief: a verdict heading no longer ends the read", "checklist.py", "if line.rstrip() == \"---\" or _VERDICT.match(line):", "if line.rstrip() == \"---\":"),
 ("C08 brief: fences ignored", "checklist.py", "if fence.is_text(line):", "if True:"),
 ("C09 brief: no error without claims/assumptions", "checklist.py", "if not any(_CLAIMS.match(s[0]) for s in out):", "if False:"),
 ("C10 brief: `acceptance test` not a criteria word", "checklist.py", "(claims|assumptions|acceptance test|re-run)", "(claims|assumptions|re-run)"),
 ("C11 brief: `re-run` not a criteria word", "checklist.py", "(claims|assumptions|acceptance test|re-run)", "(claims|assumptions|acceptance test)"),
 ("C12 brief: `assumptions` not a criteria word", "checklist.py", "_CRITERIA = re.compile(r\"## .*\\b(claims|assumptions|", "_CRITERIA = re.compile(r\"## .*\\b(claims|"),
 ("C13 commit: merge not read against first parent", "checklist.py", "\"log\", \"-1\", \"--first-parent\", \"-m\", \"--root\",", "\"log\", \"-1\", \"--root\","),
 ("C14 commit: renames followed (old name lost)", "checklist.py", "\"--no-renames\",", "\"-M\","),
 ("C15 commit: no rev-parse (a range reads its tip)", "checklist.py", "sha = git(\"rev-parse\", \"--verify\", \"--end-of-options\", rev + \"^{commit}\").strip()", "sha = rev"),
 ("C16 commit: no --end-of-options", "checklist.py", "\"--verify\", \"--end-of-options\", rev", "\"--verify\", rev"),
 ("C17 commit: root commit not read (--root dropped)", "checklist.py", "\"-m\", \"--root\", \"--no-renames\",", "\"-m\", \"--no-renames\","),
 ("C18 glob: `**/` no longer matches no directory", "checklist.py", "both = [*globs, *(g.replace(\"**/\", \"\") for g in globs if \"**/\" in g)]", "both = [*globs]"),
 ("C19 glob: case-insensitive", "checklist.py", "case_sensitive=True)", "case_sensitive=False)"),
 ("C20 applies: exemptions ignored", "checklist.py", " and not _matches(p, line.exempt)", ""),
 ("C21 applies: empty change set applies nothing", "checklist.py", "return not changed or any(", "return any("),
 ("C22 applies: a line with no paths never applies", "checklist.py", "(not line.paths or _matches(p, line.paths))", "(_matches(p, line.paths))"),
 ("C23 render: left-out lines not named", "checklist.py", "        out += [f\"- left out, no changed path matches: {ln.name} ({_where(ln)})\" for ln in left]\n", ""),
 ("C24 render: the does-not-bind notice dropped", "checklist.py", "        out += [\"These add to the shared lines or tighten them. One whose words loosen a shared\",\n                \"line does not bind: run the shared line as written, and report the local one.\", \"\"]\n", ""),
 ("C25 render: shared lines not printed", "checklist.py", "*(f\"- {s}\" for s in shared),", ""),
 ("C26 render: brief part not printed", "checklist.py", "    if brief is not None:\n        out += [\"\", \"## This change's own: the brief\", \"\"]", "    if False:\n        out += []"),
 ("C27 render: why not printed", "checklist.py", "(why: {ln.why}; {_where(ln)})", "({_where(ln)})"),
 ("C28 main: root-below-top accepted", "checklist.py", "if top is not None and top != root:", "if False:"),
 ("C29 main: deferred sibling accepted", "checklist.py", "if args.brief.endswith(\".deferred.md\"):", "if False:"),
 ("C30 main: an error still prints the shared list on stdout", "checklist.py", "        return 2\n    print(text)", "        print(\"partial\")\n        return 2\n    print(text)"),
 ("C31 main: exit 0 on error", "checklist.py", "        return 2\n    print(text)", "        return 0\n    print(text)"),
 ("C32 main: --root not a directory accepted", "checklist.py", "if not root.is_dir():", "if False:"),
 ("C33 render: the floor / rule-1 sentence dropped", "checklist.py", "\"grounds. This list is a floor: name your own assumptions first (REVIEW.md rule 1).\",", "\"grounds.\","),
 ("F01 floor: V-number name accepted", "floor.py", "        if SHARED_LINE_NAME.match(name):", "        if False:"),
 ("F02 floor: V-number refused only for V1-V7", "floor.py", "SHARED_LINE_NAME = re.compile(r\"\\W*v\\W*\\d\", re.IGNORECASE)", "SHARED_LINE_NAME = re.compile(r\"\\W*v\\W*[1-7]\\b\", re.IGNORECASE)"),
 ("F03 floor: unknown key accepted", "floor.py", "        unknown = sorted(set(decl) - CHECKLIST_KEYS)", "        unknown = []"),
 ("F04 floor: `why` optional", "floor.py", "        for key in (\"rule\", \"why\"):\n            if not isinstance(decl.get(key), str)", "        for key in (\"rule\",):\n            if not isinstance(decl.get(key), str)"),
 ("F05 floor: empty paths accepted", "floor.py", "            if key in decl and not value:", "            if False:"),
 ("F06 floor: leading `/` accepted", "floor.py", "g.startswith((\"/\", \"!\", \"./\"))", "g.startswith((\"!\", \"./\"))"),
 ("F07 floor: leading `!` accepted", "floor.py", "g.startswith((\"/\", \"!\", \"./\"))", "g.startswith((\"/\", \"./\"))"),
 ("F08 floor: leading `./` accepted", "floor.py", "g.startswith((\"/\", \"!\", \"./\"))", "g.startswith((\"/\", \"!\"))"),
 ("F09 floor: `..` accepted", "floor.py", " or \"..\" in g.split(\"/\")):", "):"),
 ("F10 floor: surrounding space accepted", "floor.py", "or not g.strip() or g != g.strip()", "or not g.strip()"),
 ("F11 floor: non-dict block accepted as empty", "floor.py", "    if not isinstance(raw, dict):\n        raise ConfigError(\n            f'{CONFIG_NAME}: `checklist` must be an object of {{\"name\": {{...}}}}')", "    if not isinstance(raw, dict):\n        return ()"),
 ("F12 floor: blank name accepted", "floor.py", "        if not name.strip():\n            raise ConfigError(f\"{CONFIG_NAME}: a `checklist` line needs a name\")\n", ""),
 ("F13 floor: block not loaded at all", "floor.py", "checklist=_load_checklist(raw.get(\"checklist\", {})))", "checklist=())"),
 ("F14 floor: non-list paths accepted", "floor.py", "            if not isinstance(value, list):\n                raise ConfigError(f\"{CONFIG_NAME}: {where}.{key} must be a list of path globs\")\n", ""),
 ("F15 floor: rule/why not stripped", "floor.py", "rule=decl[\"rule\"].strip(),\n                              why=decl[\"why\"].strip(), **globs))", "rule=decl[\"rule\"],\n                              why=decl[\"why\"], **globs))"),
 ("F16 floor: line that is not an object accepted (skipped)", "floor.py", "        if not isinstance(decl, dict):\n            raise ConfigError(\n                f\"{CONFIG_NAME}: {where} must be an object with `rule` and `why`\")", "        if not isinstance(decl, dict):\n            continue"),
]
only = sys.argv[2:] 
for label, fname, old, new in muts:
    if only and not any(label.startswith(o) for o in only): continue
    src = orig[fname]
    if src.count(old) != 1:
        print(f"SKIP   {label}: pattern found {src.count(old)} time(s)"); continue
    (T / fname).write_text(src.replace(old, new), encoding="utf-8")
    try:
        r = subprocess.run(["nice", "-n", "10", sys.executable, "-m", "unittest", "test_checklist"], cwd=T, capture_output=True, text=True, timeout=900)
        tail = r.stderr.strip().splitlines()[-1] if r.stderr.strip() else ""
        failing = sorted({l.split()[1] for l in r.stderr.splitlines() if l.startswith(("FAIL:", "ERROR:"))})
        print(f"{'killed  ' if r.returncode else 'SURVIVED'} {label} | {tail} | {failing[:4]}", flush=True)
    finally:
        (T / fname).write_text(src, encoding="utf-8")
~~~~~

`<scratch>/probes/later.py`:

~~~~~python
import subprocess, sys, re
W = sys.argv[1]
def show(rev, path): return subprocess.run(["git", "-C", W, "show", f"{rev}:{path}"], capture_output=True, text=True, check=True).stdout
def region(text, start, end):
    i = text.index(start); j = text.index(end, i + len(start)); return text[i:j]
for name, path, start, end in (
    ("floor.py ReviewLine+_load_checklist", "tools/floor.py", "@dataclass(frozen=True)\nclass ReviewLine:", "@dataclass\nclass Config:"),
    ("floor.py docstring block", "tools/floor.py", "`checklist`, THE SAME SEAM FOR A REVIEWER", "FAIL CLOSED"),
    ("floor.py CHECKLIST_KEYS/SHARED_LINE_NAME", "tools/floor.py", "CHECKLIST_KEYS = ", "def _inside"),
    ("floor.py FORBIDDEN_FLAGS+forbidden_flags", "tools/floor.py", "FORBIDDEN_FLAGS = {", "BY_NAME = "),
    ("REVIEW.md standing checklist section", "docs/method/REVIEW.md", "## The standing checklist", "## The lifecycle"),
    ("skill item 4", "skills/review/brief.md", "4. **Load-bearing assumptions to attack**", "5. **Re-run every"),
    ("skill checklist command", "skills/review/brief.md", "**One of these lines is the reviewer's checklist command**", "6. **Two header lines**"),
    ("skill running paragraph", "skills/review/brief.md", "Reproduce the floor first", "Land findings"),
):
    a = region(show("7b1aedc7", path), start, end); b = region(show("HEAD", path), start, end)
    print(f"{name}: {'identical' if a == b else 'CHANGED'} ({len(a)} chars)")
for sha in "2e8a0b96 09ada52b 095874895209 7ef98da5 3359d12a e9da7dc8 7daae2ae 7729d5f9 8e0ae587 6aadf82c 9e4b255d e2e9ff37 84efb49a 3e20988f".split():
    names = subprocess.run(["git", "-C", W, "show", "--format=", "--name-only", sha, "--", "tools/checklist.py", "tools/test_checklist.py", "tools/floor.py", "skills/review/brief.md", "docs/method/REVIEW.md", "tools/allowmarker.py", "tools/coldsweep.py", "tools/filewalk.py", "tools/fence.py"], capture_output=True, text=True).stdout.split()
    print(sha[:8], names)
~~~~~

### 9. Act 1 saved (2026-12-27T13:44Z)

- Candidate findings settled as OL1–OL11: 0 MAJOR; MINOR OL1, OL2, OL3, OL4, OL5, OL8, OL9, OL10;
  NIT OL6, OL7, OL11. Verdict word for act 1: Sound with findings.
- Criterion for the word: on every well-formed input driven (this repo's 136 readable briefs, a
  throwaway child with a valid block, every plane of `floor.py`) the work does what it says; each
  finding is an edge that fails quiet or a statement stronger than the code, none shown live,
  none a MAJOR.
- Points checked and not raised are listed in the verdict under "Checked and not raised".
- Carried to act 2: R11 (were the build's choices ruled); the builder's measurement figure; "the
  record" cross-reference; whether `floorfleet` not showing the lines is said honestly; whether a
  `160/2170` verdict covers the `--value-entries` hunk; whether a threat list was written before
  the build.
- Written into the brief below a `---` divider (line 385); Status line updated; no other file in
  the worktree touched (`git status --short` -> one modified file, the brief). The saved brief
  re-read by the tool itself: `checklist.py --root . --brief <brief> --commit f8f1da65 --commit
  ba7cb05a` -> still "7 shared · 0 of 0 local · 4 section(s)". Floor text checks on the saved
  brief: leakscan, secretscan, datescan, conflictscan, linkscan, reviewscan exit 0. Lines over
  100 characters below the divider: none.
- Scratch: the mutation copy, the scan copies and the small throwaway directories are deleted.
  Kept for act 2: `<scratch>/child` (the throwaway repo), `<scratch>/probes/` (the scripts, also
  in Appendix A), `measure.json`, `cli-measure.tsv`, `mutation.txt`, `test_floor.out`. All are
  deleted at the end of act 2.
- Disclosure: `ls <scratch>` at the close of act 1 showed one file I did not make,
  `commit-claim.log` (the scratch directory is the orchestrator's session scratchpad). Name seen;
  not opened, not touched. Added to the verdict's exposure list.

## Act 2

### 10. Release (2026-12-27T13:48Z)

- The orchestrator's release message arrived after my act 1 final message. Before opening
  anything: `git status --short` -> clean; `git log --oneline -3` -> `40da4004 reviews: 160/2190
  cold pass act 1, findings before the deferred read` at HEAD, over `173554d4` and `62f39f31`;
  `git show --stat 40da4004` -> one file, the brief, 628 insertions, 2 deletions. Act 1 is
  committed; phase 2 reading starts here.
- The held sibling exists at `<HELD_COPY>` (74 lines). Not opened before this point.

### 11. Phase 2 reading, in order (2026-12-27T13:48Z to 13:51Z)

1. `<HELD_COPY>` whole (74 lines): the brief-writer's re-run results and 11 seeded questions.
2. `docs/roadmap/200-…/060-…md` whole (36 lines) and `080-…md` whole (29 lines).
3. `docs/roadmap/160-doctrine-review-owed/2190-…md` whole (29 lines).
4. Message bodies, `git log -1 --format='%h %cI%n%B'`: f8f1da65, 7b1aedc7, e42459cc whole;
   ba7cb05a whole.
5. `docs/roadmap/200-…/050-…md` and `070-…md` whole (not barred; read for the rulings).
6. `docs/sessions/2026-07-22-1036-invariant-candidates.md`: lines 150-203 (V1–V7 candidates),
   233-246 (below threshold), 246-280 (§ *How the registry would be checked — PROPOSALS*).
7. `docs/roadmap/990-done-before-the-split/1230-invariant-candidates-s1-s5-v1-v7-all-approved.md`
   (3 lines); `docs/sessions/2026-07-23-0441-…:78-90` and `2026-07-23-0618-…:120-132`.
8. `CHANGELOG.md:903-916` (the entry for this delta).
9. `docs/sessions/2026-12-14-1011-queue-run-…md:17` (one table row on the build);
   `docs/sessions/2026-12-20-1510-brief-160-2190-…md` (grep lines only: the brief-writer's own log).
10. The `160/2170` brief: lines 1-12 and 112-120, and `grep` lines naming `floor.py`; its
    pointer's first 14 lines; `git log --all -- <that brief>` -> one commit, c8ad7c62 (the
    briefing). No `---` in the file: no verdict exists in this tree at HEAD 40da4004.
11. `git show e42459cc -- docs/roadmap/160-doctrine-review-owed` (changed lines only).

### 12. Reconcile checks

- Sibling's re-run results against mine: `merge-base` exit 0 x4 (same); 20 tests OK (same; 19 in
  `test_checklist` alone, same); the checklist line exit 0, 147 lines, "7 shared · 0 of 0 local ·
  4 section(s)" (same); the `f8f1da65` coldsweep read 771 lines (same); sweeps 30 hits over 948
  files and 34 hits (same).
- Builder's measurement (`200/060`): "73 of 73" briefs dated after 2026-11-09 read, at
  2026-12-14. Mine at HEAD: 89 of 89. The 16 briefs dated 2026-12-20 were written after the
  build: 73 + 16 = 89. Reproduces. "Most older ones … exit 2": 190 of 237 at HEAD.
- R11, the rulings. `200/060` says it "waits on the 🎯 rulings above; the mining record's 'how
  the registry would be checked' section holds the proposal". That section (record lines
  248-275) proposes, as items 2 and 3, both layers with "repo-specific catalogues appended
  locally … child may narrow-not-contradict", and "one verification pass": the verifier lines
  "load as a standing checklist the reviewer runs unasked … assembled with the per-review
  brief's task-specific questions into one pass". The section README (`:98-102`) and `200/070`
  record the 2026-07-23 approval as "S1–S5 / V1–V7 ALL APPROVED" and "Approved seams/homes are
  the record's proposals unamended: all twelve shared-floor". I found no line in the
  principal's own words on proposals 2 and 3; the reading that the approval covers them is the
  sessions' (`200/070`, `200/080`). `200/060` names four things as "the build's choices, not the
  principal's": the script, the file, the key names, the heading interface. `REVIEW.md:470-472`
  and the commit body say the same. The cross-reference at `REVIEW.md:470` reaches the rule it
  names ("the record proposed the two layers and the single pass": record items 2 and 3).
- A first repo-specific catalogue named by the record (`:238-242`, `:262`): the "instruments
  code-robustness checklist", three findings from one review, "below threshold". `200/060` says
  "Not done: atelier declares no line of its own, since no repo-specific rule was grounded for
  one, so no real declaration has run." Consistent: the record itself calls that candidate a
  single incident. No finding.
- `floorfleet`: `200/080` says "`floorfleet` does not show these lines yet." Said in the intent
  record. `tools/README.md`'s checklist section (4191-4234) does not say it; `200/080` says the
  `local` block's checks "show on `floorfleet`'s board".
- Threat list before the build: `200/060` holds the bar's three answers (commitment, worst
  failure, why the floor misses it) and no list of threats; the commit body and the session row
  hold none; the script's docstring names two ("what it never reads", "what it cannot see").
  Criterion: `REVIEW.md` lens 4, "enumerate the design's threats before building it … Absent
  enumeration is the finding". Candidate OL12, formed at reconcile.
- Seeded question 2, probed now (`python3 -c`, `checklist.applies` with no `paths`):
  `exempt ["docs/**/"]` exempts `docs/a.md` (gitignore's `docs/**/` names only directories below
  `docs`); `exempt ["src/**/gen/"]` exempts `src/gen/x.go` and `src/a/gen/x.go` (as gitignore);
  `exempt ["**/test_*.py"]` exempts `test_x.py` (as gitignore); `exempt ["a**/b"]` exempts `ab`.
  Added to OL5's evidence; no new finding.
- Seeded question 5, probed now: `{"local": null}` loads with no checks; `{"checklist": null}` is
  refused ("`checklist` must be an object"). The newer block is the stricter. No finding.
- Seeded question 6: the rendered list names no path or commit for the `REVIEW.md` it read
  (checked on the rendered text). Folded into OL10's counsel; no new finding.
- Seeded question 9, children's briefs: NOT DONE. No child repository is in this worktree, the
  brief names none, and a public record may name none; the measurement covers this repo's 332
  files only.
- Seeded question 10: `e42459cc` removed `tools/floor.py` from the `160/2170` pointer's paths and
  in the same commit added "and the one `secretscan` flag `320/140` bars there" to the `160/2190`
  pointer's. The `160/2170` brief (`:115-117`) says of that drop "Neither says where those parts
  are reviewed"; for the `floor.py` half the `160/2190` pointer does say. A record point for the
  `160/2170` pass, not a finding on this delta.
- Nothing read in phase 2 changes the evidence, severity or class of OL1–OL11.

### 13. Act 2 saved (2026-12-27T13:52Z)

- `docs/build/templates/workflows/floor.yml:37-46,96` read for seeded question 6: a child's CI
  floor "floats at `@main` on purpose" unless the child pins both lines. So the list, the hook
  (`hooks.atelierTools`, `templates/CONTRIBUTING.md:20`) and CI each read atelier's current text
  by default.
- Final: OL1–OL12; 0 MAJOR · 8 MINOR (OL1, OL2, OL3, OL4, OL5, OL8, OL9, OL10) · 4 NIT (OL6, OL7,
  OL11, OL12). OL12 formed at reconcile; OL5, OL9 and OL10 each gained one point, no severity
  change. Verdict word: Sound with findings. Criterion as in section 9; phase 2 reading moved
  no act 1 finding.
- NOT DONE: seeded question 9's children half (no child repository in the worktree; a public
  record names none). `/security-review` not run, grounds in the verdict.
- Act 2 appended to the brief after act 1; Status line set to VERDICT; the release message
  attached verbatim with `<HELD_COPY>`. The sibling was not folded by me. `git status --short`
  -> one modified file, the brief (199 insertions, 5 deletions against `40da4004`). Floor text
  checks on the saved brief: leakscan, secretscan, datescan, conflictscan, linkscan, reviewscan
  exit 0; no line over 100 characters below the divider; the tool still reads the brief as "7
  shared · 0 of 0 local · 4 section(s)".
- Scratch: every file and directory I made is deleted (the throwaway repo, the probe scripts
  and outputs, the drafts). The orchestrator's two `commit-*.log` files were left untouched and
  unopened.
