# Cold pass — `.secretscanvalues`, the digest that vouches for one value in `secretscan` (`320/140`) (`160/2170`)

**Status: QUEUED 2026-12-20 UTC — briefed, not run. Waiting on the principal's approval of the
review tier (Fable); no pass, no review-tier model and no cold read has been started.**
Briefed 2026-12-20 UTC by a headless brief-writer (this brief-writer, transcript id `e7ac7b76`,
Opus 5.5), started by a fleet health sweep.
**Board:** `docs/roadmap/160-doctrine-review-owed/2170-the-value-allowlist-in-secretscan.md`

**Pass type:** code cold pass, per `docs/method/REVIEW.md` rule 4, on a new suppression unit in
the credential gate every child runs, since a child's scanner is read from this repo's `main`.
**Tier:** Fable, the newest version, checked at selection by whoever takes the pass. A session
that cannot run on it stops (rule 4).
**Finding prefix:** `VV` (no use under `docs/reviews/` or `docs/roadmap/` when this brief was
written); confirm it is still free and say so in the verdict.
**Size of this pass:** medium. One code commit adding about 920 lines: about 250 in
`tools/secretscan.py`, about 90 in `tools/allowmarker.py`, about 450 of tests, about 80 of
README spec, and a few lines each in `tools/floor.py`, `docs/method/GUARDS.md` and two other test
files; plus the pointer's landing commit (board files only). The weight is in what the unit may
excuse, which token is hashed on each reading path, and what is never printed.

**Why it earns a review.** Every child's credential gate rests on it. The failures that matter
are silent:
- **A real credential vouched for by digest.** A secret with no telling key name and no known
  format is caught only by the two entropy rules, and those are exactly the two this unit may
  excuse. Vouched, it goes into a public history behind a 64-hex line that says nothing about
  what it excuses, and the run that lets it through is green by design.
- **An entry wider than one value in one place.** A glob or a matching path that reaches further
  than its writer meant excuses findings nobody looked at.
- **The value itself printed.** A refusal, a deferment line, a note or a JSON field that echoes
  a pasted value puts it into a CI log.
- **A repo without the file changed.** Every child picks the scanner up from `main`; any change
  in what an ordinary run reports loosens or tightens every gate at once.

The tests use synthetic values, and a reader of the file sees only digests.

## Spawn provenance

- **Author of the work under review:** queue run `4817868d` (Opus 5.5 orchestrating an Opus 5.5
  worker). Both `ba7cb05a` and `b1516080` carry an Opus 5.5 `Co-Authored-By` trailer (read with
  `git log -1 --format='%(trailers:key=Co-Authored-By,valueonly)'`, which prints the trailer and
  no other part of the body).
- **Who wrote this brief:** this brief-writer (transcript id `e7ac7b76`, Opus 5.5; no
  `CLAUDE_SESSION_ID` was set), a headless session a fleet health sweep started in this repo's
  worktree. It wrote no part of the delta. **Off-tier for review, disclosed: the brief-writer
  forms no finding and writes no severity**, ran no review, used no Fable model, and stops after
  writing.
- **Barred from running or orchestrating this pass:** this brief-writer (`e7ac7b76`); queue run
  `4817868d`, its worker and everything it started or instructed; the session that started this
  brief-writer (below).
- Started by: 5ec7b52c
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its launch
  prompt (the item number, the method, landing steps, where the held sibling goes, and the
  pointer's first line, quoted as the words that make the review owed). It carried no framing
  of the delta beyond that. No author session contacted it.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (path placeholders in this public repo).
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch prompt; `CLAUDE.md`; the review skill's `brief.md`; **the pointer `160/2170` whole; the
  intent item `320/140` whole, including the builder's 2026-12-14 sections (what was built, its
  rule choices, the measured comparison across repos, and the bar answers)**; the trailers (not
  the bodies) of both delta commits; the diffs of `e42459cc` and `785909e2` on the pointer (the
  two commits that narrowed its scope; both carry only a subject and a trailer); the delta
  through `coldsweep`; `tools/README.md` § *Vouching for one value*; `allowmarker.ignored`; the
  test class and method names; and, for house form, the `160/2160` fleet brief. It ran the
  re-run lines below. Its harness also loaded user-level instruction files holding private
  context this brief does not carry. Everything evaluative it formed is in the held sibling.

