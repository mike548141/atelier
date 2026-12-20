# Cold pass — `attribscan` decides what counts as a claim and what counts as its evidence (`320/100`) (`160/2140`)

**Status: QUEUED 2026-12-20 UTC — briefed, not run. Waiting on the principal's approval of the
review tier (Fable); no pass, no review-tier model and no cold read has been started.**
Briefed 2026-12-20 UTC by a headless brief-writer (this brief-writer, transcript id `12cc1c6f`,
Opus 5.5), started by a fleet health sweep.
**Board:** `docs/roadmap/160-doctrine-review-owed/2140-rule-4-cold-pass-queued-attribscan-says-what-counts-as-a-claim.md`

**Pass type:** code cold pass, per `docs/method/REVIEW.md` rule 4, on the precision rework of a
floor guard that has already had one pass (`160/1330`, on the check as first built). This pass
is the later delta only.
**Tier:** Fable, the newest version, checked at selection by whoever takes the pass. A session
that cannot run on it stops (rule 4).
**Finding prefix:** `AQ` (no use under `docs/reviews/` or `docs/roadmap/` when this brief was
written); confirm it is still free and say so in the verdict.
**Size of this pass:** medium. One code commit of about 700 changed lines on the delta paths
(`tools/attribscan.py` about 390, `tools/test_attribscan.py` about 300, `tools/README.md` about
50), one later commit of 20 lines that renames example repos, and the pointer's landing commit
(board files only). The weight is in the grammar: about thirty regular expressions decide what
is a claim and what clears it.

**Why it earns a review.** `attribscan` is registered in the floor for every child, and on
2027-02-08 it starts to block commits by itself, with no edit, in every repo whose CI floats on
atelier's floor. Whether it should block on that date is to be decided on the figures this
delta reports. Two failures matter, and both are silent:
- **A false clear** (the worse): an invented "he ruled" passes because something within the
  evidence window looks like a quote or a citation (an unrelated quote, a board id about
  another matter, a path), and a green run is read as proof the attribution was his. That is
  the incident the check exists for. This delta *widened* the evidence window (up to 8 lines in
  a list item, across a blank line after a colon) and added citation shapes, so it can clear
  more claims than before, rightly or wrongly.
- **A false miss of a real claim**: the delta also narrowed what counts as a claim (pending and
  negated forms, a bare "ruled" that names nobody, every file under a `decisions` directory). A
  real claim dropped by those rules prints the same green as one cleared by evidence.
- And **the figures**: if the measured precision or recall is wrong, the blocking decision is
  made on a wrong number. Only reading a sample shows it; the floor and the tests cannot.

## Spawn provenance

- **Author of the work under review:** queue run `4817868d` (Opus 5.5 orchestrating a Sonnet
  5.5 worker), per the pointer: `b43eb0bc` carries a Sonnet 5.5 trailer; `68de5a95` and
  `40902b81` carry Opus 5.5 trailers. The rules it built were listed as owed by session
  `d0ca5d24`, which also built the first version this delta reworks.
- **Who wrote this brief:** this brief-writer (transcript id `12cc1c6f`, Opus 5.5), a headless
  session a fleet health sweep started in this repo's worktree. It wrote no part of the delta.
  **Off-tier for review, disclosed: the brief-writer forms no finding and writes no severity**,
  ran no review, used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** this brief-writer (`12cc1c6f`); queue run
  `4817868d`, its worker and everything it started or instructed; session `d0ca5d24` (author of
  the owed list and the first build); the session that started this brief-writer (below).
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
  launch prompt; `CLAUDE.md`; the review skill's `brief.md`; `REVIEW.md`'s headings; the newest
  fleet brief in `docs/reviews/` and its held sibling, for house form; **the pointer `160/2140`
  whole; the item `320/100` whole, including the 2026-11-12 owed list and the builder's
  2026-12-14 note (its measured figures, what still fools the check, its recommendation and its
  three bar answers); the message bodies of `b43eb0bc`, `68de5a95` and `40902b81`** (printed by
  a `git show --stat` before the brief-writer meant to read them); the first 30 lines of the
  `160/1330` brief, including its verdict status line; and the `160/1330` pointer, including its
  verdict summary. It read the delta's current files in full, ran the re-run lines below, and
  ran a handful of probe sentences through `scan_text`. Its harness also loaded user-level
  instruction files holding private context this brief does not carry. Everything evaluative it
  formed is in the held sibling.

