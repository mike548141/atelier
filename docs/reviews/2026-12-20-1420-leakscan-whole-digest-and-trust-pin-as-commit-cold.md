# Cold pass — `leakscan` compares a binary's whole digest, and the floor workflow reads the trust list at a pin resolved as a commit (`350/020` items 1 and 2) (`160/2150`)

**Status: QUEUED 2026-12-20 UTC — briefed, not run. Waiting on the principal's approval of the
review tier (Fable); no pass, no review-tier model and no cold read has been started.**
Briefed 2026-12-20 UTC by a headless brief-writer (this brief-writer, transcript id `88170952`,
Opus 5.5), started by a fleet health sweep.
**Board:** `docs/roadmap/160-doctrine-review-owed/2150-rule-4-cold-pass-queued-whole-digests-and-a-pin-read-as-a-commit.md`

**Pass type:** code cold pass, per `docs/method/REVIEW.md` rule 4, on two floor checks every
child runs: `leakscan`'s binary manifest comparison, and the reusable floor workflow's step that
picks the signature trust list for a child.
**Tier:** Fable, the newest version, checked at selection by whoever takes the pass. A session
that cannot run on it stops (rule 4).
**Finding prefix:** `WD` (no use under `docs/reviews/` or `docs/roadmap/` when this brief was
written); confirm it is still free and say so in the verdict.
**Size of this pass:** small to medium. One code commit, of which the delta paths carry about
155 changed lines in `tools/leakscan.py`, 29 in `.github/workflows/floor.yml`, about 180 in
`tools/test_leakscan.py` and 140 in `tools/test_templates.py`, plus the pointer's landing commit
(board files only). The weight is in two small comparisons and their dated and refused edges.

**Why it earns a review.** Every child's leak gate and its signature check rest on these two
comparisons, and both new paths fire only on a digest or pin shape that ordinary runs do not
reach, so the floor going green says nothing about them. The failures that matter are silent:
- **A changed binary accepted.** A `.leakscanbinaries` line that should no longer accept the
  bytes (a short entry after its end date, an entry whose case or length is odd, a renamed file
  matched to the wrong line) does, and leakscan prints "all accepted".
- **A trust list read at the wrong commit.** The step resolves a child's `atelier@<pin>` to a
  commit other than the one the pin means, or skips verification with a warning where it should
  have read the list, and the signature check prints green against the wrong signers or none.
- **The opposite edge, also a cost:** a refusal that reds every child's CI on a shape no one
  meant (a ref atelier itself creates named like a pin; a pin form children hold today).

## Spawn provenance

- **Author of the work under review:** queue run `4817868d` (Opus 5.5 orchestrating a Sonnet
  5.5 worker, named `qr-4817-leakscan` on the intent item). `6f7f893f` carries a Sonnet 5.5
  trailer; `75fb96a9`, the pointer's landing commit, carries an Opus 5.5 trailer.
- **Who wrote this brief:** this brief-writer (transcript id `88170952`, Opus 5.5), a headless
  session a fleet health sweep started in this repo's worktree. It wrote no part of the delta.
  **Off-tier for review, disclosed: the brief-writer forms no finding and writes no severity**,
  ran no review, used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** this brief-writer (`88170952`); queue run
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
  launch prompt; `CLAUDE.md`; the review skill's `brief.md`; **the pointer `160/2150` whole; the
  intent item `350/020` whole, including the builder's 2026-12-14 notes on all seven fixes and
  its bar answers; the message body of `6f7f893f`** (printed by a `git show --stat`); the
  `75fb96a9` diff, which includes the closing note on `160/990`; the `350` group README and the
  first 40 lines of `350/010`; `PRINCIPLES.md` § *Compare in full*; and, for house form, the
  `160/2140` fleet brief and its held sibling and the status line of one earlier leakscan
  verdict. It read the delta diffs in full, ran the re-run lines below, and ran one
  `secretscan` probe. Its harness also loaded user-level instruction files holding private
  context this brief does not carry. Everything evaluative it formed is in the held sibling.

## The acceptance test

Judge the work against what it was built to do, not against the builder's account.

