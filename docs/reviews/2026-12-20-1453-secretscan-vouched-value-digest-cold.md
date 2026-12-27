# Cold pass — `.secretscanvalues`, the digest that vouches for one value in `secretscan` (`320/140`) (`160/2170`)

**Status: VERDICT 2026-12-27 UTC — Not ready to use, for one MAJOR (`VV1`); 12 findings, 1 MAJOR
· 2 MINOR · 9 NIT (`VV1`–`VV12`, the last two formed at reconcile). Cold pass run on Fable
(`claude-fable-5-2`), both acts, below the divider; act 1 committed as `833f5d2e`. The findings
are the principal's to decide (rule 3); nothing was applied. The held sibling and the
reviewer's log are folded below the verdict by the orchestrator.**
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
tree and released to you once your findings are committed. (Pass run: it is folded verbatim
below the verdict, under *Deferred sibling, folded below the verdict*.) The delta's own text, including the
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

---

# Verdict — final (act 2: the deferred reading and the reconcile)

**Not ready to use**, for one MAJOR (`VV1`). Unchanged by the reconcile. Written
2026-12-27T16:09Z by the same reviewer (`claude-fable-5-2`), after act 1 was committed as
`833f5d2e`.

**Final tally:** 12 findings — 1 MAJOR, 2 MINOR, 9 NIT. Ten were formed in act 1 and stand as
written above. Two NITs (`VV11`, `VV12`) were formed at reconcile and are marked so. Nothing was
applied; the findings are the principal's to decide (rule 3).

Act 1 above is left as it was committed. Where the deferred reading corrects a sentence in it,
the correction is here, not there.

## Provenance, continued

- **Order kept.** Before opening anything barred I checked that act 1 was durable: the brief's
  last commit is `833f5d2e`, that commit is on `origin/main`, and the working copy equals it.
- **The release message, as received** (paths replaced by placeholders, words unchanged). The
  harness delivered it under the line "The coordinator sent a message while you were working":

> Act 1 is committed and landed on main as 833f5d2e; act 2 may begin. You may now read the held
> sibling at `<HELD_COPY>` (that one file, nothing else outside the worktree), along with the
> items the brief bars until phase 2. Reconcile as the brief's Process step 3 says, finalise the
> verdict and tally in the brief, and keep your review log current. This release message goes
> into the verdict's provenance verbatim, with each absolute path replaced by its named
> placeholder (`<HELD_COPY>` for the sibling path above). Do not fold the sibling or the log into
> the brief; the orchestrator does that. Do not commit. Reply ending with "ACT 2 SAVED".

- **No resume message** was sent. No author session made contact. The orchestrator's two
  messages hold no question about the delta and no pointer to where a risk lies.

## What was read in act 2

In this order: the pointer `160/2170` whole; the intent item `320/140` whole; the message
bodies of `ba7cb05a` and `b1516080`; the subjects and diffs of `785909e2` and `e42459cc`; the
`CHANGELOG.md` entry; the held sibling whole. Then the records a search for this work's names
turned up: the builder's and the brief-writer's session files, and the `160/2190` review's
lines on the `floor.py` refusal. The sibling says no prior verdict exists for this subject, and
none was found.

## What the deferred reading changes

- **The verdict: nothing.** The intent item names its own worst failure as "a real credential
  with no telling key name or format is vouched for by digest". `VV1` shows the same end reached
  with a telling key name, in JSON.
- **The same overclaims stand in three more places:** the commit body, the `CHANGELOG.md` entry
  and the intent item each say an assigned secret is never excused (`VV1`), that turning a
  provider's rule off does not make its key excusable (`VV2`) and that a pasted line is refused
  until a reason is written (`VV3`); the commit body and the changelog say "a private key"
  never, without the README's limit (`VV5`). They are records. If a claim is narrowed, a new
  changelog line says so; the old ones are not rewritten.
- **The pointer form.** The intent item says it plainly: "Not built: the `path + JSON-pointer`
  form, which the value form makes unnecessary for the two cases seen." That is honest, and
  true of the two cases. The README does not repeat it.
- **Threats named before building** (lens 4's build-time duty). The intent item's "Built" list
  and the README's limits are that list in substance: the wrong class of finding excused, a
  value typed into a shell, a value echoed by a refusal, the listing flag as a guaranteed pass,
  the two planes disagreeing, a guessable digest. Discharged. The JSON key is not on it.
- **The builder's measurement.** "13 repos … identical … apart from the two new fields" is
  stated as a measurement with its counts, which is the strength a measurement allows. It stays
  NOT RUN here, as the brief requires; on this tree and on a scratch corpus it reproduced.
- **A correction to act 1 and to the brief.** Act 1 said no board title names another pass on
  the `floor.py` refusal. True of titles, wrong in substance: `e42459cc` moved that hunk into
  pointer `160/2190` and said so there, and that pass ran in this drain and found the refusal
  holds (its claim 14), as `P10` did here. So the brief's sentence "Neither says where those
  parts are reviewed" is wrong for the `floor.py` half. Both passes judged the hunk; they agree.
  For `GUARDS.md` the sentence is right (`VV12`).
- **The brief-writer's re-runs** agree with mine line for line. Its test counts (322 and 102 at
  `f5455412`) are lower than mine (345 and 105 at HEAD) because later commits added tests.

## The seeded questions

For each: whether act 1 already answers it.

1. **Path narrowness.** Answered (A3, `P5`, `P11`). `*a*` and `*.json` pass the grammar; a
   bare directory name covers the directory. "Narrow" is carried by the digest, and that is
   enough for the property the report asked for, which is one value. Not raised.
2. **The excusable set and the hint.** The first half is answered more strongly than asked:
   `VV1` shows it under the keys the rule does know, not only under an innocuous one. The second
   half was noted in act 1 and not raised: the hint prints on any blocked entropy run, and an
   entry counts in a file that could hold a marker. Weighed again here, it stays not raised.
   The hint's own words limit it to a file that can hold no marker, and no new evidence came.
3. **The staged plane.** Answered (`VV9`, `P7`). The converse the sibling asks about was not
   driven in act 1 and was driven now (`P13`): the values file deleted in the index and kept in
   the working tree lets the hook pass, and a fresh clone of that commit blocks. Same direction,
   publish then red; it extends `VV9`'s evidence and changes nothing else.
4. **`_is_structural` coverage.** Answered (`VV2`, `VV5`). A format added to `NAMED` later takes
   the finding, and the old entry is then reported as unmatched on a whole-tree run (`P13`, with
   an existing format). One never added is the no-format case of A2.
5. **Which token is hashed.** Answered (A4; `P1`, `P7`, `P8`). The hashed span is always what
   `--value-entries` offered. A value written with a JSON escape inside it is offered in pieces,
   one entry a piece, or not at all where no piece reaches 32 characters. That is not said in
   the README; act 1 lists it under claim 10's unstated limits.
6. **Digest guessability.** Partly answered in act 1 (the warning was taken as stated, not
   probed). Driven now (`P13`): a whole-tree run reads an untracked file and `--value-entries`
   offers its digest, and a git-ignored file named outright is offered too, so a digest can be
   offered for a value that is not in the tracked tree. The README's "Vouch only for a value
   you would be content to publish" covers that. Moving the advisory rule out of the excusable
   set would not help: what makes a value guessable is its structure (a machine name and a
   stamp), and those shapes fire the blocking rule. Not raised.
7. **Duplicates.** Not weighed in act 1, which recorded only that a duplicate shows as
   unmatched. `VV11`, formed at reconcile.
8. **The cap.** Answered (`VV4`). As built, the tally and the exit code agree (the vouched
   token past the cap is counted live and blocks). At HEAD the subtraction comes first.