## The acceptance test

Judge the work against what it was built to do, not against the builder's account.

- **The principal's words**, 2026-11-09, verbatim, recorded under `320/100` in answer to a
  question from queue run `722ac2e2` on which of six candidate checks to build (an answer to a
  question, not a ruling on wording): *"all six, warnings at first and then move to blocking
  action. With a staggered turn on of each so they dont all hit at once"*. This check is one of
  the six. The date it blocks (2027-02-08) is the run's choice, not his, as the code says.
- **What the check exists for** (`320/100`'s filed proposal, intent written before any build):
  records written in the principal's voice without quoting him (`the owner's ruling`, `ruled
  2026-08-23`, `his instruction`), some of them an agent's own decision filed under his name;
  the machine-decidable half is the *form*: flag the attribution where no adjacent quotation or
  dated transcript reference appears, and require a quote, a citation, or a demotion to "an
  agent's decision".
- **What this delta was built against** (`320/100`, the owed list written 2026-11-12 UTC by
  session `d0ca5d24`, before this build): *"require a principal word in the same sentence as
  "ruled"; skip pending and negated forms; widen the evidence window to the whole list item and
  across a blank line after a colon; accept four-digit and repo-prefixed board ids, `reviews/`
  paths and a bare ADR name; exempt files under `decisions/`. Then re-measure on a fresh sample,
  and probe the fleet by exit code. Recall was not measured."* The same note measured the first
  build's precision at about 31% (62 real of 200 sampled).
- **The house frame:** `docs/method/00-APEX.md` (never a claim stronger than its evidence);
  `docs/method/RECORD.md` (records are append-only; an approval is not the whole ruling); V1: no
  figure in the delta may claim more than its sample supports.

## What the work is

The pointer names its delta as the paths `tools/attribscan.py`, `tools/test_attribscan.py` and
`tools/README.md`, over "the commits that raise its precision, up to and including the commit
that lands this pointer". Resolved by the brief-writer:

- **`b43eb0bc`** — `attribscan: cut false hits before it blocks (board 320/100)`: the three
  delta paths. It also edits `CHANGELOG.md` and the `320/100` item (both barred until phase 2:
  they carry the builder's account; not delta).
- **`68de5a95`** — `tools: use generic repo names in examples`: 20 lines across the three delta
  paths (and two `titlehook` files, not delta).
- **`40902b81`** — the commit that lands the pointer; board files only, so nothing in it is
  delta.

First confirm your tree holds the delta, then read it body-free:

```
for c in b43eb0bc 68de5a95 40902b81; do git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
python3 tools/coldsweep.py --root . --commit b43eb0bc --path tools/attribscan.py \
  --path tools/test_attribscan.py --path tools/README.md
python3 tools/coldsweep.py --root . --commit 68de5a95 --path tools/attribscan.py \
  --path tools/test_attribscan.py --path tools/README.md
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). Always pass `--path`: `b43eb0bc` also edits the intent item and the changelog. Read
the current `tools/attribscan.py` and `tools/test_attribscan.py` whole as well: the diff alone
hides how the new rules sit with the unchanged ones.

**Later commits on the delta paths.** At HEAD `2b4b9c3d`, `git log --oneline 40902b81..HEAD --
tools/attribscan.py tools/test_attribscan.py` lists none. `tools/README.md` has 17 later
commits, none of which touches the `attribscan.py` section. Say in your scope line which later
commits you met.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

1. A bare `ruled` is a claim only when its own sentence has a principal word (`he`, `him`,
   `his`, `himself`, `owner`, `principal`), a name just before it, `ruled by Name` or `RULED
   (Name)`, or a date (`ruled 2026-08-23`, "the incident's own form", which needs no ruler).
