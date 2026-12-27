# Cold review — least-privilege permissions in the CI templates, and the slice-6 doctrine corrections (`160/1760`)

**Status: VERDICT WRITTEN (acts 1 and 2), 2026-12-27 UTC — Sound with findings (0 MAJOR,
1 MODERATE, 4 minor, 6 notes; FL1 to FL11). Nothing is decided or applied: every finding is the
principal's (rule 3). The held sibling and the review log are folded in below the reconcile by the
orchestrator.**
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
*(Orchestrator, 2026-12-27: released after act 1 landed as `d586c6d8`; now folded verbatim
below the verdict, under* Deferred sibling, folded below the verdict*.)*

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

### Reconcile — act 2 (2026-12-27 UTC)

Written after act 1 was committed (`d586c6d8`, which I checked holds act 1 unchanged: 536
insertions and 1 deletion, the same as my uncommitted diff, and an empty diff against the file
now). No act-1 text is revised; where act 2 corrects or adds to it, it says so here.

**Overall line, restated: Sound with findings** (PASS-WITH-FINDINGS in the brief's words).
**Tally after reconcile: 0 MAJOR · 1 MODERATE · 4 minor · 6 notes.** FL1 to FL8 stand as
written, none changed in severity. Three notes were formed at reconcile and are marked so: FL9,
FL10 and FL11. Every finding remains the principal's to decide; nothing is applied.

**Provenance, continued.** The orchestrator's release message, verbatim, with each absolute path
replaced by its placeholder (the held copy as `<HELD_COPY>`; line breaks added, no word changed):

> Act 2 is released: your act 1 is committed and on the mainline as d586c6d8, unrevised. You may
> now read the held sibling, this one file: <HELD_COPY>. With act 2 you may also open the
> records the brief bars until phase 2 (its Deferred reading list, the delta's commit bodies,
> the 160 item pointer). Do act 2 as the brief and REVIEW.md ask, in full: append
> `### Reconcile` beneath your verdict in the brief file, with per-finding notes against the
> sibling's questions and facts and the author's account, any finding formed at reconcile marked
> as such, and the overall line restated. Never revise act-1 text. Do not fold the sibling into
> the brief: the orchestrator does that. Keep your review log current at the same path. This
> release message goes into your verdict's provenance verbatim, with each absolute path replaced
> by its named placeholder (the held copy as <HELD_COPY>, the log as <REVIEW_LOG>, the worktree
> as <WORKTREE>). Do not commit or push. Delete your scratch probes once act 2 is saved. Finish
> by replying with the restated verdict, tally and "ACT 2 SAVED".

It is process only: a commit id, a path, what I may now open, the deliverable's shape. It asks
nothing about the delta and asks for no finding to be changed. No resume message exists; the
pass ran in one sitting.

**Opened at act 2, and not before:** the held sibling (4 facts, 10 questions); the message
bodies of `5fb190dc`, `10007829`, `f677e8cf`, `cfdae94c` and `a79a49ba`; the queue pointer
`160/1760`; the intent record `115/530`; `460/070`; `460/040` (its first 60 lines, which hold
its judgement of this item); and the census record's rows and paragraphs on these defects.
Later in act 2, to settle FL10, one session record: the authoring run's
(`docs/sessions/2026-11-23-1354-...`), searched for the lines on this delta and its workers.
Still not opened: any other session record, any other prior verdict, the rest of the `160`
section.

**The sibling's facts, against mine.**

| sibling | what it says | against act 1 |
|---|---|---|
| F1 | the regex matches a top-level block with `pull-requests: write` added under `contents: read`, and a correct block followed by a job with `write-all`; "the test pins the presence of the two lines, not least privilege" | Agrees with FL1 (P02, P04). The brief-writer measured it with a one-liner on the regex; I ran the real test method, and added the calling job (P11), the `.yaml` file (Q1), the order dependence (P03) and the edits of the real files (Q3). F1's third case, a correct block after a commented-out line, passes rightly and is no gap. |
| F2 | the five files each carry one top-level block and no job-level block: "latent, not live" | Agrees with my parse at the commit and at HEAD. |
| F3 | "narrower" reads as narrower in reach and wider in grant | Agrees with half of FL5. The other half, that a job block replaces the top level and so must restate `contents: read`, is not in the sibling. |
| F4 | neither linter was on the worker's `PATH` | The same here; NOT RUN in act 1 for that reason. |

**The sibling's ten questions.**

1. *Does any other test catch a widened job block or extra keys? Is "pins the block itself" an
   overclaim?* No other test catches either. Only `tools/test_templates.py` reads atelier's real
   workflow files; the five other test files that mention a workflow write fixtures of their
   own. With all five real files widened in a scratch clone of HEAD's tree (extra keys below
   `contents: read` in `ci-static.yml` and the reusable floor, `write-all` on the Python
   template's job, `write-all` and `secrets: inherit` on the child floor's calling job, a
   `contents: write` job block in `ci.yml`), the whole module ran 74 tests, OK. The two
   substring tests pass because the substring is still there. The floor registry has no check
   that reads a workflow. The docstring is an overclaim (FL1).
2. *Does the caller's block bound the called floor, does the signature step need more, has it
   run green in a child?* Answered in act 1: yes, no, yes. Six children's called floor jobs ran
   green with `Contents: read, Metadata: read`. One limit stands: I could not show that any of
   those runs handed a commit to the server plane, so the API read under this token in a private
   child rests on GitHub's reference ("You must have read access"), not on a log line.
3. *Triggers and `github.event.*` in `run:`.* Answered in act 1: none.
4. *Pinned or tagged; and a narrow token does not stop reads or exfiltration.* Answered in act
   1: all pinned to commits, each pin the commit its label names; the second half is FL8.
5. *Was the `check_links.py` sentence true at the commit, and is HEAD's?* True at the commit as
   a path inside the template folder. HEAD's path is right; its "the link checker they call" is
   loose, since one of the three workflows calls it (in FL7).
6. *Six of nine, or the census's 2 of 10; what counts as "paged"?* Six of nine is right for
   pages. The census row (`RST34`) names only the two Python tests and missed four JavaScript
   tests that take the flags from the tool's own `-h` output and assert each in the page
   (`ccclose.test.js:1130-1136` at `10007829`, and the same test by title in three more). Its 10
   is the count of commands the installer links, of which nine have a page (`RST31`). So the
   delta's number is the true one. What its wording gives up: "of atelier's nine paged
   instruments" no longer shows that one linked command, `ccstatusline`, has no page at all,
   under a bullet whose rule is that an installed command ships both. At HEAD that is 13 linked
   commands and 12 pages. Added to FL3 as context, not as a new finding: the census reported it
   and nothing in this delta claimed to fix it.
7. *"The template names no scanner": grep the comments too.* **FL9, formed at reconcile.**
8. *Manifests, vendored code, install lines in skills or workflows.* Answered in act 1 (FL4).
   To the question as put: no skill installs anything; two workflows do, `ci.yml:131` (`mandoc`
   by `apt-get`) and the Python template's `pip install -e ".[dev]"`, which installs the child's
   own declared tools.
9. *Does any README row still name a retired skill?* No. A search of `README.md`,
   `docs/build/README.md`, `REPO-STANDARD.md` and `SECURITY.md` at HEAD for the six old skill
   names, `work-run` and the old command names finds nothing.
10. *Is a latent silent failure enough for the bar?* Yes. The bar's test is whether a way of
    being wrong is silent, not whether it has happened: "Either silent: that is the answer to
    question 3, and a pass is owed". `460/070` reached the same result. One correction to its
    wording and to `REVIEW.md:761-762`, which copies it: both say the test "pins only the
    workflow-level block". P02 shows it does not pin that either; it pins the block's first key.

**The author's account, screened.**

