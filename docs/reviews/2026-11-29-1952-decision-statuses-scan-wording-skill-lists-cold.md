# Cold review — decision-record statuses and review lines, `/atelier:scan`'s wording, and the shipped-skill lists (`160/1770`)

**Status: BRIEF ONLY — the review has NOT run.**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1770-rule-4-cold-pass-queued-decision-statuses-scan-wording-skill-lists.md`

**Pass type:** doctrine cold pass, per `docs/method/REVIEW.md` rule 4. Four decision records moved
from `draft` to `accepted`, which changes what binds: the decisions README says a draft binds
nothing and acceptance "is the principal's call". The command and skill text tells every adopter
what a command runs (rule 3's definition covers both).
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the pass.
A session that cannot run on it stops (rule 4).
**When:** the item records his pick of 2026-11-23, an answer to options a session wrote, not a
ruling, verbatim *"Next drain (Recommended)"*. This is that drain.
**Size of this pass:** small to medium. Three content commits: 76 lines added across eight decision
records and the decisions README; 10 lines in the scan command and the root README; 12 lines in
the onramp skill and the two plugin manifests.

## Spawn provenance

- **Author of the work under review** (from the item's text and the commits' subjects; no delta
  commit's message body was read): queue-run session `608d8123` (Opus 5.5, principal-opened,
  2026-11-23 UTC) and the Sonnet worker it dispatched, which wrote the change; the run read it
  before landing and queued this pass. It may neither brief nor take it.
- **Who wrote this brief:** an Opus 5.5 (`claude-opus-5-5`) subagent worker of headless
  brief-writer session `8a554ca5`, started 2026-11-29 under the principal's review drain. Neither
  the worker nor `8a554ca5` wrote any of the delta. **Off-tier for review, disclosed: the worker
  forms no finding and writes no severity**, ran no review, used no Fable model, and stops after
  writing.
- **Barred from running or orchestrating this pass:** `608d8123` and its worker, and everything
  either started or instructed; `8a554ca5` and its workers, this brief's writer among them
  (whoever writes a brief does not run it). Session `9c5fa72c`, which wrote the item's round 2
  (outside this delta, below), is barred too where round 2 is read as bearing on this delta.
- **Contact, disclosed (rule 4):** the worker's only instructions came from `8a554ca5`: the item
  numbers, the brief-writing method, the header shape, the landing steps and one later message
  correcting the provenance wording. They carried no framing of the delta. The worker had no
  contact with any author session.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes rule
  4's criterion. An off-tier orchestrator may hold the context partition and commit the records only
  if it forms no finding, writes no severity, and is disclosed in the claim, the pointer and the
  verdict, with its spawn prompt, barred-set choice and release message in the verdict's provenance.
- ⚠️ **Brief-writer's exposure, disclosed:** its launch prompt; item `160/1770` whole (**it carries
  the author's "what to test hardest" list**); the intent record `115/540` whole (**it carries the
  author's account of each fix, round 2's account, and a `review: not warranted` line for round
  2**); `REVIEW.md` whole; `skills/review/brief.md` whole; the brief parts of two earlier briefs
  for house form; the three delta commits body-free through `coldsweep` (the decision-records diff
  **quotes prior verdicts' outcomes and finding counts in its review lines**; see *Deferred
  reading*); `docs/decisions/README.md` lines 10-30 and 46-50; `skills/repo/scan.md` lines 3-9; the
  plugin manifest's description; commit subjects through `git log`. It did not open any linked
  verdict, any delta commit's body or any session log. Its harness also loaded user-level and repo
  instruction files, which hold private context this brief does not carry. Everything evaluative it
  formed is in the held sibling.

## The acceptance test

- **`docs/decisions/README.md`** at the delta's parent and at HEAD: what each status means, who may
  set it ("acceptance is the principal's call and freezes the substance"), and that everything after
  acceptance is appended, never edited.
- **The principal's own words in each record and its review** — the item asks that each `accepted`
  be tested against them, and that an answer to options a session wrote is not a ruling
  (`COMMUNICATION.md`). The records quote him in their *Context* and review lines; the linked
  verdicts' *Decisions* sections are prior verdicts (barred until phase 2; *Deferred reading*).
- **That no record now binds more than it did**, and that each review line's new claim is true.
- **That the scan wording names exactly what the command runs**: `skills/repo/scan.md` against
  `tools/floor.py`'s registry (`--list`).
- **That the skill lists name every shipped skill**, against the tree as it stood at the delta and
  as it stands at HEAD.

## What the work is

Three content commits on `main`, UTC, 2026-11-23:

- **`656101be`** (18:33) — `decisions: statuses and review lines match what the records already
  show`. Four records `draft` → `accepted`, each with a dated addendum
  (`2026-07-18-0820-review-the-design-not-only-the-build.md`,
  `2026-07-19-0100-review-trigger-is-commitment-not-artefact.md`,
  `2026-07-21-0744-review-line-artefact.md`,
  `2026-07-23-0001-billing-state-of-the-marginal-token.md`); two `proposed` → `draft`
  (`2026-11-09-1334-check-declaration-standard.md`, `2026-11-09-board-states-design.md`) and their
  README index lines; four `Review:` lines `queued` → `ran` (the 07-21, 07-23, 08-05 and 08-15
  records).
- **`4922b436`** (18:35) — `scan: /atelier:scan says it runs four of the floor's scanners, not the
  floor`. `README.md`, `commands/scan.md` (now `skills/repo/scan.md`). <!-- pathscan:allow: the path as it stood at the delta's commit; moved since -->
- **`7a8a2305`** (18:35) — `plugin: companion list and manifest descriptions name every shipped
  skill`. `.claude-plugin/marketplace.json`, `.claude-plugin/plugin.json`,
  `skills/session-onramp/SKILL.md` (now `skills/session/onramp.md`). <!-- pathscan:allow: the path as it stood at the delta's commit; moved since -->

First confirm the tree holds the delta, then read each commit body-free:

```
git merge-base --is-ancestor 7a8a2305 HEAD; echo "exit=$?"
python3 tools/coldsweep.py --root . --commit 656101be --path docs/decisions
python3 tools/coldsweep.py --root . --commit 4922b436 --path README.md --path commands
python3 tools/coldsweep.py --root . --commit 7a8a2305 --path .claude-plugin --path skills
```

Plain `git show` is barred: in its default format it prints the message body (the author's account)
before the diff, and reading is atomic (rule 1).

**Commits since, on these paths.** `git log --oneline 7a8a2305..HEAD -- docs/decisions README.md
skills/repo/scan.md skills/session/onramp.md .claude-plugin` listed six at `78bf586e`: the
subject-action overhaul (`0c67dc0f`, `10b32435`) that moved `commands/scan.md` and the onramp skill <!-- pathscan:allow: the path as it stood at the delta's commit; moved since -->
and rewrote the manifests' descriptions (its own pass `160/1790`), `dae1786d` (`160/1780`),
`3620c908`, `4a9318b7` and `c2c772f2` (the item's round 2, carrying `review: not warranted`). So
the lists this delta wrote have since been rewritten: judge both whether the delta was right at its
own commit and whether its claims hold at your HEAD, attribute each line you question to the commit
that wrote it (`git blame`, `git log -L`), and say in your scope line which later commits you met.
Pin your HEAD in the verdict.

## Why it earns a review

- **A record binds that the principal never accepted.** The decisions README reserves acceptance to
  him; four records were moved to `accepted` by a session on evidence of adoption, with addenda
  saying "the status is corrected to match practice, not dated to a ruling". If the evidence is a
  pick from options, a session's application, or a review's counsel, the house now treats as frozen
  and binding a substance he never ruled on, and the README's "freezes the substance" stops later
  sessions from changing it.
- **A review line that says `ran` when the cycle is not closed**, so a reader stops looking for an
  owed pass or an open decision.
- **A command that runs less than it says**, so an adopter reads a clean `/atelier:scan` as
  publish-safe.

## Scope and non-goals

The widest the work admits: the intent, the status rule and its reading, each record's own evidence,
the scan command and what it runs, the lists against the tree, and real-world behaviour (the scan
command exercised read-only; `reviewscan` on the records). Anything not named a non-goal is in
scope; a non-goal that fences off the risk is a finding.

**Non-goals:** the item's items 1, 2 and 6 and round 2 (`c2c772f2`, which carries its own `review:
not warranted` line), except where round 2 changes, undoes or contradicts a line this delta wrote;
the substance of each decision record (what it decided), which earlier passes reviewed: this pass
judges its status, its review line and its addendum, not its decision; the subject-action overhaul
(`160/1790`), likewise.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, first. Is "in force in
   practice" evidence of "accepted", when the README makes acceptance a call only he makes? Is a
   status correction with an addendum the right instrument, or should the ask have gone to him? Is a
   draft whose rules are built and followed a defect in the record or in the README's state model?
2. **Correctness & quality.** Each addendum's evidence against the record, the tree and (at phase
   2) the linked verdict; each review line's `ran` and its counts against the verdict it links (at
   phase 2); each "his words" claim labelled as a ruling or an answer correctly. The two `proposed`
   → `draft` moves: does `draft` say what `proposed` said?
3. **Completeness / harvest.** Other records with the same drift that the sweep missed (the census
   said 4 of 5 drafts and 3 of 8 review lines); the decisions README index lines for the four
   accepted records; every surface that lists the shipped skills or describes `/atelier:scan` (V3):
   both manifests, the root README, `skills/*/SKILL.md` routers, the onramp's companion list, the
   child templates. One home for the skill list (V4).
4. **Security & privacy**, mandatory. Design altitude: `/atelier:scan` is the command an adopter
   runs before publishing; overstating it is a privacy failure of design (a clean run read as
   "safe to publish" when `publishscan` and `pdlistscan` did not run). Check the wording against
   what an adopter needs to know before a publication, against an open catalogue (OWASP ASVS V14
   configuration, or the domain's equivalent). The decision-record diffs quote prior verdicts' file
   names and counts: confirm no private content entered a public record. `/security-review` has
   nothing to read: the delta is Markdown and JSON prose, which its own exclusions bar or which
   carries no code path, so a clean pass is definitionally empty; discharge it in one line with that
   ground, and never run it while this brief or its sibling is dirty in your tree.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Load-bearing assumptions to attack

Each is a claim to damage with a probe or confirm by re-driving, never by reasoning alone.

- **A1.** Each of the four records carries, in its own text, the principal's acceptance in his words
  (not a pick from a session's options, not a session's application). Probe: quote the sentence
  each addendum rests on and classify it.
- **A2.** No record binds more after the change than before. Probe: for each, list what a session
  may no longer do once it is `accepted` (edit the substance, rely on it as settled) and whether any
  later commit edited the substance of an accepted record.
- **A3.** `/atelier:scan` runs exactly the four scanners its text names, in the order it gives, and
  the floor has the number of checks the item states. Probe: `python3 tools/floor.py --list` and
  the scan skill's commands, side by side.
- **A4.** The companion list and both manifest descriptions named every shipped skill and command at
  `7a8a2305`, and the current lists do at HEAD. Probe: `git ls-tree` at each commit against each
  list.
- **A5.** The review lines' `ran` claims are true: each linked verdict exists and its cycle is in the
  state the line says. Probe the file's existence now; check its state at phase 2 (verifying a prior
  review's decisions is reconcile-step work, rule 2).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once at HEAD `78bf586e`, 2026-11-29 UTC, from
the worktree root, niced and single-process. Read exit codes explicitly; check `uptime` first.

```
for c in 656101be 4922b436 7a8a2305; do git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
nice -n 10 python3 tools/reviewscan.py docs/decisions; echo "exit=$?"
nice -n 10 python3 tools/pathscan.py docs/decisions README.md skills/repo/scan.md \
  skills/session/onramp.md; echo "exit=$?"
nice -n 10 python3 tools/linkscan.py docs/decisions README.md skills/repo/scan.md \
  skills/session/onramp.md; echo "exit=$?"
nice -n 10 python3 tools/floor.py --list
python3 -c "import json; [print(p, '->', (json.load(open(p)).get('plugins') or \
  [json.load(open(p))])[0]['description'][:90]) for p in ('.claude-plugin/plugin.json', \
  '.claude-plugin/marketplace.json')]"
cd tools && nice -n 10 python3 -m unittest test_subject_skills; cd ..
```

Observed at `78bf586e`: every ancestor check exit 0; `reviewscan` clean, 8 post-2026-07-21
decision records carry a review line, 8 files opened, exit 0; `pathscan` clean; `linkscan` clean,
25 Markdown files, 29 internal links; `floor.py --list` exit 0, **20 checks** listed; the manifest
line printed both descriptions ("six subjects holding sixteen actions", exit 0);
`test_subject_skills` ran 45 tests, OK. Load averages were 128/195/181 on 12 cores.

**Live behaviour, read-only.** Run the scan command's four lines by hand as `skills/repo/scan.md`
gives them, with `${CLAUDE_PLUGIN_ROOT}` set to your worktree, over your worktree; record exit codes
and counts only (never `leakscan`'s finding text: it may load a machine-local term list). The
brief-writer ran the four once at `78bf586e`, output discarded: `secretscan`, `leakscan`,
`licenscan` and `linkscan` each exit 0.

## House rules for the pass

- **Live systems:** read-only. No push, no write to GitHub, no network service changed. A check that
  needs a write is marked NOT RUN, with why.
- Never print a secret or any personal data. This repo is PUBLIC: quote no private repo name, host,
  path or client.
- Name your own review worktree in the verdict; it is read-only to you except for THIS file. Other
  sessions may be live: touch nothing outside your worktree and scratchpad.
- One heavy process at a time, foreground, niced. Run tools as `python3 tools/<x>.py` from your
  worktree, never by bare name from `PATH`.
- **Rule 3 and rule 4:** the delta is self-authored doctrine. Every finding is the principal's to
  decide: record all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept
  beneath the finding. A record's status is his call: counsel says what he might rule, never a
  status to set.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at 100 columns or fewer; NZ English.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order (atelier's
`CLAUDE.md` step 4); the log is on rule 2's barred list. If you met any of it, disclose what.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, opened only after the reviewer's phase-1 findings are committed -->

**A disclosed, unavoidable exposure.** The delta itself writes review lines that name prior
verdicts and quote their outcomes and finding counts (for example "PASS, 0 MAJOR / 1 MEDIUM / 4
LOW"). Reading the delta is never barred, so you will meet those summaries in phase 1; disclose that
you did, and do not open the linked verdict files until your findings are written. This is the
residual exposure *Applying decisions to doctrine* names for an application review; it is named
here, not denied.

Barred until phase 2 (rule 2): `docs/sessions/`, every prior verdict in `docs/reviews/` (the five the
delta links among them), every item under `docs/roadmap/160-doctrine-review-owed/` beyond its title,
each delta commit's message body, and:

- **The intent record**, which carries the author's account and round 2's:
  `docs/roadmap/115-guardrail-architecture-mike-commissioned/540-census-slice-7-doctrine-defects.md`.
- **The census record that found the defects**, which carries its own reading of each:
  `docs/method/census/2026-11-23-1813-decisions-skills-commands-plugin.md`.
- **The held sibling** (attack angles and seeded questions, by count: 8 questions, 3 facts), which
  the orchestrator holds outside the tree and releases after your act 1 is committed:
  `~/.claude/fable-held/atelier--2026-11-29-1952-decision-statuses-scan-wording-skill-lists-cold.deferred.md`.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/115-guardrail-architecture-mike-commissioned/540-census-slice-7-doctrine-defects.md \
  --also-exclude docs/method/census/2026-11-23-1813-decisions-skills-commands-plugin.md \
  "Status\*\*: (draft|accepted|proposed)|status corrected|four of the floor|companion"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Phase 1 (act 1).** Reproduce the floor first; work the lenses, your own assumptions, A1–A5 and the
re-run list. Append your verdict below a `---` divider in THIS file: provenance repeated (how you
were spawned, your tier, any orchestrator, what you read, the UTC day); your method record, per
`REVIEW.md` § *The lifecycle* (what you examined, in what order, for which lens; every check with its
exact command or file and line and what it returned; every finding and non-finding with its evidence
and the criterion that decides it); per-lens answers; V1–V7 each answered or discharged with
grounds; a per-commit ledger (read body-free yes/no, findings by id); findings with stable IDs
(prefix `DS`: `DS1`, `DS2`, …), each with a severity (MAJOR / MODERATE / minor / note) and a class
(issue or risk; `REVIEW.md` § *When a finding is fixed before use*); an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts; a re-run ledger; a follow-up checklist. Then STOP: act 1
is committed, unrevised, **before** the sibling is opened.

**Phase 2 (act 2).** Open the sibling and the barred records, including the five linked verdicts to
check each review line and each acceptance claim; screen the delta commits' bodies; append
`### Reconcile` beneath your verdict, with notes against the sibling's questions, the item's "what
to test hardest" list and the author's account, any finding formed at reconcile marked as such, and
the overall line restated. Never revise act-1 text. Then fold the sibling in below the reconcile and
delete the held copy.