2. A capitalised word is a name unless it is on a fixed list of model names, agent words,
   sentence openers and labels (`_NOT_A_NAME`).
3. Adjective and label uses ("the ruled wording", "as ruled", "ruled away", a count before it)
   are not claims.
4. Pending and negated forms are not claims, read around this occurrence within its sentence:
   `awaiting his ruling`, `until it is ruled`, `not yet ruled`, `hasn't ruled`, `to be ruled`,
   `the ruling round`; "a reason for his ruling" is still a claim.
5. A file with a `decisions` path component is the record of the decision, so it is never
   scanned.
6. Evidence is read across the innermost list item, at most 8 lines either side (since "a
   300-line item is not one claim's evidence"); outside a list, across the paragraph, at most 3
   lines either side; after a line ending in a colon, or when the claim is a heading, across a
   blank line for up to 6 more lines.
7. A quotation counts when it has two words or six characters (a short scare-quote does not); a
   short quote of under six characters counts only on a line with a cue word (`verbatim`,
   `answer`, `word`, `said`, `pick` and others); a quotation that opens within 3 lines of the
   hit in its paragraph counts however far it runs; an odd count of quote marks in the
   paragraph or extended block counts as a quotation crossing the edge.
8. A citation is `ADR` and a number, a `decisions/`, `sessions/` or `reviews/` path,
   `transcript`, `session` and a hex id or a hyphenated name with a digit, a board id of three
   then three or four digits (optionally a third part), a board item path, a `feedback_` name, a
   `[[...]]` link, `memory` and a code span, "by selection from", a `(:N-M)` line reference, or
   the word `RULINGS`; the word `ADR` alone counts only in the claim's own sentence.
9. A demotion is `agent|run|session|worker|reviewer` + `'s` + optional `own` + `decision|choice|
   reading|call|judgement`, or "X's, not his".
10. Each rule has a test of the false hit it removes beside a test of the nearby real claim it
    must still catch (63 tests).
11. The README's measured figures: "about two hits in three are real, and about three real
    claims in four of the old scanner's are still found"; "it still misses a claim whose only
    evidence sits more than a block away, and flags one whose evidence is a document name or a
    section it cannot recognise".
12. Unchanged by this delta and still stated: additions only on both planes; the warn-until date
    2027-02-08, a constant no flag moves; exit 2 on a broken scan; a bare allow marker exempts
    nothing.

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it.

- **A1.** Widening the evidence window and adding citation shapes clears more *supported*
  claims without clearing materially more *invented* ones: construct invented attributions with
  an unrelated quote, number pair, path or session name inside the window, and count how many
  clear.
- **A2.** Each pending/negated rule removes only claims that are not claims: construct
  past-tense real claims that share the rule's surface words (a "never", "did not", "not",
  "without", "due" or "for" near the role word) and see which are dropped.
- **A3.** "A principal word in the sentence" is a fair proxy for "names the principal": a `he`
  who is someone else, a name that is not his, and his name in the previous sentence or a
  heading each behave as the README says.
- **A4.** The `decisions` exemption is bounded to decision records: any directory named
  `decisions` anywhere in any child's tree is exempt, by path component, not by location.
- **A5.** Every test that claims to show a rule "must still catch" the nearby real case does
  reach the rule it names (mutate or remove each rule and see which test reds; a rule no test
  reds when removed is untested both ways).
- **A6.** The measured figures (claim 11) reproduce, within their stated intervals, on a fresh
  seed you draw yourself; and the sampling method (one reader, one read per hit, four lines
  either side) can support the precision and recall it reports.
- **A7.** The module docstring, the README section and the code agree on every rule and number
  (window sizes, citation shapes, the exemption): a reader of the docstring or the README learns
  the check that runs.
- **A8.** The rework does not change the planes, the date, the exit codes or the allow marker
  (claim 12), and the floor's registry entry still points at the behaviour the README describes.

## Scope