- *`5fb190dc`'s body, "it fails on the pre-fix templates":* re-driven. The test file from
  `5fb190dc` over the five workflows from its parent: exit 1, two failures, `ci-python.yml` and
  `ci-static.yml`. **Reproduces.**
- *The same body, "pins the block (not just the substring the floor tests look for)":* the
  claim FL1 answers. Better than the substring tests, and short of pinning the block.
- *The same body, "Neither job writes, comments or uploads":* true of both templates.
- *The intent record, "full tools suite green, 3443 tests":* re-run at the landing commit. The
  count reproduces exactly; "green" does not, on `main`. **FL11, formed at reconcile.**
- *The intent record, "a Sonnet worker":* **FL10, formed at reconcile.**
- *The intent record's item-7 note, written four days after this delta:* "a copy changes only
  when its file is re-copied, and no sweep step re-copies `.github/workflows/floor.yml` today.
  No child was edited." That is the author's side saying of the floor template what FL2 says of
  the CI templates. It supports FL2; it was not written about this delta's templates.
- *The census, lines 336 to 346:* it proposed a **scan** of both workflow folders for a missing
  top-level block and an unpinned `uses:`, "a line regex, no YAML parser". The delta built a unit
  test over atelier's own files. A scan in the floor registry would have run in every child; a
  unit test cannot. Whether that narrower build was a choice or a slip the records do not say.
  It bears on FL2's counsel and is left with the principal.
- *The queue pointer, "What to test hardest":* it names "that the new test's exact-block match
  cannot pass a workflow that widens a job's own permissions". So the author queued the pass
  aware that this was untested. Two observations on the pointer itself, neither a finding on the
  delta: rule 4 holds a pointer to "refs only, no evaluative account", and this line is a steer;
  and the pointer's delta is "the four commits citing `115/530`, on `main`", with no commit id,
  which `pointerscan` reports today as naming no fixed bound. The brief pinned the four ids, so
  the pass was not affected.

**Per-finding notes.**

- **FL1 (MODERATE):** stands. Corroborated by the sibling's F1 and anticipated by the author's
  own pointer. The severity reasoning is unchanged by F2, which says what act 1 said: latent,
  not live. The mirror in `REVIEW.md` and `460/070` is one sentence too strong (question 10).
- **FL2 (minor):** stands, with two supports found at reconcile: the author's item-7 note, and
  the census's proposal of a scan where a test was built.
- **FL3 (minor):** stands. Context added under question 6.
- **FL4 (minor):** stands. The census measured the same two manifests and proposed a manifest
  check; neither it nor the commit body looked at programs an instrument runs.
- **FL5 (minor):** stands; the sibling's F3 agrees on the word, and is silent on the mechanics.
- **FL6, FL7, FL8 (notes):** stand. The sibling's question 4 states FL8's point in one line.

**Findings formed at reconcile.**

