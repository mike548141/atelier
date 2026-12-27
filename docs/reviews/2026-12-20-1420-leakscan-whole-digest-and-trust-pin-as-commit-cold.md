# Cold pass — `leakscan` compares a binary's whole digest, and the floor workflow reads the trust list at a pin resolved as a commit (`350/020` items 1 and 2) (`160/2150`)

**Status: REVIEWED 2026-12-27 UTC — final verdict: Sound with findings (0 MAJOR, 2 MODERATE,
10 MINOR, 1 NOTE; WD1 to WD13). Act 1 (findings) and act 2 (reconcile, final verdict) are below
the divider. The findings are the principal's to decide (rule 3); nothing has been applied.
The held sibling and the reviewer's log are folded below the verdict by the orchestrator; act 1
committed as `e0082429`.**
Queued 2026-12-20 UTC; run on the Fable tier on 2026-12-27 UTC, on the principal's approval as
the orchestrator states it (provenance below the divider).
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
kept outside the tree and released to you once your findings are committed. (Pass run: it is
now folded verbatim below the verdict, under *Deferred sibling, folded below the verdict*.) The
delta's own text, including the code comments, the README section and the test docstrings, is the delta,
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

---

# Verdict — act 1 (phase 1), written 2026-12-27 UTC

**Provisional verdict: Sound with findings.** 0 MAJOR · 2 MODERATE · 9 MINOR · 1 NOTE, prefix
`WD` (confirmed free: `git grep -c -E '\bWD[0-9]+\b' -- docs/reviews docs/roadmap
docs/sessions CHANGELOG.md` returned no file and no hit, counts only). Provisional because
phase 2 (the barred reading and the held sibling) has not been done.

**In plain words.** Both fixes do what they were filed to do on their main path.
A file line in `.leakscanbinaries` now accepts a binary only on all 64 characters, an old short
line still works with a warning until 2027-03-15 (UTC) and stops on that day, and the boundary
is exact. The floor step now reads the trust list at a full commit id, so a tag named like a
short pin can no longer swap the list, and a pin that really is ambiguous now fails the build
where it used to switch signature checking off. What the work left:

- The lines that keep a metadata set (`<digest>:<set>  <path>`) are still matched on a prefix,
  with no warning and no end date (WD1). The sweep written before the build named that line of
  code.
- The local child repositories hold 535 short file lines and 331 short set lines. The warning
  lists 20 per run, `--binary-entries` prints none of them before the date, and five
  repositories that pass on 2026-12-27 would fail on 2027-03-15 (WD2).
- The rule "resolve the pin as a commit" was applied to the workflow only. `signfleet`, the
  tool that answers "would signing pass if it blocked", still reads the list by name (WD5).
- Smaller points on the tests, the wording at expiry, the step's reading of the pin and its
  skips, and the README's examples (WD3, WD4, WD6 to WD12).

## Provenance (rule 4, V7)

- **Reviewer.** A fresh-context agent started for this pass alone. The model it finds itself
  running as: Fable 5.2, exact id `claude-fable-5-2`. Review tier Fable, the newest version,
  checked at selection by the orchestrator (its statement, in the spawn prompt below).
- **How it was started.** By the per-pass orchestrator, headless Opus 5.5 session `8e113ca2`,
  which drain session `6c31d9bd-5900-4cce-9a86-bbf09fc0defb` started for this pass. The
  reviewer runs as an agent inside session `8e113ca2`: it has its own context, and shares that
  session's id in its environment and that session's scratchpad directory. The orchestrator is
  off-tier, holds the context partition and commits the records. It forms no finding and writes
  no severity; everything it told the reviewer is quoted below so that can be checked.
- **Barred set, and the choice.** The brief bars the brief-writer `88170952`, queue run
  `4817868d` (with its worker and everything it started or instructed) and the session that
  started the brief-writer, `5ec7b52c`. By the orchestrator's statement the reviewer was not
  started or instructed by any of them, and neither the orchestrator nor the drain session is
  in that set or wrote the brief or the delta. The reviewer cannot verify session lineage
  itself and reports it as told.
- **Approval.** By the orchestrator's statement: the principal approved this pass on Monday
  2026-12-28 at about 00:10 NZDT (2026-12-27 11:10 UTC), by typing the review run command with
  no further words.
- **Contact.** None from any author session, the brief-writer or anyone else. The only
  messages received by the time of writing are the spawn prompt and automated tool
  notifications.
- **Review worktree.** `<WORKTREE>`, HEAD pinned at `021a6f6c`. Written to: this file and the
  review log only. `git status --short` was empty before this text was added.
- **Exposure, disclosed.**
  - The harness loaded the repo's `CLAUDE.md` and user-level instruction files holding private
    context. None of that context is carried here.
  - The session log was skipped. `docs/sessions/`, `docs/roadmap/990-…`, every prior verdict,
    every item under `docs/roadmap/160-…`, `CHANGELOG.md`, the intent item `350/020` and every
    commit message body stayed unopened. No sweep used `--include-barred`.
  - Read at the brief's direction: the `350` group README and `350/010`. The dated note in
    `350/010` is the authoring queue run's own account of its sweep, written before the build.
    It is author-side text. It shaped one check: it names `leakscan.py:1406` as "the same
    test", and that line is `_same_digest` (WD1).
  - Commit subjects were seen in `git log` output (subjects only, never bodies).
  - Two files not the reviewer's sat in the shared scratchpad directory at start
    (`commit1.log`, `land1.log`). They were not opened. The held sibling was not looked for.
- **What the orchestrator told the reviewer.** The spawn prompt follows, whole. Each absolute
  path is replaced by a named placeholder (`<WORKTREE>`, `<REVIEW_LOG>`), and line breaks are
  added to hold this file's width; no word is changed. The act-2 release message and any
  resume message are added in act 2.

```
You are the cold reviewer for one rule-4 review pass in the `atelier` repo (PUBLIC,
`mike548141/atelier`).

WHO YOU ARE
- Item: `atelier:160/2150` — "leakscan compares a binary's whole digest, and the floor workflow
  reads the trust list at a pin resolved as a commit (350/020 items 1 and 2)".
- Worktree (your review worktree): `<WORKTREE>`. Use absolute paths and `git -C "<path>"`
  everywhere; never `cd` in a way that carries. Double-quote every path you put in a shell
  command (a path may hold a space). Where the brief's re-run lines use `(cd tools && ...)`, run
  them as a subshell exactly so, with the absolute path quoted.
- Brief:
  `<WORKTREE>/docs/reviews/2026-12-20-1420-leakscan-whole-digest-and-trust-pin-as-commit-cold.md`.
  Read the brief in full first and follow it, with `docs/method/REVIEW.md` for the verdict shape
  (lifecycle, rules 1–4, standing checklist V1–V7).

START-UP READING
- Skip the repo's session-log step (`docs/sessions/`), whatever the repo's CLAUDE.md read order
  says: the session log is on the barred list (REVIEW.md rule 2), and both this prompt and the
  brief say so. Honour every other item of the brief's "Deferred reading" bar until act 2 is
  released.

PROVENANCE (put this in the verdict's provenance)
- Review tier: Fable (the newest version), checked at selection.
- You were spawned by the per-pass orchestrator, headless Opus 5.5 session 8e113ca2, which drain
  session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb started for this pass. The orchestrator holds the
  context partition, commits the records, forms no finding and writes no severity.
- Barred-set choice: the brief bars the brief-writer 88170952, queue run 4817868d (with its
  worker and everything it started or instructed), and the session that started the
  brief-writer, 5ec7b52c. You were not started or instructed by any of them; neither the
  orchestrator nor drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb is in that set, and
  neither wrote the brief or the delta.
- The principal approved this pass on Mon 2026-12-28 at about 00:10 NZDT, by typing the review
  run command with no further words, his standing form for ordering the weekly drain.
- Put in the verdict's provenance what the orchestrator told you: this spawn prompt, the
  barred-set choice above, the act-2 release message and any resume message, verbatim (REVIEW.md
  rule 4), so a reader can check that the orchestrator formed no finding. This repo is public:
  quote those messages with each absolute path replaced by a named placeholder — `<WORKTREE>`
  for the worktree path, `<REVIEW_LOG>` for the review log path, `<HELD_COPY>` for the held
  sibling's path, `<SCRATCHPAD>` for any scratchpad path — and say in the verdict that this was
  done.

THE MODEL YOU RUN AS
- State in the verdict's provenance the model you find yourself running as (exact id if you can
  see it). If it is not Fable, stop at once, review nothing, and say so in your reply to the
  orchestrator.

THE PARTITION
- The brief's held-back sibling was removed from the tree on purpose. Never look for it in git
  history, other checkouts, scratchpads or temp directories. It is released to you by a message
  after act 1 is committed.

THE REVIEW LOG
- A review earns trust only if its method can be checked. Keep a running log at `<REVIEW_LOG>`
  (one path per pass, outside the repo, so it survives a reboot; create the directory if
  needed). Record each check and its result with the exact command or file and line; each
  candidate finding with its evidence and the criterion that decides it; each point checked and
  not raised. Enough for a third party to re-run the method and reach the same verdict. No
  secrets or live captures in it. Keep the wording to checks and evidence. No file should be at
  that path when you start; if one is, stop and tell the orchestrator without reading it.
- Private while running: until act 2 is saved, no other session reads, edits or comments on the
  log or steers the review, except on the principal's order or to stop harm. At the fold the
  orchestrator appends it verbatim to the review and deletes the file. If you are ever revived,
  read your own log first.

WHAT YOU MAY WRITE
- The review log, and otherwise only the brief file: act 1 below a `---` divider, an updated
  Status line, the file's own column width (≤ 100 columns), absolute ISO 8601 dates from `date
  -u`, NZ English. Probes (throwaway trees, clones, shims) go in your own scratchpad directory
  and are deleted when you finish.

LIVE SYSTEMS
- Read-only reads only, as the review needs them. A verb of unsure effect counts as a write. No
  live write of any kind (no push, tag, branch in the real checkout, workflow run, write to
  GitHub or to any child): a check that needs one is NOT RUN, with the reason. Allowlist fields
  before printing anything from a provider read, because such reads can carry credentials, and
  leave no captures in scratch.

LOAD
- Several passes run at once on this machine. Run any test suite under `nice -n 10`, one suite
  at a time, single process (no parallel runners), foreground with a long timeout. Prefer the
  targeted tests a finding needs over the whole suite. Check `uptime` first.

THE WHOLE REVIEW
- Every part the brief and REVIEW.md ask for is done in full, in both acts: each file read whole
  where the brief says to read it, each re-run line run, each owed re-run (claims 6, 7, 12)
  done, all four lenses and V1–V7 worked. No part is skipped, sampled or cut short to finish
  sooner. A part that truly cannot be done is named NOT DONE, with the reason, beside the
  verdict, never left for a reader to infer.

WHAT YOU MUST NOT DO
- Commit or push (the orchestrator commits); open GUI apps; print a secret; write to a live
  system.

PUBLIC REPO
- Refer to orchestrators by session id only. Never write a private repo's name or path, a
  child's name, a home path, or any estate fact. Quote no email address beyond what the repo
  already holds under `docs/PERSONAL-DATA.md`.

HOW TO FINISH
- Act 1: write your findings (prefix `WD`, numbered, each with evidence and a counselled fix),
  method, scope line and provisional verdict below a `---` divider in the brief file, update its
  Status line, then reply with the verdict, the tally, the brief path, and the words "ACT 1
  SAVED". Then wait: the orchestrator commits act 1 and sends you the release message.
- Act 2 (only after the release message): open the barred items and the released sibling,
  reconcile as the brief's Process step 3 says (but do NOT fold the sibling yourself — the
  orchestrator folds it below the verdict), write the reconcile and the final verdict (Sound /
  Sound with findings / Not ready to use) in the brief file, and reply ending "ACT 2 SAVED".
```

## Scope

**Scope line.** The delta is `6f7f893f` on `tools/leakscan.py`, `tools/test_leakscan.py`,
`.github/workflows/floor.yml` and `tools/test_templates.py`, with `tools/README.md` and
`tools/test_floor.py` as mirror sites, read body-free with `coldsweep --commit`; `75fb96a9`
lands the pointer and holds no delta. Reviewed as it stands at HEAD `021a6f6c`. Later commits
met on the four paths (`git log 75fb96a9..HEAD`, subjects only): `2e8a0b96`, `15a168f6`,
`63cf145e`, `80de5e3d`, `61521073`, `7daae2ae`, `89954b34`, `f5455412`, `aeac3493`, `9e4b255d`,
`3e20988f`, `392d1b23`. None changes the digest comparison, the date, the warning or the
workflow step (`floor.yml` is byte-identical at `6f7f893f` and HEAD; the two delta test classes
are untouched). Also read, because the delta's parent is part of what the brief asks: the
parent commit `2a07900f` on the same two leakscan files, body-free.

