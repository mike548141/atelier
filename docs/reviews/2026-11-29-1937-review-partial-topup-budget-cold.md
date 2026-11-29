# Cold review — accepted in part, a degraded pass's top-up, budget never shapes a review, and the whole process at both scales (`160/1490`)

**Status: BRIEF ONLY — the review has NOT run.**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1490-rule-4-cold-pass-queued-review-partial-topup-budget.md`

**Pass type:** doctrine cold pass, per `docs/method/REVIEW.md` rule 4. Every paragraph in the
delta tells future sessions how a review is closed, repaired, paced or measured; that is doctrine by
function (rule 3). It carries the folded pass `160/1630` (slice 2 of `430/010`), now reviewed here.
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the pass.
A session that cannot run on it stops (rule 4).
**Approval and lane:** the item records the principal's pick of 2026-11-17 UTC, an answer to
options a session wrote, not a ruling, verbatim *"API credit if parity"* (option text: *"Run them on
the API credit lane where a pass can match laptop quality; any that can't wait for the drain."*),
and says it binds the whole widened pass on those terms, no wider. This drain is the "waits for
the drain" branch of that pick. Whoever takes the pass checks the lane at selection; this brief
widens nothing.
**Size of this pass:** medium. Three content commits: about 135 lines of new `REVIEW.md` prose,
about 30 lines across `ECONOMICS.md`, the child template's `ECONOMICS.md` and the brief skill.

## Spawn provenance

- **Authors of the work under review** (from the items' text and the commits' subjects; no delta
  commit's message body was read): queue-run session `78ca9153` (Opus 5.5, principal-opened,
  2026-11-16 UTC) and the worker it dispatched, which wrote the three `REVIEW.md` paragraphs and the
  `EVIDENCE.md` §19 pointer; queue-run session `08cd3b95` (Opus 5.5, principal-opened, 2026-11-20
  UTC) and the worker it dispatched, which wrote slice 2. Each queued its pass and may neither brief
  nor take it.
- **Who wrote this brief:** an Opus 5.5 (`claude-opus-5-5`) subagent worker of headless
  brief-writer session `8a554ca5`, started 2026-11-29 under the principal's review drain. Neither
  the worker nor `8a554ca5` wrote any of the delta. **Off-tier for review, disclosed: the worker
  forms no finding and writes no severity**, ran no review, used no Fable model, and stops after
  writing. This brief is itself written to the micro list under review; weigh it as evidence of how
  that list behaves, not as neutral ground.
- **Barred from running or orchestrating this pass:** `78ca9153`, `08cd3b95`, their workers and
  everything any of them started or instructed; `8a554ca5` and its workers, this brief's writer
  among them (whoever writes a brief does not run it).
- **Contact, disclosed (rule 4):** the worker's only instructions came from `8a554ca5`: the item
  numbers, the brief-writing method, the header shape, the landing steps and one later message
  correcting the provenance wording. They carried no framing of the delta. The worker had no
  contact with any author session.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes rule
  4's criterion. An off-tier orchestrator may hold the context partition and commit the records only
  if it forms no finding, writes no severity, and is disclosed in the claim, the pointer and the
  verdict, with its spawn prompt, barred-set choice and release message in the verdict's provenance.
- ⚠️ **Brief-writer's exposure, disclosed:** its launch prompt; items `160/1490` and `160/1630`
  whole (**they carry the authors' "what to test hardest" questions**); the intent records
  `160/190`, `320/760`, `430/010` whole and the first 25 lines of `320/570` (**they carry the
  authors' and hand-up filers' account, and `430/010` the principal's words in full and the filing
  session's reading**); `REVIEW.md` whole at HEAD; `skills/review/brief.md` whole; the brief parts
  of two earlier briefs for house form; the three delta commits body-free through `coldsweep`;
  `skills/review/run.md` lines 158-170; commit subjects through `git log`. It did not open the
  withdrawn design brief named below, any prior verdict, any delta commit's message body or any
  session log. Its harness also loaded user-level and repo instruction files, which hold private
  context this brief does not carry. Everything evaluative it formed is in the held sibling.

## The acceptance test

- **The principal's words**, quoted in the delta at HEAD (reading them is not barred): his
  2026-10-04 commission in `REVIEW.md` § *When to review — inline or batched*, the paragraph *Budget
  decides how many reviews run and when, never how a review is run*. The commission as a whole, with
  its "macro and micro" ask, is in the intent record (phase 2).
- **The labels.** Two paragraphs say they are "the repo's reading, not a ruling" (accepted in part;
  the top-up). Judge each label true, and each sentence of those paragraphs for whether it is
  grounded in the case it cites or invented to fill the paragraph (`CLAUDE.md`, *Ground
  everything*). The whole-process list says it "adds no requirement of its own": test each line's
  citation against the text it names.
- **The rules it must agree with:** the withdrawal rule beside it, the close rule (*Applying
  decisions to doctrine — and when the cycle stops*), rules 2 and 4 (the top-up departs from rule 2
  and reasons about rule 4's orchestrator clause), `ECONOMICS.md` § *Know the marginal cost of the
  running model*, and `EVIDENCE.md` §19.

## What the work is

Three content commits on `main`, UTC:

- **`bc383fb1`** (2026-11-16 11:07) — `review: accepted-in-part, degraded-pass top-up, budget never
  shapes a pass (160/190)`. `REVIEW.md` +62: three paragraphs (`160/190`, `320/760`, `430/010`
  slice 1).
- **`9e0ac28f`** (2026-11-16 11:08) — `review: point the re-run rule at EVIDENCE.md §19 (320/570)`.
  `REVIEW.md` +3.
- **`2f3aed4b`** (2026-11-20 07:46) — `review, economics: a review is never thinned to fit a budget,
  defined at both scales`. `REVIEW.md` (*The whole process, at both scales*, *What the list does not
  settle*, two lines of the slice-1 paragraph), `docs/method/ECONOMICS.md` (three places),
  `docs/build/templates/docs/ECONOMICS.md` (one line), and the brief skill (then
  the old `review-brief` skill file, now `skills/review/brief.md`).

Where it sits at HEAD `78bf586e`: `REVIEW.md` line 430 (the §19 pointer), 593-606 (accepted in
part), 608-629 (top-up), 965-989 (budget), 990-1049 (the whole process and what it does not
settle); `ECONOMICS.md` lines ~139-143, ~352-356, ~387-395; the template's `ECONOMICS.md` ~48-50;
`skills/review/brief.md` lines ~53-54 and ~67-76.

First confirm the tree holds the delta, then read each commit body-free:

```
git merge-base --is-ancestor 2f3aed4b HEAD; echo "exit=$?"
python3 tools/coldsweep.py --root . --commit bc383fb1 --path docs/method
python3 tools/coldsweep.py --root . --commit 9e0ac28f --path docs/method
python3 tools/coldsweep.py --root . --commit 2f3aed4b --path docs/method --path docs/build \
  --path skills
