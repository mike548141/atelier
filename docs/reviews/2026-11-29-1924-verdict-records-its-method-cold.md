# Cold review — a verdict records its method, and a tooling limit is managed, never fatal (`160/1460`)

**Status: BRIEF ONLY — the review has NOT run.**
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
