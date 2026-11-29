# Cold review — least-privilege permissions in the CI templates, and the slice-6 doctrine corrections (`160/1760`)

**Status: BRIEF ONLY — the review has NOT run.**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1760-rule-4-cold-pass-queued-slice-6-corrections-and-template-permissions.md`

**Pass type:** a rule-4 doctrine and code cold pass per `docs/method/REVIEW.md`. The two CI
templates are copied into every new child, and a test now decides whether every workflow a child
copies holds least privilege: a template and a gate, doctrine by function (rule 3). The four
restated files describe the standard a child is built to.
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the pass.
A session that cannot run on it stops (rule 4).
**Size of this pass:** small: four commits, about 75 changed lines across 7 files (10 lines of
workflow YAML, 25 of test, the rest documentation).
**Why it earns a review — and whether it does.** The worst failure is a least-privilege gate that
is green while a copied workflow holds a wider token than it claims: the test passes, and every
child seeded from the templates trusts it. The bar (`REVIEW.md` § *Whether work earns a review at
all*, and its paragraph *A narrowing is judged both ways it can be wrong*) asks whether both ways a
narrowing can be wrong fail loudly. Too tight fails loudly (a job reds). Not holding (a grant stays
wider than claimed) is the open question: board `460/070`, raised on this very item by the
2026-11-27 dequeue round, settled the bar's wording and judged that this pass keeps its place. The
principal's answer on that round, 2026-11-27 (`460/040`, an answer to options a session wrote, not a
ruling), his pick verbatim: *"Drop 8, merge 6 (Recommended)"*, kept this pass in the drain. So the
pass runs. Whether it met the bar is itself a lens-1 question you may answer, but answer it after
the work, never instead of it.

## Spawn provenance

- **Author of the work under review:** queue run `608d8123` (Opus 5.5, principal-opened, 2026-11-23
  UTC) and the Sonnet worker it dispatched, which wrote the four commits. The author queued this
  pass and does not take it.
- **Who wrote this brief:** a `claude-opus-5-5` subagent worker of headless brief-writer session
  `8a554ca5`, started 2026-11-29 UTC by the principal's review drain. Neither wrote any of this
  delta; the worker ran no review and used no Fable model. **Off-tier for review, disclosed:** it
  forms no finding and writes no severity; everything evaluative it formed is in the held sibling.
- **Barred from running this pass:** `8a554ca5` and its workers (whoever writes a brief does not
  run it); `608d8123` and everything it started; `4ce066ba` and `9c5fa72c`, which judged this
  item against the bar (`460/040`, `460/070`) and so framed it.
- **Contact, disclosed (rule 4):** the worker's only instructions came from its orchestrator: the
  item numbers, a note to read `460/070` on whether the item meets the bar and that the
  principal's 2026-11-27 answer kept it in the drain, the paths of the house-form briefs, the rules
  of the brief-writing round, one correction to how this provenance names the worker, and a process
  note on running heavy suites one at a time. None carried a framing of the work beyond the bar
  note, which this brief states above. No contact with the author session.
- **Approval on the item:** the principal, 2026-11-23 UTC (session `608d8123`), his pick verbatim
  *"Next drain (Recommended)"*; kept in the drain by his 2026-11-27 answer above.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An orchestrator may hold the context partition and commit the records
  off-tier, only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict.
- ⚠️ **Worker's exposure, disclosed:** the queue pointer of `160/1760` whole; the intent record
  `115/530` whole, including its fixed-items note (the author's account); `460/070` whole and the
  part of `460/040` that names this item (the bar's judgement of it); the four commits body-free
  through `coldsweep`; the HEAD workflows under `docs/build/templates/workflows/` and
  `.github/workflows/`; the house-form briefs named by its orchestrator. It did not open any prior
  verdict, any commit body or the session log.

## The acceptance test

GitHub's own model for `GITHUB_TOKEN` permissions is the standard for item 1's YAML: a top-level
`permissions:` block sets every job's default, a job-level block replaces it for that job, and a
called reusable workflow cannot exceed its caller (GitHub Actions documentation, *Controlling
permissions for GITHUB_TOKEN* and *Reusing workflows*; check them yourself, do not take this
summary). For the four restated documents the standard is `REVIEW.md` V1: each sentence no
stronger than the tree it describes, at the commit and at HEAD.

## What the work is

Four content commits, all citing `115/530`, landed 2026-11-23 UTC (2026-11-24 NZDT), and the board
commit that queued this pass:

- **`5fb190dc`** — `templates: least-privilege permissions block on both CI templates`.
  `docs/build/templates/workflows/ci-python.yml`, `docs/build/templates/workflows/ci-static.yml`,
  `tools/test_templates.py` (`WorkflowLeastPrivilegeTest`). Item 1.
- **`10007829`** — `docs: build README contents and REPO-STANDARD floor and man-page bullets match
  the tree`. `docs/build/README.md`, `docs/build/REPO-STANDARD.md`. Items 2 and 3.
- **`f677e8cf`** — `docs: SECURITY.md scopes the no-third-party-dependency claim to tools/`.
  `SECURITY.md`. Item 4.
- **`cfdae94c`** — `docs: root README matches the tree in its four stale places`. `README.md`.
  Item 6.
- **`a79a49ba`** — board only (the intent record and this pointer). Do not read it.

Two other commits cite `115/530` and are not this pass: `5ea78b8d` (item 7, a template comment and
a test, judged not to earn a pass on its item) and the board commits around them.

Confirm the tree holds the delta before any reading (must print `0`):

```
git merge-base --is-ancestor cfdae94c HEAD; echo $?
```

Read each commit body-free:

```
python3 tools/coldsweep.py --root . --commit 5fb190dc
python3 tools/coldsweep.py --root . --commit 10007829
python3 tools/coldsweep.py --root . --commit f677e8cf
python3 tools/coldsweep.py --root . --commit cfdae94c
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). None of the four touches a board file.