```

Plain `git show` is barred: in its default format it prints the message body (the author's account)
before the diff, and reading is atomic (rule 1). The commits also touch board items (the intent
records, barred until phase 2), so always pass `--path`.

**Commits since, on these paths.** `git log --oneline bc383fb1..HEAD -- docs/method/REVIEW.md`
lists 13 commits at `78bf586e`, and `git log --oneline 2f3aed4b..HEAD -- docs/method/ECONOMICS.md
docs/build/templates/docs/ECONOMICS.md skills/review/brief.md` six, among them the skill renames
(`0c67dc0f`, `10b32435`) that rewrote "the review-brief skill" and "the review-drain skill" in the
delta's lines to `/atelier:review brief` and `/atelier:review run`, and `ec294f16`/`a19daefb` (the
review bar, its own pass `160/1880`). Judge the delta as it stands at your HEAD, attribute each line
you question to the commit that wrote it (`git blame`, `git log -L`), and say in your scope line
which later commits you met. Pin your HEAD in the verdict.

## Why it earns a review

- **A half-ruled record read as settled, or a deferred half lost**: the accepted-in-part rule closes
  a cycle the principal meant to keep open, or adds record-shape requirements (status line, `review:`
  line) no case grounded.
- **A top-up that anchors on the verdict it checks**, so a degraded pass's findings are confirmed by
  reading rather than evidence; or an orchestrator barred or cleared on the wrong ground.
- **A budget rule that does not hold under pressure**: a session at the cap still finds a reading
  that thins a pass, because the whole-process list leaves a part out, or a list so wide that every
  departure from house habit becomes a "downgrade" no one may weigh.
- **A list that claims to add nothing but does**, so a requirement binds every adopter with no
  grounding and no pass of its own.

## Scope and non-goals

The widest the work admits: intent, decisions, the labelled readings, the doctrine text, every
mirror, and real-world behaviour (do briefs and passes written since 2026-11-20 meet the list; has
a top-up or a part-accepted record happened since, and did it follow the rule). Anything not named
a non-goal is in scope; a non-goal that fences off the risk is a finding.

**Non-goals:** `430/010` (c) the guard in code and (d) the resume record, which are unbuilt and
say so, except where the delta's text overclaims them; the later passes' commits named above,
except where they change, undo or contradict a line this delta wrote; `EVIDENCE.md` §19 itself,
which is not this delta (the one-sentence pointer to it is).

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, first. Is "accepted in
   part" a review-cycle question or a decision-record question? Is a top-up the right repair for a
   degraded pass, given that it must read the verdict it judges? Is a list of pointers the right way
   to define "the whole process", or does a list invite the reading that anything off it may be cut?
2. **Correctness & quality.** Each citation in the whole-process list against the text it names
   (the rule reached, not only the heading found, V5); each "the repo's reading" label; the budget
   paragraph's claim that it does not restate `ECONOMICS.md`'s tier rule; the skill's line calling
   a shared reviewer "a downgrade and not an option to offer" against the paragraph's own scope.
3. **Completeness / harvest.** Every surface that states these rules (V3): `ECONOMICS.md`, the child
   templates (`docs/build/templates/`, including its reviews README and any template `REVIEW.md`
   floor), the review `run`, `plan` and `brief` skills and their prompts, `docs/reviews/README.md`,
   `docs/reviews/withdrawn/README.md`. One home each (V4). Whether the one-reviewer-per-pass gap the
   text leaves open is honest or should have been closed.
4. **Security & privacy**, mandatory. Design altitude: a top-up reads a verdict whose folded sibling
   may carry private context from a private child; a part-accepted record carries his words on a
   deferral; a paused pass's record persists state. Judge what each exposes in a public repo, against
   an open catalogue (OWASP ASVS V8 data protection, or the domain's equivalent). `/security-review`
   has nothing to read: the delta is Markdown, which its own exclusions bar, so a clean pass is
   definitionally empty; discharge it in one line with that ground, and never run it while this
   brief or its sibling is dirty in your tree.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Load-bearing assumptions to attack

Each is a claim to damage with a probe or confirm by re-driving, never by reasoning alone.

- **A1.** Every line of the macro and micro lists points at a rule that already requires it. Probe:
  for each line, open the cited text and quote the sentence that binds; a line with no binding
  sentence at its citation is a requirement the list added.
- **A2.** The micro list matches the brief skill's § *Writing the brief* and the skill matches it
  (the list says it is what the skill "compresses"). Probe: line them up both ways.
- **A3.** The top-up paragraph's orchestrator test follows from rule 4's criterion and adds no rule
  of its own. Probe: construct two orchestrators (one that built the harness, one that only ran the
  queue) and apply rule 4's text alone, without the paragraph.
- **A4.** The accepted-in-part paragraph's close test agrees with the close rule (*Applying decisions
  to doctrine — and when the cycle stops*) and with `REVIEW.md` § *When a finding is fixed before
  use*, which landed later. Probe: walk a record with one MAJOR ruled and one deferred through both.
- **A5.** The budget paragraph and `ECONOMICS.md` § *Match the ceremony to the risk* no longer pull
  against each other. Probe: write the sentence a session at the cap would quote from each to
  justify a thinner pass, and say whether the delta answers it.
- **A6.** The §19 pointer reaches a section that holds the rule it names (V5).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once at HEAD `78bf586e`, 2026-11-29 UTC, from
the worktree root, niced and single-process. Read exit codes explicitly; check `uptime` first.

```
for c in bc383fb1 9e0ac28f 2f3aed4b; do git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
nice -n 10 python3 tools/pathscan.py docs/method/REVIEW.md docs/method/ECONOMICS.md \
  docs/build/templates/docs/ECONOMICS.md skills/review/brief.md; echo "exit=$?"