The widest the work admits: intent, the owed list as a design, the grammar, the code, the tests,
the docs, the measured figures and the real-world behaviour of the check on real records. The
lenses organise it; they do not bound it. Anything not named a non-goal is in scope, and a
non-goal that fences off the risk is a finding.

**Non-goals:** whether the check blocks on 2027-02-08 (the principal's decision; judge only
whether the delta's figures and claims can bear it); the findings of the `160/1330` pass on the
first build, except where this delta changes, fixes or reopens one (read them in phase 2 and
reconcile); `320/080`'s corpus check (whether a quotation is really his) and the other `320/100`
entries (the transcript-channel corroboration, the universal-negative shape). The registry entry
in `tools/floor.py` is not in the pointer's delta: say in your scope line whether leaving it out
hides a risk (A8).

## The four lenses

1. **Approach & assumptions.** Is a surface grammar, tuned against a sample, the right tool to
   decide a claim of the principal's authority, and does this delta move it toward or away from
   something fit to block? Is "precision up, recall down" the right trade for the failure the
   check exists for (a false clear), or does the widened evidence window trade the worse
   failure for the more visible one? Is the owed list itself right, rule by rule?
2. **Correctness & quality.** Work claims 1–12 against the code and the tests. Re-drive each
   rule with constructed sentences on both sides of it, in a scratch file, through `scan_text`
   and through the `--staged` plane in a throwaway repo under your scratchpad. Check the regular
   expressions for over-reach and for catastrophic backtracking on long lines. Check the
   docstring and README against the code (A7) and the figures against a fresh sample (A6).
3. **Completeness / harvest.** What the owed list asked for against what landed (the fleet
   probe "by exit code" included); what the builder's own "what still fools it" list leaves
   open, and whether the README states it; whether sibling scanners (`quotescan`, `blockscan`,
   `pointerscan`) already parse lists, paragraphs or fences in a shared helper this delta
   duplicated; V3 mirror sites (the README section, the docstring, the floor registry text,
   `docs/method/` text that describes what `attribscan` accepts). Start from `git grep -n -i
   "attribscan" -- . ':!docs/sessions' ':!docs/reviews' ':!docs/roadmap'` and widen it.
4. **Security & privacy**, mandatory. Design altitude: the check is itself an integrity control
   on records of authority; a cheap false clear is a bypass. Judge how easily an agent, not
   intending harm, writes a sentence that clears it without evidence (the allow marker, a stray
   inch mark, a number pair), checked against an open catalogue (OWASP ASVS V1/V5 on input
   handling; CWE-1333 for regular-expression denial of service on the patterns). Code altitude:
   the tool shells out to `git` with paths from the diff; check argument handling and that a
   crafted file name cannot reach the shell. Run `/security-review` over the delta's `.py` files
   if the harness has it, as the floor under the lens and never its discharge; the README is
   markdown, where a clean run weighs as nothing. Privacy of the text: the tests and README
   carry example sentences; confirm none names a private repo, host or person beyond
   `docs/PERSONAL-DATA.md`'s closed list (`68de5a95` renamed some).

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The delta's recorded proofs are its test suite, its selftest and its
measured figures (claim 11). The brief-writer ran each line below once, on 2026-12-20 UTC, at
HEAD `2b4b9c3d`, from the worktree root, with Python 3.14.6 on `PATH`; its results are in the
held sibling. Read exit codes explicitly. Check `uptime` first; run one heavy process at a time.

```
for c in b43eb0bc 68de5a95 40902b81; do git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
(cd tools && nice -n 10 python3 -m unittest test_attribscan; echo "exit=$?")
nice -n 10 python3 tools/attribscan.py --selftest; echo "exit=$?"
nice -n 10 python3 tools/checklist.py --root . \
  --brief docs/reviews/2026-12-20-1346-attribscan-claim-and-evidence-precision-cold.md \
  --commit b43eb0bc --commit 68de5a95 --commit 40902b81; echo "exit=$?"
```

The last line is the reviewer's checklist: work through what it prints.

**The figures.** Re-measure on a seed of your own choosing, recorded in the verdict. Over this
repo's tree, read-only: run the current check whole-tree (`python3 tools/attribscan.py --root .
--json .`) and the pre-delta check (`git show b43eb0bc^:tools/attribscan.py`, saved under your
scratchpad beside copies of the helpers it imports), and diff the two finding sets. Read a
random sample of the kept hits and of the removed hits, at least 100 and 50, each with four
lines either side, and give your precision, the share of removed hits that were real, and
intervals. Note in the verdict that the pre-delta copy runs against today's helper modules. You
may extend the run read-only to other local repositories you can open; report them by count
only, never by name or path.

## House rules for this run

- **Live systems:** read-only. No live write is needed; any check that would need one is marked
  NOT RUN, with why. No push, no write to GitHub, no write to any child.
- **Never print a secret** or any personal data. Probes (sentences, throwaway repos, samples)
  live under your scratchpad, deleted when you finish; a sample read from a child is never
  quoted in the verdict, only counted.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file.
  Other sessions may be live on this machine: touch nothing outside your worktree and
  scratchpad. Child repos are read-only and reported by count only, never by name or path.
- One heavy process at a time, foreground, with a long timeout. Never run an installed tool by
  bare name from `PATH`: use `python3 tools/<x>.py` from your worktree.
- This pass is pending while you run it: anything you write to the session log, the pointer or
  a commit subject before phase 2 names the sibling by file only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo
  is PUBLIC: quote no secret, email address, private repo name or path, and name no child.
- Rule 3 (doctrine by function: a floor guard registered for every child counts, as the
  `160/1330` pointer treated it): the findings are the principal's to decide; nothing is
  applied by the pass.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order; the log is
on rule 2's barred list.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's phase-1 findings are committed -->

Rule 2 bars until phase 2: `docs/sessions/`, `docs/roadmap/990-done-before-the-split/`, every
prior verdict in `docs/reviews/` (the `160/1330` pass's file,
`docs/reviews/2026-11-14-0210-attribscan-unquoted-attribution-cold.md`, among them), every delta
commit's message body, every item under `docs/roadmap/160-doctrine-review-owed/` beyond its
title (this pass's pointer and `160/1330`'s included), `CHANGELOG.md`'s entry for this delta,
and this item beyond its first line, since its later notes carry the builder's account (the
figures, what still fools the check, the recommendation, the bar answers):

- `docs/roadmap/320-child-filed-findings-via-pointing-up/100-unquoted-attribution-is-invisible-to-quotescan-and-a-corroboration-for-070.md`

The parts of that item this brief needs (the principal's words, the filed proposal, the owed
list) are quoted above. The held sibling,
`atelier--2026-12-20-1346-attribscan-claim-and-evidence-precision-cold.deferred.md`, is kept
outside the tree and released to you once your findings are committed. The delta's own text,
including the README's figures and the docstring, is the delta, and reading it is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/100-unquoted-attribution-is-invisible-to-quotescan-and-a-corroboration-for-070.md \
  --also-exclude CHANGELOG.md \
  "attribscan|ATTRIBUTION_WARN_UNTIL|ITEM_REACH"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the delta is in your tree (`merge-base`, above), pin your HEAD, run the re-run lines.
2. Phase 1: name your load-bearing assumptions, work the four lenses and V1–V7, re-measure the
   figures, and write your findings, numbered `AQ1`… , each with its evidence and a counselled
   fix, below a divider in this file. Commit them. That commit is the point after which
   deferred material may be read.
3. Phase 2: open the barred items (the `160/1330` verdict among them), then the released
   sibling. Reconcile: say for each seeded question whether your findings already answer it,
   say for each `160/1330` finding whether this delta fixed, worsened or left it, and add any
   finding the reconcile surfaces as formed at reconcile. Fold the sibling below the verdict,
   verbatim.
4. Close with **Sound**, **Sound with findings** or **Not ready to use** (`REVIEW.md`
   § *The lifecycle* step 3). Record your method beside the findings: what you examined, in
   what order, for which check, each with its exact command or file and line and its result,
   and what you left out and why. The findings are the principal's to decide, after the
   plain-language account the apex requires.