## The acceptance test

Judge the work against what it was built to do, not against the builder's account.

- **The seam it answers**, from the report a private child filed via § *Pointing up* on
  2026-09-04 (the report's own words, written before the build, quoted here because the item
  that holds them is barred below): *"secretscan's suppressions are: a line marker
  (`secretscan:allow:`), a per-file glob (`.secretscanignore`), and the public-key fingerprint
  carve-out. A machine-written **valid JSON** file can carry none of the first — JSON has no
  comments, and appending a marker to a line corrupts the value or the syntax — the fingerprint
  carve-out is key-shaped only, and the glob is the wrong width for a data-rich generated file
  whose whole point is to be scanned."*
- **The two incidents**, in brief: a dated source filename echoed from a marked YAML register
  into a generated `summary.json`, tripping `medium/entropy`; and twelve managed-disk names in a
  generated `assets.json`, in two shapes, `<machine>_OsDisk_1_<32 hex>` and
  `<machine>-DiskCopy-<14-digit stamp>`, none a credential. Both were later worked round at the
  write site by the child; the report records that the second workaround needs *"internal
  structure the emitter controls"*, and that *"a value that is opaque end to end still has
  nowhere to go."*
- **The shape of a fix the report sketched** (a sketch, not a design): *"A suppression unit that
  names a **value**, not a line or a file: e.g. a repo-local allowlist of `sha256(token) +
  reason`, or a `path + JSON-pointer` form for structured files. Either keeps the register's
  properties — narrow (one value), noisy (counted in the tally), reasoned (the reason field),
  declared (it forbids nothing; it vouches)."* Judge the build against those four properties.
- **The house frame:** `docs/method/00-APEX.md` (never a claim stronger than its evidence;
  honest about done versus stubbed) and `docs/method/GUARDS.md` § *Granularity* (rule (a):
  as narrow as possible).

## What the work is

The pointer names its delta as the paths `tools/secretscan.py`, `tools/allowmarker.py`,
`tools/test_secretscan.py` and `tools/test_allowmarker.py`, over "the commit that builds
`320/140`, up to and including the commit that lands this pointer". Resolved by the
brief-writer:

- **`ba7cb05a`** — `secretscan: vouch for one value where no marker can go (320/140)`. All four
  delta paths. The same commit also changes `tools/README.md` (the new § *Vouching for one
  value*, which is the unit's spec), `tools/floor.py` (`--value-entries` added to
  `FORBIDDEN_FLAGS`), `docs/method/GUARDS.md` (a **Value** row in § *Granularity* and in the
  lowering table), `tools/test_floor.py`, `tools/test_report.py`, `CHANGELOG.md` and the intent
  item.
- **`b1516080`** — the commit that lands the pointer; board files only, so nothing in it is
  delta.