**What has moved on these paths since, read off the tree at `78bf586e`:** `git log --format='%h
%ad %s' --date=iso cfdae94c..HEAD -- docs/build/templates/workflows/ci-python.yml
docs/build/templates/workflows/ci-static.yml tools/test_templates.py docs/build/README.md
docs/build/REPO-STANDARD.md SECURITY.md README.md` named seven: `c2c772f2`, `763d2f31`,
`5ea78b8d`, `3620c908`, `10b32435`, `dae1786d`, `4922b436`. Several rename skills and commands that
`cfdae94c` listed in the root README (the `/atelier:` rename, `450/020`): judge the README
sentences at the commit for truth then, and at HEAD for what survives. Read each later commit
body-free, only as far as it bears on this delta.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order (atelier's
`CLAUDE.md` step 4); the log is on rule 2's barred list.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

- Both CI templates: "Least privilege: CI only reads the tree. A job that needs more (a PR
  comment, a release upload) takes its own narrower block, not a wider top level."
- `WorkflowLeastPrivilegeTest`: "Every workflow a child copies, and every one atelier runs,
  declares a TOP-LEVEL `permissions: contents: read` … this one pins the block itself, across the
  whole set, so a template added later without it fails here."
- `docs/build/README.md`: the template set includes SECURITY, "the three CI workflows
  (`ci-python.yml`, `ci-static.yml`, `floor.yml`)", and `tools/check_links.py`.
- `REPO-STANDARD.md`: the `floor.yml` template "is a thin caller of atelier's reusable `floor.yml`,
  which checks atelier out and runs the scanner registry … The template names no scanner"; what the
  repo decides "lives in `.atelier-floor.json`"; the man-page superset is pinned by "six of
  atelier's nine paged instruments".
- `SECURITY.md`: `tools/` takes no third-party dependencies; "The one exception is
  `instruments/browser-fetch`, which pins two Python dependencies".
- `README.md`: the instruments row, the six skills, the four commands, the plugin manifests, the
  STORAGE line, the plugin skills list and the Status paragraph match the tree.

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and live
behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in scope,
and a non-goal that fences off the risk is a finding.

Every workflow under `docs/build/templates/workflows/` and `.github/workflows/` at HEAD, and every
surface that states the template set, the least-privilege rule, or the dependency claim (V3):
`docs/build/REPO-STANDARD.md`'s honest-CI and floor sections, the template `SECURITY.md`,
`skills/repo/create.md`, `tools/README.md` *Supply chain*, ADR 0006's addendum and ADR 0008.

