# Cold review — least-privilege permissions in the CI templates, and the slice-6 doctrine corrections (`160/1760`)

**Status: ACT 1 WRITTEN 2026-12-27 UTC — Sound with findings (0 MAJOR, 1 MODERATE, 4 minor,
3 notes). Act 2 (the reconcile) is not yet written; nothing is decided or applied.**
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

---

## Verdict — act 1 (cold reviewer, 2026-12-27 UTC)

**Verdict: Sound with findings** (the brief's older word for it: PASS-WITH-FINDINGS).
**Tally: 0 MAJOR · 1 MODERATE · 4 minor · 3 notes** (FL1 to FL8). Every finding is the
principal's to decide (rule 3). Nothing is applied.

The two CI templates now carry the right block, and it works: all five workflow files parse to
exactly `contents: read` with no job-level block, atelier's own run and six children's runs show
a token of `Contents: read, Metadata: read`, and 32 of 32 recent runs of the static template's
copies are green. The four restated documents were true of the tree at their commits, with one
sentence in `SECURITY.md` stronger than the tree (FL4). What does not hold is the test that is
meant to keep it so: `WorkflowLeastPrivilegeTest` passes a workflow whose token is wider than
`contents: read` in four ways, each shown by a scratch workflow run through the real test (FL1).
Nothing in the tree is wider than it says today, so this is an unsound gate, not a live hole.

**Parts not done, with the reason:**

- `actionlint` and `zizmor`: NOT RUN. Neither is installed, and the brief conditions the run on
  availability. I did not install one: fetching and running a third-party binary on the
  principal's machine is not a reviewer's call. Stand-in: PyYAML (already on the system Python)
  over all five files, and a hand read against the classes those linters check.
- `/security-review`: not run, discharged by grounds. It reads the session's pending diff. This
  worktree is a clean detached HEAD, so there is none, and a branch-against-main reading would
  show me other passes' review records, which rule 2 bars. The YAML and the test were read by
  hand.
- E1 live for `ci-python.yml`, and for `pull_request` and `workflow_dispatch` on either
  template: NOT DONE. No copy of `ci-python.yml` with the block exists in any child, no such run
  exists to read, and making one is a write. Confirmed by reading only. Too tight is the loud
  direction: a job that lacks a permission reds on its first run.
- What GitHub does with two top-level `permissions:` keys (P09) or a second YAML document (P22):
  NOT RUN. It needs a push.

### Provenance (rule 4, V7)

- **Reviewer:** one fresh session started for this pass alone. **Model I find myself running as:
  `claude-fable-5-2` (Fable 5.2)**, the principal-named review tier.
- **How I was spawned:** by headless per-pass orchestrator session `3bdba71e` (Opus 5.5,
  off-tier), which its spawn prompt says was started for this pass by drain session
  `6c31d9bd-5900-4cce-9a86-bbf09fc0defb`. The orchestrator holds the context partition and commits
  the records. It formed no finding and wrote no severity: its whole direction to me is the spawn
  prompt quoted below, which is process only.
- **Barred set**, as the spawn prompt gives it and as the brief's *Spawn provenance* lists it:
  `8a554ca5` and its workers, `608d8123` and everything it started, `4ce066ba`, `9c5fa72c`. The
  spawn prompt states that neither I, the orchestrator nor the drain session was started or
  instructed by any of them. I cannot check that from inside the session; I record it as stated.
- **Approval:** the spawn prompt states the principal approved this pass for the weekly drain on
  Mon 2026-12-28 about 00:10 NZDT (2026-12-27 UTC), by typing the review run command.
- **Contact with the author:** none. No message reached me from any session but the orchestrator.
- **Review worktree:** `<WORKTREE>`, detached at `706d66c2`. Read-only to me but for this file.
- **UTC day:** 2026-12-27 (`date -u` at start 2026-12-27T17:31:38Z; act 1 saved 17:57Z).
- **Children:** they appear in this file by count only, as the brief directs. No child is
  named and no path is given, here or in the review log.
- **Placeholders:** in the quotation below each absolute path is replaced by a named placeholder:
  the worktree as `<WORKTREE>` and the review log as `<REVIEW_LOG>`. The spawn prompt names no
  held-copy path. Line breaks are added to keep this file's width; no word is changed. No release
  or resume message exists yet; the release message is quoted in act 2.

**The spawn prompt, verbatim:**

> You are the reviewer for one cold review pass in the atelier repo (PUBLIC,
> `mike548141/atelier`).
>
> **Who you are and what you review**
> - Item: `atelier:160/1760` (least-privilege permissions in the CI templates, and the slice-6
>   doctrine corrections).
> - Worktree: `<WORKTREE>`. Use absolute paths and `git -C "<path>"` throughout; never `cd`.
>   Paths may hold spaces: double-quote every path in a shell command. Where the brief says to
>   run a line "from the worktree root" or `cd tools && ...`, use the equivalent without cd (e.g.
>   `python3 -m unittest` with `-s`/the module path, or `env -C`/a subshell
>   `( cd "<path>" && ... )` contained within one command is acceptable only if there is no other
>   way; prefer absolute paths).
> - Brief:
>   `<WORKTREE>/docs/reviews/2026-11-29-2000-slice-6-corrections-and-template-permissions-cold.md`.
>   Read it in full first and follow it, with `docs/method/REVIEW.md` for the verdict shape.
>
> **Start-up reading**: skip the repo's session-log step (CLAUDE.md read-order step 4), whatever
> the repo's read order says: `docs/sessions/` and the session log are on the barred list
> (REVIEW.md rule 2), and the brief says so too. Honour every other barred item in the brief's
> *Deferred reading* section until act 2 is released.
>
> **Provenance** (put this in the verdict's provenance):
> - Review tier: Fable, the principal-named review tier, checked at selection by your
>   orchestrator.
> - You were spawned by headless per-pass orchestrator session 3bdba71e (Opus 5.5, off-tier),
>   which was started for this pass by drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb. The
>   orchestrator holds the context partition, commits the records, forms no finding and writes no
>   severity.
> - Barred set (from the brief): `8a554ca5` and its workers, `608d8123` and everything it
>   started, `4ce066ba`, `9c5fa72c`. Neither you, your orchestrator nor the drain session was
>   started or instructed by any of them. The orchestrator chose the barred set by reading it
>   from the brief's *Spawn provenance* section verbatim.
> - The principal approved this pass for the weekly drain on Mon 2026-12-28 ~00:10 NZDT, by
>   typing the review run command with no further words (his standing form for ordering the
>   weekly drain).
> - Quote this spawn prompt, the act-2 release message and any resume message in the verdict's
>   provenance verbatim (or as an attached file), so a reader can check the orchestrator formed
>   no finding (REVIEW.md rule 4). Because the repo is public, replace each absolute path with a
>   named placeholder: the worktree as `<WORKTREE>`, the review log as `<REVIEW_LOG>`, the held
>   sibling copy as `<HELD_COPY>`, and say in the verdict that you did so.
>
> **The model you run as**: state in the verdict's provenance the model you find yourself
> running as. If it is not Fable, stop at once, review nothing, and tell the orchestrator so in
> your reply.
>
> **The partition**: the brief's deferred sibling was removed on purpose and is held outside the
> repo. Never look for it in git history, other checkouts, scratchpads or temp directories. It
> will be released to you by path after act 1 is committed.
>
> **The review log**: a review earns trust only if its method can be checked, so keep a running
> log at `<REVIEW_LOG>` (outside the repo; create the directory if needed). Record each check and
> its result with the exact command or file and line; each candidate finding with its evidence
> and the criterion that decides it; each point checked and not raised. Enough for a third party
> to re-run the method and reach the same verdict. No secrets or live captures in it. Keep the
> wording to checks and evidence. Until act 2 is saved nobody else reads, edits or comments on
> it; at the fold the orchestrator appends it verbatim to the review and deletes the file. If
> you are ever revived, read your own log first.
>
> **What you may write**: the review log, and otherwise only the brief file: act 1 below a `---`
> divider, an updated Status line, keeping the file's own column width (prose wrapped at ≤ 100
> columns), absolute ISO dates from `date -u`, NZ English. Do not fold the sibling yourself,
> whatever the brief's Process section says: the orchestrator does the fold after act 2.
>
> **Live systems**: read-only reads as the review needs them (reading public GitHub
> documentation or the OWASP catalogue is fine). A verb of unsure effect counts as a write. No
> live write of any kind: no push, no workflow dispatch, no write to GitHub. A check that needs
> a write is NOT RUN, with the reason. Allowlist fields before printing any provider read, and
> leave no captures in scratch (scratch workflows and fixtures under your own scratchpad, deleted
> at the end).
>
> **Load**: several passes run at once on this machine. Run any test suite under `nice -n 10`,
> one suite at a time, single process (no parallel runners), and prefer the targeted tests a
> finding needs over the whole suite. The brief's re-run lines are owed in full; run them one at
> a time.
>
> **The whole review**: do every part the brief and REVIEW.md ask for, in full, in both acts:
> each file read whole where the brief says to read it, each re-run line run, every lens, V1–V7,
> E1–E5, the scratch probes of the test, the security lens. No part skipped, sampled or cut
> short. A part that truly cannot be done is named NOT DONE, with the reason, beside the verdict.
>
> **What you must not do**: commit or push (the orchestrator commits); open GUI apps; print a
> secret; write to a live system; touch anything outside the brief file, the review log and your
> scratchpad.
>
> **Public repo**: refer to orchestrators by session id only; never write a private repo's name
> or path, an estate fact, a child repo's name or path, or any home path in the brief (see
> Provenance for the placeholders).
>
> **How to finish act 1**: when act 1 is saved in the brief file, reply with the verdict line,
> the tally, the brief path, and the words "ACT 1 SAVED". Then wait: the orchestrator commits
> act 1 and sends you the sibling's path. Act 2 (the `### Reconcile` beneath your verdict, never
> revising act-1 text) ends with your reply "ACT 2 SAVED".

