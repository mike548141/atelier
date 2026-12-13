# Cold review — a pointer's upper bound is the commit that lands it, and `pointerscan` flags a symbolic one (`160/1930`)

**Status: ACT 1 WRITTEN 2026-12-13 UTC — PASS-WITH-FINDINGS (1 MAJOR, 7 MINOR, 2 NOTE), below
the divider. Act 2 (the reconcile against the intent record and the held sibling) has not run.**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1930-rule-4-cold-pass-queued-pointer-bound-names-no-symbolic-ref.md`

**Pass type:** code and doctrine cold pass, per `docs/method/REVIEW.md` rule 4: a sentence in
rule 4 that every author of a queued pointer obeys, and a grammar check every queued pointer
meets. Both are doctrine by function (rule 3).
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the
pass. A session that cannot run on it stops (rule 4).
**Finding prefix:** none set by the pointer; take one with no collision under `docs/reviews/`
or `docs/roadmap/` (`MB` was free when this brief was written) and say so in the verdict.
**Size of this pass:** small. Two commits: a 9-line rewording of rule 4, about 80 lines added to
`tools/pointerscan.py`, 92 lines of tests, 6 lines of README and 10 of changelog.

**Why it earns a review.** A queued pointer's delta is what a later, independent session
reviews; rule 4 exists so that session never reviews its own commits. The worst failure is **a
symbolic or otherwise moving bound the check calls clean**, so a taker reads a delta that has
grown past the landing, possibly over commits it wrote itself, with a green scanner behind it.
The second is the opposite: the new "lawful form" is itself ambiguous (which commit "lands" a
pointer that was later widened?), so the rule moves the drift from the ref to the sentence
while the check reads it as settled. The check is warn-only and its tests pin only the forms
the builder thought of; a pointer that wrongly passes reads the same as one that rightly does.

## Spawn provenance

- **Author of the work under review:** session `4c77ea94` (`atelier-73`, Opus 5.5),
  principal-opened by `/atelier:work run`, and the Sonnet worker it dispatched, which wrote the
  change (per the queue pointer). The finding it answers was handed up from a public child by
  a 2026-09-20 rule-4 pass; part (a) of it was applied by queue run `d0ca5d24` on 2026-11-09 and
  is not this delta. The authoring session queued this pass and neither briefs nor takes it.
- **Who wrote this brief:** an Opus 5.5 subagent worker of headless brief-writer session
  `8a554ca5`, which the principal's review drain started on 2026-11-29; the session handed it
  the item numbers and the method and commits what it wrote. It wrote no part of the delta.
  **Off-tier for review, disclosed: the brief-writer forms no finding and writes no severity**,
  ran no review, used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** `8a554ca5` and its workers (whoever writes
  a brief does not run it); `4c77ea94`, its worker and everything it started or instructed.
- **Contact, disclosed (rule 4):** the worker's only instruction came from `8a554ca5`: its launch
  brief (item numbers, the method, the header shape, landing steps, where the held sibling goes)
  and one later message correcting how this provenance line names the writer. Neither carried
  any framing of the delta. No author session contacted it.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (path placeholders in this public repo).
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch brief; `CLAUDE.md`; `docs/method/REVIEW.md` lines 25–315 (which include the delta's
  rule-4 sentence); the review skill's `brief.md`; the brief parts of two earlier briefs for
  house form; the queue pointer `160/1930` whole; the intent record `320/420` whole, **including
  both DONE notes and the review-owed note (the author's account of what was built, the measured
  "flags 0 open pointers", and its own worst-failure statement)**; the delta read body-free
  through `coldsweep --commit`; a grep for symbolic bounds across `skills/`, `docs/method/`,
  `docs/build/` and `instruments/`; commit subjects. It did not open any verdict or a delta
  commit's message body. Its harness also loaded user-level and repo instruction files, which
  hold private context this brief does not carry. Everything evaluative it formed is in the
  held sibling.

## The acceptance test

No record the brief-writer read carries a ruling of the principal's on this change. Judge it
against:

- The defect the hand-up names (summarised, not quoted, to keep the author's framing out of the
  ask): a pointer written in the landing commit cannot name that commit's SHA, so it names a
  symbolic upper bound that moves after landing, and the grammar check called such a pointer
  current. Its proposed fix (b) is that the pointer spells the upper bound self-referentially,
  "mechanically resolvable", and the check reds a symbolic ref. Whether the delta's form is the
  one proposed, and whether the check is the strength proposed, are yours to test.
- `REVIEW.md` rule 4 as a whole: landing = queuing in the same commit; the several-commit
  series rule; the taker's pin of a moving bound (part (a), retained); the pointer as a ceiling
  (refs only, no evaluative account).
- `tools/README.md` § *pointerscan* and the scanner's own docstring: what each detector promises
  and its warn-only status. REVIEW.md V1: a check's green may not be stronger than what it
  examined.

## What the work is

The pointer names its delta as every commit on `main` after `3899e84a` up to and including the
commit that lands the pointer, on the paths `docs/method/REVIEW.md`, `tools/pointerscan.py`,
`tools/test_pointerscan.py`, `tools/README.md`, `CHANGELOG.md`. That commit is `880e68c1`. In
the range:

- **`865b430d`** — `pointerscan: flag a queued pointer whose delta's upper bound is a symbolic
  ref` (`REVIEW.md`, `tools/README.md`, `tools/pointerscan.py`, `tools/test_pointerscan.py`;
  it also edits the board index and the intent record).
- **`880e68c1`** — `board 320/420, 160/1930: review owed on the bound rule; changelog` (the
  `CHANGELOG.md` entry dated 2026-11-28; the rest is board).
- `639cee87` is in the range and touches only the board (a claim on another item): not delta.

First confirm your tree holds the delta, then read it body-free:

```
git merge-base --is-ancestor 880e68c1 HEAD; echo "exit=$?"
python3 tools/coldsweep.py --root . --commit 865b430d --path docs/method/REVIEW.md \
  --path tools/README.md --path tools/pointerscan.py --path tools/test_pointerscan.py
