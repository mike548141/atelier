# Cold pass — `.secretscanvalues`, the digest that vouches for one value in `secretscan` (`320/140`) (`160/2170`)

**Status: ACT 1 WRITTEN 2026-12-27 UTC — the cold reviewer's own findings are below the
divider: Not ready to use, for one MAJOR (`VV1`); 10 findings, 1 MAJOR, 2 MINOR, 7 NIT. Act 2
(the barred items and the held sibling) is not yet done, and nothing is decided or applied.**
Queued 2026-12-20 UTC; run 2026-12-27 UTC on the principal's approval of the review tier (Fable).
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

---

# Verdict — act 1 (the reviewer's own findings, written before any deferred reading)

**Not ready to use**, for one MAJOR (`VV1`). Written 2026-12-27T16:03Z by the cold reviewer.
Act 2 (the barred items and the held sibling, by file only:
`atelier--2026-12-20-1453-secretscan-vouched-value-digest-cold.deferred.md`) is not yet done.

**Tally:** 10 findings — 1 MAJOR, 2 MINOR, 7 NIT. Nothing was applied: the findings are the
principal's to decide (rule 3).

**In plain words.** The unit does what it says for the cases it was built for. Both reported
shapes are excused by one line each, only that exact token, only in the path named, counted on
every surface, on the hook and in CI alike, and a pasted value is never printed. A repo with no
values file gets the same gate as before. One thing it says it never does, it does: in a JSON
file, which is the kind of file the unit exists for, a value sitting under a key named
`password`, `api_key` or `client_secret` is offered for vouching and excused like any other,
because the scanner cannot read a quoted JSON key. The README and two tests say otherwise, and
the tests check it only in YAML. Until that is fixed, or the claim is withdrawn and the gap
accepted, "the unit never vouches for what a key calls a credential" cannot be relied on.

## Provenance (rule 4, V7)

- **Reviewer:** a fresh session started for this pass alone, running as `claude-fable-5-2`
  (Fable 5.2, the id this session sees). The review tier is Fable, the newest version, checked at
  selection by the orchestrator and again here.
- **Spawned by:** the per-pass orchestrator, headless Opus 5.5 session `d89dbf99`, which drain
  session `6c31d9bd-5900-4cce-9a86-bbf09fc0defb` started for this pass. As told to me: the
  orchestrator holds the context partition, commits the records, forms no finding and writes no
  severity; neither it nor the drain session wrote the brief or the work under review.
- **Barred set, as told to me:** the brief-writer `e7ac7b76`; queue run `4817868d` with its
  worker and everything it started or instructed; session `5ec7b52c`, which started the
  brief-writer. This reviewer was started or instructed by none of them.
- **The principal's approval, as told to me:** Mon 2026-12-28 about 00:10 NZDT, by typing the
  review run command with no further words, his standing form for ordering the weekly drain.
- **Contact:** none from any author session. The only instruction received is the spawn prompt
  below. The act-2 release message and any resume message are added at act 2.
- **Worktree:** `<WORKTREE>`, a detached checkout at `74044467`, read-only to me except this
  file. Scratch work in `<SCRATCH>`, deleted at the end of the pass.
- **Placeholders.** This repo is public, so the orchestrator's messages are quoted with each
  absolute path replaced by a named placeholder (`<WORKTREE>`, `<REVIEW_LOG>`, `<HELD_COPY>`,
  `<SCRATCH>`). That was done here; the words are otherwise unchanged, re-wrapped to this
  file's width.

**The spawn prompt, as received:**

