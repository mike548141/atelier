# Cold pass — `attribscan` decides what counts as a claim and what counts as its evidence (`320/100`) (`160/2140`)

**Status: REVIEWED 2026-12-27 UTC, both acts written — Not ready to use. Act 1 (committed as
`e4df227e` before any deferred reading): 1 MAJOR / 4 MODERATE / 4 minor / 2 notes. After the
reconcile: 1 MAJOR / 3 MODERATE / 7 minor / 2 notes (`AQ1` to `AQ13`). The findings are the
principal's to decide (rule 3); nothing is applied. The held sibling and the review log are
folded in at the end by the orchestrator. Queued 2026-12-20 UTC; run on the review tier (Fable) in
the weekly review drain the principal ordered.**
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
list) are quoted above. The held sibling
(`2026-12-20-1346-attribscan-claim-and-evidence-precision-cold.deferred.md`) was kept outside
the tree while the pass ran and is now folded below the verdict, under *Deferred sibling,
folded below the verdict*. The delta's own text,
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

---

# Verdict, act 1 — the reviewer's own findings (written before any deferred reading)

**Verdict: Not ready to use**, for the MAJOR it names (AQ1). Tally: **1 MAJOR / 4 MODERATE / 4
minor / 2 notes** (AQ1 to AQ11). Written 2026-12-27 UTC by the reviewer; phase 2 not yet run.

What the word covers, so it is not read wider than it is. The delta's **warnings** are good: on
this tree's open paths about four hits in five are real, up from about one in two, and nothing here
argues for going back to the pre-delta check. What is not to be relied on is its **silence**. Of
the hits the delta removed, one in three was a real unquoted attribution, and of the hits its
widened evidence rules cleared, more were cleared by text that has nothing to do with the claim
(12) than by his words or a pointer to them (7). The check turns into a gate on 2027-02-08 with
no edit, so "as it stands" includes that. Whether it should block is the principal's and is not
judged here.

## Provenance (rule 4, V7)

- **Reviewer:** a fresh session started for this pass alone, running as **Fable 5.2, model id
  `claude-fable-5-2`** (read from the session's own environment). On the review tier, the newest
  version, checked at selection by the orchestrator.
- **Spawned by** the per-pass orchestrator, headless session `12143eed` (Opus 5.5, off the review
  tier). It holds the context partition, commits the records, forms no finding and writes no
  severity. It was started by drain session `6c31d9bd-5900-4cce-9a86-bbf09fc0defb`.
- **Barred-set choice, as the orchestrator stated it:** the brief bars the brief-writer
  `12cc1c6f`; queue run `4817868d`, its worker and everything it started or instructed; session
  `d0ca5d24`; and the brief-writer's starter `5ec7b52c`. Neither the orchestrator nor the drain
  session is one of those, nor started or instructed by one; the reviewer was not started or
  instructed by any of them.
- **Approval:** the principal approved this pass as part of the weekly review drain on Mon
  2026-12-28 at about 00:10 NZDT, by typing the review run command with no further words (as the
  orchestrator reported it; his standing form for ordering the weekly drain).
- **Author's non-involvement:** no author session contacted the reviewer. The only messages the
  reviewer received are the spawn prompt below and, in phase 2, the release message.
- **Path placeholders:** in the spawn prompt below each absolute path is replaced by a
  placeholder, as the prompt asked: `<WORKTREE>`, `<REVIEW_LOG>`, `<HELD_COPY>`, and `<SCRATCH>`
  for the session scratchpad path (the prompt named no placeholder for that one; it holds a
  home-derived directory name, so it is replaced too). Nothing else is changed but line wrapping.
- **Review worktree:** `atelier-160-2140-2145` (detached at `101e38b4`), read-only to the
  reviewer except this file.

**The spawn prompt, verbatim** (wrapped; paths as placeholders):

> You are the reviewer for one cold review pass in atelier, a public repo. These instructions are
> your whole task list. When you quote this message in the verdict, replace each absolute path
> with its placeholder: `<WORKTREE>` = `<WORKTREE>` ; `<REVIEW_LOG>` = `<REVIEW_LOG>` ;
> `<HELD_COPY>` = the path I send you at release. Say in the verdict that you did this.
>
> **Who you are and what you review**
> - Item: `atelier:160/2140` (board item
>   `docs/roadmap/160-doctrine-review-owed/2140-rule-4-cold-pass-queued-attribscan-says-what-counts-as-a-claim.md`;
>   you may read its title line only until act 1 is committed, as the brief says).
> - Worktree: `<WORKTREE>`. Use absolute paths and `git -C "<path>"` everywhere; never `cd`.
>   Paths may hold spaces: double-quote every path you put in a shell command. Where the brief's
>   re-run lines use `cd tools &&` or run from the worktree root, get the same effect without
>   `cd` (for example `python3 -m unittest` with `-s`/`-t` arguments or `PYTHONPATH`, or a
>   subshell `( cd "..." && ... )` is also acceptable if nothing else works; say what you used).
> - Brief:
>   `<WORKTREE>/docs/reviews/2026-12-20-1346-attribscan-claim-and-evidence-precision-cold.md`.
>   Read it in full first and follow it, with `docs/method/REVIEW.md` for the verdict's shape.
>
> **Start-up reading**: skip the repo's session-log step, whatever CLAUDE.md's read order says:
> `docs/sessions/` is on the barred list (REVIEW.md rule 2), and the brief says so too. Skip the
> open hand-up PRs step as well (a cold reviewer skips it, per CLAUDE.md).
>
> **Provenance** (put this in the verdict's provenance section)
> - Review tier: Fable, the newest version, checked at selection.
> - You were spawned by the per-pass orchestrator, headless session 12143eed (Opus 5.5, off the
>   review tier). It holds the context partition, commits the records, forms no finding and
>   writes no severity. It was started by drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb.
> - Barred-set choice: the brief bars the brief-writer `12cc1c6f`; queue run `4817868d`, its
>   worker and everything it started or instructed; session `d0ca5d24`; and the brief-writer's
>   starter `5ec7b52c`. Neither the orchestrator nor the drain session is one of those, nor
>   started or instructed by one; you were not started or instructed by any of them.
> - The principal approved this pass as part of the weekly review drain on Mon 2026-12-28 at
>   about 00:10 NZDT, by typing the review run command with no further words (his standing form
>   for ordering the weekly drain).
> - Record in the verdict's provenance what the orchestrator told you: this spawn prompt, the
>   barred-set choice, the release message and any resume message, verbatim (with the path
>   placeholders above) or as an attached file (REVIEW.md rule 4), so a reader can check the
>   orchestrator formed no finding.
>
> **The model you run as**: state in the verdict's provenance the model you find yourself running
> as (its exact id if you can see it). If it is not Fable, stop at once, review nothing, write
> nothing, and tell me so in your reply.
>
> **The partition**: the brief's held-back sibling was removed on purpose and is held outside the
> repo. Never look for it in git history, other checkouts, scratchpads or temp directories. I
> release it to you after act 1 is committed.
>
> **The review log**: a review earns trust only if its method can be checked, so keep a running
> log at `<REVIEW_LOG>` (one path per pass, outside the repo, so it survives a reboot; create the
> file and its directory if absent — it does not exist yet). Log each check and its result, with
> the exact command or file and line; each candidate finding with its evidence and the criterion
> that decides it; each point checked and not raised. Enough for a third party to re-run the
> method and reach the same verdict. No secrets and no live captures in it. Keep the wording to
> checks and evidence. If you are ever revived mid-pass, read your own log first.
>
> **Private while running, open once done**: until act 2 is saved, no other session reads, edits
> or comments on the log or steers the review, except on the principal's order or to stop harm.
> At the fold I append it verbatim to the review under "Review log (reviewer, verbatim; private
> while the pass ran, opened at the fold)" and delete the file. Because it becomes public in this
> repo, keep it free of home paths, private repo names and personal data, as for the verdict.
>
> **What you may write**: the review log, and otherwise only the brief file: act 1 below a `---`
> divider, an updated Status line, the file's own column width (≤ 100), absolute dates from
> `date -u`. Your scratchpad for probes, throwaway repos and samples is a directory you create
> under `<SCRATCH>/reviewer/`; delete what you put there when you finish act 2.
>
> **Live systems**: read-only reads only as the review needs them. A verb of unsure effect counts
> as a write. No live write of any kind: a check that needs one is NOT RUN, with the reason.
> Allowlist fields before printing, since provider reads can carry credentials, and leave no
> captures in scratch.
>
> **Load**: several passes run at once on this machine. Run any test suite under `nice -n 10`,
> one suite at a time, single process (no parallel runners), and prefer the targeted tests a
> finding needs over the whole suite where the brief does not require the whole suite. Check
> `uptime` first, as the brief says.
>
> **The whole review**: do every part the brief and REVIEW.md ask for, in full, in both acts:
> each file read whole where the brief says to read it, each re-run line run, the fresh figures
> sample at the sizes the brief sets. Skip, sample beyond what the brief says, or cut short
> nothing to finish sooner. A part that truly cannot be done is named NOT DONE, with the reason,
> beside the verdict, never left for a reader to infer.
>
> **What you must not do**: commit or push (I commit); open GUI apps; print a secret; write to a
> live system; write to any file in the repo other than the brief.
>
> **Public repo**: refer to orchestrators by session id only; never name or give the path of a
> private repo or a child, never an estate fact, and no home path (use the placeholders). Child
> repos, if you extend the figures to them, are reported by count only.
>
> **How to finish**
> - Act 1 = the brief's phase 1: your findings (prefix `AQ`, confirm it is free), method, verdict
>   and tally, written below a `---` divider in the brief file. Do not read anything on the
>   barred list yet. When act 1 is saved, reply with the verdict, the tally, the brief's path,
>   and the words "ACT 1 SAVED", then stop and wait for my message.
> - I commit act 1 and then send you a release message with the held sibling's path. Only then do
>   act 2 = the brief's phase 2 (open the barred items, then the released sibling; reconcile as
>   the brief says; add any finding formed at reconcile, marked so). Do not fold the sibling's
>   text into the file yourself — I fold it verbatim below the verdict; you reconcile against it.
>   When act 2 is saved in the brief file, reply ending "ACT 2 SAVED".

The prompt holds no question about the delta, no pointer to where the risk lives and no request
about a finding. The release message is recorded in act 2.

## Scope

- **Delta reviewed:** `b43eb0bc` and `68de5a95` on `tools/attribscan.py`,
  `tools/test_attribscan.py` and `tools/README.md`, read body-free through `coldsweep --commit`
  (662 + 10 insertions). `40902b81` is board files only and was not read. All three are ancestors
  of HEAD `101e38b4` (`git merge-base --is-ancestor`, exit 0 each).
- **Later commits met.** The brief found none on the two `.py` paths at `2b4b9c3d`; at
  `101e38b4` there are three: `7ef98da5`, `8f1b44a4`, `90074fc8` (subjects and code diff read, no
  message bodies). They add names beyond ASCII, inline code paired over a paragraph, the
  moved-text rule, `--range pushed` and the symlink skip. `tools/README.md` has 62 later commits;
  within the `attribscan.py` section the later changes are a stamp line (`7ef98da5`), the
  measurement date moved from 2026-12-15 to 2026-12-14 (`aeecc792`), and the plane text. The
  delta's five test classes are byte-identical at HEAD. Findings are against the delta's rules as
  they run at HEAD; every probe was run on the pre-delta scanner (`b43eb0bc^`), the delta's end
  state (`40902b81`) and HEAD side by side, and the delta and HEAD agreed on every row but the
  fenced-quote variant named in AQ1.
- **The registry entry** (`tools/floor.py` 1622 to 1663) is outside the pointer's delta. Read
  whole: it carries no grammar, so the delta left nothing unswept there, and leaving it out hides
  no risk except the one AQ3 names (the default scope is `docs`, and the delta silently takes
  `docs/decisions` out of it).
- **Exposure, disclosed.** (1) The brief told me to read the current files whole; the later
  commits put `160/1330 AT3` to `AT15` labels and a `RepairsOf1330Test` class in them, so I saw
  the prior pass's finding prefix, nine of its ids and what each repair does before act 1. I
  read no verdict text. (2) The `coldsweep` sweep printed one-line excerpts from six unbarred
  board items and five census files; none is an account of this delta. (3) Windows read for the
  figures came from unbarred board items and doctrine files only. (4) My harness loaded
  user-level instruction files holding private context this verdict does not carry.
- **Non-goals kept:** whether the check blocks on 2027-02-08; the `160/1330` findings (phase 2);
  `320/080` and the other `320/100` entries. No non-goal fences off a risk I found.

## Method, in order

Every check, command and result is in the review log, folded below this verdict. In short:

1. `uptime` (load 30 at the start, above 600 at its worst), model check, HEAD pinned, the brief
   and `REVIEW.md` read whole.
2. The two delta commits read body-free; the current scanner, its tests and the README section
   read whole; scratch copies made of the pre-delta and delta-end scanners beside today's
   helpers.