9. **The stderr notes.** Answered for the excerpt (length and entropy only, for both rules,
   `P4`). A path holding control characters was reasoned in act 1 and driven now (`P13`): no
   stdout line, a `repr` on stderr, no raw control byte in either stream.
10. **The narrowings.** Answered above and in `VV12`.
11. **The builder's measured claim.** Answered above.

## Findings formed at reconcile

### VV11 — NIT · issue (shown by probe) · formed at reconcile

**The "excused nothing" row names a cause that is often not the cause.** An entry that excused
nothing on a whole-tree run is reported `excused nothing in the whole tree: delete it if the
value has gone` (`secretscan.py:1307–1309`). The same row is printed for a second entry on the
same value (`P13`), for an entry whose finding a line marker took first, and for an entry whose
file a `.secretscanignore` glob exempts (`P6`). In each the value is still there. Deleting the
entry is still right for a duplicate; for the other two it tells the reader the wrong thing
about the tree. **Fix:** say what the tool knows: nothing was left for this entry to excuse
(the value has gone, or a marker, a glob or an earlier entry already covers it).

### VV12 — NIT · issue · formed at reconcile

**`785909e2` took `docs/method/GUARDS.md` off this pointer and nothing says where its two rows
are reviewed.** The commit carries a subject and a trailer; no open pointer names the rows. They
are doctrine text, and they were reviewed only because the brief-writer put them back in scope.
They were read and checked here (act 1, V3 and V5: the level table and the lowering table agree
with the tool, with one note on "where a file can hold no marker"), so nothing is left
unreviewed. `e42459cc`, by contrast, named the new home in the pointer it moved the `floor.py`
hunk to. **Fix:** record on the pointer that the rows were reviewed in this pass; when a path
is dropped from a queued pointer, the pointer says where it went.

## Left out, and why (final)

- **NOT RUN:** the builder's comparison across other repositories (the brief bars it).
- **Not driven:** `floorfleet --remote`; `fnmatch`'s case folding on Windows; a values file
  with many thousands of entries.
- **Not delegated:** the `/security-review` skill's sub-task steps (act 1, lens 4).
- **Not read:** `secretscan.py` 1847–1976 and 2000–2119 (act 1, method 3).
- Every other part the brief and `REVIEW.md` ask for was done, in both acts.

## Follow-up checklist (final)

- [ ] `VV1` decided: gate on the credential-named key, or withdraw the claim; JSON tests either
      way; a board item for the JSON key gap itself (`P12`).
- [ ] `VV2` decided: judge by the line, or narrow the claim; the test iterates every rule.
- [ ] `VV3` decided: own-line reason, or say what a stanza does.
- [ ] `VV4`–`VV11`: wording, one skip, one warning line, four tests.
- [ ] `VV12`: one line on the pointer.
- [ ] If a claim is narrowed, a changelog line says so (the older records keep their words).

---

# Deferred sibling, folded below the verdict (orchestrator, 2026-12-27)

The text below is the brief-writer's held sibling,
`atelier--2026-12-20-1453-secretscan-vouched-value-digest-cold.deferred.md`, copied verbatim. It
was written with the brief on 2026-12-20, held outside the repo and never committed, and released
to the reviewer only after act 1 was committed as `833f5d2e`. The reviewer's act 2 above
reconciles against it. The orchestrator (session d89dbf99, started by drain session
6c31d9bd-5900-4cce-9a86-bbf09fc0defb) did not read it before this fold, formed no finding from
it and changed none of its words.

# Deferred material — 2026-12-20-1453-secretscan-vouched-value-digest-cold

Held sibling of `docs/reviews/2026-12-20-1453-secretscan-vouched-value-digest-cold.md` (atelier,
`160/2170`). Released to the reviewer only after its phase-1 findings are committed. Written
2026-12-20 UTC by the brief-writer (transcript id `e7ac7b76`, Opus 5.5), started by `5ec7b52c`.
The brief-writer forms no finding and writes no severity: everything below is a seeded question
or a recorded result, for reconcile.

## The brief-writer's re-run results (HEAD `f5455412`, worktree root, 2026-12-20 ~14:50 UTC)

Load average at start about 16 on 12 cores. Python 3.14.6 on `PATH`; `/usr/bin/python3` 3.9.6.

