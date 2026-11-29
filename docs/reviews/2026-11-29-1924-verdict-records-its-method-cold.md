# Cold review — a verdict records its method, and a tooling limit is managed, never fatal (`160/1460`)

**Status: PASS RAN — act 1 and act 2 written 2026-11-29 UTC. PASS-WITH-FINDINGS; reconciled
tally 0 MAJOR · 5 MODERATE · 8 minor · 2 notes. Findings are the principal's to decide;
nothing applied. Sibling and review log folded below by the orchestrator, 2026-11-29.**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1460-rule-4-cold-pass-queued-a-verdict-records-its-method.md`

**Pass type:** doctrine cold pass, per `docs/method/REVIEW.md` rule 4. The delta adds a rule every
future verdict is held to and a rule for how every session meets a model or harness limit; both
govern future agent behaviour (rule 3's definition).
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the pass.
A session that cannot run on it stops (rule 4).
**Size of this pass:** small. Three content commits, about 110 lines of doctrine prose across four
files at HEAD (`REVIEW.md`, `AUTONOMY.md`, `DOCUMENTATION.md`, `skills/review/brief.md`).

## Spawn provenance

- **Author of the work under review:** a principal-opened Opus 5.5 session, `b27a9a78`, which wrote
  all three commits on 2026-11-15/16 UTC (per the item's opening line and the commits' subjects). It
  queued this pass and may neither brief nor take it.
- **Who wrote this brief:** headless brief-writer `8a554ca5` (`claude-opus-5-5`), a worker under
  the orchestrator of the principal's review drain, started 2026-11-29. It wrote none of the delta.
  **Off-tier for review, disclosed: the brief-writer forms no finding and writes no severity**, ran
  no review, used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** `b27a9a78` and everything it started or
  instructed; `8a554ca5` (whoever writes a brief does not run it).
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its orchestrator:
  the item numbers, the brief-writing method, the header shape and the landing steps. It carried no
  framing of the delta. The brief-writer had no contact with the author session.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes rule
  4's criterion. An off-tier orchestrator may hold the context partition and commit the records only
  if it forms no finding, writes no severity, and is disclosed in the claim, the pointer and the
  verdict, with its spawn prompt, barred-set choice and release message in the verdict's provenance.
- ⚠️ **Brief-writer's exposure, disclosed:** its launch prompt; item `160/1460` whole (**it is the
  intent record and carries the author's account of all three commits, the principal's words in
  full, and the author's seeded questions**); `REVIEW.md` whole at HEAD; `skills/review/brief.md`
  whole; the brief parts of two earlier briefs, for house form; the three delta commits read
  body-free through `coldsweep --commit`; `skills/review/orchestrator-prompt.md` lines 50-80; the
  child template's `docs/reviews/README.md` lines 85-110; ten lines of one prior verdict (the
  `AUTONOMY.md` refusal-section pass named under *Deferred reading*), found by a grep for this
  delta's section title; commit subjects through `git log`. It did not open any delta commit's
  message body or the authoring session's log file. Its harness also loaded user-level and repo
  instruction files, which hold private context this brief does not carry. Everything evaluative it
  formed is in the held sibling.

## The acceptance test

The principal's words, which the delta quotes and is judged against (they are in the delta's own
text at HEAD, so reading them is not barred):

- `REVIEW.md` § *The lifecycle*, the paragraph *A verdict is only as trustworthy as the method behind
  it* — his 2026-11-15 ruling, quoted there.
- `AUTONOMY.md` § *A limit the tooling imposes is managed, never fatal* — his 2026-11-16 ruling,
  quoted there.

Judge the delta for whether it captures those words, narrows them or widens them; whether each
paragraph adds a requirement his words do not carry (an addition is the author's, and a finding if
unlabelled); and against the sibling rules it must agree with (`AUTONOMY.md` § *A refused call is an
ask, never an obstacle*; `DOCUMENTATION.md` § *The vendor-docs seam*; `REVIEW.md` § *What review is
not*; `00-APEX.md`).

## What the work is

Three commits on `main`, UTC times:

- **`a879c93a`** (2026-11-15 21:09) — `doctrine: a verdict records its method and reasoning, on
  Mike's words (160/1460)`. `REVIEW.md` (lifecycle step 3; the new paragraph; the *Not a rubber
  stamp* bullet), `skills/review-brief/SKILL.md` (now `skills/review/brief.md`), and a one-line
  allow-marker move in `docs/method/EVIDENCE.md`.
- **`aa7746e8`** (2026-11-16 00:27) — `doctrine: the method record matches the drain's reviewer log
  (160/1460)`. Rewrites the paragraph to a three-part list and the skill's mirror to match.
- **`aa3409b0`** (2026-11-16 00:49) — `doctrine: a tooling limit is managed, never fatal; no vendor
  limit restated (160/1460)`. Takes one sentence out of the `REVIEW.md` paragraph, adds
  `AUTONOMY.md` § *A limit the tooling imposes is managed, never fatal* (37 lines), and adds one
  bullet to `DOCUMENTATION.md` § *The vendor-docs seam*.

Where the delta sits at HEAD `78bf586e`: `docs/method/REVIEW.md` lines 494-497 (step 3), 524-547
(the paragraph), 1053-1054 (the bullet); `docs/method/AUTONOMY.md` lines 188-224;
`docs/method/DOCUMENTATION.md` lines 206-210; `skills/review/brief.md` around line 156.

First confirm the tree holds the delta, then read each commit body-free:

```
git merge-base --is-ancestor aa3409b0 HEAD; echo "exit=$?"
python3 tools/coldsweep.py --root . --commit a879c93a --path docs/method --path skills
python3 tools/coldsweep.py --root . --commit aa7746e8 --path docs/method --path skills
python3 tools/coldsweep.py --root . --commit aa3409b0 --path docs/method
```

Plain `git show` is barred: in its default format it prints the message body (the author's account
of the work) before the diff, and reading is atomic (rule 1). Each commit also touches the item file
and one touches the board index and the authoring session's log; those are barred until phase 2,
so always pass `--path`.

**Commits since the delta on its paths.** At `78bf586e`:

```
git log --oneline aa3409b0..HEAD -- docs/method/REVIEW.md docs/method/AUTONOMY.md \
  docs/method/DOCUMENTATION.md skills/review/brief.md skills/review-brief
```

returned eight commits, among them the skill's move to `skills/review/brief.md` (`0c67dc0f`) and
later edits to `REVIEW.md` that are other passes' deltas. Judge the delta as it stands at your HEAD;
attribute any line you question to the commit that wrote it (`git blame`, `git log -L`), and say in
your scope line which later commits you met. Pin your HEAD in the verdict.

## Why it earns a review

The method-record rule is the standard every future verdict in every adopting repo is measured
against, and the limits section tells every session what to do when a model or harness stops it.
The worst failures:

- **A rule that cannot be met, or is met only on paper.** A method record so demanding no pass can
  honestly satisfy it, so verdicts are written "incomplete" by definition, or a record so loose that
  a heading satisfies it and a reader is shown a trail that re-runs to nothing.
- **A wrong reading of the principal's words carried into doctrine**, narrowing or widening his
  ruling with no label saying which part is his.
- **A limits section that licenses a workaround**: "change the request" read as permission to reach
  a declined effect by rewording, which `AUTONOMY.md` § *A refused call is an ask* forbids; or one
  that restates a vendor limit after all, which his 2026-11-16 ruling forbids.

## Scope and non-goals

The widest the work admits: the intent (his words), the decisions and assumptions, the doctrine text,
its mirror sites, and its real-world behaviour (how verdicts written since 2026-11-16 do or do not
meet it). Anything not named a non-goal is in scope; a non-goal that fences off the risk is a
finding.

**Non-goals:** the later commits on these files that belong to other passes (`ec294f16`,
`a19daefb`, `f239dc3b`, `2f3aed4b` and the skill moves), except where they change, undo or
contradict a line this delta wrote. The one-line `EVIDENCE.md` change in `a879c93a` is an
allow-marker move with no rule in it; confirm that and move on.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, first. Is a written
   method record the right enforcement of "irrefutable integrity", or is something else (a
   reproducible log, a second reader) what his words reach for? Is "incomplete" a consequence the
   doctrine can ground, or an invented one? Is `AUTONOMY.md` the right home for the limits rule, and
   does a rule about tooling limits belong in a delta queued as a review rule?
2. **Correctness & quality.** Does each listed part of the record trace to his words or to the
   grounding the paragraph names; are additions labelled; does "Grounded in the weekly Fable drain"
   claim more than a record a reader can open shows; do the two grounding cases in the limits
   section carry the five bullets they ground?
3. **Completeness / harvest.** Every surface that tells a reviewer what a verdict must contain (V3):
   the review skills and their prompts, the child template's `docs/reviews/README.md` and other
   templates, `docs/reviews/README.md`, the orchestrator prompt. One home for the record's
   definition (V4). Whether his message's other paragraphs (quoted in the item, read at phase 2)
   are covered by this delta or elsewhere; judge that at reconcile.
4. **Security & privacy**, mandatory. Design altitude: a method record lists commands, paths and
   outputs; in a public repo that is a channel for private paths, hostnames and captured output into
   a published verdict. Does the rule say what a record must not carry, and does it need to? Does
   the limits section's "name it, in the record" risk the same? Check against an open catalogue
   (OWASP ASVS V7 logging, or the domain's equivalent) rather than memory. `/security-review` has
   nothing to read here: the delta is Markdown, which its own exclusions bar, so a clean pass is
   definitionally empty; discharge it in one line with that ground, and never run it while this
   brief or its sibling is dirty in your tree.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Load-bearing assumptions to attack

Each is a claim to damage with a probe or confirm by re-driving, never by reasoning alone.

- **A1.** The paragraph's three-part list ("its method", "every check", "every finding and every
  non-finding") adds no requirement beyond his 2026-11-15 words and the drain practice the paragraph
  cites as grounding. Probe: set each part against the words and the cited practice; say which part
  each phrase comes from.
- **A2.** "A third party could re-run the method and reach the same verdict" is a test a reader can
  actually apply to a verdict. Probe in phase 1 on your own verdict as you write it: say which
  parts of your record a third party could re-run and which they could not. Every prior verdict is
  barred until phase 2; at reconcile, apply the same test to two or three verdicts appended after
  2026-11-16 and say whether it decides them.
- **A3.** The limits section restates no vendor limit. Probe: read each sentence against his
  2026-11-16 words; the opening sentence lists limit kinds; decide whether that is a restatement.
- **A4.** "Change the request, never smuggle it" agrees with *A refused call is an ask, never an
  obstacle* in the same file. Probe: construct two cases (a safeguard declines a wording; a
  permission rule denies a command) and say what each rule tells a session to do.
- **A5.** The skill's mirror (`skills/review/brief.md`) compresses the paragraph without narrowing
  or contradicting it, as its stamp claims.
- **A6.** `DOCUMENTATION.md`'s new bullet points at a section that holds the rule it reaches (V5),
  not only a heading that exists.

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once at HEAD `78bf586e`, from the worktree root
on 2026-11-29 UTC, niced and single-process. Read exit codes explicitly; check `uptime` first.

```
git merge-base --is-ancestor aa3409b0 HEAD; echo "exit=$?"
nice -n 10 python3 tools/pathscan.py docs/method/REVIEW.md docs/method/AUTONOMY.md \
  docs/method/DOCUMENTATION.md skills/review/brief.md; echo "exit=$?"
nice -n 10 python3 tools/linkscan.py docs/method/REVIEW.md docs/method/AUTONOMY.md \
  docs/method/DOCUMENTATION.md skills/review/brief.md; echo "exit=$?"
cd tools && nice -n 10 python3 -m unittest test_subject_skills; cd ..
```

Observed at `78bf586e`: ancestor check exit 0; `pathscan` clean, 4 files opened, 17 path references
checked, exit 0; `linkscan` clean, 4 files, 2 internal links, exit 0; `test_subject_skills` ran 45
tests, OK. The doctrine prose has no test of its own; no test pins the method-record paragraph or
the limits section, which is itself a thing to weigh (lens 3), not a defect by default.

**Asserted proofs in scope.** The limits section's two grounding cases (2026-10-17, a usage cap cut
three review agents, each resumed by saved agent id; 2026-11-15 UTC, a model safeguard declined two
drain orchestrators, and "the drain's own instructions record the narrowing and why"), and the
`REVIEW.md` paragraph's "Grounded in the weekly Fable drain (2026-11-15)". Re-drive what the tree
lets you: find the instructions the second case names and confirm they say it. Where a case rests
only on a record outside this repo, say so and weigh it as unverified, not false. The brief-writer
did not verify these.

## House rules for the pass

- **Live systems:** read-only. No push, no write to GitHub, no network service changed. A check that
  needs a write is marked NOT RUN, with why.
- Never print a secret or any personal data. This repo is PUBLIC: quote no private repo name, host,
  path or client, and no transcript content from another session; a private record is described by
  its class only.
- Name your own review worktree in the verdict; it is read-only to you except for THIS file. Other
  sessions may be live: touch nothing outside your worktree and scratchpad. Probes use scratch copies
  under your scratchpad, deleted when you finish.
- One heavy process at a time, foreground, niced. Run tools as `python3 tools/<x>.py` from your
  worktree, never by bare name from `PATH`.