**Whether leaving `tools/README.md` and `tools/test_floor.py` off the pointer hid anything.**
Yes, a little. The README's format section is where the delta's widest claim sits ("the whole
digest is listed and compared") and where its examples still show the short form (WD10); the
`test_floor.py` entry is what keeps the end date off the floor board (WD2). Both were read
because the brief put them in scope. The pointer's list alone would not have led a reader to
either.

**Non-goals honoured.** Items 3 to 7 of `350/020`; the design of `160/990` GF2 (only its move
was checked); whether `secretscan` should pass a digest on a manifest line (a count is given
under claim 7 for the principal's ruling, and no view); the end date itself (its handling and
its label were judged, and its reach counted). None of the non-goals fences off a risk the
work carries.

## Method

What was done, in order. Each command, file and line, and each result, is in the review log,
which is appended below this verdict at the fold; probe ids (S1, P2, R3 and so on) are the
log's.

1. Start-up: confirmed no review log existed; `uptime`; pinned HEAD; `git merge-base
   --is-ancestor` for `6f7f893f` and `75fb96a9`, both exit 0. Read the brief and
   `docs/method/REVIEW.md` whole.
2. Read the delta body-free, whole (771 lines of diff), then the current `check_binary`,
   `BinaryEntry`, `load_binary_manifest`, `_same_digest`, `_digest_index`, `_digest_twin`,
   `binary_entries`, both planes of `_main`, and the whole of `floor.yml`.
3. Ran the brief's re-run lines, one at a time under `nice -n 10`: `test_leakscan` (508 tests,
   OK, exit 0), `test_templates.TrustListPinResolutionTest` (11, OK, 0),
   `test_floor.FourthRenderStateTest` (15, OK, 0), `leakscan.py --selftest` ("selftest OK", 0),
   `checklist.py` (exit 0; its list is worked through below).