| Line | Result |
|---|---|
| `merge-base --is-ancestor ba7cb05a HEAD`, `b1516080 HEAD` | exit 0, exit 0 |
| `git log --oneline b1516080..HEAD -- <four delta paths>` | `f5455412`, `4e07d3f5`, `3e20988f`; none changes a value-allow line (grep of each diff) |
| `python3 -m unittest test_secretscan` (in `tools/`) | 322 tests, OK, exit 0 |
| `python3 -m unittest test_allowmarker` | 102 tests, OK, exit 0 |
| `test_floor.G3GraceCannotBeExtendedTest test_floor.DefermentLineTest` | OK, exit 0 |
| `secretscan.py --selftest` | `selftest OK`, exit 0 |
| `secretscan.py --root . .` | exit 0; `suppressed:` line ends `· 0 by vouched value` |
| `secretscan.py --root . --value-entries .` (not in the brief's lines) | exit 0; offered lines for advisory findings in this tree (first two in `.github/workflows/ci.yml`), 83 lines of notes on stderr. Digests not copied here |
| old (`ba7cb05a^`) against new (`ba7cb05a`) scanner, `--json`, this tree | both exit 0; new adds only `vouched_values` and `suppressed.by_vouched_value` (0, no entries); identical once those are dropped: `True`. Both print four `allowmarker: note:` lines on stderr for unparseable markers in the tree, the same in each |
| `checklist.py --brief <this brief> --commit ba7cb05a --commit b1516080` | exit 0; 7 shared lines, 0 local, 4 sections from the brief, 164 lines printed |

## Seeded questions (for reconcile; not findings)

1. **Path narrowness (A3).** `_value_fault` refuses a path only when it has no word character.
   `allowmarker.ignored` matches with `fnmatch`, where `*` crosses `/`, and also as a directory
   prefix. So does `*a*`, `*.json`, or a bare top-level directory name pass the grammar and reach
   far wider than one file? Is "narrow (one value)" then carried by the digest alone, and is that
   enough given the property the report asked for?
2. **The excusable set is the no-format net (A2).** A credential with an unknown format under an
   innocuous key (or in JSON under a key `assigned-secret` does not know) is caught only by
   `high-entropy`. What in the flow stops a person, or a session following the blocked run's own
   hint ("vouch for the one value"), from vouching for it? The hint is printed on any blocking
   entropy finding, not only in a file that can hold no marker: does it steer people towards
   vouching where a marker or a fix would do?
3. **Working-tree read on the staged plane (A7).** The README states an unstaged entry passes the
   hook and blocks in CI. In a public repo CI runs after the push, so the "block" lands after
   publication. Which direction is that failure, and is the README honest about it? Conversely,
   can a staged deletion of an entry, with the working-tree copy kept, let something through?
4. **`_is_structural` coverage (A5).** It tests `NAMED` regexes and `_bare_run_hit` against the
   span. Is every span the entropy rules flag one the named regexes would see whole (prefixes,
   surrounding punctuation, JSON escapes)? What about a provider format added to `NAMED` later
   whose old vouched digests now sit unused, or one never added?
5. **Which token is hashed (A4).** Overlong lines are read in windows; `--staged` reads added lines;
   `4e07d3f5` (later) changed how JSON-escaped text in exempt files is read. Does the hashed span
   always equal what `--value-entries` offered, so a pasted line matches on every plane? A
   JSON-escaped value (`\/`, `\u00xx`) in the generated file and its raw form in the source differ:
   is one entry per form expected, and said?
6. **Digest guessability.** `low-variety-entropy` reaches lower-entropy tokens than
   `high-entropy`. The README warns that a digest of a guessable value confirms the guess. Is the
   warning enough, or should the advisory rule's values be outside the excusable set? The brief's
   incident shapes (a machine name, a role and a 14-digit stamp) are of the guessable kind.
7. **Duplicates and order.** `_for_path` gives a finding to the first entry whose glob covers the
   path, so a duplicate shows as "excused nothing". Is the message for that case accurate ("delete
   it if the value has gone") when the value has not gone?
8. **The cap.** Past the 50,000 materialisation cap, `_record` returns False and no digest is kept,
   so the finding is counted live. Is that consistent in the tally (`by_value` versus
   `blocking_over_cap`) and in the exit code?
9. **`--value-entries` stderr notes.** Each note prints `path:line` and the finding's excerpt. The
   excerpt is the redacted fingerprint; confirm on every rule in `VALUE_RULES` that it never holds
   enough of the value to matter, and that a path holding control characters is refused rather
   than echoed raw (the code uses `!r` in one note).
10. **Scope narrowings.** `785909e2` dropped `GUARDS.md` and `e42459cc` dropped `floor.py` from the
    pointer's named paths without saying where they are reviewed. The brief pulls both back into
    scope. Was either covered by another open pass, and does it matter?
11. **Builder's measured claim.** The intent item (barred) records a comparison across 13 repos and
    a fixture tree. This pass can re-drive it on this tree only (done above: identical). The
    rest is a claim the public pass cannot re-run; judge whether the intent item states it with
    the strength its evidence allows.

## Nothing else is deferred

No prior verdict exists for this subject. The brief-writer's exposure is disclosed in the brief.

---

# Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

The reviewer's running log of checks and evidence, kept outside the repo while the pass ran and
read by no other session until act 2 was saved. Appended here verbatim by the orchestrator; no
form-only fix was needed.

# Review log — atelier 160/2170, cold pass on `.secretscanvalues` (the vouched-value digest)

Reviewer: a fresh session on `claude-fable-5-2` (Fable 5.2), spawned by orchestrator session
d89dbf99 for this pass alone. Paths are written with placeholders: `<WORKTREE>` is the review
worktree, `<SCRATCH>` the reviewer's scratch folder, `<REVIEW_LOG>` this file. All times UTC
(`date -u`). Every probe token is synthetic, built at run time; none is written here.

## 0. Start-up (2026-12-27T15:25Z onward)

- Read the brief whole: `<WORKTREE>/docs/reviews/2026-12-20-1453-secretscan-vouched-value-digest-cold.md`
  (374 lines). Read `<WORKTREE>/docs/method/REVIEW.md` whole (1139 lines).
- Session-log step skipped (rule 2). Not opened: `docs/sessions/`, `docs/roadmap/990-…`, any prior
  verdict in `docs/reviews/`, any delta commit's message body, any `160-…` item beyond its title,
  `CHANGELOG.md`'s entry for the delta, the intent item `320/140`. The pointer `160/2170` was read
  for its title only: `head -5` printed its first bullet (title, author run id, tier line), which
  is refs and provenance, no account of the delta. Disclosed.
- `git -C <WORKTREE> status --short` → clean. `git rev-parse HEAD` →
  `7404446729125b5e99d37bbede0e542571a1685c` (pinned; the brief was written at `f5455412`).
- `for c in ba7cb05a b1516080; do git merge-base --is-ancestor $c HEAD; echo exit=$?; done` →
  `ba7cb05a exit=0`, `b1516080 exit=0`. The delta is in the tree.
- `git log --oneline b1516080..HEAD -- tools/secretscan.py tools/allowmarker.py
  tools/test_secretscan.py tools/test_allowmarker.py` → eight commits, five more than the brief
  met: `3e20988f`, `4e07d3f5`, `f5455412` (the brief's three) and `9e0b25c5`, `7daae2ae`,
  `ca73f179`, `80de5e3d`, `0958748952` (after the brief). To be checked for value-unit lines (§2).
- `uptime` → load 5.84 7.70 9.59. `python3 --version` → 3.14.6; `/usr/bin/python3 --version` →
  3.9.6.
- Delta read body-free: `python3 <WORKTREE>/tools/coldsweep.py --root <WORKTREE> --commit ba7cb05a
  --path tools/secretscan.py --path tools/allowmarker.py --path tools/test_secretscan.py --path
  tools/test_allowmarker.py --path tools/README.md --path tools/floor.py --path tools/test_floor.py
  --path tools/test_report.py --path docs/method/GUARDS.md` → exit 0, 9 files, 871 insertions, 39
  deletions; message body not printed; 1 board-store file left out (the intent item). Read whole
  (1281 lines of output).

## 1. My own load-bearing assumptions (lens 1, named before any probing)

Named from the delta's text alone, before reading the brief's A1–A9 as a work list:

- **R1. Token identity.** The string hashed is the entropy loop's `span`, and that span is the
  whole of what a person means by "the value". False if the tokeniser can hand the unit a piece of
  a longer secret, or the same value hashes differently on different reading paths.
- **R2. The excusable set holds under every flag.** `VALUE_RULES` plus `_is_structural(span)` keep
  a credential un-excusable. `_is_structural` sees the token alone, so it is false for a format
  whose shape lives in context outside the token (a URL's userinfo, a dotted token, a PEM header),
  and it knows nothing of the key name `assigned-secret` reads.
- **R3. The path narrows.** `allowmarker.ignored` semantics keep an entry to the paths its writer
  meant; the grammar's "wildcards alone" check is the only width check.
- **R4. A reason is written per entry.** The reason grammar is an ignore file's, stanza included,
  so "pasted as it is, the line is refused" holds only where no stanza already stands above.
- **R5. Nothing prints a value or a refused line's text**, on secretscan's surfaces and on every
  other reader of the file (`floor.py`, `floorfleet`, any tool reading `DEFERMENT_FILES`).
- **R6. Every excusal is counted**, on every caller of the engine (`scan_paths` loads the file by
  default: any caller that passes no `values` and renders its own output excuses silently).
- **R7. The working-tree read on `--staged` is safe for a public repo.**
- **R8. A repo without the file is unchanged**, human output and JSON, and no other tool parses a
  surface that gained a part.
- **R9. The tests would red on each claimed refusal** (mutation, not only reading).

## 2. Scope check on the later commits (2026-12-27T15:35Z)

- For each of the eight later commits, `git -C <WORKTREE> diff <c>^ <c> -- tools/secretscan.py
  tools/allowmarker.py | grep -E '^[+-]' | grep -iE
  'value|VALUE_RULES|ValueAllows|secretscanvalues|vouch|digest|_is_structural|offered'`
  (`git diff` prints no message body).
  - `3e20988f`, `4e07d3f5`, `f5455412`, `7daae2ae`, `80de5e3d`, `0958748952`: no value-unit line.
  - `9e0b25c5`: three hits, all the word "digest"/"signatureValue" in PEM comments; no unit line.
  - **`ca73f179` changes the unit's own code**: in `scan_lines` the digest is now taken for every
    entropy match (no longer only for one `_record` kept), and the allow-marker and vouched-value
    subtraction now run per line BEFORE the cap is charged (`_record` moved after `excuses`).
    `_scan_file`'s overlong-line dedupe is now by character offset, not by `(rule, excerpt)`.
    Read whole with `git diff ca73f179^ ca73f179 -- tools/secretscan.py`.
- Consequence for method: the delta is judged as built (`ba7cb05a`, extracted to `<SCRATCH>/new`)
  AND as it stands at HEAD `74044467`, which is what a child runs. Each probe below says which.

## 3. Reading (2026-12-27T15:35Z–15:50Z)

- `<WORKTREE>/tools/secretscan.py` at HEAD, read: lines 1–1180 (module doc, Tally, key and
  placeholder patterns, `NAMED`, `HIGH_ENTROPY_RX`, PEM and fingerprint and URL carve-outs,
  `_assigned_is_secret`), 1179–1330 (the unit: `VALUE_RULES`, `_is_structural`, `ValueAllows`,
  `value_entry_lines`), 1332–1640 (`scan_lines`, `_dedupe_same_span`, rule names, file
  classification), 1648–1847 (`_iter_numbered_lines`, `_scan_file`), 1976–2000 (`_bare_run_hit`),
  2119–2638 (exempt-file check, `scan_paths`, staged readers, renderers, `_main`, `_selftest`).
  Not read: 1847–1976 and 2000–2119 (the exempt-file private-key outline internals), which the
  unit reaches only through `_bare_run_hit`'s result.
- `<WORKTREE>/tools/allowmarker.py` at HEAD, lines 384–1083 read whole (reason grammar,
  `load_ignore_globs`, `ignored`, review-by reader, `Deferment`, the vouched-value reader,
  deferment report and summary, `DEFERMENT_FILES`).
- `<WORKTREE>/tools/report.py` `safe_text` (114–127), `guarded_main` (137–171).
- `<WORKTREE>/tools/floor.py` 1839–1888 (`FORBIDDEN_FLAGS`, `forbidden_flags`).

Facts taken from the reading, each to be driven by a probe before it is used:
- `SECRET_KEY_RX` (secretscan.py:386–388) is `key\b\s*[:=]\s*["']?value`. A JSON key's closing
  quote sits between the key word and the colon, so `"password": "…"` cannot match. The comment
  at 389–395 says so in words ("which SECRET_KEY_RX never matched"). `CREDENTIAL_KEY_LINE_RX`
  (396–397) exists for that shape and is used only for the fingerprint carve-out (1450).
- `_is_structural` (1208–1211) tests the token alone. `HIGH_ENTROPY_RX`'s class (537) has no `.`,
  `/`, `:` or `@`, so a JWT, a SendGrid key and a URL's userinfo reach it in pieces.
- `_dedupe_same_span` (1526–1537) is per LINE: one named or assigned hit removes every entropy
  finding on that line.
- `reasoned_parts_from_text` (428–448): a stanza is reset only by a blank line, never by an entry.
- `ignored` (576–596): `fnmatch`, `*` crosses `/`, `g` also matches `g/*`.
- `Deferment.malformed` holds the raw token after `review-by:` and `deferment_lines` (926–929)
  prints it, for a refused line too.
- At HEAD the cap is charged after the value subtraction (1506–1511), so the README's "a finding
  past the 50,000 cap is counted as live, vouched or not" needs driving.

## 4. Re-run lines (2026-12-27T15:30Z–15:45Z; `uptime` load 5.9 before the first)

The brief's `(cd tools && …)` lines were run without `cd`, as below; each alone, under `nice`.

| # | Command (as run) | Result |
|---|---|---|
| 1 | `git merge-base --is-ancestor` for both commits | exit 0, exit 0 |
| 2 | `nice -n 10 python3 -m unittest discover -s <WORKTREE>/tools -t <WORKTREE>/tools -p test_secretscan.py` | exit 0; `Ran 345 tests in 28.472s`, `OK` (run twice; 24.6 s the first time, exit not captured that time) |
| 3 | same with `-p test_allowmarker.py` | exit 0; `Ran 105 tests in 1.612s`, `OK` |
| 4 | `PYTHONPATH=<WORKTREE>/tools nice -n 10 python3 -m unittest test_floor.G3GraceCannotBeExtendedTest test_floor.DefermentLineTest` | exit 0; `Ran 18 tests in 103.469s`, `OK` |
| 5 | `nice -n 10 python3 <WORKTREE>/tools/secretscan.py --selftest` | `selftest OK`, exit 0 |
| 6 | `nice -n 10 python3 <WORKTREE>/tools/secretscan.py --root <WORKTREE> <WORKTREE>` | exit 0; `✓ secretscan all accepted`, `… · 0 by vouched value`, no `vouched values:` block, 96 advisory |
| 7 | `git archive ba7cb05a^ tools` and `ba7cb05a tools` into `<SCRATCH>/old`, `<SCRATCH>/new` | both exit 0 |
| 8 | `python3 -I <SCRATCH>/old/tools/secretscan.py --root <WORKTREE> --json <WORKTREE>` and the same with `new` | both exit 0 |
| 9 | `<SCRATCH>/cmp.py old.json new.json` (drops `vouched_values` and `suppressed.by_vouched_value` from new, tests equality) | `dropped vouched_values = {'entries': [], 'refused': [], 'unmatched_lines': []} ; suppressed.by_vouched_value = 0` · `equal after dropping the two fields: True` · 96 findings each |
| 9b | (mine) the same two scanners without `--json`, `diff old.txt new.txt` | one line differs: the `suppressed:` line gains ` · 0 by vouched value`; nothing else |
| 9c | (mine) old against HEAD's scanner | differs in `accepted` and `suppressed` (19 → 20 markers, 4 → 3 URL tokens): the later commits, not the delta |
| 10 | `python3 <WORKTREE>/tools/checklist.py --root <WORKTREE> --brief … --commit ba7cb05a --commit b1516080` | exit 0; 7 shared lines, 0 local, 4 brief sections; worked through in §9 |

`git -C <WORKTREE> status --short` after the runs: clean.

## 5. Probes (2026-12-27T15:45Z–15:57Z)

All in scratch git repos under `<SCRATCH>/repos/`, built by `<SCRATCH>/lib.py` (a `Repo` helper:
`git init`, write files, run a scanner with `python3 -I <scanner> --root <repo> …` and cwd set to
the repo, so `--staged` reads that repo; every run's stdout and stderr is searched for the
registered synthetic tokens and a hit prints `!!! LEAK`). Tokens come from a seeded generator
(`rnd(label, n)`), never written down. Each probe ran against HEAD's scanner
(`<WORKTREE>/tools/secretscan.py`) and the build's (`<SCRATCH>/new/tools/secretscan.py`, from
`git archive ba7cb05a`). "Both" below means the two gave the same result.

### P1 — core corpus, three planes (`<SCRATCH>/p1.py`)
A pretty-printed `data/summary.json` holding: `<machine>_OsDisk_1_<32 hex>`, `<machine>-DiskCopy-
<14 digits>` (machine name long enough to reach 32 characters), a dated mixed-case filename stem,
a 40-char mixed token, a 40-char lower-hex token.
- No values file: whole tree, path and `--staged` each rc=1; four `high-entropy`, one
  `low-variety-entropy`. `unmatched_lines` is `[]` on the tree run and `null` on the other two.
- `--value-entries data/summary.json`: rc=0, five lines; the five digests equal `sha256` of my
  own five tokens (computed in the probe, not by the scanner).
- Those five lines written unedited under one comment line: all three planes rc=0, `verdict
  accepted`, `by_vouched_value 5`; headline `✓ secretscan all accepted — nothing live; excused,
  not absent: 5 by vouched value.`; five `first at data/summary.json:<n>` rows; five advisory
  findings on `.secretscanvalues` itself. Both. (Also the first sight of §P4c.)
- Same under `/usr/bin/python3` (3.9.6) via `RV_PY`: same results.
- Criterion: claims 2, 6, 8, 9. Holds.

### P2 — a value under a credential-named key (`<SCRATCH>/p2.py`)
Eight keys (`password`, `api_key`, `client_secret`, `token`, `private_key`, `secret`,
`auth_token`, and the control `name`), each with its own 40-char token, in four files.
| Form | What fires | `--value-entries` offers | Every token vouched |
|---|---|---|---|
| YAML `key: value` | `assigned-secret` ×7, `high-entropy` on `name` | `name` only | rc=1, 7 `assigned-secret` live, `by_vouched_value 1` |
| JSON, pretty | `high-entropy` ×8 | all eight, the seven credential keys included | rc=0, nothing live, `by_vouched_value 8` |
| JSON, one object a line | `high-entropy` ×8 | all eight | rc=0, `by_vouched_value 8` |
| JSON, 40-char lower-hex values | `low-variety-entropy` ×8, rc=0 with no file | all eight | rc=0, `by_vouched_value 8` |
Both scanners, identical. Criterion: claim 1 ("`assigned-secret` never can"), claim 5 ("it never
offers a credential"), README "Never `assigned-secret`: the key has already called the value a
credential". Fails in JSON. Candidate VV1.
- Sweep for a record of the cause: `coldsweep … "SECRET_KEY_RX never matched|closing quote on the
  key|JSON key|quoted key|\"password\": \""` → one hit, `tools/secretscan.py:395` (the comment).
  A second sweep for `assigned`/`SECRET_KEY` within 80 characters of `JSON` → 0 hits in the
  unbarred tree. `tools/README.md` lines 700–1090: no statement that a JSON key is not read.
- The delta's own tests of this line: `test_an_assigned_secret_is_not_excused_by_value` and
  `test_a_credential_is_never_offered` both write `data/c.yaml` (delta, test_secretscan.py).

### P3 — each named format, rule on and rule off (`<SCRATCH>/p3.py`)
One synthetic sample per rule in `NAMED` (asserted equal to the rule set), in JSON, with an entry
for the whole sample and for every token in it.
- Rule on: all 16 still fire, `by_vouched_value 0`. Both. Claim 1's first half holds.
- Rule off (`--disable <rule>`): `github-token`, `slack-token`, `google-api-key`,
  `gcp-oauth-secret`, `stripe-key`, `anthropic-key`, `openai-key`, `npm-token` leave one
  `high-entropy` finding that stays live and is not offered (`_is_structural` holds). The two
  header rules, `aws-access-key-id`, `slack-webhook` and `twilio-key` leave no entropy finding.
  **`sendgrid-key`: rc=0, `by_vouched_value 2`, 2 offered. `jwt`: rc=0, `by_vouched_value 3`, 3
  offered.** Both scanners. **`basic-auth-url`: HEAD rc=0, `by_vouched_value 1`, 1 offered**; the
  build rc=0 with nothing fired (the userinfo token became an entropy candidate in `f5455412`).
- `password: <token>` in YAML with `--disable assigned` or `--disable assigned-secret`: rc=0,
  `by_vouched_value 1`; `--value-entries --disable assigned` offers it. Both.
- Criterion: claim 1's second half, A5, the comment at secretscan.py:1198–1200. Fails for three
  named rules at HEAD (two at the build) and for the assigned rule. Candidate VV2.

### P4 — `--value-entries`, odd paths, the reason grammar (`<SCRATCH>/p4.py`)
Eight files (plain, `a[1]`, `st*r`, `q?`, a space, a `#`, a macron, a leading space), one entry
already in place and one refused (40-hex) line.
- rc=0. stdout: one `<digest>  <glob-escaped path>` line per live excusable finding (`a[[]1]`,
  `q[?]`, `st[*]r`), none for the already-vouched file, none for the two unwritable paths, and
  **two lines for `.secretscanvalues` itself** (the 64-hex digest on line 1 and the 40-hex run on
  the refused line 3). stderr: `path:line <N chars, entropy X>` per line, a note for each
  unwritable path (`repr` of the path), and the closing instruction. No token in either stream.
- (a) the printed lines pasted after a blank line: all refused (`refused 8`), rc=1.
- (b) pasted directly under an entry whose reason is trailing: all refused.
- **(c) pasted directly under a block that opens with a comment line: `refused 0`,
  `by_vouched_value 8`.** No reason was written for any pasted line. Candidate VV3.
- (d) each given a reason: only the two unwritable paths stay live.
- (e) `--value-entries --json` rc=2. (f) with a blocking finding present: plain rc=1,
  `--value-entries` rc=0; argparse accepts `--value`, `--va`, `--v`.
- Both scanners identical.

### P5 — refused lines and never-print (`<SCRATCH>/p5.py`)
23 line shapes, each run as `--json`, human, `--staged` and `--value-entries`.
- A value where the digest goes (bare, with a reason, with a lapsed date, with an unreadable
  date, after a `sha256:` label): refused, finding still live, no token in any output; the
  deferment row reads `'(refused entry)'`. Holds.
- 63 hex, 65 hex, no path, `**/*`, `*.*`, no reason, `#` alone, `# --`, a date alone, a BOM before
  the digest: each refused with the fault named, finding live.
- Accepted: a one-letter reason; the glob `*a*`; tab separators.
- A leading `/` or `!`: a whole entry that never matches, reported `excused nothing in the whole
  tree`.
- **Echoes found:** (i) a token written straight after `review-by:` is printed on the deferments
  row and in `--json` `malformed`, on a whole entry and on a refused line alike; (ii) a whole
  entry's path text is printed (`excused nothing` row, `--json` `path`). Neither is the
  pasted-digest mistake. Candidate VV8 (NIT).
- Both scanners identical.

### P6 — shapes of the values file; token edges (`<SCRATCH>/p6.py`)
- CRLF (trailing or stanza reason), no final newline, upper-case digest, a symlink to a file in
  the repo: entry counts, rc=0. NUL and invalid bytes above an entry: that line refused, the
  entry below counts. A directory of that name, or mode 000: rc=2 `cannot read <path>`.
- A mixed-case digest: the entry counts and the values file's own line trips `high-entropy`
  (rc=1). Not raised: fails closed, and a digest is copied, not typed.
- A duplicate entry: the second shows as unmatched. A data file both exempt by
  `.secretscanignore` and vouched: `files_by_ignore_glob 1`, `by_vouched_value 0`, entry
  unmatched (A4's last clause holds). A marker and an entry on one YAML finding: marker 1, value
  0 (claim 3).
- A value pasted into the values file: `high-entropy` on `.secretscanvalues`; with the file
  listed in `.secretscanignore` that finding is gone (README says not to).
- Entry `<digest>  data/`: excused in `summary.json`, in `two.json` (its other value still
  blocks) and after `k=` in a text file; `src/config.json`, the value plus one character, the
  value plus `==`, and one character plus the value all still block (claim 2).
- Both scanners identical.

### P7 — the staged plane (`<SCRATCH>/p7.py`)
- (a) data staged, values file untracked: hook rc=0 `by_vouched_value 1`; no output line says
  the values file is not staged; after the commit a fresh `git clone` scans rc=1.
- (b) values file git-ignored: hook rc=0, local whole tree rc=0; fresh clone rc=1.
- (c) entry committed, deleted from the working tree only: hook rc=1.
- (d) index holds a whole entry, working tree a refused one: hook rc=1, `refused 1`.
- (e) a macron in the path: `--staged --value-entries` line, given a reason, counts on both
  planes.
- Both scanners identical. Criterion: claim 8, A7, README "Limits, stated". The limit is as
  stated; the hook is silent about it. Candidate VV9 (NIT, risk).

### P8, P9 — overlong lines, the cap, JSON escapes, PEM bodies (`<SCRATCH>/p8.py`, `p9.py`)
One-line files of 4,194,304 + 300,000 characters (window 4 MiB, overlap 64 KiB).
- A vouched 40-char token mid-window: `by_vouched_value 1`. **In the overlap: one occurrence,
  `by_vouched_value 2`** (both scanners). Straddling the cut with 18 characters before it: rc=0,
  counted once (the short piece is no finding). An 80-char vouched token with 40 characters before
  the cut: rc=1, the cut piece live, as the README says.
- A longer token cut by the window exactly after a vouched prefix: the prefix piece is excused
  (`by_vouched_value 1`) and the whole token still blocks from the next window. Safe.
- **The cap.** 50,001 blocking lines, then a vouched token. Build: `by_vouched_value 0`, entry
  `matched 0`, the token counted live past the cap (README true as built). **HEAD:
  `by_vouched_value 1`, `matched 1`** (README's sentence no longer true; `ca73f179`). Candidate
  VV4 (NIT).
- JSON escapes: a token with `+` in its middle is cut there and neither piece reaches 32
  characters, so nothing fires and nothing is offered; a token with `\/` is offered as two lines,
  one per piece; every offered line, given a reason, excuses its piece. The digest is always of
  the piece the scanner flagged (A4 holds); it is the sha256 of the decoded value only when no
  escape falls inside it.
- PEM: header and body on one JSON line: `private-key-header` fires, nothing offered. Body with
  no header (one line, an array of 64-char lines, bare text lines): 13 or 23 `high-entropy`
  findings, **all offered, all excused when vouched** (README states this limit). For three
  synthetic key forms `_bare_run_hit(whole body)` is true and `_is_structural` calls 0 of the
  entropy tokens structural: every body holds `/`, which the token class leaves out. Candidate
  VV5 (NIT).

### P10 — the floor (`<SCRATCH>/p10.py`)
- `.atelier-floor.json` `flags.secretscan.args` of `--value-entries`, `--value`, `--va`, `--v`,
  `--value-entries=1`, on `--plane hook` and `--plane ci`: each refused, `may not contain …`.
- `flags` of `["--disable", "assigned"]` with an entry for a YAML `password:` value: on both
  planes secretscan prints `all accepted … by vouched value`. (VV2's route is reachable from a
  child's declared flags.)
- No floor config, a values file with one lapsed date on an entry and one on a refused line:
  both planes honour the entry; the scanner's line and the floor's own note agree (2 lapsed).
- Probe artefact, not a finding: run as `python3 -I floor.py`, the floor's `deferments` came
  back all zero, because isolated mode drops the script directory from `sys.path` and
  `_deferments_for` reads an import failure as none. Re-run without `-I`: `dated 2, lapsed 2`.
- `allowmarker.DEFERMENT_FILES` counted by hand: 14 files, as README's "fourteen extra reads".
- Readers of the values file outside secretscan: `floor.py:3415` and `floorfleet.py:1294`, both
  through `deferment_summary_for` (counts only; no glob or line text printed).

### P11 — leftovers (`<SCRATCH>/p11.py`)
- Escaped entries `st[*]r.json` and `a[[]1].json` reach only their own files; written raw they
  reach `st-other-r.json` and `a1.json` (plain `fnmatch`).
- 26 entries: 20 `first at` rows, then `…and 6 more (--json lists every one)`; `--json` has 26.
- `unmatched_lines` is a list for `()`, `.`, the absolute root, `. a.md`, `--disable jwt`,
  `--disable assigned`; `null` for a file, a subdirectory, `--staged`, `--disable high-entropy`,
  `--disable low-variety-entropy` (claim 6).
- A repo with findings and no values file, old scanner against the build, three planes: exit
  codes equal, `--json` equal once the two fields are dropped. The human report gains the
  ` · 0 by vouched value` part and, on a blocked run with an entropy finding, five hint lines
  naming `--value-entries` (claim 11 holds for the gate; the hint is new text on every such run).

## 6. Mutation probes for A9 (`<SCRATCH>/mut.py`, 2026-12-27T15:50Z)

A scratch copy of HEAD's `tools/`; one edit per mutant; then `python3 -B -m unittest` over
`test_secretscan.VouchedValue`, `…Rules`, `…Refusals`, `…Review`, `…Entries`, `…Staged` and
`test_allowmarker.TestValueEntries` (36 tests; the pristine copy is green).
- Killed (18): `_is_structural` always false; an entry's glob matching every path; the reason
  test dropped; a date alone as a reason; the wildcards test dropped; a refused line's deferment
  keeping its text; a refusal quoting the line's first word; the staged plane passing no values;
  every run claiming it saw everything; a rule turned off still judging; no glob escape;
  `--value-entries` exiting by the findings; an exempt file consulting the values; the digest
  compared case-sensitively; the value subtraction ahead of the marker; the hint removed; the
  hint on a named-only block; the excused count left out of the verdict; the per-line dedupe off.
- Survived (5): (m1b) `_is_structural` without its private-key half; (m2) `excuses()` without
  its `VALUE_RULES` test (an equivalent mutant: a digest is only ever taken for an entropy
  finding); (m11) `--value-entries` offering a path that holds `#`; (m14) the value hashed
  without its `=` padding; (m20) `scan_paths` no longer loading the file by default (no caller
  but `_main`, which always passes it).
- Not reachable by mutation because no test exists at all: a value under a JSON credential key
  (P2), 12 of the 16 named rules under `--disable` (P3), a vouched token on a windowed line (P8).

## 7. Mirror sites, V3 (2026-12-27T15:52Z)

- `coldsweep … "secretscanvalues|ValueAllows|value_entries|value-entries|vouched|VALUE_RULES"`
  (the three `--also-exclude` paths the brief gives): outside the four delta paths the unit is
  named in `docs/method/GUARDS.md:372` and `:568`, `tools/README.md` (§ *Vouching for one value*,
  the usage block, the escape-hatch paragraph, the deferments section), `tools/floor.py:1848–1865`,
  `tools/test_floor.py:2807`, `tools/test_report.py:736`, and the board index line for this
  pass. (`instruments/ccarchive*` hits are the unrelated word "vouched".)
- `coldsweep … --also-exclude docs/roadmap --also-exclude CHANGELOG.md … "secretscanignore"` and
  `"secretscan:allow|two hatches|escape hatch"`: three places list the hatches for a false
  positive and stop at two: `docs/build/templates/workflows/floor.yml:57–66` ("Two hatches"),
  `skills/repo/scan.md:40–44` ("the two hatches"), `skills/repo/hook.md:92–94`. Candidate VV6.
- `docs/method/GUARDS.md`: the level table (366–374) and the lowering table (568) carry the new
  row; 366 says "four levels" (no other "three levels" left: sweep for `three levels|four
  levels` → only unrelated hits). 507–509 ("it does, in three places") lists marker, glob and
  floor advisory as the downward lanes and was not touched; read as history of the argument, not
  raised alone, noted under VV6.
- `publishscan.matches(".secretscanvalues")` → `None` (the file is not treated as unsafe to
  publish).
- Board titles (index only): `grep` of `docs/ROADMAP.md` for `secretscan|GUARDS|floor.py|flags`
  shows this pass (`160/2170`), four other queued secretscan passes by title (`160/350`, `/660`,
  `/1030`, `/1040`), and `320/1210` (a hand-up about the 50,000 cap). No title names a pass on
  the `floor.py` refusal or the `GUARDS.md` rows this delta added, so those two parts are
  reviewed here (the brief put them in scope); whether another record covers them is checked at
  reconcile.

## 8. Lens 4 (2026-12-27T15:55Z)

- Catalogues read, not recalled: OWASP Top 10 2021 A04 and A09 (top10.owasp.org pages) and ASVS
  4.0.3 V1 and V14 (the project's GitHub source), fetched this session. Lines that bear: A04
  "plausibility checks at each tier" and "misuse cases" in tests (→ VV1, VV2), CWE-209 (→ P5);
  A09 CWE-117 (echoed text is passed through `report.safe_text` or `repr`: `ValueAllows.
  report_lines`, `deferment_lines`, `value_entry_lines`; `str.isprintable` is false for format
  characters, so a bidi control goes the `repr` way), CWE-223/778 (every excusal is counted; the
  overlap double count and the silent hook, VV4 and VV9), CWE-532 (`--value-entries` prints
  digests; the floor refuses it in `flags`, P10); ASVS 1.1.2 (threat modelling per design change:
  the build-time enumeration, if any, is in the barred intent item, checked at reconcile), 1.1.6
  (the reason and date grammar and the path match are the shared ones), 14.1.5 (the values file
  is ordinary tracked text, so a change shows in a diff as a digest and a reason and nothing
  else: the README's "open that line before you approve" is the only control).
- `/security-review`: the skill was invoked at 2026-12-27T15:54Z with the worktree clean (`git
  status --short` → 0 lines; this brief unmodified), so it could read nothing barred. Its own
  preamble ran against the worktree and showed an empty diff, plus one commit (a board claim by
  another queue run: subject and trailer, no account of this delta). It reads the session's
  pending diff and cannot be aimed at a landed commit, so the delta's three `.py` files were laid
  out as a pending diff in a scratch repo (`<SCRATCH>/secrev`: the three files from `ba7cb05a^`
  committed, then overwritten from `ba7cb05a`; `git diff --stat` → 335 insertions, 27 deletions)
  and the skill's method was applied to that diff by this reviewer, inline. Its sub-task steps
  were not delegated: a sub-agent's model is not this session's to fix, and rule 4 puts every
  judgement on the named tier. Result under the skill's own bar (report only what is above 0.8
  confidence of exploitation; hardening, logging and audit-trail gaps excluded): nothing to
  report. No command or code injection (no new subprocess, `eval` or deserialisation; the file is
  read as text), no traversal (a fixed name under `--root`; a symlink is followed, and what is
  echoed from it is line numbers, fixed fault strings, an entry's path field and a `review-by`
  token), SHA-256 used as an identifier and not as a secret-keeper. Weight: nearly none. The
  skill's exclusions are the classes this unit's risk lives in, so its silence is no evidence on
  VV1 or VV2.
- Privacy of the text: the delta's added lines searched for addresses, hosts and paths
  (`grep -E '^\+' <SCRATCH>/delta.txt | grep -Ei '@host|\.nz|\.com|/Users/|private IP ranges'`) →
  two hits, both fixture shapes (`hooks.slack.com/services/` and `user:…@example.org`).
  `leakscan` and `secretscan` over the five delta files at HEAD: both exit 0. Test tokens are
  built at run time from digests of fixed words.

## 9. Other checks

- Finding prefix: `grep -rlE '\bVV[0-9]+\b' docs/reviews docs/roadmap` (names only, no content
  printed; a deliberate names-only look across barred folders, disclosed) → one file, this
  brief. `VV` is free.
- Test suites under `/usr/bin/python3` 3.9.6: `test_secretscan` exit 0 (345 tests),
  `test_allowmarker` exit 0 (105 tests). `test_floor` does not import on 3.9 (one test tried:
  `FAILED (errors=1)`), as `tools/README.md` § *Tests* says (tools run on 3.9, tests need 3.11).
  The floor workflow pins 3.12 (`.github/workflows/floor.yml:101`); the hook runs the machine's
  `python3`.
- `namescan.py:168` calls `secretscan.scan_lines("body", numbered)` with no `values`: a commit
  message is never vouched for (claim 8's second half; the author's test of it is green in §4).
- No other caller of `scan_paths` exists outside `secretscan._main` and tests (`grep` over
  `tools/`, `skills/`, `docs/build/`).
- Side effect, disclosed: running the brief's test lines wrote git-ignored bytecode under
  `<WORKTREE>/tools/__pycache__`; `git status --short` stayed empty throughout.
- NOT RUN: the builder's comparison across other repositories (the brief bars it).

### P12 — a short value under a credential key (`<SCRATCH>/p12.py`, 2026-12-27T16:01Z)
A 14-character mixed token as `password: <t>` in YAML, and as `{"password": "<t>"}` in JSON
(pretty and one line). HEAD and the scanner from before the delta (`<SCRATCH>/old`): YAML fires
`assigned-secret`; both JSON files fire nothing. So the JSON key gap that VV1 rests on predates
the delta and is wider than it. Outside the delta; named in VV1 as wanting its own board item.

## 10. Candidate findings and what decided each (2026-12-27T16:02Z)

| ID | Severity | Evidence | Criterion |
|---|---|---|---|
| VV1 | MAJOR | P2, P12; secretscan.py:386–397, 1190–1196; the two YAML-only tests | claim 1, claim 5, README "Never `assigned-secret`"; a silent pass on the credential gate in the unit's own file class |
| VV2 | MINOR | P3, P10; secretscan.py:1198–1211 | claim 1 second half, A5; needs a visible `--disable` |
| VV3 | MINOR | P1, P4(c); allowmarker.py:428–448 | claim 5 "refused until a reason is written"; the report's "reasoned" |
| VV4 | NIT | P8 (cap, overlap) | claim 10's cap sentence at HEAD; claim 6's count |
| VV5 | NIT | P9; mutant m1b | `_is_structural`'s docstring; README states the limit |
| VV6 | NIT | §7 | V3 |
| VV7 | NIT | P4 | claim 5 "each live finding a value may excuse" feeding on the file's own digests |
| VV8 | NIT | P5 | claim 4 "its text is never printed" |
| VV9 | NIT | P7 | A7; README states the limit |
| VV10 | NIT | mutants m11, m14, m20; no windowed-line test | A9 |

Checked and not raised: a one-letter reason is accepted (the marker grammar's own floor); `*a*`
is accepted as a path (the entry is exact-value, and the scanner's own lines are exact paths); a
mixed-case digest trips the blocking net on the values file (fails closed); `.secretscanvalues`
as a directory or unreadable is exit 2; a whole entry whose path is `/x` or `!x` never matches
and is reported; a token cut by a window so that a piece equals a vouched value still blocks
from the next window; `GUARDS.md`'s "where a file can hold no marker" is not enforced by the tool
(an entry may name a YAML file); the human report shows the first 20 rows of each kind and says
`--json` has the rest; the blocked report's new hint lines (claim 11); `floor.py -I` reading no
deferments (a probe artefact).

Severity reasoning for VV1: the line "never what a key calls a credential" is the unit's own
safety line, stated in the README and the code; it fails in JSON, the file class the unit
serves; the failing run is green and says `all accepted`; the two tests that assert the line
pass because they use YAML. Shown by probe, so an issue; a way round a check, so of the kind
`REVIEW.md` fixes before use. The verdict word follows: not to be relied on as it stands for
that one MAJOR.

## 11. Act 1 written (2026-12-27T16:03Z)

- Act 1 appended to the brief below a `---` divider and the Status line updated; nothing else
  in the worktree changed (`git status --short` → ` M docs/reviews/2026-12-20-1453-…-cold.md`).
- The repo's own text scanners over the edited brief: `secretscan` exit 0 (one advisory, the
  pinned 40-hex HEAD id); `reviewscan` exit 0; `linkscan`, `datescan` exit 0; `spellscan`,
  `wrapscan` exit 0 (the review store is out of their scope); `pathscan` exit 1 on a fixture
  path named in the text (`pathscan` is scoped out of `docs/reviews` in `.atelier-floor.json`).
  `leakscan` first exit 1: the 8-digit short id of the last later commit reads as a phone
  number (`nz-phone`). That id is now written with 10 characters, here and in the brief;
  `leakscan` then exit 0 over a scratch copy of both files.
- Slip, disclosed: while checking the above, one command copied this log to a file beside the
  worktree folder and removed it in the same command. It is gone (`ls` shows no such file). No
  other write was made outside the worktree's brief, this log and `<SCRATCH>`.
- Scratch kept for act 2 (probe scripts and the two extracted scanners); to be deleted when the
  pass ends.
- Times in this log's headings are to the nearest few minutes. Clock readings taken with
  `date -u` during the pass: 15:25:38Z (start), 15:56:21Z, 15:59:51Z, 16:03:35Z (act 1 saved).

## 12. Act 2 (from 2026-12-27T16:05Z)

- Release message received from the orchestrator. Checked before opening anything barred:
  `git -C <WORKTREE> log -1 --format='%h %s' -- <brief>` → `833f5d2e reviews: act 1 of the
  160/2170 cold pass (secretscan vouched value)`; `git branch -a --contains 833f5d2e` →
  `origin/main`; `git status --short` empty; `git diff 833f5d2e -- <brief>` empty. Act 1 is
  durable and committed. The worktree's HEAD is now `833f5d2e`.
- Order of the deferred reading: the pointer, the intent item, the two delta commits' message
  bodies, the `CHANGELOG.md` entry, then the held sibling.

### Deferred reading done (2026-12-27T16:05Z–16:08Z)

- The pointer `160/2170`, whole: refs, the brief line and the drain's claim; no account of the
  delta.
- The intent item `320/140`, whole (132 lines): the report, the second instance, "Built
  (2026-12-14)", "Closed", the three bar answers.
- `git log -1 --format=%B` for `ba7cb05a` and `b1516080`; the subjects and diffs of `785909e2`
  and `e42459cc` (both carry a subject and a trailer only).
- `CHANGELOG.md` lines 833–846, the delta's entry.
- The held sibling `<HELD_COPY>`, whole (76 lines): the brief-writer's re-run table and eleven
  seeded questions. It says no prior verdict exists for this subject.
- Records that mention this work, found with `grep -rlE '320/140|secretscanvalues|160/2170'
  docs/sessions docs/reviews`: the builder's session file (one table row), the brief-writer's
  session file (read), the `160/2190` brief-writer's session file (three lines), and the
  `160/2190` review (`docs/reviews/2026-12-20-1513-…-cold.md`, its lines on `--value-entries`
  and on the overlap with this pass: claim 14 there, its record point 10, its log 6.8). Three
  other review files name the item number only in lists of work then in flight.

What the deferred reading changes:
- The intent item says the pointer form was "Not built … which the value form makes unnecessary
  for the two cases seen". Said plainly; the README does not repeat it.
- The intent item's "Built" list and the README's limits together are the design's threat list
  in substance (the wrong class of finding excused; a value typed into a shell; a value echoed
  by a refusal; the listing flag as a guaranteed pass; the two planes disagreeing; a guessable
  digest). The JSON key is not on it.
- `e42459cc` moved the `floor.py` refusal into pointer `160/2190` and said so there. The
  `160/2190` pass ran in this drain and found the refusal holds (its claim 14), as P10 did here.
  So this brief's sentence "Neither says where those parts are reviewed" is wrong for the
  `floor.py` half, and my act-1 line "No board title names another pass on them" was true of
  titles and wrong in substance for `floor.py`. `785909e2` dropped `docs/method/GUARDS.md` and
  no open pointer names the two rows (a loop over every `160/…` pointer's "Delta, scoped to
  paths" lines for `floor.py|GUARDS.md` shows eleven pointers, none for these rows).
- The same three overclaims stand in the commit body, the `CHANGELOG.md` entry and the intent
  item: "an assigned secret never" (VV1), "turning a provider's rule off does not make its key
  excusable" (VV2), "a pasted line is refused until someone writes one" (VV3); and "a private
  key never", without the README's limit (VV5).
- The builder's comparison over 13 repositories stays NOT RUN. The record states it as a
  measurement with its counts, which is the strength a measurement allows; on this tree and on
  a scratch corpus it reproduced.
- The brief-writer's re-runs: 322 and 102 tests at `f5455412` against 345 and 105 at HEAD (the
  later commits added tests); every other line agrees with mine.

### P13 — the seeded questions not yet driven (`<SCRATCH>/p13.py`, 2026-12-27T16:07Z)
- Q3, second half: the values file deleted in the index, kept in the working tree, new data
  staged: hook rc=0, `by_vouched_value 1`; a fresh clone of the commit rc=1 with both data files
  live. Both scanners. The same direction as VV9.
- Q6: a whole-tree run reads an untracked file that is not git-ignored and `--value-entries`
  offers its digest; a git-ignored file is not walked, and named outright it is scanned and
  offered. So a digest can be offered for a value that is not in the tracked tree. The README's
  "Vouch only for a value you would be content to publish" covers it. Not raised.
- Q9: a file name holding ESC and a newline: no stdout line, the stderr note prints its `repr`,
  no raw control byte in either stream. Both scanners. (The build's plain blocked report echoed
  a raw control byte from that name somewhere outside the unit's lines; HEAD does not.)
- Q4: an entry for a token a named rule takes: rc=1, the named finding live, the entry reported
  unmatched on the whole-tree run.
- Q7: two entries for one value: the second is reported `excused nothing in the whole tree:
  delete it if the value has gone`. The value has not gone. Same wording when a marker (P6) or a
  `.secretscanignore` glob (P6) took the finding first. Candidate VV11, formed at reconcile.

### Findings formed at reconcile
| ID | Severity | Evidence | Criterion |
|---|---|---|---|
| VV11 | NIT | P6, P13 Q7; secretscan.py:1307–1309 | seeded question 7; the row names a cause that is not the cause |
| VV12 | NIT | `785909e2`'s diff; the pointer loop above | seeded question 10; the brief's "a narrowing that fences off a risk is a finding" |

Seeded question 2's second half (the hint prints for any file, and an entry counts in a file
that could hold a marker) was weighed again with the question in front of me and stays not
raised, as in act 1: no new evidence, and the hint's own words limit it to a file that can hold
no marker.

Final: Not ready to use, for VV1. 12 findings: 1 MAJOR, 2 MINOR, 9 NIT.

## 13. Act 2 written (2026-12-27T16:10Z)

- Act 2 appended to the brief below a second `---` divider, act 1 left as committed; the Status
  line now reads VERDICT. `git status --short` → the brief only (`160 insertions, 3 deletions`
  against `833f5d2e`). Not committed, not folded: both are the orchestrator's.
- The orchestrator's release message is quoted in the verdict's provenance with `<HELD_COPY>`
  for the sibling's path. No resume message was received.
- Over a scratch copy of the final brief and this log: `leakscan` exit 0, `secretscan` exit 0
  (one advisory each, the pinned 40-hex HEAD id). On the brief in place: `reviewscan`,
  `linkscan`, `datescan` exit 0. A search of both files for a home path, the held folder or the
  log folder → none (one hit in this log is the literal text of a search pattern).
- Scratch deleted: `<SCRATCH>` no longer exists (probe scripts, the two extracted scanners, the
  scratch repos, the mutation copy). The probes are described above in enough detail to rebuild.
- Clock readings in act 2 (`date -u`): 16:05:29Z (release checked), 16:07:56Z, 16:08:41Z,
  16:09:39Z.