**FL9 — note (formed at reconcile, from the sibling's question 7). "The template names no
scanner" is true of what runs and not of the file.**

- `REPO-STANDARD.md:124`, the delta's sentence: "The template names no scanner". The child
  template's own header: "THIS FILE NAMES NO SCANNER, AND THAT IS THE POINT" (`floor.yml:9`).
  The file's comments name four: `sizescan` twice (`:51-55`), and `secretscan`, `leakscan` and
  `linkscan` as marker and ignore-file names (`:62-64`). No executable line names one, which is
  what `test_names_no_scanner` checks and what the sentence means: the template lists no scanner
  to run. Act 1 recorded this sentence as true on the strength of that test and did not read the
  comments against it; the sibling's question caught that. V1, at the level of a word.
  *Counsel:* "lists no scanner to run".

**FL10 — note (formed at reconcile). The commits' trailers name a different model from the one
the run's records say wrote them.**

- The brief (*Spawn provenance*), the intent record ("a Sonnet worker, read by the run before
  landing") and the run's own session record (`docs/sessions/2026-11-23-1354-...`, opened at act
  2: "one Opus (`ccfleet`), the rest Sonnet", each worker's commits "landed by cherry-pick")
  agree that a Sonnet worker wrote the four commits. All four carry `Co-Authored-By: Claude
  Opus 5.5`, the orchestrator's model. Three records against the trailer: the trailer is the
  likelier one to be wrong, though I cannot prove which from the records. History is not
  rewritten, so there is nothing to fix in the commits. It is raised because the trailer is the
  attribution a later reader meets first, and because the tier that wrote a change is a fact the
  review doctrine leans on. The pass's independence does not turn on it: the barred set is
  `608d8123` "and everything it started", which covers both.

**FL11 — note (formed at reconcile). "Full tools suite green, 3443 tests" was not true of
`main` at the commit that recorded it.**

- *The claim:* the intent record, written in `a79a49ba`: "full tools suite green, 3443 tests".
- *Re-run,* 2026-12-27, in a scratch clone at `cfdae94c`, one process under `nice`: `Ran 3443
  tests`, the same count, and `FAILED (failures=3, skipped=1)`.
  - Two failures in `test_pins` are the clock, not the tree. `tools/pins.py` at that commit
    carries a bar that reads "BLOCKING since 2026-12-09"; run by hand, the report prints that
    line and exits 1 where the test expects 0. On 2026-11-23 they passed. `test_pins` at HEAD:
    65 tests, OK.
  - One failure in `test_personal_data` is real at that commit: the account name stood in a
    census record the closed list does not name. That record arrived in `9247c4b6`, which is an
    ancestor of all four of the delta's commits on `main`; its fix, `26f916ea`, came 24 minutes
    after `a79a49ba`. Checked both ways: the test fails at `a79a49ba` and passes at `26f916ea`.
- *Reading:* none of the three is in the delta's paths, and the delta broke nothing. The worker
  most likely ran its suite in its own worktree before the cherry-pick, where it was green; I
  cannot re-run that tree, since no record names its base. But the sentence was recorded on
  `main` at a commit where `main`'s suite had one red test, from another worker's landing. The
  run's own session record owns that red ("`main` went red twice ... landed without the full
  suite").
- *What decides it:* `REVIEW.md` § *Re-run every "live-proven" claim in scope*: "a check that
  ran clean mid-build may be false at the commit that recorded it". Nothing is left to fix.
  *Counsel:* a recorded suite run names the tree it ran on, by commit.

**What act 2 changes in act 1's ledgers.** E3 / A8: read "confirmed for three commits" with FL9
beside it, a word-level looseness in `10007829`. Per-commit ledger: add FL9 to `10007829`, and
FL10 to all four; FL11 belongs to `a79a49ba`'s record, not to a content commit. Re-run ledger:
add the lines below.

| line | result |
|---|---|
| test file at `5fb190dc` over the workflows at `5fb190dc^` | exit 1; 2 failures, the two CI templates. The body's claim reproduces. |
| `( cd <scratch>/clone && nice -n 10 python3 -m unittest discover -s tools -p 'test_*.py' )`, clone at `cfdae94c` | exit 1; `Ran 3443 tests in 1478.513s`; `FAILED (failures=3, skipped=1)`. See FL11. |
| `test_personal_data` at `a79a49ba`, then at `26f916ea` | fails (1 of 11), then OK |
| `test_pins` at `cfdae94c` in the clone, then at HEAD in the worktree | 2 of 43 fail (the clock), then `Ran 65 tests`, OK |
| whole `test_templates` over five widened real workflows | exit 0; `Ran 74 tests`; OK (question 1) |

**Follow-up checklist, additions (the principal's to decide).**

- [ ] FL9: the word in `REPO-STANDARD.md` and in the template's header, if he wants it exact.
- [ ] FL10: no fix possible in history; whether workers' commits should carry their own trailer.
- [ ] FL11: nothing to fix; whether a recorded suite run should name its tree.
- [ ] `REVIEW.md:761-762` and `460/070`: "pins only the workflow-level block" is too strong;
      with FL1's pointer, for `160/1880`'s subject.
- [ ] The census's proposed workflow scan (its lines 336 to 346): built as a unit test instead;
      his call whether the scan is still wanted (with FL2).

**Scratch.** The fixtures, probe scripts, fetched documentation, sweep output and the scratch
clone are deleted now that act 2 is saved. The review log is current and is the orchestrator's to
append and delete at the fold.

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-27)

The text below is the brief's `.deferred.md` sibling, verbatim, as the brief-writer wrote it. The
orchestrator (headless session `3bdba71e`, started by drain session
`6c31d9bd-5900-4cce-9a86-bbf09fc0defb`; off-tier, forms no finding) held it user-local, outside the
repo and every worktree, while the pass ran; it was never committed. It was released to the
reviewer only after act 1 was committed and landed (`d586c6d8`), and is folded here at the close so
the questions and facts the reconcile answers sit beside it. Nothing in it is a finding; the
verdict and reconcile above are the reviewer's.

# Deferred sibling — `160/1760` (held; open only after act 1 is committed)

Written 2026-11-29 UTC by an Opus 5.5 subagent worker of headless brief-writer session 8a554ca5;
neither wrote any of the delta. These are the worker's own attack angles and the facts it
measured. They are a floor, never a fence: reconcile against them, do not anchor on them.

## Facts measured by the worker (2026-11-29 UTC, HEAD `78bf586e`)

- **F1.** `WorkflowLeastPrivilegeTest.BLOCK` is `^permissions:\n  contents: read\s*$` with
  `re.M`, matched by `assertRegex` (a search, not a full parse). Probed in a Python one-liner, it
  matches all three of: a top-level block that adds `pull-requests: write` under `contents: read`;
  a correct top-level block followed by a job with `permissions: write-all`; and a file whose only
  correct block follows a commented-out `#permissions:` line. So the test pins the presence of the
  two lines, not least privilege.
- **F2.** The five workflow files (`docs/build/templates/workflows/{ci-python,ci-static,floor}.yml`,
  `.github/workflows/{ci,floor}.yml`) each carry exactly one `permissions:` block, top-level,
  `contents: read`; no job-level block exists in any of them today. So F1's gaps are latent, not
  live.
- **F3.** The template comment says a job needing more "takes its own narrower block". A job-level
  block that adds a write permission is narrower in reach (one job) and wider in grant; the word
  can be read either way.
- **F4.** Neither `actionlint` nor `zizmor` was on the worker's `PATH`.

## Seeded questions

1. **Not holding (F1).** This is the silent half the bar asks about. Does any other test (the
   floor tests the docstring calls "substring" checks) catch a widened job-level block or extra
   keys? If not, is the test's docstring ("pins the block itself") an overclaim?
2. **Reusable floor.** The child `floor.yml` template calls atelier's reusable workflow. Does the
   caller's `contents: read` bound the called workflow's signature step, which reads commit
   verification state through the API? Does that step need `contents: read` only, or more, and has
   it ever run green in a child under this block?
3. **Triggers.** Do any templates use `pull_request_target`, `workflow_run` or `issue_comment`,
   where a narrow token matters most, or interpolate `github.event.*` into `run:` scripts?
4. **Third-party actions.** Are `uses:` lines pinned to SHAs or to tags? A narrow token limits
   what a compromised action can write; it does not stop it reading the checkout or exfiltrating
   via the network.
5. **Item 2.** `docs/build/README.md` now names `tools/check_links.py`; a later commit (`763d2f31`)
   renamed how it is cited. Was the commit's sentence true at the time, and is the HEAD sentence?
6. **Item 3.** "six of atelier's nine paged instruments" pin the `--help` superset: count the
   pages under `instruments/man/` and the tests that assert the superset, at `10007829`. The
   intent record says the census counted "2 of 10"; which count is right, and what counts as
   "paged"?
7. **Item 3, floor bullet.** "The template names no scanner": grep the template `floor.yml`
   for a scanner name, including in comments (the sizescan comment `5ea78b8d` reworded is one).
8. **Item 4.** "The one exception is `instruments/browser-fetch`": sweep for `package.json`,
   `requirements*.txt`, `pyproject.toml`, `Gemfile`, vendored code and `npx`/`pip install` lines
   in skills or workflows. Does a skill or workflow install anything at run time?
9. **Item 6.** The README's skills and commands rows were rewritten by the `/atelier:` rename
   after this delta. Did that later commit update every row this delta added, or is one still
   naming a retired skill?
10. **Bar.** Given F2 (no job-level block exists), is the silent not-holding failure only latent,
    and does a latent silent failure meet the bar's "either silent answers question 3"? Reconcile
    against `460/070`'s judgement.

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

The reviewer's running log, appended verbatim by the orchestrator at the fold; any form-only fix a
gate needed is said here. The file it was kept in, outside the repo, is deleted. One form-only
fix: in entry B11d the relative word "today" is replaced by the day the reviewer ran that check,
2026-12-27 UTC, because `datescan` blocks a relative time word; no other word is changed.

# Review log — atelier 160/1760 (cold pass, reviewer's running record)

Reviewer: claude-fable-5-2 (Fable 5.2), a subagent of headless orchestrator session 3bdba71e.
Worktree: <WORKTREE>. HEAD at start: 706d66c2e479a35d8bd0737f8212fb5136c3957b.
Brief: docs/reviews/2026-11-29-2000-slice-6-corrections-and-template-permissions-cold.md
All times UTC. Paths relative to the worktree unless stated.

## Act 1

### Start-up (2026-12-27T17:31Z)

- C0.1 `date -u` -> 2026-12-27T17:31:38Z. `git status --short` -> clean. `git log --oneline -3` ->
  706d66c2, 2cfcc7c9, 0d0fa709 (subjects only; no body read).
- C0.2 Read the brief whole (295 lines). Session-log step of the read order skipped. Did not open
  README/00-APEX as onramp reading before the brief; README.md is part of the delta and is read
  below as the delta.
- C0.3 Read docs/method/REVIEW.md whole (1139 lines). DISCLOSURE: lines 758-763 of REVIEW.md
  (§ "A narrowing is judged both ways it can be wrong", Grounding) name this very item and carry a
  judgement of it from the barred 460/070: "the not-holding way is silent (the test pins the
  workflow-level block, and a job's own `permissions:` can widen it)". That sentence reached me
  through required reading before my own findings. It points at the job-level widening class,
  which the brief's lens 2 also names as a scratch probe. Recorded as exposure; any finding on
  that class is marked as not independently originated.
- C0.4 `uptime` -> load averages 26.97 22.27 20.34 (several passes live). Suites run under
  `nice -n 10`, one at a time.
- C0.5 `git merge-base --is-ancestor cfdae94c HEAD; echo $?` -> 0. The tree holds the delta.
- C0.6 `python3 --version` -> Python 3.14.6.

### The delta, read body-free (2026-12-27, after C0)

- C1.1 `python3 tools/coldsweep.py --root <WORKTREE> --commit 5fb190dc` -> exit 0; 3 files, +35;
  body not printed; 0 board files, 0 barred files touched.
- C1.2 same, `--commit 10007829` -> exit 0; 2 files, +16 -12; body not printed.
- C1.3 same, `--commit f677e8cf` -> exit 0; 1 file, +5 -3; body not printed.
- C1.4 same, `--commit cfdae94c` -> exit 0; 1 file, +16 -6; body not printed.
- a79a49ba not read (the brief bars it).

### My own load-bearing assumptions (lens 1), named before any probe

Written after reading the four diffs and before reading any other file or running any test.
The brief's E1-E5 and lens questions were already read (reading is atomic); these are mine,
and where one coincides with the brief's it is marked (=E#).

- A1. A workflow's effective token grant is what its top-level `permissions:` block says. False
  wherever a job carries its own block (replaces the top level) or calls a reusable workflow.
  (overlaps E2; see disclosure C0.3)
- A2. The regex `^permissions:\n  contents: read\s*$` (re.M) matches only a top-level block whose
  ONLY key is `contents: read`. Suspect: under re.M `$` matches at any line end, so further keys
  on following lines may pass; a column-0 `permissions:` inside a block scalar may pass.
- A3. `glob("*.yml")` over two folders is "every workflow a child copies, and every one atelier
  runs". Suspect: `.yaml`, sub-folders, workflow text a skill writes inline, composite actions.
- A4. `contents: read` is enough for every job the templates and the reusable floor run (=E1),
  including any step that calls the GitHub API (visibility, signatures).
- A5. The comment's advice ("its own narrower block, not a wider top level") describes what
  GitHub does with a job-level block.
- A6. The docstring's history claim holds: before the commit the two templates had no block, and
  "the floor tests above only look for the substring".
- A7. A reusable workflow called from a `contents: read` caller cannot hold more than the caller.
- A8. Each restated sentence in the four documents is true at its commit and at HEAD (=E3).
- A9. "third-party dependency" in SECURITY.md covers everything a reader would count: Python and
  Node manifests, vendored code, pip/npm/brew installs done by a script or a workflow, and the
  third-party actions the workflows `uses:` (=E4, widened).
- A10. The triggers do not hand a fork's code a write token or secrets (`pull_request_target`,
  `workflow_run`), and no `run:` step interpolates attacker-controlled `github.event` text.
- A11. The claim that a child "ran on the repository's default token" matters: what that default
  is depends on a repo/org setting, so the size of the hole closed varies by child.

### Files read whole (2026-12-27, between 17:32Z and 17:49Z)

- C2.1 docs/build/templates/workflows/ci-python.yml (74 lines), ci-static.yml (33), floor.yml (100),
  at HEAD. Block at ci-python.yml:22-25, ci-static.yml:15-18, floor.yml:84-87. Triggers: push,
  pull_request, workflow_dispatch in all three; no `pull_request_target`, no `workflow_run`.
  Actions: `actions/checkout@11d5960a...  # v4`, `actions/setup-python@a26af69b...  # v5`
  (40-hex pins). floor.yml:96 `uses: mike548141/atelier/.github/workflows/floor.yml@main`.
- C2.2 .github/workflows/floor.yml (226 lines) and ci.yml (243 lines) at HEAD. Top-level block at
  floor.yml:71-72 and ci.yml:50-51; no job-level `permissions:` in either. `${{ }}` in `run:`:
  only `github.repository` (floor.yml:224, ci.yml:241); `inputs.sign-boundary` goes through `env`.
- C2.3 tools/test_templates.py whole (1026 lines). The class under review is at :420-442.
  "The floor tests above" = ChildFloorWorkflowTest.test_least_privilege (:153-155, `assertIn
  "contents: read"`) and ReusableFloorWorkflowTest.test_least_privilege (:255-256, same). The
  docstring's "only look for the substring" is true of both.
- C2.4 `find <WORKTREE> -name '*.yml' -o -name '*.yaml'` (outside .git) -> exactly five files:
  the three templates and atelier's two workflows. No `.yaml`, no composite `action.yml`.

### Re-run lines (2026-12-27, about 17:34Z; `uptime` then: load 17.44 20.40 19.81)

- R1 `( cd <WORKTREE>/tools && nice -n 10 python3 -m unittest
  test_templates.WorkflowLeastPrivilegeTest -v )` -> exit 0; `Ran 2 tests`, `OK`; both tests
  named. Matches the brief's observation.
- R2 `( cd <WORKTREE>/tools && nice -n 10 python3 -m unittest test_templates )` -> exit 0;
  `Ran 74 tests in 12.512s`, `OK`. The brief observed 58 at 78bf586e; HEAD is 706d66c2 and the
  module has grown (TrustListPinResolutionTest and others). Count differs, result agrees.
- `git status --short` after both -> clean.

### Tools the brief names for the live proof

- T1 `command -v actionlint zizmor yamllint` -> none found; nothing under the package manager's
  bin either. NOT RUN: neither is installed, and the brief conditions the run on availability.
  I did not install one: fetching and running a third-party binary on the principal's machine is
  not a reviewer's call. Stand-in: PyYAML 6.0.3 (already on the system python) to parse every
  workflow and compute each job's effective grant, plus a hand read against the classes those
  linters check (see S-lens entries).

### GitHub's permission model, checked from the public docs (2026-12-27)

Fetched as markdown with curl from docs.github.com/api/article/body into scratch (deleted at the
end); quoted by file and line of the fetched copy.

- G1 workflow-syntax, `permissions` (:757) and `jobs.<job_id>.permissions`: "If you specify the
  access for any of these permissions, all of those that are not specified are set to `none`."
- G2 workflow-syntax :843 "How permissions are calculated for a workflow job": "The permissions
  for the `GITHUB_TOKEN` are initially set to the default setting for the enterprise,
  organization, or repository. ... The permissions are then adjusted based on any configuration
  within the workflow file, first at the workflow level and then at the job level. Finally, if
  the workflow was triggered by a pull request event other than `pull_request_target` from a
  forked repository, and the **Send write tokens to workflows from pull requests** setting is not
  selected, the permissions are adjusted to change any write permissions to read only."
- G3 workflow-syntax :751: "When you add the `permissions` key within a specific job, all actions
  and run commands within that job that use the `GITHUB_TOKEN` gain the access rights you
  specify." (job-level sets that job's grant; it is not capped by the workflow level)
- G4 workflow-syntax :753: "When a workflow is triggered by the `pull_request_target` event, the
  `GITHUB_TOKEN` is granted read/write repository permission, even when it is triggered from a
  public fork."
- G5 reusing-workflow-configurations :70-71: "If `jobs.<job_id>.permissions` is not specified in
  the calling job, the called workflow will have the default permissions for the `GITHUB_TOKEN`."
  and "The `GITHUB_TOKEN` permissions passed from the caller workflow can be only downgraded (not
  elevated) by the called workflow." :91: "`GITHUB_TOKEN` permissions can only be the same or more
  restrictive in nested workflows."