- **Rule 3 and rule 4:** the delta is self-authored doctrine. Every finding is the principal's to
  decide: record all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept
  beneath the finding.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at 100 columns or fewer; NZ English.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order (atelier's
`CLAUDE.md` step 4); the log is on rule 2's barred list. If you met any of it, disclose what.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, opened only after the reviewer's phase-1 findings are committed -->

Barred until phase 2 (rule 2): `docs/SESSIONS.md`, `docs/sessions/` (the authoring session's file
among them), `docs/ROADMAP-DONE.md`, every prior verdict in `docs/reviews/`, every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title, each delta commit's message body, and:

- **The intent record**, which is the item itself and carries the author's account, the principal's
  full message and the author's seeded questions:
  `docs/roadmap/160-doctrine-review-owed/1460-rule-4-cold-pass-queued-a-verdict-records-its-method.md`.
- **The prior verdict on the adjacent `AUTONOMY.md` section** (*A refused call is an ask*), whose
  method notes name this delta's section:
  `docs/reviews/2026-11-09-0207-close-loose-ends-refusals-cold.md`.
- **The held sibling** (seeded questions and attack angles, by count: 9 questions, 3 facts), which
  the orchestrator held outside the tree and released after act 1 was committed; now folded
  below the verdict, § *Deferred sibling, folded below the verdict*.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/reviews/2026-11-09-0207-close-loose-ends-refusals-cold.md \
  "method record|only as trustworthy|managed, never fatal|vendor-docs seam"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Phase 1 (act 1).** Reproduce the floor first; work the lenses, your own assumptions, A1–A6 and the
re-run list. Append your verdict below a `---` divider in THIS file: provenance repeated (how you
were spawned, your tier, any orchestrator, what you read, the UTC day); your method record, per
`REVIEW.md` § *The lifecycle* (what you examined, in what order, for which lens; every check with its
exact command or file and line and what it returned; every finding and non-finding with its evidence
and the criterion that decides it), the rule this pass is itself about; per-lens answers; V1–V7 each
answered or discharged with grounds; a per-commit ledger (read body-free yes/no, findings by id);
findings with stable IDs (prefix `VM`: `VM1`, `VM2`, …), each with a severity (MAJOR / MODERATE /
minor / note) and a class (issue, shown happening, or risk; `REVIEW.md` § *When a finding is fixed
before use*); an overall PASS / PASS-WITH-FINDINGS / FAIL line with counts; a re-run ledger; a
follow-up checklist. Then STOP: act 1 is committed, unrevised, **before** the sibling is opened.

**Phase 2 (act 2).** Open the sibling and the barred records; screen the delta commits' bodies;
append `### Reconcile` beneath your verdict, with notes against the sibling's questions and the
author's account, any finding formed at reconcile marked as such, and the overall line restated.
Never revise act-1 text. Then fold the sibling in below the reconcile and delete the held copy.

---

## Verdict — act 1 (phase 1), `160/1460`

**PASS-WITH-FINDINGS — 0 MAJOR · 5 MODERATE · 7 minor · 2 notes.** Written 2026-11-29 UTC,
before the held sibling, the board item, any prior verdict, the session log or any delta commit's
message body was opened. Every finding is the principal's to decide (rules 3 and 4); nothing was
applied. Counsel sits beneath each finding, labelled.

### Provenance

- **Reviewer:** a fresh session started for this pass alone. Model as I find myself running:
  **Fable 5.2 (`claude-fable-5-2`)**, the review tier, checked at selection and again here.
- **Spawned by:** the per-pass orchestrator, headless session `6466fb26` (Opus 5.5, off-tier),
  which holds the context partition, forms no finding and writes no severity. It was started by
  drain session `90038f6a`, which (by the spawn prompt) wrote no brief, started no brief-writer
  and built nothing under review. The brief was written by headless brief-writer `8a554ca5`,
  started by another drain session.
- **Barred set, as chosen by the orchestrator:** `b27a9a78` (the author) and everything it
  started or instructed, and `8a554ca5`. Neither `6466fb26` nor `90038f6a` is in it, and I was
  not started or instructed by a barred session. I cannot check that from inside; it is the
  orchestrator's statement, quoted below.
- **Approval:** the principal's weekly review-drain order of 2026-11-30 NZDT; the words are in
  the drain's private record, which I have not seen.
- **Contact:** none with the author or the brief-writer. The orchestrator's only message is the
  spawn prompt, quoted in full at the end of this act with each absolute path replaced by a
  named placeholder (`<WORKTREE>`, `<REVIEW_LOG>`, `<HELD_COPY>`); it is re-wrapped to this
  file's width and its words are unchanged. It holds process only: no question about the delta,
  no pointer to where a risk lives, no request about a finding.
- **One override of the brief's Process, from the spawn prompt:** the orchestrator folds the
  sibling and deletes the held copy; I do neither.
- **Review worktree:** `<WORKTREE>`, read-only to me but for this file. Review log:
  `<REVIEW_LOG>`, outside the repo, mine alone while the pass runs.
- **Harness exposure, disclosed:** my harness loaded the user-level and repo instruction files
  before the spawn prompt; they hold private context this verdict does not carry. I skipped the
  session-log step and did not open the board index.
- **Met by accident, disclosed:** a file listing printed five verdict file names and five `160`
  item file names (names only); one sweep printed one-line snippets from three board items
  outside `160` (`140/020`, `210/600`, `340/010`), none about this delta. I read
  `docs/reviews/README.md` on purpose (lens 3 names it; it is a folder map, not a verdict).

### Scope