python3 tools/coldsweep.py --root . --commit 880e68c1 --path CHANGELOG.md
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). Always pass `--path`: both commits edit board files (the intent record, this pointer,
the index) that are barred until phase 2.

**Later commits on the delta paths.** `git log --oneline 880e68c1..HEAD -- tools/pointerscan.py
tools/test_pointerscan.py docs/method/REVIEW.md` listed one, `8888bcc6` (line-marker review-by
dates in four scanners, `pointerscan` among them), at `78bf586e`, the HEAD this brief was written
at. It is out of scope except where it changes, undoes or contradicts a line this delta wrote
(the allow-marker path the delta's `test_a_scoped_marker_exempts_it` exercises is the obvious
place). Later commits on `tools/README.md` and `CHANGELOG.md` are out of scope on the same terms.
Attribute every line you judge (`git blame`) and say in your scope line which later commits you
met.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

1. Rule 4: "the author spells the upper bound self-referentially — 'up to and including the
   commit that lands this pointer' — and never as a symbolic ref (`..HEAD`, `..main`), which
   `pointerscan` flags." The taker's pin of a moving bound stays.
2. The check fires on an upper bound that is `..HEAD`, `...HEAD`, `..main`, `..origin/main`,
   `..origin/HEAD`, `..HEAD~N`, `..HEAD^`, and "up to / through / until <ref>" or "to HEAD" in
   words; "A hex SHA never matches (the ref names are literal), and the lookahead stops
   `..main.py` or `..HEAD/x` reading as one."
3. "Bare 'to main' is not matched (prose says 'merged to main'); 'to HEAD' is."
4. "A sentence that also writes the self-referential form … is the lawful spelling and is not
   flagged, so a pointer that explains the form beside the ref stays silent"; a ref in a later
   sentence is still flagged.
5. "A pointer whose pass has already returned a verdict is history, not a queued bound", and is
   not flagged; nor is a `[x]` item; a scoped allow-marker exempts it.
6. It is a leg of the `grammar` detector, so "the kinds other tools pin stay three"; it stays
   warn-only and the `--json` output stays machine-readable.