**Non-goals:** `115/530` items 5, 7 and 8 (withdrawn, separately fixed, or a choice for the
principal); the bar's wording in `REVIEW.md`, which is `160/1880`'s subject (it folded `460/070`'s
change); the census method itself.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else. Is
   a top-level `contents: read` the least privilege every job in every template needs, including
   the reusable floor's signature step and anything that reads commit verification state? Is a
   regex over YAML text the right way to pin a permission model, against parsing the YAML and
   checking every job's effective permissions? Is the comment's advice to a later job ("its own
   narrower block") right as GitHub resolves it?
2. **Correctness & quality.** Re-drive every claim above against the tree at the commit and at HEAD.
   For the test, build scratch workflows that should fail it and see whether they do: a top-level
   block with extra write keys, a job-level `permissions: write-all`, the block inside a comment or
   a string, a block under `on:`. Record each overclaim against the text that makes it.
3. **Completeness / harvest.** Every workflow file a child copies or calls, including the reusable
   `.github/workflows/floor.yml` and anything a skill writes into a child (V3); one home for the
   template inventory (V4: `docs/build/README.md`, `REPO-STANDARD.md`, `skills/repo/create.md` and
   `test_templates.py`'s inventory each list it); no contradiction between the restated sentences
   and the files they describe (V5).
4. **Security & privacy**, mandatory. At design altitude: the `GITHUB_TOKEN` scope is the blast
   radius of a compromised action or a malicious pull request in every child (OWASP Top 10 CI/CD
   Security Risks, CICD-SEC-5 insufficient PBAC and CICD-SEC-8 ungoverned third-party services;
   check the catalogue, do not recall it). Check the templates' triggers and third-party actions for
   the classes that a narrow token does not close (`pull_request_target`, unpinned `uses:`, script
   injection from `github.event` fields). The `SECURITY.md` claim is a supply-chain statement: check
   it against every manifest and vendored dependency in the tree. `/security-review` reads a
   session's pending diff, not this delta: reproduce the four commits in a scratch clone to aim it
   at the YAML and the test, or discharge it by grounds and read by hand. A clean pass over markdown
   is definitionally empty; weigh it as nothing. Never run it with this brief or its sibling dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it.

- **E1.** No job in `ci-python.yml` or `ci-static.yml` needs any permission beyond `contents:
  read`, on push, pull request and manual dispatch.
- **E2.** `WorkflowLeastPrivilegeTest` fails on any workflow in the two folders whose effective
  token is wider than `contents: read`.
- **E3.** Every sentence the four documents changed was true of the tree at its commit.
- **E4.** `instruments/browser-fetch` is the only place in the tree that takes a third-party
  dependency.
- **E5.** The template set `docs/build/README.md` lists is exactly what `skills/repo/create.md`
  copies into a child.

## Re-run obligation

Re-run, do not read. The worker ran each line below once, 2026-11-29 UTC, at `78bf586e`, from the
worktree root unless stated, under `nice`, one process at a time (Python 3.14.6). Read exit codes
explicitly. Check `uptime` first.

```
cd tools && nice -n 10 python3 -m unittest test_templates.WorkflowLeastPrivilegeTest -v
```
Observed: `Ran 2 tests`, `OK` (both tests named in the claims).

```
cd tools && nice -n 10 python3 -m unittest test_templates
```
Observed: `Ran 58 tests`, `OK`.

**The live proof.** If `actionlint` or `zizmor` is available to you, run it read-only over the five
workflow files and record counts by rule; neither was installed on the worker's machine, so the
worker did not run it. Confirm the "six of nine paged instruments" count by reading the instrument
tests at `10007829` and at HEAD. Confirm the dependency claim with a sweep for manifests
(`requirements*.txt`, `package.json`, `pyproject.toml`, vendored packages) across the tree.

## House rules for this run

- **Live systems:** read-only reads only; no live writes. No push, no workflow dispatch, no write to
  GitHub, no network service changed. Scratch workflows are files under your scratchpad, never
  pushed anywhere.
- **Never print a secret** or any personal data. Children are read-only and reported by count only,
  never by name or path. Probes use scratch copies and synthetic fixtures under your scratchpad,
  deleted when you finish.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file. Other
  sessions may be live on this machine: touch nothing outside your worktree and scratchpad.
- One heavy process at a time, foreground, with a long timeout, under `nice -n 10`. Never run an
  installed tool by bare name from `PATH`: use `python3 tools/<x>.py` from your worktree.
- This pass is pending while you run it: anything you write to a commit subject before phase 2
  names the sibling by file and count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo is
  PUBLIC: quote no secret, email address, private repo name, host or path.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's phase-1 findings are committed -->

Rule 2 bars until phase 2: `docs/ROADMAP-DONE.md`, `docs/SESSIONS.md`, `docs/sessions/`, every prior
verdict in `docs/reviews/`, every item under `docs/roadmap/160-doctrine-review-owed/` beyond its
title (this pass's pointer `1760` included), every commit's message body, the census record the
defects came from (`docs/method/census/2026-11-23-1730-build-boundary-standard-templates-root-files.md`),
and these records beyond their first line, because they carry the author's account or a judgement of
this item:

- `docs/roadmap/115-guardrail-architecture-mike-commissioned/530-census-slice-6-doctrine-defects.md`
- `docs/roadmap/460-the-bar-before-a-fable-review-is-ordered-mike-comm/070-narrows-a-grant-vs-a-tightening-that-reds.md`
- `docs/roadmap/460-the-bar-before-a-fable-review-is-ordered-mike-comm/040-dequeue-round-for-passes-that-fail-the-bar.md`
  (the dequeue round's judgement of this item)

This brief's sibling is held outside the tree, by the orchestrator, at
`~/.claude/fable-held/atelier--2026-11-29-2000-slice-6-corrections-and-template-permissions-cold.deferred.md`
(by count: 10 questions, 4 facts). It is released to you once your act 1 is committed; fold it in
below the verdict at the close. The delta's own comments and tests carry the author's account of
why; they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/115-guardrail-architecture-mike-commissioned/530-census-slice-6-doctrine-defects.md \
  --also-exclude docs/roadmap/460-the-bar-before-a-fable-review-is-ordered-mike-comm \
  --also-exclude docs/method/census/2026-11-23-1730-build-boundary-standard-templates-root-files.md \
  "permissions:|contents: read|third-party|check_links|least privilege"
```

The `460` exclusion bars the whole section, wider than the two records named; open its other items
only after phase 1. The held sibling sits outside the tree, so no `--also-exclude` reaches it; do
not open that path before release. `--include-barred` only with disclosure in the verdict.

## Process

**Phase 1 (act 1).** Reproduce the floor first; work the lenses, your own assumptions, E1–E5 and
the re-run list. Append your verdict below a `---` divider in THIS file: provenance repeated (how
you were spawned, your tier, any orchestrator with its spawn prompt and release message quoted with
absolute paths replaced by named placeholders, what you read, the UTC day), per-lens answers, V1–V7
each answered or discharged with grounds, each assumption damaged or confirmed with its probe, a
per-commit ledger (read body-free yes/no, findings by id), findings with stable IDs (prefix `FL`:
`FL1`, `FL2`, …) and severities (MAJOR / MODERATE / minor / note), an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts, a re-run ledger and a follow-up checklist. Record your
method beside them (`REVIEW.md` § *The lifecycle*): what you examined, in what order, for which
check, each with its exact command or file and line and its result, and what you left out and why.
Then STOP: act 1 is committed, unrevised, **before** the sibling is released. Edit no other file.

**Phase 2 (act 2).** Receive the sibling and open the barred records; screen the delta's commit
bodies; append `### Reconcile` beneath your verdict, with per-finding notes against the sibling's
questions and the author's account, any finding formed at reconcile marked as such, and the overall
line restated. Never revise act-1 text. Then fold the sibling in below the reconcile.

A template and a gate every child inherits are doctrine by function, so every finding is the
principal's to decide (rule 3): record all, apply nothing. Counsel per finding is welcome, labelled
as counsel and kept beneath it.