> You are the cold reviewer for one rule-4 review pass in the atelier repo (PUBLIC,
> `mike548141/atelier`).
>
> WHO YOU ARE AND WHAT YOU REVIEW
> - Item: `atelier:160/2170`, the board pointer
>   `docs/roadmap/160-doctrine-review-owed/2170-the-value-allowlist-in-secretscan.md` (read its
>   title only; its body is barred until act 2, per the brief).
> - Worktree: `<WORKTREE>`. Use absolute paths and `git -C "<WORKTREE>"` everywhere; never `cd`
>   (where the brief's re-run lines use `(cd tools && …)`, run the same test modules another way,
>   for example `python3 -m unittest` with `-s`/discovery, or `PYTHONPATH`, from absolute paths,
>   and record exactly what you ran). Paths may contain spaces: double-quote every path in a
>   shell command.
> - Brief: `<WORKTREE>/docs/reviews/2026-12-20-1453-secretscan-vouched-value-digest-cold.md`.
>   Read it in full first and follow it. Use `docs/method/REVIEW.md` (in the worktree) for the
>   verdict's shape, rules 1 to 4, the lifecycle and the standing checklist V1 to V7.
>
> START-UP READING
> - Skip the repo's session-log step (`docs/sessions/`), whatever the repo's CLAUDE.md read
>   order says: the log is on REVIEW.md rule 2's barred list, and the brief says so too. Honour
>   every other bar in the brief's "Deferred reading" section until act 2.
>
> PROVENANCE (put it in the verdict)
> - The review tier is Fable (the newest version), checked at selection.
> - You were spawned by the per-pass orchestrator, headless Opus 5.5 session d89dbf99, which
>   drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb started for this pass. The orchestrator
>   holds the context partition, commits the records, forms no finding and writes no severity.
>   Neither it nor the drain session wrote the brief or the work under review.
> - The barred-set choice: the brief's barred sessions are the brief-writer `e7ac7b76`, queue
>   run `4817868d` with its worker and everything it started or instructed, and session
>   `5ec7b52c`, which started the brief-writer. You were not started or instructed by any of
>   them.
> - The principal approved this pass: Mon 2026-12-28 ~00:10 NZDT, by typing the review run
>   command with no further words, his standing form for ordering the weekly drain.
> - Put in the verdict's provenance what the orchestrator told you: this spawn prompt, the
>   barred-set choice above, the act-2 release message and any resume message, verbatim or as an
>   attached section (REVIEW.md rule 4), so a reader can check the orchestrator formed no
>   finding. This repo is public, so quote them with each absolute path replaced by a named
>   placeholder: `<WORKTREE>` for the worktree path, `<REVIEW_LOG>` for the review log path,
>   `<HELD_COPY>` for the held sibling's path (given at release), and `<SCRATCH>` for any scratch
>   path. Say in the verdict that this was done.
>
> THE MODEL YOU RUN AS
> - State in the verdict's provenance the model you find yourself running as (its exact id as
>   you see it). If it is not Fable, stop at once, review nothing, write nothing, and say so to
>   the orchestrator in your reply.
>
> THE PARTITION
> - The brief's held sibling was removed from the tree on purpose. Never look for it in git
>   history, other checkouts, scratchpads, temp directories or anywhere else. The orchestrator
>   releases it to you after act 1 is committed.
>
> THE REVIEW LOG
> - A review earns trust only if its method can be checked. Keep a running log at
>   `<REVIEW_LOG>` (outside the repo; create it). Record each check and its result, with the
>   exact command or file and line; each candidate finding with its evidence and the criterion
>   that decides it; and each point checked and not raised. It should be enough for a third
>   party to re-run your method and reach the same verdict. Put no secrets and no live captures
>   in it. Keep its wording to checks and evidence.
> - It is private while you run: until act 2 is saved, no other session reads, edits or comments
>   on it. At the fold the orchestrator appends it verbatim to the review and deletes the file.
>   Because it will be published in this public repo, put no home path, private repo name or
>   estate fact in it either (use the placeholders above). If you are ever revived mid-pass,
>   read your own log first.
>
> WHAT YOU MAY WRITE
> - The review log, and otherwise only the brief file: act 1 below a `---` divider at its end,
>   an updated Status line, at the file's own column width (prose wrapped at ≤ 100 columns),
>   absolute ISO 8601 dates from `date -u`, NZ English. Scratch probes go in a scratch git repo
>   under a folder you create in your own scratchpad (or `<SCRATCH>`), with synthetic values
>   only, deleted when you finish.
>
> LIVE SYSTEMS
> - Read-only, as the review needs. Treat a verb of unsure effect as a write. No live write of
>   any kind: a check that needs one is NOT RUN, with the reason. Allowlist fields before
>   printing anything from a provider read, since such reads can carry credentials, and leave no
>   captures in scratch.
>
> LOAD
> - Several review passes run at once on this machine. Run any test suite under `nice -n 10`,
>   one suite at a time, single process (no parallel runners), and prefer the targeted tests a
>   finding needs over the whole suite. The brief's re-run lines are owed in full; run them one
>   at a time.
>
> THE WHOLE REVIEW
> - Do every part the brief and REVIEW.md ask for, in full, in both acts: each file read whole
>   where the brief says to read it, each re-run line run, each owed probe built and driven,
>   each lens and V1 to V7 worked. Skip, sample and cut short nothing. A part that truly cannot
>   be done is marked NOT DONE beside the verdict, with the reason; never leave it for a reader
>   to infer.
>
> WHAT YOU MUST NOT DO
> - Commit or push (the orchestrator commits); open GUI apps; print a secret; write to a live
>   system; write a `.secretscanvalues` into any real repo.
>
> PUBLIC REPO
> - Refer to orchestrators by session id only. Never write a private repo's name or path, an
>   estate fact, a home path, or any personal data beyond `docs/PERSONAL-DATA.md`'s closed list.
>   Name no child repo.
>
> HOW TO FINISH
> - Act 1: write your findings (`VV1`…, each with evidence and a counselled fix), method,
>   verdict (Sound / Sound with findings / Not ready to use) and tally into the brief below a
>   `---` divider; update the Status line. Then reply with the verdict, the tally, the brief's
>   path, and the words "ACT 1 SAVED", and stop. The orchestrator commits act 1 and then
>   messages you to release the held sibling for act 2.
> - Act 2 (only after the release message): read the barred items and the released sibling,
>   reconcile as the brief's Process step 3 says (for each seeded question, say whether your
>   findings already answer it; add any finding the reconcile surfaces, marked as formed at
>   reconcile), finalise the verdict and tally in the brief, put the orchestrator's messages into
>   provenance as above, and reply ending with "ACT 2 SAVED". The orchestrator folds the sibling
>   and your log into the file; you do not.