7. The changelog: "On atelier's tree it flags no open pointer"; "Adopter action. None."

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and
live behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is
in scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** part (a) of `320/420` (the taker's pin, landed 2026-11-09 by another run) except
as this delta rewords it; `pointerscan`'s other detectors and legs, except as the new leg shares
their parse (`_SENTENCE_END`, `_LANDED`, `strip_code`, the allow-marker path).

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself first. Is the
   self-referential sentence actually resolvable to one commit by a later taker, mechanically,
   in every case rule 4 allows (a pointer widened in a later commit, a several-commit series, a
   pointer moved between files, a squash)? Does any tool resolve it, or is "mechanically
   resolvable" left to the reader? Is a warn-only check the right strength for a rule whose
   breach defeats rule 4's spawn criterion?
2. **Correctness & quality.** Re-drive every claim above with synthetic pointers: other ref
   names a repo uses for its default branch, remote-tracking names, reflog and `@{u}` forms,
   tags, a ref wrapped across a line break, inside a markdown link, after a sentence break the
   splitter does not see, the self-referential form placed in the same sentence as a real
   symbolic bound. Find the false negatives and the false positives on ordinary prose.
3. **Completeness / harvest.** Every surface that teaches authors to write a pointer (skills,
   prompts, templates, the board legend) carries the new form and none still teaches `..HEAD`
   (V3); one home for the list of flagged forms (V4: docstring, README, `--help` text,
   changelog); the "flags 0 open pointers" measurement re-derived on your tree, open and
   closed pointers both; tests that stay green on a broken regex (mutate a scratch copy).
4. **Security & privacy**, mandatory: at design altitude, whether a moving bound the check
   misses lets a session review (and so launder) its own work, which is the independence
   rule 4 protects; at code altitude, the regexes' behaviour on hostile or very long pointer
   text (catastrophic backtracking, the class OWASP calls ReDoS), checked against an open
   catalogue. Aim `/security-review` at `tools/pointerscan.py` only from a clean tree, as
   *House rules* says; weigh a clean pass over markdown as nothing.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, on 2026-11-29 UTC, at HEAD
`78bf586e`, from the worktree root (the test line from `tools/`), under `nice`, with Python
3.14.6 on `PATH`; its results are in the held sibling. Read exit codes explicitly. Check
`uptime` first; run one heavy process at a time. The test module took nearly six minutes on a
loaded machine when the brief-writer ran it: give every line a long timeout.

```
cd tools && nice -n 10 python3 -m unittest test_pointerscan; cd ..
nice -n 10 python3 tools/pointerscan.py --selftest; echo "exit=$?"
nice -n 10 python3 tools/pointerscan.py; echo "exit=$?"
```

**The measurement** "on atelier's tree it flags no open pointer" is a claim as of 2026-11-28:
re-derive it at your HEAD from the third line's output (count the moving-bound findings), and
say how many pointers it read.

## House rules for this run

- **Live systems:** read-only. A check that needs a write is marked NOT RUN, with why. No push,
  no write to GitHub, no write to any child.
- **Never print a secret** or any personal data. Probes use synthetic pointers under your
  scratchpad, deleted when you finish.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file.
  Other sessions may be live on this machine: touch nothing outside your worktree and
  scratchpad. Child repos are read-only and reported by count only, never by name or path.
- One heavy process at a time, foreground, with a long timeout. Never run an installed tool by
  bare name from `PATH`: use `python3 tools/<x>.py` from your worktree.
- `/security-review` reads the session's pending diff, not this delta. Aim it at the code by
  reproducing the diff in a scratch clone, or discharge it by grounds and do the code-altitude
  read by hand, never with this brief or its sibling dirty.
- This pass is pending while you run it: anything you write to the session log, the pointer or
  a commit subject before phase 2 names the sibling by file only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo
  is PUBLIC: quote no secret, email address, private repo name or path, and name no child.
- Rule 3: the findings are the principal's to decide; nothing is applied by the pass.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order; the log is
on rule 2's barred list.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's phase-1 findings are committed -->

Rule 2 bars until phase 2: `docs/sessions/`, `docs/roadmap/990-done-before-the-split/`, every
prior verdict in `docs/reviews/` (the 2026-09-20 pass that raised the hand-up among them), both
delta commits' message bodies, every item under `docs/roadmap/160-doctrine-review-owed/` beyond
its title (this pass's pointer included), and the intent record beyond its first line, since its
DONE and review-owed notes carry the author's account:

- `docs/roadmap/320-child-filed-findings-via-pointing-up/420-a-queued-review-pointer-may-name-a-moving-bound.md`

The held sibling, `atelier--2026-11-29-1930-pointer-bound-no-symbolic-ref-cold.deferred.md`, is
kept outside the tree by the orchestrator and released to you once your findings are committed.
The delta's own docstring, comments, README and changelog lines carry the author's account of
why; they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/420-a-queued-review-pointer-may-name-a-moving-bound.md \
  "\.\.HEAD|lands this pointer|moving bound|_SELF_BOUND"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the delta is in your tree (`merge-base`, above), pin your HEAD, reproduce the floor
   and the re-run lines.
2. Phase 1: name your load-bearing assumptions, work the four lenses and V1–V7, and write your
   findings, numbered with your prefix, each with its evidence and a counselled fix, below a
   divider in this file. Commit them. That commit is the point after which deferred material
   may be read.
3. Phase 2: open the intent record, then the released sibling. Reconcile: say for each seeded
   question whether your findings already answer it, and add any finding it surfaces as formed
   at reconcile. Fold the sibling below the verdict, verbatim.
4. Close with **PASS**, **PASS-WITH-FINDINGS** or **FAIL**, and record your method beside the
   findings: what you examined, in what order, for which check, each with its exact command or
   file and line and its result, and what you left out and why (`REVIEW.md` § *The lifecycle*).
   The findings are the principal's to decide (rule 3).

---

# Verdict — act 1 (phase 1, written before any deferred material was opened)

**PASS-WITH-FINDINGS — 1 MAJOR, 7 MINOR, 2 NOTE.** Written 2026-12-13 UTC. Finding prefix `MB`
(a count-only search for `MB<n>` under `docs/reviews/` and `docs/roadmap/` returned no file).
The findings are the principal's to decide (rule 3); this pass applied nothing.

**In one paragraph.** The rule-4 sentence is right for the case it names, and every claim the
delta makes about the forms it lists reproduces. The check is weaker than its words: it knows
seven spellings of a moving ref and reads every other moving bound as clean, including the
lawful sentence with `HEAD` put in it and a delta with no upper end at all, one of which sits
on an open pointer on this tree (MB1). The lawful form itself resolves cleanly for all sixteen
pointers that use it today, but no rule or tool says how to resolve it, the plain command
returns nothing for a pointer added in a merge, and a widened pointer has no named form (MB3).
Not a FAIL because nothing here leaves a pointer worse placed than before the delta: the
taker's pin stays, the check is advisory, and the recorded case (`..HEAD`) is caught.

## Provenance (V7)

- **Reviewer:** a fresh session run for this pass alone, model id `claude-fable-5-2` (Fable,
  the principal-named review tier, checked at selection). It wrote no part of the delta or the
  brief.
- **Spawned by** headless orchestrator session `5c06674e-2167-4eb1-8687-4b5b2d6feba8` (Opus
  5.5), itself started by drain session `0c4e71bc-fe98-49a7-969d-5b0d98d7c08b` (Opus 5.5).
  Both are rule-4 off-tier orchestrators, disclosed: they hold the context partition and
  commit the records, form no finding and write no severity. Neither wrote the brief or the
  delta. The pass runs under the principal's drain order of 2026-12-13.
- **Not started or instructed by** the brief's barred sessions: `8a554ca5` and its workers,
  `4c77ea94`, its worker or anything it started or instructed. No author session contacted
  this reviewer.
- **Barred-set choice** (the orchestrator's): the brief's list, unchanged.
- **Partition:** the held sibling was kept out of the tree and was not looked for. The release
  message had not been sent when this act was written; it is recorded in act 2.
- **Review worktree:** `<WORKTREE>` (a linked worktree named `atelier-160-1930-0613`), HEAD
  `4955f92c` throughout. Read-only to the reviewer except this file. Scratch probes lived
  under a temporary directory and are deleted at the end of the pass.
- **Spawn prompt:** quoted in full at the foot of this act, each absolute path replaced by a
  placeholder (`<WORKTREE>`, `<BRIEF>`, `<REVIEW_LOG>`) and the lines re-wrapped to this
  file's width; no other word changed.

## Scope and disclosures

- **Delta read:** `865b430d` on `docs/method/REVIEW.md`, `tools/README.md`,
  `tools/pointerscan.py`, `tools/test_pointerscan.py`, and `880e68c1` on `CHANGELOG.md`, both
  through `coldsweep --commit` with `--path`. No message body, no board file of either commit.
- **Later commits met on the delta paths:** `8888bcc6`, `7f144324`, `29e21532` (`git log
  --oneline 880e68c1..HEAD` on the three paths the brief names). `git blame` gives every line
  judged below to `865b430d`; none of the three changed, undid or contradicted a delta line.
  Later commits on `tools/README.md` and `CHANGELOG.md` were not read.
- **Exposure, disclosed.** To re-derive the measurement "open and closed pointers both", as
  lens 3 asks, scripts read the item files of `docs/roadmap/160-doctrine-review-owed/`
  mechanically and printed counts, matched bound tokens and, for about twenty items, the delta
  clause or the first sixty characters. That is body text beyond the title, which the
  deferred-reading section bars. What was met: bound clauses, widening notes, process phrases
  ("until act 1 is committed"), session ids. Nothing read was an account of this delta. This
  pass's own pointer was read only as far as its bound clause. `docs/reviews/` was touched by
  one count-only prefix search (file counts, no content). `--include-barred` was not used.
- **Start-up reading:** the session-log step was skipped. The repo's instruction files were
  loaded by the harness.
- **Sibling checkouts** were read once, read-only, for counts (MB6): thirty repos, none named here.
- **Left out, and why.** `/security-review`: NOT RUN; it reads the session's pending diff, the
  delta is landed, and the only dirty file in the tree is this brief, so the lens was done by
  hand (below). The full `tools/` suite: not run; only the brief's three lines and the delta's
  test class under mutation, which is what the findings need. The scanner's other detectors,
  except where the new leg shares their parse (non-goal).

## Load-bearing assumptions, named first (lens 1)

Written to the review log before any probe ran.

- **A1.** "The commit that lands this pointer" resolves to one commit for a later taker in
  every case rule 4 allows, and something resolves it mechanically. *Holds in the plain case;
  fails for a merge-added pointer and is undefined for a widening: MB3.*
- **A2.** The moving refs worth catching are a short literal list. *False: MB1.*
- **A3.** A sentence that holds the self-referential words never also holds a real symbolic
  bound. *False: MB2.*
- **A4.** `_LANDED` matches only a pointer whose own pass has returned. *Mostly; MB9.*
- **A5.** A warn-only leg the author runs is strong enough. *Open: MB8.*
- **A6.** A bound is written in a shape one of the two regexes sees. *False: MB1.*
- **A7.** The extra self-bound alternates the regex accepts (adds, introduces, writes; file,
  item) mean the same resolvable thing as the one form the rule names. *Untested by the delta:
  MB7.*
- **A8** (found while probing). Every queued pointer is an item the scanner treats as a
  pointer. *False: MB5.*

## Findings

### MB1 — MAJOR — the check knows seven spellings; every other moving bound reads clean

`_REF` is a literal list (`HEAD`, `FETCH_HEAD`, `main`, `master`, `origin/HEAD`,
`origin/main`, `origin/master`) and the leg fires only when one of them follows range dots or
"up to / through / until / to". Anything else is silent, and silence is what a lawful pointer
also returns.

**Evidence** (synthetic pointer through `scan_text`, the bound swapped; each line below
returned no moving-bound finding):

- The lawful sentence with a ref in it: "after `a1cc5f2d` up to and including HEAD", "up to
  and including `HEAD`", "up to and including `main`".
- No upper end at all: "after `a1cc5f2d`", "since `a1cc5f2d`", "from `a1cc5f2d` onwards",
  `a1cc5f2d..` (which git reads as `..HEAD`).
- Other names for the same moving thing: `..@`, `..@{u}`, `..@{upstream}`, `..upstream/main`,
  `..refs/heads/main`, `..refs/remotes/origin/main`, `..develop`, `..trunk`,
  `..origin/develop`, `..ORIG_HEAD`, `..head`, a tag, any named branch.
- Words the two regexes do not carry: "up to the tip of `main`", "up to the current HEAD", "up
  to the latest commit", "to `main`", "till HEAD", "(upper bound: HEAD)", "between `a1cc5f2d`
  and HEAD", "up to **HEAD**".
- Layout: a range wrapped after the dots (`a1cc5f2d..` at a line end, `HEAD` on the next) is
  silent, because the item's lines are joined by a space and `_SENTENCE_END` then cuts the
  sentence after the dots; "`a1cc5f2d` .. `HEAD`" the same.
- **Live on this tree:** `160/1780` is an open pointer the scanner reads, and its delta is
  "the commits citing `180/220` and `180/230`, on `main`, since `69dbeb3b`": no upper end. The
  moving-bound leg says nothing about it (the citation leg flags it for a different reason).
  It predates the delta, so the changelog's "flags no open pointer" was true and an open-ended
  bound was on the tree when it was written.

**Rule it breaks.** V1: the check's silence is stronger than what it examined. `REVIEW.md`
rule 4 now says the author writes the bound "never as a symbolic ref (`..HEAD`, `..main`),
which `pointerscan` flags", and the README says "The lawful form is self-referential"; a
reader takes a quiet scanner to mean the bound is fixed. This is the worst failure the brief
names. It is shown by constructed cases and one live instance, and its kind is the silent one:
a check that reads clean while not checking.

**What limits the harm.** The check is advisory; rule 4 keeps the taker's pin of a moving
bound; no pointer on this tree or in thirty sibling checkouts carries a real symbolic bound
today.

**Counselled fix.** Turn the leg round: read the delta sentence of an unlanded pointer for a
bound it *recognises as fixed* (a hash range, a list of hashes, or a commit named by what it
does to the board: "the commit that lands this pointer", "the commit that closes `NNN/NNN`"),
and warn when it finds none. A deny-list has to guess every spelling; an allow-list fails
towards the warning. If the deny-list stays, at least add the open-ended delta, "up to and
including <ref>", `@`, `@{…}`, `refs/…`, `upstream/…` and a range wrapped at the dots, and say
in the README and in rule 4 that the list is examples the check knows, not the rule's edge.

### MB2 — MINOR — the self-referential words silence every ref in their sentence

`moving_bound` skips any sentence in which `_SELF_BOUND` matches. A sentence ends only at `.`
or `;` followed by a space, so in a pointer it is usually the whole delta clause.

**Evidence** (each silent):

- "`a1cc5f2d..HEAD`, queued by the commit that lands this pointer"
- "after `a1cc5f2d` up to and including the commit that lands this pointer, and for
  `tools/gadget.py` `b2dd6e3f..HEAD`" — two bounds, one lawful, one moving
- "`a1cc5f2d..main` (the session that writes this item took it from the board)" — the words
  are not a bound at all
- "`a1cc5f2d..HEAD`: the commit that adds this file is the last of the series"
- And the reverse: the lawful explanation "not `..HEAD`, which moves; up to the commit that
  lands this pointer" **is** flagged, because the `;` splits it.

The mixed shape is not far-fetched: a widening adds a second bound beside the first
(`160/1860` and `160/1680` do exactly that, in separate sentences today). Mutation: widening
`_SELF_BOUND` to any "this pointer / file / item" leaves all the delta's tests green, so the
silencer's width is not pinned.

**Rule it breaks.** Claim 4 is true as worded, but it trades a real miss for a convenience: V1
again.

**Counselled fix.** Drop the sentence-wide skip. The lawful form holds no ref, so it never
needs exempting; a pointer that wants to explain "not `..HEAD`" can carry the scoped
allow-marker, or the skip can be narrowed to a ref directly preceded by "not".

### MB3 — MINOR — the lawful form has no stated resolver, and a widening has no form

**What holds.** For all sixteen item files in the `160` section that use the words, `git log
--follow --diff-filter=A --format=%H -- <file>` returns exactly one commit, on the
first-parent line of `main`, with the words already in the file at that commit. `160/1930`
resolves to `880e68c1`, as the brief says.

**What does not.**

- **No resolver is named.** Rule 4 tells the taker to pin a *moving* bound to a SHA in its
  claim and record it in the verdict's scope. It says nothing of resolving the
  self-referential one, and no tool does it (`pointerscan --help` has no such mode; the sweep
  found none elsewhere). This brief pinned `880e68c1` by its writer's own care.
- **The plain command is empty for a pointer added in a merge.** In a scratch repo, a pointer
  file added in a `--no-ff` merge: `git log --diff-filter=A --format='%h %s' -- <file>` prints
  nothing and exits 0; it needs `--first-parent -m`. `CONCURRENCY.md` § *Orchestrated queue
  runs* prescribes that shape ("in this shape the landing is the orchestrator's merge … the
  orchestrator writes it in the landing itself"). On this tree the plain command is empty for
  15 of the 223 item files in the `160` section, each added in a merge. None of the fifteen
  uses the words yet; the shape is live.
- **A widening has no named form.** § *One open pass per subject* has a later change widen an
  open pointer's "paths and bound" in its own landing commit. "The commit that lands this
  pointer" names the first landing only. Live: `160/1860` holds the lawful sentence and then
  "Widened 2026-11-27 … up to and including the commit that closes `115/560`"; `160/1680` is
  widened three times, each "by the commit closing" or "for" an item. Those are fixed bounds,
  but resolving one means reading board history, not running a command.

**Rule it breaks.** The hand-up, as the brief summarises it, asked for a bound that is
"mechanically resolvable". Lens 1, A1.

**Counselled fix.** One sentence in rule 4: whoever briefs or takes the pass resolves the
bound to a SHA with a named command (`git log --first-parent -m --diff-filter=A --format=%H --
<pointer file>`), and records it in the brief and the verdict's scope, as for a pinned moving
bound. Name the widening form beside it ("up to and including the commit that closes
`NNN/NNN`", or "that widens this pointer for `NNN/NNN`"). Better still, have the board tooling
print the resolved SHA, so the form is resolved by a machine and not by each reader.

### MB4 — MINOR — two homes teach two forms, and practice follows the other one

`REVIEW.md` rule 4 (the delta) says the author "spells the upper bound self-referentially —
'up to and including the commit that lands this pointer'", and the README calls that "the
lawful form". `docs/method/CONCURRENCY.md` lines 1159–1178 teach the orchestrator a different
one: "The pointer names its delta by path and by the item the work closes ('the commit that
closes `NNN/NNN`')". The delta did not touch or point at it.

**Evidence.** Of the fifteen pointer files added after `865b430d`, read at their add commits:
four use rule 4's words (`1930`, `2020`, `2060`, `2070`); ten name a commit by the item it
closes, builds or lands; one gives a single hash. None is symbolic, so the purpose is met; the
rule as written is followed about one time in four.

**Rule it breaks.** V3 (a changed rule swept to every mirror site) and V5 (agreement with the
sibling doc). No skill, template or board legend teaches a bound form, so those two are the
whole surface.

**Counselled fix.** State the class once in rule 4 (a fixed bound: hashes already on `main`,
or a commit named by what it does to the board) with both spellings as examples, and have
`CONCURRENCY.md` point at it.

### MB5 — MINOR — the leg reads `is_pointer` items only: 35 of 146 open review items

The new leg hangs off `grammar_findings`, which runs only when `is_pointer` is true: the
queued glyph, or a bold claim phrase such as "review queued" or "cold pass owed". "Rule-4 cold
pass **queued**" in a title with no glyph is neither.

**Evidence.**

- Probe: `- [ ] 🎯 **Rule-4 cold pass queued: w.** Delta a1cc5f2d..HEAD.` and the same with no
  eye-flag return a `state` finding only; no moving-bound finding.
- At HEAD the scanner checks 1288 items in 1004 files. `is_pointer` is true for 36; the leg
  reads 35 (one carries a landed stamp). A further 110 open items whose title says a pass is
  queued or owed are outside it, 29 of them with no landed stamp.
- At landing, where it matters most: four of the fifteen pointers added since the delta
  (`1940`, `1950`, `1960`, `1970`) landed as `- [ ] **Rule-4 cold pass queued: …` with no
  glyph, so the grammar detector never read them.

**Rule it breaks.** V1 on claim 7. "On atelier's tree it flags no open pointer" reproduces (0
at `880e68c1` from an archive copy: 946 files, 1230 items; 0 at HEAD), but its denominator is
the glyph-bearing subset, which the changelog does not say. The brief's own frame, "a grammar
check every queued pointer meets", is not what the code does.

**Counselled fix.** Run the bound leg on the items the state detector already recognises by
title (`unmarked_findings`), or let `_CLAIM` match "pass queued"; and give the changelog line
its denominator.

### MB6 — MINOR — it fires on prose; its only two hits on real text are both false

The words form reads the whole pointer body, not the delta sentence.

**Evidence.**

- Flagged in probes: "rebased to origin/main", "a diff relative to HEAD", "pushed through
  main", "red until main was fixed", "brought up to main by a merge", "`HEAD..main` was
  empty", "the filter is not checked until `main()` returns" (a function call: the lookahead
  does not stop at `(`).
- Flagged, and written at rule 4's own request: "(was `a1cc5f2d..HEAD`, pinned)" and "the
  bound was `..HEAD` and the taker pinned it to `9b4a8f8f`". A taker who records its pin on
  the pointer earns the warning.
- Real text: the "until `main()`" wording is an open item's on this board (`160/1000`; quiet
  today only because of MB5). Across thirty sibling checkouts (148 pointers) the leg makes one
  finding, and it is prose ("identical to `origin/main`"), not a bound.

**Rule it breaks.** `tools/README.md` promises a finding about "a pointer whose delta's upper
bound is a symbolic ref"; these are not bounds. "Adopter action. None." holds only because the
check is advisory: one adopter gets a false line.

**Counselled fix.** Read the words form only in a sentence that names the delta (as
`delta_by_citation` already does), add `(` to the lookahead, and let a ref beside a
hash-pinned restatement ("pinned to `<sha>`") pass.

### MB7 — MINOR — sixteen behaviour-changing mutations leave the delta's tests green

34 single mutations of the new leg in a scratch copy, each run against
`test_pointerscan.MovingBoundTest` and `--selftest`: 14 killed, 20 survive, 4 of the survivors
equivalent. The selftest reds on 2 of the 34.

**Survivors that change what is flagged:** `FETCH_HEAD` removed; bare `master` removed;
`origin/master` removed; "until" removed; the "to" form losing `origin/*`; the lookahead
losing `-` or `/` (the comment's own `..HEAD/x` claim is untested); the words-form lookahead
removed; no backtick or no whitespace after the dots; no backtick in the first words
alternate; `_SELF_BOUND` cut to "lands this pointer" alone, or losing "introduces|writes", or
"item", or its case-insensitivity, or **widened to any "this pointer"** (MB2).

**Why.** `test_the_self_referential_bound_is_silent` uses bounds with no ref in them, so it
passes whether or not `_SELF_BOUND` matches; only one test depends on it. The flagged list
tests one spelling per regex branch that happens to overlap another.

**Counselled fix.** One case per name in `_REF`, per word, per lookahead character and per
`_SELF_BOUND` alternate, each beside a real ref; one case that a non-bound "this pointer" does
not silence.

### MB8 — MINOR — warn-only, as the 34th line; the new-pointer block gate is unused

The hand-up, as the brief summarises it, proposed that the check **red** a symbolic ref. The
delta warns. The whole-tree run prints 33 standing findings (5 grammar, 28 queue state), so an
author's new warning is one more line under "ADVISORY ONLY — this never fails a build". The
scanner already has a gate that reads only what is new against a base and can block (`--staged
--block`, the bar gate). A moving bound on a *new* pointer could ride it at no cost to the
standing board, which carries none.

**Rule it breaks.** None outright; this is lens 1's question of strength. A breach here
defeats the independence rule 4 exists for, and the fix is free at exactly the moment the gate
runs. Whether the weaker strength was chosen on purpose is in the record this act could not
open; act 2 says.

**Counselled fix.** Put the principal the choice: block a moving bound on a new pointer at the
commit gate (after MB1 and MB6 are fixed, or it blocks on prose), or keep it advisory and say
so in rule 4, which today says only "flags".

### MB9 — NOTE — a landed stamp skips the leg, the re-check shape included

`moving_bound_findings` returns nothing once `_LANDED` matches. Probe: with "The first pass
ran 2026-11-01 and returned a MAJOR; this is the re-check" on a pointer whose delta is
`a1cc5f2d..HEAD`, the leg is silent and a `state` finding prints, advising that the glyph come
off. § *When a finding is fixed before use* puts a re-check "on the subject's one open
pointer", which by then carries the first pass's stamp, so a re-check's bound is never read.
"The scanner RAN 2026-11-01 clean" trips it too (that regex is older than the delta). The
other warning does appear, so this is not silent; it says the wrong thing.

### MB10 — NOTE — five lists of the flagged forms, none complete

The docstring, the comment above `_REF`, README lines 1896–1901, the legend `main()` prints,
and the changelog each list examples. None names `FETCH_HEAD`, `master`, `origin/HEAD`,
"through" or "until", or the adds / introduces / writes / file / item alternates the code
accepts as lawful. They do not contradict one another (V4 holds as "examples"); they would
each need editing if MB1's fix lands, which is the cost of five homes.

## Claims, one by one

1. **Rule 4's sentence; the taker's pin stays.** Present as quoted (`REVIEW.md` 234–240, all
   `865b430d`). The pin sentence survives. *Sound as text; MB3 and MB4 on what it leaves
   unsaid.*
2. **The listed forms fire; a hex SHA never matches; `..main.py` and `..HEAD/x` are not read
   as refs.** Every listed form fired in probe and test. Hashes and hash ranges are silent.
   `..main.py` silent. *Sound for the list; MB1 for what is off it; `..HEAD/x` untested
   (MB7).*
3. **Bare "to main" is not matched; "to HEAD" is.** Reproduced. *Sound; but "up to main",
   "through main", "until main" are matched in prose (MB6).*
4. **A sentence with the self-referential form is not flagged; a ref in a later sentence is.**
   Reproduced. *True as worded; MB2.*
5. **A landed pointer, a `[x]` item and a scoped marker are not flagged.** Reproduced by test
   and probe. *Sound; MB9.*
6. **A leg of `grammar`; kinds stay three; warn-only; `--json` parses.** `FINDING_KINDS` holds
   three; the test parses the JSON and reads exit 0. *Sound.*
7. **"On atelier's tree it flags no open pointer"; "Adopter action. None."** 0 at the landing
   commit and at HEAD. *Reproduces; MB5 on the denominator, MB1 on the live open-ended bound,
   MB6 on the one adopter line.*

## The four lenses

1. **Approach and assumptions.** The self-referential bound is the right idea and resolves in
   the plain case. It is not mechanically resolvable as shipped (MB3), a deny-list is the
   wrong way round for a check whose worst failure is a false clean (MB1), and warn-only is
   weaker than was asked (MB8).
2. **Correctness and quality.** Claims reproduce for the forms named. False negatives MB1,
   MB2, MB5, MB9; false positives MB6.
3. **Completeness and harvest.** Mirror site missed: `CONCURRENCY.md` (MB4). The measurement
   re-derived, with its denominator (MB5). Tests under mutation (MB7). Five homes for the list
   (MB10).
4. **Security and privacy.** *Design altitude:* a moving bound the check misses lets a taker's
   delta grow past the landing, possibly over its own commits; MB1, MB2 and MB5 are each a way
   to that, and the retained taker's pin is the only backstop. No privacy surface: the leg
   reads the repo's own board text and prints a ref name. *Code altitude:* the regexes were
   timed on inputs up to 704,000 characters built to force backtracking (runs of dots, dots
   then whitespace, `..HEAD` with 80,000 `~1` suffixes and a failing lookahead, repeated "up
   to" and "lands this"); the worst took 0.18 s and growth was linear. Checked against the
   OWASP page *Regular expression Denial of Service – ReDoS* (read 2026-12-13): its evil-regex
   shape is a repeated group holding a repetition or an overlapping alternation. `_REF`'s
   `(?:[~^]\d*)*` has that outline, but each pass must begin on `~` or `^`, which `\d*` cannot
   take, so there is one way to match and nothing to explode. No finding. The leg writes
   nothing and starts no process. `/security-review`: not run, on the grounds in *Scope*.

## Standing checklist

- **V1** — MB1, MB2, MB5 (a quiet check read as a fixed bound; a measurement without its
  denominator).
- **V2** — the brief's three lines re-run: 131 tests OK in 86.9 s; selftest "ok (0
  failure(s))", exit 0; whole-tree scan exit 0, 33 findings, 0 moving-bound, 1004 files, 1288
  items. The changelog's measurement re-derived at `880e68c1` and at HEAD.
- **V3** — MB4.
- **V4** — MB10.
- **V5** — MB4 (rule 4 against `CONCURRENCY.md`); MB3 (rule 4 against § *One open pass per
  subject*). Cross-references checked for the rule they reach: rule 4's `320/420` is the
  intent record (first line only read); the README's `320/420` the same.
- **V6** — lens 4 above.
- **V7** — *Provenance* above, and the brief's *Spawn provenance*.

## Method

In order; every command ran from `<WORKTREE>` unless said, with Python 3.14.6. The running
record, with each command and what it returned, is the review log (`<REVIEW_LOG>`), kept as
the pass went.

1. Read this brief whole, then `docs/method/REVIEW.md` whole. `git merge-base --is-ancestor
   880e68c1 HEAD` → exit 0. HEAD pinned at `4955f92c`. `uptime` → load 14–28 during the pass.
2. Read the delta with the brief's two `coldsweep --commit` lines (exit 0 each). Wrote
   assumptions A1–A7 to the log.
3. Read `tools/pointerscan.py` lines 296–345, 355–368, 380–500, 520–640, 676–800 and 928–998
   for the shared parse. `git blame -L 566,612 tools/pointerscan.py` and `-L 232,241
   docs/method/REVIEW.md` for attribution.
4. Re-ran the brief's three lines, one at a time under `nice -n 10` (V2 above).
5. Probe script 1: about 130 synthetic pointers through `scan_text` and `moving_bound`, in six
   groups (other ref names; bounds in words; ordinary prose; the self-bound words beside a
   ref; landed stamps; item shapes). → MB1, MB2, MB5, MB6, MB9, and the sound lines under
   *Claims*.
6. Measurement scripts over the worktree's board: counts by class, then the bound clause of
   the items the counts singled out. → MB1's live instance, MB3's widenings, MB5's counts.
7. Resolution: `git log --follow --diff-filter=A` for each of the sixteen files using the
   words; a scratch repo with a merge-added pointer; a loop over all 223 item files of the
   `160` section with the plain command. → MB3.
8. Sweep: `coldsweep` with the brief's two `--also-exclude` and a pattern for the bound forms
   (118 hits, 877 files); then `docs/roadmap/README.md` 68–82, `docs/method/CONCURRENCY.md`
   1155–1180, and searches of `skills/`, `docs/build/`, `instruments/` for pointer-writing
   text. → MB4.
9. The fifteen pointer files added after `865b430d`, each read at its add commit for its bound
   form and whether `is_pointer` held. → MB4, MB5.
10. Mutation: 34 mutations in a scratch copy of `tools/*.py`, the delta's test class and the
    selftest on each. → MB7.
11. Timing and the OWASP catalogue. → lens 4.
12. `git archive 880e68c1` into scratch and that tree's own scanner over it. → claim 7.
13. Sibling checkouts, counts only. → MB6.
14. `python3 tools/pointerscan.py --help`, and the five homes of the forms list. → MB8, MB10.

**Not examined:** the intent record beyond its first line, the pointer `160/1930` beyond its
bound clause, both commit message bodies, every prior verdict, the session log, and the held
sibling. They are act 2's.

## The spawn prompt, as received

Paths replaced by placeholders and lines re-wrapped; otherwise as sent.

> You are the cold reviewer for one rule-4 review pass in the atelier repo (PUBLIC).
>
> WHO YOU ARE AND WHAT YOU REVIEW
> - Item: atelier board `160/1930` (rule-4 cold pass: a queued pointer spells its upper bound
>   as the commit that lands it, and `pointerscan` flags a symbolic one).
> - Worktree (your review worktree, read-only to you except the brief file): "<WORKTREE>". Use
>   absolute paths and `git -C "<worktree>"`; never `cd` in a persistent way (a `cd` inside
>   one compound command, as the brief's test line does, is fine). Paths may contain spaces:
>   double-quote every path in every shell command.
> - Brief: "<BRIEF>". Read it in full first and follow it, including its run constraints,
>   house rules, deferred-reading bars and process. Read `docs/method/REVIEW.md` for the
>   verdict shape and the standing checklist V1–V7. Skip the session-log step of the repo's
>   read order (barred by rule 2).
>
> PROVENANCE (state it in your verdict)
> - You run on Fable, the principal-named review tier, checked at selection. State the exact
>   model id you run as in the verdict.
> - You were spawned by headless orchestrator session 5c06674e-2167-4eb1-8687-4b5b2d6feba8
>   (Opus 5.5), itself started by drain session 0c4e71bc-fe98-49a7-969d-5b0d98d7c08b (Opus
>   5.5). Both are rule-4 off-tier orchestrators: they hold the context partition, form no
>   finding and write no severity. Neither wrote the brief or any part of the delta.
> - You were not started or instructed by the brief's barred sessions: `8a554ca5` (the
>   brief-writer) and its workers, nor `4c77ea94` (the author), its worker or anything it
>   started or instructed.
> - The orchestrator's spawn prompt is this message; its barred-set choice is the brief's list
>   as above; its release message will come after act 1. Record these (with path placeholders
>   where a path under the user's home would appear) in the verdict's provenance, as the brief
>   asks.
> - The pass runs under the principal's drain order of 2026-12-13.
>
> THE PARTITION
> The brief's held sibling (`...1930-...cold.deferred.md`) was kept out of the tree on purpose
> and is held by the orchestrator. Do not look for it in git history, other checkouts,
> worktrees, scratchpads, tmp or any held folder. Obey the brief's rule-2 bars (sessions log,
> prior verdicts, delta commit message bodies, item bodies under
> `docs/roadmap/160-doctrine-review-owed/`, the intent record beyond its first line) until act
> 2 is released. Read the delta body-free through `tools/coldsweep.py` as the brief shows;
> plain `git show` is barred.
>
> WHAT YOU MAY WRITE
> 1. The brief file only (your act 1 goes below a `---` divider in it, findings numbered with
>    your chosen prefix, each with evidence and a counselled fix; update the Status line;
>    never write the two-word phrase that marks a fold as owed). Keep the file's own column
>    width (≤ 100 columns), absolute ISO 8601 dates from `date -u`, NZ English. Before
>    finishing each act, run `python3 "<WORKTREE>/tools/datescan.py"` on the brief file if
>    that tool exists (check its --help), and fix your own text so commit gates pass.
> 2. Your REVIEW LOG at "<REVIEW_LOG>", the one file outside the brief you may write
>    (principal, 2026-11-16: a review's work must be open and checkable once it is complete).
>    Commands, files and evidence only. As you work, append: each step you took (the command
>    run, or the file and line range read) and what that showed; each candidate finding with
>    that evidence and the rule or requirement it breaks; and each item you checked and found
>    sound, with that evidence. Enough detail that someone else could repeat the steps. It is
>    the audit trail of the review and what you read first if you are interrupted; the verdict
>    itself goes only in the brief. No secrets or live captures in it. Act 1 entries are
>    written before the sibling is released. Also note in the log every tool call that was
>    refused to you (by a hook or a permission rule): the tool, what it was for, and what you
>    did instead. A refusal does not stop the review: rephrase the call, or mark the check NOT
>    RUN with the reason.
> Probes: synthetic pointers and scratch copies (e.g. a mutated copy of pointerscan.py for the
> regex-mutation test) go in a scratch directory you create under /tmp, deleted when you
> finish. Never edit the worktree's own tools or tests.
>
> WHAT YOU MUST NOT DO
> - No commit, no push, no git writes of any kind (the orchestrator commits). No write to
>   GitHub or any child repo.
> - LIVE SYSTEMS: read-only reads of live systems are allowed as the review needs them
>   (principal, 2026-11-09, verbatim: "reads of live systems is fine as needed, Reviews that
>   need writes should be de-priortised"). A read means nothing on the target changes; if a
>   verb's effect is unsure, treat it as a write. NO live writes of any kind; a check that
>   would need one is marked NOT RUN with the reason. Allowlist fields before printing,
>   because provider reads can carry credentials; never dump a user, key or certificate object
>   raw; leave no captures in scratch.
> - Use `/usr/bin/python3` or `python3` as the brief says for repo tools (`python3
>   tools/<x>.py` from the worktree, never an installed tool by bare name from PATH). macOS
>   has no `timeout`.
> - Never print a secret or personal data. No GUI apps.
> - PUBLIC repo: refer to orchestrators by session id only. Never write a session NAME, a
>   private repo's name or path, a child repo's name or path, or any estate fact into the
>   brief or the log.
> - LOAD: this 16 GB laptop runs several passes at once and must not crash. Check `uptime`
>   first. Run any test suite under `nice -n 10`, one suite at a time, single process (no
>   xdist, `-n auto` or parallel runners), foreground with a long timeout (the test module
>   took nearly six minutes on a loaded machine). Prefer the targeted tests a finding needs
>   over the whole suite, but do run the brief's re-run obligation lines.
> - `/security-review` reads the session's pending diff, not this delta: follow the brief's
>   house rule (aim it at the code from a scratch clone, or discharge it by grounds and do the
>   code-altitude read by hand).
>
> Review deep: every finding needs a probe or a re-driven claim behind it. Rule 3: findings
> are the principal's to decide; apply nothing.
>
> HOW TO FINISH ACT 1
> When your phase-1 findings and verdict are durably written in the brief (below the divider)
> and your log is up to date, end your reply with: the verdict (PASS / PASS-WITH-FINDINGS /
> FAIL), the tally by severity, the brief path, and the exact words "ACT 1 SAVED". Then stop
> and wait: the orchestrator commits act 1 and then sends you the held sibling's path for
> act 2. If it asks you to fix the form of your own text for a commit gate, do so.
>
> ACT 2 (only after the release message): open the intent record, then the released sibling
> file (the one path the orchestrator gives you). Reconcile below act 1 in the brief: for each
> seeded question, say whether your findings already answer it, and add any finding it
> surfaces as "formed at reconcile". Do NOT paste the sibling into the brief: the orchestrator
> folds it verbatim below your verdict. Update the Status line and your log, then end with
> "ACT 2 SAVED".

One change beyond paths and wrapping, made so this file passes the instruction it quotes:
where the prompt spelled out the two-word phrase the reviewer must never write, the quote
above describes it ("the two-word phrase that marks a fold as owed") instead of repeating it.