- **The pointer's scope was narrowed twice after landing:** `785909e2` dropped
  `docs/method/GUARDS.md` from the named paths, and `e42459cc` (subject: *"board: one open pass
  per subject for the three passes queued today"*) dropped `tools/floor.py`. Neither says where
  those parts are reviewed. The README spec, the `floor.py` refusal and the `GUARDS.md` rows are
  part of the same commitment and are in this pass's scope below; a narrowing that fences off a
  risk is a finding.
- **Later commits on the four delta paths:** `3e20988f`, `4e07d3f5` and `f5455412` at HEAD
  `f5455412`. The brief-writer searched each one's diff of `secretscan.py` and `allowmarker.py`
  for the value-allow names (`value`, `VALUE_RULES`, `ValueAllows`, `.secretscanvalues`) and
  found no changed line. They are not delta; read them only where they touch a path the unit
  depends on (`4e07d3f5` changes how an exempt file's JSON-escaped text is read). Re-run
  `git log --oneline b1516080..HEAD -- <the four paths>` and say in your scope line what you
  met.
- **No `.secretscanvalues` exists in this repo** at HEAD, so this repo's own runs exercise only
  the no-file path.

First confirm your tree holds the delta, then read it body-free:

```
for c in ba7cb05a b1516080; do git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
python3 tools/coldsweep.py --root . --commit ba7cb05a --path tools/secretscan.py \
  --path tools/allowmarker.py --path tools/test_secretscan.py --path tools/test_allowmarker.py \
  --path tools/README.md --path tools/floor.py --path tools/test_floor.py \
  --path tools/test_report.py --path docs/method/GUARDS.md
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). Always pass `--path`: `ba7cb05a` also edits the intent item and the changelog. For the
current state of any function, read the file at HEAD; for its state at the build, use
`git show ba7cb05a:tools/<file>` (a file at a commit, which carries no message body).

## The claims the delta makes

Extracted from the delta's own text (docstrings, README, tests), not evaluated here. They are
the author's claims to test, not settled scope. Name your own load-bearing assumptions first
(lens 1).

1. Only `high-entropy` and `low-variety-entropy` (`VALUE_RULES`) can be excused by value. A named
   format, `assigned-secret` and `exempt-private-key` never can, and turning a named rule off
   (`--disable`) does not make its key excusable (`_is_structural`).
2. An entry excuses one exact token, the SHA-256 of the token as the scanner tokenised it, and
   only in paths its glob covers: another value in the same file still blocks, the same value in
   another path still blocks, and a longer token holding the value is a different value.
3. A line marker takes a finding first; the value subtraction runs after the named-versus-entropy
   dedupe, so a line where a named or assigned rule fired has no entropy finding left to excuse.
4. A line that is not a whole entry (a short or malformed digest, no path, a path of wildcards
   alone, no reason, a date or punctuation alone as the reason) is refused: it excuses nothing, it
   is named by line number and fault, and its text is never printed, including on the
   `deferments:` line, where a refused line shows as `(refused entry)`.
5. `--value-entries` prints the digest and a glob-escaped path for each live finding a value may
   excuse, never the value and never a reason, so a pasted line is refused until a reason is
   written; it never offers a credential; it has no `--json` form; it exits 0; and `floor.py`
   refuses it in a child's `flags` however it is abbreviated.
6. Every excused finding is counted: `by vouched value` on the `suppressed:` line (zero
   printed), the verdict says `all accepted`, never `clean`, and `--json` carries
   `suppressed.by_vouched_value` and `vouched_values`. The report names the first place each
   entry excused something. An entry that excused nothing is reported on a whole-tree run with
   both rules on, never red; a narrower run says it did not judge.
7. `review-by:` is optional and warn-only, as in an ignore file, and the floor line counts the
   same dates (`DEFERMENT_FILES`).
8. The staged plane and the whole-tree plane read the same working-tree file the same way; a
   commit message (`namescan`) is never vouched for.
9. `.secretscanvalues` is itself scanned: a value pasted into it still blocks, at a cost of one
   `low-variety-entropy` advisory per entry.
10. The stated limits are the whole list: a digest of a guessable value confirms the guess; a
    private key's base64 body with no PEM header could be vouched for one token at a time; a
    vouched token straddling a read window in a line over 4 MiB is cut and still blocks; a
    finding past the 50,000 cap counts as live.
11. A repo without the file sees no change apart from the two new zero-valued fields.

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it. Build probes in a
scratch git repo under your scratchpad (a `.secretscanvalues` with synthetic values only), run
`python3 <worktree>/tools/secretscan.py --root <scratch-repo> …` against it, and never put a real
credential anywhere.

- **A1.** A digest per exact value is the right unit for the seam: it covers both reported
  shapes, it is workable for a generated file whose values change between runs, and the
  `path + JSON-pointer` form the report also sketched is not needed for the cases seen.
- **A2.** Restricting the unit to the two entropy rules is the right line, given that those rules
  are the only net under a credential with no telling key and no known format: the reason field,
  the report's `first at` line and the README's warnings are enough to stop a real credential
  being vouched for.
- **A3.** An entry's path narrows it: the grammar's "a path of wildcards alone is no path" check,
  read against `allowmarker.ignored`'s `fnmatch` semantics (`*` crosses `/`, a bare name also
  matches as a directory), keeps an entry to the places its writer meant.
- **A4.** The token hashed is the token the scanner flagged, on every reading path: ordinary
  lines, overlong lines read in windows, the staged diff's added lines, and text with JSON escapes;
  and a file `.secretscanignore` exempts never consults the values.
- **A5.** Dedupe-then-subtract leaves no excusable entropy finding on a token a named or assigned
  rule fired on, and `_is_structural` closes every way round it, `--disable` and a token that only
  partly matches a named format included.
- **A6.** No path prints a value or a refused line's text: refusals, deferment lines, the human
  report's `first at` and `excused nothing` lines, `--value-entries`' stdout and stderr notes,
  `--json`, and an exception mid-run.
- **A7.** Reading the file from the working tree on the staged plane fails in the safe
  direction for a public repo: an entry present in the working tree but not staged lets the hook
  pass and blocks only in CI, after the push has published the commit.
- **A8.** Children: a child running the scanner from `main` gets the unit with no floor or template
  change, a child without the file is unchanged (claim 11), and `floor.py`'s refusal of
  `--value-entries` holds on every plane a child's `flags` reach.
- **A9.** The tests reach what runs: each claimed surface is driven through `_main` (or the real
  CLI), and a test red-lights each claimed refusal and each claimed block rather than only
  asserting the happy path.

## Scope

The widest the work admits: the intent and the report it answers, the design (a value unit, the
excusable set, the working-tree read, the never-print rule), the code, the tests, the README
spec, the `floor.py` refusal, the `GUARDS.md` rows, and the real behaviour of the scanner on a
scratch repo. The lenses organise it; they do not bound it. Anything not named a non-goal is in
scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** the `path + JSON-pointer` form, which was not built (judge only whether its
absence is said honestly); whether the reporting child drops its write-site workarounds, which is
the child's call; the later commits `3e20988f`, `4e07d3f5` and `f5455412`, except where the unit
depends on what they changed.

## The four lenses

1. **Approach & assumptions.** Is a digest per value the right answer to the reported seam, and
   are its four properties (narrow, noisy, reasoned, declared) met in fact? Is the excusable set
   drawn in the right place, given that it is exactly the net a no-format credential falls
   into? Is the working-tree read the right choice on the staged plane of a public repo? Is
   "never print the value" kept by design or only by each call site's care?
2. **Correctness & quality.** Work claims 1–11 against the code and the tests. Build your own
   corpus of synthetic tokens (entropy-only, named-format, assigned under a credential key,
   PEM-bodied, JSON-escaped, overlong-line) and drive each through a scratch repo with and
   without an entry, on the whole-tree, path and `--staged` planes. Try entry lines that ought to
   be refused and paths that ought not to reach. Read every output surface for a value. Re-drive
   the old-against-new comparison below on this tree.
3. **Completeness / harvest.** What the report asked for against what landed; what the README's
   limits leave unsaid; V3 mirror sites for the new unit (start from `python3 tools/coldsweep.py
   --root . --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/140-secretscan-has-no-suppression-unit-for-generated-json.md
   --also-exclude docs/roadmap/160-doctrine-review-owed --also-exclude CHANGELOG.md
   "secretscanvalues|vouched value|value-entries|VALUE_RULES"` and widen it): every place that
   lists the suppression units, the floor templates, the adopter docs; whether the two narrowings
   of the pointer left any part unreviewed.
4. **Security & privacy**, mandatory. Design altitude: this is a suppression surface on the
   credential gate (OWASP Top 10 A04:2021 *Insecure Design* and A09:2021 *Security Logging and
   Monitoring Failures*; ASVS V1 architecture and V14 configuration; check the catalogue, do not
   recall it). Judge what a person or a session could vouch for that they should not, and whether
   the report makes that visible to a reviewer. Code altitude: digest guessability for tokens the
   advisory rule reaches; glob semantics; the never-print rule on every output path; the
   `--value-entries` notes on stderr; how `fnmatch` treats a path written with glob characters
   escaped. Run `/security-review` over the delta's `.py` changes if the harness has it, as the
   floor under the lens and never its discharge. Privacy of the text: nothing in tests or docs
   naming a person, host or repo beyond `docs/PERSONAL-DATA.md`'s closed list.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The delta's recorded proofs are its tests, the self-test, the floor's flag
refusal and the old-against-new comparison. The brief-writer ran each line below once, on
2026-12-20 UTC, at HEAD `f5455412`, from the worktree root, with Python 3.14.6 first on `PATH`
and `/usr/bin/python3` at 3.9.6; its results are in the held sibling. Read exit codes
explicitly. Check `uptime` first; run one heavy process at a time. `<scratch>` is a folder under
your scratchpad.

```
for c in ba7cb05a b1516080; do git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
(cd tools && nice -n 10 python3 -m unittest test_secretscan; echo "exit=$?")
(cd tools && nice -n 10 python3 -m unittest test_allowmarker; echo "exit=$?")
(cd tools && nice -n 10 python3 -m unittest test_floor.G3GraceCannotBeExtendedTest \
  test_floor.DefermentLineTest; echo "exit=$?")
nice -n 10 python3 tools/secretscan.py --selftest; echo "exit=$?"
nice -n 10 python3 tools/secretscan.py --root . .; echo "exit=$?"
mkdir -p <scratch>/old <scratch>/new
git archive ba7cb05a^ tools | tar -x -C <scratch>/old
git archive ba7cb05a tools | tar -x -C <scratch>/new
nice -n 10 python3 -I <scratch>/old/tools/secretscan.py --root . --json . > <scratch>/old.json
nice -n 10 python3 -I <scratch>/new/tools/secretscan.py --root . --json . > <scratch>/new.json
nice -n 10 python3 tools/checklist.py --root . \
  --brief docs/reviews/2026-12-20-1453-secretscan-vouched-value-digest-cold.md \
  --commit ba7cb05a --commit b1516080; echo "exit=$?"
```

Compare `old.json` and `new.json` with a short script that drops `vouched_values` and
`suppressed.by_vouched_value` from the new document and tests the two for equality; say what it
printed. The last line is the reviewer's checklist: work through what it prints.

Not run by the brief-writer, owed by the reviewer: the scratch-repo probes for claims 1–10 and
A3–A7 (the tests use synthetic values the author chose; build your own); the test suites under
`/usr/bin/python3` if the scanner is meant to run there (find out from the floor templates, and
say); `--value-entries` on a scratch repo with an entry, a refused line and a path holding glob
characters.

**Not run, and not to be run:** the builder's comparison across other repositories. It reads
repositories this public pass may not name; re-drive it on this tree
only, and mark the rest NOT RUN.

## House rules for this run

- **Live systems:** read-only. Never write a `.secretscanvalues` into this repo or any other real
  repo; probes live in a scratch git repo under your scratchpad, deleted when you finish.
- **Never print a secret** or any personal data. Every probe token is synthetic and made up for
  the pass; never hash or paste a value read from a real file other than this repo's own.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file.
  Other sessions may be live on this machine: touch nothing outside your worktree and
  scratchpad. Never run an installed tool by bare name from `PATH`: use `python3 tools/<x>.py`
  from your worktree.
- One heavy process at a time, foreground, with a long timeout.
- This pass is pending while you run it: anything you write to the session log, the pointer or
  a commit subject before phase 2 names the sibling by file only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo
  is PUBLIC: quote no secret, email address, private repo name or path, and name no child.
- Rule 3 (doctrine by function: the credential gate every child runs is house machinery): the
  findings are the principal's to decide; nothing is applied by the pass.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order; the log is
on rule 2's barred list.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's phase-1 findings are committed -->

Rule 2 bars until phase 2: `docs/sessions/`, `docs/roadmap/990-done-before-the-split/`, every
prior verdict in `docs/reviews/`, every delta commit's message body, every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title (this pass's pointer included),
`CHANGELOG.md`'s entry for this delta, and the intent item whole, since its sections from
2026-12-14 on carry the builder's account (what was built and why, the measured comparison, and
the bar answers):

- `docs/roadmap/320-child-filed-findings-via-pointing-up/140-secretscan-has-no-suppression-unit-for-generated-json.md`

The parts of that item this brief needs (the child's report, written before the build) are
quoted above. The held sibling,
`atelier--2026-12-20-1453-secretscan-vouched-value-digest-cold.deferred.md`, is kept outside the
tree and released to you once your findings are committed. The delta's own text, including the
module comments, the README section and the test docstrings, is the delta, and reading it is
never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/140-secretscan-has-no-suppression-unit-for-generated-json.md \
  --also-exclude CHANGELOG.md \
  "secretscanvalues|ValueAllows|value_entries|value-entries|vouched"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the delta is in your tree (`merge-base`, above), pin your HEAD, run the re-run lines.
2. Phase 1: name your load-bearing assumptions, work the four lenses and V1–V7, run the owed
   re-runs, and write your findings, numbered `VV1`…, each with its evidence and a counselled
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