- **The principal's words**, 2026-08-23, verbatim, as recorded in the `350` group README, on an
  agent that compared 16 hex characters of a SHA-256 and argued the residual away: *"assumptions
  like '64 bits is still far past accidental collision on manifests this size' are not
  acceptable when we are talking about potential for data loss… I need you to understand that I
  consider that unacceptable in all future endeavours."*
- **The house rule written from them:** `docs/method/PRINCIPLES.md` § *Compare in full: never
  weaken the primitive you chose* (lines 264–276 at this brief's HEAD): compare the whole value;
  shorten for display only, after the comparison; a residual that cannot be removed is printed
  in the check's own output.
- **What this delta was built against** (`350/020`, filed 2026-12-14 by the sweep in `350/010`
  before any fix, items 1 and 2, verbatim):
  1. *"`leakscan` accepts a binary on a 16-character prefix of its digest. The full digest costs
     nothing: list and compare all 64, and keep reading old short entries only with a warning
     and an end date, since children hold some."*
  2. *"The floor workflow reads the signature trust list at a pin that may be 7 characters,
     where a tag of the same name wins. Resolve it as a commit and refuse an ambiguous one."*
- **The house frame:** `docs/method/00-APEX.md` (never a claim stronger than its evidence);
  ADR 0002 and `docs/method/SIGNING.md` for why the trust list is read at the child's pin.

## What the work is

The pointer names its delta as the paths `tools/leakscan.py`, `tools/test_leakscan.py`,
`.github/workflows/floor.yml` and `tools/test_templates.py`, over "the commits that fix
`350/020` numbers 1 and 2, up to and including the commit that lands this pointer". Resolved by
the brief-writer:

- **`6f7f893f`** — `checks: say what six checks compared or read less of than they claimed
  (350/020 items 1-5, 7)`. On the delta paths: the whole-digest comparison and its short-entry
  end date in `leakscan.py` with tests; the pin resolution in `floor.yml` with a test class
  (`TrustListPinResolutionTest`) that runs the step's real shell. The same commit also changes
  `tools/README.md` (the `.leakscanbinaries` format section), `tools/test_floor.py` (the dated
  constant `SHORT_DIGEST_UNTIL` named as not a check's warning period), `CHANGELOG.md`, the
  intent item, and five other tools (`pdlistscan`, `allowmarker`, `ccarchive`, the fleet
  skills) under items 3–5 and 7, which owe no pass of their own.
- **`75fb96a9`** — the commit that lands the pointer; board files only, so nothing in it is
  delta.
- **Inside the `leakscan.py` hunk, not named in the commit's subject:** a block refusing a bare
  `unknown` after a `set:Field` (`160/990` GF2) moves from `_line_reason` into `parse_scope`.
  GF2's design is not this pass's (its item records it as not warranting one); whether this
  hunk does only what it appears to, and leaves the file it lands in correct, is.

First confirm your tree holds the delta, then read it body-free:

```
for c in 6f7f893f 75fb96a9; do git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
python3 tools/coldsweep.py --root . --commit 6f7f893f --path tools/leakscan.py \
  --path tools/test_leakscan.py --path .github/workflows/floor.yml \
  --path tools/test_templates.py --path tools/test_floor.py --path tools/README.md
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). Always pass `--path`: `6f7f893f` also edits the intent item and the changelog. Read
the current `check_binary`, `BinaryEntry`, `load_binary_manifest`, `_digest_index`,
`_digest_twin` and the whole floor-workflow job around the step as well: the diff alone hides
how the new edges sit with the unchanged ones (the `actions/checkout` of atelier, its
`fetch-depth`, and the steps that consume `TRUST`).

**Later commits on the delta paths.** At HEAD `33f85916`, `git log --oneline 75fb96a9..HEAD --
<the four paths>` lists `392d1b23` (one docstring line in `leakscan.py`), `3e20988f` (an
`allowmarker` grace removed from `test_leakscan.py`), and `9e4b255d` and `aeac3493` (unrelated
classes in `test_templates.py`). Say in your scope line which later commits you met.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

1. A 64-character entry accepts a binary only when the file's SHA-256 equals it exactly.
2. An entry of 16 to 63 characters still accepts on a prefix strictly before `SHORT_DIGEST_UNTIL`
   (2027-03-15, UTC), with one non-blocking warning per accepting line that names the line, its
   length and the whole digest to write; on and after that date it accepts nothing, and the file
   blocks as `binary-changed` with a message that gives the whole digest.
3. A changed file under a short entry is reported as plainly changed, not as an expired short
   entry; a whole entry behaves the same before and after the date.
4. Every printed digest (findings, `--binary-entries`, the rename hint) is the whole 64; the
   rename hint still finds the old line for both a short and a whole entry.
5. The human report and `--json` (`binary_short_digests`, with `until`) both carry the warnings,
   the summary line counts them, zero included, and the warnings never change the exit code.
6. The repo's own scan exits 0 with the same findings before and after: nothing green is red
   today.
7. The cost of the whole digest is one report-only `secretscan` `low-variety-entropy` advisory
   per 64-character manifest line, exit 0; left for the principal to rule on.
8. The end date is the run's choice, not the principal's, and is labelled so on the constant,
   the README and the CHANGELOG.
9. The floor step lists the objects whose id starts with the pin, keeps the commits, requires
   exactly one, refuses (exit 1) when `refs/tags/<pin>`, `refs/heads/<pin>` or
   `refs/remotes/origin/<pin>` exists, and reads `allowed_signers` at the full commit id.
10. Every pin length that worked (7, 8, 12, 40) still works; a pin that predates signing, a pin
    that is not a commit in atelier, and no pin each warn and skip (exit 0) as before.
11. The ambiguous-prefix test is sound with a `git` shim that reports two commits, because two
    real commits cannot share seven characters by chance.
12. Probed against a clone of this repo, the old and new steps agree for 7, 12 and 40.

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it.

- **A1.** No path accepts bytes on less than the whole digest after the end date: every caller
  of `BinaryEntry.matches`, every use of `_digest_index` and `_digest_twin`, and every place a
  digest is compared, sliced or keyed, across the working-tree and `--staged` planes.
- **A2.** The date boundary is exact and in UTC: before, on and after 2027-03-15, at the edges
  of a UTC day that is a different calendar day in a local timezone, and that the tests drive
  the boundary through the same clock the tool reads rather than a parallel one.
- **A3.** The manifest grammar is unchanged except for what the delta says: the regex still
  takes 16–64 characters and case is folded before comparing; set lines under a file line follow
  the file line's digest (the warning's advice says "every set line under it"); a duplicate or
  conflicting digest across two lines behaves as before.
- **A4.** Resolving the pin as a commit closes the name-over-commit shape it was filed for, in
  the checkout CI actually makes (which refs and tags exist after `actions/checkout` with
  `fetch-depth: 0` and `ref: ${{ inputs.atelier-ref }}`), not only in the scratch atelier the
  tests build.
- **A5.** The three refused ref names are the right set: a name git would resolve ahead of the
  commit that the step does not check is a hole; a ref the step refuses that git would never
  prefer over a full 40-character id is a needless red on every child.
- **A6.** "Not a commit in atelier → warn and skip" is the same fail-open as before and no
  wider: which pins land there (an unknown id, a commit on a branch not fetched, a pin naming a
  tag object) and whether any of them should be an error.
- **A7.** The tests reach the step that runs in CI: the extraction of the `run: |` body, the
  `bash -e` shell, and the environment the test gives it match the runner, so a green test means
  the CI step behaves the same.
- **A8.** Every other reader of a child's pin or of `allowed_signers` (other workflows, tools
  that compute a child's trust list, docs that describe the pin) either resolves the same way or
  has no such shape: V3, one rule swept to every mirror site.

## Scope

The widest the work admits: intent, the two filed defects as a design, the end-date choice, the
code, the tests, the docs, and the real behaviour of both checks on real trees and a real CI
checkout. The lenses organise it; they do not bound it. Anything not named a non-goal is in
scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** items 3–7 of `350/020` (they owe no pass, per the item; touch one only where it
shares code with items 1 and 2); `160/990` GF2's design (only its relocation in this hunk is in
scope, above); whether `secretscan` should pass a digest at the start of a `.leakscanbinaries`
line (the principal's open question; judge only whether the delta states the cost honestly);
the end date itself (the principal may move it; judge whether the delta's handling of it is
exact and its label honest). `tools/README.md` and `tools/test_floor.py` are not in the
pointer's path list: they are in this pass, as mirror sites (V3) and as the dated-constant
register; say in your scope line whether leaving them off the pointer hid anything.

## The four lenses

1. **Approach & assumptions.** Is a dated grace on short entries the right way to honour
   *Compare in full* while children still hold short lines, and does the grace's output carry
   the residual where the person deciding reads it? Is resolving the pin by `rev-parse
   --disambiguate` and refusing same-named refs the right fix for "a tag of the same name wins",
   or would reading at a full id alone have done, with less to go wrong? Are the two filed
   defects the whole of the problem in these two checks?
2. **Correctness & quality.** Work claims 1–12 against the code and the tests. Re-drive the
   manifest edges with real binaries and manifests in a throwaway tree under your scratchpad, on
   both planes, before and on the end date (inject the date the way the tool reads it). Re-drive
   the floor step's shell, extracted as the test extracts it, against a scratch atelier and
   against a fresh local clone of this repo with tags and remote branches as `actions/checkout`
   would leave them. Check that the relocated GF2 block sits where its variables exist and that
   the parent of `6f7f893f` and `6f7f893f` itself both import (state what you find either way).
3. **Completeness / harvest.** What the two filed items asked for against what landed; whether
   any other comparison in `leakscan` or a sibling scanner still keys or compares on a cut
   digest; V3 mirror sites for the manifest format and for the pin (start from `git grep -n -E
   "leakscanbinaries|SHORT_DIGEST|allowed_signers|atelier@" -- . ':!docs/sessions'
   ':!docs/reviews' ':!docs/roadmap'` and widen it); whether children need a tool or a message
   to relist short entries before the date, and whether the delta provides one.
4. **Security & privacy**, mandatory. Design altitude: both checks are integrity controls; the
   trust-list step is a supply-chain trust root (OWASP Top 10 A08:2021, *Software and Data
   Integrity Failures*; check the catalogue, do not recall it). Judge who can create a ref or a
   colliding prefix in atelier, what each refusal and each skip hands an attacker or a mistake,
   and whether a skip is loud enough to be read. Code altitude: the shell step interpolates
   `$PIN` from a child's `CLAUDE.md` into `git` arguments and into `::error::`/`::warning::`
   workflow commands; check quoting, word splitting under `set --`, and workflow-command
   injection from a crafted `CLAUDE.md`. Run `/security-review` over the delta's `.py` and
   `.yml` changes if the harness has it, as the floor under the lens and never its discharge.
   Privacy of the text: the tests carry invented `.invalid` identities with allow markers;
   confirm nothing names a person, host or repo beyond `docs/PERSONAL-DATA.md`'s closed list.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The delta's recorded proofs are its tests, the selftest, the before-and-
after scan of this repo, the `secretscan` advisory cost (claim 7) and the old-versus-new probe
(claim 12). The brief-writer ran each line below once, on 2026-12-20 UTC, at HEAD `33f85916`,
from the worktree root, with Python 3.14.6 on `PATH`; its results are in the held sibling. Read
exit codes explicitly. Check `uptime` first; run one heavy process at a time.

```
for c in 6f7f893f 75fb96a9; do git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
(cd tools && nice -n 10 python3 -m unittest test_leakscan; echo "exit=$?")
(cd tools && nice -n 10 python3 -m unittest test_templates.TrustListPinResolutionTest; echo "exit=$?")
(cd tools && nice -n 10 python3 -m unittest test_floor.FourthRenderStateTest; echo "exit=$?")
nice -n 10 python3 tools/leakscan.py --selftest; echo "exit=$?"
nice -n 10 python3 tools/checklist.py --root . \
  --brief docs/reviews/2026-12-20-1420-leakscan-whole-digest-and-trust-pin-as-commit-cold.md \
  --commit 6f7f893f --commit 75fb96a9; echo "exit=$?"
```

The last line is the reviewer's checklist: work through what it prints.

Not run by the brief-writer, owed by the reviewer: claim 6 (`python3 tools/leakscan.py --root .
.` at HEAD and with `6f7f893f^`'s `leakscan.py` in a scratch copy, diffing findings and exit
codes); claim 7 (a throwaway tree holding one binary and a 64-character manifest line, through
`python3 tools/secretscan.py --root <tree> <tree>`); claim 12 (the old and new step shells,
extracted from `6f7f893f^` and `6f7f893f`, against a fresh clone of this repo at pin lengths 7,
12 and 40). You may extend claims 6 and 2 read-only to other local repositories you can open
that hold a `.leakscanbinaries`; report them by count only, never by name or path.

## House rules for this run

- **Live systems:** read-only. No live write is needed: CI behaviour is re-driven locally from
  the workflow text, not by pushing. Any check that would need a push, a tag or a workflow run
  on GitHub is marked NOT RUN, with why. No write to GitHub, no write to any child.
- **Never print a secret** or any personal data. Probes (trees, clones, shims) live under your
  scratchpad, deleted when you finish; nothing read from a child is quoted, only counted.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file.
  Other sessions may be live on this machine: touch nothing outside your worktree and
  scratchpad. Never create a tag or branch in this repo's real checkout to test the refusal:
  use a scratch clone.
- One heavy process at a time, foreground, with a long timeout. Never run an installed tool by
  bare name from `PATH`: use `python3 tools/<x>.py` from your worktree.
- This pass is pending while you run it: anything you write to the session log, the pointer or
  a commit subject before phase 2 names the sibling by file only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo
  is PUBLIC: quote no secret, email address, private repo name or path, and name no child.
- Rule 3 (doctrine by function: both checks are floor machinery every child runs): the findings
  are the principal's to decide; nothing is applied by the pass.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order; the log is
on rule 2's barred list.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's phase-1 findings are committed -->

Rule 2 bars until phase 2: `docs/sessions/`, `docs/roadmap/990-done-before-the-split/`, every
prior verdict in `docs/reviews/`, every delta commit's message body, every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title (this pass's pointer and `160/990`
included), `CHANGELOG.md`'s entries for this delta, and the intent item beyond its items 1–7,
since its later notes carry the builder's account (what was applied, how it was tested, the
cost it found, and the bar answers):

- `docs/roadmap/350-verification-must-be-exact-not-probable-mike-comm/020-fix-the-checks-that-compare-less-than-they-claim.md`

The parts of that item this brief needs (items 1 and 2 as filed) are quoted above. The `350`
group README and `350/010` were written before the build and are not barred. The held sibling,
`atelier--2026-12-20-1420-leakscan-whole-digest-and-trust-pin-as-commit-cold.deferred.md`, is
kept outside the tree and released to you once your findings are committed. The delta's own
text, including the code comments, the README section and the test docstrings, is the delta,
and reading it is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/350-verification-must-be-exact-not-probable-mike-comm/020-fix-the-checks-that-compare-less-than-they-claim.md \
  --also-exclude CHANGELOG.md \
  "SHORT_DIGEST|FULL_DIGEST_HEX|binary-short-digest|disambiguate|allowed_signers"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the delta is in your tree (`merge-base`, above), pin your HEAD, run the re-run lines.
2. Phase 1: name your load-bearing assumptions, work the four lenses and V1–V7, run the owed
   re-runs (claims 6, 7, 12), and write your findings, numbered `WD1`…, each with its evidence
   and a counselled fix, below a divider in this file. Commit them. That commit is the point
   after which deferred material may be read.
3. Phase 2: open the barred items, then the released sibling. Reconcile: say for each seeded
   question whether your findings already answer it, and add any finding the reconcile surfaces
   as formed at reconcile. Fold the sibling below the verdict, verbatim.
4. Close with **Sound**, **Sound with findings** or **Not ready to use** (`REVIEW.md`
   § *The lifecycle* step 3). Record your method beside the findings: what you examined, in
   what order, for which check, each with its exact command or file and line and its result,
   and what you left out and why. The findings are the principal's to decide, after the
   plain-language account the apex requires.