3. The re-run lines (below).
4. My own assumptions named (R1 to R8, below), before any probe.
5. Probes through `scan_text` on three scanners side by side: A1 (32 invented attributions with
   unrelated evidence-shaped text), A2 (51 real claims sharing a narrowing rule's surface), A3
   (naming shapes), quote and fence shapes.
6. A mutation run: 205 single-rule mutants against the text test classes, the selftest and the
   plane tests' fixture texts.
7. The `--staged` plane in 15 throwaway repositories with the date patched to the blocking date.
8. Timing of five crafted inputs at doubling sizes (CPU seconds), before and after the delta.
9. The figures: three whole-tree runs, the set difference, each removed hit classed by the rule
   that removed it, and a seeded read of 99 current hits and 60 removed hits with four lines
   either side; then all 16 pre-delta hits under `docs/decisions`.
10. README and docstring against the code; the mirror-site sweep; the doctrine the check sits
    beside; privacy of the example text; V1 to V7.

**Re-run lines** (2026-12-27 UTC, HEAD `101e38b4`, Python 3.14.6; no `cd`: `PYTHONPATH` set to
the worktree's `tools` in place of `cd tools`, absolute paths elsewhere):

| line | result |
|---|---|
| `git merge-base --is-ancestor` x 3 | exit 0, 0, 0 |
| `python3 -m unittest test_attribscan` | `Ran 75 tests ... OK`, exit 0 |
| the delta-end test file on the delta-end scanner | `Ran 63 tests ... OK`, exit 0 |
| `python3 tools/attribscan.py --selftest` | `selftest OK — attribscan`, exit 0 |
| `python3 tools/checklist.py ... --commit` x 3 | exit 0; V1 to V7, 0 local lines, 4 sections |

So the suite's count in claim 10 (63) holds at the delta's end, and nothing is red.

## My load-bearing assumptions (lens 1), and what became of each

- **R1.** Nearness is relevance: anything evidence-shaped in the window is about the claim.
  *False on real records (AQ1).*
- **R2.** The sentence splitter is right, since every claim rule reads "its sentence". *Mostly;
  it splits at abbreviations (AQ2).*
- **R3.** What the narrowing drops is not a claim. *15% of a sample of it was (AQ2).*
- **R4.** The figures are out-of-sample. *Cannot be told from the delta (AQ5; phase 2).*
- **R5.** Whole-tree history predicts the gate, which reads lines that agents write knowing the
  check is there. *Not testable here; named as a risk in AQ1.*
- **R6.** A decision record needs no check. *7 of its 16 old hits are bare attributions (AQ3).*
- **R7.** Recall "of the old scanner's" stands in for recall. *It cannot see what neither
  grammar reads (AQ5).*
- **R8.** The floor hands the scanner the scope and plane the README describes. *Holds (A8).*

## The brief's assumptions A1 to A8

- **A1: damaged.** Constructed: the pre-delta scanner cleared 16 of 32 invented attributions
  that sit beside unrelated evidence-shaped text; the delta clears 32 of 32. Measured: 12 of the
  22 sampled hits that the widened rules cleared are false clears. AQ1.
- **A2: damaged in construction, mostly sound on this tree's records.** 43 of 51 constructed
  real claims are dropped. In the sample, 23 of 33 narrowing removals were right and 5 were real
  claims. AQ2.
- **A3: behaves as the README says**, at a cost. A `he` who is someone else, `code owner` and
  another person's name are all read as claims (a false hit, never a miss). His name in the
  previous sentence, or in a heading above a list of `- ruled: ...` items, makes no claim, as
  "its own sentence" says. Not as the README says: a name of two letters, a hyphenated name and
  `Name has since ruled` are not read. AQ2.
- **A4: unbounded, as the brief put it.** Any directory named `decisions`, at any depth, in any
  repository; `docs/Decisions` is read (case-sensitive). AQ3.
- **A5: damaged.** 138 of 205 mutants survive; four whole rules have no test either way. AQ4.
- **A6: precision reproduces or better; recall does not; the method is too thin for the weight.**
  AQ5.
- **A7: damaged.** The docstring is still the first build's; the README differs from the code in
  seven places. AQ7.
- **A8: holds**, with two edges: the allow marker's reach widened with the block (AQ9), and an
  exempt file is reported as read and clean (AQ3). By diff, `b43eb0bc` has no hunk in the plane
  functions, `render`, `_main`, the date constant or the marker pattern.

## Claims 1 to 12

1. Holds as coded. "A date" means only `ruled DATE` or `ruled on DATE`, ISO, directly after
   the word, and the adjective and pending tests run before it (AQ2).
2. Holds. A name needs three letters and no hyphen. 74 of the 76 stop words have no test (AQ4).
3. Holds as coded, and over-reaches: the adjective tests fire on the verb too (AQ2).
4. Holds, except `until it is ruled`, which no pending pattern matches (AQ7). The patterns are
   wider than the list.
5. Holds: any `decisions` path component, case-sensitive (AQ3).
6. Holds: 8, 3 and 6 are the constants. "After a line ending in a colon" is the window's last
   line, not the claim's. `COLON_REACH` has no test (AQ4).
7. Holds as coded. Two scare quotes near each other clear, and the odd-count rule is
   paragraph-wide, uncapped and untested (AQ1, AQ4).
8. Holds as coded. Five shapes are missing from the README (AQ7); nine citation shapes, old and
   new, have no live test (AQ4).
9. Holds. "X's, not his" also clears a plain statement of ownership (AQ1).
10. **False as stated** (AQ4). The count, 63, is right.
11. Precision: not contradicted (mine is higher). Recall: mine is lower. Limits: only the loud
    direction is stated (AQ5).
12. Holds for the planes, the date, the exit codes and the marker's grammar. The marker's reach
    changed (AQ9).

## The figures (A6, claim 11)

**Method.** Seed `2140272148`, used as `random.Random("2140272148:<which>:open")` over the
sorted population. Three whole-tree runs over this worktree, read-only: the pre-delta scanner
(`git show b43eb0bc^:tools/attribscan.py`, **run against today's helper modules**
`allowmarker`, `filewalk` and `report`), the delta's end state, and HEAD. Each window is the hit
line and four lines either side. One reader, one read. Criterion, fixed before reading: a hit is
**real** when the line says the principal ruled, directed or instructed something as a thing
that happened, and nothing in the window quotes his words on that matter, points at where they
live, or says it is an agent's call. **Unsure** is kept apart and every figure is given both
ways. Intervals are Wilson 95%.

**The bar forced a departure, disclosed.** Most hits sit in paths rule 2 bars until phase 2
(the session log, prior verdicts, the `160` and `990` board sections, the `320/100` item, the
changelog): 221 of 320 current hits and 580 of 722 removed hits. A window read there is a read
of barred text. So act 1 read **all 99** current hits in the open paths (one short of the
brief's 100) and a seeded **60 of the 142** open removed hits. The barred-path hits are sampled
in act 2 and reported beside these.

| | pre-delta | delta end | HEAD |
|---|---|---|---|
| findings, whole tree (1,891 files) | 1,040 | 319 | 320 |

Kept 318, removed 722 (69% of the old hits), new 2. Removed, by the rule that removed it: not a
claim now 544, cleared by evidence 162, under `decisions/` 16.

**Current hits, open paths (99 read):** real 78, not real 10, unsure 11. Precision 79% with
every unsure counted not real, 90% with every unsure counted real (as a sample: 70% to 86%, and
82% to 94%). The 10 not real: six are not attributions (a generic use, a done-criterion, an
adjective, a label, `Owed: the principal's ruling`), four have his words or a pointer in the
window that the scanner did not recognise. All 11 unsure are one class: the attribution names a
document or section in prose and I did not open it.

**Removed hits, open paths (60 of 142 read):**

| removed because | read | rightly removed | real | unsure |
|---|---|---|---|---|
| not a claim now | 33 | 23 | 5 (false miss) | 5 |
| cleared by evidence | 22 | 8 | **12 (false clear)** | 2 |
| under `decisions/` | 5 | 2 | 3 (false miss) | 0 |
| all | 60 | 33 | 20 | 7 |

- **Share of removed hits that were real: 20 of 60, 33% (23% to 46%)**; 45% (33% to 58%) with
  every unsure counted real.
- **Of the hits the widened evidence rules cleared, 12 of 22 were false clears: 55% (35% to
  73%).** Seven of 22 were rightly cleared.
- Scaled to the open paths: about 47 removed real hits (32 to 65) beside 78 kept real ones. So
  the share of the old scanner's real hits still found is **62% (54% to 71%)**, and the old
  scanner's precision on the same paths was about 52% against the new one's 79%.

**Against the README.** "About two hits in three are real": mine is higher here, so the
precision figure is not an overclaim on this tree. "About three real claims in four of the old
scanner's are still found": mine is 62%, and three in four lies outside my interval. The
populations differ (the README says "the local repositories"; mine is this tree's open paths),
so this is a second measurement that disagrees, not a refutation. The fleet was not re-measured
(NOT RUN, below).

## Findings

Each carries its class under `REVIEW.md` § *When a finding is fixed before use*: an **issue**
where the failure is shown happening, a **risk** otherwise. The findings are the principal's to
decide (rule 3); nothing is applied by this pass.

### AQ1 — MAJOR — the widened evidence rules clear a claim on text that is not about it

*Class: issue, shown on real records; also the silent kind.*

**What.** The delta reads evidence across 8 lines either side in a list item, across a blank
line after a colon or a heading, and through new citation and quotation shapes (four the owed
list asked for, nine it did not). Nothing
ties what it finds to the claim. On this tree's real records that clears more attributions
wrongly than rightly.

**Evidence.**
- *Measured.* 12 of 22 sampled cleared hits are false clears (55%, 35% to 73%); 7 are right.
  What cleared the twelve: another party's quoted phrase 4 to 8 lines away in the same list
  item (six: R1, R14, R22, R26, R46, R49); a quotation of the board's own output (R15); an odd
  count of quote marks in an 18-line paragraph (R40); the string quotes of a JSON example
  inside a fenced code block (R11); the word `transcript`, in an item about capturing a
  webinar's transcripts (R57); a `>` blockquote of doctrine text (R58); and `ADR` later in the
  claim's own sentence, where an ADR is one of five surfaces to be re-worded (R59).
- *One of them is in the apex.* `docs/method/00-APEX.md` line 216, an attribution with a date
  and no words of his, is now cleared by a two-word quotation about an SSH key six lines
  further down the same item.
- *The same claim, flagged here and cleared there.* One ruling is stated three times in one
  board item: twice it is flagged (C33, C40), once it is cleared by an unrelated quotation 8
  lines below (R49). Another is flagged at one line (C45) and cleared at another by
  `transcript` (R57). The outcome follows the neighbours, not the claim.
- *Constructed* (`scan_text`, three scanners): 32 invented attributions, each beside one piece
  of unrelated text. The pre-delta scanner cleared 16; the delta clears all 32. The sixteen
  only the delta clears: a three-and-four-digit number pair (`120/4500`, `250/1000 requests`),
  a `(:12-34)` line reference, `docs/reviews/` and `docs/roadmap/320-x/` as the object of the
  sentence, a stray inch mark (`27"`), one unpaired curly quote, `by selection from nothing at
  all`, `session cleanup-2`, `ADR` and `ADRs` as the thing ruled on, `RULINGS`, "memory" before
  a code span, `[[todo]]`, `feedback_loop`, and `the client's, not his`.
- *On the gate.* In throwaway repositories with the date patched to 2027-02-08, `--staged`
  exits 0 ("clean") for an invented claim whose only neighbour is an unrelated board id on an
  old, unchanged line; for one added 8 lines below an old quoted error message; for one with a
  stray inch mark; for one with "by selection from the list". The control exits 1.
- *Shapes within the shapes.* (a) The odd-count rule reads the whole paragraph, which has no
  cap: a stray inch mark 30 lines down clears the claim. (b) The "two words" arm of
  `_QUOTE_RX` matches the span between two quoted strings (`the "x" and "y" flags` yields
  `" and "`), so two scare quotes clear where one does not; a table cell, a Markdown link title
  and an HTML attribute value clear too. (c) Fenced lines are skipped as claims and still read
  as evidence: a board id or a `>` line inside a fence clears the claim above it (true before
  the delta; reached further by it). At HEAD the string quotes in a fence clear as well; that
  variant is the later commit `7ef98da5`, outside this delta, and is the one place where the
  delta and HEAD differ. (d) One piece of evidence clears every claim in its block.
- *Beyond the owed list.* The owed list asked for four citation shapes. Nine more clearing
  shapes landed (session name, board item path, `feedback_`, `[[...]]`, "memory" and a code
  span, "by selection from", `(:N-M)`, `RULINGS`, "X's, not his"), plus the short-quote cue,
  the odd-count rule and the heading reach. Five are not in the README (AQ7), and five of the
  new shapes have no live test (AQ4).

**Why it is the MAJOR.** The brief names the false clear as the worse failure, and it is the
incident the check exists for: a green read as proof. The delta's A1 claim was that widening
clears more supported claims without clearing materially more invented ones. On a seeded read
of real records it cleared more unsupported ones than supported ones. It fails silent, and it
grows with use: agents who see the warnings learn the cheapest clear, and the cheapest clear is
now any board id, path or two-word quotation within 8 lines (R5).

**Counselled fix.** Tie evidence to the claim instead of to the neighbourhood. (1) A citation
counts in the claim's own sentence or its parenthesis, nowhere else; bare words (`transcript`,
`ADR`, `RULINGS`, "by selection from") count only there and only as a pointer, never as the
thing ruled on. (2) A quotation or blockquote counts when the claim's sentence introduces it (a
colon, or a cue such as "in his words", "verbatim", "his answer") and it starts on that line or
the next lines; the list-item and colon reach is kept for that case alone. (3) Drop the
odd-count rule, or keep it only for a quotation that opens in the claim's own sentence. (4)
Never read a fenced line as evidence. (5) Make the quote pattern pair its marks. (6) One piece
of evidence clears one claim. Then re-measure with false clears counted (AQ5).

**Security marks** (the check is an integrity control on records of authority; a cheap false
clear is a way round it). Severity: moderate. Recurrence-prevention: keep a standing fixture
set of invented attributions beside unrelated evidence (the 32 here are a start) that must all
stay flagged, and make every future measure report the false-clear rate as a figure of its own.

### AQ2 — MODERATE — the narrowing drops real claims, the incident's own form among them

*Class: issue where measured, risk where constructed.*

**Measured.** 5 of 33 sampled "not a claim now" removals are real claims (15%, 7% to 31%); 5
more are unsure; 23 were rightly removed. All five are dated label forms the dated rule does
not reach, because it needs the date directly after the word: `RULED + APPLIED 2026-08-02`
(twice), `RULED AND BUILT 2026-07-28 — Mike chose B`, `ruled blocking 2026-08-04`, `were ruled
and applied 2026-07-27`. The pending and negated removals I read were all right.

**Constructed.** 43 of 51 real past-tense claims that share a rule's surface are dropped (the
pre-delta scanner flags all 51). The ones a record would plausibly hold:
- The incident's own dated form behind a common word. `..., as ruled 2026-08-23.` and `as ruled
  on 2026-08-23` (the `as` test runs before the dated test, lines 543 and 545); `until he ruled
  2026-08-23`; `Check if he ruled 2026-08-23`. On the gate: exit 0.
- The label forms a board uses: `Ruled (2026-08-23): ...`, `**Ruled** 2026-08-23`, `**Ruled:**
  2026-08-23`, `Ruled: 2026-08-23`, `RULED — 2026-08-23`, `ruled, 2026-08-23`, `ruled 23 August
  2026`, `- [x] ruled`.
- A ruling that forbids. `The owner's ruling did not allow the port-forward.` and `His
  instruction doesn't allow deleting the branch.` are dropped by the after-negation pattern
  (line 194), which was written for "a reason his ruling never covered". Also `His ruling asked
  for a proxy only`, `blocked by his ruling of 2026-08-23`, `Without his ruling of 2026-08-23`,
  `See the log for his ruling on ports`, `When asked he directed the run to delete the logs`.
- The word as a verb before a listed noun: `He ruled exceptions need his word`, `He ruled scope
  creep unacceptable`, `Mike ruled default deny` (`_ADJ_AFTER_RULED_RX` does not ask for an
  article before the word). A number before it: `The owner on 2026-08-23 ruled the port closed`,
  `all three ruled by him`.
- Naming: a two-letter or hyphenated name, `Name, after reading the brief, ruled`, `Name has
  since ruled`, `Name (2026-08-23) ruled`, and two sentences the splitter cuts at an
  abbreviation (`(see para. 3) ruled`, `on 3 Aug. 2026 ruled`). An adopter whose principal has a
  two-letter name gets no name rule at all.

**Counselled fix.** Run the dated test first, and let a date anywhere in the claim's sentence
count beside `ruled`. Keep the adjective-after test only where an article or determiner
precedes the word; drop `\d+` from the adjective-before list. Narrow the after-negation pattern
to forms that deny a ruling exists (`never came`, `was not given`), not ones that state what it
forbade. Give `for his ruling` the pending reading only after a pending verb. Each change with
a both-ways test (AQ4).

### AQ3 — MODERATE — decision records are never read, and a `decisions/` path is evidence

*Class: issue, shown by probe; the silent kind.*

**What.** `_is_decision_record` returns no findings for any file with a `decisions` path
component, and `_CITATION_RX` accepts `decisions/` anywhere in the window. So a claim can cite
a decision record, and the decision record is never asked for his words. The chain of evidence
ends in an unchecked file.

**Evidence.**
- All 16 pre-delta hits under `docs/decisions` read: 7 are attributions with no words of his in
  the window (for example `Mike then ruled the running number carries no meaning`, a heading
  `Addendum (2026-07-13, same day — Mike's ruling)`, `which Mike ruled for on 2026-08-09`); 2
  unsure; 7 not real.
- The house's own census names this place as the weak one: row `REC18` (the 2026-11-16 record
  census, line 101) records acceptance of an ADR by the principal as "directive-only", with the
  visible failure "a status flip to accepted with no citation of him".
- On the gate, with the date patched: an invented claim in `docs/decisions/0009-x.md` exits 0;
  in `docs/clients/decisions/call-notes.md`, exits 0; in `docs/Decisions/x.md`, exits 1; a claim
  in `docs/b.md` that cites `docs/decisions/0009-x.md` exits 0.
- It is silent. A tree whose only file is a decision record with two bare attributions prints
  `✓ attribscan clean — no attribution to the principal without his words (1 file(s) read).`
  and `coverage: 1 file(s) opened · 4 line(s) read`; the JSON says `scanned_nothing: false`.
- The README states the rule and its reason ("the record of the decision"). It does not say
  that the reason holds only if the record carries his words.

**Counselled fix.** The owed list asked for this exemption, so the question goes to the
principal with the trade stated: 9 of 16 old hits there were noise or unsure, 7 were the form
the check exists for. My counsel is to read decision records like any other file, and let the
tightened evidence rules of AQ1 clear the ones that cite him. If the exemption is kept: bound
it to the repository's own decision directory, not to a name at any depth; print how many files
it exempted and leave them out of the coverage count; and say in the README what it gives up.

### AQ4 — MODERATE — claim 10 is false: most rules are not held by any test

*Class: issue.*

**Evidence** (205 single-rule mutants against HEAD's text test classes, the selftest and the
24 fixture texts the plane tests write; baseline clean; 67 killed, 138 survive):
- Whole rules no test reds on when removed: `_ADJ_BEFORE_RULED_RX` (all of it: the three
  fixtures that look like its tests are all caught by the adjective-after list as well); the
  odd-count rule (`_quote_crosses_edge` stubbed to false: survives); the order of the tests in
  `_is_claim` (dated test moved first: survives); the value of `COLON_REACH` (1, 5, 7 and 60
  all survive).