HEAD pinned at `0135d9f48f47200e8967b8cf26af927bb27135c6` (the brief pinned `78bf586e`, an
ancestor; no commit touches the delta's paths between the two). The delta is `a879c93a`,
`aa7746e8`, `aa3409b0`, judged as it stands at HEAD: `docs/method/REVIEW.md` 494-497, 524-547,
1053-1054; `docs/method/AUTONOMY.md` 188-223; `docs/method/DOCUMENTATION.md` 206-210;
`skills/review/brief.md` 154-163. `git blame` gives every one of those lines to the three delta
commits (one skill line to an older commit); no later commit has rewritten any of them. Later
commits on the same files that I met and whose text I read where it bears on the delta:
`6b734631` (the placeholder rule in rule 4), `2f3aed4b` (the whole-process list, which points at
the method record), `0c67dc0f` (the skill's move), `571cd373` (`DOCUMENTATION.md` principle 6),
and the drain prompt's review-log bullet (`d9d1589e`, `a1cc5f2d`). The other thirteen of
the seventeen I met by subject only. The brief's non-goals fence off no risk I found.

### Load-bearing assumptions, named before the brief's

1. A record the reviewer writes about itself can carry the integrity his words ask for.
2. The third-party test can be applied, and someone applies it.
3. "Every check" and "every non-finding" are sets a reviewer can honestly close.
4. The record can be published as written, with no rule of its own on what it must not hold.
5. "Incomplete" means something a reader can act on.
6. A session can tell, from inside, a narrowing from a smuggle.
7. A maker's limit and a refused call are separate cases with separate rules.
8. Two incidents ground five bullets.
9. The no-restatement rule is true of the doctrine it sits in, and reaches as far as his words.
10. A session that meets a limit is still there to follow the bullets.

Assumptions 2, 4, 5, 6, 7, 9 and 10 took damage (VM2, VM1, VM3, VM4, VM4, VM5, VM9); 8 partly
(VM8); 1 and 3 are answered under VM3 and under *The test applied to this verdict*.

### Method record

**Order.** (1) The brief, whole. (2) `REVIEW.md` whole, for the verdict shape and the delta in
place. (3) `AUTONOMY.md` whole; `DOCUMENTATION.md` 150-262; `skills/review/brief.md` whole.
(4) The three commits body-free. (5) The floor lines. (6) Sweeps for mirror sites. (7) The
asserted proofs, re-driven through git history. (8) Probes P1 to P3. (9) The sibling rules the
acceptance test names: `00-APEX.md` whole; `CONCURRENCY.md` 774-800, 867-929, 1270-1300;
`RECORD.md` 527-575; `EVIDENCE.md` §1, §3, §5, §18; `PROPAGATION.md` 22-34, 398-410;
`docs/PERSONAL-DATA.md` 1-60; `ECONOMICS.md` 1-30, 150-160, 190-200. (10) Findings, then this
record. The running log holds each step as it was taken and is appended at the fold.

**Left out, and why.** Every prior verdict, the session log, the board item and the sibling
(barred until act 2), so the rule's real-world behaviour since 2026-11-16 and the quoted words'
match to their source are not judged here. The full test suite (no finding needs it; load was 13
to 22 on 12 cores). `/security-review` (see lens 4). No live limit was triggered to test the
limits section: that would be the act it governs and would prove nothing about its wording.
`ECONOMICS.md`, `CONCURRENCY.md`, `PROPAGATION.md`, `RECORD.md` and `EVIDENCE.md` were read in
the parts named, not whole.

**Checks.** All run from outside the tree with `git -C <WORKTREE>` or absolute paths; `CS` below
is `python3 tools/coldsweep.py --root <WORKTREE> --also-exclude
docs/roadmap/160-doctrine-review-owed --also-exclude
docs/reviews/2026-11-09-0207-close-loose-ends-refusals-cold.md`.

- **C1** `git merge-base --is-ancestor aa3409b0 HEAD` → exit 0.
- **C2** `coldsweep --commit a879c93a --path docs/method --path skills` → exit 0; 3 files; body
  not printed.
- **C3** `coldsweep --commit aa7746e8 --path docs/method --path skills` → exit 0; 2 files; body
  not printed.
- **C4** `coldsweep --commit aa3409b0 --path docs/method` → exit 0; 3 files; body not printed.
- **C5** `nice -n 10 python3 tools/pathscan.py` on the four delta files → clean; 4 files, 17
  references; exit 0.
- **C6** `nice -n 10 python3 tools/linkscan.py` on the same → clean; 4 files, 2 links; exit 0.
- **C7** `nice -n 10 python3 -m unittest discover -s <WORKTREE>/tools -p
  test_subject_skills.py` → 45 tests, OK, exit 0.
- **C8** `CS "method record|only as trustworthy|managed, never fatal|vendor-docs seam"` → 15
  hits over 831 files, 1085 barred.
- **C9** `CS -i "review log|reviewer log|checks and evidence|running log|re-run the
  method|third party"` → 66 hits.
- **C10** `CS -i "safeguard|declin(ed|es) (a|the|two|both)|model extraction|extraction
  limit|transcript of thought|internal deliberation|chain of thought|reasoning transcript"` →
  13 hits.
- **C11** `git log --format='%h %cI %s' -S'refused by a model safeguard'` → earliest
  `d9d1589e`, 2026-11-18 NZDT.
- **C12** `git grep -n -i -e "checks and evidence" -e "model safeguard" aa3409b0 -- skills
  instruments docs/method tools commands` → only `AUTONOMY.md` 219 and 221, the claim itself.
- **C13** `git show aa3409b0:skills/review-drain/SKILL.md` (and `orchestrator-prompt.md`,
  `fold-prompt.md` beside it), each piped to `grep -n -i -E "review log|running
  log|method|third party|verbatim|narrow|wording"` → no review log, no narrowing, no
  third-party test in any of the three.
- **C14** `git blame -s` over each delta range named in *Scope* → every line to the three
  commits, one skill line to an older one.
- **C15** `git log --format='%h %cs %s' -L538,539:docs/method/REVIEW.md -s` → the test sentence
  was written by `aa7746e8` over `a879c93a`'s.
- **C16** `git log --oneline aa3409b0..78bf586e -- <the brief's five paths> | wc -l` → 17; the
  same for `78bf586e..HEAD` → 0.
- **C17** probe P1, a grep of `docs/method/`, the skills and the templates for restated
  third-party limits (full pattern in the log) → the hits listed under VM5.
- **C18** probe P2, `leakscan`, `pathscan` and `secretscan` on two constructed files in my
  scratchpad → see VM1.
- **C19** `git show --stat --format='%h' <commit> | grep -c CHANGELOG` for each delta commit →
  0, 0, 0; `grep -n -E "160/1460|\(2026-11-1[4567]" CHANGELOG.md` → entries for other items on
  2026-11-14 and 2026-11-16 (the positive control), none for this delta; `grep -n -i -E
  "managed|never fatal|vendor limit|tooling|method record|its method|irrefutable|records its
  method" CHANGELOG.md` → nothing for either rule (one hit, line 828, in the `430/010` entry).
- **C20** `git grep -n` at `aa3409b0` for "carries its entry in the same" and "one
  human-readable line per" in `docs/method/PROPAGATION.md` → both present (lines 371, 29).
- **C21** `nice -n 10 python3 tools/stampscan.py --root <WORKTREE>` → clean; 1 stamped block
  verified (the template's floor); the skill's stamp comment is not compared.
- **C22** OWASP ASVS 4.0.3, chapter V7, fetched read-only from the project's public repository
  (`4.0/en/0x15-V7-Error-Logging.md`) → 7.1.1, 7.1.2, 7.1.4, 7.3.1, 7.3.3, 7.3.4 read.
- **C23** `grep -n -i -E "workaround-shaped|re-?routed|after a refusal|refus"
  instruments/ccclose` → lines 194-199 and 885-891 read.
- **C24** `grep -n -i -E "method record|third party|re-run the method" tools/reviewscan.py` →
  no line: the scanner does not read for the record.

File-and-line readings are cited inside each finding and each answer below.

### The four lenses

**1. Approach and assumptions.** A written method record is a sound half of what his words reach
for, and the half the doctrine can own; it is the apex's own bar (`00-APEX.md`: truth is
"provable irrespective of who observes it"; `EVIDENCE.md` is "repeatable, challengeable,
contrastable"). It is not the whole: the record is the reviewer's account of itself, nobody is
asked to re-run it, and its absence has no consequence (VM3). The test it is held to asks for
more than any record can give (VM2). `AUTONOMY.md` is a defensible home for the limits rule,
beside its sibling; what is missing is the join between the two (VM4). Whether a limits rule
belonged in a delta queued under a review rule's title I cannot judge before the item is read.

**2. Correctness and quality.** Each part of the record traces to "reasoning and methodology" or
to the drain's reviewer prompt; several details and the consequence are the author's and carry
no label (VM7). The grounding sentences name records by description; one named instructions
that were not in the tree for two days after it landed (VM8). The two cases carry three of five
bullets (VM8). The rule that the doctrine restates no limit is not true of the doctrine (VM5).

**3. Completeness and harvest.** The skill mirror was swept and agrees (A5). The child template
and the changelog were not (VM6). The record is now defined in two places that differ (VM12).
Existing homes the delta did not point at: `CONCURRENCY.md` § *Surviving an interrupted
session*, `COMMUNICATION.md` § *Asking for a ruling* (VM10), `EVIDENCE.md` §18 and §5 (VM14).
No test pins either rule; the census (row REV34) classes the first "directive-only". I weigh
that under VM3, not as a defect of its own.

**4. Security and privacy.** Design altitude, checked against OWASP ASVS 4.0.3 V7 (C22), not
memory. 7.1.1 and 7.1.2 (no credentials, no other sensitive data in a log): the rule compels
exact commands and what they returned into a file that publishes on push and says nothing of
what the record must not hold (VM1). 7.1.4 (a timeline): met by "in what order". 7.3.1 and 7.3.3
(injection, protection from modification) bear on the drain's fold and its out-of-repo log,
which later commits wrote and other passes own; noted, not raised. 7.3.4 (UTC): the house rule
already. The limits section's "name it, in the record" exposes nothing the record rule does not
already govern. `/security-review` is discharged with grounds: the delta is Markdown, which the
scanner's own exclusions bar, so its clean pass would be empty by definition; and this brief is
dirty in the tree from the moment act 1 is appended.

### The brief's assumptions, A1 to A6

- **A1 — damaged in part.** "Methodology" gives parts 1 and 2; "reasoning" gives part 3 and
  step 3's "findings with the reasoning behind each" (`REVIEW.md` 495). From the drain's prompt
  (`skills/review/orchestrator-prompt.md` 60-66): exact command or file and line, evidence and
  criterion per finding, the third-party test. From neither: "in what order", "what it left out
  and why", evidence and a criterion for every non-finding (the prompt asks only for "each point
  checked and not raised"), "binds a FAIL as much as a PASS", "incomplete". See VM7.
- **A2 — damaged.** See *The test applied to this verdict* and VM2.
- **A3 — holds for the section's own sentences, fails for the doctrine.** The opening list names
  kinds, with no value, threshold or product rule; I read it as recognition aids, not a
  restatement. But the sentence "The doctrine does not restate them" is contradicted elsewhere in
  `docs/method/`, and the rule's reach is narrower than the words it quotes. See VM5.
- **A4 — damaged.** Two constructed cases, under VM4.
- **A5 — confirmed, with one nuance.** `skills/review/brief.md` 156-163 carries the three parts
  in compressed form ("and lenses" and "rule or" dropped), the test and the ruling's citation. It
  drops the FAIL-as-much-as-PASS sentence and the limit sentence, which is compression. It ties
  "incomplete" to failing the test where the parent ties it to lacking the record; folded into
  VM2. No tool compares the stamp (C21).
- **A6 — confirmed.** `DOCUMENTATION.md` 206-210 reaches `AUTONOMY.md` 188-202, which holds the
  rule ("The doctrine does not restate them") and the ruling. The pointer back (`AUTONOMY.md`
  201-202) reaches `DOCUMENTATION.md` 196-200, which holds the reason. The tension between the
  new bullet's "only" and the seam's ownership bullet is in VM5.

### Standing checklist

- **V1** — raised: VM3 ("nothing is taken on faith"), VM5 ("does not restate"), VM8 (grounding).
- **V2** — the brief's four lines all reproduce (re-run ledger). Asserted proofs: the second
  grounding case's instructions reproduce at HEAD and did not exist in the tree at landing
  (C11-C13); the first case and "Grounded in the weekly Fable drain" rest on records I may not
  open until act 2, weighed as unverified, not false.
- **V3** — skill mirror swept; child template and changelog not (VM6).
- **V4** — VM12 (two definitions of the record), VM10 (resumability restated beside its home).
- **V5** — VM2, VM4, VM5, VM10. Cross-references, rule reached: `AUTONOMY.md` 207 →
  `CONCURRENCY.md` 1291, holds "per-item close means the cut costs at most the in-flight item";
  `AUTONOMY.md` 213 → 169-186, holds the no-other-route rule; `AUTONOMY.md` 201 →
  `DOCUMENTATION.md` 196-200, holds the reason; `DOCUMENTATION.md` 209 → `AUTONOMY.md` 188-202,
  holds the rule; `REVIEW.md` 544 → `AUTONOMY.md` 188-216, holds "managed, never fatal" and the
  five bullets; `REVIEW.md` 540 → 1053-1061, holds the trail-not-count rule; `REVIEW.md` 1054 →
  494-497 and 524-547, holds the record; skill 162 → the same paragraph.
- **V6** — lens 4 above; VM1.
- **V7** — the brief states its spawn provenance; this verdict repeats it and quotes the spawn
  prompt.

### Findings

Each carries a severity and a class (`REVIEW.md` § *When a finding is fixed before use*).

**VM1 — MODERATE — risk, of the irreversible kind (publication). The record rule compels exact
commands and their output into a published file and says nothing of what the record must not
hold.**
Evidence. `REVIEW.md` 534: "Every check: the exact command, or file and line, and what it
returned"; 545-547 grounds the rule in a log "appended to the review verbatim"; the skill
repeats it (158). Neither says a word about secrets, live captures, home paths or private
names. The one guard is in the drain's reviewer prompt (`orchestrator-prompt.md` 66, 80-84,
91-93), which is one review shape of several; a reviewer run from the skill, from a child, or by
hand never sees it. Rule 4's placeholder clause (`REVIEW.md` 277-280) covers "the spawn prompt,
the release message and any resume message", not the record. `RECORD.md` 547-550 says of the
public-record rule that "no scanner can hold this rule". Probe P2 (C18) bears that out for this
channel: `leakscan` flagged the three shapes it knows in a constructed log (the positive
control) and passed a home-directory path naming a private repo, a bare internal hostname, and
a captured provider read naming a private repo, with this machine's own term list in play;
`pathscan` checked no reference in it. So the floor does not stand behind the rule.
Criterion. Lens 4 at design altitude; ASVS 7.1.2; `RECORD.md` § *The record is public*
("this rule can only ever bind at write-time"). Class: publication is on the fix-before-use
list. The constructed case shows the unguarded path; whether a landed verdict has already
carried such a line is an act 2 check.
*Counsel:* one sentence in the paragraph and its mirror: the record carries no secret, no live
capture and no private path or name; a masked check says it is masked (the apex's own boundary:
a withheld value with its existence declared is transparency discharged); pointing at
`RECORD.md` § *The record is public* and at rule 4's placeholders, widened to cover the record.

**VM2 — MODERATE — risk. The test asks a third party to reach the same verdict, which no record
can secure and the doctrine elsewhere says does not happen.**
Evidence. `REVIEW.md` 538-539: "a third party could re-run the method and reach the same
verdict" (written by `aa7746e8`, C15). `REVIEW.md` 46-48, on the doctrine's own grounding case:
"two cold reviewers diverge anyway". `EVIDENCE.md` §5: what a source says and what it means are
"different claims with different evidence". A re-run reproduces the first kind; a verdict is
the second. `a879c93a` had it right and `aa7746e8` replaced it: "re-run each check and either
reach the same result or name the step where they part" (C2), which is the apex's
"challengeable, contrastable". The skill hardens the weaker wording into the definition: "a
verdict they cannot is incomplete" (160-162), so at the point of use a verdict a second
reviewer would grade differently is incomplete. Applied to this verdict (below), the test
decides the checks and none of the severities.
Criterion. V5; the apex truth test; the brief's worst failure 1 (a rule that cannot be met).
*Counsel:* restore the first commit's test, in the paragraph and the skill; keep "same verdict"
out of both.

**VM3 — MODERATE — risk. "Incomplete" has no consequence and no one to find it; the record is
the reviewer's account of itself, and the paragraph does not say so.**
Evidence. `REVIEW.md` 541-542 calls a verdict without the record "incomplete". The same file
gives every other state a decider and an effect: withdrawn (577-591), accepted in part
(593-606), degraded (608-629), and of provenance, "unauditable is non-compliant" (292).
"Incomplete" has neither: nothing says who judges it, whether the item's pointer stands, or
whether findings may be decided on it. No tool reads for the record (`reviewscan` does not, C24;
census row REV34: "directive-only"). The test is "could", so nobody re-runs anything. Line
529-530 says review exists "so that nothing is taken on faith"; what is delivered is a
self-attested record that is taken on faith unless someone chooses to check it. The file states
this kind of residual honestly elsewhere (rule 1, "What the split buys, stated honestly").
Criterion. V1; lens 1; the brief's worst failure 1 (met only on paper). His words ask for
"irrefutable integrity"; whether a challengeable record meets them is his to say.
*Counsel:* say what the record buys (a verdict that can be challenged check by check) and what
it does not (proof that the checks were run); name who reads for it (the session that folds or
decides) and what an incomplete verdict owes (the missing record, from the same reviewer, before
its findings are decided).

**VM4 — MODERATE — risk, arguably the way-round-a-check kind. The limits section and *A refused
call is an ask* give different first moves for the same event, and nothing tells a narrowing
from a smuggle.**
Evidence, two constructed cases set against the texts.
(a) *A safeguard declines a wording* (the section's own grounding case). `AUTONOMY.md` 211-214:
narrow the request to what the work needs and try again; ask only "where the narrowing would
cost the work its quality". The session is the judge of what the work needs, of what the
"declined effect" was (a safeguard seldom says), and of whether quality was lost. A retry that
passes is the only signal, and a smuggle produces the same signal. There is no bound on tries
and no duty to record what the narrowed request gave up ("Name it" asks for "which limit stopped
what"). The sibling section holds the opposite premise: "From inside a session the agent cannot
know that a rule is a mistake" (178-179).
(b) *The harness's classifier refuses a tool call.* Lines 171-177: this is "a standing decision
about what the agent may do", and the agent "puts the refusal to the principal". Lines 190-192
and 211-214: it is also "a safeguard that declines a request", so the agent narrows and tries
again, asking only if quality suffers. The classifier is named in the first section and is
plainly inside the second. The limits bullet cites its sibling only for the no-other-route
half, not for the ask. `ccclose`'s workaround check flags a delete reached by a new route and by
design passes a retry (C23), so no instrument sees a narrowed retry either.
(c) *A permission rule denies a command.* The limits section's opening scopes it to limits "their
maker sets", so the sibling governs; but the bullets say only "where a request itself was
declined", and a session reading from the bullet has no line telling it this is not its case.
Criterion. V5; the brief's worst failure 3. No demonstration is possible without tripping a live
refusal, so reasoning stands in.
*Counsel:* one sentence joining the two: which refusals are asks (anything a permission rule,
the classifier or the principal refused) and which may be narrowed and retried; and for a
retry, the record holds what was asked, what was dropped, and that the dropped part was not
reached another way.

**VM5 — MODERATE — issue for the limb shown by command, risk for the rest. The no-restatement
rule is narrower than the words it quotes, is not true of the doctrine it sits in, and has no
test.**
Evidence. His words (`AUTONOMY.md` 194-196): "third party or external constraints". The rule
(190-192; `DOCUMENTATION.md` 206-210): limits of "the model and the harness". No label says the
reach was narrowed. "The doctrine does not restate them" (192), against C17: `ECONOMICS.md`
10-18 and 22-24 (the model vendor's billing states, "past the cap the same model's next token
silently becomes usage-billed"), 152-158 and 195-198 (the forge's CI billing, "Linux 1× ·
Windows 2× · macOS 10×"); `AUTONOMY.md` 89-91 (what the forge's free plan will not let a private
repo set), in the same file; `REVIEW.md` 377-380 and the skill 122-124 (the scanner's own
exclusions); `skills/review/run.md` 241 (a sandboxed route's limits). The first is exactly "a
usage cap". The delta swept none of them, and I found no pointer queuing a sweep (the item is
unread until act 2). And no test separates the forbidden restatement from the class the seam
prizes two bullets up, "the quirks ... it has *live-proven* against the platform"
(`DOCUMENTATION.md` 201-205): the new bullet calls the model and harness "platforms like any
other" and then says the doctrine holds "only how a session manages meeting one". By the seam's
last bullet a live-proven delta carries a version pin; the delta's own two cases carry none.
Aside: "a sandbox with no network" is often the operator's setting, not the maker's.
Criterion. The acceptance test (captures, narrows or widens); V1; V5.
*Counsel:* ask him how far the ruling reaches (model and harness, or every third party, the
forge's billing included). Write the test into the seam: a number, threshold or product rule
its maker can change is pointed at, never copied; a live-proven behaviour is recorded dated and
pinned. Then sweep, as one board item.

**VM6 — minor — issue, shown by command. Neither rule reached the two signals an adopter
reads.** `PROPAGATION.md` 28-32: "`CHANGELOG.md` carries one human-readable line per doctrine
change"; 404-406: a commit that changes what a "method file tells a session to do carries its
entry in the same commit". Both sentences stood at `aa3409b0` (C20). None of the three commits
touched `CHANGELOG.md`, and it has no entry for either rule at HEAD (C19). The child template
(`docs/build/templates/docs/reviews/README.md`), "enough to act on without opening atelier",
says what a brief carries and nothing of what a verdict carries. Criterion: V3.
*Counsel:* two changelog lines with their adopter action; one clause in the template.

**VM7 — minor — risk. The author's additions carry no label.** The brief's acceptance test calls
an unlabelled addition a finding. In `REVIEW.md` 524-547 everything after "So every verdict
carries" is the repo's working-out: the three-part list's details (A1), the test, "binds a
FAIL", "incomplete". In `AUTONOMY.md` 204-216 all five bullets are, the stop-and-ask clause
among them. Both follow a quotation marked "in his words" or "verbatim" with no line where his
words stop binding. The file's own practice is to say so: "the repo's reading of the gap, not a
ruling in the principal's words" (594-596), "the repo's reading, not yet a ruling" (610), "an
answer, not a ruling in his words" (153-154).
*Counsel:* one clause in each section.

**VM8 — minor — issue at landing, risk at HEAD. The grounding names records by description, and
carries less than it is cited for.** (a) `AUTONOMY.md` 222-223, "the drain's own instructions
record the narrowing and why": true at HEAD (`orchestrator-prompt.md` 66-68); not in the tree
when written (C11-C13: the in-repo drain skill had no review log, no narrowing and no
third-party test at `aa3409b0`; the words arrived with `d9d1589e` two days later). The same
holds for `REVIEW.md` 545-547. Neither gives a path. (b) Neither case cites a board item or
record a reader can open; the sibling section's does (`180/180`). (c) "Grounded twice" covers
five bullets; the cases show naming, resuming and narrowing, and nothing of "carry on", "hand it
up" or the stop-and-ask clause. Criterion: V1, V2; `00-APEX.md` ("a claim whose proof cannot be
re-run is testimony").
*Counsel:* point both sentences at the prompt file; cite the records; say which bullets rest on
the cases and which on sibling rules.

**VM9 — minor — risk. Two bullets cannot be carried out by the session the limit has cut.** A
usage or context cap ends the session; it cannot "name it" or "hand it up". In the section's own
first case the resumed agents did the disclosing. The section says "what a session does when it
meets one" and never says who acts when that session is gone (the resumer, the launcher), nor
that resumability is owed before any limit is met. Criterion: lens 1; `DOCUMENTATION.md`
principle 6 (a rule names the situation the reader stands in), which landed later and is cited
as a review question only.
*Counsel:* split the bullets by who is standing where: before a limit, on a decline the session
survives, on finding a cut session.

**VM10 — minor — risk. Three joins to sibling rules are missing.** (a) "Carry on with ... other
repos" (`AUTONOMY.md` 209-210) has no pointer to `CONCURRENCY.md` § *Stay in your lane* (a
session "works the work it was given or claimed"; "work lands in the repo it changes"). (b)
"Keep the work resumable" points at the one-line *session cap* entry and not at § *Surviving an
interrupted session*, which names "a session-limit stop" first and holds the fuller rule the
bullet compresses. (c) "Stop and ask" and "hand it up" do not point at the decision device; the
sibling section does. Criterion: V4, V5.

**VM11 — minor — risk. His third sentence is quoted and left with nothing to say what it
bounds.** `aa7746e8` added the sentence and its reading; `aa3409b0` removed the reading whole
(C4), including the half that was the doctrine's own and no vendor limit: "the record is the
open account of the work, written as the reviewer goes — checks and evidence, not a transcript
of thought". At HEAD the paragraph quotes "noting the model extraction limitations" and offers
only a pointer to the general limits rule. The working answer to that limit lives in the drain
prompt alone, so the next prompt-writer who reads "its reasoning" in his words and "the
reasoning behind each" in step 3 has nothing here to stop them asking for the wider wording
again. "Written as the reviewer goes" is also gone as a requirement; a record rebuilt afterwards
meets the text. Criterion: lens 2; his 2026-11-16 words ask the doctrine to "help sessions how
to navigate".
*Counsel:* restore the doctrine's own half of the sentence.

**VM12 — minor — risk. The record is defined in two places that differ, and in the drain shape
it is written twice.** `REVIEW.md` 532-536 against `orchestrator-prompt.md` 60-66: the prompt
has no "what it examined, in what order, for which lens, what it left out and why" and asks for
non-findings by list, not with evidence and a criterion. The prompt carries no stamp pointing
at the paragraph. The paragraph says the drain's reviewers "keep this record as a running log",
which makes the appended log the record; this brief also asks for a method record in the
verdict. Nothing says which is canonical if they disagree. The prompt's text is a later commit's
and another pass's; the claim of identity is this delta's. Criterion: V4.

**VM13 — note, against the brief.** "returned eight commits" (brief, *Commits since the delta*)
does not reproduce: the printed command returns 17 at the brief's own HEAD (C16). No effect on
scope: blame shows the delta's lines untouched.

**VM14 — note.** `EVIDENCE.md` §18 (*A negative needs a positive control first*) is the house
rule for what makes a non-finding worth anything, and §5 for keeping evidence apart from
judgement. The paragraph asks for "every non-finding" and points at neither.

### Checked and not raised

- The `EVIDENCE.md` hunk in `a879c93a`: an allow-marker moved one line, same text. No rule.
- The limit-kinds list as a restatement: no value or product rule in it (A3).
- "A weekly usage cap" in the grounding note: a dated incident, not a rule.
- "Name it ... in the record" as a privacy channel: nothing beyond what VM1 already covers.
- "Every verdict" reaching small inline reviews: the record scales with the checks run, and his
  words say "a review".
- `AUTONOMY.md` as the home of the limits rule: acceptable beside its sibling.
- `REVIEW.md` 1053-1054 and 1017-1019: both reach the paragraph; consistent.
- The skill's dropped sentences: compression, not contradiction.
- ASVS 7.3.1 and 7.3.3 on the drain's log handling: another pass's subject.

### The test applied to this verdict (A2)

- **A third party can re-run:** C1 to C17 and C19 to C24 at the pinned HEAD, and every
  file-and-line reading.
- **Re-creatable, not identical:** C18. The probe files are deleted and their values were never
  kept; the shapes are described in the log. The second file's result leans on a machine's own
  term list, though the home-path result held with and without one.
- **Cannot be re-run:** the load figures; the order I read in and what I did not open, which
  rest on my word (the harness transcript that could show them is not part of the record).
- **Not decided by any re-run:** every severity and class, and whether two texts giving
  different first moves "contradict". A third party gets the same evidence and may fairly reach
  PASS-WITH-FINDINGS with a different tally, or FAIL.

So the test, as worded, does not decide this verdict; the first commit's wording would. I could
not close "every check" either: reading 1,800 lines of doctrine is hundreds of small
comparisons, and the record holds the ones a finding or a stated non-finding rests on.

### Per-commit ledger

- `a879c93a` — read body-free: yes (C2). Findings: VM3, VM6, VM7. `EVIDENCE.md` hunk clean.
- `aa7746e8` — read body-free: yes (C3). Findings: VM1, VM2, VM6, VM7, VM8, VM12.
- `aa3409b0` — read body-free: yes (C4). Findings: VM4, VM5, VM6, VM7, VM8, VM9, VM10, VM11.

### Re-run ledger

- Ancestor check — brief: exit 0. This pass: exit 0 (C1).
- `pathscan`, four files — brief: clean, 4 files, 17 references, exit 0. This pass: the same (C5).
- `linkscan`, four files — brief: clean, 4 files, 2 links, exit 0. This pass: the same (C6).
- `test_subject_skills` — brief: 45 tests, OK. This pass: 45 tests, OK, exit 0 (C7), run without
  `cd` as the spawn prompt directs.
- Commits since the delta — brief: "eight". This pass: 17 at the brief's HEAD and at mine (VM13).
- "The drain's own instructions record the narrowing and why" — brief: not verified. This pass:
  true at HEAD, absent from the tree at landing (VM8).
- The first grounding case (2026-10-17) — brief: not verified. This pass: not verifiable in act
  1; an act 2 check.
- "Grounded in the weekly Fable drain (2026-11-15)" — brief: not verified. This pass: the
  instruction is true at HEAD; the practice on that date is an act 2 check.

### Overall

**PASS-WITH-FINDINGS — 0 MAJOR · 5 MODERATE (VM1-VM5) · 7 minor (VM6-VM12) · 2 notes (VM13,
VM14).** By class: issue VM5 (in part), VM6, VM8 (in part); risk of a fix-before-use kind VM1
(irreversible) and, arguably, VM4 (a way round a check); plain risk the rest. Both rules capture
the substance of the words they quote. Neither is yet a rule a reader can check a verdict or a
session against: the first lacks a test that can be met, a consequence and a privacy bound; the
second lacks its join to the rule beside it and is not true of the doctrine around it.

### Follow-up checklist

- [ ] VM1: the principal decides whether the record rule gets a what-it-must-not-hold clause
      before the next verdict is published; act 2 checks landed verdicts for the shapes P2 used.
- [ ] VM2: decide the test's wording (same result per check, or name the step).
- [ ] VM3: decide what "incomplete" does and who reads for it.
- [ ] VM4: decide the join between the limits section and *A refused call is an ask*.
- [ ] VM5: his word on the ruling's reach; then the test and a sweep, as one board item.
- [ ] VM6: changelog lines; template clause.
- [ ] VM7 to VM12: wording, pointers and grounding, in one application.
- [ ] VM13: the brief-writer's method (a recorded count that does not reproduce) is the
      drain's to note; nothing to fix in the delta.
- [ ] Act 2: the quoted words against the item; the 2026-11-15 drain's verdicts for an appended
      log; two or three verdicts since 2026-11-16 against the test; the two grounding cases
      against the session record; the delta commits' bodies.

### Spawn prompt (orchestrator `6466fb26` to this reviewer; paths replaced, re-wrapped)

> You are the cold reviewer for one review pass in the atelier repo.
>
> WHO YOU ARE AND WHAT YOU REVIEW
> - Item: `atelier:160/1460` (rule-4 doctrine cold pass: a verdict records its method, and a
>   tooling limit is managed, never fatal).
> - Worktree: `<WORKTREE>`. Use absolute paths and `git -C "<WORKTREE>"`; never `cd` (where the
>   brief writes `cd tools && ...`, run the equivalent without changing the shell's directory,
>   e.g. `nice -n 10 python3 -m unittest discover -s "<worktree>/tools" -p
>   test_subject_skills.py` or `python3 -m unittest` with the tools dir on the path). Paths can
>   hold spaces: double-quote every path in every shell command.
> - Brief: `<WORKTREE>/docs/reviews/2026-11-29-1924-verdict-records-its-method-cold.md`. Read it
>   IN FULL first and follow it, with `docs/method/REVIEW.md` for the verdict shape. One
>   override to the brief's Process: the brief says the reviewer folds the sibling in and
>   deletes the held copy at the end; in this drain the orchestrator does the fold and the
>   deletion, not you.
>
> START-UP READING
> - Skip the repo's session-log step (CLAUDE.md read-order step 4, `docs/sessions/`), whatever
>   the read order says: the log is on the barred list (REVIEW.md rule 2), and the brief says so
>   too. Also honour every other item on the brief's Deferred-reading list until act 2 is
>   released.
>
> PROVENANCE (put this in your verdict's provenance)
> - Review tier: Fable, checked at selection.
> - You were spawned by the per-pass orchestrator, headless session 6466fb26 (Opus 5.5,
>   off-tier), which holds the context partition, forms no finding and writes no severity. It
>   was started by drain session 90038f6a. Drain session 90038f6a wrote no brief, started no
>   brief-writer and built no subject under review; it ranked and sealed the queue and starts
>   the passes. The brief was written by headless brief-writer 8a554ca5, started by another
>   drain session.
> - Barred-set choice: the brief bars b27a9a78 and everything it started or instructed, and
>   8a554ca5. Neither the orchestrator 6466fb26 nor drain session 90038f6a is in that set, and
>   you were not started or instructed by any barred session.
> - Approval: approved by the principal for this drain (the words are in the drain's private
>   record) — the principal's weekly review-drain order of 2026-11-30 NZDT.
> - Quote this spawn prompt in the verdict's provenance verbatim (or as an attached block), and
>   later the release message, so a reader can check the orchestrator formed no finding. This
>   repo is PUBLIC: in every quoted message replace each absolute path with a named placeholder
>   — the worktree path with `<WORKTREE>`, the review log path with `<REVIEW_LOG>`, the held
>   copy path with `<HELD_COPY>` (and any other home path with a similarly named placeholder) —
>   and say in the verdict that you did so.
>
> THE MODEL YOU RUN AS
> - State in the verdict's provenance the model you find yourself running as. If it is not
>   Fable, stop at once, review nothing, and tell the orchestrator so in your reply.
>
> THE PARTITION
> - The brief's held sibling was removed from the tree on purpose. Never look for it in git
>   history, other checkouts, scratchpads or temp directories. The orchestrator releases it to
>   you after act 1 is committed.
>
> THE REVIEW LOG
> - A review earns trust only if its method can be checked. Keep a running log at
>   `<REVIEW_LOG>` (outside the repo, so it survives a reboot; create the directory if needed).
>   Record each check and its result, with the exact command or file and line; each candidate
>   finding with its evidence and the criterion that decides it; each point checked and not
>   raised. Enough for a third party to re-run the method and reach the same verdict. No
>   secrets and no live captures in it. Keep the wording to checks and evidence.
> - No file existed at that path when you were spawned; it is yours alone.
> - Private while running: until act 2 is saved, no other session reads, edits or comments on
>   it. At the fold the orchestrator appends it verbatim to the review under "Review log
>   (reviewer, verbatim; private while the pass ran, opened at the fold)" and deletes the file.
>   If you are ever revived, read your own log first.
> - Because it will be published verbatim in a public repo: write no home path, private repo
>   name, host or personal data in it either (use the same placeholders).
>
> WHAT YOU MAY WRITE
> - The review log, and otherwise only the brief file: act 1 appended below a `---` divider, an
>   updated Status line, keeping the file's own column width (100 or fewer), absolute ISO 8601
>   dates from `date -u`, NZ English. Scratch probes only under your own scratchpad, deleted
>   when you finish.
>
> LIVE SYSTEMS
> - Read-only reads only as the review needs them. A verb of unsure effect counts as a write.
>   No live write of any kind (no push, no GitHub write, no network service changed): a check
>   that needs one is NOT RUN, with the reason. Allowlist fields before printing anything from
>   a provider read, and leave no captures in scratch.
>
> LOAD
> - Several passes run at once on this machine. Check `uptime` first. Run any test suite under
>   `nice -n 10`, one suite at a time, single process (no parallel runners), and prefer the
>   targeted tests a finding needs over the whole suite.
>
> WHAT YOU MUST NOT DO
> - Commit or push (the orchestrator commits); open GUI apps; print a secret; write to a live
>   system.
>
> PUBLIC REPO
> - Refer to orchestrators by session id only. Never write a private repo's name or path, a
>   session's name, an estate fact, or any home path (see Provenance for the placeholders).
>
> HOW TO FINISH
> - Act 1: append your full verdict per the brief's Process (phase 1), then reply to me with:
>   the verdict line, the tally, the brief's path, and the words "ACT 1 SAVED". Then stop and
>   wait: do not open the sibling or any barred record until I message you with the release.
> - Act 2 (after my release message): append `### Reconcile` per the brief's phase 2, never
>   revising act-1 text, and reply ending "ACT 2 SAVED". Do not fold the sibling or delete the
>   held copy; I do that.
> - If you hit a usage-limit error at any point, stop and tell me which act you were in.

### Reconcile

Act 2, written 2026-11-29 UTC, after the orchestrator released the sibling. Act 1 above is as
committed (`4ebfd9d9`) and is not revised here; where act 2 corrects it, the correction is
stated. Opened for this act, in order: the held sibling (9 questions, 3 facts); the board item,
whole; the three delta commits' bodies; the authoring session's file
(`docs/sessions/2026-11-15-2026-review-integrity-b27a.md`); the 2026-10-17 batch's session file,
lines 80-95; the prior verdict on the adjacent section
(`2026-11-09-0207-close-loose-ends-refusals-cold.md`: header, lens 1, LE2, reconcile answers 5
to 7, one log passage); and two later verdicts' outlines and log openings, sampled for the
test. Checks R1 to R9 are in the review log with their commands.

#### What the barred records changed

- **The quoted rulings are verbatim (R1).** Both quotations stand in the item's record of his
  messages, character for character after whitespace.
- **Act 1's A1 was wrong on one point of source, and VM7 narrows.** The item and the second
  commit's body say the principal pasted the drain session's summary of its reviewer log "as his
  example of what he meant", and the item quotes it. Its four lines are the paragraph's three
  parts and the test sentence; the paragraph adds only "and lenses". So "in what order", "what
  it left out and why" and evidence with a criterion for every non-finding are not the author's
  additions, as act 1 said ("from neither"); I had compared against the drain prompt at HEAD,
  which is shorter. What remains unlabelled in `REVIEW.md` is "binds a FAIL as much as a PASS",
  "incomplete", and the limit sentence; and the paragraph never says the list is his pasted
  example, which undersells it. `AUTONOMY.md`'s five bullets are untouched by this: nothing I
  read says he saw them. VM7 stays minor. The paste is the author's account of a transcript in
  a private record; I have not seen it.
- **VM2 stands, with its ownership changed.** The test sentence came with the paste, so the
  wording is his example's and changing it is more squarely his call. Its conflict with
  `REVIEW.md` 46-48 is as act 1 found. The test, applied as the brief asked (R8) to three
  verdicts landed since the rule: the refusals pass rests its key counts on a census of the
  machine's own transcript store, which no third party can open and which its own text calls
  "superseded by growth"; the 2026-11-12 answers pass abbreviates one path list; the datescan
  pass is fully placeholdered. In each the checks either re-run or cannot for a reason the log
  shows, and in none does a re-run settle a severity. The test sorts none of the three into
  complete or incomplete.
- **VM1 is now shown happening: its class moves from risk to issue.** Of the 51 verdicts that
  carry an appended reviewer log, 43 hold at least one home-directory absolute path inside the
  log, 80 occurrences in all (R5): 20 of the 25 logs folded on 2026-11-16 NZDT, 23 of the 23
  folded on 2026-11-23, and none of the 3 folded on 2026-11-30. The drain prompt gained "no home
  path" on 2026-11-26 (`b7a3a694`), between the second group and the third. That is the finding
  in one table: the guard works where it is written, and it is written in one prompt, not in
  the rule. Severity stays MODERATE, on what was exposed: the path's name segment equals a
  first name already on the closed list (R6), and no worktree path in those logs names anything
  but atelier. I swept for the path shape only; other private shapes (a host, a name outside a
  path) were not swept, beyond the floor reading green on the tree. The record stores are
  append-only, so this is a forward fix, not a scrub, and that call is his.
- **VM3 gains its real-world half.** 59 verdicts have landed since the rule; by a heading-keyed
  count 51 carry a log and 23 a method section (R7). Nothing in the record stores has been
  called incomplete. The count is itself the answer to the question of a scanner: it sees a
  heading and cannot see whether anything under it re-runs.
- **VM4 gains reach.** The prior verdict's LE2 found the refused-call section's list of refusers
  narrower than the live ones (the harness's own safety blocks, hooks) and counselled widening
  the principle to "anything that stands between the call and its effect". Widened so, the
  refused-call section covers still more of what the limits section calls a maker's limit, and
  the two first moves collide more often. That pass did not weigh the two sections together.
- **VM5 stands.** The authoring session's own file paraphrases the ruling as "limits the model
  or harness maker enforces", the narrowing act 1 found in the doctrine.
- **VM8, each limb.** (a) Confirmed: the session file says the instructions that carried the
  narrowing were "the principal's user-level drain instructions", outside the repo at landing.
  (b) The first case has a record in the tree the note does not cite
  (`docs/sessions/2026-10-17-0900-review-batch-twenty-one-cold-passes.md` 83-86), and it
  differs in one respect: the note says each agent was resumed "once it lifted"; the record says "On
  Mike's word that the budget was resolved". The second case has no record in the tree beyond
  the two statements act 1 found (R4), and the wider wording that was declined is written
  nowhere I can open; unverified, not false. (c) Stands.
- **"Grounded in the weekly Fable drain (2026-11-15)" is verified for the practice (R2).** The
  first six verdicts with an appended log were folded between 21:47 and 22:28 UTC that day.
- **VM12 gains a count.** 17 of the 59 carry both a method section and a log.
- **The commit bodies** restate the item's account and change nothing.
- **Whether the limits rule belonged under this item** (left open in act 1): the item explains
  it as the correction of the second commit on his ruling, covered by "the same pass". Not
  raised. The board title still names only the review rule, so the index shows no pass on
  `AUTONOMY.md`'s new section; a note for whoever closes the item.

#### Formed at reconcile

**VM15 — minor — risk — formed at reconcile. Two thirds of the message this delta quotes have
no home in the doctrine.** His 2026-11-15 20:15 message has three paragraphs (the item quotes all
three). The delta binds the first. The second (the working notes let a resumed reviewer pick up
everything) and the third (a review is private while it runs, no other session may influence
it short of his order or a harm to stop, and "once the review is complete that veil of secrecy
is no longer required") live only in a prompt template (`skills/review/orchestrator-prompt.md`
60-76; `skills/review/resume-prompt.md`), without his words, and bind only passes run through
that prompt. His words are in a board item that closes when this pass does. The item asks the
pass to judge whether they belong "in this rule or in their own item". My answer: in
`REVIEW.md`, beside the paragraph, quoted; the prompt then becomes a stamped copy, which also
settles VM12. Criterion: V4; rule 3 (a skill is doctrine by function).

#### The sibling's nine questions

1. The other two paragraphs → VM15.
2. The child template → VM6 (found cold).
3. "Incomplete" has no consequence → VM3 (found cold).
4. No guard → VM3. A heading-keyed check would be met by a heading; R7 is such a count. A named
   reader is the cheaper answer.
5. The quote at HEAD against the third commit → VM11 (found cold). The pointer to `AUTONOMY.md`
   explains how to meet a limit, not what this one bounds.
6. "Change the request, never smuggle it" → VM4 (found cold). On the grounding case: by the
   doctrine's account the narrowing gave up the declined part and kept checks and evidence,
   which is not the re-routing the earlier section forbids. No record lets a reader check that
   account (VM8 b).
7. Does the section restate vendor limits → A3 and VM5 (found cold): the list of kinds does
   not; the doctrine around it does.
8. Public-record exposure → VM1 (found cold), now shown in 43 landed logs.
9. Is the test testable for judgement findings → VM2 (found cold): "the rule or criterion that
   decides it" records the judgement; it does not make a second reader reach it.

The sibling's three facts: the first agrees with VM12; the second with C11; the third (the
item's delta still names the skill's old path) is true and harmless.

#### The author's questions, from the item

Whether the listed parts capture his words: yes, they are the example he pasted (above). Whether
"incomplete" needs a consequence: VM3. Whether a guard should check for the record: VM3. Whether
the paragraph sits in the right section: not raised. Other mirror sites: VM6, VM12. Whether the
record should cite the working notes once the review is complete: the drain already appends
them; the doctrine says so only as grounding (VM12, VM15). Whether the limits section restates
a vendor limit, squares with the refused-call section, and is carried by its two cases: A3 and
VM5; VM4; VM8.

#### Overall, restated

**PASS-WITH-FINDINGS — 0 MAJOR · 5 MODERATE (VM1-VM5) · 8 minor (VM6-VM12, VM15) · 2 notes
(VM13, VM14).** One finding formed at reconcile (VM15). One class changed (VM1, risk to issue).
One act 1 statement corrected (A1's source for three details; VM7 narrowed, severity
unchanged). No finding withdrawn. By class after reconcile: issue VM1, VM5 (in part), VM6, VM8
(in part); arguably a fix-before-use risk VM4; plain risk the rest.

Follow-up, as it stands: act 1's checklist, with the act 2 line done, and one added line:

- [ ] VM15: decide the home of the message's second and third paragraphs.

#### Release message (orchestrator `6466fb26` to this reviewer; path replaced, re-wrapped)

The held copy's absolute path is replaced by `<HELD_COPY>`; the words are otherwise unchanged.
The harness delivered it under the line "The coordinator sent a message while you were
working:" and closed it with "Address this before completing your current task."

> Act 2 released: your act 1 is committed and landed on main as 4ebfd9d9, unrevised. You may now
> read the held sibling, this one file only: `<HELD_COPY>`. The brief's other phase-2 records
> (the item, the prior verdicts, the session log, the delta commits' bodies) are open to you now
> too, per the brief's phase 2. Append `### Reconcile` beneath your verdict per the brief, never
> revising act-1 text; keep logging to your review log. Do not fold the sibling into the brief
> and do not delete the held copy: I do both at the fold. Do not commit. This release message
> goes into your verdict's provenance verbatim, with each absolute path replaced by a named
> placeholder (`<HELD_COPY>` for the held copy's path), saying you did so. Reply ending "ACT 2
> SAVED".

It holds process only: no question about the delta, no pointer to a risk, no request about a
finding.

## Deferred sibling, folded below the verdict (orchestrator, 2026-11-29)

*Released to the reviewer only after its act-1 findings were committed (`4ebfd9d9` on `main`);
folded here verbatim (headings demoted two levels, form only). The sibling was never in the tree:
it was held user-local, outside the repo, from the brief-writer's save to the release, and the
held copy is deleted once this fold lands. The orchestrator (headless session `6466fb26`, Opus
5.5, started by drain session `90038f6a`) held the partition, formed no finding and wrote no
severity.*

### Deferred — seeded questions for `2026-11-29-1924-verdict-records-its-method-cold.md` (`160/1460`)

Held by the orchestrator outside the tree. Open only after act 1 is committed. Written by an Opus 5.5
subagent worker of headless brief-writer 8a554ca5, 2026-11-29 UTC; neither wrote any of the delta, and
the worker forms no finding.
These are the brief-writer's attack angles, a floor and never a fence; the author's own seeded
questions are in the item file (barred until phase 2), not here.

#### Questions (9)

1. **The other two paragraphs of his message.** His 2026-11-15 20:15 message (quoted whole in the
   item) has three paragraphs: integrity of method; the working-notes file that lets a resumed
   reviewer pick up everything; and "private / secret while its running … once the review is
   complete that veil of secrecy is no longer required". `skills/review/orchestrator-prompt.md`
   (lines ~60-75 at `78bf586e`) carries a running review log, "Private while running, open once
   done", and a revived reviewer reading its own log first. `REVIEW.md` carries none of that. Is the
   prompt now the only home of a rule that governs every drain (V4, and rule 3's "doctrine by
   function")? Should it point up to a `REVIEW.md` home, or is a prompt the right home?
2. **The child template.** `docs/build/templates/docs/reviews/README.md` lists what a brief carries
   but, as far as the brief-writer read (lines 85-110), says nothing of what a verdict must carry.
   Every adopting repo's reviewers read that file first. A missed mirror site (V3)?
3. **"Incomplete" has no consequence.** The paragraph says a verdict without the record "is
   incomplete, however right its findings turn out to be". Does anything follow: may it be closed,
   decided, relied on? If nothing follows, is it a rule or a label? If something should, is it
   grounded or would it be invented (the item raises this too)?
4. **No guard.** No test or scanner checks for the record. `docs/method/census/2026-11-16-1142-record-review-concurrency.md`
   lists the rule as `REV34`, "directive-only". Is a heading-keyed check worth having, or would it
   be gamed into a heading with nothing under it (compare reviewscan's own stated limit on
   `deferred`/`seeded` vocabulary)?
5. **The quote at HEAD vs the third commit.** `aa7746e8` added "Within the realms that calude will
   allow noting the model extraction limitations" to the quoted ruling and wrote a gloss on it;
   `aa3409b0` removed the gloss but left the sentence inside the quote. Does the quote now carry a
   limit the paragraph no longer explains, so a reader takes "the model extraction limitations" as a
   rule with no home? Or is the pointer to `AUTONOMY.md` the explanation?
6. **"Change the request, never smuggle it."** `AUTONOMY.md` § *A refused call is an ask* says a
   refused call is put to the principal, never routed round. The new bullet lets a session narrow a
   declined request and try again without asking. Which wins when a safeguard declines a reviewer's
   wording, and is the 2026-11-15 grounding case (narrowing the log wording) exactly the kind of
   rewording the earlier section forbids?
7. **Does the limits section restate vendor limits?** Its first sentence lists "a usage cap, a
   session or context cap, a safeguard that declines a request, a sandbox with no network". Is that
   a list of kinds (fine) or a restatement that drifts when the vendor changes (his ruling)?
8. **Public-record exposure.** A method record lists exact commands and outputs. In a public repo,
   what stops a record quoting an absolute home path, a private repo's name or captured output from
   another session? Rule 4 has a placeholder rule for spawn prompts; nothing comparable binds the
   method record. Is that a gap (lens 4)?
9. **Is "a third party could re-run it" testable for judgement findings?** A lens-1 finding is a
   judgement. What does "re-run" mean for it, and does the list's "the rule or criterion that
   decides it" cover it?

#### Facts (3)

- At `78bf586e`, `grep -rn -i "method record\|record your method"` over `skills docs/build
  docs/method` (excluding `REVIEW.md`) found only `skills/review/brief.md:156` and the census rows;
  the orchestrator prompt uses "review log", not "method record".
- The orchestrator prompt line ~67 says "a wider wording was refused by a model safeguard, and the
  orchestrators stopped at their first message": this is where the second grounding case's
  "the drain's own instructions record the narrowing" can be checked.
- `skills/review-brief/SKILL.md` no longer exists; its content moved to `skills/review/brief.md` in
  `0c67dc0f` (`450/020`). The pointer's delta still names the old path.

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

*Appended by the orchestrator at the fold (2026-11-29). The text is the reviewer's, unedited except that
its headings are demoted two levels to sit under this one (form only). The user-local file was then
deleted.*

### Review log — atelier 160/1460 cold pass (reviewer's own, private while the pass runs)

Placeholders: `<WORKTREE>` = the review worktree; `<REVIEW_LOG>` = this file; `<HELD_COPY>` = the
held sibling. Reviewer model as found: Fable 5.2 (`claude-fable-5-2`). All times UTC from `date -u`.

#### Act 1

##### Start-up (2026-11-29T21:23Z)

- `uptime`: load averages 13.49 17.05 20.27 on 12 cores (`sysctl -n hw.ncpu` = 12). Heavy; every
  suite niced, one at a time, targeted only.
- `git -C <WORKTREE> rev-parse HEAD` = `0135d9f48f47200e8967b8cf26af927bb27135c6`; `git status
  --short` empty (clean). The brief pinned `78bf586e`; my HEAD is later.
- Read the brief whole: `docs/reviews/2026-11-29-1924-verdict-records-its-method-cold.md`, 277
  lines.
- Session-log step skipped (`docs/sessions/` not opened). `docs/ROADMAP.md` not opened.
- `git merge-base --is-ancestor aa3409b0 HEAD` -> exit=0. Delta is in the tree.
- `git log --oneline aa3409b0..HEAD -- docs/method/REVIEW.md docs/method/AUTONOMY.md
  docs/method/DOCUMENTATION.md skills/review/brief.md skills/review-brief` -> 17 commits (brief
  said eight at `78bf586e`): 865b430d a19daefb 27254070 bbcbf273 340e573f 641ec7d2 ec294f16
  6b734631 f239dc3b 10b32435 0c67dc0f b68cf410 2f3aed4b 34c62cb7 571cd373 9e0ac28f bc383fb1.
  Subjects only read (one-line format prints no body).

##### Reading, in order (2026-11-29T21:24Z to 21:40Z)

1. `docs/method/REVIEW.md` whole, lines 1-1067 (verdict shape, rules 1-4, the lenses, V1-V7, the
   lifecycle, the delta at 494-497, 524-547, 1053-1054). Lens: all.
2. `docs/method/AUTONOMY.md` whole, lines 1-285 (delta at 188-223; sibling section 169-186).
3. `docs/method/DOCUMENTATION.md` lines 150-262 (delta at 206-210; the seam section 190-225).
4. `skills/review/brief.md` whole, lines 1-187 (mirror at 154-163; stamp at 6-13).
5. The three delta commits, body-free:
   - `python3 tools/coldsweep.py --root <WORKTREE> --commit a879c93a --path docs/method --path
     skills` -> exit 0; 3 files (EVIDENCE.md, REVIEW.md, skills/review-brief/SKILL.md); body not
     printed; 2 board files and 2 barred files left out.
   - same for `aa7746e8` -> exit 0; 2 files (REVIEW.md, the skill).
   - `--commit aa3409b0 --path docs/method` -> exit 0; 3 files (AUTONOMY.md, DOCUMENTATION.md,
     REVIEW.md).
   - EVIDENCE.md hunk in a879c93a: an allow-marker comment moved up one line, same marker text, no
     rule text changed. Confirmed as the brief says; no finding.
6. `skills/review/orchestrator-prompt.md` lines 28-103 (the reviewer prompt the drain fills in).
7. `docs/build/templates/docs/reviews/README.md` lines 1-108 and `docs/reviews/README.md` lines
   1-38 (the brief's lens 3 names both; the second sits in a folder coldsweep bars by default, it
   is a folder map and not a verdict; disclosed).

Not opened: `docs/sessions/`, `docs/SESSIONS.md`, `docs/ROADMAP.md`, `docs/ROADMAP-DONE.md`, any
item under `docs/roadmap/160-doctrine-review-owed/`, any verdict in `docs/reviews/`, any delta
commit's message body, the held sibling.

Met by accident (disclosed): a `git ls-files | grep` for review templates printed five verdict file
names and five `160` item file names (names only, no content); sweep A below printed one-line
snippets from three board items outside `160` (`140/020`, `210/600`, `340/010`), none about this
delta.

##### Floor re-run (2026-11-29T21:27Z), load 22.55 on 12 cores, niced, one at a time

- `nice -n 10 python3 tools/pathscan.py <four delta files>` -> "pathscan clean", 4 files opened,
  17 path references checked, exit=0. Matches the brief.
- `nice -n 10 python3 tools/linkscan.py <four delta files>` -> "linkscan clean", 4 files, 2
  internal links, exit=0. Matches the brief.
- `nice -n 10 python3 -m unittest discover -s <WORKTREE>/tools -p test_subject_skills.py` -> Ran
  45 tests, OK, exit=0. Matches the brief (run without `cd`, by the spawn prompt's direction).

##### Sweeps (coldsweep, both `--also-exclude` paths from the brief on every call)

- The brief's own pattern `method record|only as trustworthy|managed, never fatal|vendor-docs seam`
  -> 15 hits over 831 files, 1085 barred. Homes: REVIEW.md 524, 1017, 1054; AUTONOMY.md 188;
  DOCUMENTATION.md 190, 209; census rows REV34 and RBF2; README.md 79; CHANGELOG.md 5072.
- Sweep A, `-i "review log|reviewer log|checks and evidence|running log|re-run the method|third
  party"` -> 66 hits. Relevant: AUTONOMY.md 222; REVIEW.md 538, 546; brief.md 160;
  orchestrator-prompt.md 60-76; fold-prompt.md 12; census rows REV34, AUT25, RDR27-29.
- Sweep B, `-i "safeguard|declin(ed|es) (a|the|two|both)|model extraction|extraction
  limit|transcript of thought|internal deliberation|chain of thought|reasoning transcript"` -> 13
  hits. Relevant: AUTONOMY.md 191, 220; REVIEW.md 528; orchestrator-prompt.md 67.

##### Asserted proof re-driven: "the drain's own instructions record the narrowing and why"

- At HEAD: `skills/review/orchestrator-prompt.md` 66-68 reads "Keep the wording to checks and
  evidence: a wider wording was refused by a model safeguard, and the orchestrators stopped at
  their first message." The narrowing and the why are both there. Reproduces at HEAD.
- When it entered the tree: `git log --format='%h %cI %s' -S'refused by a model safeguard'` ->
  earliest `d9d1589e` 2026-11-18T22:43:24+13:00. The claim was written by `aa3409b0`
  2026-11-16T13:49:35+13:00.
- `git grep -n -i -e "checks and evidence" -e "model safeguard" aa3409b0 -- skills instruments
  docs/method tools commands` -> only AUTONOMY.md 219, 221 (the claim itself).
- `git show aa3409b0:skills/review-drain/{SKILL,orchestrator-prompt,fold-prompt}.md | grep -n -i
  "review log|running log|method|third party|narrow|wording"` -> no review log, no narrowing, no
  third-party test in any of the three.
- Reading: for about 57 hours after landing, the grounding named instructions no reader of the
  repo could open (they sat in a record outside it); from `d9d1589e` on they are in the tree.
  Candidate finding (V1/V5 pointer by description, no path). Criterion: V2, V5.
- Also read for this: `skills/review/orchestrator-prompt.md` 60-70 blames to `a1cc5f2d`
  (2026-11-25), text first added by `d9d1589e`.

##### Attribution and later commits

- `git blame -s -L494,497 -L524,547 -L1053,1054 -- docs/method/REVIEW.md` -> 9 lines `a879c93a`,
  14 lines `aa7746e8`, 7 lines `aa3409b0`. `-L188,223 AUTONOMY.md` -> 36 lines `aa3409b0`.
  `-L206,210 DOCUMENTATION.md` -> 5 lines `aa3409b0`. `-L154,163 skills/review/brief.md` -> 8
  lines `aa7746e8`, 1 `a879c93a`, 1 `90c42ece` (older). No later commit has rewritten a delta line.
- `git log --format='%h %cs %s' -L538,539:docs/method/REVIEW.md -s` -> the test sentence was
  written by `aa7746e8`, replacing `a879c93a`'s wording.
- `git merge-base --is-ancestor 78bf586e HEAD` -> exit 0; `git log --oneline 78bf586e..HEAD --
  <delta paths>` -> empty (no commit on the delta's paths since the brief's HEAD; 58 commits in
  all). `git log --oneline aa3409b0..78bf586e -- <delta paths> | wc -l` -> 17. The brief says its
  run "returned eight commits"; the same command returns 17 at the brief's own HEAD. Not
  reproduced. Note against the brief, not the delta.

##### Probe P1: does the doctrine restate third-party constraints at HEAD? (A3, lens 3, V1)

- `grep -n -i -E "five-hour|...|weekly (usage |allowance|cap|limit|budget)|context
  (window|cap|limit)|rate limit|usage (cap|limit)|session cap|...|sandbox"` over
  `docs/method/*.md`, `skills/*/*.md`, `CLAUDE.md`, `docs/build/*.md`, templates (census
  excluded). Hits read in place:
  - `docs/method/ECONOMICS.md` 10-18: the model vendor's three billing states, incl. "past the cap
    the same model's next token silently becomes usage-billed"; 22-24 draw-down rate.
  - `docs/method/ECONOMICS.md` 152-158: the forge's CI billing (public free, private metered,
    rounded up to the whole minute); 195-198: "Linux 1x, Windows 2x, macOS 10x" (blame:
    `035ce65a`, 2026-07-13).
  - `docs/method/AUTONOMY.md` 89-91: branch protection and fork-PR approval "cannot be set while a
    repo is private on the free plan" (blame `dd3d60d4`, 2026-11-10), 100 lines above the delta's
    "The doctrine does not restate them".
  - `docs/method/REVIEW.md` 377-380, `skills/review/brief.md` 122-124: the harness scanner's own
    exclusions bar markdown.
  - `skills/review/run.md` 241: "A sandboxed API route (no network, no `gh`, temp-only writes)".
  - `docs/method/CONCURRENCY.md` 1291: "session cap, the harness limit; per-item close means the
    cut costs at most the in-flight item". This is the rule AUTONOMY.md 206-207 points at: reached
    (V5 ok). No number in it.
- The principal's quoted words (AUTONOMY.md 194-200) say "third party or external constraints";
  the delta's rule (191-192, DOCUMENTATION.md 206-210) reaches "the model and the harness" only.
- Positive control for the grep: it matched AUTONOMY.md 191-192 (the delta itself) in the same run.
- Candidate finding: scope narrower than the quoted words, unlabelled; "does not restate" untrue
  of the doctrine as it stands; no test to tell a forbidden restatement from the seam's
  live-proven delta (DOCUMENTATION.md 201-205 says the wrapper owns those). Criterion: the
  acceptance test (captures, narrows, widens), V1, V5.

##### Probe P2: the floor against a record carrying exact commands (lens 4)

- Built a scratch file `docs/reviews/sample-log.md` under the scratchpad (constructed, no real
  data): lines carrying a home-directory absolute path naming an invented private repo, an ssh
  command with a user-at-host token, an invented API read returning a private repo's name, a
  private-range IPv4 and a MAC address.
- `nice -n 10 python3 tools/leakscan.py --root <scratch> <file>` -> 3 findings: the user-at-host
  token (as the email shape), the MAC, the IPv4. Not flagged: both home-directory paths, the
  private repo name in the path, the captured API output. This is the positive control: the
  instrument fires on shapes it knows.
- Second file: this machine's real worktree path and real home path (variables, never printed),
  a bare internal-style hostname with no user token, an invented `gh api` read naming a private
  repo. `leakscan` -> "clean (structural + local)", with the machine's own term list in play
  (default location outside the repo; not printed or read by me).
- `tools/pathscan.py` on the first file -> clean, "0 path reference(s) checked". `secretscan` ->
  clean (no credential shape was planted; no claim made about it).
- `grep -l -E "/Users/|home[ -]path" tools/*.py` -> pathscan, pins, secretscan, worktree and
  tests; `pathscan.py` 704, 939 treat a home-path prefix as not-a-repo-path (skipped, not
  flagged). No floor tool flags a home path in a Markdown record.
- `docs/method/RECORD.md` 527-553 (*The record is public*): "no scanner can hold this rule ...
  it binds through write-time discipline plus periodic review sweeps".
- `docs/method/REVIEW.md` 277-280: the placeholder rule covers "the spawn prompt, the release
  message and any resume message" only. The method-record paragraph (524-547) and the skill
  mirror (156-163) say "exact command ... and what it returned" with no limit on what may be
  written. The drain prompt carries one (orchestrator-prompt.md 66, 80-84, 91-93).
- Catalogue: OWASP ASVS 4.0.3 V7, fetched read-only from the project's public repository
  (`4.0/en/0x15-V7-Error-Logging.md`). 7.1.1 no credentials in logs; 7.1.2 no other sensitive
  data as defined by local policy; 7.1.4 each event allows a timeline; 7.3.1 encode to prevent
  log injection; 7.3.3 logs protected from unauthorised access and modification; 7.3.4 time
  sources, prefer UTC.
- Scratch files deleted (`rm -rf` of my own probe folder) at 2026-11-29T21:34Z.
- Candidate finding: the rule compels exact commands and outputs into a published file and says
  nothing of what the record must not carry; the guard lives in one review shape's prompt; the
  floor passes a home path, a bare hostname and a captured private name. Criterion: lens 4 at
  design altitude; ASVS 7.1.2; RECORD.md *The record is public*; REVIEW.md *When a finding is
  fixed before use* (irreversible kind: publication).

##### Probe P3: propagation surfaces (V3, lens 3)

- `docs/build/templates/docs/reviews/README.md` 1-108: "a thin floor (enough to act on without
  opening atelier)"; its *Format* section lists the brief's fields; no line says what a verdict
  carries; nothing on a method record.
- `docs/method/PROPAGATION.md` 28-32: "`CHANGELOG.md` carries one human-readable line per
  doctrine change"; 404-406: "a commit that changes what a skill, command or method file tells a
  session to do carries its entry in the same commit". Both present at `aa3409b0` (`git grep` at
  that commit: lines 29 and 371).
- `git show --stat --format='%h' <c> | grep -c CHANGELOG` for the three delta commits -> 0, 0, 0.
- `grep -n -E "160/1460|\(2026-11-1[4567]" CHANGELOG.md` -> entries dated 2026-11-14 and
  2026-11-16 for other items (positive control), none for this delta. `grep -n -i -E
  "managed|never fatal|vendor limit|method record|its method|irrefutable|records its method"`
  -> only line 828, inside the `430/010` entry ("a verdict with its method").
- Candidate finding: neither rule reached the adopter's two signals. Criterion: V3; PROPAGATION.md
  as quoted. Shown by command.
- `nice -n 10 python3 tools/stampscan.py --root <WORKTREE>` -> clean, 1 stamped block verified
  (the template's floor region). The skill's stamp comment is not compared by any tool, so A5
  rests on reading.

##### Reading checks (file and line), with the criterion each was read against

- A1, the three parts against the quoted words (REVIEW.md 525-528) and the cited practice
  (orchestrator-prompt.md 60-66): "methodology" -> part 1 and part 2; "reasoning" -> part 3 and
  step 3's "findings with the reasoning behind each" (495). Author's additions: "in what order",
  "what it left out and why" (in neither the words nor the drain prompt); evidence and criterion
  for every non-finding (the drain prompt asks only for "each point checked and not raised"); the
  third-party test (the drain prompt's, not his); "binds a FAIL as much as a PASS"; "incomplete".
  None carries a label of the kind the file uses elsewhere (REVIEW.md 594-596, 610, 827-830, 153).
- The test sentence (538-539) against REVIEW.md 46-48 ("two cold reviewers diverge anyway"),
  `00-APEX.md` truth test ("repeatable, challengeable, contrastable") and EVIDENCE.md 87-94 (fact
  and interpretation are different claims). `a879c93a`'s wording was "re-run each check and either
  reach the same result or name the step where they part".
- "Incomplete" (541-542): searched REVIEW.md for what follows from it. Withdrawn (577-591),
  accepted in part (593-606) and degraded (608-629) each name who decides and what happens;
  rule 4 says "unauditable is non-compliant" (292). "Incomplete" names neither. Census row REV34
  classes the rule "directive-only".
- A4, the two sections side by side: AUTONOMY.md 171-180 against 190-192 and 211-214. The
  harness's classifier is named in the first ("by the harness's classifier") and is plainly "a
  safeguard that declines a request" in the second. First move differs: put the refusal to the
  principal (175-177) against narrow and try again, asking only where narrowing costs quality
  (211-214). `instruments/ccclose` 194-199, 885-891: the workaround check flags a delete reached
  by a route no refused call used, and by design does not flag a retry.
- AUTONOMY.md 209-210 ("Other items, other repos") against CONCURRENCY.md 776-797 (*Stay in your
  lane*; *Work lands in the repo it changes*).
- AUTONOMY.md 204-216 against the two grounding cases (218-223): case 1 shows naming and
  resuming; case 2 shows narrowing. Neither shows "carry on with what does not depend on it",
  "hand it up", or the stop-and-ask clause. Neither case names a board item or record (compare
  182, "`180/180`").
- AUTONOMY.md 206-208 against CONCURRENCY.md 867-929 (*Surviving an interrupted session*, which
  names "a session-limit stop" first): the fuller home is not pointed at.
- A5, skill 154-163 against REVIEW.md 532-542: parts match in compressed form ("and lenses" and
  "rule or" dropped). The skill ties "incomplete" to failing the third-party test; the parent
  ties it to lacking the record. The skill drops the FAIL/PASS sentence and the limit sentence.
- A6: DOCUMENTATION.md 206-210 -> AUTONOMY.md 188-202 holds "The doctrine does not restate
  them" and the ruling. Rule reached. AUTONOMY.md 201-202 -> DOCUMENTATION.md 196-200 holds the
  reason (rot, drift). Rule reached.
- REVIEW.md 1053-1054 -> "the lifecycle's verdict step" (494-497) -> the paragraph (524-547).
  Reached. REVIEW.md 1017-1019 (a later commit) points at the same place. Consistent.
- `00-APEX.md` 1-283 read whole for the acceptance test's last sibling.
- Headings confirmed to exist: COMMUNICATION.md 214 (*Asking for a ruling*); EVIDENCE.md 121
  (§9), 403 (§18), 489 (§19).

##### Checked and not raised (act 1)

- EVIDENCE.md hunk in `a879c93a`: marker move only.
- The limit kinds list (AUTONOMY.md 190-192) as a restatement: no value, threshold or product
  rule in it; read as recognition aids. Not raised on its own; "a sandbox with no network" is
  often the operator's setting and not the maker's, recorded as an aside under the finding on
  the rule's reach.
- "a weekly usage cap" in the grounding note: a dated incident, not a rule. Not raised.
- "Name it ... in the record" as a privacy channel: naming a limit kind exposes nothing the
  record rule does not already govern. Not raised.
- Log injection (ASVS 7.3.1) and log protection (7.3.3): they bear on the drain's fold and the
  out-of-repo log file, which later commits wrote and other passes own. Not raised here; noted.
- Every-verdict reach of the rule onto small inline reviews: the record scales with the checks
  run; his words say "a review". Not raised.
- Home of the limits rule in AUTONOMY.md: adjacent to its sibling section; acceptable. Not raised
  beyond the missing pointer to CONCURRENCY.md 867.
- The two delta rules riding one board item: cannot be judged before the item is read (phase 2).

##### Not run, with reason

- `/security-review`: the delta is Markdown, which the scanner's own exclusions bar, so a clean
  pass would be empty by definition; and the brief file is dirty in this tree once act 1 is
  appended. Discharged in one line in the verdict.
- No live safeguard, usage cap or classifier refusal was triggered to test the limits section:
  doing so would be the act the section governs and proves nothing about its wording. A4 is
  answered by constructed cases set against the two texts.
- Verdicts appended since 2026-11-16 (the rule's real-world behaviour) and the 2026-11-15 drain's
  records: barred until phase 2.
- The principal's quoted words against their source (the board item): barred until phase 2.
- Full test suite: not needed by any finding; load 13 to 22 on 12 cores.

##### Exact patterns for the sweeps abbreviated above

- Probe P1's grep, in full: `grep -n -i -E "five-hour|5-hour|5 hour|five hour|weekly (usage
  |allowance|cap|limit|budget)|context (window|cap|limit)|rate limit|usage (cap|limit)|session
  cap|[0-9]+k tokens|200k|1M context|per week|resets? (at|on|every)|subagents? (cannot|can't|can
  not)|maximum of [0-9]+|at most [0-9]+ (agents|tools)|sandbox"` (one line, no break inside the
  pattern) over `docs/method/*.md skills/*/*.md CLAUDE.md docs/build/*.md
  docs/build/templates/*.md docs/build/templates/docs/*.md`, then `grep -v "census/"`.
- ECONOMICS.md follow-up: `grep -n -i -E "cap\b|allowance|weekly|window|reset"
  docs/method/ECONOMICS.md`, then lines 1-30, 150-160, 190-200 read in place.

##### A2 applied to this pass (written before the verdict)

- Re-runnable by a third party at HEAD `0135d9f4`: every coldsweep, git, grep, scanner and test
  line above; every file-and-line reading; the ASVS fetch (public).
- Re-creatable but not identical: probe P2 (files deleted; shapes described, values not kept;
  the second file's result depends on a machine's own term list, though the home-path result
  held with and without one).
- Not re-runnable: the load figures; the order I read in and what I did not open (my word only;
  the harness transcript that could show it is not part of the record).
- Not decided by a re-run at all: every severity, every class, and whether two texts that give
  different first moves "contradict". A third party re-running these checks gets the same
  evidence; nothing in the method makes them reach the same verdict. This is the evidence for
  the candidate finding on the test sentence.

##### Candidate findings carried to the verdict (id, severity, class, deciding criterion)

- VM1 MODERATE, risk (irreversible kind) — record content unguarded in a public repo. Lens 4;
  ASVS 7.1.2; RECORD.md 527-553. Probe P2.
- VM2 MODERATE, risk — the third-party test asks for the same verdict. V5 (REVIEW.md 46-48);
  apex truth test; EVIDENCE.md §5. A2 above.
- VM3 MODERATE, risk — "incomplete" has no consequence and no checker; self-attested record.
  V1; brief's worst failure 1.
- VM4 MODERATE, risk (way-round-a-check kind) — limits section against the refused-call
  section. V5; A4.
- VM5 MODERATE, issue for the shown limb — the no-restatement rule's reach, truth and test.
  Acceptance test; V1; V5. Probe P1.
- VM6 minor, issue — no changelog entry, template silent. V3; PROPAGATION.md 28-32, 404-406.
- VM7 minor, risk — additions carry no label. Acceptance test.
- VM8 minor, issue at landing and risk at HEAD — grounding cites records by description.
  V1, V2; apex (repeatable proof).
- VM9 minor, risk — bullets a cut session cannot carry out. Lens 1.
- VM10 minor, risk — sibling pointers ("other repos"; the interrupted-session section; the
  decision device). V4, V5.
- VM11 minor, risk — the quoted third sentence left without a bearing after `aa3409b0`. Lens 2.
- VM12 minor, risk — the record defined in two places that differ; written twice in the drain
  shape. V4.
- VM13 note — the brief's "eight commits" is 17.
- VM14 note — EVIDENCE.md §18 and §5 not pointed at for non-findings.

##### Corrections and late checks before saving act 1

- Correction to probe P2 above: I wrote that `pathscan.py` 704 and 939 skip a home path. Read
  again (lines 700-708): that code blanks a leading tilde prefix, not an absolute home path. What
  the probe showed is only that `pathscan` checked 0 references in the file. The verdict says
  that and no more.
- C24: `grep -n -i -E "method record|third party|re-run the method" tools/reviewscan.py` -> no
  line. The scanner does not read for a method record.
- `python3 tools/wrapscan.py --help` and its header: the wrap gate covers the doctrine folders,
  not the review store. Act 1 is still kept to 100 columns: `awk 'length > 100'` on the draft ->
  no line.
- A whole-repo `pathscan` run (to learn how the gate treats record files) printed seven board
  item file names with the path tokens it flagged in them (sections `010` and `020`); names and
  tokens only, nothing about this delta. Disclosed here; it came after the verdict text was
  drafted.

##### Act 1 saved (2026-11-29T21:41:29Z)

- Appended below a `---` divider in the brief; Status line updated; brief now 880 lines.
- Gate scanners run on the brief file after the append, each `nice -n 10 python3 tools/<x>.py
  --root <WORKTREE> <brief>`: leakscan clean; secretscan clean (1 advisory, the 40-character
  HEAD hash); conflictscan clean; linkscan clean; reviewscan clean; datescan clean; attribscan
  clean; spellscan and sizescan opened no file (the review store is outside their surface);
  pathscan 5 warn-only findings (3 in the brief's own text, 2 in mine: a path that existed only
  at `aa3409b0`, and the ASVS file's path in its own repository); `floor.py --list` shows
  pathscan as warn-only.
- Tally: 0 MAJOR, 5 MODERATE (VM1-VM5), 7 minor (VM6-VM12), 2 notes (VM13, VM14).
  PASS-WITH-FINDINGS.
- Scratch: probe folder and verdict draft deleted. Nothing staged, nothing committed.
- Waiting for the release. Nothing barred has been opened.

#### Act 2 — reconcile, after the release (2026-11-29T21:43Z onward)

Release received from the orchestrator: act 1 committed and landed as `4ebfd9d9`, unrevised;
the held sibling and the brief's other phase-2 records opened to me. `git log --oneline -3` ->
`4ebfd9d9` at HEAD, tree clean; `git show --stat --format='%h %s' 4ebfd9d9` -> one file, 604
insertions, 1 deletion (the brief). Load 11.31 on 12 cores.

##### Opened, in order

1. `<HELD_COPY>` whole, 60 lines: 9 questions, 3 facts.
2. The board item, `docs/roadmap/160-doctrine-review-owed/1460-...md`, whole, 93 lines.
3. The three delta commits' bodies: `git show -s --format='%h %aI%n%B' a879c93a aa7746e8
   aa3409b0`.
4. `docs/sessions/2026-11-15-2026-review-integrity-b27a.md` whole, 43 lines (the authoring
   session's file).
5. `docs/sessions/2026-10-17-0900-review-batch-twenty-one-cold-passes.md` 80-95 (found by `grep
   -rn -i -E "usage (cap|limit)|weekly (cap|limit)"` over the three record stores, filtered to
   2026-10-16 to 19).
6. `docs/reviews/2026-11-09-0207-close-loose-ends-refusals-cold.md`: status header 1-12, the
   outline, lens 1 (268-300), LE2 (403-412), reconcile answers 5-7 (555-566), log 716-726.
7. Two later verdicts sampled for the test: `2026-11-14-0300-the-2026-11-12-answers-cold.md`
   (outline; log 744-790) and `2026-11-09-0207-datescan-blockquote-reports-cold.md` (outline; log
   889-935).

##### Checks

- R1, the quotes against their source: a script normalising whitespace and testing each quoted
  ruling as a substring of the item -> the `REVIEW.md` quotation (229 characters) is in the item's
  20:15 message, verbatim; the `AUTONOMY.md` quotation (506 characters) is in the item, verbatim.
  The item also carries the drain summary the principal pasted "as his example of what he meant":
  its four lines are the paragraph's three parts and the test sentence (the paragraph adds only
  "and lenses").
- R2, the 2026-11-15 drain's practice: `grep -l -E '^#+ .*Review log \(reviewer, verbatim'
  docs/reviews/*.md | wc -l` -> 51 of 297 files. `git log --format='%h %cI %s' -S'Review log
  (reviewer, verbatim' --reverse -- docs/reviews | head -6` -> the first six folds are
  2026-11-16 10:47 to 11:28 NZDT (2026-11-15 21:47 to 22:28 UTC). The practice was real on the
  date the paragraph cites.
- R3, the first grounding case: `docs/sessions/2026-10-17-0900-...md` 83-86: "Three reviewers
  died with a 429 within a minute of spawning ... On Mike's word that the budget was resolved,
  each reviewer was resumed by message to its own transcript and disclosed the interruption".
  Verified in the tree. One drift: `AUTONOMY.md` 219 says "once it lifted"; the record says the
  resume was on the principal's word.
- R4, the second grounding case: `grep -rn -i -E "safeguard|refused at (its|their)
  first|stopped at their first"` over `docs/sessions` and `docs/roadmap` -> three hits, none
  about it. No record in the tree beyond the two statements act 1 found; the authoring session's
  file says "The principal's user-level drain instructions carried the same restatement and now
  point to the new section instead", so at landing the instructions were a user-level record
  outside the repo. Unverified, not false. The wider wording is recorded nowhere I can open.
- R5, home-directory paths in landed logs (the act 2 check VM1 named). A script over the 51
  files: split each at its review-log heading, count matches of a home-directory path pattern
  (the macOS users root, one name segment, a slash) at and below the heading, and date the
  heading line by `git blame`. Result by fold date (NZDT): 2026-11-16, 25 verdicts with a log, 20
  with at least one such path in the log, 39 occurrences; 2026-11-23, 23 verdicts, 23 with one,
  41 occurrences; 2026-11-30, 3 verdicts, 0 with one. Total 43 of 51 logs, 80 occurrences. First
  segment after the home directory: `worktrees` 61, the harness's dot-folder 17, one other
  dot-folder 2. Worktree paths in those logs that do not name atelier: 0. No value printed.
  `git log --format='%h %cI %s' -S'no home path' -- skills` -> `b7a3a694`, 2026-11-26 NZDT: the
  drain prompt gained its guard between the second and third groups.
- R6, the closed list: `grep -n -E "^## PD|Data:" docs/PERSONAL-DATA.md` -> PD1 to PD5. The home
  directory's name segment equals the listed first name in lower case (PD4), so R5 shows no
  unlisted personal datum; what it shows is the path class the drain prompt and rule 4's
  placeholder clause now bar from a public record.
- R7, verdicts since the rule by form (heading-keyed, so a rough count): a script finding each
  file's first "Verdict" heading, dating it by `git blame`, keeping those on or after 2026-11-16
  NZDT -> 59 files; 51 with an appended log; 23 with a method heading inside the verdict; 17 with
  both; 2 with neither (both folded 2026-11-16). `grep -rn -i -E "verdict (is|was|as)
  incomplete|incomplete verdict|called incomplete"` over the three record stores -> one hit,
  dated 2026-10-17, before the rule. Nothing has been called incomplete under it.
- R8, the test applied to three later verdicts: (a) the refusals pass (fold 2026-11-23): its
  load-bearing counts are a census of the machine's own transcript store (107, 28, 22, 4 files;
  1618 / 89 / 12), which a third party cannot open and which its own text says is "superseded by
  growth"; its git and scanner lines re-run at its pinned HEAD. (b) the 2026-11-12 answers pass
  (fold 2026-11-22): commands and results per step; one check abbreviates its path list ("the 8
  non-board delta paths"); a home path in its header line. (c) the datescan pass (fold
  2026-11-29): a Method section in the verdict and a 582-line log with placeholders, the record
  written twice. In all three the checks can be re-run or cannot for reasons the log shows; in
  none does a re-run settle the severities. The test as worded sorts none of them into complete
  or incomplete.
- R9, the prior verdict on the adjacent section: its LE2 says the refused-call section's list of
  refusers is narrower than the live ones (the harness's own safety blocks, hooks), and counsels
  widening the principle. Its log (722) notes the limits section only as a later section that
  cross-references. It did not weigh the two sections against each other.

##### Reconcile outcomes (ids as in act 1; one finding formed here)

- VM1: class moves from risk to issue, shown by R5. Severity unchanged: R6 and the zero count of
  non-atelier worktree names bound what was exposed. Other private shapes (hosts, names outside a
  path) were not swept; the floor's term list reads green on the tree, which is all I can say.
- VM2: stands. New fact: the test sentence is from the summary the principal pasted as his
  example, so its wording is his example's, not only the author's. The conflict with `REVIEW.md`
  46-48 is unchanged. R8 is the evidence the brief asked for.
- VM3: stands; R7 (nothing ever called incomplete; a heading-keyed count cannot see content).
- VM4: stands; R9 widens the overlap (the harness's own checks sit in both sections).
- VM5: stands; the authoring session's own file paraphrases the ruling as "limits the model or
  harness maker enforces", the narrowing act 1 found.
- VM6: stands (sibling question 2 is the same site).
- VM7: narrowed. Act 1's A1 called "in what order", "what it left out and why" and the
  per-non-finding evidence "from neither"; R1 shows all three are in the pasted summary. What
  stays unlabelled in `REVIEW.md` is "binds a FAIL", "incomplete" and the limit sentence, and the
  paragraph does not say the list is his pasted example. `AUTONOMY.md`'s five bullets are
  unchanged by this.
- VM8: (a) stands, confirmed by the session file; (b) half answered: case 1 has an in-tree
  record the note does not cite, with the drift in R3; case 2 has none (R4). (c) stands.
- VM9 to VM12: stand. VM12 gains R7 (17 verdicts carry both a method section and a log).
- VM13, VM14: stand.
- VM15, formed at reconcile, minor, risk: the second and third paragraphs of his 20:15 message
  (a resumed reviewer picks up from its notes; a review is private while it runs and open once
  done, short of his order or harm) have their only home in a prompt template
  (`skills/review/orchestrator-prompt.md` 60-76, `resume-prompt.md`), unquoted there; his words
  are in the board item alone. Criterion: V4; rule 3 (a skill is doctrine by function); the
  item's own question.

##### Sibling and author questions, one line each

- Sibling 1 -> VM15. 2 -> VM6. 3 -> VM3. 4 -> VM3 (a heading-keyed guard would count headings;
  R7 is one). 5 -> VM11. 6 -> VM4. 7 -> A3, VM5. 8 -> VM1, now shown. 9 -> VM2.
- Sibling facts: 1 agrees with VM12 (the prompt says "review log", the doctrine "method
  record"); 2 agrees with C11; 3 (the item's delta names the skill's old path) is true and
  harmless, the move is `0c67dc0f`.
- Author's questions (item): parts capture his words -> yes, they are his pasted example (R1);
  "incomplete" -> VM3; a guard -> VM3; right section -> not raised; mirror sites -> VM6, VM12;
  citing the working notes once complete -> practice does (R2), doctrine says so only as
  grounding (VM12, VM15); restating a vendor limit -> A3, VM5; squares with the refused-call
  section -> VM4; grounding cases -> VM8.
- Commit bodies screened: each restates the item's account; nothing in them changes a finding.

##### Act 2 saved (2026-11-29T21:48:45Z)

- `### Reconcile` appended beneath the verdict; the Status line (three header lines) is the
  only earlier text changed: `git diff | grep -c '^-[^-]'` -> 3, all three the old Status. No
  act 1 line touched. Reconcile kept to 100 columns (`awk` check, one line re-wrapped).
- Scanners on the brief after the append, as in act 1: leakscan, secretscan, conflictscan,
  linkscan, reviewscan, datescan, attribscan all clean.
- Reconciled tally: 0 MAJOR, 5 MODERATE (VM1-VM5), 8 minor (VM6-VM12, VM15), 2 notes (VM13,
  VM14). PASS-WITH-FINDINGS.
- The release message is quoted in the reconcile with the held copy's path replaced.
- Not done, by direction: the sibling's fold, the held copy's deletion, any commit.
- No scratch file remains from this pass.
- Two over-long lines found by the awk check (VM15's heading line; one in the VM8 bullet) re-wrapped; re-check prints none. leakscan, reviewscan, datescan re-run clean.