- G6 workflow-syntax :7: "Workflow files use YAML syntax, and must have either a `.yml` or `.yaml`
  file extension."
- G7 secure-use :116: "Pin actions to a full-length commit SHA"; :50 intermediate environment
  variable for untrusted input; :88-100 `pull_request_target` / `workflow_run` cautions.
- The brief's summary of the model (top level sets every job's default; a job block replaces it;
  a called workflow cannot exceed its caller) agrees with G1-G5.

### Scratch probes of WorkflowLeastPrivilegeTest (lens 2, E2, A1-A3)

Method: `<scratch>/r1760/probe/code/probe.py`. For each fixture it builds a scratch root holding
a copy of tools/test_templates.py, the three real templates, and the fixture as the only file in
`.github/workflows/`, then runs the REAL method
`test_templates.WorkflowLeastPrivilegeTest.test_every_atelier_workflow_declares_it` with
`python3 -B -m unittest`. Beside it, PyYAML parses the fixture and the script computes each
job's effective grant by G1-G3. "exact" = contents:read only.

| id | fixture | real test | effective grant (documented model) |
|---|---|---|---|
| P01 | the exact block (control) | PASS | exact |
| P02 | top level: contents: read, then issues/pull-requests/id-token: write | PASS | WIDER id-token:write, issues:write, pull-requests:write |
| P03 | top level: issues: write BEFORE contents: read | FAIL | WIDER issues:write |
| P04 | compliant top level + job `permissions: write-all` | PASS | WIDER *:write |
| P05 | compliant top level + job block contents: write, packages: write | PASS | WIDER contents:write, packages:write |
| P06 | block only inside `#` comments | FAIL | repo default |
| P07 | block only inside a `run:` heredoc (indented) | FAIL | repo default |
| P08 | block nested under `on:` | FAIL | repo default |
| P09 | compliant block, then a second top-level `permissions: write-all` | PASS | PyYAML: last key wins = *:write (whether GitHub rejects a duplicate key: not tested, needs a live run) |
| P10 | contents: read, blank line, then `  actions: write` | PASS | WIDER actions:write |
| P11 | compliant top level + calling job with `permissions: write-all`, `secrets: inherit` | PASS | WIDER *:write |
| P12 | compliant block under `on: pull_request_target` | PASS | exact (but G4 trigger class) |
| P13 | no block | FAIL | repo default |
| P14 | `permissions: {}` (narrower) | FAIL | none |
| P15 | `permissions: {contents: read}` (flow form) | FAIL | exact |
| P16 | `contents: read  # checkout` (trailing comment) | FAIL | exact |
| P17 | `permissions: read-all` | FAIL | WIDER *:read |
| P18 | the exact block with CRLF endings | PASS | exact |
| P20 | `contents: read-all` (invalid value) | FAIL | n/a |
| P21 | exact block at 4-space indent | FAIL | exact |
| P22 | no block in document 1; block in a second YAML document | PASS | repo default (multi-document workflow: GitHub's handling not tested) |

Second run, the real class against a scratch root with atelier's real five files plus edits:

- Q0 baseline, real files only -> `Ran 2 tests`, OK.
- Q1 `release.yaml` carrying `permissions: write-all` added to BOTH folders beside the real `.yml`
  files -> exit 0, `Ran 2 tests`, OK. `glob("*.yml")` never reads it (G6: GitHub runs `.yaml`).
- Q2 two new TEMPLATES: `release.yml` (P02) and `publish.yml` (P05) -> exit 0, OK.
- Q3 the real `ci-python.yml` with `permissions: write-all` on its `test` job, and the real child
  `floor.yml` with `permissions: write-all` + `secrets: inherit` on its calling job; ran
  WorkflowLeastPrivilegeTest and ChildFloorWorkflowTest -> exit 0, `Ran 10 tests`, OK.
- Q4 control: block deleted from the real `ci-static.yml` -> exit 1, FAIL on subTest
  template='ci-static.yml'. The test does catch the defect it was written for.
- Q5 control: one template removed -> exit 1, "2 not greater than or equal to 3".

Reading: the regex is `^permissions:\n  contents: read\s*$` with re.M. `\s*$` is satisfied at
the end of the `contents: read` line whatever follows, so keys after it are not seen (P02, P10);
nothing looks below top level (P04, P05, P11, Q3); `*.yml` is the whole file set (Q1). In the
other direction it refuses four correct or tighter spellings (P14, P15, P16, P21): loud.

### The five real workflows, parsed (A1, A6, lens 4)

- W1 PyYAML over `git show <rev>:<file>` for the five files at `5fb190dc^`, `5fb190dc`, HEAD:
  - `5fb190dc^`: ci-python.yml top=ABSENT, ci-static.yml top=ABSENT; floor template, ci.yml and
    the reusable floor.yml top={contents: read}. The docstring's history claim holds.
  - `5fb190dc` and HEAD: all five top={contents: read}; no job-level `permissions:` anywhere.
  - Triggers: templates and ci.yml `push, pull_request, workflow_dispatch`; reusable floor
    `workflow_call`. No `pull_request_target`, `workflow_run`, `issue_comment`.
  - `uses:` refs: every action 40-hex pinned; the one non-SHA ref is the child floor's
    `mike548141/atelier/.github/workflows/floor.yml@main` (by design, ADR 0008).
  - Expressions: `matrix.python-version` (name/with), `github.ref` (concurrency),
    `github.repository` inline in `run:` (floor.yml:224, ci.yml:241), `github.token` in a
    step-level `env:`, `inputs.sign-boundary` through `env:`, `inputs.atelier-ref` in `with:`.
    No `github.event.*` or `github.head_ref` in any `run:`.
- W2 Pinned SHAs against their labels, `gh api repos/actions/<r>/compare/<sha>...<tag>` and
  `.../commits/<tag>` (public, read-only): checkout 11d5960a = v4, setup-python a26af69b = v5,
  checkout fbc6f399 = v5, setup-python ece7cb06 = v6, setup-node 49933ea5 = v4; all five
  `identical 0 0`. No impostor commit. (Templates sit one major behind atelier's own workflows.)

### Live reads (read-only; fields allowlisted; nothing kept on disk)

- LV1 `gh run list -R mike548141/atelier --workflow ci.yml --status success --limit 3` -> three
  green push runs on 2026-12-27. `gh run view <latest green> --log | grep -A6 "GITHUB_TOKEN
  Permissions"` -> `Contents: read`, `Metadata: read`. Count of "not GitHub-verified (got:
  error)" in that log: 0.
- LV2 `gh api repos/mike548141/atelier/actions/permissions/workflow --jq
  .default_workflow_permissions` -> `read`.
- LV3 Children, counts only (script `<scratch>/r1760/probe/code/estate.py`; a child = a sibling
  of atelier's primary checkout whose committed CLAUDE.md carries an `atelier@<sha>` pin; files
  read with `git show HEAD:<path>`, so each child's checked-out branch tip):
  - 25 children; all 25 have a workflow; 46 workflow files; none named `.yaml`.
  - 25 floor callers: all 25 top level exactly `contents: read`.
  - 21 other workflows: 17 exactly `contents: read`; 2 with NO top-level block; 2 whose top
    level carries a write scope. 1 file has a job-level block, and it grants a write scope.
  - Files the test's regex would pass: 42; of those, parsed top level not exactly
    `contents: read`: 0.
  - `uses:` lines (non-local): 92 = 25 floor@main + 18 pinned to a 40-hex SHA + 49 not
    SHA-pinned.
  - No file triggered by `pull_request_target`, `workflow_run` or `issue_comment`.
- LV4 Children's repository default for the token (`estate_default.py`; `gh api
  repos/<slug>/actions/permissions/workflow`, one field): 22 `read`, 3 `write`. Both children
  with a no-block workflow have default `read`.
- LV5 Six children's latest green runs (`estate_runs.py`; logs read in memory): 5 private + 1
  public floor caller, each called job's token = `Contents: read, Metadata: read`; 3 private
  children's other workflow the same; 0 "got: error" warnings. (Whether any commit was deferred
  to the server plane in those runs was not established, so the 0 may be vacuous.)
  A7 confirmed live: the caller's top-level block is what the called floor job runs with.
- LV6 E1 live (`estate_e1.py`): copies of `ci-static.yml` with the exact block: 4 children; 32
  of their recent completed runs read, all `push`, all `success`. Copies of `ci-python.yml`: 1
  child, and its copy has NO top-level block. No run of `ci-python.yml` WITH the block exists in
  the estate, and no `pull_request` or `workflow_dispatch` run of either was found.
- LV7 REST docs, "Get a commit": "You must have read access for the repository to use this
  endpoint." (fetched copy). The floor's `gh api repos/<repo>/commits/<sha>` needs no more than
  `contents: read`.

### OWASP Top 10 CI/CD Security Risks (fetched 2026-12-27 from owasp.org, redirected to
owasp.github.io; pages read from scratch copies)

- O1 Index lists CICD-SEC-1 .. CICD-SEC-10; -5 is "Insufficient PBAC (Pipeline-Based Access
  Controls)", -8 "Ungoverned Usage of 3rd Party Services", -3 "Dependency Chain Abuse", -4
  "Poisoned Pipeline Execution (PPE)". The brief's two names match the catalogue.
- O2 SEC-5 recommendations read: scope secrets per pipeline and step; least privilege for the
  job; "Where possible, refrain from granting unlimited access towards the internet to build
  nodes"; installation scripts in a context without secrets.
- O3 SEC-8: least privilege for each third party; third parties in the build "inside a scoped
  context with limited access to secrets and code".
- O4 SEC-4: pipelines from forks; "Each pipeline should only have access to the credentials it
  needs". SEC-3: avoid pulling latest; lock versions; checksum verification.

### Document claims re-driven

- D1 `git ls-tree -r --name-only <rev> docs/build/templates` at 10007829 and HEAD: 24 files, the
  same set at both. Every file is named by a term in docs/build/README.md:22-31. The README's
  list equals the tree at the commit and at HEAD.
- D2 "six of atelier's nine paged instruments" at 10007829: `instruments/man/` holds 9 pages.
  Superset assertions ("every flag --help prints appears in the man page" / "flags in --help but
  absent from man"), counted per test file at that commit: ccrepo 1, ccarchive 1, cctranscript 1,
  ccclose 1, test_ccapple 1, test_ccfleet 1; cclive 0, ccopen 0, ccmail 0. Six of nine, and the
  six named are the six. TRUE at the commit.
- D3 Same sentence at HEAD (REPO-STANDARD.md:288-290) reads "eight of atelier's eleven paged
  instruments". `ls instruments/man | wc -l` -> 12 (ccgrab.1 added by f019f76d, 2026-12-15).
  The eight named do carry the assertion (ccci and cclimitwatch added to the list). ccgrab's
  test (ccgrab.test.js:570-577) checks a hand-written list of seven options, not every flag
  `--help` prints. So HEAD is eight of TWELVE. `git log -S"paged instruments"` shows the sentence
  form arrived in 10007829.
- D4 README.md at cfdae94c: `git ls-tree --name-only cfdae94c skills/ commands/ .claude-plugin/`
  -> six skill folders (create-repo, fleet-sweep, queue-run, review-brief, review-drain,
  session-onramp), four commands (fleet-pins, install-hook, scan, worktree), plugin.json and
  marketplace.json. Each README sentence on them true at the commit. STORAGE line checked
  against docs/method/STORAGE.md:10-28: true. At HEAD the rows were rewritten by later commits
  ("six subjects ... nineteen actions"); counted at HEAD: fleet 4, repo 3, review 3, session 3,
  work 2, worktree 4 = 19. `commands/` is gone at HEAD and so is its row.
- D5 Status paragraph ("The `method/` and `build/` layers are written and in use"): docs/build/
  README.md:36-42 lists one doc "Still owed". The paragraph sends the reader to ROADMAP for what
  is open. Checked, not raised.
- D6 SECURITY.md (E4). Manifests: `git ls-files | grep` for requirements/constraints/package.json/
  pyproject/lockfiles/vendor dirs at HEAD and `git ls-tree -r f677e8cf` -> only
  instruments/browser-fetch/requirements.txt and constraints.txt. requirements.txt pins
  `mcp==1.28.1` and `playwright==1.61.0`; constraints.txt holds `cryptography<46`. Import scan
  (`<scratch>/r1760/probe/code/imports.py`, ast over 143 tracked Python files, regex over 25 JS
  files): the only non-stdlib imports are `mcp` and `playwright`, both in browser-fetch/server.py;
  every JS `require`/`import` is `node:` or relative. External programs run: `execFileSync
  ('ccusage', ...)` in instruments/ccrepo:979 (default path; `--no-reconcile` skips it; at
  f677e8cf line 1020); instruments/ccstatusline:34 `jq` (required) and :48-50 `ccusage`;
  ci.yml:131 `sudo apt-get install -y -qq mandoc`; browser-fetch/setup:20-26 upgrades pip,
  installs the two pins with their unpinned transitive closure, and downloads three browser
  engines. ADR 0006 :75-112 is the 2026-07-12 addendum and says what SECURITY.md cites it for.
- D7 REPO-STANDARD floor bullet (:119-129) against the template and the reusable workflow: thin
  caller (floor.yml:94-100), reusable floor checks atelier out (:91-97) and runs
  `floor.py --plane ci --root repo` (:134); triggers push + PR; `test_names_no_scanner` pins "names
  no scanner". TRUE. `sign-boundary` is a repo decision the template keeps in the workflow
  (floor.yml:97-100); `grep -n -i "sign.boundary|atelier-ref" tools/floor.py` -> none, so
  `.atelier-floor.json` has no key for it. REPO-STANDARD.md:130-131 says that file is "the only
  place it decides it" and the template's header (:20-21) says "not here".
- D8 skills/repo/create.md whole (331 lines). Step 3 seeds from the templates by type; step 6
  copies `.githooks/pre-commit`, `pre-merge-commit`, `commit-msg` from `$SRC/.githooks/`, which
  is outside docs/build/templates. `check_links.py` is not named in the skill. REPO-STANDARD's
  file set (:59-155) lists no `.githooks/`, and lists `.atelier-floor.json`, which has no template.
- D9 skills/fleet/worker-prompt.md:11 (pin bump) re-copies the floor block in CLAUDE.md only;
  sweep.md:119-123 has a model write a digest of `docs/method docs/build/templates` changes as
  "child obligations". No registry check reads a child's workflow permissions:
  `grep -n "permissions" tools/floor.py` was not needed, the registry's scanners are tree
  scanners and none parses workflows (tools/README.md roster read at :1-12, Supply chain
  :216-270).
- D10 floor.py:3196-3232 visibility check: unauthenticated GET unless `GITHUB_TOKEN` is in env
  (the workflow sets none for that step); falls back to the event payload. Needs no token scope.
  Checked for E1/A4, not raised.

### Exposure disclosures (rule 2)

- X1 REVIEW.md:758-763, see C0.3.
- X2 A hand-written `git ls-tree -r --name-only 10007829 | grep -E "check_links|linkscan"`
  printed FILE NAMES (no contents) under barred paths: two files in docs/reviews, three in
  docs/sessions, four board items (one under 160). Titles only; nothing opened. I should have
  scoped the listing to docs/build; later listings were scoped.
- X3 The brief's coldsweep (exit 0; 124 hits over 942 files; 1207 files excluded) printed
  one-line hits from two census records the brief does not bar and one board item:
  `docs/method/census/2026-11-23-1813-...:494` ("made `SECURITY.md`'s "takes no third-party
  dependencies" either true or"), `...-1836-...:583` ("not SHA-pinned and workflows with no
  `permissions:` (`TPL7`, `TPL8`: 2 of 5"), `...-1559-...:211` (the PRI20 row naming the old
  substring test), and `docs/roadmap/020-.../220-...:137`. Each is a census fragment naming the
  defect the delta fixes; none judges the fix. None was opened beyond the hit line.
- X4 CHANGELOG.md hits at :3394, :6170, :7015, :7182 were seen as sweep lines only; the
  CHANGELOG was not opened.
- X5 ADR 0008's Evidence section (:168-171) names one child repo. Seen while reading the ADR;
  out of this delta; not repeated anywhere in the review.

### /security-review

- SR1 Not run; discharged by grounds. It reads the session's pending diff. This worktree is a
  clean detached HEAD, so there is no pending diff to read, and a branch-against-main reading
  would hand me other passes' review records, which rule 2 bars. The YAML and the test were read
  by hand against the classes the linters check (W1, W2, the probe table).

- Clock check: `date -u` -> 2026-12-27T17:49:12Z after the entries above. Section headings give
  order, not minute; only C0.1 and this line are clock readings.

### More checks before writing (after the clock check)

- D11 `python3 tools/checklist.py --root <WORKTREE> --brief <the brief> --commit 5fb190dc --commit
  10007829 --commit f677e8cf --commit cfdae94c` -> exit 0; "7 shared · 0 of 0 local · 4 section(s)
  from the brief". No repo-local checklist line exists. Worked through as V1-V7 in the verdict.
- D12 Later commits read body-free with `coldsweep --commit <sha> --path <each of the delta's
  seven files>`: 763d2f31 (build README: "the link checker they call,
  `templates/tools/check_links.py`"), 5ea78b8d (adds TemplateSetCarriesNoFutureDateTest; the
  class under review untouched), c2c772f2, 4922b436, dae1786d, 10b32435, 3620c908 (README rows
  renamed and restructured). None changes the delta's substance.
- D13 `git log -G"of atelier's [a-z]+ paged instruments" -- docs/build/REPO-STANDARD.md` ->
  10007829, 8a8b8082 (2026-12-01), 5770b2cc (2026-12-06). f019f76d (2026-12-15, adds ccgrab.1)
  is not in the list: the sentence was not updated for the twelfth page.
- D14 `grep -n -E "permissions:|\.github/workflows|contents: read"` over non-test tools/*.py ->
  no `permissions:` anywhere; workflow paths only in blockscan, floorfleet, pathscan, signfleet,
  publishscan. `floor.py --list --plane ci` -> 22 names, none a workflow check.
- D15 `grep` of skills/*/*.md for inline workflow YAML -> none; only create.md's three path
  mentions. floorfleet.py:2107-2112 holds a caller snippet as a selftest fixture.
- D16 docs/method/PRINCIPLES.md:214-216 is the least-privilege rule's home ("Secrets and
  privileges are the smallest set the task needs").
- D17 ADOPT.md:203-206: "they can leave that file out, or name a commit in it" (one edit; the
  template header says two). Outside the delta; listed in the verdict as seen, not judged.

### Candidate findings, evidence and deciding criterion

- FL1 MODERATE. Evidence P02, P10, P04, P05, P11, Q1, Q2, Q3; controls P13, Q4, Q5, P03.
  Criterion: REVIEW.md § "A narrowing is judged both ways it can be wrong" (not holding is
  silent); V1 on the docstring at test_templates.py:421-426. Severity reasoning: nothing in the
  tree is wider than it says (W1) and the test still catches the absent block (Q4), so not MAJOR;
  the gate passes four demonstrated widenings, so not minor.
- FL2 minor. Evidence LV3, LV4, LV6, D9, D14. Criterion: lens 3; REVIEW.md "grows with use".
- FL3 minor. Evidence D2, D3, D13. Criterion: V1 at HEAD, V4.
- FL4 minor. Evidence D6. Criterion: V1; E4.
- FL5 minor. Evidence G1, G2, G3. Criterion: V5 against the platform model.
- FL6 note. Evidence D7. Criterion: V5.
- FL7 note. Evidence D1, D8, D12. Criterion: V4; E5.
- FL8 note. Evidence O2, O4, ci-python.yml:46, floor.yml:89 (`fetch-depth: 0`),
  tools/README.md:266-270. Criterion: lens 4 at design altitude. No change asked.

### Checked and not raised

- README Status paragraph (D5); README storage line (D4); `tools/check_links.py` at the commit
  (D1); floor visibility check (D10); action pins (W2); CRLF (P18); suite count 58 vs 74 (R2);
  ADR 0008 naming a child (X5); the `.yaml` class has no instance in the tree or the children
  (C2.4, LV3); `github.repository` inline in two `run:` steps, reasoned in the file's own
  comment (W1).

### Gate checks on the act-1 text (the orchestrator commits; these are so its commit is not
blocked)

- K1 Width: no line of act 1 over 100 columns outside tables (the nine over-100 lines in the
  file are in the brief's own first 266 lines).
- K2 `( cd <WORKTREE> && nice -n 10 python3 -B tools/floor.py --plane ci --root . )` -> exit 0;
  reviewscan, datescan, linkscan, conflictscan enforced and green with the file modified.
- K3 `python3 -B tools/leakscan.py --require-terms <the brief>` -> exit 0, 0 findings;
  `secretscan` 0 findings; `pdlistscan` clean.
- X6 (exposure) K2's output printed one pointerscan line naming this pass's own queue pointer
  under `160` with a grammar note on its line 1 ("its delta names no recognised fixed bound").
  A scanner's message, not the item's text; the item was not opened.

### Act 1 saved

- Act 1 appended to the brief below a `---` divider and the Status line updated, 2026-12-27T17:57:43Z.
  Verdict: Sound with findings. 0 MAJOR, 1 MODERATE, 4 minor, 3 notes (FL1-FL8).
  `git status --short` -> only the brief file modified. Nothing staged, nothing committed.
- Scratch kept until act 2 is saved: fixtures, probe scripts, fetched docs, sweep output.

## Act 2

### Release (2026-12-27T17:59Z)

- B0.1 Release message received from the orchestrator (quoted in the verdict's provenance). It
  names act 1 as committed on the mainline at d586c6d8.
- B0.2 `git log --oneline -3` in <WORKTREE> -> d586c6d8 "reviews: act 1 of the 160/1760 cold
  pass, before the held sibling opens" at HEAD; `git show --stat d586c6d8` -> 1 file, 536
  insertions, 1 deletion, the same figures as my uncommitted diff; `git status --short` clean;
  `git diff d586c6d8 -- <the brief>` empty. Act 1 is committed unrevised.
- B0.3 Only now opened: <HELD_COPY> (3964 bytes).

### Records opened at act 2, in this order

- B1 <HELD_COPY> whole (54 lines): 4 facts (F1-F4), 10 questions.
- B2 Commit bodies, `git show -s --format='%h %an %ad%n%s%n%n%b'` for 5fb190dc, 10007829,
  f677e8cf, cfdae94c, a79a49ba. Recorded claims found: 5fb190dc "it fails on the pre-fix
  templates"; "pins the block (not just the substring the floor tests look for)"; "Neither job
  writes, comments or uploads". All five carry `Co-Authored-By: Claude Opus 5.5`.
- B3 The queue pointer `160/1760` whole. Its "What to test hardest" names "that the new test's
  exact-block match cannot pass a workflow that widens a job's own permissions".
- B4 The intent record `115/530` whole. Recorded claims: "a Sonnet worker, read by the run
  before landing; full tools suite green, 3443 tests"; "the census's "2 of 10" did not match
  the tree". Its item-7 note: "no sweep step re-copies `.github/workflows/floor.yml` today".
- B5 `460/070` whole; `460/040` lines 1-60 (it lists 1760 under "Can't tell").
- B6 The census record: rows RST31, RST34, TPL7, TPL8 and lines 334-348, 362-368, 384-390,
  430-440. RST34 counts "2 of the 10 tools" and names only the two Python tests; RST31 says 10
  CLIs are linked onto PATH, 9 have a page, `ccstatusline` has none. Lines 336-346 propose a
  SCAN of `.github/workflows/*.yml` and the templates for a missing top-level block and
  unpinned `uses:` ("Cheap: a line regex, no YAML parser"). TPL8 notes the templates' pins lag.
- Not opened even now: the session log, other prior verdicts, the rest of the `160` section.

### Act-2 checks

- B7 (V2, the commit body's proof) Scratch root: test file from `git show 5fb190dc:tools/
  test_templates.py`, the five workflows from `5fb190dc^`; `python3 -B -m unittest
  test_templates.WorkflowLeastPrivilegeTest` -> exit 1, 2 failures, subTests
  template='ci-python.yml' and template='ci-static.yml'. "It fails on the pre-fix templates"
  REPRODUCES.
- B8 (sibling Q7) `grep -n -o -E "\b[a-z]+scan\b(\.py)?|\.[a-z]+scanignore"` over the child
  floor template -> sizescan x2, secretscan, leakscan, linkscan, and the three ignore-file
  names, all in comment lines; no non-comment line names a scanner.
- B9 (sibling Q9) `grep -n -E "session-onramp|review-brief|queue-run|create-repo|fleet-sweep|
  review-drain|work-run|install-hook|fleet-pins|/atelier:scan\b"` over README.md,
  docs/build/README.md, docs/build/REPO-STANDARD.md, SECURITY.md at HEAD -> no hit.
- B10 (sibling Q6) `git show 10007829:instruments/ccclose.test.js` :1130-1136: the flags are
  taken from the tool's own `-h` output (`help.match(/--[\w-]+/g)`) and each is asserted in the
  page. The four JS tests carry that test by the same title; the census row names only the two
  Python tests. Six of nine holds; the census's 2 is an undercount and its 10 is the count of
  CLIs linked onto PATH, one of which has no page.
- B11 (V2, the intent record's proof) Scratch clone of <WORKTREE> at `cfdae94c` (58 test files
  under tools/). `uptime` before: load 10.60 12.05 14.00. Started 2026-12-27T18:01:21Z:
  `( cd <scratch>/clone && PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 -m unittest discover
  -s tools -p 'test_*.py' )`. Result recorded below when it ends.
- B11a The first run of B11 hit the harness's foreground limit at 600 s and was moved to the
  background, where it would have been stopped after a further 10 minutes. At about 12 minutes
  it had printed roughly 1164 progress marks with no F or E. I stopped it myself (the harness's
  task stop, by task id; the process list then showed none) and kept its partial output aside.
  It is not a result.
- B11b Restarted 2026-12-27T18:13:48Z, the same command, as a background task with a 90-minute limit. One
  suite at a time: nothing else heavy runs until it ends.
- B12 `git ls-files -s instruments` at HEAD, mode 100755, top level: 13 commands and the
  installer. `ls instruments/man` -> 12 pages. `ccstatusline` has none (the census's RST31
  says the same of the commit: 10 linked, 9 paged).
- B13 The child floor template's comments: sizescan at :51 and :55; `secretscan:allow:`,
  `leakscan:allow:`, `linkscan:allow:` at :62; the three ignore-file names at :63-64.
- B14 `grep -l -E "\"workflows\"|'workflows'|workflows/" tools/test_*.py` and a read of each
  hit: test_floorfleet, test_linkscan, test_leakscan, test_publishscan, test_signfleet write
  their own fixture workflows; only tools/test_templates.py (:101-102, :431, :438, :456) reads
  atelier's real workflow files. So sibling Q1 turns on that one module; run B15 after B11b.
- B16 (FL10) Opened at act 2: `grep -l 608d8123 docs/sessions/*.md` -> three files; read
  `docs/sessions/2026-11-23-1354-queue-run-census-and-scanner-deferments.md` lines 1-12, 46-58,
  76-92 only. :3-9: the session is Opus 5.5, an orchestrator; workers "landed by cherry-pick";
  "one Opus (`ccfleet`), the rest Sonnet (triage, eight census and defect workers, ...)".
  :81-83: two earlier landings went without the full suite; "From the third defect wave on,
  workers ran the full suite." The four commits' trailers say `Claude Opus 5.5` (B2).
- B11b result. Started 2026-12-27T18:13:48Z, ended 2026-12-27T18:38:28Z. Exit 1. `Ran 3443 tests in 1478.513s`;
  `FAILED (failures=3, skipped=1)`. The count equals the intent record's 3443. Failures:
  - `test_personal_data.RegisterMatchesTreeTest.test_every_holder_of_a_listed_string_is_a_named_place`:
    PD1 stands in `docs/method/census/2026-11-23-1813-decisions-skills-commands-plugin.md`.
  - `test_pins.PublishedMainlineReference.test_default_fetches_and_measures_against_origin_main`
    and `test_pins.RealRepos.test_report_exit_codes`: `pins.py` returned 1 where 0 was expected.
- B11c Classifying the personal-data failure. `git log --diff-filter=A` for that census file ->
  9247c4b6 (author time 2026-11-24T07:24+13:00). `git merge-base --is-ancestor 9247c4b6
  5fb190dc` -> 0, and of cfdae94c -> 0: on main the census file precedes the delta (the delta's
  commits were cherry-picked on after it; their author times are earlier, 06:50-06:52). The fix
  is 26f916ea (07:53:58+13:00); `--is-ancestor 26f916ea cfdae94c` -> 1; `--is-ancestor cfdae94c
  26f916ea` -> 0. a79a49ba, which wrote the "green" sentence, is 07:29:18+13:00, between them.
  Clone at a79a49ba: `python3 -m unittest test_personal_data` -> exit 1, 1 of 11 fails, the same
  test. Clone at 26f916ea: exit 0, 11 tests OK.
- B11d Classifying the two pins failures. Clone at cfdae94c, `python3 -m unittest test_pins` ->
  exit 1, 2 of 43 fail (the same two, so not an artefact of the long run). By hand at that
  commit, the test's own steps (`RealRepos.setUp`, `_child("ros", head)`, `pins.cmd_report`):
  the report prints "BLOCKING since 2026-12-09: a copy that differs, has no stamp ... fails this
  check", marks the fixture child "no-reference", and returns 1. A dated bar in the code under
  test, past its date on 2026-12-27. <WORKTREE> at HEAD: `python3 -m unittest test_pins` -> exit 0,
  `Ran 65 tests`, OK. So: the clock, not the tree and not the clone.
- B15 (sibling Q1) Clone at 706d66c2 (HEAD's tree for these files), five real workflows widened:
  ci-static.yml top level + `id-token: write`, `packages: write`; ci-python.yml job
  `permissions: write-all`; child floor.yml calling job `permissions: write-all` + `secrets:
  inherit`; ci.yml job block `contents: write`; reusable floor.yml top level + `actions: write`.
  `python3 -m unittest test_templates` -> exit 0, `Ran 74 tests`, OK. Edits reverted
  (`git checkout -- .`; status clean). No other test reads the real files (B14).

### Findings formed at reconcile, evidence and criterion

- FL9 note. Evidence B8, B13; test_templates.py:122-130 strips comment lines before the check.
  Criterion: V1 at the level of a word. Act 1's D7 called the sentence true without reading the
  comments; corrected in the reconcile, act-1 text left as written.
- FL10 note. Evidence B2 (trailers), B4 (intent record), B16 (session record), the brief's
  Spawn provenance. Criterion: V1 on the record of who wrote the delta. Not provable which is
  wrong; three records against one.
- FL11 note. Evidence B11b, B11c, B11d. Criterion: REVIEW.md § Re-run every "live-proven" claim
  in scope. None of the three failures is in the delta's paths.
- FL1-FL8: unchanged. F1-F4 agree with act 1 where they overlap (the table in the reconcile).

### Checked at reconcile and not raised

- The pointer's "What to test hardest" line and its unbounded delta: observations on the pointer,
  which this pass closes; the brief pinned the four commits.
- The census proposed a scan and a unit test was built: reported with FL2, left to the principal.
- 5fb190dc's "Neither job writes, comments or uploads": true (W1, C2.1).

### Act 2 saved

- `### Reconcile` appended beneath the verdict and the Status line updated, 2026-12-27T18:44:20Z.
  `git diff` against d586c6d8: 217 insertions, 2 deletions; the only removed lines are the old
  two-line Status. No act-1 text changed.
- Gate checks on the file: reviewscan, leakscan (`--require-terms`), secretscan, datescan,
  linkscan, conflictscan, pdlistscan -> all clean. No line of act 1 or act 2 over 100 columns
  outside tables.
- Restated: Sound with findings. 0 MAJOR, 1 MODERATE, 4 minor, 6 notes (FL1-FL11).
- Nothing staged, nothing committed, nothing pushed. No live write was made at any point; every
  provider call was a GET through `gh` or `curl` to public documentation.
- Scratch deleted after this entry: `<scratch>/r1760` whole (fixtures, probe scripts, fetched
  documentation, sweep and suite output, the clone). The sibling was read at <HELD_COPY> and not
  copied anywhere.