- Boundaries not pinned: `ITEM_REACH` 7, 9 and 18 survive (only 3 and 300 are killed);
  `WINDOW` 2 and 4 survive; either arm of `_QUOTE_RX` alone survives.
- Citation shapes whose removal survives: `ADR` and a number, `sessions/`, `transcript`,
  `session` and a hex id, `feedback_`, `[[...]]`, "memory" and a code span, "by selection
  from", `(:N-M)`.
- **Eight assertions went vacuous in this delta.** All five texts of
  `DetectorTest.test_a_citation_clears_it` (`Ruled: see ADR 0005.` and four more), two of the
  three in `test_a_demotion_clears_it` and one in `test_a_quotation_nearby_clears_it` have no
  principal word, so since the delta they are not claims at all and assert 0 findings whatever
  the evidence rules do. The delta changed their neighbours to `He ruled` and left these. That
  is why four pre-delta citation shapes now survive removal.
- Lists: 74 of the 76 stop words, 22 of the 27 pending-before alternatives, 8 of the 11
  before-`ruled` alternatives, 14 of the 15 adjective-after words, and each of the 11 cue words
  can be removed singly with nothing red.

**Why it matters here.** About thirty patterns decide a gate, and the suite would stay green
through the loss of most of them or through the order change that decides the incident's own
form (AQ2).

**Counselled fix.** For each rule, one text it must drop and one it must keep, chosen so no
other rule catches either. Restore the eight vacuous fixtures to live claims. Pin each constant
at its boundary. Recurrence-prevention: keep the mutation run as a test that fails when a named
whole rule survives removal.

### AQ5 — MODERATE — the README's figures cannot carry the decision that is to rest on them

*Class: issue.*

- **No n, no interval, no criterion, no population.** "About two hits in three" and "about
  three real claims in four" are all the README gives; the counts are in a board item. A reader
  deciding whether the check may block cannot tell a sample of 30 from one of 300.
- **The recall figure does not reproduce on this tree**: 62% (54% to 71%) against three in four
  (a different population; see *The figures*).
- **The measure has no column for the worse failure.** A claim cleared by unrelated text and a
  claim narrowed away are both simply "not found". The false-clear rate, 55% of what the
  evidence rules cleared here, is nowhere.
- **Only the loud direction is in the stated limits.** "It still misses a claim whose only
  evidence sits more than a block away, and flags one whose evidence is a document name or a
  section it cannot recognise": both are cases where it flags a supported claim. (The first is
  worded as a miss and describes a claim it flags.) Neither silent direction is stated: what it
  clears on unrelated text, what real forms it no longer reads.
- **One reader, one read.** In my own read 11 of 99 hits turned on one judgement (is a named
  document a pointer to his words?), which moves precision from 79% to 90%.
- **Recall "of the old scanner's" is not recall** (R7): forms neither grammar reads (`He
  approved`, `The owner decided`, `his decision`, `Name's instruction`) are outside both.

**Counselled fix.** State in the README, beside each figure: the date, the population, n, the
interval and the criterion in one line. Report three figures, not two: precision of what it
flags; the share of narrowed-away hits that were real; the share of evidence-cleared hits that
were real. Re-measure after AQ1 and AQ2, and say whether the sample was drawn before or after
the rules were tuned on that population (R4; I could not tell from the delta).

### AQ6 — minor — the delta made the scan quadratic on four input shapes

*Class: issue; security (CWE-1333, CWE-407).*

CPU seconds, pre-delta against HEAD (the delta's end state matches HEAD):

- A claim line, then one 62 KiB line (a quote mark, a run of short words, one curly-quoted
  word, a quote mark): 0.08 before, **91** at HEAD.
- A 109 KiB line of capitalised words ending in `ly`, then `x ruled y.`: 0.12 before, **72**.
- One paragraph of 2,000 claim lines (21 KiB): 0.12 before, **26**.
- One list item of 2,000 claim lines (25 KiB): 0.15 before, **35**.
- 8,000 one-line paragraphs of a claim with no heading (93 KiB): 0.25 before, **48**.

Each HEAD series quadruples when the size doubles; the pre-delta scanner is linear in all five.
Causes: `_QUOTE_RX`'s second arm (whitespace is inside the class on both sides of `\s`);
`_NAME_BEFORE_RX` (the `\w+ly` adverb also matches what the name group matches, tried from
every capital); `_first_claim` re-joins the whole uncapped paragraph for each candidate line;
`_item_range` walks back to the nearest heading or list item for every claim line (at indent 0
its stop never fires). Ordinary files are unaffected: this whole tree takes 15 s against 10 s.

**Reach.** A tracked `.md` file a pull request can add, read on the CI plane: a file of about
1 MiB in the first shape would hold a floor job for hours (extrapolated, not run). Severity:
low (a stalled job, no disclosure or bypass). **Recurrence-prevention:** a timing fixture in
the suite for each shape at a fixed size, and bounded work per claim (a capped paragraph for
sentence-finding; item ranges computed once per file). Under `REVIEW.md` lens 4 a confirmed
security finding in shipped tooling also routes to `SECURITY.md`'s private path; this verdict
is public on push, which is the principal's to weigh.

### AQ7 — minor — the docstring was not swept, and the README differs from the code

*Class: issue (V3, V5).*

- The module docstring's `WHAT COUNTS` (lines 20 to 31) is untouched by the delta: "at most
  three either side", the first build's five citation shapes, and no word of the principal-word
  rule, the pending rule, the exemption, the 8 and 6 line reaches or any new shape. Since
  `7ef98da5` the README calls itself "A copy of the docstring's WHAT COUNTS ... which is the
  source"; the docstring does not hold that text. (That line is a later commit's; the stale
  docstring is the delta's.)
- README against code: (1) four principal words listed, six in code; (2) the stop list of 76
  words and the three-letter, no-hyphen rule for a name are not mentioned; (3) `"as ruled"` and
  `"the ruled wording"` are described as bare uses, but the tests fire on a named or dated
  sentence too; (4) `until it is ruled` is listed as a pending form and no pattern matches it
  (`His plan waits until it is ruled.` is flagged); (5) "a quotation left open at the block's
  edge" is in code an odd count anywhere in the paragraph, however long; (6) five accepted
  citation shapes are absent (board item path, "memory" and a code span, "by selection from",
  `(:N-M)`, `RULINGS`); (7) "after a line ending in a colon" is the window's last line, not the
  claim's.

**Counselled fix.** One home for the grammar (the docstring, as the stamp says), the README a
stamped copy, both corrected on the seven points.

### AQ8 — minor — "by selection from" clears a pick written as a ruling

*Class: risk (V5): the doctrine forbids the form the check now passes.*

`docs/method/COMMUNICATION.md` (lines 367 to 398) holds that a pick from options a session
wrote is an answer, not a ruling, and says: "A pick is never written as "ruled"." The delta
makes "by selection from" evidence, and `test_not_his_demotes` pins `Ngaio ruled 2026-10-17 (by
selection from a structured question; the wording is the option's, not his)` at no findings.
So the form the doctrine rules out for new records is the form the check now passes. Four of
the real hits I read are picks written as rulings (C3, C11, C86, C89); they are still flagged
only because they do not use those three words. Old records are history; the gate reads new
lines. **Counsel:** drop the shape as evidence for `ruled`, or have the check say what the
doctrine says ("a pick is an answer; write it as one"). It touches `COMMUNICATION.md`, so it is
the principal's call.

### AQ9 — minor — the allow marker's reach widened with the block

*Class: issue.*

The marker exempts "the line or its block", and the block is now up to 8 lines either side in a
list item, plus 6 after a colon. Probe: a reasoned marker on an item's first line and a second,
different claim 8 lines down: flagged before the delta, exempt after; on the gate, exit 0.
Claim 12 ("unchanged") holds for the marker's grammar, not its reach. **Counsel:** the marker
covers the claim's own line or sentence, whatever the evidence window is.

### AQ10 — note — three example names remain in pushed history

`68de5a95` replaced three example names in the delta paths with generic ones. The tree is
clean: the tests and README now name only an invented person and the author's first name, which
is on the closed list. The three names remain in `b43eb0bc`, which is on `origin/main`. Two are
named openly as children in `docs/method/` or `CLAUDE.md`; the third stands in no method or
tool text as a repository name, and I cannot tell from the tree whether it is private. It
already stood in another README section before this delta. History cannot be retracted; this
is for the principal to know, by class, and nothing is counselled beyond that.

### AQ11 — note — the brief's figures instruction and rule 2 cannot both hold in phase 1

The brief sets the re-measure in phase 1, over this tree, at 100 and 50 windows. Two thirds of
the hits sit in paths the same brief bars until phase 2. I read the open paths in act 1 and
left the rest to act 2. A future brief for a record-reading scanner should say which
population phase 1 samples. Also stale by a week: the brief's "no later commits on the delta
paths" (three since). Neither changed a finding.

## The four lenses

1. **Approach and assumptions.** A surface grammar can do the first half of this job, finding
   the attribution; this delta does that half better (precision about 52% to 79% here). It
   cannot do the second half, judging that nearby text is evidence for this claim, by
   proximity alone, and the delta leaned harder on proximity (AQ1). So it moved toward fit to
   block on the visible failure and away on the invisible one. On the trade: of every three
   hits it removed, two were noise and one was real, and most of the real ones were lost on the
   evidence side, the side the brief calls worse. The owed list, rule by rule: the principal
   word, right in principle, with a dated exception too narrow (AQ2); pending and negated,
   right on the records, over-wide in its patterns (AQ2); the wider window, wrong as built
   (AQ1); the four citation shapes, sound as shapes and unsafe without a tie to the claim
   (AQ1); the `decisions` exemption, wrong in my judgement and the principal's to weigh (AQ3).
2. **Correctness and quality.** Claims 1 to 12 above. Nothing is red; one claim is false (10);
   the figures claim more than they show (AQ5).
3. **Completeness and harvest.** The owed list against what landed: all five rules landed, with
   nine clearing shapes and four rules beyond it (AQ1). "Re-measure on a fresh sample" landed as
   two unqualified figures (AQ5). "Probe the fleet by exit code": nothing in the delta paths
   shows it; checked in phase 2. Sibling scanners: no shared list, paragraph or sentence helper
   existed to reuse; the fence and inline-code patterns were already repeated before the delta.
   Not raised. Mirror sites: the docstring was missed (AQ7); the registry entry and the one
   sentence in `PROPAGATION.md` carry no grammar; the census rows are dated records.
4. **Security and privacy.** Design altitude: AQ1 and AQ3 (how an agent meaning no harm writes
   a sentence that clears), AQ9 (the marker). Checked against CWE-1333 and CWE-407 (AQ6) and
   input handling as OWASP ASVS V5 frames it: the scanner's inputs are file text and file
   names. Code altitude: no `shell=True`, `os.system` or `os.popen` in the scanner or its four
   helpers; every `git` call is an argument list; the delta touches no subprocess call; file
   names holding `$(...)`, backticks and a leading dash were staged and read normally, and
   nothing was executed. Not raised. `/security-review`: **not run**, discharged with grounds:
   it reads the session's pending diff, the delta is landed and the tree was clean, and the
   only file pending after act 1 is this brief, which must never be scanned. Privacy: AQ10.

## The standing checklist

- **V1** (no claim stronger than its evidence): claim 10 (AQ4); the figures and the stated
  limits (AQ5); "clean ... 1 file(s) read" for an exempt file (AQ3).
- **V2** (re-run every recorded proof): the suite, the selftest and the checklist re-run, all
  exit 0; the figures re-measured on the open paths (above), the barred paths in phase 2.
- **V3** (mirror sites): the docstring was not swept (AQ7). No template, skill or child-facing
  text states the grammar.
- **V4** (one fact, one home): the grammar has two homes that disagree, and the stamp names the
  stale one as the source (AQ7). The figures' counts live in a board item and the README
  carries the rounded words (AQ5).
- **V5** (no contradiction): README against code, seven points (AQ7); the check against
  `COMMUNICATION.md` (AQ8). Cross-references checked for the rule they reach: the README's
  "counts in board `320/100`" is barred until phase 2 and is checked there; `COMMUNICATION.md`
  367 to 398 does hold the rule AQ8 cites; `REC18` does hold the text AQ3 cites.
- **V6** (security and privacy): lens 4 above.
- **V7** (spawn provenance): in the brief and in *Provenance* above.

## Not done, not run, and left out

- **Kept-hit sample: 99 of the 100 the brief sets**, because the rest of the population is in
  barred paths. Completed in act 2 from those paths.
- **Barred-path hits** (221 current, 580 removed): not read in act 1, by rule 2. Sampled in
  act 2.
- **The fleet extension** the brief permits: NOT RUN. Two whole-tree runs over every sibling
  repository at a load average above 500 would have starved the other passes. So the README's
  "local repositories" population was not re-measured.
- **`/security-review`:** not run, with grounds (lens 4).
- **The whole of `test_floor`:** not run; the brief does not ask for it. Its two `attribscan`
  tests and the marker test in `test_ignore_deferments` were run: OK.
- **Mutation method, changed mid-run:** survivors were first to be re-run against the whole
  test module with its git fixtures. Under load that made no progress in ten minutes and I
  stopped it. Survivors were instead checked against the 24 texts those plane tests write,
  which is what the plane tests assert on. One survivor is an equivalent mutant and is not
  counted against the tests.
- **`40902b81`**, the builder's counts in `320/100`, every commit body, the prior verdict and
  the held sibling: unread, as barred. Phase 2.

## Follow-up checklist (for the decision; nothing here is applied)

- [ ] AQ1: tie evidence to the claim; drop or bound the odd-count rule; no fenced evidence;
      pair the quote marks; one clear per claim; a standing false-clear fixture set.
- [ ] AQ2: dated test first, and a date anywhere in the sentence; narrow the adjective and
      after-negation patterns; names.
- [ ] AQ3: the principal weighs the `decisions` exemption with the 7-of-16 figure in front of
      him; if kept, bounded and reported.
- [ ] AQ4: a both-ways test per rule; restore the eight vacuous fixtures; pin the constants;
      keep the mutation run.
- [ ] AQ5: n, interval, criterion and population beside each figure; a false-clear figure;
      re-measure after AQ1 and AQ2.
- [ ] AQ6: bounded work per claim; timing fixtures; the `SECURITY.md` route weighed.
- [ ] AQ7: one home for the grammar; the seven README points.
- [ ] AQ8: the principal's call on "by selection from".
- [ ] AQ9: the marker covers the claim's line.
- [ ] AQ10, AQ11: for the principal to know; nothing owed by the delta.

## Reconcile — act 2 (2026-12-27 UTC, after act 1 was committed as `e4df227e`)

**Verdict restated: Not ready to use**, for AQ1. **Tally after the reconcile: 1 MAJOR / 3
MODERATE / 7 minor / 2 notes** (AQ1 to AQ13). The act-1 text above is unrevised. Three things
moved, each marked below: AQ1's measured reach is narrower than act 1 could see (it is a
live-board and doctrine failure, not a record-store one); AQ5 falls from MODERATE to minor,
because the board item holds what I said the README lacked; AQ10 rises from note to minor on
the author's own words. Two findings are formed here (AQ12, AQ13).

### Provenance, continued

**The release message, verbatim** (wrapped; paths as placeholders, as in the spawn prompt):

> Act 1 is committed and landed on the mainline as e4df227e. Act 2 may start now. Act 2 may read
> the one held file at `<HELD_COPY>` (the held copy; quote it as `<HELD_COPY>`) and the items the
> brief bars until phase 2. Do the brief's phase 2 in full: open the barred items (the 160/1330
> verdict among them), then the held copy, and reconcile as the brief says. Mark any finding
> formed at reconcile as such. Read the held copy in place; do not copy it into the repo or fold
> its text into the brief, because I fold it verbatim below the verdict. Kept-hit samples that
> act 1 left for act 2 because they sit in barred paths may now be read, as your act 1 said. Put
> this release message in the verdict's provenance verbatim, with each absolute path replaced by
> its named placeholder (`<HELD_COPY>`, and `<WORKTREE>`/`<REVIEW_LOG>` as in the spawn prompt).
> The rest of the spawn prompt still holds: write only the brief file and the review log, and do
> not commit. When act 2 is saved in the brief file, reply ending "ACT 2 SAVED".