nice -n 10 python3 tools/linkscan.py docs/method/REVIEW.md docs/method/ECONOMICS.md \
  docs/build/templates/docs/ECONOMICS.md skills/review/brief.md; echo "exit=$?"
cd tools && nice -n 10 python3 -m unittest test_templates; cd ..
cd tools && nice -n 10 python3 -m unittest test_subject_skills; cd ..
```

Observed at `78bf586e`: every ancestor check exit 0; `pathscan` clean, 4 files, 20 path references;
`linkscan` clean, 4 files, 2 internal links; `test_templates` ran 58 tests, OK; `test_subject_skills`
ran 45 tests, OK. No test pins any of the
four paragraphs; weigh that under lens 3, not as a defect by default.

**Asserted proofs in scope.** "`/atelier:review run` spawns one reviewer per pass" (*What the list
does not settle*): re-drive it from `skills/review/run.md` and the code it drives
(`instruments/ccfleet`), read-only. "The guards in code and the resume record are not built":
confirm against the tree. The accepted-in-part paragraph's grounding (a private sibling's pass,
RC10, 2026-08-15) is outside this repo: weigh it as unverified, not false, and say so.

## House rules for the pass

- **Live systems:** read-only. No push, no write to GitHub, no network service changed. A check that
  needs a write is marked NOT RUN, with why.
- Never print a secret or any personal data. This repo is PUBLIC: quote no private repo name, host,
  path or client; a child's record is described by class only.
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

Barred until phase 2 (rule 2): `docs/sessions/`, every prior verdict in `docs/reviews/`, every item
under `docs/roadmap/160-doctrine-review-owed/` beyond its title (the two pass items among them,
which carry the authors' questions), each delta commit's message body, and:

- **The intent records**, which carry the authors' and filers' account and the principal's words in
  full:
  - `docs/roadmap/160-doctrine-review-owed/190-review-md-gap-the-cycle-of-an-adr-accepted-in-part.md`
  - `docs/roadmap/320-child-filed-findings-via-pointing-up/760-hand-up-review-md-has-no-shape-for-a-live-only-top-up-of-a-degraded-pass.md`
  - `docs/roadmap/320-child-filed-findings-via-pointing-up/570-missing-house-rule-a-cannot-work-built-from-reading-is-not-accepted-while-a-cheap-test-exists.md`
  - `docs/roadmap/430-review-quality-is-never-traded-for-budget-mike-commissioned/010-reinforce-the-rule-in-doctrine-and-guard-it-in-code.md`
- **A withdrawn pass on the same commission** (a design-pass brief withdrawn before it ran; never
  reading before your verdict, `REVIEW.md` § *A pass that is not accepted is withdrawn*):
  `docs/reviews/withdrawn/2026-11-01-1154-review-never-thinned-for-budget-cold.md` and its
  `.deferred.md`.
- **The held sibling** (attack angles and seeded questions, by count: 9 questions, 3 facts), which
  the orchestrator holds outside the tree and releases after your act 1 is committed:
  `~/.claude/fable-held/atelier--2026-11-29-1937-review-partial-topup-budget-cold.deferred.md`.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/760-hand-up-review-md-has-no-shape-for-a-live-only-top-up-of-a-degraded-pass.md \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/570-missing-house-rule-a-cannot-work-built-from-reading-is-not-accepted-while-a-cheap-test-exists.md \
  --also-exclude docs/roadmap/430-review-quality-is-never-traded-for-budget-mike-commissioned \
  --also-exclude docs/reviews/withdrawn \
  "accepted in part|top-up|downgrade|whole process|one reviewer"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Phase 1 (act 1).** Reproduce the floor first; work the lenses, your own assumptions, A1–A6 and the
re-run list. Append your verdict below a `---` divider in THIS file: provenance repeated (how you
were spawned, your tier, your lane against the approval above, any orchestrator, what you read, the
UTC day); your method record, per `REVIEW.md` § *The lifecycle* (what you examined, in what order,
for which lens; every check with its exact command or file and line and what it returned; every
finding and non-finding with its evidence and the criterion that decides it); per-lens answers;
V1–V7 each answered or discharged with grounds; a per-commit ledger (read body-free yes/no, findings
by id); findings with stable IDs (prefix `PT`: `PT1`, `PT2`, …), each with a severity (MAJOR /
MODERATE / minor / note) and a class (issue or risk; `REVIEW.md` § *When a finding is fixed before
use*); an overall PASS / PASS-WITH-FINDINGS / FAIL line with counts; a re-run ledger; a follow-up
checklist. Then STOP: act 1 is committed, unrevised, **before** the sibling is opened.

**Phase 2 (act 2).** Open the sibling and the barred records; screen the delta commits' bodies;
append `### Reconcile` beneath your verdict, with notes against the sibling's questions, the pass
items' questions and the authors' accounts, any finding formed at reconcile marked as such, and the
overall line restated. Never revise act-1 text. Then fold the sibling in below the reconcile and
delete the held copy.
