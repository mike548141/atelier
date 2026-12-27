# Cold pass — `attribscan` decides what counts as a claim and what counts as its evidence (`320/100`) (`160/2140`)

**Status: ACT 1 WRITTEN 2026-12-27 UTC — the reviewer's own findings are below the divider: Not
ready to use, 1 MAJOR / 4 MODERATE / 4 minor / 2 notes. Phase 2 (the deferred reading and the
reconcile) is not yet run. Queued 2026-12-20 UTC; run on the review tier (Fable) in the weekly
review drain the principal ordered.**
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
