# Cold review — a verdict records its method, and a tooling limit is managed, never fatal (`160/1460`)

**Status: ACT 1 SAVED 2026-11-29 UTC — PASS-WITH-FINDINGS, 0 MAJOR · 5 MODERATE · 7 minor ·
2 notes. Act 2 (reconcile) waits on the sibling's release. Findings are the principal's to
decide; nothing applied.**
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
  the orchestrator holds outside the tree and releases after your act 1 is committed:
  `~/.claude/fable-held/atelier--2026-11-29-1924-verdict-records-its-method-cold.deferred.md`.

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