It holds no question about the delta and asks for no change to a finding. No resume message was
sent. No author session contacted the reviewer in either act.

**Opened in act 2, in this order:** the pointer `160/2140` whole; the item `320/100` whole; the
message bodies of `b43eb0bc`, `68de5a95` and `40902b81`; the changelog entry of 2026-12-14; the
`160/1330` pointer and its verdict (act 1, findings AT1 to AT15, reconcile, AT16); the two
passages of `420/060` that place AT1; the builder's session record (the lines that name the
scanner) and the brief-writer's (whole); the barred-path windows for the figures; the held copy
last, read in place at `<HELD_COPY>`.

### The figures, completed from the barred paths

Same seed, same criterion, same reader. Read in act 2: 40 of the 221 current hits in barred
paths, 40 of the 580 removed hits there, and a further 24 of the 114 evidence-cleared removed
hits there (three shared). In all: 139 current windows and 121 distinct removed windows, which
meets the brief's 100 and 50.

| | open paths (act 1) | record stores (act 2) | whole tree |
|---|---|---|---|
| current hits real | 78 of 99 (79%) | 26 of 40 (65%, 50% to 78%) | about 69% (59% to 78%) |
| removed hits real | 20 of 60 (33%) | 6 of 40 (15%, 7% to 29%) | about 19% |
| evidence-cleared hits falsely cleared | 12 of 22 (55%) | **0 of 24** (at most 14%) | about 16% |
| narrowed-away hits that were real | 5 of 33 (15%) | 6 of 30 (20%, 10% to 37%) | about 19% |

(Unsure counted not real throughout; with unsure real, whole-tree precision is about 81% and
the removed-real share about 29%.) Whole-tree share of the old scanner's real hits still found:
about 62%, and 46% to 74% taking the sample intervals at their ends.

**What this changes.**
- **Precision agrees with the builder.** The item gives 67% (60% to 73%) on 200 across the
  fleet; I get 69% on this tree. Claim 11's first figure stands.
- **The removed-real share is higher than the builder's, within reach of its interval.** The
  item gives 12 of 100 (7% to 20%) on the fleet; I get about 19% on this tree. My 62% kept
  against its 74% (61% to 84%): the intervals overlap at the edge. Act 1 said three in four lay
  outside my interval; that was true of the open paths and is **not true of the whole tree**.
- **The false clears are where the live decisions are.** In record stores (verdicts, the
  session log, the done archive, the changelog) the widened rules clear rightly: what they find
  is his quoted words or a link to the verdict that holds the decision, 0 false in 24. On live
  board items, doctrine and tool docs they are wrong more often than right, 12 in 22. The
  builder's fleet sample saw the blended rate (2 of 100 removed hits "about a different
  matter"; mine blends to about 4 of 100), which is why its figure looks small and mine looked
  large: neither number split the removals by the rule that made them.
- **By count, the narrowing loses more than the window does.** About 105 of the roughly 138
  real hits lost on this tree were narrowed away, most of them one shape: a decision line whose
  ruler is named only in the heading above it or in the next sentence (`**DF1 [fixed]** — ruled
  *widen + caveat*` under a heading that carries his name and the date; `EI4 — RULED: accept.`;
  a heading `(Mike, 2026-07-23 — D1–D5 ruled)`). The builder found the same class (8 of its 12).

### The act-1 findings after the reconcile

- **AQ1 — stays MAJOR; its measured reach is amended.** Act 1's "more wrongly than rightly"
  holds for the open paths only, and act 1 could not see that. On the whole tree about one
  evidence-cleared hit in six is a false clear. It stays the MAJOR for four reasons. (1) The
  open paths are where a decision is written for the next session to act on; the incident was
  a file header and a board section, not a session log. (2) On the population the prior pass
  measured (non-barred docs), the old cleared set was 9 false in 37; the delta's new clears are
  12 false in 22. On like paths the delta's clears are twice as often wrong. (3) It is the
  prior pass's standing MAJOR, AT1, moved the wrong way (AQ12). (4) The builder's own record
  names it as the worst failure and lists it under what still fools the check. The constructed
  and gate evidence is unchanged: 32 of 32, and exit 0 on the blocking date.
- **AQ2 — stays MODERATE; now measured in the records.** 6 of 30 narrowing removals there are
  real (20%), the heading-scoped decision lines above. By count this is the larger loss. It
  stays below AQ1 because the README states the rule that causes it ("its own sentence"), the
  builder recorded the cost, and four in five of what the narrowing removes is noise. Added
  counsel: let a heading that names him and carries a date or the word scope the list beneath
  it. The seeded question's two shapes (`never changed`, `did not allow`) did not occur in the
  63 narrowing removals I read; they stay a constructed risk.
- **AQ3 — stays MODERATE.** The builder counted 2 of its 12 lost real claims under
  `decisions/` and calls it "the exemption's price". The held copy's probe agrees with mine
  (`infra/decisions/notes.md` exempt; `.../decisions-log/notes.md` read). Whether every
  directory of that name in the children is a decision record was **not checked** (below).
- **AQ4 — stays MODERATE, with a corroboration.** The builder's session record says the
  landing left the mainline red for about eight minutes because tests in another file depended
  on it; `938edaec` fixed three fixtures in `test_ignore_deferments.py` from `Ruled.` to `He
  ruled.`. Those fixtures expected a finding, so they failed loudly. The eight in
  `test_attribscan.py` expected none, so they went quiet instead, and nobody was told.
- **AQ5 — falls to minor (amended at reconcile).** The item `320/100` holds n, intervals,
  seeds, the reader, a list of what still fools the check and a recommendation against
  blocking on this evidence; the README's "counts in board `320/100`" reaches all of it (V5:
  the rule is there). What remains: the README, which is what an adopter reads, carries the
  rounded words and only the loud limits, while the item's own list includes "a quote or
  citation that sits within the window but is about something else"; no figure splits the
  removals by rule, so the open-path false-clear rate was invisible; and the samples were read
  once, by the agent that wrote the rules ("I read every sample myself"), on the population
  the rules were tuned on with neighbouring seeds. A second reader is the builder's own
  counsel.
- **AQ6 — stays minor.** The held copy asked for `_NAME_BEFORE_RX` and
  `_PENDING_BEFORE_RULED_RX` to be timed. The first is quadratic (act 1). The second and
  `_PENDING_BEFORE_ROLE_RX` are linear: 16,000 repeats of `never ever`, `if the` or `not the`
  before the word cost 0.08 to 0.33 CPU seconds.
- **AQ7 — stays minor.** The held copy's question 7 is the same docstring drift. Added from
  its question 6: the README's "It must name him" says more than is checked; any `he` or any
  capitalised word of three letters serves, so a vendor who "ruled" is flagged. On this tree
  that noise is small: none of the 19 not-real current hits I read was a `he` who is someone
  else.
- **AQ8, AQ9 — stay minor.** AQ9 is the prior pass's AT16, which this delta widened.
- **AQ10 — rises from note to minor (amended at reconcile); privacy.** The body of `68de5a95`
  reads "Worked examples named private repos; the repo is public." So by the author's own
  account `b43eb0bc` published private repository names in a comment and three test strings,
  and the pre-commit scan passed it. Two of the three are named openly elsewhere in this repo
  as children, so the body may overstate; one is not. Class: the irreversible kind, already
  spent; the push cannot be retracted. Recurrence-prevention: the machine-local term list
  should hold every private repository's name, so that `leakscan` stops the commit; whether it
  does is not visible from the tree and is the principal's to check.
- **AQ11 — stays a note.**

### Findings formed at reconcile

**AQ12 — minor — formed at reconcile — the delta moved the evidence test away from the standing
MAJOR's counsel, and no surface says so.** *Class: issue (a record defect); from the held
copy's question 12.* The `160/1330` pass returned AT1 on 2026-11-15: an unrelated quote or
board id nearby clears a claim. Its counsel was to count a quotation only "in the attribution's
own sentence or the next line" and a board id, `transcript` or `session` only "when it follows
the attribution word in its sentence". AT1 was, and is, the principal's to rule (`420/060`
lists it among the choices still to put to him). On 2026-12-14 this delta widened the window
from 3 lines to 8 and added nine clearing shapes, building the author session's own list of
2026-11-12, which predates that verdict. That is not a breach of rule 3, since nothing of AT1
was applied. But the README, the item, the commit body and the changelog do not mention AT1,
and the pointer says only that the delta "is later work". So he is asked to rule on AT1 with
the code under it already moved the other way, and nothing in front of him says so. **Counsel:**
AT1 and AQ1 go to him as one ask that names both (`REVIEW.md` rule 3: an ask names the earlier
word on the board).

**AQ13 — note — formed at reconcile — the record understates what was built beyond the owed
list, and one owed step is not recorded.** *From the held copy's questions 9 and 10.* The item
says "One rule differs from the owed list" (the dated `ruled`), and the commit body says the
same; that departure is recorded honestly as the run's choice. But nine clearing shapes, the
odd-count rule, the heading reach and the adjective rules are also beyond the owed list, and
only two of them are mentioned (named sessions; scare quotes). And "probe the fleet by exit
code" appears nowhere the delta points to: the item, the commit bodies, the changelog and the
builder's session record give whole-tree counts, which always exit 0. I did not run that probe
either (below), so it stays owed.

### Each `160/1330` finding against this delta

- **AT1** (grammar and evidence cannot tell supported from unsupported): **worsened** on the
  false-clear half (AQ1, AQ12): its six probe sentences still clear, and nine shapes were
  added. **Improved** on precision. The unread paraphrases (`Mike decided`, `He approved`,
  `Owner ruling 2026-08-23`) are left as they were.
- **AT2** (a long quotation past the window does not clear): **fixed**. A quotation that opens
  near the claim counts however far it runs, and the real instance AT2 named is no longer
  flagged.
- **AT3** (a move, split or re-wrap is re-judged): left; repaired later by `7ef98da5`.
- **AT4, AT5** (the advisory form on CI; a push judged by its tip): left; repaired later.
- **AT6, AT7** (an unsanitised path; an unpinned diff): left; repaired later.
- **AT8** (changelog headings): not this delta's; its own changelog hunk is clean.
- **AT9** (two test gaps): left, and the delta added its own, larger (AQ4).
- **AT10** (names are ASCII-only): **worsened, then repaired**. The delta's two new name
  patterns were ASCII-only too, so `Ngāio ruled it` went from flagged to unread; `7ef98da5`
  fixed all three patterns.
- **AT11** (generic senses are findings): **fixed for `ruled`** (`The court ruled`, `await
  Mike's ruling round`, `may have been ruled`); **left** for the role and name forms
  (`Monday's ruling`, `he directed the film`).