## Scope, as met

- **HEAD pinned:** `7404446729125b5e99d37bbede0e542571a1685c`. The brief was written at
  `f5455412`. Both delta commits are ancestors (`merge-base --is-ancestor` exit 0, exit 0).
- **The delta:** `ba7cb05a`, read body-free with `coldsweep --commit` over the nine paths the
  brief names (871 insertions, 39 deletions). `b1516080` is board files only.
- **Later commits on the four delta paths:** eight, not the brief's three. The five the brief
  did not meet are `9e0b25c5`, `7daae2ae`, `ca73f179`, `80de5e3d`, `0958748952`. Each diff of
  `secretscan.py` and `allowmarker.py` was searched for the unit's names. Seven change no line of
  the unit. **`ca73f179` does**: it moves the value subtraction ahead of the findings cap and
  re-keys the overlong-line dedupe. So every probe was run twice, against the unit as built
  (`ba7cb05a`, extracted with `git archive`) and as it stands at HEAD, which is what a child
  runs. Where the two differ the finding says so (`VV2`, `VV4`).
- **In scope beyond the pointer's four paths**, as the brief sets it: the README section, the
  `floor.py` refusal, the two `GUARDS.md` rows. All three were read and driven here. No board
  title names another pass on them; whether another record covers them is a reconcile question.
- **Barred reading honoured.** Not opened before this was written: `docs/sessions/`,
  `docs/roadmap/990-…`, any prior verdict, either delta commit's message body, the intent item,
  the `CHANGELOG.md` entry, any `160/…` item beyond its title. Disclosed: this pass's pointer
  was read to its first bullet (title, author run id, tier line); a names-only `grep -l` for the
  finding prefix ran across `docs/reviews` and `docs/roadmap` and printed one name, this file;
  the `/security-review` skill's preamble showed one unrelated commit subject (a board claim).
- **Finding prefix:** `VV` is free (that `grep -l` found it in this file only).

## My own load-bearing assumptions (named before probing)