**What I read before my findings were written, that carries someone's account of this item**
(rule 2 disclosures):

- `docs/method/REVIEW.md` lines 758 to 763, required reading for the verdict shape, name this
  item and carry a judgement of it from the barred `460/070`: that the not-holding way is silent
  because a job's own `permissions:` can widen the workflow-level block. I met it before I had a
  finding. The brief's lens 2 names the same probe. So the job-level half of FL1 is not
  independently originated. The top-level half (keys below `contents: read`), the `.yaml` half and
  the calling-job half are mine.
- A hand-written `git ls-tree | grep` early in the pass printed the file NAMES of two files in
  `docs/reviews`, three in `docs/sessions` and four board items. Names only; none was opened.
- The brief's `coldsweep` printed one-line hits from two census records the brief does not bar
  and from one board item under `020`. Each names a defect the delta fixes; none judges the fix.
  None was opened past the hit line. `CHANGELOG.md` was seen as four sweep lines and not opened.
- The delta's commit bodies, the session log, every prior verdict, `115/530`, the `460` section,
  the `160` section and the barred census record: not opened. `a79a49ba`: not read.
  `--include-barred`: never used.

### Method

Order of work, each step with its command or file in the review log (`<REVIEW_LOG>`, appended
to this file at the fold): the brief whole; `REVIEW.md` whole; the delta-in-tree check; the four
commits body-free through `coldsweep --commit`; **my own load-bearing assumptions, written to the
log before any probe**; the five workflow files whole; `tools/test_templates.py` whole (1026
lines); the two re-run lines; GitHub's documentation fetched and quoted by line; 21 scratch
workflows through the real test method, then six edits of the real five files through the real
class; the five files parsed at the commit's parent, the commit and HEAD; `docs/build/README.md`,
`REPO-STANDARD.md`, both `SECURITY.md` files, `skills/repo/create.md` whole; `README.md` at the
commit and at HEAD; `tools/README.md` *Supply chain*; ADR 0006's addendum and ADR 0008's
consequences; the instrument tests at `10007829` and HEAD; a manifest sweep and an import scan of
every tracked Python and JS file; the brief's `coldsweep`; `tools/checklist.py` for the assembled
list; the seven later commits body-free, scoped to the delta's files; read-only live reads
(atelier's own run log, and the children by count only); the OWASP catalogue pages.

Left out, and why: the commit bodies and every barred record (rule 2); `tools/README.md` beyond
its head and *Supply chain* (4234 lines; the brief names that section); the later commits beyond
the delta's seven files (the brief says only as far as they bear).

### The four lenses

**1. Approach and assumptions.** My own assumptions, named first, are A1 to A11 in the log;
their results are in the table below. On the brief's three questions:

- *Is a top-level `contents: read` the least every job needs?* Yes. Checkout of a private repo
  needs it; the floor's `gh api repos/<repo>/commits/<sha>` needs read access and no more
  (GitHub's REST reference, *Get a commit*); `setup-python`'s cache uses the runner's own cache
  token, not this one; the floor's visibility check sends no token at all
  (`tools/floor.py:3196-3232`). Live: atelier's latest green run and six children's runs all show
  `Contents: read, Metadata: read`, with no failed read of commit verification.
- *Is a regex over YAML text the right way to pin a permission model?* It can be, and the house's
  zero-dependency rule rules out a YAML parser in `tools/`. This regex is not enough: it finds
  the first key of a top-level block and sees nothing else (FL1). A line-based check that reads
  the whole block and refuses any indented `permissions:` key it has not been told to expect
  would hold, with no parser.
- *Is the comment's advice right as GitHub resolves it?* Right in aim, incomplete in mechanics,
  and loosely worded (FL5). It also sends a later job to the one form the test cannot see.

*Did this pass meet the bar?* Item 1 did: it narrows a grant, and the not-holding way is silent,
which FL1 shows. The four document commits alone would not have (corrections that add no rule);
they joined the subject's pass, which the bar allows.

**2. Correctness and quality.** Each claim re-driven at the commit and at HEAD: the ledgers and
findings below. The scratch probes the brief names all ran: extra write keys in a top-level block
(passes when the keys follow `contents: read`, P02; fails when one precedes it, P03), a job-level
`write-all` (passes, P04), the block in a comment (fails, P06), in a string (fails, P07), under
`on:` (fails, P08).

**3. Completeness.** Every workflow a child copies or calls was read: three templates, and the
reusable `.github/workflows/floor.yml` (its own top-level block caps the called job whatever the
caller grants). No skill writes workflow YAML into a child inline: `create.md` copies the
templates, and `floorfleet.py:2111` holds one caller line as a fixture. What the work did not
cover is the copies already made (FL2). One home for the template inventory: there are three
statements and no check (FL7).

**4. Security and privacy.** Checked against the catalogue, not recalled: the OWASP Top 10 CI/CD
Security Risks index and the pages for CICD-SEC-3, -4, -5 and -8, fetched 2026-12-27; the
brief's two names match it. Per class:

- *Token scope (SEC-5).* All five files: exactly `contents: read`, no job-level block.
- *Dangerous triggers (SEC-4).* None: no `pull_request_target`, `workflow_run` or
  `issue_comment`. A fork's pull request gets a read-only token whatever the file says.
- *Script injection.* No `github.event.*` or `github.head_ref` reaches a `run:`. The caller's
  `sign-boundary` goes through `env:`. `github.repository` is expanded inline in two `run:`
  steps, with the reason written beside it (platform-set, owner/repo characters only).
- *Third-party actions (SEC-8, SEC-3).* Three actions, all GitHub's own, all pinned to a
  40-character commit. Each of the five pins is the commit its trailing label names today
  (`compare` returns `identical` for all five). The one floating reference is the child floor's
  call to atelier at `@main`, which ADR 0008 decides and names.
- *Secrets.* No `secrets.*` and no `secrets: inherit` in any of the five. `github.token` is set
  in one step's `env:` in each of atelier's two workflows.
- *Privacy.* The delta adds no personal data. The README's storage line repeats what
  `STORAGE.md` already publishes.
- *What the narrow token does not close:* FL8.
- `/security-review`: discharged above.

### My assumptions and the brief's, each damaged or confirmed

| id | assumption | result | probe |
|---|---|---|---|
| A1 / E2 | the test fails on any workflow in the two folders whose token is wider than `contents: read` | **DAMAGED** | P02, P04, P05, P10, P11, Q1, Q2, Q3 pass the test; FL1 |
| A2 | the regex matches only a block whose one key is `contents: read` | **DAMAGED** | P02, P10; and P03 shows the result depends on key order |
| A3 | `*.yml` in two folders is every workflow | damaged in principle, no instance today | Q1; GitHub runs `.yaml` too; the tree and all 25 children hold none |
| A4 / E1 | no job needs more than `contents: read` | confirmed: live for the floor and the static template on push; by reading for the Python template and the other two events | 32 of 32 green runs of the static copies; token lines in atelier's and six children's run logs |
| A5 | the comment's advice is what GitHub does | partly | GitHub: a job block replaces; unnamed scopes become `none`; FL5 |
| A6 | before the commit the two templates had no block, and the older tests "only look for the substring" | confirmed | parse at `5fb190dc^`; `test_templates.py:153-155`, `:255-256` |
| A7 | a called workflow cannot hold more than its caller | confirmed live | six children's called floor job: `Contents: read, Metadata: read` |
| A8 / E3 | each restated sentence was true at its commit | confirmed for three commits; one sentence of `f677e8cf` is stronger than the tree | D1 to D7 in the log; FL4 |
| A9 / E4 | `browser-fetch` is the only third-party dependency | confirmed for manifests and imports; **damaged** for programs run | import scan: only `mcp`, `playwright`; `ccusage`, `jq`, `mandoc`; FL4 |
| A10 | no trigger hands a fork a write token; no injected event text | confirmed | parse of triggers and expressions |
| A11 | the size of the hole closed depends on each repo's default token | measured | atelier `read`; children 22 `read`, 3 `write` |
| E5 | the README's template list is exactly what `create.md` copies | list equals the folder exactly; the skill also copies three hook files from outside it | 24 files at the commit and at HEAD; `create.md` step 6; FL7 |

### The standing checklist

- **V1** (no claim stronger than its evidence): FL1 (the docstring), FL3 (at HEAD), FL4, FL6.
- **V2** (re-run recorded proofs): both re-run lines run, exit 0 (ledger below). The delta
  records no other "live-proven" claim. The brief's three live-proof items: linters NOT RUN
  (above); "six of nine" confirmed by reading the tests at `10007829`; manifest sweep done.
- **V3** (a changed rule swept to its mirrors). Least privilege: its home is `PRINCIPLES.md` §5;
  it is applied in the three templates and atelier's two workflows, and stated in
  `tools/README.md` *Supply chain* and `SECURITY.md`'s in-scope list. `REPO-STANDARD.md`'s
  honest-CI bullet and `create.md` are silent on it, which is sound while the template carries
  it. Not reached: copies already in children (FL2). One mirror repeats the test's claim more
  strongly than the test earns, `REVIEW.md:761-762` ("the test pins the workflow-level block");
  that wording is `160/1880`'s subject and a non-goal here, so it is a pointer, not a finding.
  The dependency claim: `SECURITY.md`, `tools/README.md:5` and `:218`, `ci.yml:6-10`, the
  instruments README's needs table, ADR 0006 (FL4).
- **V4** (one fact, one home): FL7; and FL3's count is a second copy of what the tests say.
- **V5** (no contradiction; each cross-reference checked for the rule it reaches):
  `SECURITY.md` → `tools/README.md` "Supply chain" reaches the zero-dependency rule (`:216-226`);
  → ADR 0006's 2026-07-12 addendum reaches "deps pinned ... and constrained" (`:93-97`); the
  templates' comment → `tools/README.md` "Supply chain" reaches the SHA-pin rule (`:229-242`);
  `REPO-STANDARD.md` → ADR 0008 reaches the thin-caller decision. Contradictions found: FL4 (the
  sentence's own logic), FL5, FL6.
- **V6** (security and privacy): lens 4 above; `/security-review` discharged with grounds.
- **V7** (spawn provenance): in the brief's *Spawn provenance* and repeated above.

### Per-commit ledger

| commit | read body-free | findings |
|---|---|---|
| `5fb190dc` | yes (`coldsweep --commit`) | FL1, FL2, FL5, FL8 |
| `10007829` | yes | FL3, FL6, FL7 |
| `f677e8cf` | yes | FL4 |
| `cfdae94c` | yes | none: each sentence true at the commit; the rows were rewritten by later commits and are true at HEAD |
| `a79a49ba` | not read (the brief bars it) | — |

Later commits read body-free, scoped to the delta's seven files: `763d2f31`, `5ea78b8d`,
`c2c772f2`, `4922b436`, `dae1786d`, `10b32435`, `3620c908`. None changes the delta's substance.
`763d2f31` wrote the HEAD wording noted in FL7.

### Findings

Each gives the text that makes the claim, the evidence, and the rule that decides it. Counsel is
labelled and sits beneath. Class (issue or risk, `REVIEW.md` § *When a finding is fixed before
use*) is my reading for the principal's decision, not a decision.

**FL1 — MODERATE (security). The least-privilege test passes workflows whose token is wider
than `contents: read`.**

- *The claim:* `tools/test_templates.py:421-426`: "Every workflow a child copies, and every one
  atelier runs, declares a TOP-LEVEL `permissions: contents: read` ... this one pins the block
  itself, across the whole set". The brief's E2 states the same as a falsifiable line.
- *Evidence.* Scratch workflows run through the real method
  `WorkflowLeastPrivilegeTest.test_every_atelier_workflow_declares_it`, in a scratch root holding
  a copy of the test file. Beside each, the grant GitHub's documented model gives (a job block
  replaces the workflow block; a scope not named is `none`):

| probe | workflow | test | effective grant |
|---|---|---|---|
| P02 | top level: `contents: read`, then `issues`, `pull-requests`, `id-token: write` | passes | three write scopes |
| P10 | `contents: read`, a blank line, then `actions: write` | passes | `actions: write` |
| P03 | `issues: write` placed BEFORE `contents: read` | fails | (the same widening, other order) |
| P04 | exact top level; a job with `permissions: write-all` | passes | every scope, write |
| P05 | exact top level; a job block with `contents: write`, `packages: write` | passes | both write |
| P11 | exact top level; a calling job with `permissions: write-all` and `secrets: inherit` | passes | every scope, write, and the caller's secrets |
| Q1 | `release.yaml` holding `permissions: write-all`, beside the real `.yml` files, in both folders | passes | never read |
| Q2 | two new templates, P02 and P05 | passes | as above |
| Q3 | the real `ci-python.yml` with `write-all` on its job; the real child `floor.yml` with `write-all` and `secrets: inherit` on its calling job | passes (`ChildFloorWorkflowTest` too: 10 tests, OK) | every scope, write |
| P13, Q4 | no block; the block deleted from the real `ci-static.yml` | fails | controls: the test does catch the defect it was written for |

- *Cause.* The pattern is `^permissions:\n  contents: read\s*$` with `re.M`. Under `re.M` the
  `$` is satisfied at the end of the `contents: read` line whatever follows, so the block's
  other keys are never read. Nothing looks below the top level. The file set is `glob("*.yml")`.
- *What decides it.* `REVIEW.md` § *A narrowing is judged both ways it can be wrong*: the
  not-holding way is silent, "the work still passes but no longer checks what it says it does";
  and V1 for the docstring. The one widening the template comment itself warns against, "a wider
  top level", is let through whenever the extra key sits below `contents: read`.
- *What is true today.* Nothing is wider than it says: all five files parse to exactly
  `contents: read` with no job-level block, at the commit and at HEAD. The gate is unsound; no
  hole is open. That, and the test still catching the absent block (Q4), is why this is MODERATE
  and not MAJOR. It is the brief's named worst failure shown reachable, not shown happened.
- *The loud side, for completeness.* The pattern also refuses four correct or tighter spellings:
  `permissions: {}` (P14), the flow form (P15), a trailing comment on the key (P16), a four-space
  indent (P21). Each reds, so each is loud.
- *Class, my reading:* an **issue** (shown by command), of the *silent* and *security hole*
  kinds, so fixed before the test is next relied on, whatever its severity.
- *Recurrence prevention:* a test that pins a narrowing carries at least one must-fail case for
  each way the narrowing can fail to hold. The house already does this in
  `tools/test_leakscan.py`, which `REVIEW.md:764-766` cites.
- *Disclosure path:* not needed. Nothing atelier ships to a child is vulnerable; the weak part
  is a test that runs in atelier's own suite.
- *Counsel:* read the whole top-level block (every indented line after `permissions:` up to the
  next column-0 line) and require it to be the one key; fail on any indented `permissions:` key
  in a non-comment line unless the test names that file and job as expected; glob `*.yml` and
  `*.yaml`; put the probe table above into the test as fixtures, both directions; and reword the
  docstring to what is then checked.

**FL2 — minor (security). The fix reaches children seeded from now on; nothing carries it to
copies already made.**

- *The claim:* the test's docstring records the defect as "a child seeded from them ran on the
  repository's default token". The delta changes the templates and adds a test over atelier's
  own files.
- *Evidence, children by count only* (a child is a sibling of atelier's primary checkout whose
  committed `CLAUDE.md` pins atelier; files read at each child's checked-out tip): 25 children,
  46 workflow files. The one copy of `ci-python.yml` in the estate still has **no** top-level
  block. Of 21 workflows that are not the floor caller, 17 are exactly `contents: read`, 2 have
  no block (one of them that `ci-python.yml` copy), and 2 carry a write scope at the top level.
  The 4 copies of `ci-static.yml` all have the block. Repository default for the token: 22
  children `read`, **3 `write`**; both children with a no-block workflow are `read`, so nothing
  runs with a write-all token today. A no-block workflow added in one of the 3 would. For scale
  on how template fixes travel: of 67 `uses:` lines in children outside the floor call, 49 are
  not pinned to a commit, though the templates have been pinned since before this delta.
- *Why nothing reaches them:* a pin bump re-copies the doctrine block in `CLAUDE.md` only
  (`skills/fleet/worker-prompt.md:11`); the sweep's digest of template changes is a model's
  reading (`skills/fleet/sweep.md:119-123`); no scanner in the floor registry reads a child's
  workflows (the 22-name roster from `floor.py --list`; a search of `tools/*.py` for
  `permissions:` finds none); and `REPO-STANDARD.md`'s file-set entry for `ci.yml` says nothing
  a standardise audit could check a permissions block against.
- *What decides it:* lens 3 (what the work should have covered and did not); `REVIEW.md` names
  "a rule or template copied into every child repo" as harm that grows with use.
- *Class, my reading:* an **issue** for the one `ci-python.yml` copy (a live instance of the
  very defect); a **risk** for the rest. Small today because of the `read` defaults.
- *Counsel:* the cheapest whole-estate control is the repository setting, not the file: set the
  3 `write` defaults to `read`. Then carry the block to the 2 no-block workflows, one of which
  is the `ci-python.yml` copy. A floor check for a child's workflow permissions is a larger
  question, for the board.

**FL3 — minor. `REPO-STANDARD.md`'s count of instruments that pin the man-page superset is true
at the commit and stale at HEAD.**

- *The claim at the commit* (`10007829`): "six of atelier's nine paged instruments do: `ccapple`,
  `ccarchive`, `ccclose`, `ccfleet`, `ccrepo`, `cctranscript`". **True:** nine pages in
  `instruments/man/` at that commit; the superset assertion is in those six test files and absent
  from `cclive`, `ccopen` and `ccmail`.
- *At HEAD* (`REPO-STANDARD.md:288-290`): "eight of atelier's eleven paged instruments". The
  eight named do carry the assertion. But `instruments/man/` holds **twelve** pages: `ccgrab.1`
  arrived in `f019f76d` (2026-12-15), and its test checks a hand-written list of seven options,
  not every flag `--help` prints (`ccgrab.test.js:570-577`). So HEAD is eight of twelve.
- *What decides it:* V1 at HEAD; V4. The delta replaced one stale sentence with a hand count and
  a roster that nothing checks. In five weeks it needed two edits and missed a third. The same
  file's floor bullet, before this delta, recorded the class: "an inline list went stale three
  scanners running".
- *Class:* risk (documentation). *Counsel:* drop the count and the roster and say "most do; the
  tests say which", or pin the sentence with a test.

**FL4 — minor (security statement). `SECURITY.md`'s "The one exception" is stronger than the
tree, and the sentence does not say what it means.**

- *The claim* (`SECURITY.md:6-11`): "its `tools/` scanners take no third-party dependencies ...
  The one exception is `instruments/browser-fetch`, which pins two Python dependencies".
- *Its logic:* the claim is scoped to `tools/`, and the exception named is not in `tools/`. An
  exception outside the set it qualifies tells the reader the claim is really about the whole
  repo. Read that way, it is checked against the whole repo.
- *What holds:* `browser-fetch` is the only declared library dependency. Manifests in the tree at
  `f677e8cf` and at HEAD: its `requirements.txt` and `constraints.txt`, nothing else. Imports
  across 143 tracked Python files: only `mcp` and `playwright`, both in its `server.py`. Every JS
  `require` is `node:` or relative. `tools/` takes none.
- *What does not:* `instruments/ccrepo:979` runs the third-party `ccusage` program on every run
  unless `--no-reconcile` is given (the instruments README's needs table says so);
  `instruments/ccstatusline:34` needs `jq` and hands each payload to `ccusage` (`:48-50`);
  `ci.yml:131` installs `mandoc` with `apt-get`. And "pins two" understates `browser-fetch`
  itself: two direct pins and one constraint, an unpinned transitive closure with no hashes, an
  upgraded `pip`, and three downloaded browser engines (`browser-fetch/setup:20-26`).
- *What decides it:* V1; the brief's E4. *Class:* risk. *Counsel:* say "takes no third-party
  library dependency" for the repo, name `browser-fetch` as the one that declares any, and point
  at the instruments README's needs table for the programs some instruments run when present.

**FL5 — minor. The templates' advice for a job that needs more is incomplete, and "narrower" is
the wrong word.**

- *The claim* (`ci-python.yml:22-23`, `ci-static.yml:15-16`): "A job that needs more (a PR
  comment, a release upload) takes its own narrower block, not a wider top level."
- *Evidence:* GitHub's workflow syntax reference: "If you specify the access for any of these
  permissions, all of those that are not specified are set to `none`", and permissions are
  adjusted "first at the workflow level and then at the job level". A job block replaces the top
  level for that job. A job that declares only `pull-requests: write` has lost `contents: read`,
  and its checkout of a private repo fails. And the block the comment calls narrower is the wider
  one: it grants that job more than the top level does. What is narrower is its reach.
- *What decides it:* V5 against the platform's model. A copied comment is followed as written.
  The failure is loud (a red checkout), so it is minor. *Class:* risk.
- *Counsel:* "takes its own job-level block, which replaces this one for that job: restate
  `contents: read` in it, then add the one scope".

**FL6 — note. "The only place it decides it" is contradicted by the template beside it.**

- `REPO-STANDARD.md:126-131`: what the repo decides about the floor "lives in
  `.atelier-floor.json`" (the delta's sentence), "the only place it decides it" (the next
  bullet). The child template's header says the same: "in `.atelier-floor.json` at the repo root,
  not here" (`floor.yml:20-21`). Yet the same template keeps a repo decision in the workflow: the
  `sign-boundary` input (`:97-100`), and the two-edit pin (`:36-46`). `tools/floor.py` has no key
  for either. V5. *Counsel:* "the only place it decides which checks run and how".

**FL7 — note. The template inventory has three statements and no check; E5 is exact for the
folder and short by three files for the skill.**

- `docs/build/README.md:22-31` lists the set; `REPO-STANDARD.md:59-155` lists the child's file
  set; `create.md` steps 0 and 3 list what is seeded. The README's list equals the folder exactly
  (24 files, at the commit and at HEAD), by hand. `create.md` step 6 also copies three hook files
  from `.githooks/`, outside the template folder; the standard's file set names no `.githooks/`,
  and names `.atelier-floor.json`, which has no template. At HEAD the README says "the link
  checker they call" of three workflows, of which one calls it (`763d2f31`, after this delta).
  V4. *Counsel:* one test that compares the README's list with the folder would have caught all
  three of the stale lists this delta corrected.

**FL8 — note (security). What a `contents: read` token does not close, stated nowhere beside the
block.**

- The block stops writes. It does not stop reads: any code a job runs can read the checked-out
  tree, and in a private child that is the private source and, in the floor job, its full
  history (`fetch-depth: 0`). The runner has open network egress (OWASP CICD-SEC-5: "refrain
  from granting unlimited access towards the internet to build nodes"). In `ci-python.yml` the
  code so trusted includes whatever `pip install -e ".[dev]"` resolves that day, unpinned
  (CICD-SEC-3: "Avoid configuring clients to pull the latest version"). `actions/checkout`
  leaves the token in the clone's git config for later steps by default; at `contents: read`
  that adds nothing to what those steps can already read. `tools/README.md:266-270` states the
  bound for the floor ("bounded by the job's `contents: read` permissions and no step secrets")
  and is right; the templates' comment, "CI only reads the tree", is right too. This note is
  that "least privilege" here means integrity, not confidentiality. No change is asked for.

### Checked and not raised

- The README's Status paragraph ("written and in use"): `docs/build/README.md` lists one doc
  still owed, and the paragraph sends the reader to the board for what is open.
- The README's storage line: true to `STORAGE.md`, which already publishes the same facts.
- `tools/check_links.py` in the build README at the commit: true as a path inside the template
  folder, which is how the list reads; a later commit made it unambiguous.
- The floor's visibility check: sends no token, needs no scope, falls back to the event payload.
- The five action pins: each is the commit its label names today.
- `re.M` with CRLF endings (P18): passes, as it should (`read_text` normalises newlines).
- The suite count: the brief saw 58 tests; HEAD runs 74. The module grew; the result agrees.
- ADR 0008's evidence section names a child repo. Out of this delta; not repeated here.
- Seen outside the delta, for the board and not judged here: `ADOPT.md:203-206` tells an adopter
  they can "name a commit in" the floor workflow, one edit, where the template's own header
  says a pin is two edits (`floor.yml:36-46`).

### Re-run ledger

| line | result |
|---|---|
| `( cd <WORKTREE>/tools && nice -n 10 python3 -m unittest test_templates.WorkflowLeastPrivilegeTest -v )` | exit 0; `Ran 2 tests`; OK; both tests named. Agrees with the brief. |
| `( cd <WORKTREE>/tools && nice -n 10 python3 -m unittest test_templates )` | exit 0; `Ran 74 tests in 12.512s`; OK. The brief saw 58 at `78bf586e`. |
| `git merge-base --is-ancestor cfdae94c HEAD; echo $?` | 0 |
| `actionlint` / `zizmor` over the five files | NOT RUN (not installed; see above) |
| "six of nine" at `10007829` and at HEAD | confirmed at the commit; eight of twelve at HEAD (FL3) |
| manifest sweep | two files, both under `instruments/browser-fetch/` (FL4) |

`uptime` before the suites: load averages 26.97 at start, 17.44 before the first run. Both ran
under `nice -n 10`, one at a time. `git status --short` after: clean.

Scratch: fixtures, probe scripts, fetched documentation and the sweep output sit under my
scratchpad and are deleted when act 2 is saved. No run log or provider capture was written to
disk; the live reads printed counts and token-permission lines only.

### Follow-up checklist (all the principal's to decide)

- [ ] FL1: make the test read the whole block, refuse unexpected job-level blocks, read both
      extensions, and carry must-fail fixtures; reword its docstring. Before the test is next
      relied on.
- [ ] FL1 pointer: `REVIEW.md:761-762` repeats "the test pins the workflow-level block"; hand
      to `160/1880`'s subject.
- [ ] FL2: the 3 children with a `write` default; the 2 no-block workflows, the `ci-python.yml`
      copy first. Whether the floor should read a child's workflow permissions: a board item.
- [ ] FL3: the "eight of eleven" sentence (twelve pages at HEAD), or drop the count.
- [ ] FL4: `SECURITY.md`'s dependency sentence.
- [ ] FL5: the two templates' comment.
- [ ] FL6, FL7: wording, and one inventory test.
- [ ] FL8: no action asked; a decision to leave it is enough.