- **AT12, AT13** (symlinks; the remedy line's order): left; repaired later.
- **AT14** (the grammar stated twice with no stamp): **worsened**. The README was rewritten and
  the docstring was not, so the two now disagree (AQ7).
- **AT15** (a code span wrapped across a line): left; repaired later.
- **AT16** (one allow marker exempts its whole block): **worsened**. The block grew from 7
  lines to as many as 23 (AQ9).

### The held copy's seeded questions

Its re-run results match mine in every exit code; its whole-tree counts (318 and 1,025 at
`2b4b9c3d`) and mine (320 and 1,040 at `101e38b4`) differ by a week's growth. Its ten probe
sentences give the same hits on my copies.

1. *Past-tense claims read as negated.* Answered by AQ2 (both probe sentences dropped). In real
   records: none in 63 narrowing removals read. The test file has no real claim this rule must
   still catch.
2. *One stray quote mark.* Answered by AQ1: not bounded anywhere (30 lines away clears), and
   untested (AQ4).
3. *Any number pair is a board id.* Answered by AQ1's constructed set. No real instance in my
   samples; the real board ids I met were about the claim's own item. The question's remedy (a
   code span, a prefix or a path) is a fair alternative to mine (the claim's own sentence).
4. *The `decisions` exemption.* Answered by AQ3 and AQ7 (the docstring does not mention it).
   The children's directories: not checked.
5. *The cue word "word".* Not singled out in act 1. My probe `the "fix" is, in a word, late`
   clears, and so does the held copy's. `word`, `asked` and `pick` are everyday words; none of
   the eleven cues has a test of its own (AQ4). Folded into AQ1.
6. *"He" is anyone.* Answered under A3 and added to AQ7 above.
7. *Docstring drift.* AQ7.
8. *The figures.* AQ5 and R7: it is the share of the old scanner's real hits, not recall.
9. *The fleet probe by exit code.* Not recorded; AQ13.
10. *The dated bare `ruled`.* Recorded as the run's choice in the item and the commit body. Not
    raised, except that it is not the only departure (AQ13).
11. *Test pairing.* AQ4.
12. *The standing MAJOR.* Worse on like paths, unchanged in the record stores, and the delta
    does not say: AQ1 as amended, AQ12.
13. *Regular-expression cost.* AQ6, with the second pattern timed above.

### The builder's account, against mine

We agree on more than we differ. The builder measured precision as I do, named the false clear
as the worst failure, listed "about something else" among what still fools the check, priced
the `decisions` exemption and the heading case, and wrote: "I would not block on 2027-02-08 on
this evidence alone." Where we differ: it treats the unrelated-evidence hole as "inherent in
proximity", and I count it a design choice with a cheaper alternative the prior pass had
already counselled (AQ12); its claim that each rule has a test both ways is false (AQ4); and
its record says one rule departs from the owed list where about a dozen things do (AQ13).

### A plain account, for the principal

This check warns when a record says you decided something and shows none of your words. The
change reviewed here made its warnings far less noisy: before it, about one warning in three
was right across the fleet; now about two in three are. It paid for that in two ways, and both
are silent. First, it stopped reading some real cases, mostly lists of decisions where your
name is only in the heading. Second, it now accepts almost anything nearby as evidence, a
quotation of somebody else, a board number about another matter, even a stray inch mark,
within eight lines. In the logs and verdicts that mostly comes out right. On live board items
and in the doctrine it comes out wrong more often than right. One attribution in the apex
itself is now passed because of a two-word quotation about an SSH key a few lines below it.

The earlier review of this check told you the same thing about its first build and advised the
opposite fix; that finding (AT1) is still waiting for you. The builder of this change also
advised against letting it block on these figures.

🎯 **What is yours to decide** (my counsel beside each; nothing is applied):
- **Whether 2027-02-08 stands.** Not judged here. Its warnings can bear a block (few false
  alarms); its silence cannot be read as a pass.
- **AT1 and AQ1 together:** tie evidence to the claim's own sentence instead of to the
  neighbourhood. *Counselled.*
- **AQ3:** whether decision records stay exempt. *My counsel: read them like any other file.*
- **AQ8:** whether "by selection from" may clear a pick written as a ruling.
- **AQ6 and the disclosure route:** this verdict is public once pushed; the timing inputs are
  simple and the harm is a stalled job.

### Not done at the close

- **The fleet extension:** still NOT RUN (load average 355 at the start of act 2). So neither
  the README's fleet population nor the owed exit-code probe was re-driven, and whether every
  `decisions` directory in the children is a decision record is unchecked.
- **A second reader:** every window in both acts was read once, by one reader. The 16 current
  hits I marked unsure would move precision by about twelve points if all went one way.
- Scratch copies, probes, samples and throwaway repositories are deleted. Nothing was
  committed or pushed by the reviewer, and no file but this one was written in the repo.

**Overall, restated: Not ready to use — 1 MAJOR / 3 MODERATE / 7 minor / 2 notes.** The
warnings are sound. The silence is not, and on the page where a session writes down what the
principal decided, the widened evidence test now passes more unsupported attributions than
supported ones.

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-27)

The text below is the brief's `.deferred.md` sibling, verbatim, as the brief-writer wrote it. The
orchestrator (headless session `12143eed`, started by drain session
`6c31d9bd-5900-4cce-9a86-bbf09fc0defb`; off-tier, forms no finding) held it user-local, outside
the repo and every worktree, while the pass ran; it was never committed. It was released to the
reviewer only after act 1 was committed and landed (`e4df227e`), and is folded here at the close
so the questions and facts the reconcile answers sit beside it. Nothing in it is a finding; the
verdict and reconcile above are the reviewer's.

# Deferred — seeded questions for `2026-12-20-1346-attribscan-claim-and-evidence-precision-cold.md` (`160/2140`)

Held back under REVIEW.md rule 1's split. Open only after your phase-1 findings are committed.
Written 2026-12-20 UTC by the brief-writer (transcript id `12cc1c6f`, Opus 5.5), which formed
no finding and wrote no severity. These are questions and observations, not findings: reconcile
each against your own, and say whether your findings already answer it.

## The brief-writer's re-run results (2026-12-20 UTC, HEAD `2b4b9c3d`, Python 3.14.6)

- `git merge-base --is-ancestor` for `b43eb0bc`, `68de5a95`, `40902b81` → exit 0 each.
- `(cd tools && nice -n 10 python3 -m unittest test_attribscan)` → `Ran 63 tests in 17.099s`,
  `OK`, exit 0.
- `nice -n 10 python3 tools/attribscan.py --selftest` → `selftest OK — attribscan`, exit 0.
- `nice -n 10 python3 tools/checklist.py --root . --brief <this brief> --commit b43eb0bc
  --commit 68de5a95 --commit 40902b81` → exit 0; "7 shared · 0 of 0 local · 4 section(s) from
  the brief".
- Whole-tree, this repo only, read-only, `--json`: the current check gave **318 findings in 189
  of 1,857 files**; the pre-delta copy (`b43eb0bc^:tools/attribscan.py`, run beside today's
  `allowmarker`, `filewalk` and `report`) gave **1,025 findings in 444 files**. The brief-writer
  read no sample; the README's figures cover this repo and 30 others.
- `git log --oneline 40902b81..HEAD -- tools/attribscan.py tools/test_attribscan.py` → none.
- Load average at the time: about 15 to 20 on 12 cores (several fleet sessions live).

## Probes the brief-writer ran (one sentence each through `scan_text`, path `x.md` unless named)

| Sentence (abridged) | Hits |
|---|---|
| `His instruction never changed: proxy only.` | 0 |
| `His ruling did not allow a backend port.` | 0 |
| `The vendor said he ruled on it, so the port stays closed.` | 1 |
| `He ruled the 12" rack is the one to buy.` (an inch mark) | 0 |
| `He ruled the port forward; 100/200 tests pass.` | 0 |
| `He ruled the port is proxy only.` at `infra/decisions/notes.md` | 0 |
| the same at `docs/roadmap/310-x/decisions-log/notes.md` | 1 |
| `He ruled it; the word "proxy" was used.` | 0 |
| `He ruled nothing; these were the agents' choices.` (plural) | 1 |
| `Tuesday ruled out nothing; Wellington ruled the port open.` | 1 |

## Seeded questions

1. **Past-tense claims read as negated (A2).** `_PENDING_AFTER_ROLE_RX` treats `never \w+` and
   `did not \w+` after the role word as pending, so "His instruction never changed" and "His
   ruling did not allow" are dropped (probes above), though each claims he decided. How many
   such shapes exist in real records, and does the test file pair this rule with a real claim
   it must still catch?
2. **One stray quote mark clears a claim (A1).** `_quote_crosses_edge` counts any odd number of
   `"` in the paragraph (and in an extended block) as a quotation crossing the edge, so an inch
   mark or an unbalanced quote anywhere in the paragraph clears every claim in it. Is that
   bounded anywhere?
3. **Any number pair is a board id (A1).** `(?<!\d)\d{3}/\d{3,4}` matches "100/200 tests
   pass". A fraction, a score or a ratio in the same item clears the claim. Should a board id
   need a code span, a repo prefix or a board path?
4. **The `decisions` exemption by component (A4).** Any directory named `decisions` anywhere is
   exempt; a directory whose name merely contains it is not. Is every such directory in the
   children a decision record, and does the docstring's "WHAT IT IGNORES" say the exemption
   exists at all?
5. **The short-quote cue word "word" (claim 7).** "the word "proxy" was used" clears, because
   `word` is a cue. Is "word" a cue that the quote is his, or one that the quote is a term?
6. **"He" is anyone (A3).** Any `he` in the sentence names the principal, so a vendor or a
   reviewer who "ruled" is flagged (noise), and the README's "it must name him" overstates what
   is checked. Does the noise matter at the precision measured?
7. **Docstring drift (A7).** At `2b4b9c3d` the module docstring still says evidence is "the
   lines of the same paragraph or list item, at most three either side" and gives only a
   three-digit board id example; the code reads up to 8 lines in a list item, across a blank
   line after a colon or a heading, and four-digit ids; the docstring does not name the
   `decisions` exemption, the pending rules or the colon reach. The README does. Is this a V4
   two-homes drift?
8. **The figures (A6).** The README states precision and recall without intervals or sample
   sizes; the item gives 67% (60% to 73%) on 200 and 12% of 100 removed hits real, with one
   reader and one read per hit. Is "about three real claims in four ... are still found" a
   recall figure, when recall against claims the *old* check also missed was not measured?
9. **The owed list's "probe the fleet by exit code".** Was it done, and is its result recorded
   anywhere the delta points to?
10. **The dated bare `ruled` (claim 1).** The delta keeps a bare dated "ruled 2026-08-23" as a
    claim, against the owed list's wording, and the docstring and README say so. Is that
    departure from the spec it was built against recorded as the run's choice, or presented as
    if the owed list asked for it?
11. **Test pairing (A5).** Each rule is said to have a test of the false hit it removes beside a
    test of the nearby real claim. Remove each rule in a scratch copy and count which tests red;
    a rule whose removal reds no "must still catch" test is tested one way only.
12. **`160/1330`'s standing MAJOR.** That pass found an unrelated quote or board id nearby clears
    a claim. This delta widened the window from 3 to up to 8 lines and added citation shapes.
    Did it make that finding better or worse, and does the delta say?
13. **Regular-expression cost (lens 4).** `_NAME_BEFORE_RX` has a repeated optional group of
    adverbs anchored at `$`, run over the text before every `ruled`; `_PENDING_BEFORE_RULED_RX`
    nests alternations under `\s+$`. Time them on a long line with many candidate words.

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

The reviewer's running log, appended verbatim by the orchestrator at the fold. One form-only
fix, which the commit gate needed: a `datescan:allow` marker was appended to the two lines of the
A3 probe entry that quote non-ISO probe dates; no word of the log was changed. The file it was
kept in, outside the repo, is deleted.

# Review log — atelier 160/2140 (attribscan claim and evidence precision), cold pass

Reviewer: Fable 5.2 (`claude-fable-5-2`), spawned by headless orchestrator session 12143eed.
Paths: `<WORKTREE>` = the review worktree; scratch = a `reviewer/` directory under the
session scratchpad. All times UTC from `date -u`.

## Act 1

### Start-up (2026-12-27 21:48 UTC)

- `uptime`: load averages 30.64 19.58 16.12 (high; several passes live). All suites run under
  `nice -n 10`, one at a time.
- Model check: running as Fable 5.2, id `claude-fable-5-2`. On tier; proceed.
- `git -C <WORKTREE> rev-parse HEAD` -> `101e38b46335ccfef8a1c58ebc023a2c9447a2a8`; tree clean.
- Read in full: the brief (352 lines), `docs/method/REVIEW.md` (1139 lines).
- Skipped: session-log step, open hand-up PRs step (as spawn prompt and brief say).
- Pointer item: title line only read (`head -1`).
- `git merge-base --is-ancestor` for b43eb0bc, 68de5a95, 40902b81 against HEAD: exit 0, 0, 0.
- `python3 --version`: 3.14.6.
- Later commits on delta paths (brief said none at `2b4b9c3d`):
  `git log --oneline 40902b81..HEAD -- tools/attribscan.py tools/test_attribscan.py` lists 3:
  `90074fc8`, `8f1b44a4`, `7ef98da5` (subjects only read). `tools/README.md`: 62 later commits.
  So HEAD's files are not the delta's end state; the delta's end state is read at `40902b81`.

### Reading the delta (body-free)

- `python3 tools/coldsweep.py --root <WORKTREE> --commit b43eb0bc --path tools/attribscan.py
  --path tools/test_attribscan.py --path tools/README.md` -> exit 0; subject, stat, diff of 3
  files (662 insertions, 79 deletions); message body not printed; 1 board-store file left out.
  Read whole (998 lines of output).
- Same for `68de5a95` -> exit 0; 10 insertions, 10 deletions on the 3 delta paths (example
  names replaced). Read whole. Its diff shows, on its minus lines, the three example names it
  replaced; they stay in public history at `b43eb0bc` (see privacy check below).
- `40902b81`: board files only per the brief; not read (pointer barred beyond its title).
- Current files read whole at HEAD `101e38b4`: `tools/attribscan.py` (1031 lines),
  `tools/test_attribscan.py` (746 lines), README section `## attribscan.py` (lines 2468-2559).
- Exposure met by reading the current files, as the brief told me to (disclosed): the three
  later commits put `160/1330 AT3`..`AT15` labels and a `RepairsOf1330Test` class into the
  current files, so I have seen the prior pass's finding prefix (`AT`), nine of its ids and what
  each repair does, before act 1. I read no verdict text and no commit body.
- `git diff 40902b81 HEAD -- tools/attribscan.py tools/test_attribscan.py` (diff only, no log
  bodies): 332 insertions, 32 deletions. Grammar changes after the delta: names beyond ASCII
  (`_UP`, `_LETTER`), inline code paired over the paragraph (`_code_free_lines`), moved-text
  drop, `--range pushed`, symlink skip. Test file lines 130-372 (the delta's five test classes)
  are byte-identical between `40902b81` and HEAD (diff starts at line 596).
- Scratch copies: `pre/attribscan.py` = `git show b43eb0bc^:tools/attribscan.py`;
  `delta/attribscan.py` and `delta/test_attribscan.py` = at `40902b81`; each beside today's
  `allowmarker.py`, `filewalk.py`, `report.py` (the three helpers those versions import).

### Re-run lines (brief § Re-run obligation), 2026-12-27 UTC, HEAD `101e38b4`

- No `cd`: used `PYTHONPATH=<WORKTREE>/tools python3 -m unittest test_attribscan` in place of
  `(cd tools && ...)`; other lines run with absolute paths and `--root <WORKTREE>`.
- `nice -n 10 python3 -m unittest test_attribscan` (HEAD): `Ran 75 tests in 20.974s OK`, exit 0.
- Same test module at `40902b81` against the `40902b81` scanner (scratch `delta/`, today's
  helpers): `Ran 63 tests in 12.554s OK`, exit 0. Claim 10's count (63) holds at the delta's end.
- `nice -n 10 python3 tools/attribscan.py --selftest`: `selftest OK — attribscan`, exit 0.
- `nice -n 10 python3 tools/checklist.py --root <WORKTREE> --brief <brief> --commit b43eb0bc
  --commit 68de5a95 --commit 40902b81`: exit 0; printed 7 shared lines (V1-V7), 0 local, 4
  brief sections (acceptance test, claims 1-12, A1-A8, re-run obligation). Worked below.

### My own load-bearing assumptions (lens 1), named before probing

- R1. Nearness is relevance: anything quote-, citation- or demotion-shaped inside the window is
  evidence for every claim on the hit line, whatever it is about. The delta widens the window,
  so it leans harder on this.
- R2. Sentence splitting is right: the principal-word rule and every pending/negated rule are
  read "within its sentence", so a wrong split moves a claim in or out.
- R3. What the narrowing drops is not a claim: a dropped real claim prints the same green.
- R4. The figures are out-of-sample: the rules were written by reading this population's false
  hits, so a re-measure on the same population flatters them.
- R5. Whole-tree history predicts the blocking plane: the gate reads added lines written by
  agents who see the warnings and can learn the cheapest clear.
- R6. A decision record needs no check: `decisions/` is exempt AND a `decisions/` path is
  evidence, so the two rules meet.
- R7. Recall "of the old scanner's" is a fair stand-in for recall.
- R8. The floor hands the scanner the scope and plane the README describes (A8).

### Probe harness

`probes/h.py` in scratch loads three scanners side by side and counts `scan_text` findings for a
text: `pre` (`b43eb0bc^`), `delta` (`40902b81`), `head` (`101e38b4`). Every probe below prints
all three. In all probes so far `delta` and `head` agree on every row.

### A1 probe — invented attribution with unrelated evidence-shaped text nearby (`probes/a1.py`)

32 one- or two-line invented attributions ("He ruled that the cache stays" and variants), each
with one piece of text that is not his words and not about the claim. Count cleared (0 hits):

- pre: 16 of 32 cleared. delta: 32 of 32. head: 32 of 32. Control with nothing nearby: flagged
  by all three.
- Cleared by pre and delta alike (16): 3/3-digit pair about another bug; `300/400 hosts`; word
  `transcript`; another party's quote; an error-message quote; `docs/sessions/` and
  `docs/decisions/` as the object of the sentence; `session decade` (six hex letters); "the
  worker's reading" and "the agent's decision" as the object; short quote + `said` on another
  line; short scare quote + "in a word"; a `>` line of an error; `ADR 12` about logging;
  two-word and six-character scare quotes.
- Cleared only since the delta (16): 3/4-digit pair (`120/4500`), `250/1000 requests`, a
  `(:12-34)` line reference, `docs/reviews/` as the object, a stray inch mark (`27"`), one
  unpaired curly quote, "by selection from nothing at all", `session cleanup-2`, `ADR` and
  `ADRs` as the object of the ruling, `RULINGS`, "memory `cap`", `[[todo]]`, `feedback_loop`,
  "the client's, not his", `docs/roadmap/320-x/` as the object.
- Reach: an unrelated quote 8 lines down the same list item clears (pre 1, delta 0); 9 lines
  down does not. An id in a nested sub-item clears the parent's claim (pre 1, delta 0); an id
  in the parent does not clear a nested claim (1, 1). A claim line whose paragraph ends in a
  colon is cleared by ids in the list after the blank line (pre 1, delta 0). A heading claim is
  cleared by an unrelated quote in the next paragraph (pre 1, delta 0). A stray inch mark 30
  lines further down the same paragraph clears the claim (pre 1, delta 0): the odd-count rule
  has no distance cap, since `_para_range` has none. Two claims in one item with one quote:
  both clear (0, 0).
- Caveat for the verdict: the set is constructed to reach each shape, so 32/32 says each shape
  clears, not how often it happens. Frequency is the figures sample's job (cleared-by-evidence
  hits read for whether the evidence is about the claim).

### A2 probe — real past-tense claims that share a narrowing rule's surface (`probes/a2.py`)

51 constructed sentences, each a claim that he ruled/directed, each with a rule's surface word.
pre flags 51 of 51. delta and head drop 43 of 51 (8 kept are the controls and the forms the
rules were written to keep: "obtained", "not on X but on his ruling", "Due to", "reason for",
"still stands", "not only", "as he ruled", "ruled the wording").

Dropped, by rule (file:line at HEAD):
- `_PENDING_BEFORE_ROLE_RX` (180-186): "blocked by his ruling of 2026-08-23"; "Without his
  ruling of 2026-08-23"; "Until his ruling of 2026-08-23"; "After getting his ruling the run
  deleted the branch"; "requested his ruling and received it"; "needed the owner's ruling,
  which was given"; "When asked he directed the run to delete the logs"; "until he directed
  otherwise"; "unless he instructed it, and he did".
- `_FOR_ROLE_RX` without a `_REASON_FOR_RX` word (188-191, 550): "See the log for his ruling
  on ports"; "The evidence for his ruling"; "accounts for his ruling of 2026-08-23"; "thanks
  for his ruling"; "But for his ruling".
- `_PENDING_AFTER_ROLE_RX` (192-198): "His ruling never changed: the port stays closed"; "The
  owner's ruling did not allow the port-forward"; "His instruction doesn't allow deleting the
  branch"; "His ruling asked for a proxy only"; "His directive wanted the logs kept"; "His
  ruling is open about the date but firm on the proxy"; "was required reading".
- `_PENDING_BEFORE_RULED_RX` (199-205), which runs before the dated test (539 before 545):
  "until he ruled 2026-08-23"; "until the owner ruled it closed"; "Check if he ruled
  2026-08-23 (he did)"; "Once he has ruled, as he did here"; "whether he ruled it in March or
  April: it binds"; "It isn't ruled lightly by him"; "came to be ruled by him".
- `_AS_RULED_RX` (171, 543), also before the dated test: "as ruled 2026-08-23"; "as ruled on
  2026-08-23". This is the incident's own dated form with "as" in front.
- `_ADJ_BEFORE_RULED_RX` (168-170): a digit run before the word, so "The owner on 2026-08-23
  ruled the port closed"; "Option 2 ruled 2026-08-23"; "all three ruled by him"; "Both ruled
  by him 2026-08-23".
- `_ADJ_AFTER_RULED_RX` (172-174): the word as a verb followed by a listed noun, so "He ruled
  exceptions need his word"; "He ruled scope creep unacceptable"; "He ruled wording changes
  need his sign-off"; "Mike ruled default deny"; "The owner ruled half of them stay"; "He
  ruled route B"; "The principal ruled window sizes"; "He ruled amendments go to the ADR".

### A3 probe — naming shapes (same file; 1 = read as a claim)

- A `he` who is someone else, "code owner", another person's name: all read as claims (safe
  direction: a false hit, never a miss).
