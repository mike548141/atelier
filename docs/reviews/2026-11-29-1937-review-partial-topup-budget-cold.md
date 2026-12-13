# Cold review — accepted in part, a degraded pass's top-up, budget never shapes a review, and the whole process at both scales (`160/1490`)

**Status: ACT 1 WRITTEN, 2026-12-13 UTC — PASS-WITH-FINDINGS (0 MAJOR, 7 MODERATE, 6 minor,
1 note; `PT1` to `PT14`); the reconcile (act 2) waits on the sibling's release.**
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

---

# Verdict — act 1 (cold, written before the sibling or any barred record was opened)

**PASS-WITH-FINDINGS: 0 MAJOR, 7 MODERATE, 6 minor, 1 note** (14 findings, `PT1` to `PT14`).
Three are classed issue (`PT3`, `PT7`, `PT9`: each shown by a command or a live instance); the
rest are risks. Every finding is the principal's to decide (rules 3 and 4): nothing was applied.

## Provenance

- **Reviewer:** one fresh session on Fable, the principal-named review tier, exact model id
  `claude-fable-5-2`, taken as the newest of the tier at selection by the orchestrator. Started
  for this pass alone. UTC day: 2026-12-13.
- **Spawn chain:** spawned by headless orchestrator session
  `2d02e212-1974-4148-9e24-096dad0aff4a` (Opus 5.5), itself started by drain session
  `0c4e71bc-fe98-49a7-969d-5b0d98d7c08b` (Opus 5.5). Both are off-tier orchestrators, disclosed
  here before the findings: they hold the context partition, form no finding and write no
  severity. By the spawn prompt's account neither wrote the brief nor any of the delta, and I was
  not started or instructed by `78ca9153`, `08cd3b95`, `8a554ca5` or their workers. I cannot
  verify that account from inside the pass; it is the orchestrator's statement, recorded as such.
- **Lane, against the approval:** the Agent SDK, API-credit lane, on the laptop, under the
  principal's drain order of 2026-12-13 as the spawn prompt quotes it. The item's approval is
  "API credit if parity". **Parity judgement: met.** Every tool the brief asks for was to hand
  (git, `coldsweep`, `pathscan`, `linkscan`, the two test modules, `leakscan`, a network read
  for the open catalogue). No check was dropped for want of a tool. No tool call was refused.
  One thing the principal should know: the harness showed this pass a spend cap of 30 US dollars;
  act 1 used about 6. The cap shaped nothing, but a per-pass cap is itself a budget that could
  shape a pass, and nothing in the delta says what a reviewer does when one nears (`PT11`).
- **Worktree:** the pass's review worktree, `<WORKTREE>` (a detached checkout named for item
  `160/1490`), read-only to me but for this file. **HEAD pinned: `2234bb86`** (the claim commit).
  The brief was written at `78bf586e`.
- **Barred set, as I kept it:** `docs/sessions/`; every verdict in `docs/reviews/`; every item
  under `docs/roadmap/160-doctrine-review-owed/` beyond its title; the four intent records; the
  withdrawn brief and its sibling; each delta commit's message body; the held sibling. None was
  opened. Sweeps ran through `coldsweep` with the brief's `--also-exclude` list (twice with the
  whole `320` and `430` sections excluded, which is wider than the brief asks).