`R1` the hashed string is the whole of what a person means by the value, on every reading path.
`R2` the excusable set holds under every flag and in every file syntax. `R3` the path narrows.
`R4` a reason is written for each entry. `R5` nothing prints a value, on this scanner or any
other reader of the file. `R6` every excusal is counted on every caller of the engine. `R7` the
working-tree read on the hook is safe for a public repo. `R8` a repo without the file is
unchanged. `R9` the tests would red on each claimed refusal.

`R2` is false in two ways (`VV1`, `VV2`). `R4` is false under a comment stanza (`VV3`). The rest
held, with the small exceptions the NITs record.

## Method

In order. The full record, with each command and result, is the review log, which the
orchestrator appends below at the fold.

1. Read the brief and `REVIEW.md` whole; skipped the session log; pinned HEAD; confirmed the
   delta is in the tree; listed the later commits and searched their diffs.
2. Read the delta body-free and whole. Named `R1`–`R9`.
3. Read the unit and everything it calls at HEAD: `secretscan.py` 1–1847, 1976–2000 and
   2119–2638; `allowmarker.py` 384–1083; `report.safe_text` and `guarded_main`;
   `floor.forbidden_flags`. Not read: `secretscan.py` 1847–1976 and 2000–2119 (the exempt-file
   key outline, which the unit reaches only through `_bare_run_hit`'s result, driven in `P9`).
4. Ran every re-run line, one at a time under `nice` (results below).
5. Built twelve probes (`P1`–`P12`) over scratch git repos with synthetic tokens made at run
   time, each run against both scanners, each run's output searched for the tokens.
6. Ran 23 single-edit mutants of a scratch copy of HEAD's tools against the unit's 36 tests.
7. Swept the mirror sites with `coldsweep`; read the three that list the hatches.
8. Worked lens 4: the four catalogue pages fetched and read; `/security-review`; a privacy
   sweep of the delta's added text.

**Re-run lines** (the `cd tools` lines were run without `cd`, as recorded in the log):
`test_secretscan` exit 0, 345 tests; `test_allowmarker` exit 0, 105 tests;
`test_floor.G3GraceCannotBeExtendedTest` and `.DefermentLineTest` exit 0, 18 tests;
`secretscan.py --selftest` `selftest OK`, exit 0; `secretscan.py --root <WORKTREE> <WORKTREE>`
exit 0, `all accepted`, `0 by vouched value`, no vouched-values block; the two archives
extracted; old and new `--json` runs exit 0; the comparison script printed `equal after dropping
the two fields: True` (96 findings each); `checklist.py` exit 0, seven shared lines, none local,
worked below. Under `/usr/bin/python3` 3.9.6: `test_secretscan` and `test_allowmarker` exit 0;
`test_floor` does not import there, as `tools/README.md` § *Tests* says (the tools are meant to
run on 3.9, the tests need 3.11; the floor workflow pins 3.12 and the hook uses the machine's
`python3`). The core probe was repeated under 3.9.6 with the same results.

## Findings

Each names its class as the reviewer reads `REVIEW.md` § *When a finding is fixed before use*;
the decision and the class are the principal's.

### VV1 — MAJOR · security · issue (shown by probe), of the kind fixed before use

**In JSON, a value under a credential-named key is offered for vouching and excused by an
entry. The unit's "never `assigned-secret`" line has no force in the file class it was built
for.**

- **The claim.** README § *Vouching for one value*: "Never `assigned-secret`: the key has
  already called the value a credential." `secretscan.py:1190–1196` says the same. The tests
  `test_an_assigned_secret_is_not_excused_by_value` and `test_a_credential_is_never_offered`
  assert it.
- **The evidence** (`P2`, both scanners). Seven credential-named keys (`password`, `api_key`,
  `client_secret`, `token`, `private_key`, `secret`, `auth_token`) and a control (`name`), each
  given its own 40-character token. In YAML all seven fire `assigned-secret`, `--value-entries`
  offers only the control, and with every token vouched the seven still block. In JSON, pretty
  or one object a line, all eight fire `high-entropy` only; `--value-entries` offers all eight;
  with every token vouched the run is exit 0, `all accepted`, `by_vouched_value 8`. With
  40-character lower-hex values the JSON run is exit 0 before any entry (advisory only), and an
  entry then removes the advisory too.
- **Why.** `SECRET_KEY_RX` (`secretscan.py:386–388`) wants the colon straight after the key
  word; a JSON key's closing quote sits between them. The comment at 389–395 says so in passing.
  The unit draws its line on which rule fired, and in JSON the key rule cannot fire.
- **Why the tests did not show it.** Both write the credential line to `data/c.yaml`. Every
  other fixture of the unit is JSON.
- **What rests on it.** The blocked run now prints, on every entropy block, a hint naming
  `--value-entries` for "a file that can hold no marker (generated JSON)". Followed in a file
  that holds `"client_secret": "…"`, the tool hands over the line. The entry is 64 hex digits
  and a reason; the green run says `all accepted`. That is the first of the silent failures
  the brief names.
- **Counselled fix.** Refuse to take a digest, and so to offer or excuse, for a token on a line
  that names a credential key. The regex for exactly this shape already exists,
  `CREDENTIAL_KEY_LINE_RX` (`secretscan.py:396–397`), and already voids the fingerprint
  carve-out on such a line (`:1450`). On a one-line JSON file that refuses every value in the
  file once one key names a credential; either accept that and say so, or test the key that sits
  directly before the token. Add the JSON cases to both tests. Say in the README what the unit
  does with a credential-named JSON key.
- **Recurrence prevention.** A test that drives each "never excusable" claim through the unit's
  own JSON fixture for every word in `_SECRET_KEY_WORDS`, so the claim is pinned in the syntax
  the unit serves.
- **Beside it, outside this delta.** That `assigned-secret` does not read a quoted JSON key at
  all is older than the unit and wider than it: a 14-character mixed value under `"password"`
  fires `assigned-secret` in YAML and no rule at all in JSON, before the delta and at HEAD
  (`P12`). No record of it was found in the unbarred tree beyond the code comment. It wants
  its own board item.

### VV2 — MINOR · security · issue (shown by probe)

**Turning a rule off does make its key excusable, for three named formats and for the assigned
rule.**

- **The claim.** README: "turning that rule off does not make its key excusable here."
  `secretscan.py:1198–1200`: "`_is_structural` closes the one way round that." The test covers
  four of the sixteen named rules.
- **The evidence** (`P3`). With `--disable <rule>` and an entry for each entropy token: a
  SendGrid key is excused (two pieces) and a JWT (three pieces), on both scanners; a URL's
  password is excused at HEAD (its userinfo became an entropy candidate in `f5455412`). In each
  case `--value-entries` offers the pieces. `password: <token>` in YAML with `--disable
  assigned` is excused and offered. The other thirteen named rules give nothing to excuse:
  eight keep a live `high-entropy` finding that is not offered, five leave none. `P10`:
  `--disable assigned` in a child's `flags` passes the floor on both planes and the entry
  counts.
- **Why.** `_is_structural` (`:1208–1211`) tests the token alone. The token class has no `.`,
  `:`, `/` or `@`, so these formats reach it in pieces that match no named regex, and it knows
  nothing of a key name.
- **Counselled fix.** Decide excusability from the line, not the token: run the named regexes
  and the assigned test over the line with nothing disabled, and refuse the digest where any
  would have fired. Or narrow the claim to the formats that are one token.
- **Recurrence prevention.** The test iterates `ss.NAMED` and the assigned rule, not four names.

### VV3 — MINOR · issue (shown by probe)

**A line from `--value-entries` counts at once, with no reason written, when it is added under a
comment stanza.**

- **The claim.** README: "it writes no reason: pasted as it is, the line is refused until
  someone adds one." `value_entry_lines`' docstring says the same.
- **The evidence** (`P4`). The printed lines pasted after a blank line, or under an entry whose
  reason is trailing: all refused. Pasted directly under a block that opens with a comment line:
  none refused, all eight excuse. The README's own example file opens with such a line.
  `reasoned_parts_from_text` (`allowmarker.py:428–448`) ends a stanza only at a blank line.
- **What it costs.** The report asked for a unit that is "reasoned (the reason field)". For the
  second value onward, the reason on file is whatever was written for the first. For values that
  change from run to run (the dated disk-copy shape), appending under the stanza is the cheap
  path, and it is the path that writes nothing.
- **Counselled fix.** Either take a value entry's reason from its own line only (the strict
  reading `load_ignore_globs(same_line_reason=True)` already has) and let a stanza carry a date
  and context, or keep the grammar and say so in the README and in the tool's closing note.