- Not read as a claim since the delta (pre 1, delta 0): a two-letter name; a hyphenated name;
  "Name, after reading the brief, ruled"; "Name has since ruled" (`since` is not in the adverb
  list); "Name (2026-08-23) ruled"; his name or `The owner` in the previous sentence; his name
  in a heading with `- ruled: ...` items below (pre 2, delta 0); "ruled, 2026-08-23"; "Ruled
  (2026-08-23):"; "**Ruled** 2026-08-23"; "**Ruled:** 2026-08-23"; "Ruled: 2026-08-23";
  "RULED — 2026-08-23"; "ruled 23 August 2026"; "- [x] ruled"; and two sentences the splitter <!-- datescan:allow: a probe sentence quoted in the review log, testing date shapes -->
  cuts at an abbreviation ("(see para. 3) ruled", "on 3 Aug. 2026 ruled"). <!-- datescan:allow: a probe sentence quoted in the review log, testing date shapes -->
- README vs code: the README lists `until it is ruled` as a pending form. "His plan waits
  until it is ruled." is flagged by delta and head (1): no pending rule matches "until it is";
  the README's example is only unflagged when the sentence has no principal word.
- Never read, before or after (not this delta's doing; recorded as context for lens 1):
  "He approved", "The owner decided", "his decision", "Name's instruction", "Name's decision",
  "He said to".

### Lens 3 sweeps (2026-12-27 ~22:05 UTC)

- `python3 tools/coldsweep.py --root <WORKTREE> --also-exclude docs/roadmap/160-doctrine-review-owed
  --also-exclude <the 320/100 item> --also-exclude CHANGELOG.md
  "attribscan|ATTRIBUTION_WARN_UNTIL|ITEM_REACH"` -> 171 hits over 955 files; 1197 files
  excluded as barred. Disclosure: the sweep printed one-line excerpts from board items that
  are not barred (`320/810`, `010/280`, `115/550`, `310/080`, `110/060`, `020/040`) and from
  five census files. None is an account of this delta; `320/810`'s lines describe the first
  build's registration.
- Mirror sites that state what the check accepts (V3):
  - `tools/README.md` 2468-2559 (the section; read whole).
  - `tools/attribscan.py` 1-81 (module docstring; read whole).
  - `tools/floor.py` 1622-1663 (registry entry): `why=` says "a quotation of him, a citation of
    where he said it, or says it is an agent's decision"; `default_scope="docs"`; hook plane
    `--staged`, CI plane `--range pushed`; `warn_until="ATTRIBUTION_WARN_UNTIL"`. Carries no
    grammar detail, so nothing for the delta to sweep there. Its `declares.purpose_gap` says
    "the check reads its form, and a quotation can be invented"; it says nothing of unrelated
    evidence or of dropped claim forms.
  - `docs/method/PROPAGATION.md` 627-628: "(`tools/attribscan.py` is the mechanical half: it
    warns on a ruling credited to the principal with none of his words.)" One sentence, no
    grammar.
  - Census rows `CHK16`, `TRM35` (2026-11-23) and `COM20` (2026-11-16) describe the first
    build ("within three lines"); dated census records, not swept by design.
- Sibling helpers: `grep -n` for list-item, paragraph, sentence and fence helpers across
  `tools/*.py` (tests excluded): only `attribscan.py` has `_item_range`, `_para_range`,
  `_sentence_of`; `_FENCE_RX` and `_INLINE_CODE_RX` are repeated in `blockscan`/`quotescan`
  (pre-delta); `harvestscan.paragraphs` splits on blank lines only. No shared helper existed
  for the delta to reuse. NOT RAISED.
- Doctrine the check sits beside: `docs/method/COMMUNICATION.md` 367-398 (read): an answer
  (a pick from options a session wrote) is not a ruling; line 388-389: "A pick is never
  written as "ruled"." `_CITATION_RX` accepts "by selection from" as evidence, and
  `test_not_his_demotes` pins "Ngaio ruled 2026-10-17 (by selection from a structured
  question; the wording is the option's, not his)" at 0 findings. Candidate finding (V5).

### Privacy of the delta's text (lens 4)

- Example people: `Ngaio` (invented example name), `Mike` in the README (PD4 on the closed
  list, `docs/PERSONAL-DATA.md`, read lines 1-80). No email, host or address in the three
  delta paths at HEAD.
- `68de5a95` replaced three example names in the delta paths. `git grep -l -w` count at HEAD:
  two of the three are named openly in `docs/method/` or `CLAUDE.md` as children (so public
  already); the third stands in no method or tool file as a repo name. All three remain in
  pushed history at `b43eb0bc` (`git branch -r --contains b43eb0bc` lists `origin/main`), in
  a comment and three test strings. The same name already stood in the README's `titlehook`
  section before the delta. Cannot tell from the tree whether it is private. Recorded, by
  class, as a note for the principal; the tree itself is clean.

### A7 — README and docstring against the code (reading)

- Docstring `WHAT COUNTS` (HEAD lines 20-31; unchanged by `b43eb0bc`, whose first hunk in
  `attribscan.py` starts at line 104): still the first build's rules: "at most three either
  side", the old five citation shapes. It does not mention the principal-word rule, the
  pending/negated rule, the `decisions` exemption, `ITEM_REACH`/`COLON_REACH`, the short-quote
  cue, the odd-quote rule, or any citation shape the delta added. `README` line 2494 (added by
  the later `7ef98da5`, not the delta) calls the README text "A copy of the docstring's WHAT
  COUNTS ... which is the source"; the docstring does not hold that text.
- README vs code, rule by rule:
  - principal words: README lists 4 (`he`, `his`, `owner`, `principal`); code has 6 (+`him`,
    `himself`), line 147.
  - a name: README "a name before or just after it"; code needs 3+ letters, directly before
    (15 adverbs allowed between), not on a 75-word stop list (`_NOT_A_NAME`, 156-165) the
    README does not mention.
  - "A bare "as ruled", "the ruled wording"..." (README 2486): in code the adjective tests run
    whether or not the sentence names him or carries a date (539-546), so "as ruled
    2026-08-23" and "He ruled scope ..." are dropped (A2 probe).
  - pending list: README's `until it is ruled` is not matched by any pending pattern (A3
    probe). README does not list `without`, `not`, `never`, `due`, `blocked by`, `for`, or the
    after-forms (`asked`, `wanted`, `did not <verb>`).
  - window: 8 / 3 / 6 match the constants (117-119). "After a line ending in a colon": code
    tests the last line of the window, not the claim line (410).
  - "A quotation left open at the block's edge counts too": code counts an odd number of
    straight quotes, or unequal curly quotes, anywhere in the hit's whole paragraph, uncapped
    (455-474; A1 probe: 30 lines away).
  - citations: README omits five shapes the code accepts: a board item path
    (`roadmap/NNN-.../`), "memory" + a code span, "by selection from", `(:N-M)`, `RULINGS`.
  - figures paragraph (README 2515-2519): its two stated limits are both the loud direction
    (evidence it fails to recognise, so a false hit). It states neither silent direction: what
    it clears on unrelated evidence, what real claims the narrowing drops. "It still misses a
    claim whose only evidence sits more than a block away" describes a claim it FLAGS.

### A5 — mutation run over the grammar (`mut/run_mut.py`, 2026-12-27 ~22:12 UTC)