- **Exposure, disclosed:**
  - `CHANGELOG.md` lines 1025 to 1040, met through the sanctioned sweep: the author side's
    summary of slice 2. It says what the diff says and steered no finding.
  - `docs/method/census/2026-11-16-1142-record-review-concurrency.md` rows `REV37`, `REV38`,
    `REV40` and its first 25 lines; the file says a worker of queue run `78ca` wrote it, so
    these rows are the author side's own one-line summaries of its rules. I use `REV38` as
    evidence in `PT3` and say there what it is. Also lines 112 to 115, 326 and 352 to 357 of the
    2026-11-23 census on skills and commands.
  - The board index, `docs/ROADMAP.md` lines 1 to 40 (the section table), and the titles of
    the intent records as the brief prints them. The title of `160/190` names an ADR; `PT2`
    uses that.
  - A mechanical count over the 50 review files dated 2026-11-20 or later (names and counts
    only, the text above each file's first divider, no file opened for reading), and a keyword
    grep of two unrun briefs (Status QUEUED, no verdict in them). Used in `PT7`.
  - My harness loaded the repo's `CLAUDE.md` and user-level instruction files. The user-level
    files hold private context, and part of it bears on the degraded-pass paragraph. I quote
    none of it and rest no finding on it. `PT3` was formed from `skills/review/run.md` line 286;
    the principal can test it against his own record.
  - The session log: not read. I skipped step 4 of the read order.
- **Orchestrator messages (rule 4).** The spawn prompt is below, whole, re-wrapped to this
  file's width with no word changed, each absolute path replaced by a named placeholder
  (`<WORKTREE>`, `<REVIEW_LOG>`, `<HELD_DIR>`). No other message reached me before act 1 was
  saved. The release message will be quoted in the reconcile.

> You are the cold reviewer for one rule-4 doctrine cold pass in the public repo `atelier`, item
> `atelier:160/1490`.
>
> WHO YOU ARE AND WHERE
> - Worktree (your review worktree; read-only to you except the two files named below):
>   "<WORKTREE>". Use absolute paths and `git -C "<WORKTREE>"`; never `cd` in a way that
>   persists. Paths may contain spaces: double-quote every path in every shell command.
> - The brief: "<WORKTREE>/docs/reviews/2026-11-29-1937-review-partial-topup-budget-cold.md".
>   Read it in full first and follow it exactly (its scope, lenses, A1–A6, re-run obligation,
>   house rules, barred reading, process, finding prefix `PT`). Read `docs/method/REVIEW.md`
>   for the verdict shape. Skip the session-log step of the repo's read order
>   (`docs/sessions/` is barred until act 2).
>
> PROVENANCE (state it in your verdict)
> - You run on Fable, the principal-named review tier, the newest version; tier was checked at
>   selection. State the exact model id you run as.
> - You were spawned by headless orchestrator session 2d02e212-1974-4148-9e24-096dad0aff4a
>   (Opus 5.5), itself started by drain session 0c4e71bc-fe98-49a7-969d-5b0d98d7c08b (Opus
>   5.5). Both are off-tier orchestrators: they hold the context partition, form no finding and
>   write no severity. Neither wrote the brief nor any of the delta. You were not started or
>   instructed by any of the brief's barred sessions: 78ca9153, 08cd3b95, 8a554ca5, or their
>   workers.
> - Lane: this pass runs on the Agent SDK / API-credit lane on the laptop, with the same local
>   tools a laptop pass has. It runs under the principal's drain order of 2026-12-13,
>   verbatim: "If we have a working and safe path to use API and/or batch API, there are any
>   reviews that are suitable without reducing the integrity or quality of reviews. You can do
>   those reviews using Batch and API from now for at least 100 dollars of API credit". Judge
>   in your verdict whether your pass met laptop parity (the item's approval is "API credit if
>   parity"); if anything you needed was unavailable, say so plainly.
>
> THE PARTITION
> - The brief's held sibling was kept out of the tree on purpose. Do not look for it in git
>   history, other checkouts, `<HELD_DIR>`, scratchpads or tmp. The orchestrator releases it
>   to you after your act 1 is committed. Everything else the brief bars until phase 2 stays
>   barred until then.
>
> WHAT YOU MAY WRITE
> - Only the brief file (act 1 below a `---` divider; an updated Status line, never "fold-in
>   owed") and your review log (below). The file's own column width (100 or fewer), absolute
>   ISO 8601 dates from `date -u` in your own prose (verbatim source text may take a
>   `datescan:allow` marker), NZ English. Before finishing act 1, run `/usr/bin/python3
>   "<WORKTREE>/tools/datescan.py"` on the brief (check its `--help` for argv) and fix your
>   own text if it flags anything.
> - No commit, no push, no edit to any other tracked file. Probes use scratch copies under
>   your scratchpad, deleted when you finish.
>
> REVIEW LOG (Mike, 2026-11-16: a review's work must be open and checkable once it is
> complete)
> - Keep a running work log at "<REVIEW_LOG>", the one file outside the brief you may write.
>   Commands, files and evidence only. As you work, append: each step you took (the command
>   run, or the file and line range read) and what it showed; each candidate finding with that
>   evidence and the rule or requirement it breaks; each item you checked and found sound,
>   with that evidence. Enough detail that someone else could repeat the steps. It is the
>   audit trail of the review and what you read first if you are interrupted; the verdict
>   itself goes only in the brief. No secrets or live captures in it. Act 1 entries are
>   written before the sibling is released.
> - Note every refused tool call in the log (the tool, what it was for, what you did
>   instead). A refusal by a hook or settings rule does not stop the pass: rephrase, or mark
>   that check NOT RUN with the reason.
>
> LIVE SYSTEMS
> - Read-only reads of live systems are allowed as the review needs them (Mike, 2026-11-09,
>   verbatim: "reads of live systems is fine as needed, Reviews that need writes should be
>   de-priortised"). A read means nothing on the target changes; if a verb's effect is unsure,
>   treat it as a write. NO live writes of any kind (no push, no GitHub write, no service
>   change); a check that would need one is marked NOT RUN with the reason. Allowlist fields
>   before printing (provider reads can carry credentials); never dump a user, key or
>   certificate object raw; leave no captures in scratch. Never print a secret. No GUI apps;
>   never `open` anything. Use `/usr/bin/python3` where the brief does not say otherwise
>   (macOS has no `timeout`).
>
> LOAD (the principal's instruction: keep this 16 GB laptop from crashing; several passes run
> at once)
> - Check `uptime` before heavy work. Run any test suite under `nice -n 10`, one at a time,
>   single process (no xdist, `-n auto` or parallel runners), foreground, and prefer the
>   targeted tests a finding needs over the whole suite.
>
> PUBLIC REPO
> - atelier is PUBLIC and a push is publication. Refer to orchestrators by session id only.
>   Never write a session NAME, any private repo's name or path, a host, a client, or any
>   estate fact. A child's record is described by class only. This applies to the brief and
>   the log alike.
>
> HOW TO FINISH
> - Act 1: write the verdict per the brief's Process (phase 1), save it, then STOP and end
>   your reply with: verdict, tally, the brief path, and the exact words "ACT 1 SAVED". Do not
>   open the sibling or any barred record until the orchestrator messages you the release.
> - Act 2 (only after the release message): per the brief's phase 2, append `### Reconcile`
>   beneath your verdict, never revising act-1 text. Do NOT fold the sibling into the brief
>   and do NOT delete the held copy: the orchestrator does the fold. End with "ACT 2 SAVED".

The prompt is process only: paths, tools, the barred set, the deliverable's shape and release
timing. It asks no question about the delta and points at no risk.

## Scope line

The delta as it stands at `2234bb86`: `REVIEW.md` lines 441 to 443 (the §19 pointer), 604 to
617 (accepted in part), 619 to 640 (top-up), 987 to 1010 (budget), 1012 to 1071 (the whole
process and what it does not settle); `ECONOMICS.md` 139 to 143, 355 to 358, 389 to 397; the
child template's `ECONOMICS.md` 48 to 50; `skills/review/brief.md` 53 to 54 and 67 to 75. Later
commits I met on these paths and how they bear: `0c67dc0f` and `10b32435` (the skill renames, in
the delta's lines at 436, 1043 and 1067); `ec294f16`, `a19daefb`, `340e573f` (the bar, *One open
pass per subject*, issue and risk classes: `PT8`, `PT9`); `bbcbf273` (an owed review waits for
the drain by default: `PT1`); `29e21532` (newest model of the tier: `PT8`); `f239dc3b` (a
worker's re-run lines, in line 437 to 440); `6b734631`, `7f144324`, `641ec7d2`, `865b430d`,
`27254070`, `b68cf410`, `e65936a3` (no bearing found). Each line I question is attributed in its
finding.

## Method record

Order of work, with the lens or check each step served. Every command ran from `<WORKTREE>`;
the review log carries the same steps as they happened.

1. **Floor and delta (re-run list; V2).** `git merge-base --is-ancestor` for `bc383fb1`,
   `9e0ac28f`, `2f3aed4b` against HEAD: exit 0 each. The three commits read body-free with
   `tools/coldsweep.py --root . --commit <sha> --path ...` exactly as the brief gives them
   (exit 0 each; +62, +3, +100/-8; board-store files left out by the tool). Plain `git show`
   was not used.
2. **Whole-file reading (all lenses).** `docs/method/REVIEW.md` 1 to 1089;
   `skills/review/brief.md` 1 to 187; `skills/review/run.md` 1 to 428; `docs/method/ECONOMICS.md`
   60 to 150, 330 to 400 and 466 to 478; the child template's `ECONOMICS.md` 36 to 56;
   `docs/method/EVIDENCE.md` 489 to 521; `docs/method/RECORD.md` 300 to 372;
   `skills/review/plan.md` 40 to 100; `docs/reviews/README.md` whole;
   `docs/decisions/README.md` 10 to 36; `skills/fleet/brief-prompt.md` line 20;
   `skills/review/orchestrator-prompt.md` steps 4 to 7 and the usage-limit line;
   `tools/pointerscan.py` 1 to 95; `tools/modelguard.py` 1 to 40; the board legend's glyph
   lines in `docs/roadmap/README.md` (26 to 73, by grep).
3. **Sweeps (lens 3; V3, V4).** The brief's `coldsweep` command verbatim for "accepted in
   part|top-up|downgrade|whole process|one reviewer": 62 hits over 874 files. A second for
   "Lessons paid for|degraded|full local re-run|full re-run|topped up": 43 hits over 764 files.
   A third for the writer-and-runner split and "deep, not fast": 10 hits. A grep of the review
   skills, the three READMEs, the templates and the fleet brief prompt for budget, top-up,
   degraded, "in part" and reviewer-count words.
4. **Attribution.** `git blame -s` on `REVIEW.md` 963 to 966, `ECONOMICS.md` 355 to 358 and
   `skills/review/run.md` 284 to 286; `git log -S` for "full local re-run", "Mode 2" and "a
   re-pass whose subject has not changed" (all three first appear in `4bfb4e16`, 2026-11-14,
   two days before the delta's first commit).
5. **Re-run list (V2).** In the re-run ledger below.
6. **Probes for A1 to A6.** Recorded under each in *Load-bearing assumptions* below. A3 and
   A4 are walks through the rule text with constructed cases; A1, A2, A6 are line-by-line
   against the cited text; A5 is the quote test the brief sets.
7. **Real-world behaviour (scope; lens 3).** The count over 50 briefs and the two unrun briefs
   (exposure above). For "has a top-up or a part-accepted record happened since": the sweep
   finds neither term in any unbarred file but `REVIEW.md` and the census. Verdicts in
   `docs/reviews/` are barred in act 1, so **this check is NOT RUN in act 1** for that folder
   and is carried to the reconcile.
8. **Security and privacy (lens 4; V6).** `leakscan` over the four delta files: exit 0, no
   finding. OWASP ASVS 4.0.3 chapter V8 fetched from the project's public repository (a
   read-only network read) and its 8.3 lines read against the delta's three record duties.
   `/security-review` not run: the delta is Markdown, which its exclusions bar, so a clean
   pass would be empty by definition, and this brief was dirty in my tree.

**Left out, and why.** The full test suite (the brief asks for two modules; load average was
16 to 19). `430/010` (c) and (d) as unbuilt work, per the non-goals, except where the text
describes them (`PT11`). `EVIDENCE.md` §19's own soundness (a non-goal; only the pointer was
judged). The grounding cases in private repos: unverifiable from here, weighed as unverified,
not false.

## My own load-bearing assumptions, named first (rule 1)

1. That each of the four paragraphs has one job and one home. It does not hold for accepted in
   part (`PT2`).
2. That a rule keyed on *why* a session did something can be checked from a record. It cannot
   (`PT9`).
3. That a list offered as "what a downgrade is measured against" will be read as complete.
   The text does not say it is not (`PT8`).
4. That the delta agreed with the texts that already stood on the day it landed. Two older
   lines disagree with the top-up paragraph (`PT3`, `PT6`).
5. That reading the earlier verdict first is forced by what a top-up is. The same section
   holds a counter-example (`PT4`).

## The brief's assumptions, A1 to A6

- **A1 (every list line points at a rule that already binds it): damaged.** Macro lines: each
  citation reaches a binding sentence (fresh context, `REVIEW.md` 12 to 13; the tier, rule 4
  lines 251 to 254 and `ECONOMICS.md` 132 to 133; the split, rule 1; both phases, rules 1 and 2;
  scope, lenses and checklist, 328 to 345 and 452 to 456; re-run, 424 to 426; verdict and
  method, steps 3 and 4 and 535 to 547). Three are loosely restated (`PT13`). Micro lines: two
  cite only "the skill's item" and no sentence in `REVIEW.md` or any method document binds them
  (why the work earns a review; the ancestor check, for which `grep -n "is-ancestor"
  docs/method/*.md` returns only the list's own line 1050). The skill's header says it is a
  stamped copy that "may compress the parent, never contradict it", so for those two the list
  is where the requirement entered the doctrine (`PT7`).
- **A2 (the micro list and the skill's § *Writing the brief* match both ways): damaged.** In
  the list, absent from that section of the skill: a prior verdict by pointer; spawn
  provenance for a rule-4 pass (the skill has neither in items 1 to 6). In the skill, absent
  from the list: environment facts read off the machine (item 5, AR7); "anything machine-local";
  the lens-4 scanner cautions. The skill also carries a pass-level rule (one reviewer) inside
  its brief-writing section (`PT9`). Folded into `PT7`.
- **A3 (the orchestrator test follows from rule 4 alone): damaged.** Two orchestrators, rule 4's
  text only. The criterion is "a session the author neither started nor instructed", and the
  author is whoever's judgement produced the work under review (lines 33 to 35). A top-up's
  subject is the original delta. Orchestrator H built the harness the degraded pass ran in;
  orchestrator Q only ran the queue. Neither wrote the delta, so rule 4 alone bars neither.
  The paragraph bars H by treating the harness and the triage as work the top-up judges. That
  is a sound extension and it is new (`PT5`).
- **A4 (accepted in part agrees with the close rule and with *When a finding is fixed before
  use*): holds on the ruled half, with gaps on the deferred half.** A record with MAJOR M1 ruled
  and MAJOR M2 deferred: the ruled half is decided, applied and proven by step 5; the cycle's
  close counts M1 only. Under the later section a deferred finding has no decision, so no
  class, so it cannot be counted either way: the two texts agree by silence. What neither says
  is whether the work is used while M2 waits, and the pointer the paragraph gives M2 is the
  wrong kind (`PT1`).
- **A5 (the budget paragraph and *Match the ceremony to the risk* no longer pull apart): mostly
  holds.** The sentence a session at the cap would quote from `ECONOMICS.md` 364 to 366
  ("optimised last but still optimised ... in proportion to the cost of being wrong") is
  answered at 389 to 397 ("not a dial a low allowance turns afterwards"). One quotable phrase
  survives and the delta copied it: "short in ceremony" (`PT10`).
- **A6 (the §19 pointer reaches the rule it names): confirmed.** `EVIDENCE.md` line 489 is
  §19, "*It cannot work* from reading alone is not accepted while a cheap test exists"; lines
  495 to 498 hold the rule; lines 518 to 520 point back to `REVIEW.md`. The pointer's sentence
  says "cheap, disposable"; §19 says "cheap, safe, disposable". No finding.

## Findings

Each has an id, a severity, a class (issue: the failure is shown happening; risk: it is not),
the evidence, the criterion that decides it, and counsel kept beneath it, labelled.

### PT1 — MODERATE, risk. The deferred half gets a review pointer; it owes a ruling

**Where:** `REVIEW.md` 612 to 615, written by `bc383fb1`: the deferred half "gets its own
pointer (a `⏳` where it is doctrine, per rule 4; a board item otherwise) carrying the deferral,
and a pass on it opens a fresh cycle when he takes it up".

**Evidence.** (a) The board legend, `docs/roadmap/README.md` 51 to 64: "`⏳` means one thing",
a review queued for a non-author to take, and an item is "led by 🎯 when what is owed is the
principal's ruling". The deferred half is questions the principal has not ruled: a ruling is
owed, not a review. (b) `skills/review/plan.md` 60 to 65: an item whose `⏳` names a delta is
an **owed review**; one that names no delta is "a wait on something other than a review".
(c) `REVIEW.md` 977 to 980 (`bbcbf273`, later than the delta): an owed pass "is in the queue
for the drain ... from the moment its pointer lands, with no approval asked". So a deferred
half written as rule 4's `⏳` is briefed and run at the next drain, on a question he chose to
set aside, where the paragraph says it waits until "he takes it up". Written without a delta
it is a `⏳` that queues nothing, the miscount `pointerscan`'s queue-state check exists for.
(d) Rule 4's pointer is "refs only, no evaluative account" (lines 224 to 227); a pointer
"carrying the deferral" carries which questions were deferred, which is the verdict's content.

**Criterion:** V5 (agrees with the sibling texts it must reconcile with). No live instance:
the sweep finds no part-accepted record in the unbarred tree.

**Counsel (reviewer's, not a ruling):** give the deferred half a 🎯 item naming the record
and his words on the deferral; keep `⏳` for the case where he orders a fresh pass on it.

### PT2 — MODERATE, risk. Accepted in part is a decision-record state, swept nowhere

**Where:** `REVIEW.md` 604 to 617 (`bc383fb1`).

**Evidence.** The heading says "a **verdict** accepted in part"; the body says "a record's
questions", "the record's status line" and "its `review:` line". Review files carry `Board:`
and `Status:` lines (`docs/reviews/README.md` 29 to 31); the `review:` line is a decision
record's field (`REVIEW.md` 904 to 906). The intent record's title, as the brief prints it,
reads "the cycle of an ADR accepted in part". So the paragraph governs decision records from
inside the review doctrine, and:

- the status list for a decision record is closed in three places and none has this state:
  `RECORD.md` 308 to 328 (draft, accepted, then addendum, revoked, superseded),
  `docs/decisions/README.md` line 17, the child template's decisions README line 16 and
  `template.md` line 3;
- `RECORD.md` 314 to 317 freezes an ADR on acceptance; the paragraph does not say what is
  frozen in one accepted in part, or how the deferred half is later added to it;
- `RECORD.md` 329 to 359, *An approval is not the whole ruling*, is the neighbouring rule
  (an approval with reservations; earned on 2026-08-15, the date this paragraph gives its own
  grounding) and neither text points at the other;
- the two record-shape duties (the status wording; the `review:` line pointing at the
  deferred pointer) cite no case. The label "the repo's reading, not a ruling" is honest about
  that; the grounding (a private sibling's pass, RC10) is outside this repo and I weigh it as
  unverified.

On lens 1's question: it is a decision-record question first. The review cycle only needs one
sentence (the close test counts the ruled half).

**Criterion:** V3 (a changed rule swept to every mirror), V4 (one home), V5.

**Counsel:** move the record-shape half to `RECORD.md` beside the ADR lifecycle, add the state
to the three status lists or say it is an addendum to an accepted record, and leave `REVIEW.md`
the one sentence on the close test with a pointer.

### PT3 — MODERATE, issue. The degraded-pass heading states the exception as the rule

**Where:** `REVIEW.md` 619 to 621 (`bc383fb1`): "**A degraded pass is topped up, never
silently accepted**". Body, 625 to 626: "Where the principal chooses to close the gap without
a full re-run, the repair is a top-up".

**Evidence.** `skills/review/run.md` 284 to 286: "a degraded pass gets a full local re-run,
put to the principal". `git blame`: `4bfb4e16`, 2026-11-14, so it stood when the paragraph
landed. The body is compatible with it (the top-up is his exception); the heading is not, and
`REVIEW.md` never states what happens when he has not chosen. The failure shown happening:
the rule is restated from its heading as the default, in the census row `REV38` ("A degraded
pass is topped up, not silently accepted", written by the author side on the day the paragraph
landed), again in the 2026-11-23 census at lines 114 to 115 and 326 ("a degraded pass is topped
up (`REV38`)"), while row `RDR24` of that same census records the run skill's opposite line.
Two rows of one measurement carry the two defaults.

**Why it matters here.** A top-up is the cheaper of the two repairs, and it is the one that
reads the verdict it checks (`PT4`). Read as the default, it is the thinner review chosen
without his word, which is what the budget paragraph in the same delta forbids.

**Criterion:** V5; V1 (the heading claims more than the body grounds).

**Counsel:** head the paragraph with the default (a full re-run, put to him), then the top-up
as what he may choose instead; one home for the default, the other pointing at it.

### PT4 — MODERATE, risk. The top-up reads the earlier verdict first; an order of work avoids it

**Where:** `REVIEW.md` 627 to 630 (`bc383fb1`): the top-up "**must read the earlier verdict
first** ... so rule 2's bar cannot hold".

**Evidence.** The same section, 573 to 577, meets the same collision for an application review
and keeps the bar by ordering: "review the edited doctrine at HEAD and commit findings *first*,
open the verdict-file hunks after; the residual exposure is named, not denied". A top-up can
run the same way. What it needs before it starts is the list of checks the degraded pass could
not make, which comes from the brief and from a NOT RUN list, not from the findings. It can run
those checks cold, write down what they show, and only then open the earlier verdict to say of
each finding whether the evidence confirms, changes or refutes it. As written, the reviewer
reads the findings before it has any evidence of its own, on exactly the checks where the first
pass had none. The paragraph names the anchoring as a residual risk to disclose; it does not
reduce it. Not stated either: who calls a pass degraded, and whether its findings may be ruled
on and applied before the top-up lands ("its findings stand").

**Criterion:** rule 2 (lines 119 to 122); lens 1. No top-up is visible in the unbarred tree, so
this is a risk.

**Counsel:** two phases, as the application review has: the missing checks cold, committed;
then the earlier verdict, for the confirm, change or refute table and the sufficiency answer.

### PT5 — minor, risk. The orchestrator test extends rule 4's criterion; it says it applies it

**Where:** `REVIEW.md` 635 to 640 (`bc383fb1`): "so the criterion bars it".

**Evidence:** the A3 walk above. Rule 4's criterion tests the author of the work under review,
and a harness or a triage note is not the delta. The paragraph's reasoning (the top-up's last
question judges the harness-builder's and the triager's work, so they are interested parties)
is sound, and it is a new bar. The paragraph's label covers it as the repo's reading; the
sentence itself claims derivation.

**Criterion:** V1. **Counsel:** say "by the same reasoning as rule 4's criterion", and put the
bar to the principal with the rest of the paragraph.

### PT6 — minor, risk. The fleet brief prompt would take a top-up or a re-run off the queue

**Where:** `skills/fleet/brief-prompt.md` line 20, skip rule (b): write no brief when "it is a
re-pass whose subject has not changed since the last verdict", and edit the item so it "stops
counting as owed". From `4bfb4e16`, 2026-11-14; untouched by the delta.

**Evidence:** a top-up, and the full re-run of a degraded pass, are each a re-pass of an
unchanged subject after a verdict. Rule (d) on the same line carries "never for a pass the
principal ordered"; rule (b) carries no such words. A fleet brief-writer following its prompt
de-queues the repair the paragraph creates.

**Criterion:** V3. **Counsel:** give (b) the same carve-out, or name the degraded case.

### PT7 — MODERATE, issue. The micro list does add a requirement, and that line is not being met

**Where:** `REVIEW.md` 1014 to 1015 and 1053 to 1054 (`2f3aed4b`): "This list adds no
requirement of its own. Each line points at the rule that already makes it binding"; "**Why
the work earns a review**, naming its worst failure mode (the skill's item 2)".

**Evidence.** (a) A1: the line's only citation is the skill, a stamped copy. *The lifecycle*
step 1 (lines 492 to 502) asks a brief for what the work is, the four lenses and the
assumptions to attack; it does not ask for why the work earns a review. The bar (lines 673 to
689) puts `Worst failure:` in the **intent record**, which a rule-4 reviewer may not read
before its findings. (b) The line pulls against rule 1 (a seeded question's "topic and tone
suggest where the risk lives") and rule 4's bar on "a pointer to where the risk lives": naming
the worst failure mode in the brief is that pointer, written by the brief-writer. (c) Shown
happening: of the 50 briefs dated 2026-11-20 or later, 11 carry a `## Why it earns a review`
section (all written 2026-11-29); of the other 39, 17 match no loose wording for it either, and
the two of those I checked by keyword, both unrun (`2026-12-11-0725` and `2026-12-13-0104`),
state no reason the work earns a review. By the list's own words ("a review owes every line
that applies"; dropping one "is the downgrade") most briefs written since the list landed are
downgraded, or the line does not bind. The other nine micro lines are met in all 50. (d) A2:
the list and the skill's section do not match both ways (above).

**Criterion:** V1, V4, V5; `CLAUDE.md`, *Ground everything*.

**Counsel:** this is for the principal because either answer changes what binds: drop the
line from the brief (the bar's answers live in the intent record, and a cold brief is better
without them), or ground it in step 1 and say how it squares with rule 1. Then say plainly
which micro lines the list is the canonical home of (the ancestor check is one).

### PT8 — MODERATE, risk. As the measure of a downgrade, the list is incomplete and already behind

**Where:** `REVIEW.md` 1012 to 1041 (`2f3aed4b`): "what a downgrade is measured against".

**Evidence.** The budget paragraph protects "the review's shape, depth and brief" (line 1001).
The list measures parts, and these are not on it:

- **Depth.** *The lifecycle* step 2, "reviews deep, not fast" (line 503), and the brief habit
  that a finding needs a probe behind it. A pass can tick every macro line and be shallow; a
  lower effort setting or a per-pass spend cap is the cheapest thinning there is, and it leaves
  a record that looks whole. The list cites steps 1, 3 and 4, never 2.
- **The close.** Step 5 (a fix verified before a finding closes), the application pass and the
  re-check of fixes (lines 560 to 586, 833 to 847).
- **Rules that landed after the list and were not added to it:** the newest model of the tier
  (`29e21532`, lines 255 to 265; the tier line at 1024 still says only "the tier the principal
  names"); each finding named an issue or a risk (`ec294f16`, `340e573f`).
- **The orchestrator's two conditions and the provenance record** (lines 280 to 296).

Each still binds by its own rule. The risk is the reading the heading invites: the list is the
measure, so what is off it is not a downgrade. It is a second home for the set of review duties
(V4), kept in step by hand, with no test or stamp on it (the brief notes none; my grep of
`tools/test_*.py` and `instruments/test_*.py` for the paragraph titles returns nothing), and it
was behind within three weeks.

**Criterion:** V4, V5; lens 1 (the brief's own question on whether a list invites this).

**Counsel:** one sentence that the measure is everything this file requires of a review and
the list is an index to it, not its bound; add a depth line citing step 2.

### PT9 — MODERATE, issue. The shared-reviewer example cannot be checked; this pass is an instance

**Where:** `REVIEW.md` 1004 to 1006 and 1066 to 1071; `skills/review/brief.md` 68 to 70
(`2f3aed4b`): "one reviewer shared across several passes, is a downgrade and not an option to
offer".

**Evidence.** (a) The rule turns on motive: "Shared to save budget, a reviewer is a
downgrade". Motive is in no record. The live instance: this brief's header says the pass
"carries the folded pass `160/1630` ... now reviewed here". Two queued passes, one reviewer.
The brief does not say why they were joined, and from the unbarred record I cannot tell whether
this is the named downgrade or good practice. (b) Later doctrine joins passes as a rule:
*One open pass per subject* (lines 744 to 750, `ec294f16`) widens an open pointer rather than
opening a second, and the never-list sends changes to "the subject's open pass" (lines 700 to
701). That is one reviewer across several landings, by rule, for reasons that include the
count of passes. (c) "Pass" is an elastic unit: this one covers three paragraphs from three
intent records, a one-sentence pointer from a fourth, and a second slice by another author.
One reviewer per pass bounds nothing while the queuer chooses what a pass spans. (d) The
skill's sentence drops the paragraph's condition to one adjective ("a cheaper shape") and adds
"not an option to offer", which the parent does not say; the parent has the principal choosing
a cheaper repair at line 625, and someone must put that choice to him. A stamped copy may
compress its parent, not add to it (the skill's own header). (e) The asserted proof holds:
`skills/review/orchestrator-prompt.md` step 4, "Spawn ONE reviewer", and `run.md` 171 to 173.
It is a prompt's instruction, not code.

**The question the text leaves for this pass** (whether one reviewer per pass binds with
budget out of the picture): the gap is stated honestly. No rule at HEAD binds it, and the rules
that have landed since point the other way for same-subject work. What the existing rules do
protect is narrower and firmer: a reviewer's context is fresh for each pass (so one reviewer
carrying findings from pass A into pass B is already barred where B's prior verdicts are A's,
rule 2), and a brief pins its delta (line 749). The principal's ruling is still owed.

**Criterion:** V5; V1 (the skill); the brief's lens 2.

**Counsel, for his ruling:** bind what can be seen in a record. Passes are joined only before
a brief is written, the item says why, and budget is never the reason given; once briefed, a
pass is not merged or split to fit an allowance; one reviewer never runs two briefs in one
context. Then the skill's line can say that.

### PT10 — minor, risk. "Short in ceremony" was copied in beside the clause it undercuts

**Where:** `ECONOMICS.md` 355 to 358 (`2f3aed4b`): "a review stays *scoped and short*, short
in ceremony and never in scope ... which never thins an owed review". The phrase is older in
`REVIEW.md` 963 to 964 (`d5530454`).

**Evidence:** elsewhere "ceremony" is the whole process: "The lifecycle above is the *full*
ceremony" (`REVIEW.md` 644); "Once the work earns the full ceremony, the whole process runs"
(`ECONOMICS.md` 392 to 393, same commit). A session at the cap can quote "short in ceremony"
for a lighter process. This is the residue of A5.

**Criterion:** V5. **Counsel:** say what is short (the subject handed over, the wait), not the
ceremony.

### PT11 — minor, risk. The paused pass's record is called owed; the drain already has one

**Where:** `REVIEW.md` 988 to 989 and 1008 to 1010 (`bc383fb1`, reworded by `2f3aed4b`): "the
guards in code and the resume record are not built"; how a paused pass is recorded and picked
up "remain owed".

**Evidence.** `skills/review/run.md` Mode 2 (lines 295 to 346) and the orchestrator prompt's
usage-limit line: a pass that hits the limit stops, keeps its claim, worktree and review log,
reports `BUDGET EXHAUSTED` with the act it reached, and is resumed by `ccfleet resume` with
`resume-prompt.md` on the principal's word. `git log -S"Mode 2"`: first in `4bfb4e16`,
2026-11-14. So for a pass run by a drain the record and the pick-up exist and predate the
paragraph, and `REVIEW.md` does not point at them. For a pass run by hand nothing exists, and
there the text is right. "The guards in code ... are not built" holds for thinning (nothing
reads a thin brief; `modelguard` and the `models=` check guard the tier only). Also not said
anywhere: what a reviewer does as a per-pass spend cap nears (the provenance above).

**Criterion:** lens 3 (what already exists that the work ignored); V1 the other way round.

**Counsel:** point the paragraph at the run skill for drained passes and keep "owed" for the
rest.

### PT12 — minor, risk. A second practice-not-rule sits beside one reviewer per pass, unnamed

**Where:** `REVIEW.md` 1066 to 1071 (`2f3aed4b`).

**Evidence:** this brief says "whoever writes a brief does not run it", and `run.md` 92 to 95
has the queue refuse a brief to its writer and to whoever started the writer. My sweep finds
no sentence in `docs/method/` that says so; rule 4 (lines 248 to 251) has the brief "written
by the non-author who takes the item", which reads as one session doing both. One session
writing and running is cheaper, so under the budget rule it has the same standing as a shared
reviewer: a downgrade if done to save, unsettled otherwise.

**Criterion:** lens 3. **Counsel:** name it in the gap paragraph and put it to him with `PT9`.

### PT13 — minor, risk. Three macro lines restate their rules loosely

**Where:** `REVIEW.md` 1024 to 1026, 1033 to 1035, 1039 to 1041 (`2f3aed4b`).

**Evidence.** (a) "On the tier the principal names" is unconditional; the cited rule 4 sets it
for cold review passes of self-authored doctrine, and *Why review* (lines 16 to 21) calls
capability "the multiplier on top, not the precondition" for routine work. The line above it
writes its condition out ("For self-authored doctrine"); this one does not. (b) "all four
lenses, and the standing checklist V1 to V7, each run, or discharged in one line with
grounds": the cited text lets a checklist line and lens 4 be discharged; "A real review runs
all four" (line 345). Read as covering lenses 1 to 3, the list permits less than its source.
(c) "its findings decided by the hand rule 3 names": rule 3 names a hand only for self-authored
doctrine; step 4 gives ordinary code to the builder or owner.

**Criterion:** V5 (a list that adds nothing must not subtract either).

### PT14 — note, risk. Two record duties write into a public repo with no word on what they carry

**Evidence:** the part-accepted record holds "his words on the deferral" (line 610); a paused
pass "records the pause" (line 1007) with no home named. Read against OWASP ASVS 4.0.3 V8.3.4
(know what sensitive data is handled and have a policy for it) and 8.3.5 (keep an audit trail
without logging the sensitive data itself): a reason for deferring, or the state of an
allowance, can be private, and atelier is public. The existing controls cover it in general
(the closed personal-data list, the commit hook's scans, quoting him verbatim only where the
words are fit to publish), and the delta adds no collection of its own. A top-up reading a
verdict whose folded sibling came from a private child is covered by the same class-only rule.
One line in each paragraph would close it. No finding above note.

## Per-lens answers

1. **Approach and assumptions.** Accepted in part is a decision-record question with a
   one-sentence consequence for the review cycle; it is homed the wrong way round (`PT2`) and
   its deferred half is queued as the wrong thing (`PT1`). A top-up is a fair repair only as the
   principal's exception to a full re-run, which is what the body says and the heading does not
   (`PT3`); it need not read the verdict first (`PT4`). A list of pointers is a good way to show
   what the whole process is and a poor way to *measure* a downgrade, because it reads as
   complete and is not (`PT8`), and because the thinning that matters most, depth, has no line.
2. **Correctness and quality.** Macro citations reach binding text, three loosely (`PT13`). Two
   micro lines rest on the skill alone and one is unmet in practice (`PT7`). "The repo's
   reading" labels: consistent with the tree for both paragraphs (neither quotes him); whether
   either understates his words is a phase-2 check against the intent records. The budget
   paragraph's claim about `ECONOMICS.md` is true (lines 129 to 138 hold the tier rule and
   "delay the work, or pay"), and it does not restate it. The skill's flat line: `PT9`.
3. **Completeness and harvest.** Mirrors swept: `ECONOMICS.md` (three places, consistent),
   the child template's `ECONOMICS.md` (consistent), the brief skill (`PT9`), the run skill
   (`PT3`, `PT11`), the plan skill (consistent: "quality is never traded for price or for a
   lapse"), the fleet brief prompt (`PT6`), `RECORD.md` and the decision READMEs (`PT2`), the
   board legend (`PT1`). The child template's reviews README, `docs/reviews/README.md` and
   `withdrawn/README.md` carry none of the delta's rules; each is a map or a thin floor that
   points up, so no finding. No test pins the paragraphs; I weigh that as part of `PT8`, not
   as a defect of its own. The one-reviewer gap is honest and incomplete (`PT9`, `PT12`).
4. **Security and privacy.** Design altitude only; the delta is prose. `PT14`. `leakscan`
   clean on the four files. `/security-review` discharged: Markdown is outside its reach, so a
   clean pass would be empty, and my tree was dirty with this brief.

## V1 to V7

- **V1, no claim stronger than its evidence:** `PT3` (heading), `PT5`, `PT7` ("adds no
  requirement"), `PT11`.
- **V2, re-run every recorded proof:** done; ledger below. "Spawns one reviewer per pass":
  re-driven, holds at prompt level (`PT9` e). "Not built": holds for the guard, partly for the
  resume record (`PT11`).
- **V3, swept to every mirror:** `PT2`, `PT6`; `PT8` (later rules not swept into the list).
- **V4, one fact, one home:** `PT2`, `PT3`, `PT8`.
- **V5, no internal contradiction; cross-references by the rule reached:** `PT1`, `PT3`,
  `PT9`, `PT10`, `PT13`. Cross-references checked for the rule reached: `EVIDENCE.md` §19
  (reached); `ECONOMICS.md` § *Know the marginal cost of the running model* (reached, lines
  129 to 138); `REVIEW.md` § *When to review — inline or batched*, the paragraph by its bold
  title, from `ECONOMICS.md` twice, the template and the skill (reached, title matches word for
  word in all four); *The lifecycle* steps 3 and 4 and the 2026-11-15 ruling (reached); rule 2,
  *the reviewer's start-up reading* (reached, lines 152 to 160); SK9 and DK8 (reached in the
  skill, lines 85 to 94).
- **V6, security and privacy:** lens 4 above.
- **V7, spawn provenance:** stated in the brief and repeated above, with the spawn prompt.

## Per-commit ledger

| Commit | Read body-free | Findings |
|---|---|---|
| `bc383fb1` | yes, `coldsweep --commit` | `PT1`, `PT2`, `PT3`, `PT4`, `PT5`, `PT11`, `PT14` |
| `9e0ac28f` | yes, `coldsweep --commit` | none (A6 confirmed) |
| `2f3aed4b` | yes, `coldsweep --commit` | `PT7`, `PT8`, `PT9`, `PT10`, `PT12`, `PT13` |
| `4bfb4e16` (older, not the delta) | no; two lines by blame | `PT6`; other side of `PT3` |

## Re-run ledger

| Line | Brief's reading at `78bf586e` | Mine at `2234bb86`, 2026-12-13 |
|---|---|---|
| three `merge-base --is-ancestor` | exit 0 each | exit 0 each |
| `pathscan` on the four files | clean, 20 references | exit 0, clean, 21 references |
| `linkscan` on the four files | clean, 2 links | exit 0, clean, 3 links |
| `unittest test_templates` | 58 tests, OK | 58 tests, OK, exit 0 |
| `unittest test_subject_skills` | 45 tests, OK | 47 tests, OK, exit 0 |
| "spawns one reviewer per pass" | asserted | holds (prompt step 4; `run.md` 171 to 173) |
| "guards and resume record not built" | asserted | guard: holds; resume record: `PT11` |

The count differences are later commits on the same files, not a break. All four commands ran
niced, one at a time; load average 16 to 19 throughout.

## Follow-up checklist

- [ ] `PT1`: the deferred half's pointer, 🎯 or `⏳` — the principal's ruling.
- [ ] `PT2`: where accepted in part lives, and the three status lists.
- [ ] `PT3`: the default for a degraded pass, one home; the heading. Issue: before next use.
- [ ] `PT4`: the top-up's order of work.
- [ ] `PT5`, `PT6`: the orchestrator sentence; the fleet prompt's skip rule (b).
- [ ] `PT7`: the why-it-earns line, kept or dropped; which micro lines the list is home to.
      Issue: before next use.
- [ ] `PT8`: the list as index, not bound; a depth line; the two later rules.
- [ ] `PT9`, `PT12`: his ruling on one reviewer per pass and on writer and runner; the skill's
      line. Issue: before next use.
- [ ] `PT10`, `PT11`, `PT13`, `PT14`: wording.
- [ ] Reconcile (act 2): the labels against the intent records; whether a top-up or a
      part-accepted record has happened in `docs/reviews/`; why `160/1630` was joined to this
      pass; the commit bodies; the sibling's nine questions and three facts.

**Overall, act 1: PASS-WITH-FINDINGS — 0 MAJOR, 7 MODERATE, 6 minor, 1 note.**
