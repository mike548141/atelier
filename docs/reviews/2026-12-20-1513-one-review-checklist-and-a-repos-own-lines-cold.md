# Cold pass — the one list a reviewer works through, and the lines a repo may add to it (`200/060`, `200/080`) (`160/2190`)

**Status: QUEUED 2026-12-20 UTC — briefed, not run. Waiting on the principal's approval of the
review tier (Fable); no pass, no review-tier model and no cold read has been started.**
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