Method. A scratch copy of HEAD's `attribscan.py` and `test_attribscan.py` (+ helpers). One
module attribute is patched per mutant (a pattern made never-matching, one alternative
removed, a constant changed, a function stubbed); then the eight text-only test classes
(`DetectorTest`, `PrincipalWordTest`, `PendingAndNegatedTest`, `EvidenceWindowTest`,
`CitationTest`, `ExemptionTest`, `DemotionAndQuoteShapeTest`, `NameAndCodeSpanTest`) and
`_selftest()` run in process. A mutant no text test reds is then checked against the 24
fixture texts the plane tests write (`StagedPlaneTest`, `AgainstPlaneTest`, `TreePlaneTest`,
`CoverageLineTest`, `RepairsOf1330Test`, plus `test_floor`'s "Ruled 2026-11-09." and
`test_ignore_deferments`' "He ruled." lines): if `scan_text` flags the same lines for every
one, no plane test can change. (Method change, disclosed: my first run re-ran the whole
module with its git fixtures for each survivor; at a machine load above 200 it made no
progress in 10 minutes and I stopped it. The plane tests only assert on `scan_text`'s result
for those texts, so the comparison is equivalent for this purpose.) The delta's five test
classes are byte-identical at HEAD, so the result holds for the delta's own 63 tests except
where `NameAndCodeSpanTest` (later) could kill a mutant; none of the survivors below is in
its reach.

Result: baseline 0 failures; 205 mutants; 67 killed; 138 survive.

Whole rules or whole values no test reds on:
- `_ADJ_BEFORE_RULED_RX` made never-matching: SURVIVED (and each of its 22 words singly). The
  three texts that look like its tests ("The ruled wording", "Both ruled spellings", "the
  ruled exceptions") are all caught by `_ADJ_AFTER_RULED_RX` as well.
- The odd-quote-count rule: `_quote_crosses_edge` stubbed to False: SURVIVED;
  `_quote_opens_near` without its odd-count test: SURVIVED. No test of it either way.
- The order of the tests in `_is_claim` (dated test moved ahead of the pending and adjective
  tests): SURVIVED. So nothing pins what "as ruled 2026-08-23" or "until he ruled 2026-08-23"
  should do.
- `COLON_REACH` 6 -> 1, 5, 7, 60: all SURVIVED. `ITEM_REACH` 8 -> 7, 9, 18: SURVIVED (3 and
  300 are killed). `WINDOW` 3 -> 2, 4: SURVIVED (30 killed).
- Citation shapes: removing `ADR`+number, `sessions/`, `transcript`, `session`+hex,
  `feedback_`, `[[link]]`, "memory `", "by selection from", `(:N-M)`: each SURVIVED. Killed:
  `decisions/`, `reviews/`, session name, board id, 4-digit ids, roadmap path, `RULINGS`.
  Also SURVIVED: the board id's digit guards removed; `ADR\s*` narrowed back to `ADR[- ]?`.
- `_QUOTE_RX`: dropping either arm alone (six characters; two words) SURVIVED; only the
  return to the old two-character shape is killed.
- `_SAID_RX`: each of the 11 cue words removed singly SURVIVED (each test sentence carries
  two cues).
- `_NOT_A_NAME` (76 words): removing the 8 model names is killed; removing the 7 agent words,
  the 48 openers, or the 13 labels as a group each SURVIVED; one at a time, 74 of 76 removals
  red nothing (only `claude` and `fable` are pinned).
- Pending lists: 22 of 27 `_PENDING_BEFORE_ROLE_RX` alternatives SURVIVED when removed (among
  them `until`, `unless`, `without`, `not`, `never`, `due`, `ask...`, `waiting for`), and its
  determiner tail; 8 of 11 `_PENDING_BEFORE_RULED_RX` alternatives (`to be`, `be`, `get it`,
  `unless`, `once`, `if`, `whether`, `yet to`); 6 of 8 `_REASON_FOR_RX` words; 6 of 7 label
  words and 2 of 3 verbs of `_PENDING_AFTER_ROLE_RX`; 14 of 15 `_ADJ_AFTER_RULED_RX` words
  (only `away`); 11 of 14 name-before adverbs and the "and Name" arm; `his` and `himself` of
  the six principal words.
- One survivor is an equivalent mutant and is not counted against the tests: the `decisions`
  test including the file name (no `.md` file is named exactly `decisions`).

Vacuous assertions (`probes/vac.py`, HEAD `_first_claim` on each "clears it" text): 8
pre-delta fixtures are no longer claims at all, so they assert 0 findings whatever the
evidence rule does: all five of `DetectorTest.test_a_citation_clears_it` ("Ruled: see ADR
0005." and four more, none with a principal word), two of three in
`test_a_demotion_clears_it` ("Ruled by nobody: ...", "Ruled here is the worker's own
reading."), and "RULED (via the device): ..." in `test_a_quotation_nearby_clears_it`. The
delta edited the neighbouring fixtures to "He ruled" and left these. This is why four
pre-delta citation shapes now survive removal.

Decides against claim 10 ("Each rule has a test of the false hit it removes beside a test of
the nearby real claim it must still catch"): criterion = a rule is tested when removing it
reds a test.

### Staged plane in throwaway repos (`probes/staged.py`, 2026-12-27 ~22:15 UTC)

One fresh `git init` repo per case under scratch; file staged; `attribscan.main(["--staged",
"--root", <repo>, "docs"])` called in process with `_utc_today` patched to
`ATTRIBUTION_WARN_UNTIL` (the tests' own device; the driver `os.chdir`s into the repo, since
the staged plane reads the cwd's index). Exit 1 = the commit would be blocked on the date.

- control, invented claim alone: exit 1.
- invented claim; unrelated `120/450` on an OLD, unchanged line two lines up: exit 0, "clean".
- invented claim added at the foot of a list item whose first line, 8 lines up, quotes an
  error message: exit 0.
- invented claim + stray inch mark: exit 0. + "by selection from the list": exit 0.
- "…to the proxy only, as ruled 2026-08-23.": exit 0. "The owner's ruling did not allow the
  port-forward.": exit 0. "Ruled (2026-08-23): proxy only.": exit 0.
- claim in `docs/decisions/0009-x.md`: exit 0, and the head line says "(1 file(s) read)".
  In `docs/clients/decisions/call-notes.md`: exit 0. In `docs/Decisions/x.md`: exit 1 (the
  test is case-sensitive).
- claim in `docs/b.md` citing `docs/decisions/0009-x.md`: exit 0 (a citation), and that file
  is itself never read.
- one reasoned allow marker on a list item's first line; a second, different claim 8 lines
  down the item: exit 0 (the marker's reach is the evidence block, so it widened with it).
- file names `$(touch PWNED);`id` & x.md` and `-rf.md`: exit 1 each (read normally); 0 files
  named PWNED created. `grep -n "shell=True|os.system|os.popen"` over `attribscan.py`,
  `report.py`, `commitmsg.py`, `filewalk.py`, `allowmarker.py`: no hit; every git call is an
  argv list. The delta's diff touches no subprocess call. NOT RAISED (shell reach).

### Regex and algorithmic cost (`probes/redos.py`, `redos2.py`; CPU seconds, `time.process_time`)

pre = `b43eb0bc^`; head = HEAD; delta (`40902b81`) timed at two sizes and matches head.

- T1: a claim line, then one line `"` + N x "w " + `“q” "` in its paragraph.
  pre: N=32000 (62 KiB) 0.08. head: 2000: 0.41 · 4000: 1.61 · 8000: 6.24 · 16000: 23.12 ·
  32000: 91.15.
- T2: N x "Really " + "x ruled y.". pre: N=16000 (109 KiB) 0.12. head: 2000: 1.08 ·
  4000: 4.33 · 8000: 15.44 · 16000: 71.83.
- T3: one paragraph of N lines "he ruled x". pre: N=8000 0.48. head: 1000: 6.63 · 2000:
  25.69.
- T4: one list item of N lines "he ruled x". pre: N=8000 0.60. head: 1000: 9.13 · 2000:
  34.50.
- T5: N one-line paragraphs "he ruled x", no heading. pre: N=8000 0.25. head: 1000: 1.02 ·
  2000: 3.10 · 4000: 12.74 · 8000: 47.90.
- T6: 8000 prose lines, no claim. head: 0.17.
- T7: one claim after 64000 heading-less lines. head: 1.48.

Each head series roughly quadruples when N doubles (quadratic); pre is linear in all five.
Causes, by reading: T1 `_QUOTE_RX`'s second arm `[^"“”]*\s[^"“”]*` (line 210; `\s` is inside
the class on both sides); T2 `_NAME_BEFORE_RX` (149-152; `\w+ly` matches a capitalised word
the name group also matches, tried from every capital); T3 `_first_claim` joins and re-splits
the whole paragraph for each candidate line (573-578, `_para_range` has no cap); T4/T5
`_item_range` walks back to the nearest heading or list item for every claim line (321-334:
at indent 0 the `_indent(ln) < cur` stop never fires). All four are the delta's
(`delta` timings: T1 4000: 1.71 · T2 4000: 4.52 · T3 1000: 9.28 · T4 1000: 13.20 · T5 2000:
4.04). Extrapolated, not run: a 1 MiB T1 line is about 16x the 62 KiB case in size, so about
256x the time (hours). Criterion: CWE-1333 (inefficient regular expression) and CWE-407
(algorithmic complexity); the input is a tracked `.md` file a pull request can add, read on
the CI plane.

### The figures — sets (2026-12-27 ~22:30 UTC)

- `python3 pre/attribscan.py --root <WORKTREE> --json .` -> exit 0, 1040 findings, 1891 files
  scanned, 454 with findings (10.3 s user). The pre-delta copy runs against today's helper
  modules (`allowmarker`, `filewalk`, `report`).
- `python3 delta/attribscan.py --root <WORKTREE> --json .` -> exit 0, 319 findings (13.6 s user).
- `python3 tools/attribscan.py --root <WORKTREE> --json .` (HEAD) -> exit 0, 320 findings, 189
  files (15.3 s user). delta vs head: 0 only in delta, 1 only in head.
- `fig/sets.py`: kept (pre and head) 318; removed (pre minus head) 722; new (head minus pre)
  2. So the delta took 69% of the old scanner's hits away on this tree (722 of 1040).
- Removed, by reason (re-driving HEAD's `_is_decision_record` / `_first_claim` on each removed
  line): not a claim now 544; cleared by evidence 162; under `decisions/` 16.
- Where they sit: kept by top directory: reviews 108, roadmap 79, sessions 61, method 32,
  CHANGELOG 26, tools 10, skills 2. Removed: reviews 292, roadmap 239, sessions 115,
  CHANGELOG 37, decisions 16, method 16, tools 4, other 3.
- The bar and the sample. Most hits sit in paths rule 2 bars until phase 2 (`docs/sessions/`,
  `docs/reviews/`, `docs/roadmap/160-*`, `docs/roadmap/990-*`, the `320/100` item,
  `CHANGELOG.md`, `docs/ROADMAP-DONE.md`). A window read there is a read of barred text. Open
  (not barred) population: current hits 99 of 320; removed 142 of 722 (not a claim now 78,
  cleared by evidence 48, decisions 16). Decision: in act 1, read every one of the 99 open
  current hits (one short of the brief's 100) and a seeded random 60 of the 142 open removed
  hits; in act 2, once the bar lifts, draw seeded samples from the barred-path hits to bring
  the kept sample past 100 and to test whether the open-path figures hold in the records.
  Reported separately and together. Disclosed as a departure the bar forces.
- Seed: `2140272148` (item number, day, HHMM of start), used as
  `random.Random("2140272148:<which>:<open|barred>")` over the sorted population
  (`fig/sample.py`). Windows: the hit line and four lines either side, lines cut at 230
  characters.
- Criterion, fixed before reading. REAL = (a) the hit line says the principal ruled, directed
  or instructed something, as a thing that happened; and (b) nothing in the window quotes his
  words on that matter, points at where they live, or says it is an agent's call. NOT REAL =
  (a) fails (another party, a generic or meta use, a grammar example, a pending, negated or
  hypothetical form) or (b) fails (the evidence is there and the scanner did not recognise
  it). UNSURE is recorded as such and the figure is given both ways. For a removed hit, REAL
  means the old scanner was right to flag it, so its removal is a false miss (claim narrowed
  away) or a false clear (cleared by evidence that is not about the claim).

### The figures — current hits, open paths: all 99 read (`fig/sample.py current 99 1 99`)

Order: seeded shuffle of the 99 (98 kept + 1 new). R = REAL, N = NOT REAL, U = UNSURE.

- C1 U (mentions another doc's "(Mike's ruling, 2026-07-22)" and says it was checked against
  a transcript turn) · C2 R · C3 R (a question-device pick written as "Mike's ruling") · C4 R
  · C5 R · C6 N (the one new hit: PROPAGATION.md 491, "a *ruled* one is legitimate", generic)
  · C7 R · C8 R · C9 R · C10 R · C11 R (a pick headed "Principal's ruling") · C12 N (generic:
  "which questions were ruled") · C13 R · C14 R · C15 R · C16 R · C17 R · C18 U (names a
  doctrine section, then "ruled 2026-07-20") · C19 R · C20 R · C21 R · C22 R · C23 R · C24 R ·
  C25 R
- C26 R · C27 N ("Done means ... Mike has ruled on whether": a done-criterion) · C28 R · C29 R
  · C30 R · C31 N ("the principal's directive aim": adjective) · C32 R · C33 R · C34 R · C35 R
  · C36 R · C37 R · C38 R · C39 R · C40 R · C41 U (points at "the closed item") · C42 N (points
  at `REVIEW.md` § *The lifecycle*, which does quote him) · C43 R · C44 N ("harvested verbatim
  to" a relative archive link) · C45 R · C46 R · C47 R · C48 R · C49 N (a label, "DECLARED
  RULED OFF") · C50 R · C51 R · C52 R · C53 R · C54 R · C55 N ("Owed: the principal's ruling":
  pending, the colon defeats the pending rule) · C56 U (names doctrine sections where the rule
  landed) · C57 R · C58 R · C59 R · C60 R · C61 U (names an `AUTONOMY.md` section) · C62 R
- C63 R · C64 U · C65 U (both name a doctrine section as the rule's home) · C66 R · C67 U (his
  words follow in italics, no quote marks) · C68 R · C69 R · C70 R · C71 N (his words are
  quoted four lines up, in the sibling sub-item) · C72 R · C73 U (names `00-APEX.md`) · C74 R ·
  C75 R · C76 R · C77 R · C78 R · C79 R · C80 N (points at the quoted ruling "beneath them" in
  the same file) · C81 R · C82 U (points at "the design record §Decision stamps") · C83 R ·
  C84 R · C85 R · C86 U ("Mike ruled option B"; points at a section for "Options, ruling") ·
  C87 R · C88 R · C89 R (a pick written "RULED ... by Mike, via the question device") · C90 R ·
  C91 R · C92 R · C93 R · C94 R · C95 R · C96 R · C97 R · C98 R · C99 R

Tally: R 78 · N 10 · U 11 (99). Precision on the open paths: 78/99 = 79% with every UNSURE
counted not real; 89/99 = 90% with every UNSURE counted real. A census of the open
population, so no sampling error for it; as a sample of something wider it is not random.
Wilson 95% intervals if read as a sample: 78/99 -> 70% to 86%; 89/99 -> 82% to 94%.
The 10 N split: 5 not an attribution (C6, C12, C27, C31, C49, C55 is 6; so 6) and 4 evidence
present but unrecognised (C42, C44, C71, C80). All 11 U are one class: the attribution names
a document or section in prose, and whether his words are there was not opened.
Observed while reading (not part of the figure): at least four REAL hits are question-device
picks written as rulings (C3, C11, C86, C89).

### The figures — removed hits, open paths: seeded 60 of 142 read (`fig/sample.py removed 60 1 60`)

For each cleared hit `fig/why.py` re-drives HEAD's `_has_evidence` steps and names the rule
that fired and the text it fired on. Tags: [nc] not a claim now · [ev] cleared by evidence ·
[dec] under `decisions/`. Verdict per hit: N = rightly removed · FM = REAL, a false miss
(narrowed away or exempt) · FC = REAL, a false clear (the clearing text is not his words on
the matter nor a pointer to them) · U = unsure.

- R1 [ev] FC: "describe-don't-quote rule, ruled 2026-08-04"; cleared by a quoted phrase 7
  lines up the item (the phrase the item is about).
- R2 [nc] N (await ... ruling round) · R3 [nc] FM ("LS1–LS5 were ruled and applied
  2026-07-27") · R4 [nc] N ("not a ruled decision tree")
- R5 [ev] N: heading "Ruled 2026-11-09"; his answer is quoted in the next paragraph.
- R6 [ev] U: "FG1–FG6 RULED 2026-08-03 (Mike, ...)"; cleared by `reviews/` and `sessions/`
  links to the same pass's brief and intent record, 2 and 4 lines up.
- R7 [nc] FM ("G3 (`leakscan`, ruled blocking 2026-08-04)") · R8 [nc] N ("whatever C5 is
  ruled") · R9 [nc] FM ("RULED + APPLIED 2026-08-02") · R10 [nc] FM ("RULED AND BUILT
  2026-07-28 — Mike chose B")
- R11 [ev] FC: "which the principal ruled against" (`tools/README.md` 3210); cleared by the
  string quotes of a JSON example inside a FENCED code block earlier in the list item
  (`'": "'` matched as a quotation: the span between two JSON strings holds a space).
- R12 [nc] N ("absent a ruled exemption") · R13 [nc] N (state labels)
- R14 [ev] FC: "which Mike ruled waits on this cycle's review"; cleared by `"queue the
  homing"`, a quoted clause of doctrine 4 lines up.
- R15 [ev] FC: "— RULED 2026-08-04 and BUILT 2026-08-06"; cleared by a quotation of the
  board's own output text 4 lines down.
- R16 [ev] N (generic: "a repo that is off by the principal's ruling"; cleared by fenced JSON
  after a colon) · R17 [ev] N (his words, verbatim, follow) · R18 [dec] N (pending) · R19
  [nc] N
- R20 [ev] U: "RULED 2026-08-04 (Mike): it gets the ADR sitting."; cleared by `ADR` in its own
  sentence, where the ADR is what the ruling orders, and a `decisions/` path 7 lines down.
- R21 [nc] N
- R22 [ev] FC: "Mike ruled the mint queued here"; cleared by `"hermetic SSH connections"`, 7
  lines down.
- R23 [ev] N ("board-store ADR, Mike ruled 2026-08-15": names the ADR that records it)
- R24 [nc] U ("exclusion ruled permanent", ruler unclear) · R25 [nc] U ("the D5 home already
  ruled")
- R26 [ev] FC: "He has ruled to do it"; cleared by `"every repo is a sibling checkout"`, 7
  lines down.
- R27 [nc] N · R28 [ev] N (his words, verbatim, follow) · R29 [ev] N (says where the verbatim
  ruling is) · R30 [nc] N (the README's own grammar text)
- R31 [nc] N · R32 [nc] N · R33 [nc] N (pending or negated)
- R34 [dec] FM: ADR 0006, "Mike ruled for the narrow personal grant.", no words of his.
- R35 [nc] N · R36 [dec] N (generic)
- R37 [ev] N (his picks are quoted)
- R38 [nc] N · R39 [nc] U (a heading "AP1 ruled ... (Mike, 2026-08-09)"; an italic line
  below may be his words)
- R40 [ev] FC: "RULED 2026-07-28 (Mike)."; cleared by an odd count of quote marks in an
  18-line paragraph and `"this one doesn't matter"` 12 lines down.
- R41 [nc] N · R42 [nc] N · R43 [nc] FM ("RULED + APPLIED 2026-08-02") · R44 [nc] N · R45
  [nc] N
- R46 [ev] FC: `00-APEX.md` 216, "Scope (Mike's ruling, 2026-07-23)"; cleared by `"dead
  fleet-wide"`, 6 lines down the same list item, about an SSH key.
- R47 [nc] N · R48 [ev] N (quotes him)
- R49 [ev] FC: "Mike ruled the lead sentence corrected rather than annotated (2026-08-23)";
  cleared by `"the flag is silently ignored"`, 8 lines down. The same ruling is stated twice
  more in that file with no such neighbour and is still flagged (C33, C40).
- R50 [dec] FM: ADR 0008, "which Mike ruled for on 2026-08-09" · R51 [dec] FM: a decision
  record, "because the principal ruled it so (2026-08-23)"
- R52 [nc] N · R53 [nc] N · R54 [nc] N · R55 [nc] U · R56 [nc] U ("RULED + APPLIED
  2026-08-02 (all four as counselled, stamped in the verdict)")
- R57 [ev] FC: "placement RULED 2026-09-09"; cleared by the word `transcript` (three times,
  3 to 8 lines down: the item is about capturing a webinar's transcripts). The same ruling
  further down the file is still flagged (C45).
- R58 [ev] FC: "the naming precedence ruled 2026-09-19"; cleared by a `>` blockquote of the
  floor's text 5 lines down.
- R59 [ev] FC: "(BW6, ruled 2026-08-23)"; cleared by `ADR` later in its own long sentence,
  where an ADR is one of five surfaces to re-word.
- R60 [nc] N

Tally, 60 removed:
| reason | read | N | REAL | U |
|---|---|---|---|---|
| not a claim now | 33 | 23 | 5 FM | 5 |
| cleared by evidence | 22 | 8 (7 rightly cleared + 1 not a claim) | 12 FC | 2 |
| under `decisions/` | 5 | 2 | 3 FM | 0 |
| all | 60 | 33 | 20 | 7 |

- Share of removed hits that were real: 20/60 = 33% (Wilson 95%: 23% to 46%); with every
  UNSURE counted real, 27/60 = 45% (33% to 58%).
- Of the hits the widened evidence rules cleared, 12 of 22 are false clears = 55% (35% to
  73%); 7 of 22 rightly cleared = 32%.
- Scaled to the open paths: removed real ~ 142 x 20/60 = 47 (range 32 to 65). Kept real = 78.
  So of the old scanner's real hits on the open paths, the share still found is 78/(78+47) =
  62% (54% to 71% on the removed-sample interval; 58% if every UNSURE on both sides is
  real). The old scanner's precision on the same paths: (78+47)/240 = 52%; the new one's:
  79%.
- Against the README (claim 11): "about two hits in three are real" - mine is higher here
  (79% to 90%), so no overclaim on precision; "about three real claims in four of the old
  scanner's are still found" - mine is 62% (54% to 71%), below it. The README gives no n and
  no interval, and its population was "the local repositories", not this tree's open paths.

### Further probes and checks (2026-12-27 ~22:45 UTC)

- `probes/q.py` (0 = cleared): one scare quote `"fixes"`: pre 0, delta 1, head 1 (the delta's
  tightening works for one). Two scare quotes near each other (`the "x" and "y" flags`; or one
  per line on two lines): pre 0, delta 0, head 0: `_QUOTE_RX`'s two-word arm matches the span
  from the closing mark of the first to the opening mark of the second (`" and "`), since the
  pattern has no notion of which mark opens. A table cell's quoted value, a Markdown link
  title and an HTML attribute value: all clear (0, 0, 0).
- Fenced code as evidence: a board id inside a fence, and a `>` line inside a fence, clear the
  claim above (pre 0, delta 0, head 0: citations and blockquotes read raw lines, fenced or
  not; pre-delta behaviour, reached further by the wider window). JSON or shell string quotes
  in a fence right below: pre 1, delta 1, head 0: at HEAD `_code_free_lines` leaves fenced
  lines untouched, so their quote marks count; that is the later commit `7ef98da5`, not the
  delta. In the delta the same lines clear only when the window cuts the fence (R11).
- Allow marker reach: a reasoned marker on a list item's first line and a second claim 8
  lines down: pre 1, delta 0, head 0.
- Exempt file and the coverage line: a tree whose only file is `docs/decisions/0009-x.md`
  with two bare "He ruled ..." lines -> `✓ attribscan clean — no attribution to the principal
  without his words (1 file(s) read).` · `coverage: 1 file(s) opened · 4 line(s) read` ·
  JSON `scanned_files: 1`, `scanned_nothing: false`. Nothing says the file was exempt.
- `python3 -m unittest test_floor -k attribscan`: 2 tests OK. `python3 -m unittest
  test_ignore_deferments -k attribscan -k Attrib`: 1 test OK. (Targeted; the whole of
  `test_floor` not run: the brief does not ask for it and the machine load was above 500.)
- A8 by diff: `b43eb0bc`'s hunks in `attribscan.py` start at old lines 104, 117, 181, 239,
  248 and 530: constants, patterns, the block and claim functions, `scan_text`, `_selftest`.
  No hunk in `scan_staged`, `scan_against`, `scan_tree`, `render`, `_main`,
  `ATTRIBUTION_WARN_UNTIL` or `ALLOW_RX`. Planes, date, exit codes and the marker's grammar
  are unchanged by the delta. NOT RAISED, except the marker's reach and the coverage line
  above.
- Finding prefix: `git grep -l -E '\bAQ[0-9]+\b'` over `docs/reviews docs/roadmap`: 0 files;
  whole tree: 0 files. `AQ` is free.
- `decisions` directories in the tree: `docs/decisions` (24 `.md` files) and
  `docs/build/templates/docs/decisions` (2). Pre-delta hits under `docs/decisions`: 16 in 11
  files. All 16 read (5 in the removed sample, 11 more as D1-D11): 7 are attributions with no
  words of his in the window (R34, R50, R51, D1 "the principal's ruling, 2026-08-23", D2
  "Mike then ruled the running number carries no meaning", D3 heading "— Mike's ruling", D9
  "which is his instruction"); 2 unsure (D6, D10); 7 not real (pending, generic, or a
  `reviews/` path beside them). Census row `REC18`
  (`docs/method/census/2026-11-16-1142-record-review-concurrency.md` line 101) records that
  ADR acceptance by the principal is "directive-only" and that a status flip "with no citation
  of him" is the diff-visible failure.
- `SECURITY.md` (read whole, 64 lines): "a scanner in `tools/` ... that can be induced to pass
  unsafe content" is in scope, reported privately until a fix exists. `REVIEW.md` lens 4
  routes a confirmed security finding in shipped tooling there as well. Noted for the
  orchestrator and the principal: this verdict is public on push.
- `/security-review`: NOT RUN, discharged with grounds: it reads the session's pending diff;
  the delta is landed and the worktree was clean, so there was nothing for it to read, and
  once act 1 is written the only pending file is this brief, which must never be scanned
  (`REVIEW.md` lens 4, the SL2 caution). Lens 4 was worked by hand (probes above).
- Fleet extension (the brief's "may extend"): NOT RUN in act 1. Two whole-tree runs over every
  sibling repository at a load average above 500 would starve the other passes. Count-only,
  if run in act 2.

### Act 1 written (2026-12-27 22:46 UTC)

- Act 1 appended to the brief below a `---` divider; Status line updated. `git status --short`:
  only the brief is modified (731 insertions, 2 deletions). Nothing committed by the reviewer.
- Floor text scanners run over the brief, read-only, to see the addition trips none:
  `reviewscan`, `datescan`, `leakscan`, `secretscan`, `linkscan`: clean, exit 0; `spellscan` and
  `wrapscan`: the file is excused by their ignore files (records). `attribscan` whole-file on
  the brief: result below (report only).
- Verdict: Not ready to use. Tally: 1 MAJOR / 4 MODERATE / 4 minor / 2 notes (AQ1 to AQ11).
- Nothing on the barred list was read in act 1. Not opened: `docs/sessions/`, any prior verdict,
  the `160` and `990` board sections beyond the pointer's title line, the `320/100` item,
  `CHANGELOG.md`, any commit message body, the held sibling.
- `python3 tools/attribscan.py --root <WORKTREE> <the brief>`: "clean", 0 findings, 1081 lines read.

## Act 2

### Release and state (2026-12-27 22:53 UTC)

- Release message received from the orchestrator: act 1 committed as `e4df227e`; the held copy
  at `<HELD_COPY>` may be read in place, with the items barred until phase 2. (Verbatim in the
  verdict's provenance.)
- `git log --oneline -1` in `<WORKTREE>`: `e4df227e review: act 1 of the attribscan
  claim-and-evidence cold pass (160/2140)`; `git merge-base --is-ancestor e4df227e HEAD`: exit
  0; tree clean. `uptime`: load 355.
- Reading order: the pointer `160/2140`; the item `320/100`; the three commits' message bodies;
  the changelog entry; the `160/1330` pointer and verdict; the builder's session record if one
  is found; the barred-path figure samples; the held copy last.

### Barred items opened (2026-12-27 ~22:56 UTC), in order

- `docs/roadmap/160-doctrine-review-owed/2140-…md` (31 lines, whole): refs only; names the open
  sibling `160/1330` ("its findings wait for the principal, and this delta is later work").
- `docs/roadmap/320-…/100-…md` (164 lines, whole). The builder's 2026-12-14 note, lines 122-164:
  fleet whole-tree runs over this repo and 30 others, seeds 20261215 to 20261218; hits 3,816
  before, 1,292 after ("the first build gave 1,203": a first round inside this delta);
  precision 134 of 200 real (67%, 60% to 73%), 31 evidence missed, 25 not an attribution, 10
  unsure; recall cost 12 of 100 removed real, 3 unsure (12%, 7% to 20%); "about 74% of the old
  one's real hits (roughly 61% to 84%)"; the 12 lost: 2 under `decisions/`, 8 with the
  principal named in another sentence or a heading, 2 "whose nearby "evidence" is about a
  different matter". "What still fools it" includes "a quote or citation that sits within the
  window but is about something else (inherent in proximity, and the same hole hides a real
  claim)". Recommendation: "I would not block on 2027-02-08 on this evidence alone". Bar
  answers: worst failure "an invented "he ruled" passes because an unrelated quote or citation
  sits within 8 lines". The dated-`ruled` rule was added after "the removed sample showed that
  was the biggest single loss". No mention of a fleet probe by exit code.
- Commit bodies. `b43eb0bc` (Sonnet 5.5 trailer): restates the owed list, "Each rule has a
  test of the false hit it removes and of the nearby real claim it must still catch", the
  figures as in the item. `68de5a95` (Opus 5.5): "Worked examples named private repos; the repo
  is public." `40902b81`: subject only.
- `CHANGELOG.md` 1178-1186: "Each loosening has a test ..."; "about 67% of hits real (was about
  31%), about 74% of the old scanner's real hits still found; counts in the item"; "Adopter
  action. None."
- `docs/roadmap/160-…/1330-…md` (62 lines, whole) and the prior verdict
  `docs/reviews/2026-11-14-0210-attribscan-unquoted-attribution-cold.md` lines 304-747 (its
  act 1, findings AT1-AT15, reconcile and AT16). Verdict FAIL, 1 MAJOR (AT1). AT1's counsel
  (lines 514-519): a quotation "in the attribution's own sentence or the next line"; a board
  id, `transcript` or `session <hex>` "only when it follows the attribution word in its
  sentence"; "publish the measured precision".
- `docs/roadmap/420-…/060-the-open-review-findings-sorted.md` lines 147-152 and 222-236 (read
  for AT1's standing): AT1 is listed among choices put to the principal ("Should the five
  checks whose blocking dates a session picked wait until their faults are fixed?"); "fixed or
  moot: AT2 AT11".
- Sessions: the builder's record
  `docs/sessions/2026-12-14-1011-queue-run-accepted-fixes-and-findings-sorted.md` (grep for the
  scanner, and lines 36-46); the brief-writer's record
  `docs/sessions/2026-12-20-1346-brief-160-2140-attribscan.md` (27 lines, whole).

### `160/1330` probes re-driven (`probes/at.py`; pre / delta / head)

- AT1's six false-clear sentences (`there is no transcript`, `"--warn"`, `100/200 of the
  budget`, `session deadbeef`, `ADR 9999`, inch marks): still cleared, 0/0/0. `("no")`: 0/1/1
  (fixed by the short-quote rule).
- AT1's paraphrases: `Mike decided`, `He approved`, `Per Mike`, `At his request`, `his call`,
  `He said no`, `Owner ruling 2026-08-23`, `The owner's call`: unread before and after (0/0/0).
- AT11: `The court ruled`, `A ruled notebook`, `await Mike's ruling round`, `may have been
  ruled`: 1/0/0 (fixed). `Monday's ruling`, `The Court's directive`, `Python's directive`, `he
  directed the film`, `he instructed the class`: 1/1/1 (left).
- AT2: a quotation closing on line 5: 1/0/0 (fixed). Its named real instance
  (`210/230`, line 30): flagged by pre, not by delta or head. An italic quotation with no
  quote marks: 1/1/1.
- AT10: `Ngāio ruled it on Monday.`: 1/0/1: the delta's new name pattern was ASCII-only, so
  the delta dropped a macron name the old scanner read; repaired by `7ef98da5`.

### The figures, barred paths — current hits: seeded 40 of 221 read

Command: `fig/sample.py current 40 1 40 barred` (seed string `2140272148:current:barred`).
Files are records (prior verdicts, the session log, the done archive, the changelog); windows
are not quoted here beyond a phrase. R / N / U as in act 1.

- N (9): C2 (generic "ruled or automatic"), C3, C7, C10, C32, C37 (a ruling still to come: "the
  principal's ruling on PU-2", "behind Mike's ruling", "closes on Mike's ruling", "Owed ...
  Mike's ruling"), C9 ("whatever is ruled here"), C23 (a section title), C31 (a question).
- U (5): C5, C14, C17, C22, C39 (each names a document, section or store where the ruling is
  said to be held).
- R (26): C1, C4, C6, C8, C11, C12, C13, C15, C16, C18, C19, C20, C21, C24, C25, C26, C27, C28,
  C29, C30, C33, C34, C35, C36, C38, C40.

Barred-path precision: 26/40 = 65% (Wilson 50% to 78%); 31/40 = 78% with unsure as real.
Whole tree, weighting the open census (78 or 89 of 99) with this sample (221 hits): 69% with
unsure not real (59% to 78% on the barred sample's interval); 81% with unsure real. The
README's and the item's 67% (60% to 73%) sits inside that. Kept-hit windows read in all: 139.

### The figures, barred paths — removed hits: seeded 40 of 580 read

Command: `fig/sample.py removed 40 1 40 barred` (seed string `2140272148:removed:barred`).
Population by reason: not a claim now 466, cleared by evidence 114, `decisions/` 0.

- [ev] 10 read: all N. Eight are rightly cleared (R3, R6, R16: his quoted words; R9, R22, R33,
  R35, R40: a `reviews/` link to the verdict whose findings the line says he ruled); two are
  not claims at all (R5 pending, R13 a title).
- [nc] 30 read: FM 6 (R14 "ruled at the 2026-08-04 sitting"; R23 and R27 "— ruled *fix*" in a
  decisions list headed with his name; R24 "RULED: accept."; R37 heading "both recommendations
  ruled", his name in the next sentence; R39 heading "(Mike, 2026-07-23 — D1–D5 ruled)");
  U 2 (R19, R36); N 22 (pending, negated, "as ruled", adjective, a second trigger on the
  continuation line of a claim that is still flagged).
- Share of removed hits that were real, barred paths: 6/40 = 15% (Wilson 7% to 29%); with
  unsure, 8/40 = 20%. Narrowing removals: 6/30 = 20% (10% to 37%) real. Evidence-cleared: 0/10
  false clears.

### The figures, barred paths — the evidence-cleared stratum: seeded 24 of 114 read

Command: `fig/sample.py cleared 24 1 24 barred`. (Three of the 24 are also in the 40 above.)

- N 19: fourteen rightly cleared (his quoted words, a `>` quotation of him, a `reviews/` link
  to the verdict that holds the decisions, "quoted in the ADR"); five not claims (a ruling
  still to come, "Nothing ruled", a governance statement).
- U 5 (EC2, EC3, EC6, EC16, EC20): the outcome looks right, the reason does not: the text
  names in prose where the ruling is held ("dispositions in the verdict file"), and what the
  scanner matched was something else (a quoted phrase of a finding, an `ADR` number about the
  subject, a board id of the work item, "the board's, not his").
- FC 0. So in the record stores the widened rules clear rightly: 0 of 24 false (Wilson upper
  bound 14%), against 12 of 22 on the open paths.

### The figures — both strata together

- Removed real, whole tree, by reason (open sample rates on 142, barred rates on 580, the 16
  `decisions/` hits as a census): cleared by evidence 26 + 0; not a claim now 12 + 93;
  `decisions/` 7. About 138 of 722 = 19% with unsure not real (29% with unsure real).
- Kept real, whole tree: 78 + 221 x 26/40 = about 222 of 320.
- Share of the old scanner's real hits still found: 222/(222+138) = 62%; taking the sample
  intervals at their ends, 46% to 74%. The item's figure is 74% (61% to 84%), on the fleet.
- False clears as a share of evidence-cleared hits: 26 of 162 = 16% on the whole tree; 55% on
  the open paths (live board items, doctrine, tool docs); 0 of 24 in the record stores.
- False misses by narrowing: about 105 of 544 = 19%; most are a decision line whose ruler is
  named only in the heading above it or in the next sentence.
- Windows read for the figures in both acts: current 139 (99 + 40); removed 124 (60 + 40 + 24,
  three shared); plus the 11 further `decisions/` windows.

### The held copy and the last checks (2026-12-27 ~23:00 UTC)

- `<HELD_COPY>` read whole, in place (86 lines): the brief-writer's re-run results (exit codes
  as mine; whole-tree 318 and 1,025 at `2b4b9c3d`), ten probe sentences, thirteen seeded
  questions. Read after every other barred item. Not copied anywhere.
- Its probes against mine: `His ruling did not allow ...` 0, `He ruled the 12" rack ...` 0,
  `100/200 tests pass` 0, `infra/decisions/notes.md` 0, `.../decisions-log/notes.md` 1, `the
  word "proxy" was used` 0: all consistent with `probes/a1.py`, `a2.py` and `staged.py`.
- Question 13, second pattern (`probes/redos3.py`, CPU seconds at HEAD, N = 4000 / 8000 /
  16000): "never" + N x "ever ": 0.04 / 0.09 / 0.15; N x "never ever ": 0.08 / 0.17 / 0.33; N x
  "if the ": 0.02 / 0.04 / 0.08; N x "not the " before `his ruling`: 0.07 / 0.12 / 0.24.
  Linear. NOT RAISED for `_PENDING_BEFORE_RULED_RX` and `_PENDING_BEFORE_ROLE_RX`.
- Question 9: `grep -n -i "exit code|by exit|fleet"` over the builder's session record: one
  unrelated row; the item `320/100` has the word "exit" once, in the owed list itself; neither
  commit body nor the changelog entry mentions a probe by exit code. Candidate AQ13.
- `git show --stat 938edaec` and its diff: three fixtures in `test_ignore_deferments.py`
  changed from `Ruled.` to `He ruled.` thirteen minutes after the landing (the builder's
  session record: "`main` was red for about eight minutes ... landed without the tests that
  depend on it"). Corroborates AQ4's class.
- Reconcile decisions, with the criterion for each:
  - AQ1 stays MAJOR, reach amended: the 55% is an open-path figure; record stores 0 of 24.
    Criterion for keeping it: like-for-like against the prior pass's sample on non-barred docs
    (9 false of 37 old clears; 12 of 22 new), the gate probes, and the standing AT1.
  - AQ2 stays MODERATE: 6 of 30 in the records, the heading-scoped decision line.
  - AQ5 MODERATE -> minor: the item holds n, intervals, seeds, reader and limits; the README's
    pointer reaches them.
  - AQ10 note -> minor: the body of `68de5a95` calls the replaced names private repositories.
  - AQ12 (minor) and AQ13 (note) formed at reconcile.
  - No other severity moved. Verdict word unchanged.
- Fleet extension: NOT RUN in act 2 either (load 355 at its start).

### Act 2 written (2026-12-27 23:02 UTC)

- The reconcile appended to the brief below act 1; act-1 text untouched (`git diff --stat`:
  272 insertions, 4 deletions, the four being the old Status lines). Status line updated.
- `reviewscan`, `datescan`, `leakscan`, `secretscan`, `linkscan`, `attribscan` over the brief:
  all clean, exit 0.
- Verdict: Not ready to use. Tally after the reconcile: 1 MAJOR / 3 MODERATE / 7 minor / 2
  notes (AQ1 to AQ13).
- Scratch: the `reviewer/` directory under the session scratchpad deleted (probes, the three
  scanner copies, the mutation copy, the figure sets and samples, the drafts). No capture of
  any live system was made. Nothing committed or pushed by the reviewer.