### VV4 — NIT · issue (shown by probe)

**Two statements about counting have drifted from HEAD.** (a) README, "Limits, stated": "A
finding past the 50,000 cap is counted as live, vouched or not." True as built; at HEAD a
vouched token after 50,001 blocking findings is excused and its entry shows `matched 1` (`P8`;
`ca73f179` charges the cap after the subtraction). (b) A vouched token that sits in the 64 KiB
overlap of two read windows is counted twice: one occurrence, `by_vouched_value 2` (`P8`, both
scanners). `_scan_file`'s docstring lists the counters that count once per window and leaves
this one out. Neither hides a finding: (a) leaves the README stricter than the tool, (b)
overstates a count. **Fix:** correct the README sentence; add the vouched-value count to the
docstring's list.

### VV5 — NIT · risk

**The private-key half of `_is_structural` never fires on a key's body.** For three synthetic
key forms, `_bare_run_hit` is true for the whole body and `_is_structural` calls none of the
body's entropy tokens structural, because every body holds `/` and the token class leaves it
out (`P9`). A body with no header is offered and excused token by token, as the README's limits
say. So the limit is honestly stated; what overstates is the function's docstring ("or
private-key bytes"), and no test pins that half (mutant `m1b` survives). **Fix:** test the
base64 run around the token, not the token; or drop the half and the words.