4. Swept with `coldsweep` (the brief's pattern and one more for pin readers), never
   `--include-barred`. Read the `350` group README, `350/010` and `PRINCIPLES.md` § *Compare in
   full*.
5. Import check of the parent and the delta (`ast.parse` on `git cat-file -p` output).
6. Owed re-runs: claim 6 (the repo's own scan with the tools trees of `2a07900f^`, `2a07900f`,
   `6f7f893f` and HEAD); claim 7 (a throwaway tree through `secretscan`, by digest length);
   claim 12 (old and new step shells, extracted as the test extracts them, on a clone shaped as
   `actions/checkout` leaves it, at 7, 12 and 40 characters of three commits).
7. leakscan probes S1 to S17 and C3 on scratch git repositories with real binaries, on both
   planes, with the system clock faked underneath `_utc_today()` so that the tool's own clock
   read runs (the delta's tests patch `_utc_today` itself), at 23:59:59 and 00:00:00 UTC and in
   two timezones whose local date differs from the UTC date.
8. Floor-step probes: `actions/checkout` v5's source and GitHub's shell table read (not
   recalled); P1 to P7 on a scratch atelier holding two real commits that share seven
   characters (found by a birthday search in 0.51 s) and a commit and blob that share seven; R1
   to R12 with refs named like the pin in six namespaces; U1 to U3 on the pin reader; E1 and E2
   with git failing.
9. Fleet reach, read-only and by count only: the old and new step against the pin of each of
   25 local sibling repositories; HEAD's leakscan over the 10 that hold a manifest, the day
   before and on the end date.
10. Mutation checks in scratch: seven mutations of the step against
    `TrustListPinResolutionTest`, five of `leakscan.py` against its `Binary` test classes.
11. Differential load of 20 odd manifests, old tool against new.

**Left out, or NOT RUN, and why.**

- **NOT RUN: the step on a GitHub runner.** It needs a push or a workflow run, which is a live
  write. The step's text was run locally under `bash -e` with a clean environment; local bash
  3.2 and git 2.50.1 stand in for the runner's. What the runner's checkout holds was taken from
  the action's source.
- **Not fetched from GitHub.** The CI-shaped clone was built from the local repository's
  remote-tracking refs and tags (tip `67adedb3`), which stand in for the remote.
- **NOT RUN: `/security-review`.** It reads the session's pending diff. The delta landed on
  2026-12-15 and the worktree was clean, so there was nothing to aim it at; after this text is
  written the only pending change is this brief. Discharged with those grounds. The
  code-altitude pass was done by hand.
- **Not built:** a commit and a tree sharing a prefix (a commit and a blob were).
- **Child repositories** were counted, never named, quoted or written to. Their whole working
  trees were scanned, which is wider than their own floor configuration, so only the
  manifest-related counts are used.
- **Barred until act 2:** the intent item beyond its quoted items, `CHANGELOG.md`, commit
  message bodies, the pointer, `160/990`, prior verdicts. Claim 8's CHANGELOG half and the
  account of WD11 wait on them.

## The reviewer's own load-bearing assumptions

The brief's A1 to A8 were read with the brief. These eight are the reviewer's, named from the
delta read and before any probe; each became a check.

- **R-1.** Every line of the manifest that carries a digest is compared whole. *False for set
  lines: WD1.*
- **R-2.** The warning reaches whoever must relist, and relisting is workable at the size the
  children hold. *Not at that size: WD2.*
- **R-3.** The delta's parent is a working "before". *It does not parse: WD11.*
- **R-4.** The three refusals are what close the filed hole. *They are not; the read at the
  full id is: WD7.*
- **R-5.** The tests would red if the fix were undone. *Not for three of its parts: WD6.*
- **R-6.** The pin the step reads is the pin every other tool reads. *Not always: WD8.*
- **R-7.** A skip is always about the pin. *A git failure skips too: WD9.*
- **R-8.** A short stamp is a sound identity once it is resolved with care. *It stays a short
  name: WD12.*

## The delta's claims, worked

1. **Holds.** A 64-character line accepts only on equality (S1; S2, last character altered,
   blocks; mutation L1 reds a test).
2. **Holds for file lines.** 16 and 63 characters accept at 2027-03-14T23:59:59Z with one
   warning each that names the line, its length and the whole digest, and block at
   2027-03-15T00:00:00Z as `binary-changed` with the whole digest (S3, S4, S7; both planes,
   S16; L2 and L4 red a test). A short **set** line is outside the claim and outside the
   mechanism (WD1).
3. **Holds.** A changed file under a short line reads "listed …, now …" before and after the
   date (C3); a whole line behaves the same on and after the date (S1).
4. **Holds for what is printed.** Findings, `--binary-entries` and the hint print 64 characters
   (S2, S10, S12, S17), and the hint finds the old line for a short and a whole entry. The
   hint's words claim more than a prefix shows (WD4).
5. **Holds.** Human report, `--json` (`binary_short_digests` with `until`) and the summary
   carry the warnings, zero included, and the exit code does not move (S3, S4, S10).
6. **Holds, against the last version that runs.** With `2a07900f^`'s tools, `6f7f893f`'s and
   HEAD's, the repo's own scan gives exit 0, 0 blocking, the same 3 advisories, 2 binaries by
   manifest. It cannot be run against `6f7f893f^` as the brief words it: that commit's
   `leakscan.py` is a `SyntaxError` (WD11). And atelier held no manifest at `6f7f893f`, so its
   own scan never met a short line; the claim is true and says little.
7. **Holds.** One `low-variety-entropy` advisory per manifest line of 32 or more hex
   characters, exit 0 (0 at 16, 24, 31; 1 at 32 to 64). For the principal's open question, a
   count and no view: the local children hold 166 whole lines on 2026-12-27 (84 file, 82 set)
   and would hold 1032 with every line whole.
8. **Holds on the constant and the README** (`leakscan.py:1355–1357`, `README.md:447`: "a
   run's choice … not the principal's"). The CHANGELOG is barred until act 2.
9. **Holds** (P1 to P7, R1 to R3, R8).
10. **Holds.** 7, 8, 12 and 40 characters work (three real commits at 7, 12, 40; 25 of 25
    sibling pins at 7 and 8, same list old and new). The three skips still warn and exit 0. So
    does any git failure (WD9), and a pin that is a tag object's id now skips where it used to
    verify (R9).
11. **The test is sound; its stated reason is not so.** The shim does exercise the refusal
    (mutation M4 reds it). But two real commits sharing seven characters took 0.51 s to make,
    and the real pair gives the same refusal with no shim (P2). See WD6.
12. **Holds.** Old and new agree at 7, 12 and 40 characters of the tip, the first commit that
    holds the list, and its parent: nine of nine, same exit, output and list.

## The brief's assumptions, attacked

- **A1.** Holds for file lines on both planes. Does not hold for set lines (WD1). The rename
  hint keys on a prefix with no date (WD4, a hint and never an acceptance).
- **A2.** Holds. Exact at the second, UTC whatever the local zone (S3 to S6). The tests drive
  the boundary through `_utc_today`, the function the tool calls; the probes drove the clock
  beneath it.
- **A3.** The grammar holds: 20 odd manifests load or fail the same way old and new, bar GF2
  and one message. Case is folded before comparing. "Set lines follow the file line's digest"
  holds only by prefix (WD1).
- **A4.** Holds. In CI the atelier checkout holds each tag as `refs/tags/<t>` and each branch
  as `refs/remotes/origin/<b>`, with one local branch. A tag named like the pin was the live
  shape; it is closed (R1, R8).
- **A5.** Not the right set, in both directions the brief names, though no hole results. No
  refusal is needed once the read is at the full id (R4, R5: shadows the step does not test
  for, and it still reads the right list). And the step reds on refs git never preferred (R3,
  R7, R12). WD7.
- **A6.** The same fail-open, slightly wider: a tag object's id (R9), and every git failure
  (E1, E2). WD9.
- **A7.** Holds for what the tests run: the step's own text, under `bash -e`. They do not pin
  the commit filter, the remote-branch refusal or the read at the full id (WD6).
- **A8.** Does not hold. `signfleet`, `stampscan` and `pins` read at the pin by name (WD5), and
  the workflow reads the pin with a different pattern from `pins.read_pin` (WD8).

## Findings

Severity, as used here: **MAJOR**, the work cannot be relied on for what it claims until this
is fixed; **MODERATE**, the main path is right and a named part of the commitment is unmet, or
will cost the fleet on a known date; **MINOR**, real, small and bounded; **NOTE**, for the
record. Class is `REVIEW.md`'s: an **issue** is shown happening by a command here, a **risk**
is not. The findings are the principal's to decide (rule 3); nothing was applied.

### WD1 — MODERATE · issue (shown; the silent kind) · integrity control

**Set lines are still matched on a prefix, in both directions, with no warning and no end
date.** `_same_digest` (`tools/leakscan.py:1474–1475`, `a.startswith(b) or b.startswith(a)`) is
unchanged by the delta. It is the only test between a set line's digest and anything, and it
compares against the file line's digest, never the bytes.

Evidence:
- S4, S7, S10: on and after the end date, a whole file line with a 16 or 20 character set line
  loads, keeps the set and passes; the summary says "0 manifest line(s) with a short digest
  warned" and `--json` lists no warning.
- S3: before the date the file lines warn; a short set line under a whole file line does not.
- S9: under a short file line, a 64-character set line whose last 48 characters are wrong (so
  it is not this file's digest) loads and keeps the set.
- Mutation L3: turning `_same_digest` into equality reds none of the 143 `Binary` tests. No
  test holds the behaviour either way.
- The pre-build sweep named the site: `350/010` lists `leakscan.py:1362` "(… same test at
  `:1406` …)", and `6f7f893f^:tools/leakscan.py:1406` is `_same_digest`.
- Reach: 331 short set lines in four local repositories on 2026-12-27.

Why it matters. A set line's digest is what makes a kept metadata set (a camera model, a GPS
field, a comment) lapse when the file is replaced and re-listed: the old set line must fail to
match the new file line, so a person re-affirms each kept field against the new bytes. On a
prefix that test is 64 bits wide, which is the width item 1 was filed to remove and the
argument the principal ruled out. Item 1 as filed asks to "compare all 64, and keep reading old
short entries only with a warning and an end date"; a short set line has neither, and a child
that relists only its file lines keeps its short set lines read for good, in silence. The
code comment (`leakscan.py:1208`) and the README (`tools/README.md:485`) say the digest is
"listed and compared in full", which is stronger than the code (V1).

What was not shown: a wrong set kept in practice. That needs two files sharing 16 hex
characters of SHA-256, which the reviewer cannot make.

Counselled fix. Give a set line the file line's treatment: equal to the file line's whole
digest; a short set line read until the same date with the same warning (line, length, the
digest to write), then refused. Before the date a short file line with a whole set line must
still load, since `--binary-entries` prints that shape. Add tests in both directions and one
at the date. Say in the README that the rule covers set lines.
*Recurrence prevention:* one helper that compares two digests, used by file and set lines
alike, and a test that fails on any `startswith` over a digest outside the dated-grace helper.

### WD2 — MODERATE · risk (dated; loud on the day) · the grace does not fit what children hold

**The warning lists 20 lines a run, no command prints the replacement lines before the date,
nothing counts the warning fleet-wide, and the date is no one's ruling.**

Evidence:
- Reach, by count only: 6 of 10 local repositories with a manifest hold short lines: 535 short
  file lines (314, 99, 60, 43, 12, 7) and 331 short set lines.
- Run with HEAD's leakscan at 2027-03-15T00:00:00Z: 535 `binary-changed` and 549
  `binary-metadata` findings; the five of those six that scan clean on 2026-12-27 block.
- S15: `render_short_digests` lists `PROVENANCE_LIST_CAP` = 20 lines (`leakscan.py:3815`) and
  counts the rest. Four of the six repositories exceed 20, so 436 of the 535 lines do not get
  their whole digest in one run's human report (`--json` has them all). The 20 come in walk
  order (line 1, 10, 11 …), not line order.
- S11: before the date `--binary-entries` prints nothing for a short line and says "0 entries
  to review" (`leakscan.py:3606`, `if accepted and not missing: continue`).
- The floor board carries no mark: `tools/test_floor.py:2430` registers `SHORT_DIGEST_UNTIL`
  as "not in a warning period", so the dated-warning column (`⏳ warns until …`) does not
  show it. In CI the warning sits inside leakscan's collapsed group in a passing job. No tool
  reads `binary_short_digests`.
- The constant and README label the date as the run's choice, correctly. Nothing puts it to
  the principal. The earlier one-form date in the same file (`TYPE_LEVEL_UNTIL`) was moved by
  him when asked with its reach in front of him, and that day no child held such a line.

Why it matters. This is the cost edge the brief names: a refusal that reds children on a day
nobody chose. It is loud when it comes, so it is not a hole; it is a known date with a known
size and no workable path to it. And a person who follows the 20-line list fixes file lines
first, which is how WD1's short set lines get left behind.

Counselled fix. (a) Have `--binary-entries` (or a named flag) print the whole-digest
replacement for every short file and set line, uncapped, reasons and who/when kept. (b) Show
the count where it is read: the floor board's dated column, or the fleet sweep. (c) Put the
date and these counts to the principal. (d) Sort the list by line.

### WD3 — MINOR · issue (shown) · two messages misstate the expiry

- S12: on the date, `--binary-entries` notes "a.bin: changed since listed — replaces line 1
  and the set lines under it" for a file that has not changed (`leakscan.py:3617`). It does
  not use `short_digest_ended`.
- S13: on the date, a file whose set line is in place also gets `binary-metadata → … no line
  keeps it`. Across the six repositories that is 549 findings saying no line keeps a set that
  a line does keep.

Only the `binary-changed` line tells the truth about what happened. Counselled fix: carry the
expiry wording into both places (the note: "the line's short digest stopped being accepted";
the metadata finding: suppressed, or worded as following from the expired file line).

### WD4 — MINOR · issue (function level) · the rename hint says "same bytes" on a prefix

`_digest_twin` (`leakscan.py:3235–3243`) returns a listed path when the unlisted file's digest
starts with a short listed one, with no date test, and the finding then reads "same bytes as
the entry for <path>" (`leakscan.py:3206`). S14: for a digest sharing only the 16 listed
characters it returns the path. It is a hint on a blocking finding and never an acceptance,
so nothing passes on it; the words still claim more than was compared (V1; *Compare in full*:
a cheaper check "names what it compared"). Counselled fix: for a short twin say "shares the N
characters listed for <path>", or stop offering short twins from the end date.

### WD5 — MINOR · issue (shown) · security: trust root · the rule was not swept to its mirrors

**"The pin is resolved as a commit, never as a name" now holds in the workflow and nowhere
else that reads at a pin** (V3).

- `tools/signfleet.py:165` still runs `git show {pin}:allowed_signers`. Probe: with a tag, or
  a local branch, named like the pin and pointing at a commit with another list, `trust_at_pin`
  writes the other list. A local checkout has local branches and tags, so this shape is nearer
  there than it was in CI. With the real ambiguous prefix it returns False, which `evaluate`
  reports as "predates allowed_signers — its CI warns and passes" (`signfleet.py:204`); CI now
  fails there (P2). Its docstring (`signfleet.py:20`) and `docs/method/SIGNING.md:286` say each
  child is "resolved the way that child's own CI resolves it", which is no longer so.
  `signfleet` is what answers "would the flip to blocking pass".
- `tools/stampscan.py:1081` and `:1107` (`{pin}^{commit}`, `show {pin}:<source>`) and
  `tools/pins.py:751` (`{pin}..{head}`) read at the pin by name. A ref named like the pin
  would compare a child's floor text, or count its distance, against another commit.
- Two texts still name the old command: `floor.yml:97` ("so `git show <pin>:allowed_signers`
  resolves any pin") and `SIGNING.md:264` (a dated history entry, fair to leave).

Counselled fix: one resolver in `pins.py` (pin in; full id, ambiguous or absent out), used by
`signfleet`, `stampscan` and `pins`, and `signfleet`'s reasons brought into line with the
step's three outcomes.
*Recurrence prevention:* that resolver is the one home (V4); a test that greps `tools/` for a
`git` argument built from a bare pin.

### WD6 — MINOR · issue (shown) · the tests hold the refusals and not what closes the hole

- M3: reading the list at `$PIN` instead of `$FULL`, the property that closes the filed
  defect, reds none of the 11 tests. Nor does M1 (dropping the commit filter) or M2 (dropping
  the `refs/remotes/origin` refusal). M4 and M5 show the harness bites: dropping the ambiguity
  refusal reds one test, dropping the tag and branch refusals reds two.
- The ambiguity test's comment (`tools/test_templates.py:399`) says "Two commits cannot share
  seven characters by chance", and the brief carries it as claim 11. A real pair took 0.51 s
  to find among 80000 candidate commit objects, and a real commit and blob sharing seven
  likewise. The real pair gives the same refusal with no shim (P2). In atelier itself no two
  commits share seven characters on 2026-12-27; two other objects in the CI-shaped clone do.

Counselled fix: build the colliding pair for real (a seeded search, deterministic); add a test
that a ref the step does not refuse (`refs/<pin>`) leaves the right list read, which holds the
full-id read; add a commit and blob sharing a prefix, which holds the filter; correct the
comment.

### WD7 — MINOR · design (shown) · security: trust root · the three refusals add nothing

Reading at the full id is the whole fix. The refusals are a second mechanism with its own
edges:

- R4, R5: `refs/<pin>` and `refs/remotes/<pin>/HEAD` shadowed the pin in the old step. The new
  step does not test for them and still reads the right list, because git reads a 40-character
  id as an id.
- R3: `refs/remotes/origin/<pin>`, which is all a GitHub branch ever is in CI, never shadowed
  the pin (the old step read the right list). The new step fails the build on it.
- R7: a 40-character pin with a tag named that same id fails with "re-stamp the pin as the
  full commit id <the id it already is>": a remedy the child cannot apply.
- R12: a tag named like the pin and pointing at the pinned commit fails too.
- In CI `refs/heads/<pin>` cannot exist unless `atelier-ref` is that name.

No hole follows, and each red needs push access to atelier, which can break every child's
floor more simply. So this is the lens-1 answer and not a defect in use: reading at a full id
alone would have done, with less to go wrong. Counselled fix, the principal's choice: drop the
refusals; or keep them as a `::warning::`; or, kept as errors, drop `refs/remotes/origin` and
do not refuse a pin that is already 40 characters.
*Recurrence prevention:* the test WD6 asks for (a shadow the step ignores still reads right)
states the property, so a later hand does not add or remove a refusal believing it is the fix.

### WD8 — MINOR · issue (shown) · security: trust root · the step reads the pin its own way

The step's first line (`grep -oE 'atelier@[0-9a-f]{7,40}' … | head -1`, unchanged by the
delta) and the house reader (`tools/pins.py:176`, case-insensitive, word-bounded,
lower-cased) disagree on four shapes:

- An upper-case pin: the step sees none and skips with "no atelier pin" (U1); `pins.read_pin`
  reads it.
- Seven real characters, then an upper-case hex character, then 32 more naming no commit: the
  step takes the seven, resolves them and sets `TRUST`, green (U2); `pins.read_pin` reads all
  40, which name nothing. The step that now "resolves the pin as a commit" verified at a commit
  the written pin does not name, on seven of its 40 characters.
- 42 hex characters: the step takes the first 40; `pins.read_pin` reads no pin.
- `atelier@feedback` earlier in the file than the pin: the step reads `feedbac` and skips
  (U3).

All 25 sibling pins are lower-case and read alike both ways, so nothing is wrong in the fleet
on 2026-12-27; a hand-typed pin is the way in. Counselled fix: one reading. Either the step
calls the house reader (atelier's tools are checked out beside it), or the `grep` matches it
(`-i`, a word boundary, lower-cased), with a test that feeds both the same lines.
*Recurrence prevention:* that shared-lines test.

### WD9 — MINOR · issue (shown) for the first point, risk for the rest · security: the skips

- **Any git failure becomes a green skip that blames the pin.** E1 (the atelier directory is
  not a repository) and E2 (git exits 128): the step prints "atelier@… is not a commit in
  atelier — skipping signature verification (re-stamp the pin)" and exits 0. `2>/dev/null` on
  `rev-parse --disambiguate` folds an environment error into the pin-is-wrong branch. The old
  step did the same under another wrong label. The workflow's own comment says of the scan
  step, about 20 lines up, that an environment error fails the step: "A broken scan is never a
  warned one".
- **"Not a commit in atelier" could be an error.** 25 of 25 sibling pins resolve, so an error
  there reds no one on 2026-12-27, and a pin that names nothing is a broken pin, not an old
  one.
- **The flip instructions leave the skips out.** `floor.yml:143` says to drop `--warn` and
  turn the server-plane warning into an error. The verify steps run only `if: env.TRUST != ''`,
  so once signing blocks, a change that makes the pin unreadable (or WD8's shapes) turns the
  check off with one warning. While signing is warn-first there is no gate to get round, which
  is why this half is a risk.
- R9: a pin that is an annotated tag object's id used to verify (git peeled it) and now skips.
  No sibling holds one.

Counselled fix: let `rev-parse` fail the step when git fails (test the exit status; keep
"no match" as the skip); make "not a commit" an error, or record the choice not to; add the
three skips to the flip instructions.
*Recurrence prevention:* a test with a failing `git` on `PATH` (the shim the test class
already builds) asserting a non-zero exit.

### WD10 — MINOR · documentation (V3, V4, V5)

- The README's nine example manifest lines (`tools/README.md:435–439`, `527–528`, `554–556`)
  all show 16-character digests, directly above and below the paragraph saying such a line
  warns and stops on 2027-03-15. A reader who copies the example writes a line the tool is
  retiring.
- The end date has two homes, the constant (`leakscan.py:1358`) and a literal in
  `README.md:444`, and no test ties them. The README's sibling dated checks say theirs is
  "read from the constant".
- `leakscan.py:1402` still comments `BinaryEntry.digest` as a "hex prefix"; `floor.yml:97` is
  in WD5.

Counselled fix: 64-character examples; a test that the README's date equals the constant, or
wording that points at the constant; the comment.

### WD11 — NOTE · the delta's parent does not parse, and the delta repairs it unnamed

`6f7f893f^` is `2a07900f` ("leakscan: refuse a bare unknown after a field, fix a stale
docstring (160/990 GF2, GF4)", committed one second earlier). Its `tools/leakscan.py` is a
`SyntaxError` at line 1491: the GF2 `elif` block sits inside `_line_reason`, and its three
tests sit in the middle of an `IptcFieldParsing` method. `6f7f893f` moves both to where they
belong (`parse_scope`, `BinaryFieldLevel`); its subject does not say so. At HEAD the block is
correct where it stands: `tok` and `cur` exist there, it comes before the branch that would
read `unknown` as the set, and its tests pass. The move does only what it appears to.

So history holds one commit at which leakscan cannot run (a bisect will land on it), and the
"before" of claim 6 is not runnable as worded. Nothing to fix in history. Counselled: say it
in the intent item; and for the class, a landing check that every commit of a series parses
(the queue run's merge is where a rebased series arrives without the hook having run on each
commit). Whether the commit's message body names the repair is checked in act 2.

### WD12 — MINOR · risk · the short stamp is still the default

`skills/repo/create.md:155` stamps `git rev-parse --short HEAD`; the siblings hold 5 pins of
seven characters and 20 of eight. A short id used as an identity is the shape `350/010`'s
sweep lists ("short git SHAs used as identity rather than as display"). The new step handles
it with care, and its own two error messages name the remedy: more characters, or the full
id. An ambiguous seven-character pin is no longer a silent skip, but it is now a failed build
some day for a child that did nothing, and the odds grow with atelier's history. Counselled
fix: stamp the full id at create and at every pin bump; shorten for display only.

## The four lenses

**1. Approach and assumptions.**
- *Is a dated grace the right way to honour Compare in full while children hold short lines?*
  Yes. With 535 short file lines in the children, comparing whole from the first day would
  have failed six repositories at once, and the grace says what it compared in its own output
  ("accept a binary on part of its SHA-256, not the whole 64 characters"), which is what the
  principle asks of a residual. Two limits. The output is read in few places and the path to
  the date is not workable at this size (WD2). And relisting is a paste of the digest of the
  bytes as they are on that day: it writes down, as a whole-digest acceptance, bytes that were
  only ever matched on the listed characters. No exact option exists short of a person looking
  again, so this is not raised as a finding; one sentence in the README would let the person
  relisting know a paste is not a second look.
- *Is `--disambiguate` plus refused refs the right fix, or would the full id alone have done?*
  Listing the commits under the prefix, requiring exactly one and reading at its full id is
  right, and is the whole fix. The refused refs are surplus (WD7).
- *Are the two filed defects the whole of the problem in these two checks?* No. In leakscan:
  set lines (WD1). In the step: its own reading of the pin (WD8), the swallowed git failure
  and the skips (WD9), and the short stamp that makes resolution necessary at all (WD12).

**2. Correctness and quality.** Claims 1 to 12 above: ten hold as stated (claim 8's CHANGELOG
half waits on act 2), claim 6 holds against the last version that runs, and claim 11's test is
sound while its reason is not. The moved GF2
block is right where it stands. The parent of `6f7f893f` does not import; `6f7f893f` does
(WD11). Wording at expiry is wrong in two places (WD3) and the hint overstates (WD4).

**3. Completeness and harvest.** What item 1 asked against what landed: file lines done, set
lines not (WD1). Item 2: done in the workflow. Mirrors not swept: `signfleet`, `stampscan`,
`pins` (WD5); the README's examples and the date's second home (WD10). No other comparison in
`leakscan`, `secretscan`, `publishscan`, `allowmarker`, `report`, `signscan`, `pins`,
`stampscan` or `floor` cuts a digest before comparing it; the slices found are display. Seen
and not raised: the exception-register decision record
(`docs/decisions/2026-10-03-0641-the-exception-register.md:279`) designs a token as the first
16 hex characters of SHA-256, sized to stay under `secretscan`'s 32-character threshold, the
same trade this delta reversed. It is a design and not code, and the sweep in `350/010` covered
code only; worth a line on its board item so it is not built that way. A tool or message to
relist before the date: a message for 20 lines a run, no tool (WD2).

**4. Security and privacy.**
- *Design altitude.* Both checks are integrity controls and the step is a trust root; OWASP
  Top 10 A08:2021 was read on 2026-12-27, and its prevention points 1 (signatures that verify
  source and integrity), 4 (review of configuration changes) and 5 (pipeline integrity and
  access control) are the ones that bear. Threats named and answered:
  - Someone with push access to atelier creates a tag named like a child's short pin. Old:
    the child's signatures are checked against the tag's list, green (reproduced, R1, R8).
    New: the read is at the full id. Closed.
  - The same person pushes a commit sharing a child's seven or eight characters (about 2^28
    to 2^32 hashes). Old: signature checking switches off with a warning that blames the pin.
    New: the build fails and says why (P2). A failed build is the right end; that person can
    fail every child's floor anyway.
  - The same person pushes a ref that trips a refusal: a failed build with, in one case, a
    remedy that cannot be applied (WD7).
  - A change inside a child makes the pin unreadable, or git fails: checking is skipped with
    a warning (WD8, WD9). While signing is warn-first this gates nothing; it matters on the
    day signing blocks.
  - Is a skip loud enough? A `::warning::` on a passing run. Adequate while the plane itself
    only warns, not after the flip (WD9).
- *Code altitude.* The pin is `[0-9a-f]{7,40}` and nothing else from a child's `CLAUDE.md`
  reaches a git argument or an `echo`, so there is no workflow-command or argument injection
  from a crafted file. `"$PIN"`, `"$REF"`, `"$FULL"` and `"$ID"` are quoted where used;
  `set -- $COMMITS` and the `for` over `rev-parse` output split on purpose and carry only hex
  ids. No `pipefail`: an empty `grep` leaves `PIN` empty and the step warns. In leakscan the
  manifest is parsed by an anchored pattern and the digest is lower-cased before any compare.
- *`/security-review`:* not run, with grounds (under Method).
- *Privacy of the text.* The delta's tests use invented `.invalid` identities with
  allow-markers. Nothing in the delta names a person, host or repo beyond the closed list; the
  repo's own scan at HEAD blocks nothing (claim 6).
- *Routing.* WD1, WD5, WD7, WD8 and WD9 are security findings and carry a severity and a
  recurrence-prevention step. In the reviewer's judgement none hands an outside party
  something they lack: signature checking is warn-first and says so in the workflow; each
  shape needs push access to atelier, control of the child's own file, or 2^64 work. So they
  are written here and not held for the private-disclosure path in `SECURITY.md`. That is the
  principal's to overrule before this file is pushed.

## The standing checklist

- **V1, no claim stronger than its evidence.** Five: "listed and compared in full" (WD1);
  "same bytes" (WD4); "changed since listed" (WD3); "two commits cannot share seven characters
  by chance" (WD6); "resolved the way that child's own CI resolves it" (WD5).
- **V2, re-run every recorded proof.** All re-run: the five brief lines, claims 6, 7 and 12,
  and the delta's tests. One does not reproduce as worded: claim 6 at `6f7f893f^` (WD11).
- **V3, a changed rule swept to every mirror.** Not swept: set lines in the same file (WD1);
  `signfleet`, `stampscan`, `pins` and two texts (WD5); the README's examples (WD10).
- **V4, one fact, one home.** The end date has two homes (WD10). The pin has two readers
  (WD8) and no one resolver (WD5).
- **V5, no internal contradiction.** The README's examples against its own format paragraph
  (WD10); `floor.yml:97` against the step beneath it (WD5). Cross-references, by the rule
  reached: `floor.yml`'s comment → `skills/repo/create.md`, which at line 155 does stamp a
  short id; the comment's and README's `350/020` → the item whose items 1 and 2 the brief
  quotes (not opened further in act 1); `leakscan.py:1214` → `SHORT_DIGEST_UNTIL`, defined at
  1358; `test_floor.py:2430` → that constant, and the tripwire that needs the entry passes.
- **V6, security and privacy.** Lens 4 above; the scanner discharged with grounds.
- **V7, spawn provenance.** In the brief, and above.

## Checked and not raised

- The date boundary and its timezone handling (A2). The two clock reads in `check_binary`:
  time only moves forward and `matches` reads first, so no order of the two gives an
  acceptance after the date.
- Case folding, the length bounds 16 and 64, `sha256sum`'s ` *path` form, a path listed
  twice, two paths under one digest: unchanged (differential load).
- The `--staged` plane: same loader, same `check_binary` (S16, S17).
- A short line written on 2026-12-27 is accepted during the grace like an old one (S16).
  `--binary-entries` prints whole digests, so only a hand-written line can be short.
- `secretscan --json` reports `clean: false` beside `blocked: false` and `verdict: "clean"`
  for an advisory-only run. That is `secretscan`'s own contract, outside this pass; noted
  because it is part of what a 64-character line costs.
- The summary line gained a part in the middle; `floor.py` reads the advisory count from its
  own line, and the full `test_leakscan` run passes.
- A tag-object pin and a commit sharing a prefix with a tree: the first is in WD9; the second
  was not built.

## Follow-up checklist (for the principal's decision; nothing applied)

- [ ] WD1: set lines compared whole, with the same warning and date; tests; README.
- [ ] WD2: a relist command; the count on a surface that is read; the date and its reach put
      to the principal.
- [ ] WD3, WD4: expiry and hint wording.
- [ ] WD5: one pin resolver; `signfleet`, `stampscan`, `pins` on it; two texts.
- [ ] WD6: real-collision tests; hold the full-id read and the commit filter.
- [ ] WD7: keep, soften or drop the three refusals.
- [ ] WD8: one reading of the pin.
- [ ] WD9: git failure fails the step; "not a commit" as an error or not; the flip
      instructions.
- [ ] WD10: README examples, the date's second home, one comment.
- [ ] WD11: say in the intent item that the parent did not parse; a per-commit parse check
      at landing.
- [ ] WD12: full-length stamps.
- [ ] Act 2: the barred reading, the held sibling, the reconcile and the final verdict.

---

# Verdict — act 2 (phase 2): reconcile and final verdict, written 2026-12-27 UTC

**Final verdict: Sound with findings.** 0 MAJOR · 2 MODERATE · 10 MINOR · 1 NOTE, WD1 to WD13.
Against act 1: WD11 is raised from NOTE to MINOR, and WD13 (NOTE) was formed at reconcile.
Nothing in the barred reading or the held sibling withdraws or weakens an act-1 finding, and
nothing in it raises one to MAJOR.

**What can be relied on as it stands.** A file line accepts a binary only on its whole digest,
on both planes, and the end date is exact. The floor step reads the trust list at the one
commit the pin names, or fails, or skips with a warning. **What cannot:** that every digest in
the manifest is compared whole (WD1), and that `signfleet` resolves a child's trust list the
way its CI does (WD5).

## Provenance, continued

- **Act 1 was durable before anything barred was opened.** Checked on receipt of the release:
  `e0082429` is a commit ("reviews: act 1 of the 160/2150 cold pass (findings before the
  reconcile)"), its only file is this brief (741 insertions, 2 deletions), it is an ancestor of
  the worktree's HEAD, and the tree was clean.
- **The release message**, whole, as the orchestrator (session `8e113ca2`) sent it. The one
  absolute path is replaced by `<HELD_COPY>` and line breaks are added to hold this file's
  width; no word is changed.

```
Act 2 is released: act 1 is committed and landed on the mainline as e0082429. You may now read
the barred items the brief names and the held sibling, which is this one file: <HELD_COPY> (read
only that file at that path; do not edit, move or copy it). This release message goes into your
verdict's provenance verbatim, with each absolute path replaced by its named placeholder
(<HELD_COPY> for the sibling's path). Reconcile as the brief's Process step 3 says, write the
reconcile and the final verdict in the brief file (do not fold the sibling; the orchestrator
folds it), finish your review log, delete your scratch probes, and reply ending "ACT 2 SAVED".
On your note about security-lens findings in a public file: the orchestrator forms no finding
and makes no disclosure ruling; your judgement stands as written in the verdict, and the
orchestrator will put the disclosure question on the board item as one of the principal's
rulings.
```

- **No resume message** was received, and no other contact from any session.
- **The model** was unchanged for act 2: Fable 5.2, `claude-fable-5-2`.

## What was opened in act 2, in order

1. The message bodies of `2a07900f`, `6f7f893f` and `75fb96a9`, with their author and
   committer times.
2. The intent item `350/020`, whole.
3. The pointer `160/2150`, whole.
4. `160/990`, whole.
5. `CHANGELOG.md` lines 962 to 975, the entry for `350/020`.
6. The held sibling at `<HELD_COPY>`, once, whole. It was not edited, moved or copied.
7. The session records of the authoring queue run (`docs/sessions/2026-12-14-1011-…`) and of
   the brief-writer (`docs/sessions/2026-12-20-1406-…`), whole.

Disclosed:
- **Three wide sweeps** with `coldsweep --include-barred`, to learn whether any earlier record
  had already raised or ruled on a finding here (the set-line comparison, `signfleet` reading by
  name, the 16-character choice). Their output showed single lines of unrelated verdicts and
  session files. None had.
- **Prior verdicts:** none was opened whole. The five other review files that mention the
  manifest were searched for the prefix (six terms) and gave no hit. One of the five is another
  pass of this same drain; only that search touched it. `docs/roadmap/990-…` holds nothing on
  this delta and was not opened.
- **One provider read**, read-only, of a public repository, with the fields cut to name and
  conclusion: check runs and workflow runs at the three commits. Each returned none.

## Reconcile against the author's account

- **Claim 8 now holds on all three surfaces.** The CHANGELOG says "a date this run chose, not
  the principal".
- **"Each with a test that fails without it"** (the body of `6f7f893f`, and the intent item)
  is not so for the step: reading at the full id and the commit filter have no such test
  (mutations M3 and M1). The intent item repeats "two commits cannot share seven characters by
  chance". Both are WD6.
- **"Lists and compares a binary's whole SHA-256"** is in the commit body and the CHANGELOG as
  well as the README and the code comment. Four places say it; set lines do not do it (WD1).
- **The date and the principal: this has been here before.** `160/990` records the earlier
  pass on this same file finding (as its GF1) a date that was "the authoring run's choice and
  was never put to him", and counselling two things: put it to him, and label whose date it
  is. This delta did the second and not the first. `160/990` also holds his answer when that
  date was put to him with its reach, on 2026-11-20: *"Move both to blocking from today"*, on a
  day when no child held such a line. So the ask on WD2 names GF1 and that answer (`REVIEW.md`
  rule 3: an ask names the earlier word), and says what differs: 535 file lines and 331 set
  lines are held on 2026-12-27.
- **The non-parsing parent is in no record.** Neither commit body, the intent item, `160/990`
  nor the queue run's session record mentions it; the session record's list of what went wrong
  is otherwise candid. `160/990` records the worker's "493 tests OK" for GF2, which cannot be
  true of `2a07900f` as it landed. The three commits were written within three seconds
  (committer times 01:32:34 to 01:32:36 +13:00) though authored 34 minutes apart, which is the
  mark of a rebase or cherry-pick at landing, and that kind of operation does not normally run
  the pre-commit hook. No CI run exists at any of the three. So nothing ever ran at `2a07900f`.
  This is why WD11 is raised to MINOR.
- **"Ordinary runs never reach the new code"** (the bar's third answer; the brief's "Why it
  earns a review" says the same). See WD13.

## The seeded questions

1. **The parent did not parse.** Already found (WD11). Its questions: the commit did not pass
   the hook or CI, because neither ran at it (above); which copy of leakscan the hook runs was
   not determined and did not bear. Claim 6's "before" can only be the worker's own tree; as
   landed it is not runnable, and act 1 ran it against `2a07900f^` and says so.
2. **The grace is a truncated comparison by design.** Answered in lens 1 and WD2. The residual
   is printed, above the "all accepted" line in the human report (S3), and inside a collapsed
   group in CI. The label is clear on all three surfaces. Not answered by labelling: nobody was
   asked.
3. **`signfleet` reads by name.** Already found (WD5), and shown: its input is the pin as
   written, seven or eight characters in the fleet, not a full id.
4. **Refused refs versus a full id.** Already found (WD7): git never prefers a ref over a
   40-character id (R7), so the refusals guard nothing. The other namespaces asked about were
   probed: `refs/<pin>`, `refs/remotes/<pin>/HEAD` (act 1) and a top-level `.git/<pin>` (R6, act
   2) each shadowed the old step and none moves the new one; `refs/notes/<pin>` shadowed
   neither.
5. **What `actions/checkout` leaves.** Answered from the action's source in act 1 (A4, WD7's
   last bullet): `refs/heads/<pin>` is reachable in CI only if `atelier-ref` is that name. A pin
   on a commit that was not fetched takes the "not a commit" skip: a warning and exit 0 (WD9).
6. **Workflow-command injection.** Answered in lens 4, and now probed (Q6a, Q6b): text after
   the pin, an encoded newline, `::error::`, and a pin spelled as a command substitution all
   reduce to the hex pin; nothing else reaches a command or the output.
7. **`set -- $COMMITS`.** Answered in lens 4; one probe added (Q7): `IFS` set in the
   environment does not reach the script. The ids are hex, so no glob character can occur.
8. **The shim.** Already found (WD6) and done: a real ambiguous prefix was built at seven
   characters, two commits (P2), a commit and a blob (P4) and, in act 2, a commit and a tree
   (Q8). Real git prints one id per line and the step parses it. Q8 adds a fact: with a commit
   and a tree the old step skipped and the new one reads the list, so the commit filter is
   doing real work, and no test holds it.
9. **Upper-case digests.** Answered (S3, and the differential load): the entry is lower-cased
   and `hexdigest()` is lower-case, so an upper-case line compares equal.
10. **`_digest_index` with mixed lengths.** Probed in act 2 (Q10): a short and a whole entry
    for the same bytes give the whole one's path; two short ones give the first listed. The
    hint is wrong only in WD4's sense.
11. **Two lines for one path.** The loader refuses the second ("already listed at line N"),
    short or whole, as before (differential load). Nothing can mask.
12. **The pointer's path list.** Answered under Scope: leaving the README and `test_floor.py`
    off hid a little, and both were read.

**The brief-writer's re-run results** agree with the reviewer's. Its 492 and 14 tests are 508
and 15 at this HEAD because later commits added tests; its claim-7 probe matches.

## Findings changed or formed at reconcile

- **WD1** gains two places that make the claim (the commit body, the CHANGELOG). Unchanged
  otherwise.
- **WD2**: the ask to the principal names `160/990`'s GF1 and his 2026-11-20 answer (above).
- **WD6** gains the commit body's and the intent item's claim of a failing test per change, and
  Q8.
- **WD7** gains R6.
- **WD11, now MINOR** (was NOTE), on the grounds above: the record is silent in five places,
  and nothing ever ran at that commit. Counsel unchanged: say it in `160/990` and the intent
  item, and check that every commit of a landed series parses.
- **WD13 — NOTE · formed at reconcile · the bar's third answer misstates reach.** The intent
  item says both checks "fire only on a digest or a pin shape that no child holds today, so
  ordinary runs never reach the new code", and the brief's "Why it earns a review" repeats it.
  For the digest that is not so: the short-entry path runs in the ordinary scan of six local
  repositories, 535 times, and item 1 of the same record says "children hold some". It is so
  for the pin. The pass was owed either way, so nothing turns on it but the record; it is also
  why WD2's size went unseen. Counsel: correct the line.

## Final verdict and what it means for use

**Sound with findings.** No MAJOR, so `REVIEW.md` owes no re-check pass; each fix closes when
it is exercised (lifecycle step 5).

By `REVIEW.md`'s classes, for the decision:
- **Issues, shown, to fix before the work is next relied on for the claim they touch:** WD1
  (also the silent kind), WD3, WD4, WD5, WD6, WD8, WD9's first point, WD11.
- **Risks:** WD2 (dated: it comes due on 2027-03-15 whatever is decided), WD9's other points
  (they bite on the day signing blocks), WD12.
- **Design, his choice:** WD7. **Documentation:** WD10. **Record:** WD13.

**The principal's words are needed on four things:** the end date and the path to it (WD2,
with GF1 and his earlier answer in front of him); whether the three refusals stay (WD7);
whether an unresolvable pin is an error (WD9); and the delta's own open question on
`secretscan` and manifest digests, for which claim 7 gives the count. The orchestrator has said
it will put the disclosure question (lens 4, *Routing*) to him as well.

- [x] Act 2: barred reading, held sibling, reconcile, final verdict. The sibling is folded
      below by the orchestrator, and the review log after it.

---

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-27)

The text below is the brief's held sibling,
`2026-12-20-1420-leakscan-whole-digest-and-trust-pin-as-commit-cold.deferred.md`, copied
verbatim. Its brief-writer (`88170952`) saved it outside the repo and every worktree when the
brief was written; it was never committed. The per-pass orchestrator (headless session 8e113ca2,
under drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb) held it there unread, released its
path to the reviewer only after act 1 was committed and landed at `e0082429`, and folds it here
after act 2 was saved; the reconcile above answers it. The orchestrator formed no finding and
wrote no severity.

# Deferred — seeded questions for `2026-12-20-1420-leakscan-whole-digest-and-trust-pin-as-commit-cold.md` (`160/2150`)

Held back under REVIEW.md rule 1's split. Open only after your phase-1 findings are committed.
Written 2026-12-20 UTC by the brief-writer (transcript id `88170952`, Opus 5.5), which formed
no finding and wrote no severity. These are questions and observations, not findings: reconcile
each against your own, and say whether your findings already answer it.

## The brief-writer's re-run results (2026-12-20 UTC, HEAD `33f85916`, Python 3.14.6)

- `git merge-base --is-ancestor` for `6f7f893f`, `75fb96a9` → exit 0 each.
- `(cd tools && nice -n 10 python3 -m unittest test_leakscan)` → `Ran 492 tests in 105.382s`,
  `OK`, exit 0.
- `(cd tools && nice -n 10 python3 -m unittest test_templates.TrustListPinResolutionTest)` →
  `Ran 11 tests in 12.087s`, `OK`, exit 0.
- `(cd tools && nice -n 10 python3 -m unittest test_floor.FourthRenderStateTest)` → `Ran 14
  tests in 3.077s`, `OK`, exit 0. (The whole `test_floor` suite was started and stopped after
  10 minutes under load; not run to completion.)
- `nice -n 10 python3 tools/leakscan.py --selftest` → `selftest OK`, exit 0.
- `tools/checklist.py --root . --brief <this brief> --commit 6f7f893f --commit 75fb96a9` → exit
  0; "7 shared · 0 of 0 local · 4 section(s) from the brief".
- Claim 7 probe: a scratch tree with one one-byte `a.png` and one 64-character manifest line,
  through `python3 tools/secretscan.py --root <tree> <tree>` → one
  `[advisory/entropy] low-variety-entropy → <64 chars, entropy 3.8>` on `.leakscanbinaries:1`,
  exit 0. Reproduces the delta's stated cost.
- Load average at the time: about 14 to 16 on 12 cores (several fleet sessions live).

## Observations and seeded questions

1. **The parent did not parse.** `6f7f893f^:tools/leakscan.py` (from `2a07900f`, `160/990`
   GF2) fails `ast.parse` with `SyntaxError: invalid syntax` at line 1491: the GF2 `elif` had
   landed inside `_line_reason`, under an `if` with no body. `6f7f893f` moves it into
   `parse_scope`, unannounced in its subject. So for about 34 minutes of commit time the history
   carried a `leakscan.py` that cannot be imported (whether that commit was ever pushed alone is
   not checked). How did that commit pass the pre-commit
   hook and CI, which run leakscan (does the hook run the repo's copy or an installed one; did
   CI fail and nobody read it)? And does claim 6's "before and after" refer to this broken
   parent, or to an older one?
2. **The grace is a truncated comparison, by design, until 2027-03-15.** *Compare in full*
   says never compare a truncation. The grace was asked for by the filed item ("keep reading
   old short entries only with a warning and an end date"). Is the residual printed where the
   person deciding reads it (the warning names the line and the whole digest, but does a child
   reading "all accepted" see it), and is a three-month window, chosen by the run, labelled
   clearly enough as not the principal's?
3. **`signfleet.py` reads the trust list by name.** `tools/signfleet.py` (around line 165) runs
   `git -C <atelier> show {pin}:allowed_signers`, the same name-over-commit shape item 2 fixed in
   the workflow, and prints `info.pin[:7]`. Is that a V3 mirror site the delta missed, or is its
   input already a full id?
4. **Refused refs versus a full id.** Once the step reads at the full 40-character id, does git
   ever prefer a ref of that name? If not, the three ref refusals guard nothing and can only red
   children (A5). If yes, are other ref namespaces (`refs/remotes/<other>/`, `refs/notes/`, a
   top-level `.git/<name>`) also preferred and unchecked?
5. **What `actions/checkout` leaves.** With `fetch-depth: 0`, branches land as
   `refs/remotes/origin/*` and tags as `refs/tags/*`; only the checked-out branch is a local
   head. So `refs/heads/<pin>` can exist only if `atelier-ref` names a branch called like the
   pin. Is the refs/heads check reachable in CI at all, and is a pin on an unfetched commit
   (deleted branch, force-pushed history) a silent skip?
6. **Workflow-command injection.** `$PIN` is constrained by `grep -oE
   'atelier@[0-9a-f]{7,40}'`, so it is hex only; `$COMMITS` and `$REF` come from git. Is there
   any path where text from a child's `CLAUDE.md` reaches `::error::`/`::warning::` unescaped?
   (Brief-writer's reading: no, but not probed.)
7. **`set -- $COMMITS` under `bash -e`.** Word splitting on an empty string gives `$# = 0`; is
   there any `IFS` or glob character case (globbing is on: a hex id cannot contain `*`, but is
   that the only guard)?
8. **The ambiguous test uses a shim.** The shim answers any argument list containing
   `--disambiguate=`; it proves the step's branch for two ids, not that real `git rev-parse
   --disambiguate` prints one id per line for a real ambiguous prefix (for example a commit and
   a tree sharing a short prefix in a large repo). Can a real ambiguous prefix be built, at 4 to
   6 characters, to check the parsing for real?
9. **Upper-case digests.** `load_binary_manifest` lowercases the digest (line 1608); is the
   file's computed digest always lower-case hex, so a 64-character upper-case entry compares
   equal?
10. **`_digest_index` with mixed lengths.** Keyed now on the digest as listed: a short and a
    whole entry for the same bytes, or two short entries of different lengths that are prefixes
    of one another, map how? `_digest_twin` returns the first short prefix found in dict order;
    is the hint ever wrong?
11. **`short_digest_ended` only fires when not accepted.** If two lines exist for the same path
    (is that refused by the loader?), could a stale short line mask a whole one or the reverse?
12. **The pointer's path list.** It names four paths but the change to the format's
    documentation (`tools/README.md`) and the dated-constant register (`tools/test_floor.py`)
    sit in the same commit. Did leaving them off hide anything (they are in the brief's scope as
    mirror sites)?

---

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

The Fable reviewer's running log, kept outside the repo while the pass ran and appended here
verbatim by the orchestrator at the fold. The file outside the repo is deleted.

# Review log — atelier 160/2150 cold pass (prefix WD)

Reviewer: fresh session, model as seen in harness: Fable 5.2, exact id `claude-fable-5-2`.
Worktree: <WORKTREE>. HEAD pinned: 021a6f6c0cbb7adc3d0d603057796d684a0d1f5e.
Clock readings are from `date -u` and only where shown: 2026-12-27T15:20:13Z at start-up and
2026-12-27T15:58:58Z after section 14. Sections are in the order the work was done. An earlier
draft of this log carried estimated clock times in the section headings; they were not
measured, some ran ahead of the real clock, and they were removed at 15:59Z.

## 0. Start-up (2026-12-27T15:20:13Z, `date -u`)

- `ls <REVIEW_LOG>` before writing: "No such file or directory". Clean start.
- `uptime`: load averages 7.80 8.44 10.67 (other passes live). Suites run under `nice -n 10`,
  one at a time.
- `git -C <WORKTREE> status --short`: clean. HEAD 021a6f6c.
- `git merge-base --is-ancestor 6f7f893f HEAD` exit=0; `75fb96a9` exit=0. Delta is in tree.
- Python 3.14.6; git 2.50.1 (Apple Git-155).
- Read whole: the brief (343 lines); `docs/method/REVIEW.md` (1139 lines, two reads).
- Session-log step skipped (rule 2). `docs/sessions/` not opened.
- Scratchpad dir held two files not mine at start (`commit1.log`, `land1.log`, the
  orchestrator's by timestamp). Not opened. My probes go in `<SCRATCHPAD>/wd/`.

## 1. Delta read, body-free

- `python3 tools/coldsweep.py --root . --commit 6f7f893f --path tools/leakscan.py --path
  tools/test_leakscan.py --path .github/workflows/floor.yml --path tools/test_templates.py
  --path tools/test_floor.py --path tools/README.md` → exit 0; 6 files, 462+/73-; message body
  not printed; 1 board-store file left out (the intent item); 0 rule-2 barred touched. Diff read
  whole (771 lines) from a scratch copy.
- Read from the diff: parent's `leakscan.py` had the GF2 `elif tok == "unknown"…` block sitting
  inside `_line_reason` directly after `if bad is None and stanza is not None:` — an `elif`
  with no `if` body before it. Candidate: the parent did not parse. To verify by import (§4).
  Parent's `test_leakscan.py` likewise had three GF2 tests spliced into the middle of
  `IptcFieldParsing.test_another_photoshop_resource_is_named_by_its_id`.
- Current code read whole: `leakscan.py` 1170–1730 (G3 comment block, constants, `_ENTRY_RX`,
  `short_digest_read`, `BinaryEntry`, `_same_digest`, `parse_scope`, `_line_reason`,
  `load_binary_manifest`), 3140–3265 (`check_binary`, `_digest_index`, `_digest_twin`,
  `_record_short_digest`), 3474–3636 (`scan_paths`, `binary_entries`), 3990–4255 (`_main`
  staged and tree planes, JSON).

## 2. Re-run lines, from <WORKTREE>, each under `nice -n 10`, one at a time

- `(cd tools && python3 -m unittest test_leakscan)` → exit=0, "Ran 508 tests in 52.650s OK".
- `(cd tools && python3 -m unittest test_templates.TrustListPinResolutionTest)` → exit=0,
  "Ran 11 tests in 8.923s OK".
- `(cd tools && python3 -m unittest test_floor.FourthRenderStateTest)` → exit=0,
  "Ran 15 tests in 2.508s OK".
- `python3 tools/leakscan.py --selftest` → exit=0, "selftest OK".
- `python3 tools/checklist.py --root . --brief <brief> --commit 6f7f893f --commit 75fb96a9` →
  exit=0; 7 shared lines (V1–V7), 0 local, 4 brief sections. Worked through below.

## 3. Sweeps

- Brief's sweep, run verbatim from <WORKTREE> with its three `--also-exclude` paths and pattern
  `SHORT_DIGEST|FULL_DIGEST_HEX|binary-short-digest|disambiguate|allowed_signers` → exit 0,
  128 hits over 952 files, 1197 excluded as barred. No `--include-barred` used anywhere in this
  pass.
- Second sweep, same exclusions, pattern
  `read_pin|PIN_RE|atelier@\[|atelier@<|rev-parse --short|\{7,40\}|\{7,\}` → 64 hits.
- Mirror sites met (V3 candidates, each checked below):
  - `tools/signfleet.py:165` `git -C <atelier> show f"{pin}:allowed_signers"` — the trust list
    read at the pin BY NAME; docstring lines 19–25 say each child is "resolved the way that
    child's own CI resolves it".
  - `.github/workflows/floor.yml:97` comment: "fetch-depth: 0 # so `git show
    <pin>:allowed_signers` resolves any pin" (old mechanism named).
  - `docs/method/SIGNING.md:264` and `:287` describe the step as `git show
    <pin>:allowed_signers`.
  - `tools/stampscan.py:994` `git show <pin>:<source>`; `tools/pins.py` (pin readers).
  - Pin regexes: workflow `grep -oE 'atelier@[0-9a-f]{7,40}'` (case-sensitive, no end anchor)
    vs `tools/pins.py:176` `atelier@([0-9a-f]{7,40})\b` IGNORECASE, lower-cased.
  - `skills/repo/create.md:155` stamps `git rev-parse --short HEAD`.
- Read whole, not barred per the brief: the `350` group README; `350/010` (its 2026-12-14 note
  is the authoring queue run's own pre-build sweep, worker `qr-4817-econ`; disclosed: it is
  author-side material the brief cleared). It names leakscan `:1362` "(minimum at `:1283`, same
  test at `:1406`…)". At `6f7f893f^`, line 1406 is `_same_digest` (`a.startswith(b) or
  b.startswith(a)`), confirmed by `git cat-file -p 6f7f893f^:tools/leakscan.py | sed -n
  1404,1408p`. The delta leaves `_same_digest` unchanged (HEAD `leakscan.py:1474–1475`).
- `docs/method/PRINCIPLES.md` 263–282 (*Compare in full*) read.
- The intent item `350/020` NOT opened (barred beyond items 1–7; the brief quotes 1 and 2).

## 4. Parent and delta import check

- `git rev-parse 6f7f893f^` = 2a07900f (subject: "leakscan: refuse a bare unknown after a
  field, fix a stale docstring (160/990 GF2, GF4)", committer time one second before 6f7f893f).
- `git cat-file -p 2a07900f:tools/leakscan.py | python3 -c 'ast.parse(...)'` → SyntaxError
  line 1491 "invalid syntax". `2a07900f^` (c9b4ab03) parses; `6f7f893f` parses; HEAD parses.
- Body-free read of 2a07900f (`coldsweep --commit 2a07900f --path tools/leakscan.py --path
  tools/test_leakscan.py`): its `elif tok == "unknown"` block was added inside `_line_reason`
  under `if bad is None and stanza is not None:`, and its three tests inside
  `IptcFieldParsing.test_another_photoshop_resource_is_named_by_its_id` before that method's
  last two asserts. 6f7f893f moves both to `parse_scope` / `BinaryFieldLevel`.
- At HEAD the block sits in `parse_scope`'s token loop (1521–1531) where `tok`, `cur` exist,
  ahead of the `elif tok in METADATA_SETS` branch; the tests sit in `BinaryFieldLevel`, which
  owns `_refused`. `test_leakscan` 508 OK covers them.
- Result: the parent of 6f7f893f does NOT import; 6f7f893f does. History holds one commit at
  which `tools/leakscan.py` cannot run. 6f7f893f's subject does not name the repair.

## 5. Owed re-run, claim 6

- Old tools trees extracted read-only: `git archive <c> tools | tar -x` for 2a07900f^
  (c9b4ab03), 2a07900f, 6f7f893f into `<SCRATCHPAD>/wd/tools-*`.
- `(cd <WORKTREE> && python3 <tools>/leakscan.py --root . --json . )`, results by count only:
  - 2a07900f (= `6f7f893f^`, what the brief names as "before"): exit=1, stderr ends
    "SyntaxError: invalid syntax". No scan ran.
  - c9b4ab03 (last version that parses): exit=0, clean True, blocking 0, advisory 3 (one rule,
    `diagnosis-key`), binaries_by_manifest 2, files_opened 2142.
  - 6f7f893f: exit=0, same counts, short-digest warnings 0.
  - HEAD: exit=0, same counts, short-digest warnings 0.
- Claim 6 holds against the last parsing "before"; it cannot be run against `6f7f893f^`.
- Limits: atelier held no `.leakscanbinaries` at 6f7f893f (`git cat-file -e
  6f7f893f:.leakscanbinaries` → not in tree); today's holds two 64-character lines (added by a
  later commit). So atelier's own scan never exercised a short entry, before or after.

## 6. Owed re-run, claim 7

- Throwaway tree `<SCRATCHPAD>/wd/c7`: one binary, one manifest line.
- `python3 tools/secretscan.py --root <tree> <tree>` with a 64-character line → exit=0,
  "✓ secretscan clean", "secretscan advisory: 1 finding(s)", `.leakscanbinaries:2
  [advisory/entropy] low-variety-entropy → <64 chars, entropy 3.8>`.
- With a 16-character line → exit=0, advisory 0.
- By length (JSON counts): 16, 24, 31 → 0 advisories; 32, 33, 40, 48, 63, 64 → 1 advisory
  each, `counts.blocking` 0, exit 0. So the advisory starts at 32 characters, as the delta's
  comment says ("every 32+ character run"). Claim 7 holds.

## 7. leakscan probes on throwaway trees

Method: `<SCRATCHPAD>/wd/probe/drive.py` imports HEAD's `tools/leakscan.py`, replaces
`leakscan.datetime.datetime` with a subclass whose `now(tz)` returns a chosen instant, and
calls `ls.main(argv)`; so `_utc_today()` itself runs (it is not patched, unlike the delta's
tests, which patch `_utc_today`). Trees are scratch git repos (`probe/mk.sh`): `a.bin`,
`b.bin` (opaque), `c.jpg` (a minimal JPEG with one COM segment, so it carries the
`jpeg-comment` set), all tracked. `--terms /dev/null` so no machine-local term is read.

| # | Manifest and instant | Result |
|---|---|---|
| S1 | all whole (64), whole set line; 2027-03-15T00:00Z | rc=0, "3 binary file(s) by .leakscanbinaries" |
| S2 | a.bin whole with last character altered; 2026-12-27 | rc=1 `binary-changed → listed <64>, now <64> (line 1)` |
| S3 | a.bin 16; b.bin 63 UPPER-case; c.jpg whole file line + 16-char set line; 2027-03-14T23:59:59Z | rc=0; 2 `binary-short-digest` warnings (lines 1, 2), each with the whole digest; summary "2 manifest line(s) with a short digest warned"; the short SET line (line 4) not warned |
| S4 | same; 2027-03-15T00:00:00Z | rc=1; a.bin, b.bin `binary-changed → line N lists 16/63 of 64 … stopped being accepted on 2027-03-15 — write the whole digest <64>`; c.jpg still accepted ("1 binary file(s) by .leakscanbinaries"), no finding, "0 … short digest warned" |
| S5 | same; TZ=Pacific/Auckland, 2027-03-14T12:00Z (local date 03-15) | rc=0, warnings (UTC date 03-14) |
| S6 | same; TZ=America/Los_Angeles, 2027-03-15T00:30Z (local date 03-14) | rc=1, blocked (UTC date 03-15) |
| S7 | same; 2028-03-15 | rc=1, as S4; c.jpg's short set line still read, unwarned |
| S8 | c.jpg whole file line; set line 64 chars, first 16 right, tail wrong; 2027-06-01 | rc=2 (config error, "different digest"), as before the delta |
| S9 | c.jpg 16-char file line; set line 64 chars, first 16 right, tail WRONG (not these bytes' digest); 2026-12-27 | rc=0; loads, set kept; only the file line warned |
| S10 | c.jpg whole file line; set line 20 chars; a.bin unlisted; 2027-06-01 | rc=1 only for a.bin (`binary-unlisted → sha256 <64>`); c.jpg accepted with its short set line; JSON `binary_short_digests.warnings` = 0 |
| S11 | a.bin, c.jpg short; `--binary-entries`; 2026-12-27 | rc=0, no lines, "0 entries to review" |
| S12 | same; `--binary-entries`; 2027-03-15 | prints whole-digest file and set lines; notes say "a.bin: changed since listed", "c.jpg: changed since listed" (neither file changed) |
| S13 | same; scan; 2027-03-15 | a.bin, c.jpg `binary-changed` (the expiry wording) plus c.jpg `binary-metadata → jpeg-comment … no line keeps it` (a line does name it) |
| S14 | function level | `_digest_twin({A[:16]: "old.bin"}, A[:16]+"0"*48)` → "old.bin" (hint "same bytes as the entry for old.bin" would print for other bytes sharing 16 characters; no date test in `_digest_twin`); `BinaryEntry(64).matches(other)` False; `BinaryEntry(16).matches(other, before)` True, `(…, after)` False; `_same_digest(A, A[:16])` True; `_same_digest(A[:16], other64)` True |
| S15 | 25 short file lines; 2026-12-27 | rc=0; header counts 25; 20 `[warn]` lines listed (walk order, not line order: line 1, 10, 11…), then "…and 5 more, counted but not listed." |
| S16 | `--staged`, a NEW binary staged with a new 16-char line; 23:59:59Z then 00:00:00Z | before: rc=0 + 1 warning; on: rc=1 `binary-changed` with the whole digest. A short line written today is accepted during the grace like an old one |
| S17 | `--staged`, `git mv` of a short-listed file; 2026-12-27 | rc=1: `binary-stale-entry` for the old path; `binary-unlisted → sha256 <64> — same bytes as the entry for f2.bin` |

Readings:
- Claims 1, 2, 3 (control half), 4, 5 hold as driven; A2 holds (boundary exact, UTC, the
  tool's own clock read driven, both timezone directions).
- A1/A3 do NOT hold for set lines: `_same_digest` (leakscan.py:1474–1475) still accepts a
  set line on a prefix in either direction, with no warning and no end date (S4, S7, S9, S10).
  The pre-build sweep (`350/010`) named this site ("same test at `:1406`").
- `--binary-entries` offers nothing before the date for a short line (S11) and says "changed
  since listed" on the date for an unchanged file (S12).
- The warning list is capped at `PROVENANCE_LIST_CAP` = 20 (leakscan.py:3777); past it a
  line's whole digest is in `--json` only (S15).

## 8. The floor step: sources checked, not recalled

- `actions/checkout` v5 `src/ref-helper.ts` (raw.githubusercontent.com, read 2026-12-27):
  `getRefSpecForAllHistory` returns `['+refs/heads/*:refs/remotes/origin/*', tagsRefSpec]`
  (tags spec `+refs/tags/*:refs/tags/*`); a branch ref is checked out as a local branch of that
  name from `refs/remotes/origin/<branch>`; a bare SHA is checked out detached.
  `src/git-source-provider.ts`: `if (settings.fetchDepth <= 0)` fetches that refspec. So in CI
  the atelier checkout holds: every GitHub branch as `refs/remotes/origin/<b>`, every tag as
  `refs/tags/<t>`, and ONE local branch (the checked-out `atelier-ref`, `main` by default).
- GitHub docs, workflow syntax, shell table: unspecified shell on Linux is `bash -e {0}`;
  explicit `bash` is `bash --noprofile --norc -eo pipefail {0}`. The step sets no `shell:`, so
  no `pipefail`; the test's `bash --noprofile --norc -e -c` matches on `-e`.
- git name resolution (gitrevisions, `<refname>`): `$GIT_DIR/<name>`, `refs/<name>`,
  `refs/tags/<name>`, `refs/heads/<name>`, `refs/remotes/<name>`, `refs/remotes/<name>/HEAD`;
  a full 40-hex name is always read as the object id. `refs/remotes/origin/<name>` is NOT on
  that list for the bare name `<name>`. Verified by probe below (R3–R5, R7), not relied on.

## 9. The floor step: probes

Extraction: `<SCRATCHPAD>/wd/probe/extract.py`, the same slicing as
`TrustListPinResolutionTest.script()`, applied to `6f7f893f^`'s floor.yml (old step, 8 lines)
and HEAD's (new step, 27 lines). `cmp` shows floor.yml identical at 6f7f893f and HEAD. Run by
`probe/runstep.sh`: `env -i … bash -e <step file>` in a directory holding `atelier/`, `repo/`,
`runner/`. Local bash and git (macOS bash 3.2, git 2.50.1) stand in for the runner's.

Clone shaped as CI leaves it (`<SCRATCHPAD>/wd/ci/atelier`): `git init`; fetch from the local
repository's git dir with `+refs/remotes/origin/*:refs/remotes/origin/*` and
`+refs/tags/*:refs/tags/*`; `checkout -B main refs/remotes/origin/main`. Refs: `refs/heads/main`,
`refs/remotes/origin/main`, two annotated tags under `refs/tags/archive/`. 31208 objects, 3706
commits. Not fetched from GitHub; the local remote-tracking refs stand in (tip 67adedb3).

Claim 12 (owed): tip `67adedb3`, the first commit holding `allowed_signers` (`958b1eac`), and
its parent (`450b10dd`), each at 7, 12, 40 characters, old step vs new step: all nine SAME
(same exit, same stdout, same `TRUST`, same sha256 of the list written; the parent warns
"pin predates signing" in both). Claim 12 holds.

Real collisions: `git cat-file --batch-all-objects --batch-check` over the clone: 0 groups of
two commits sharing 7 characters; 2 seven-character collisions among non-commit objects. Over
the full local repository (39320 objects, 5044 commits): one commit shares 7 characters with a
tree. None at 8+.

Scratch atelier (`<SCRATCHPAD>/wd/sa`): two commits (before signing, signing), plus a pair of
REAL commits sharing 7 characters (`c1b5c1e…`) and a commit and blob sharing 7 (`6abbd39…`),
found by a birthday search over 80000 candidate commit objects in 0.51 s and written with
`git hash-object -t commit -w`.

| # | Case | Old step | New step |
|---|---|---|---|
| P1 | 7-char pin of the signing commit | TRUST, list A | same |
| P2 | REAL ambiguous 7-char prefix, two commits (no shim) | warn "pin predates signing", exit 0 | `::error::… is ambiguous: it starts 2 commits`, exit 1 |
| P3 | 8 chars of one of the pair | TRUST | TRUST |
| P4 | prefix shared by a commit and a blob | TRUST | TRUST |
| P5 | unknown pin | warn "pin predates signing", 0 | warn "not a commit in atelier", 0 |
| P6 | no pin | warn, 0 | warn, 0 |
| P7 | pin predates signing | warn, 0 | warn, 0 |
| R1 | lightweight tag named like the pin, at a commit with ANOTHER list | TRUST, the OTHER list (sha 3640…) | error, exit 1 |
| R2 | local branch named like the pin | TRUST, the other list | error, exit 1 |
| R3 | `refs/remotes/origin/<pin>` (a GitHub branch, as CI holds it) | TRUST, the RIGHT list | error, exit 1 |
| R4 | `refs/<pin>` | TRUST, the other list | TRUST, the right list (no refusal) |
| R5 | `refs/remotes/<pin>/HEAD` | TRUST, the other list | TRUST, the right list (no refusal) |
| R5b | `refs/notes/<pin>` | right list | right list |
| R7 | tag named the full 40-char id; pin is the full id | TRUST, the right list | error, exit 1; the remedy printed is the pin already written |
| R7b | same tag; pin is 7 chars | right list | right list |
| R8 | annotated tag named like the pin | other list | error |
| R9 | pin is an annotated tag OBJECT id | TRUST (git peels it) | warn "not a commit", exit 0 |
| R12 | tag named like the pin, pointing at the pinned commit itself | right list | error |

`git rev-parse --disambiguate=<prefix>` on real git: two lines for the real pair, exit 0; one
line for a full 40-char id; nothing and exit 0 for an unknown 40-char id.

Readings:
- The filed defect is reproduced (R1, R2, R8: old step trusts another list, green) and closed.
  A real ambiguous prefix now reds instead of skipping (P2). Claims 9 and 10 hold as driven.
- What closes it is reading at `$FULL`: R4 and R5 are shadows the step does not test for, and
  the new step still reads the right list. The three refusals add no protection the full-id
  read lacks; R3, R7 and R12 are reds where the read would have been right.
- Claim 11's reason ("two real commits cannot share seven characters by chance") is not so:
  a real pair costs half a second to make, and the test could have used one.

Pin readers on one line (workflow `grep -oE 'atelier@[0-9a-f]{7,40}' | head -1` vs
`pins.read_pin`):
| CLAUDE.md text | workflow | `pins.read_pin` | new step |
|---|---|---|---|
| upper-case 12-char pin | no pin | the 12 chars, lower-cased | U1: warn "no atelier pin", exit 0 |
| 7 real chars + upper-case char + 32 hex naming no commit | the 7 chars | all 40, lower-cased | U2: TRUST, green, at a commit the written pin does not name |
| 42 hex | first 40 | no pin | — |
| `atelier@feedback` before the real pin | `feedbac` | the real pin | U3: warn "atelier@feedbac is not a commit", exit 0 |

`tools/signfleet.py` `trust_at_pin` (line 165, `git show {pin}:allowed_signers`), function
level, scratch atelier: with a TAG named like the pin → writes the OTHER list
(an invented `.invalid` principal, not list A's); with a local BRANCH named like the pin → the other list; with the
real ambiguous prefix → False, which `evaluate` reports as "predates allowed_signers — its CI
warns and passes" (CI now errors there, P2).

## 10. Fleet reach, by count only

Local sibling repositories of the main checkout that hold a `CLAUDE.md` (read-only; no name,
path or content recorded): 25. Pins: 5 of 7 characters, 20 of 8. Workflow grep and
`pins.read_pin` agree on all 25. Old and new step, run against the CI-shaped clone with each
pin: 25 of 25 "trust list read", same list both ways. No child is redded by the new step today.

Manifests: 10 repositories hold a `.leakscanbinaries`; 6 hold at least one short digest.
File lines: 535 short, 84 whole. Set lines: 331 short, 82 whole.

## 11. Fleet scan with HEAD's leakscan, read-only, counts only

`drive.py` with `--terms /dev/null --json`, each of the 10 local repositories holding a
manifest, at 2027-03-14T23:59:59Z and 2027-03-15T00:00:00Z. Whole working trees were scanned,
which is wider than those repositories' own floor configuration; only manifest-related counts
are read from the result.

- Six repositories hold short lines: 314, 99, 60, 43, 12 and 7 short file lines (535), and
  213, 81, 15, 22, 0 and 0 short set lines (331).
- Before the date: warnings 314, 99, 60, 43, 12, 7 = 535, one per short file line; exit code
  0 in five of the six (the sixth already exits 1 on findings unrelated to the manifest).
- On the date: `binary-changed` 314, 99, 60, 43, 12, 7 = 535, and `binary-metadata` 442, 74,
  15, 18, 0, 0 = 549; the five that exited 0 exit 1.
- Four of the six exceed the 20-line list cap: 436 of the 535 lines would not have their
  whole digest shown in the human report of one run.
- Whole lines already held: 84 file + 82 set = 166 (each already a `secretscan`
  `low-variety-entropy` advisory). All lines whole would be 619 + 413 = 1032 such advisories.

## 12. Mutation checks

Pin step: `<SCRATCHPAD>/wd/mut/mutate.py` imports the worktree's `test_templates`, points
`REUSABLE_FLOOR` at a mutated copy of floor.yml in scratch (bytecode writing off), runs
`TrustListPinResolutionTest`.
- M0 no change: 11 run, 0 failed.
- M1 drop the `cat-file -t … = commit` filter: 0 failed.
- M2 drop `refs/remotes/origin/$PIN` from the refused refs: 0 failed.
- M3 read the list at `$PIN` instead of `$FULL`: 0 failed.
- M4 drop the ambiguity refusal (control): 1 failed (`test_an_ambiguous_prefix_is_refused`).
- M5 drop all three ref refusals: 2 failed (the tag and branch tests).
So the tests pin the tag and branch refusals and the ambiguity refusal; they do not pin the
commit filter, the remote-branch refusal, or the read at the full id.

leakscan: `git archive HEAD tools` into scratch, one mutation at a time, `python3 -m unittest
-k Binary test_leakscan` (143 tests).
- L0 control: OK.
- L1 whole entry compared by a 16-character prefix: 1 failure
  (`test_a_whole_digest_entry_accepts_only_those_bytes`).
- L2 boundary `<` → `<=`: 1 failure (`test_a_short_entry_accepts_nothing_on_the_end_date`).
- L3 `_same_digest` → equality: OK, nothing reds. No test holds set-line matching either way.
- L4 short entries never expire: 1 failure (same test as L2).

## 13. Smaller checks

- Differential load, `2a07900f^` tools vs HEAD (`probe/diffload.py`), 20 manifests (lengths
  15, 16, 17, 63, 64, 65; upper and mixed case; `sha256sum` ` *path`; non-hex; a path twice;
  two paths one digest; set lines short-under-whole, whole-under-short, other digest, no file
  line; no reason): same load-or-error class in all but one. The one: `exif:Model,unknown`
  loads in the old and is refused in the new, which is GF2 (not this pass's design). The only
  other text change is the malformed-line message (`≥16 chars` → `64 chars`). A3 holds for
  the grammar.
- `2027-03-15` / `2027, 3, 15` swept (coldsweep, same exclusions): two homes,
  `tools/leakscan.py:1358` (the constant) and `tools/README.md:444` (a literal). No test
  ties them.
- README examples: nine example manifest lines at `tools/README.md:435–439`, `527–528`,
  `554–556`, all 16-character digests.
- `skills/repo/create.md:155` stamps `git rev-parse --short HEAD`.
- Digest slices in `leakscan`, `secretscan`, `publishscan`, `allowmarker`, `report`,
  `signscan`, `pins`, `stampscan`, `floor` (`grep -n -E 'hexdigest\(\)\[|\[:16\]|\[:12\]|…'`):
  display only (`sha[:12]`, `pin[:7]`), plus `leakscan.py:4277` (a 12-character label).
  Not raised.
- `docs/decisions/2026-10-03-0641-the-exception-register.md:279` designs a token as "`v1:` plus
  the first 16 hex characters of SHA-256", sized under secretscan's 32-character threshold.
  A design, not code; noted, not raised as a finding.
- Later commits on the four delta paths, `git log 75fb96a9..HEAD` (subjects only): 2e8a0b96,
  15a168f6, 63cf145e, 80de5e3d, 61521073, 7daae2ae, 89954b34, f5455412, aeac3493, 9e4b255d,
  3e20988f, 392d1b23. `git diff 6f7f893f HEAD` on `leakscan.py`, filtered to the delta's
  identifiers: no change to the digest comparison, the date or the warning; floor.yml
  identical; `BinaryWholeDigest` and `TrustListPinResolutionTest` untouched.
- Prefix `WD`: `git grep -c -E '\bWD[0-9]+\b' -- docs/reviews docs/roadmap docs/sessions
  CHANGELOG.md` → 0 files, 0 hits (counts only; no barred content printed or read).
- OWASP Top 10 A08:2021 read from top10.owasp.org on 2026-12-27: prevention bullets 1
  (signatures to verify source and integrity), 4 (review of code and configuration changes)
  and 5 (pipeline segregation, configuration and access control) are the ones that bear.
- `/security-review`: not run. It reads the session's pending diff; the delta landed on
  2026-12-15 and the worktree is clean, so there is nothing it can be aimed at, and once act 1
  is written the only pending change is the brief (Markdown, and deferred-adjacent). Discharged
  with grounds; the code-altitude pass was done by hand (quoting, word splitting, workflow
  commands, the pin's character class).
- Worktree after all runs: `git status --short` → 0 lines.

## 14. Candidate findings and the criterion deciding each

- WD1 set lines on a prefix, silent, undated — S4, S7, S9, S10, S14, L3; fleet 331 lines.
  Criterion: item 1 as filed ("compare all 64 … only with a warning and an end date");
  PRINCIPLES *Compare in full*; V1 (README and comment say "compared in full"). MODERATE, issue.
- WD2 relisting path and the warning's reach — S11, S15, fleet counts; registry note in
  `test_floor.py`. Criterion: the brief's lens 3 question; item 1's "since children hold some".
  MODERATE, risk (dated, loud on the day).
- WD3 expiry messages misstate — S12, S13. V1. MINOR, issue.
- WD4 rename hint "same bytes" on a prefix — S14. V1; *Compare in full* ("names what it
  compared"). MINOR, issue at function level.
- WD5 pin-as-commit not swept to `signfleet`, `stampscan`, `pins`, and two texts — probes in
  §9; V3. MINOR, issue.
- WD6 tests do not pin the full-id read, the commit filter or the remote refusal; claim 11's
  reason is wrong — M1–M3, P2. MINOR, issue.
- WD7 the three refusals add no protection and red where the read is right — R3–R5, R7, R12.
  Lens 1, A5. MINOR, design.
- WD8 the step's pin reader differs from `pins.read_pin` and can verify at a commit the written
  pin does not name — U1–U3. Lens 1/3; *Compare in full*. MINOR, issue.
- WD9 skip paths: "not a commit" could be an error (25 of 25 pins resolve); flip instructions
  omit the skips; tag-object pins no longer verify (R9). A6, lens 4. MINOR, risk.
- WD10 README teaches the short form; date in two homes; two stale comments. V3, V4, V5. MINOR.
- WD11 the parent of 6f7f893f does not parse; the repair is unnamed in the subject. Lens 2;
  apex. NOTE (body to be checked at reconcile).
- WD12 short stamps remain the default. Lens 1; 350/010's "short git SHAs used as identity".
  MINOR, risk.

Checked and not raised: the date boundary and UTC (A2); case folding and grammar (A3);
JSON/human/summary/exit (claim 5); claim 6; claim 7; claim 12; workflow-command injection
(the pin is `[0-9a-f]{7,40}` and nothing else from `CLAUDE.md` reaches a command or an
`echo`); word splitting under `set --` (ids are hex); `bash -e` without `pipefail` (an empty
`grep` leaves `PIN` empty and the step warns); the two clock reads in `check_binary` (time
only moves forward, and `matches` reads first); a new short line being accepted during the
grace (S16; `--binary-entries` prints whole digests, so only a hand-written line can be
short); the test file's invented `.invalid` identities carry allow-markers and name no one.

## 15. Two more probes, after section 14 (2026-12-27T16:01Z, `date -u`)

- E1: scratch atelier with its `.git` moved aside (not a repository), 7-char pin: old step →
  warn "pin predates signing", exit 0; new step → warn "atelier@… is not a commit in atelier —
  skipping signature verification (re-stamp the pin)", exit 0.
- E2: a `git` first on PATH that prints "fatal" and exits 128: new step → the same warning,
  exit 0. Every git failure is folded into the pin-is-wrong skip by `2>/dev/null`. The
  workflow's own comment (floor.yml 141–143) says an environment error "still exits 2 and fails
  the step. A broken scan is never a warned one (AR6c)" of the scan step. Joined to WD9, which
  becomes an issue (shown) for this half.
- C3 (claim 3): a.bin under a 16-char line, then edited; 2027-03-14 and 2027-03-16 → both
  `binary-changed → listed <16>, now <64> (line 1)`, the plain wording. Claim 3 holds.

## 16. Act 1 written (2026-12-27T16:04:50Z, `date -u`)

- Act 1 appended to the brief below a `---` divider; Status line updated. Provisional verdict:
  Sound with findings; 0 MAJOR, 2 MODERATE, 9 MINOR, 1 NOTE (WD1–WD12).
- Scanners run read-only over the brief file after writing (`python3 tools/<s>.py --root .
  <brief>`): leakscan, secretscan, conflictscan, spellscan, datescan, linkscan, reviewscan,
  pathscan — each exit 0.
- Lines over 100 columns in the file: six, all in the brief-writer's part (title, Board line,
  three command lines, one HTML comment); none in act 1.
- Waiting for the orchestrator to commit act 1 and send the release message. Nothing barred
  has been opened.

## 17. Act 2 released (2026-12-27T16:06:44Z, `date -u`)

- Release message received from the orchestrator (quoted in the verdict's provenance).
- Checked before opening anything barred: `git cat-file -t e0082429` → commit; subject
  "reviews: act 1 of the 160/2150 cold pass (findings before the reconcile)"; its stat is this
  brief only, 741 insertions, 2 deletions; `git merge-base --is-ancestor e0082429 HEAD` exit 0;
  `git status --short` empty. Act 1 is durably committed. Barred reading starts here.

## 18. Barred items opened, in this order (act 2)

1. Commit message bodies: `git log -1 --format=%B` for `2a07900f`, `6f7f893f`, `75fb96a9`.
   - `6f7f893f`: "Fixed here, each with a test that fails without it"; leakscan "lists, prints
     and compares a binary's whole SHA-256"; the date "this run's date, not the principal's";
     the step: "one commit exactly, no tag or branch of that name, read at the full id". No
     word on moving the GF2 block or on the parent not parsing.
   - `2a07900f`: GF2/GF4 described; no word that the block landed in the wrong function.
   - `75fb96a9`: subject only.
   - Author and committer times (`%aI`, `%cI`): authored 2026-12-15T00:10:57, 00:44:54 and
     00:48:50 (+13:00); committed 01:32:34, 01:32:35, 01:32:36 (+13:00). The three were written
     as commits within three seconds, 34 minutes apart as authored.
2. The intent item `350/020`, whole. Notes: "Each change has a test that fails without it and
   a control…"; item 2 "The ambiguous case uses a `git` shim … because two commits cannot share
   seven characters by chance"; the bar's third answer: "both fire only on a digest or a pin
   shape that no child holds today, so ordinary runs never reach the new code".
3. The pointer `160/2150`, whole (refs, the brief line, the drain's claim).
4. `160/990`, whole. It records the earlier pass's GF1 (a run-chosen date never put to the
   principal; counsel: put it to him and label whose date it is) and his answer of 2026-11-20,
   asked with the reach in front of him: "Move both to blocking from today". Its GF2 note
   records the worker's "493 tests OK" and a byte-identical before-and-after scan.
5. `CHANGELOG.md` lines 962–975 (the `350/020` entry). Item 1 says "a date this run chose, not
   the principal"; claim 8's third surface holds. It also says "`leakscan` lists and compares a
   binary's whole SHA-256".
6. The held sibling at <HELD_COPY>, read once, whole (12 seeded questions and the
   brief-writer's re-run results). Not edited, moved or copied.
7. Session records: `docs/sessions/2026-12-14-1011-…` (the authoring queue run's) and
   `docs/sessions/2026-12-20-1406-…` (the brief-writer's), whole. The queue run's "What went
   wrong" list does not mention the non-parsing commit; it does say claims pushed on their own
   cancelled CI runs, "so some commits were judged only by the run that followed".

Wide sweeps (`coldsweep --include-barred`, disclosed in the verdict), three:
- `_same_digest|short set line|set line.{0,40}(prefix|short digest)|SHORT_DIGEST_UNTIL|
  binary-short-digest` → outside `tools/` and this brief: the CHANGELOG entry and the intent
  item only. No earlier record names the set-line comparison.
- `trust_at_pin|show <pin>:allowed_signers|…|pins\.py:607|full(-| )length (pin|stamp|id)|
  rev-parse --short` → no earlier finding on `signfleet` reading by name; hits are the 350/010
  sweep, a 2026-07-12 session record of the original design, and unrelated lines.
- `64-bit second preimage|PRINTED_DIGEST_HEX|16 hex…manifest…` → no hit outside `tools/`.
Prior verdicts: none opened whole. `grep -n -i -E "64 bits|64-bit|hex prefix|digest prefix|
second preimage|startswith"` over the five other review files that mention the manifest → no
hit. One of the five is another pass of this drain; only that grep touched it.

Provider read (read-only, public repository, fields allowlisted to name and conclusion):
`gh api repos/<owner>/<repo>/commits/<sha>/check-runs` and `…/actions/runs?head_sha=<sha>` for
the three commits → 0 check runs and 0 workflow runs at each. Nothing captured to disk.

## 19. Reconcile probes

- R6: a file `.git/<pin>` holding another commit's id: old step → the other list; new step →
  the right list, no refusal.
- Q6a: `atelier@<pin>%0A::error::injected ::set-output name=x::y` → both steps read the 7-char
  pin and the right list; nothing injected reaches stdout. Q6b: `atelier@$(touch pwned)
  atelier@\`id\` atelier@<pin>` → same; no file `pwned` made.
- Q7: `IFS=c` in the step's environment, pin = the real ambiguous prefix → still "it starts 2
  commits" with both ids whole: bash does not take `IFS` from the environment.
- Q8: a commit and a TREE sharing seven characters (`0c1e6d0…`), built by the same search:
  `--disambiguate` prints both, one per line; old step → warn "pin predates signing", exit 0;
  new step → `TRUST`, the right list. The commit filter is what does this (mutation M1 showed
  no test holds it). The local repository already holds one commit and tree pair at seven
  characters (section 9).
- Q10: `_digest_twin` with mixed lengths: short(a)+whole(b) for the same bytes → b either
  order; 16(a)+20(b) → the first listed; two whole → the later. Each names a path whose listed
  characters these bytes carry; nothing beyond WD4.

## 20. Changes at reconcile

- Claim 8 now holds on all three surfaces.
- WD11 raised from NOTE to MINOR: the record is silent in five places (two commit bodies, the
  intent item, `160/990`, the queue run's session record), and nothing ever ran at `2a07900f`
  (committed in a batch of three within three seconds; 0 CI runs at each).
- WD13 (NOTE) formed at reconcile: the bar's third answer and the brief's "Why it earns a
  review" say ordinary runs never reach the new code; the short-digest path runs 535 times in
  six local repositories' ordinary scans, and item 1's own text says "children hold some".
- Additions to WD1 (the CHANGELOG repeats the claim), WD2 (the GF1 precedent and his
  2026-11-20 answer, to be named in the ask), WD6 (the commit body and intent item claim a
  test per change; Q8), WD7 (R6), WD9 (Q5: an unfetched commit takes the warned skip).
- Final tally: 0 MAJOR, 2 MODERATE, 10 MINOR, 1 NOTE (WD1–WD13). Final verdict: Sound with
  findings.

## 21. Act 2 written and closed (2026-12-27T16:11:31Z, `date -u`)

- Act 2 appended to the brief below a second `---` divider: provenance continued (the
  release message whole, path replaced by <HELD_COPY>), what was opened, the reconcile, the
  twelve seeded questions, the changed and new findings, the final verdict. Act 1's text was
  not edited; only the Status line above it was.
- Status line: REVIEWED 2026-12-27 UTC, Sound with findings, 0 MAJOR, 2 MODERATE, 10 MINOR,
  1 NOTE (WD1–WD13).
- Scanners over the brief after writing (leakscan, secretscan, conflictscan, spellscan,
  datescan, linkscan, reviewscan, pathscan): each exit 0. No line of act 1 or act 2 is over
  100 columns.
- The sibling was not folded (the orchestrator folds it). Nothing was committed or pushed by
  the reviewer. No live write was made; the one provider read is in section 18.
- Scratch: `<SCRATCHPAD>/wd` (probes, clones, shims, extracted tools trees, drafts) deleted.
  The files in the shared scratchpad that were not the reviewer's (two at start, four at
  close) were left unopened.
- NOT RUN, as stated in the verdict: the step on a GitHub runner; `/security-review`.
- End of log.