### VV6 — NIT · issue (V3)

**Three mirror sites still tell a child there are two hatches.**
`docs/build/templates/workflows/floor.yml:57–66` ("Two hatches"), `skills/repo/scan.md:40–44`
("the two hatches"), `skills/repo/hook.md:92–94`. `docs/method/GUARDS.md:507–509` ("in three
places") lists the downward lanes without the new one; read as the history of an argument it
may stand, and is named here so the choice is made, not missed. **Fix:** name the third, or
point each at `tools/README.md` § *Vouching for one value*.

### VV7 — NIT · issue (shown by probe)

**`--value-entries` offers the values file's own digests.** Run with no path in a repo that has
entries, it prints a line for `.secretscanvalues` for each digest that draws the per-entry
advisory (`P4`). Adding those lines adds digests that the next run offers. **Fix:** leave the
values file out of what is offered.

### VV8 — NIT · risk

**Two paths still echo text from the values file.** A token written straight after `review-by:`
is printed on the deferments row and in `--json` (`malformed`), on a refused line as well as a
whole one, which is the one case where claim 4's "its text is never printed" is literally
untrue. A whole entry's path text is printed (`excused nothing`, `--json` `path`). Neither is
the mistake the rule was written for, a value pasted where the digest goes, and that case holds
on every surface (`P5`). **Fix:** on a refused line print no token; or narrow the sentence.

### VV9 — NIT · risk

**The hook is silent when the values file it read is not what the commit holds.** With the
entry untracked, or the file git-ignored, the hook passes (`by_vouched_value 1`), no line says
so, and a fresh clone of that commit blocks (`P7`). The README states the limit. The value was
vouched for, so nothing unjudged is published; what is lost is that the hook's green is not
CI's green, and in a public repo the push comes between them. **Fix:** one warning line on
`--staged` when the file is untracked, ignored or differs from the index.

### VV10 — NIT · risk

**Test gaps the mutants and probes found.** No test for: the `#` and edge-whitespace guard in
`value_entry_lines` (`m11` survives; without the guard the printed line is cut at `#` into a
different path with a ready-made reason); a token's `=` padding as part of the value (`m14`);
`scan_paths`' default of loading the file when no `values` is passed (`m20`; no caller uses it,
and a caller with no tally would excuse uncounted); a vouched token on a windowed line.

## The claims, one by one

1. **Partly.** With every rule on, no named format and no `assigned-secret` finding is excused
   (`P3`, `P2` YAML); `exempt-private-key` is not (the author's test, and mutant `m13`). The key
   rule does not fire in JSON (`VV1`). The `--disable` half fails for three named rules and for
   the assigned rule (`VV2`).
2. **Holds** (`P1`, `P6`, `P11`): another value in the file, the same value in another path, the
   value plus a character either side, the value plus `==` all still block.
3. **Holds** (`P6`; mutants `m16`, `m21`). The dedupe is per line, so one named hit on a line
   removes every entropy finding on it.
4. **Holds**, with the one literal exception in `VV8`.
5. **Partly.** Digest and escaped path, never the value, no `--json` form, exit 0, refused by
   the floor however abbreviated, on both planes: all hold (`P4`, `P10`). "Refused until a reason
   is written" fails under a stanza (`VV3`). "Never offers a credential" fails in JSON (`VV1`)
   and with a rule off (`VV2`).
6. **Holds** (`P1`, `P11`), with the overlap double count (`VV4`).
7. **Holds** (`P10`: the scanner's row and the floor's note agree; the pinned test is green).
8. **Holds** (`P1`, `P7`; `namescan.py:168` passes no values).
9. **Holds** (`P6`), and see `VV7`.
10. **Not the whole list.** The four stated limits were driven: the PEM body and the window cut
    are as stated (`P9`); the cap sentence is true as built and false at HEAD (`VV4`); the
    guessable-digest warning is a fact about SHA-256 and was not probed. Unstated: `VV1`, `VV3`,
    a path holding `#` or edge whitespace can be named only through a wildcard, a token with a
    JSON escape inside it is vouched in pieces, the human report lists the first 20 rows.
11. **Holds for the gate.** On this tree and on a scratch corpus with findings, old and new
    agree on exit codes and on `--json` once the two fields are dropped. The human report also
    gains the ` · 0 by vouched value` part and, on a blocked entropy run, five hint lines.

## The brief's assumptions

- **A1.** Both reported shapes are covered by one line each, where they are long enough to fire
  at all (`P1`). For a file whose values change between runs the unit asks for a new line per
  new value and leaves dead ones to be deleted; that is workable and noisy, and `VV3` is where
  the noise goes. The README does not say the unit suits stable values best, and does not
  mention the `path + JSON-pointer` form. Whether its absence is said honestly elsewhere is a
  reconcile question (the intent item is barred).
- **A2.** The line is in the right place and is not drawn in JSON (`VV1`). The `first at` row
  does lead a reviewer to the line, where the key is plain to read; the tool itself never reads
  it.
- **A3.** Holds as far as it claims. The wildcard test refuses only a path with no word
  character (`*a*` is accepted, `P5`). The lines the scanner prints are exact, escaped paths
  that reach only their own file (`P11`), and a glob that can never match is reported on a
  whole-tree run. Not raised: the entry is exact-value, so width costs little.
- **A4.** Holds: the digest is of the token flagged, on ordinary lines, windowed lines, staged
  lines and escaped text (`P1`, `P7`, `P8`), and an exempt file never consults the values (`P6`).
- **A5.** The dedupe half holds. `_is_structural` does not close every way round (`VV2`), and
  its private-key half is inert (`VV5`).
- **A6.** Holds for the mistake it names. Two echo paths remain (`VV8`). An unreadable values
  file, or a directory of that name, is exit 2 with the path and nothing else (`P6`).
- **A7.** It fails towards publish-then-red, not towards a silent pass, and only for a value
  someone vouched for. Stated in the README; the hook says nothing (`VV9`).
- **A8.** Holds: no floor or template change is needed, the no-file gate is unchanged, and the
  flag is refused on both planes in five spellings (`P10`).
- **A9.** Largely holds. Every surface is driven through `main`; 18 of 23 mutants are killed,
  one survivor is an equivalent mutant. The gaps are `VV10`, and the two tests that give false
  assurance are in `VV1` and `VV2`.

## The four lenses

1. **Approach.** A digest per value is a fair answer to the seam: narrow (one token, one path),
   noisy (counted on four surfaces, never `clean`), declared. Reasoned is weaker than it reads
   (`VV3`). The excusable set is drawn on which rule fired, which is sound only where the rules
   can see what a reader sees; in JSON one of them cannot (`VV1`). Never-print is kept by
   design for refusals (the reader hands back a line number and a fixed fault string, never the
   parts) and by each call site's care for the rest. The working-tree read follows
   `.secretscanignore`'s precedent and is honestly stated.
2. **Correctness.** As the claims above.
3. **Completeness.** What the report asked for landed, except that the pointer form was not
   built. Mirror sites: `VV6`. The two parts the pointer's narrowings dropped were reviewed
   here.
4. **Security and privacy.** Design altitude: what can be vouched for that should not be is
   `VV1` and `VV2`; what the report makes visible is every excusal and its first place, less the
   key context. Catalogues read this session, not recalled: OWASP Top 10 2021 A04 and A09, ASVS
   4.0.3 V1 and V14; the lines that bear are in the log. Code altitude: glob matching is plain
   `fnmatch` and escaped paths hold (`P11`); echoed text goes through `report.safe_text` or
   `repr`; the stderr notes carry a path, a line number and a length-and-entropy excerpt.
   `/security-review` was invoked with the tree clean and this brief untouched; it reads a
   pending diff, so the delta's three `.py` files were laid out as one in a scratch repo and its
   method applied there by this reviewer, inline and not through sub-agents (a sub-agent's model
   is not this session's to fix). Under its own bar it reports nothing, and its exclusions
   (hardening, logging, audit gaps) are the classes this unit's risk sits in, so that silence
   weighs almost nothing. Privacy of the text: the delta's added lines hold no person, host or
   repo; the fixtures are built at run time.

**Disclosure route** (`REVIEW.md`, lens 4; `SECURITY.md`). `VV1` and `VV2` are confirmed
security findings in tooling this repo ships, and this file is public once pushed. In my
judgement nothing here arms a third party: each needs a committer of the affected repo to write
an entry, and the JSON key gap `VV1` rests on is already in the public source
(`secretscan.py:389–395`). Whether to also record an advisory is the principal's call.

## The standing checklist

- **V1.** Six findings are a claim stronger than its evidence: `VV1`, `VV2`, `VV3`, `VV4`,
  `VV5`, `VV8`.
- **V2.** Every recorded proof was re-run; all reproduce (above).
- **V3.** `VV6`.
- **V4.** The reason and date grammar, the path match and `VALUE_RULES` each have one home, and
  `DEFERMENT_FILES` is pinned from both sides by a test. The grammar is told three times (the
  README table and two code comments); the cap sentence in `VV4` is what a second home does.
- **V5.** `VV4`(a) is the one contradiction found. Cross-references checked for the rule they
  reach: the `GUARDS.md` rows reach `tools/README.md` § *Vouching for one value*; the README's
  `VALUE_RULES` reaches `secretscan.py:1202`; its "as for `.leakscanbinaries`" holds on this
  tree (that file draws two advisory rows in the repo's own scan); "fourteen extra reads" equals
  the fourteen files in `DEFERMENT_FILES`. `GUARDS.md` says the level is for a file that "can
  hold no marker"; the tool takes an entry for any path, a YAML file included. Noted, not raised.
- **V6.** Done, with `/security-review` as above.
- **V7.** Stated in the brief and above.

## Left out, and why

- **NOT RUN:** the builder's comparison across other repositories (the brief bars it).
- **Not driven:** `floorfleet --remote` (a provider read; the fleet's reader of the values file
  was read in source and is counts only); `fnmatch`'s case folding on Windows; a values file
  holding many thousands of entries.
- **Not delegated:** the `/security-review` skill's sub-task steps, for the reason above.
- **Not yet done:** act 2. The reconcile notes owed there: whether the build enumerated its
  threats before building (lens 4's build-time duty; the record is in the barred intent item);
  whether the pointer form's absence is said honestly; whether the two narrowings sent
  `floor.py` and `GUARDS.md` to another pass.

## Follow-up checklist (for the decision)

- [ ] `VV1` decided: gate on the credential-named key, or withdraw the claim; JSON tests either
      way; a board item for the JSON key gap itself.
- [ ] `VV2` decided: judge by the line, or narrow the claim; the test iterates every rule.
- [ ] `VV3` decided: own-line reason, or say what a stanza does.
- [ ] `VV4`–`VV10`: wording, one skip, one warning line, four tests.
