# Cold review — `licenscan` reads CC0-1.0, tells 0BSD from ISC, and reads Zlib (`160/1730`)

**Status: ACT 1 WRITTEN 2026-12-20 UTC — Not ready to use (the brief's word: FAIL) on the whole
table: 1 MAJOR, 4 MODERATE, 4 minor, 3 notes; the delta's own lines alone, Sound with findings.
Act 2 (reconcile against the held sibling) has NOT run; no finding is decided.**
Briefed 2026-11-29 UTC by a subagent worker (Opus 5.5) of headless brief-writer 8a554ca5
for the 2026-11-30 drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1730-rule-4-cold-pass-queued-licenscan-cc0-0bsd-zlib.md`

**Pass type:** code cold pass, per `docs/method/REVIEW.md` rule 4. `licenscan` is the floor's
pre-publish licence gate: its recognition table decides what licence a repo is read as carrying,
and `--expect` passes or fails a child's declared licence on it. That is doctrine by function
(rule 3).
**Tier:** the principal-named review tier (currently Fable), checked at selection by whoever takes
the pass. A session that cannot run on it stops (rule 4).
**When, as the item records it:** the principal's pick, 2026-11-23 UTC, *"Next drain
(Recommended)"*, for this pass and two others.
**Size of this pass:** small: 18 lines of `tools/licenscan.py` (two signature entries changed or
added, one added, four aliases, one classifier, one family entry) and 42 lines of tests, in one
commit.

## Why it earns a review

A licence gate's worst failure is a **silent misread**: a body named as a different licence than it
is, so `--expect` passes a repo that carries the wrong licence, or the family check (permissive,
weak or strong copyleft) waves through an incompatible combination before publication. The delta
adds a one-phrase signature, reorders the meaning of two that share a sentence, and puts a
public-domain dedication into the permissive family. The tests were written with the change and
pin only the three bodies it touched; normal use sees only a repo's own `LICENSE`, so a misread
of a body nobody here carries would not surface.

## Spawn provenance

- **Author of the work under review:** queue run `c7a1e36e` (Opus 5.5, principal-opened,
  2026-11-23 UTC), which wrote the change inline, per the item. It queued this pass and does not
  take it.
- **Who wrote this brief:** an Opus 5.5 subagent worker of headless brief-writer session
  `8a554ca5`, started 2026-11-29 UTC by the principal's review drain to write briefs for owed
  passes. Neither the worker nor `8a554ca5` wrote any of this delta. **Off-tier for review,
  disclosed: the brief-writer forms no finding and writes no severity**, and stops after writing.
  It ran no review and used no Fable model.
- **Barred from running this pass:** session `8a554ca5` and its workers (whoever writes a brief does
  not run it), and session `c7a1e36e` with everything it started. The child adoption run that
  reported the gap (started by session `19378351`) should not take it either.
- **Contact, disclosed (rule 4):** the worker's only instructions came from `8a554ca5`: the item
  numbers, the order, the rules of the brief-writing run, and one provenance correction (how to name
  the worker here). They carried no framing of the work. No contact with the author session.
- **Who reviews:** a fresh session on the review tier, started for this pass by a session that
  passes rule 4's criterion. An orchestrator may hold the context partition and commit the records
  off-tier, only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch brief; `REVIEW.md` rules 1–4 and the standing checklist; the brief skill; two prior briefs
  for house form (brief halves only); the item `160/1730` whole, **including its "what to test
  hardest" line** (the author's seeded questions, carried in the sibling, not here); the intent
  record `320/890` whole, **including its done note** (the author's account); the delta's code diff
  and stat read with `git show --format=` (no message body) and the test diff's assertion lines; the
  signature table and matcher at HEAD; commit subjects through `git log`; one `coldsweep` for the
  new ids; three `identify_license_text` probes; the results of the re-run lines below. It did
  **not** open any prior verdict, the session log, or the commit's message body. Its harness also
  loaded user-level and repo instruction files, which hold private context this brief does not
  carry. Everything evaluative it formed is in the held sibling.

## The acceptance test

`tools/README.md` § *`licenscan.py` — the pre-publish licence gate* (what the gate promises),
`docs/build/REPO-STANDARD.md` on the licence a repo declares, and the canonical licence texts
themselves as published by SPDX (`spdx.org/licenses/<id>.html`), which are the ground truth a
signature must match and must not over-match. `REVIEW.md` V1 applies to the gate's verdict. No
record the brief-writer read carries a ruling of the principal's on which licences belong to which
family.

## What the work is

- **`b0bb859b`** — `licenscan: read CC0-1.0, tell 0BSD from ISC, read Zlib (320/890)`, on `main`,
  2026-11-23 UTC.

Delta paths: `tools/licenscan.py`, `tools/test_licenscan.py`. The commit also creates this pass's
item and edits the intent record and the board index; those are barred until phase 2.

First confirm the tree holds the delta, then read it body-free:

```
git merge-base --is-ancestor b0bb859b HEAD; echo $?
python3 tools/coldsweep.py --root . --commit b0bb859b --path tools/licenscan.py \
  --path tools/test_licenscan.py
```

Plain `git show` is barred: it prints the message body (the author's account) before the diff, and
reading is atomic (rule 1). Then see what has landed on these paths since (three commits when this
brief was written, at `78bf586e`: `5d68d780`, `b2f9c929`, `3d5f09d5`, none of them on the signature
table as far as their subjects say), and read any that touch the table, the aliases or the families
the same way:

```
git log --format='%h %ad %s' --date=short b0bb859b..HEAD -- tools/licenscan.py tools/test_licenscan.py
```

## The claims the delta makes

Extracted from the delta's comments and tests, not evaluated here. They are the author's claims to
test, not settled scope. Name your own load-bearing assumptions first (lens 1).

1. Signatures are matched in table order, "the more specific string first", case-insensitively
   against whitespace-collapsed text; the first entry whose every needle is present wins.
2. "ISC is 0BSD plus a notice-retention condition, and both open with the same grant sentence":
   ISC now needs that condition, and 0BSD, tested after it, gets a body without it.
3. Zlib is identified by two phrases: the as-is warranty sentence and the altered-versions clause.
4. "The CC0 legal code names itself in its title line": one phrase, `cc0 1.0 universal`, identifies
   it. The Unlicense was already matched.
5. CC0-1.0 is in the permissive family.
6. The id and its short spellings (`cc0`, `cc0 1.0`, `cc0 1.0 universal`) normalise to `CC0-1.0`,
   and PyPI's CC0 classifier, which "is not under OSI Approved", is mapped explicitly.
7. A child declaring `"licence": "CC0-1.0"` with a CC0 body now passes `--expect` (the reported
   failure).

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and live
behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in scope,
and a non-goal that fences off the risk is a finding.

**Non-goals:** `licenscan`'s header and metadata declaration scanning, its marker and deferment
handling (the later commits), except where they consume the family or the identified id. **Every
entry of the signature table is in scope**, not only the three touched: a reorder or a new entry
can change what an untouched body is read as.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else. Is
   an ordered first-match table of substrings the right recogniser for bodies that quote one
   another, and is one phrase enough evidence for any licence? Is a public-domain dedication with an
   explicit patent carve-out a member of the same family as MIT and Apache for every decision the
   family drives?
2. **Correctness & quality.** Re-drive claims 1–7 against the canonical SPDX texts (fetch them
   read-only, or build them from a source you name), and against realistic variants: a `LICENSE`
   that holds two licences (code and docs), a licence with a project preamble, smart quotes and
   other typographic variants, older ISC wordings, the libpng licence beside Zlib, a GPL or Apache
   body that quotes a permissive notice. For each, record what `identify_license_text` returns and
   what `--expect` does. Record each overclaim against the text that makes it.
3. **Completeness / harvest.** Which surfaces state the recognised licences or the families (the
   module docstring, `tools/README.md`, `CHANGELOG.md`, the repo standard, the child template's
   floor config) and whether they agree at HEAD (V3, V5); one home for the list (V4). Whether the
   delta leaves a changelog entry an adopter would need. Mutate scratch copies of the table (swap
   ISC and 0BSD back, drop the Zlib second needle, move CC0 first) to find tests that stay green.
4. **Security & privacy**, mandatory. At design altitude: a misread licence is a publication-surface
   risk (the repo is published believing it carries a licence it does not; a copyleft file passes a
   permissive gate). At code altitude: the matcher reads untrusted text from any `LICENSE` in the
   scanned tree; check it against an open catalogue (OWASP ASVS V5 input handling; CWE-1333 for
   the regex collapse on a large body) for resource use on a hostile file. Aim `/security-review`
   at the code only from a clean tree, as *House rules* says; weigh a clean pass over markdown as
   nothing.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Load-bearing assumptions to attack

Falsifiable; damage each with a probe or confirm it by re-driving it.

- A1. Every canonical body in the table is identified as itself, and as nothing else, after this
  delta.
- A2. No file that is not a CC0 dedication is read as CC0-1.0.
- A3. No 0BSD body passes `--expect ISC`, and no ISC body passes `--expect 0BSD`.
- A4. Reading CC0-1.0 as permissive changes no compatibility verdict in a way the gate's own
  contract would call wrong.

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, on 2026-11-29 UTC, at `78bf586e`,
single-process under `nice`; its observed results:

```
cd tools && nice -n 10 python3 -m unittest test_licenscan   # Ran 84 tests, OK
nice -n 10 python3 tools/licenscan.py --selftest           # "selftest OK", exit 0
nice -n 10 python3 tools/licenscan.py .; echo $?           # clean, "repo licence Apache-2.0", exit 0
```

Check `uptime` first (other passes share this machine), run one heavy line at a time, and read exit
codes explicitly.

**The reported failure (claim 7).** Re-drive it in a scratch repository you build: a canonical
CC0-1.0 `LICENSE` and a floor config declaring `"licence": "CC0-1.0"`, then `licenscan --expect
CC0-1.0` from your worktree, once at `b0bb859b^` (a scratch checkout) and once at HEAD. The
brief-writer did not run this.

## House rules for this run

- **Live systems:** read-only reads of live systems as needed (fetching SPDX texts is a read); no
  live writes. A check that needs a write is marked NOT RUN, with why. No push, no write to GitHub,
  no network service changed.
- **Never print a secret** or any personal data. Fixtures are canonical licence texts or variants
  you write; copyright lines in them carry invented names.
- Name your own review worktree in the verdict (as a placeholder). It is read-only to you except for
  THIS file. Other sessions may be live on this machine: touch nothing outside your worktree and
  scratchpad. Child repos are read-only and reported by count only, never by name or path.
- One heavy process at a time, foreground, with a long timeout. Never run an installed tool by bare
  name from `PATH`: use `python3 tools/<x>.py` from your worktree.
- `/security-review` reads the session's pending diff, not this delta. Aim it at the code by
  reproducing the diff in a scratch clone, or discharge it by grounds and do the code-altitude read
  by hand, never with this brief or its sibling dirty.
- This pass is pending while you run it: anything you write to a commit subject before phase 2
  names the sibling by count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at about 100 columns; NZ English. This repo
  is PUBLIC: quote no secret, email address, home path, private repo name or estate fact.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it, and says whether it
  is *reproduced* or a *risk*.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order, whatever your
spawn prompt says; the log is on rule 2's barred list. If you met any of it anyway, disclose what.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material is held outside the repo under the rule-1 split and released only after the reviewer's act-1 findings are committed -->

Rule 2 bars until phase 2: `docs/sessions/`, every prior verdict in `docs/reviews/`, every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title (this pass's item included: it carries
the author's own questions), the commit's message body, and beyond its first line:

- `docs/roadmap/320-child-filed-findings-via-pointing-up/890-licenscan-cannot-read-a-cc0-licence.md`
  (the intent record; its done note carries the author's account)

The board index, `docs/ROADMAP.md`, lists items by title; read no further in it than a title.

**This brief's held-back sibling is not in the tree.** Whoever orchestrates the pass holds it
outside the repo and every worktree, and releases it to you only after your act 1 is committed; by
count it holds 9 questions and 4 facts. Never look for it in git history, other checkouts,
scratchpads or temporary directories. Run by hand with no orchestrator, you open it yourself, as a
deliberate second act, after act 1 is committed, and disclose when.

The delta's own comments and tests carry the author's account of why; they are the delta, and
reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/890-licenscan-cannot-read-a-cc0-licence.md \
  "0BSD|CC0|Zlib|ISC|_TEXT_SIGNATURES|PERMISSIVE"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Phase 1 (act 1).** Reproduce the floor first; work the lenses, your own assumptions, A1–A4 and the
re-run list. Append your verdict below a `---` divider in THIS file: provenance repeated (how you
were spawned, your tier, any orchestrator with its spawn prompt and release message quoted with
paths replaced by placeholders, what you read, the UTC day), per-lens answers, V1–V7 each answered or
discharged with grounds, each load-bearing assumption damaged or confirmed with its probe, a
per-commit ledger (read body-free yes/no, findings by id), findings with stable IDs (prefix `LC`:
`LC1`, `LC2`, …) and severities (MAJOR / MODERATE / minor / note), an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts, a re-run ledger and a follow-up checklist. **Record your
method beside them** (`REVIEW.md` § *The lifecycle*): what you examined, in what order, for which
check, what you left out and why; every check with its exact command or file and line and its
result; for every finding and non-finding, the evidence and the criterion that decides it. Then
STOP: act 1 is committed, unrevised, **before** the sibling is opened. Edit no other file.

**Phase 2 (act 2).** Open the sibling and the barred records; screen the commit's body; append
`### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions and the
author's account, any finding formed at reconcile marked as such, and the overall line restated.
Never revise act-1 text. Then fold the sibling in below the reconcile.

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept beneath it.

---

## Verdict — act 1 (cold reviewer, 2026-12-20 UTC)

Written before the held sibling, the barred records or the commit's message body were opened.
Nothing below is revised after this point; act 2 appends beneath it.

### Provenance (V7)

- **Reviewer:** a fresh session on the review tier, model id `claude-fable-5-2`, checked at
  selection. It wrote neither the delta nor this brief.
- **Spawned by** a headless Opus 5.5 per-pass orchestrator, itself started by drain session
  `ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3` (Opus 5.5). Both are rule-4 off-tier orchestrators: they
  hold the context partition and commit the records, form no finding and write no severity. Per the
  spawn prompt, neither wrote the brief or the delta, and I was not started or instructed by
  `8a554ca5` or its workers, by `c7a1e36e` or anything it started, or by the child adoption run that
  `19378351` started.
- **Authority to run:** the principal's weekly drain order, quoted in the spawn prompt below.
- **Review worktree:** `<review-worktree>`, at `8dba6f21`; read-only to me except this file. Scratch
  work in `<scratch>` (a fresh temporary directory outside the repo).
- **Day:** 2026-12-20 UTC, first command 11:12Z.
- **The spawn prompt, verbatim** except that each absolute path is replaced by a placeholder
  (`<WORKTREE>`, `<BRIEF>`, `<REVIEW_LOG>`), one machine detail is replaced by `<MACHINE>`, and
  the text is re-wrapped to this file's width:

  > You are the cold reviewer for atelier board item `160/1730`: a rule-4 code cold pass on
  > `licenscan` reading CC0-1.0, telling 0BSD from ISC, and reading Zlib.
  >
  > WHO AND WHERE
  > - Worktree (your review worktree, read-only to you except the brief file): `<WORKTREE>`. Use
  >   absolute paths and `git -C "<worktree>"` everywhere; never `cd`. Paths may contain spaces:
  >   double-quote every path in every shell command. In your verdict name the worktree by a
  >   placeholder (e.g. `<review-worktree>`), never the real home path.
  > - Brief: `<BRIEF>`. Read it in full first and follow it, including its run constraints, its
  >   barred list and its Process section; read `docs/method/REVIEW.md` for the verdict shape and
  >   the standing checklist V1–V7. Skip the session-log step of the repo's read order (the log is
  >   barred by rule 2).
  >
  > PROVENANCE
  > - You run on the Fable tier (the newest version), checked at selection. State the exact model
  >   id you run as in your verdict.
  > - You were spawned by a headless Opus 5.5 per-pass orchestrator, itself started by drain
  >   session ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3 (Opus 5.5). Both are rule-4 off-tier
  >   orchestrators: they hold the context partition, commit the records, form no finding and
  >   write no severity. Neither wrote the brief or the delta.
  > - You were not started or instructed by any session the brief bars: brief-writer session
  >   8a554ca5 and its workers, author session c7a1e36e and anything it started, or the child
  >   adoption run started by session 19378351.
  > - You run under the principal's weekly drain order, 2026-12-20 ~23:30 NZDT, verbatim: "Start
  >   with one review at a time for now but we will ramp that up shortly I think".
  > - If you quote this spawn prompt in your provenance, replace paths with placeholders.
  >
  > THE PARTITION
  > - The brief's held-back sibling was removed from the tree on purpose and is held outside the
  >   repo by the orchestrator. Do not look for it in git history, other checkouts, scratchpads,
  >   ~/.claude or temp directories. It will be released to you by message after your act 1 is
  >   committed. Also honour every other rule-2 bar the brief lists (prior verdicts, the 160 items
  >   beyond their titles, the intent record beyond its first line, the commit message body).
  >
  > WHAT YOU MAY WRITE
  > - Only two files: (1) the brief file above — act 1 below a `---` divider, plus an updated
  >   Status line (never "fold-in owed"); (2) your review log (below). Keep the file's own column
  >   width (~100), absolute ISO 8601 dates from `date -u`, NZ English. Run `/usr/bin/python3
  >   "<WORKTREE>/tools/datescan.py" --help` to find how to scan the brief, and scan it before you
  >   finish; verbatim source text takes a `datescan:allow` marker.
  > - No commit, no push, no write to GitHub. Edit no other file in the worktree. Exercise the
  >   tool on scratch copies or fixtures in your own scratch directory (e.g. a fresh `mktemp -d`),
  >   never in the worktree. A scratch clone for `b0bb859b^` is fine. Clear your scratch
  >   directories when done.
  >
  > LIVE SYSTEMS
  > - Read-only reads of live systems are allowed as the review needs them (the principal,
  >   2026-11-09, verbatim: "reads of live systems is fine as needed, Reviews that need writes
  >   should be de-priortised"). Fetching the canonical SPDX licence texts is such a read. A read
  >   means nothing on the target changes; if a verb's effect is unsure, treat it as a write. NO
  >   live writes of any kind; a check that would need one is marked NOT RUN with the reason.
  >   Allowlist fields before printing anything a provider returns; never dump a user, key or
  >   certificate object raw; never print a secret; leave no live captures in scratch.
  > - Use `/usr/bin/python3` (macOS has no `timeout`). No GUI apps. Never run an installed tool by
  >   bare name from PATH; run `python3 tools/<x>.py` from the worktree by absolute path.
  >
  > LOAD
  > - Several passes share this `<MACHINE>` and the principal's instruction is to keep it from
  >   crashing. Check `uptime` first. Run any test suite under `nice -n 10`, one suite at a time,
  >   single process (no xdist, `-n auto` or parallel runners), foreground with a long timeout.
  >   Prefer the targeted tests a finding needs over the whole suite; the brief's re-run lines are
  >   small and are fine to run.
  >
  > PUBLIC REPO
  > - atelier is public. Refer to orchestrators by session id only. Never write a session name, a
  >   private repo's name or path, an email address, a home path, or any estate fact into the
  >   brief. Child repos are reported by count only.
  >
  > REVIEW LOG
  > - Keep a running work log at `<REVIEW_LOG>` (the one file outside the brief you may write).
  >   Commands, files and evidence only. As you work, append: each step you took (the command run,
  >   or the file and line range read) and what it showed; each candidate finding with that
  >   evidence and the rule or requirement it breaks; and each item you checked and found sound,
  >   with that evidence. Enough detail that someone else could repeat the steps. Also note every
  >   tool call that was refused (the tool, what it was for, what you did instead). It is the
  >   audit trail of the review and the first thing you read if you are interrupted and resumed.
  >   The verdict itself goes only in the brief. No secrets or live captures in it. Write your act
  >   1 entries before the sibling is released.
  >
  > HOW TO FINISH ACT 1
  > - Append act 1 per the brief's Process (verdict with stable `LC` ids and severities, overall
  >   line with counts, method, ledgers, follow-up checklist), update the Status line, run
  >   datescan on the brief, then STOP and reply with: the verdict, the tally, the brief path, and
  >   the literal words "ACT 1 SAVED". Do not open the sibling; wait for the orchestrator's
  >   message releasing it. Act 2 will end with "ACT 2 SAVED".

- **Barred-set choice:** the brief's own list, plus the spawn prompt's. I ran no wide sweep
  (`--include-barred` was never used). **Release message:** none received when this act was
  written; act 2 quotes it.
- **Orchestrator direction was process only** as I read it: paths, tools, the barred set, the
  deliverable's shape, load and release timing. It carried no question about the delta.
- **What I read:** this brief whole; `docs/method/REVIEW.md` l.25–669 and l.801–890;
  `tools/licenscan.py` whole at HEAD; the delta body-free through `coldsweep --commit`; parts of
  `tools/test_licenscan.py`, `tools/floor.py`, `tools/report.py`, `tools/filewalk.py`,
  `tools/README.md`, `CHANGELOG.md`, `docs/method/PROPAGATION.md`, `docs/build/REPO-STANDARD.md`,
  `skills/repo/scan.md` (line ranges in *Method*).
- **Exposure, disclosed.** I skipped the session-log step and opened nothing under `docs/sessions/`,
  no prior verdict, no `160` item, and **no line** of the intent record `320/890`. I did not look
  for the sibling. Three things I met that are someone's account of earlier work, none about this
  delta: comments in `licenscan.py` citing earlier findings by id (`LC1`, `LC2`, `LC4`, `B2`,
  `B3`, `E1`, `E2`); one `CHANGELOG.md` line (l.4807) naming an earlier `LC1/LC2`; and this pass's
  own title in `docs/ROADMAP.md`, returned by a sweep. I ran `git show --stat --format='%h %ad'`
  once on the delta: that format prints neither subject nor body. The harness loaded user-level and
  repo instruction files and a memory index, which hold private context this verdict does not
  carry and no account of this delta.
- **Tool calls refused:** none.

### Overall

**Not ready to use (the brief's word: FAIL), on the scope the brief sets, which is the whole
recognition table: 1 MAJOR, 4 MODERATE, 4 minor, 3 notes.** The MAJOR (`LC1`) pre-dates the delta:
the table misreads the publishers' own GPL-3.0, MPL-2.0 and EPL-2.0 texts, so assumption A1 is
false at HEAD. **Read on the delta's own lines alone the word would be Sound with findings
(PASS-WITH-FINDINGS):** CC0-1.0, 0BSD, ISC and Zlib are each read correctly from their canonical
texts, the reported failure is fixed, and two of the MODERATE findings (`LC2`, `LC3`) are
weaknesses the delta itself introduced. Every finding is the principal's to decide (rule 3);
nothing was applied.

A second reading note on ids: the prefix `LC` was already used by an earlier `licenscan` review
(`LC12`). Cite these as `160/1730 LC<n>`.

### Method

In this order, and why:

1. **Floor first.** `uptime`, `git status`, `git merge-base --is-ancestor b0bb859b HEAD` (rc 0),
   then the delta body-free: `python3 tools/coldsweep.py --root <review-worktree> --commit b0bb859b
   --path tools/licenscan.py --path tools/test_licenscan.py`. Then `git log --format='%h %ad %s'
   --date=short b0bb859b..HEAD -- <the two paths>` (four later commits) and `git diff b0bb859b HEAD`
   hunk headers, to check none touches the table, aliases or families (none does).
2. **My own assumptions** (below), written from `tools/licenscan.py` l.152–309 and l.525–605
   before any probe.
3. **Ground truth.** A sparse, depth-1 clone of `spdx/license-list-data` (`text/`, 831 files, at
   `8ef412d`); the publishers' own files for GPL-3.0 and LGPL-3.0 (gnu.org), MPL-2.0
   (mozilla.org), EPL-2.0 (eclipse.org), CC0 (creativecommons.org `legalcode.txt`); and the 47
   licence templates of `github/choosealicense.com` (`_licenses/`, at `08dc3d0`), which are what
   GitHub writes into a new repository. All read-only fetches into `<scratch>`.
4. **A1, table-wide.** One script imports `licenscan` from a given `tools/` directory and calls
   `identify_license_text` on (a) the canonical text of each of the 17 table ids, (b) every one of
   the 831 texts, also listing every signature a body satisfies, not only the first. Run against
   HEAD and against `git archive b0bb859b^ tools` unpacked in scratch (`058d4933`).
5. **Claims 1–7 and A2–A4.** A second script runs 31 bodies (canonical texts and variants I
   built from them: two licences in one file, preambles, typographic variants, older ISC wording,
   the libpng texts, quoted notices) through both versions, then `scan_repo(..., expect)` at HEAD.
   Claim 7 was re-driven at the command line in a scratch repository at `b0bb859b^`, `b0bb859b`
   and HEAD. A third script covers the spellings of claim 6, whether a pyproject classifier
   reaches the scanner, the family verdicts before and after (A4), and timings on hostile bodies.
6. **Lens 3.** `coldsweep` for the licence ids across the tree; `CHANGELOG.md`; then 15 mutants of
   the table on a scratch copy (`git archive HEAD tools`), each run through the 89-test module and
   `--selftest`.
7. **Lens 4.** Hand read of the matcher against OWASP ASVS 4.0.3 (V5.1, V5.2, V5.5, V12.1.1, read
   from the OWASP repository) and CWE-1333 and CWE-187 (titles confirmed at cwe.mitre.org), with
   the timings of step 5.
8. **Counsel trials** (labelled as counsel where used): needle reach across the 831 texts, and
   one trial table.

**Left out, and why.** The four later commits were not read line by line: their hunks sit outside
the table, aliases and families (step 1), and the brief makes marker and deferment handling a
non-goal. The declaration extractors were read only where the delta's classifier claim depends on
them (`LC7`). No child repo was opened: the count of children carrying each licence is unknown to
this pass, so no finding claims a live instance. `/security-review` was not run (V6). The whole
tools suite was not run; the module's own 89 tests were, three times.

### My own load-bearing assumptions, named first

- **R1. A LICENSE that contains a licence's phrase is that licence.** The recogniser tests for
  presence, never for identity: it never asks what else is in the file. → false, `LC1`, `LC3`,
  `LC5`.
- **R2. Table order can always put "the more specific" first.** It cannot where A names B and B
  does not name A in the same words: MPL-2.0 and EPL-2.0 name the GNU licences, GPL-3.0 names the
  Affero licence. → false, `LC1`.
- **R3. A grant sentence that stops at "is hereby granted" has no condition after it.** → false,
  `LC2`.
- **R4. A licence's name appears only in that licence.** → false for a name-only needle, `LC3`.
- **R5. The first LICENSE-named file found is the repo's licence.** → false with several, `LC9`.
- **R6. The tests' short stubs stand for the real bodies.** → false, `LC4`.
- **R7. Putting a public-domain dedication in the permissive family changes no blocking verdict
  wrongly.** → holds (A4).

### The delta's claims

| # | Claim | Result | Evidence |
|---|---|---|---|
| 1 | table order, case-insensitive, whitespace-collapsed, first full match wins | **true as mechanism; "the more specific string first" is not achieved** | `licenscan.py` l.212–218; `LC1` |
| 2 | ISC is told from 0BSD by the notice clause, 0BSD tested after | **true for canonical bodies; over-wide for others** | canonical ISC → `ISC`, 0BSD → `0BSD` (SPDX and GitHub texts); `LC2` |
| 3 | Zlib by two phrases | **true for the canonical body** | SPDX and GitHub Zlib → `Zlib`; `LC6` |
| 4 | CC0 by its title phrase | **true for the canonical body; one phrase is not enough evidence** | SPDX, creativecommons.org and GitHub CC0 → `CC0-1.0`; `LC3` |
| 5 | CC0-1.0 is permissive | **true in code; no blocking verdict moved wrongly** | A4 below |
| 6 | spellings and the PyPI classifier normalise | **true in `normalise_spdx`; the classifier never arrives from a pyproject** | step 5; `LC7` |
| 7 | a CC0 child passes `--expect` | **confirmed** | rc 1 at `b0bb859b^`, rc 0 at `b0bb859b` and HEAD |

### The brief's assumptions

- **A1 — DAMAGED (`LC1`).** At HEAD 13 of the 17 table ids read their SPDX text as themselves.
  GPL-3.0 → `AGPL-3.0`; MPL-2.0 → `AGPL-3.0`; EPL-2.0 → `GPL-2.0`; SPDX's LGPL-3.0 text (which
  appends the GPL-3.0 body) → `AGPL-3.0`. The first three repeat on the publishers' own files and
  on GitHub's templates; gnu.org's stand-alone LGPL-3.0 reads correctly. All four are the same at
  `b0bb859b^`. The delta's own four (ISC, 0BSD, Zlib, CC0-1.0) read correctly from every source.
  "And as nothing else": ISC's body also satisfies 0BSD's needle and is saved only by order.
- **A2 — DAMAGED (`LC3`).** A proprietary text that says it is *not* released under CC0, a
  CC-BY-SA-4.0 body with one line about sample data, and a CC-BY-4.0 body followed by the CC0 text
  are each read as `CC0-1.0`. No other SPDX text among the 831 contains the phrase, so no
  *published* licence is misread as CC0.
- **A3 — CONFIRMED for canonical bodies, DAMAGED beyond them (`LC2`).** Canonical 0BSD blocks under
  `--expect ISC`; canonical ISC blocks under `--expect 0BSD`. A body with ISC's grant and a
  reworded or different condition passes `--expect 0BSD`.
- **A4 — CONFIRMED.** Before → after, for every pairing I ran: a copyleft header under a CC0 body
  blocks in both; a permissive header under a CC0 body moves from one advisory to another; a
  CC0 header under an Apache-2.0, MIT or GPL-2.0 repo moves from advisory *unknown-declaration* to
  advisory *mismatch*; a pyproject naming MIT or GPL against a CC0 body moves from no finding on
  that declaration to a block, and a pyproject naming CC0 against an MIT body from an advisory to
  a block. No block was
  lost and none added that `tools/README.md` § *Three checks* would call wrong. The patent
  carve-out in CC0 drives nothing here: the module says it does not encode patent cases
  (l.37–41). One comment is looser than the code: "Permissive code flows anywhere" (l.153) is not
  true into a no-conditions repo (an MIT file keeps its notice duty inside a CC0 repo); the code
  reports that pairing as an advisory, so it is not silent, and the same was already true of
  `Unlicense` and `0BSD`. No finding.

### Findings

Each is named an **issue** (its failure shown happening by a command here) or a **risk**
(`REVIEW.md` § *When a finding is fixed before use*). "Pre-dates" means the behaviour is identical
at `b0bb859b^`.

**LC1 — MAJOR — issue (reproduced) — pre-dates the delta. The table misreads the publishers' own
GPL-3.0, MPL-2.0 and EPL-2.0 texts.**
*Evidence.* `identify_license_text` at HEAD: gnu.org `gpl-3.0.txt` → `AGPL-3.0` (section 13,
"Use with the GNU Affero General Public License", plus "version 3"); mozilla.org MPL 2.0 text →
`AGPL-3.0` (section 1.12 names the GNU GPL 2.0, LGPL 2.1 and AGPL 3.0; the body satisfies six
signatures and `MPL-2.0` is the last of them); eclipse.org `EPL-2.0.txt` → `GPL-2.0` ("Secondary
License" names "the GNU General Public License, Version 2.0", and "version 2.0" contains the
needle "version 2"). Same result from the SPDX texts and from GitHub's `gpl-3.0`, `mpl-2.0` and
`epl-2.0` templates. Across all 831 SPDX texts nothing at all is read as `MPL-2.0` or `EPL-2.0`:
the two signatures are unreachable by their own licences. At the command line, HEAD, with the
gnu.org text as `LICENSE` and a pyproject declaring `GPL-3.0-or-later`:

```
$ python3 tools/licenscan.py --expect GPL-3.0 <scratch-repo>          # rc 1
  LICENSE:1  [high/expect-mismatch] LICENSE is AGPL-3.0 but --expect GPL-3.0 was asserted.
  pyproject.toml:3  [high/mismatch] pyproject declares GPL-3.0 but LICENSE is AGPL-3.0 — the
  repo contradicts itself.
$ (pyproject changed to AGPL-3.0-only) python3 tools/licenscan.py --expect AGPL-3.0 <scratch-repo>
✓ licenscan clean — repo licence AGPL-3.0, all declarations agree.   # rc 0
$ python3 tools/licenscan.py <scratch-repo with the mozilla.org MPL text>   # no --expect
✓ licenscan clean — repo licence AGPL-3.0, all declarations agree.   # rc 0
```

*Criterion.* A1; `tools/README.md` § *Three checks* ("LICENSE present + recognised", "the repo
contradicting itself"); V1, since the clean line states a licence the file is not.
*Why MAJOR.* It is the reported `320/890` failure (a child's true declaration blocked because the
body is read as another licence) on the commonest copyleft licence, and it is worse in one way:
the gate tells a correct repo that it "contradicts itself" and names the wrong licence, and the
only edit that turns it green is to declare that wrong licence in the floor config and the
metadata. No hatch clears it: a scoped or blanket allow-marker in the LICENSE leaves the
expect-mismatch standing, and ignoring the LICENSE yields *no-license*. A session that follows the
gate's own message publishes a GPL-3.0 body under AGPL-3.0 metadata, which is the publish trap the
gate exists to stop. Under the floor every scan carries `--expect` (`floor.py` l.1783–1785), so
the other direction is a false block and is noisy; by hand (`skills/repo/scan.md` l.28–30, no
`--expect`) it is a clean line with the wrong name.
*Not the delta's doing,* but squarely the class the delta repaired for 0BSD, and its comment
restates the ordering rule that fails here. The module's tests pass over it (`LC4`).
*Counsel (labelled; not applied).* Match the GNU titles as title-plus-version adjacency, which the
collapsed heads of the real texts all satisfy ("gnu general public license version 3", and so on
for the other four). Tried in scratch on all 831 texts: GPL-3.0, LGPL-3.0, MPL-2.0 and EPL-2.0
then read as themselves, the other 13 are unchanged, and the texts wrongly read as a GNU id fall
from 58 to 24 (27 become unrecognised, none takes a new wrong id). Pin it with whole-text fixtures
(`LC4`).

**LC2 — MODERATE — issue (constructed case) — introduced by the delta. 0BSD's needle accepts any
ISC-style grant whose condition is not ISC's exact clause.**
*Evidence.* The 0BSD needle is the grant sentence up to "is hereby granted", without the full stop
that ends it in 0BSD (l.202–203). So it also matches "…is hereby granted, provided that …"
whatever follows. Before the delta any such body read as `ISC`; now, unless it carries the exact
words "provided that the above copyright notice and this permission notice appear in all copies",
it reads as `0BSD`:

| Body (ISC's grant sentence, then …) | `b0bb859b^` | HEAD | `--expect 0BSD` at HEAD |
|---|---|---|---|
| "… notice are included in all copies." | ISC | 0BSD | clean |
| "… notice appears in all copies." | ISC | 0BSD | clean |
| "provided that it is not used for commercial purposes." | ISC | 0BSD | clean |

*Criterion.* A3; the brief's worst failure (a body named as a different licence, `--expect`
passing). The direction matters: a licence with conditions is named as the one licence in the
table that has none. *Reach, stated honestly:* among the 831 SPDX texts only 0BSD, ISC and
`pkgconf` hold the needle, and the latter two carry the exact clause, so no published licence
falls in; the cases above are ones I wrote. That makes it an issue by demonstration and a small
one by likelihood.
*Counsel.* End the 0BSD needle at the full stop ("…is hereby granted."). Checked in scratch:
across the 831 texts that needle is in 0BSD alone, so a conditioned grant falls through to
*unrecognised* (an advisory, and a block under `--expect`), and ISC no longer depends on order.

**LC3 — MODERATE — issue (constructed case) — introduced by the delta. CC0-1.0 is recognised by
its name alone, so any otherwise-unread LICENSE that mentions CC0 is read as a CC0 dedication.**
*Evidence.* The needle is `cc0 1.0 universal` (l.208). At HEAD, with `--expect CC0-1.0`:

| LICENSE body | `b0bb859b^` | HEAD |
|---|---|---|
| a proprietary all-rights-reserved text plus "this work is NOT released under CC0 1.0 Universal" | unrecognised, advisory | `CC0-1.0`, clean, no advisory |
| the CC-BY-SA-4.0 legal code under one line "Sample data in data/ is … under CC0 1.0 Universal" | unrecognised | `CC0-1.0`, clean |
| CC-BY-4.0 legal code followed by the CC0 legal code (docs and data) | unrecognised | `CC0-1.0`, clean |
| the deed's title line alone | unrecognised | `CC0-1.0`, clean |

*Criterion.* A2; lens 1's question "is one phrase enough evidence for any licence?". It is the
weakest kind of single phrase: a title, which other documents cite, where the other one-phrase
entries added since the GNU names are operative sentences. `LC1` is what name-needles do when
another text cites the name. What is lost when it fires: the *unknown-license* advisory that asks
a human to look, and the `--expect` block.
*Counsel.* Add an operative phrase as a second needle, for example "affirmer hereby overtly,
fully, permanently, irrevocably and unconditionally waives" (present in the CC0 text alone among
the 831). That clears rows 1, 2 and 4; row 3 needs `LC5`.

**LC4 — MODERATE — issue (shown by mutation) — the delta's tests and the suite they joined. The
tests cannot see a wrong recogniser.**
*Evidence.* Every licence body in `tools/test_licenscan.py` is a stub of one to three lines
(l.21–47; its docstring: "the SPDX *shape* is what's under test"). `test_gpl3`, `test_mpl` and
`test_agpl_before_gpl` pass at HEAD while the real GPL-3.0 and MPL-2.0 texts are misread (`LC1`).
The delta's fixtures follow suit (CC0 is its title; Zlib is two fragments joined by "..."), and it
adds no fixture that must *not* be read as CC0, Zlib or 0BSD. Of 15 mutants of the table, 9 leave
the 89 tests green:

| Mutant (HEAD table, one change) | Suite |
|---|---|
| Zlib without its second needle; Zlib without its first; Zlib's first loosened to "as-is" | green ×3 |
| CC0 moved to the top of the table; Zlib moved to the top | green ×2 |
| CC0's needle weakened to "cc0" | green |
| 0BSD's needle shortened to the bare grant opening | green |
| ISC with only the retention needle | green |
| CC0-1.0 added to `STRONG_COPYLEFT` as well as `PERMISSIVE` | green |
| ISC back to one needle; 0BSD before ISC; CC0 out of `PERMISSIVE`; trove entry, alias or Zlib signature removed | red ×6 |

`--selftest` ("prove the engine on this box") passed on all 15, the removal of the Zlib signature
included: it holds no check for any of the delta's four licences.
*Criterion.* `REVIEW.md` § *What a review actually checks* ("a wrong test verifies nothing");
lens 3's mutation ask. It is why `LC1` survived every earlier green run, and why `LC2` and `LC3`
were not seen when written.
*Counsel.* One table-driven test over whole canonical texts kept as fixtures (each of the 17 read
as itself), plus a short list of must-not-match bodies. Licence texts are licensed for verbatim
copying; whether to vendor them is the principal's call.

**LC5 — MODERATE — issue (reproduced on published texts) — pre-dates the delta; the delta adds two
members. The recogniser tests presence, not identity, and says so nowhere.**
*Evidence.* `identify_license_text` returns the first signature whose phrases all occur anywhere
in the file (l.212–218). It has no notion of "more than one licence here" or "text beyond the
licence", although the data to notice is in hand: the canonical MPL-2.0 satisfies six signatures.
Of the 831 SPDX texts, 197 that are not an id's own text are read as a table id (exception texts
and deprecated aliases among them). Most stay inside a family; these cross in the unsafe
direction: `Sleepycat` (copyleft) → `BSD-3-Clause`; `FSL-1.1-MIT` and `FSL-1.1-ALv2` (source
available, with a non-compete term) → `MIT` and `Apache-2.0`; `JSON` → `MIT`; `BSD-4-Clause` →
`BSD-3-Clause`; `OFL-1.1` → `MIT`. Others cross the safe way (`Python-2.0.1` and `Vim` →
`GPL-2.0`; an MIT body with one line naming "the GNU General Public License version 2" →
`GPL-2.0`). A quoted notice names the whole file: a proprietary text with a third-party section
quoting MIT was already `MIT`; since the delta the same shape quoting Zlib is `Zlib` and passes
`--expect Zlib` (unrecognised before). Tabled bodies listed earlier are protected by order:
Apache-2.0 followed by MIT, Zlib and CC0 notices stays `Apache-2.0`.
*Criterion.* Lens 1 ("is an ordered first-match table of substrings the right recogniser for
bodies that quote one another"): for the texts it was written against, nearly; as a general
recogniser, no. V1: `tools/README.md` l.43–48 and the module docstring l.62–74 list what the gate
cannot see and name only prose headers and dual-licence expressions; neither says that a LICENSE
is named by the first phrase found in it, so "clean — repo licence X" claims more than was
checked.
*Counsel.* The cheapest honest step is the stated limit, in both places. The next: when a body
satisfies signatures beyond a known containment pair (BSD-3 over BSD-2, ISC over 0BSD, the GNU
family), report it as an advisory instead of picking one. Whether to go further (SPDX's own
matching rules) is a design decision for the principal.

**LC6 — minor — issue (reproduced) — introduced by the delta. Zlib's two phrases are shared by
four other SPDX licences that add duties.** `zlib-acknowledgement`, `CryptoSwift`, `Cube` and the
deprecated `Nunit` text are read as `Zlib` (unrecognised before the delta); the first two require
an acknowledgement in product documentation that Zlib only asks for. All are permissive, so no
family verdict moves; `--expect Zlib` passes on them. `libpng-2.0` and the old `Libpng` text are
*not* read as Zlib (their warranty sentence differs). *Criterion:* A1's "and as nothing else";
lens 2's libpng ask. *Counsel:* accept, and say so under `LC5`'s limit; a third needle cannot
tell these apart.

**LC7 — minor — issue (reproduced) — the delta. The CC0 classifier mapping is not reachable from
the place classifiers live, and two common spellings stay unread.** `normalise_spdx` maps the
PyPI string (claim 6, tested). But the pyproject extractor only captures classifiers under
"OSI Approved ::" (l.318–319), and the delta's own comment notes CC0 is not under it: a pyproject
whose classifiers hold the CC0 string yields no declaration at all, so an MIT LICENSE beside a CC0
classifier draws no finding, where an MIT LICENSE beside the OSI Apache classifier draws a high
*mismatch*. The mapping is live only through `--expect` or a `license = "<classifier>"` string.
Also unread, as advisories: SPDX's full name "Creative Commons Zero v1.0 Universal", and the
badge forms `License-CC0_1.0-…` and `license-CC0--1.0-…` (shields.io writes a space as `_` and
a hyphen as `--`). *Criterion:* lens 2, overclaim: the test proves the map, not the reach. The
extractor is a non-goal of the brief; it is named here because claim 6 depends on it.

**LC8 — minor — issue — the delta. No changelog entry, and an adopter has something to do.**
`grep -n -i "320/890\|cc0\|0bsd" CHANGELOG.md` finds nothing; the other tool changes of
2026-11-23 each carry an entry with an "Adopter action" line. `PROPAGATION.md` l.28–32: the
changelog "carries one human-readable line per doctrine change", and a child's floor follows this
gate. What an adopter would need to know: a 0BSD body that passed `--expect ISC` now blocks until
the declaration says `0BSD`; a body read as custom before may now be named (Zlib, CC0-1.0), which
changes what `--expect` and the declaration checks do. *Criterion:* V3.

**LC9 — minor — issue (reproduced) — pre-dates the delta, which changes what it yields. The repo
licence is the first LICENSE-named file in walk order, wherever it sits.** `scan_repo` takes
`license_bodies[0]` (l.541). In a git tree the walk is in byte order, so a directory whose name
starts with a digit, a capital before "L" or a dot is read first. Scratch repository, root
`LICENSE` = MIT, plus `3rdparty/zlib/LICENSE` and `Data/LICENSE` (CC0): HEAD prints "clean — repo
licence Zlib" (before the delta: unrecognised); with only `Data/LICENSE` beside the root file,
`--expect CC0-1.0` is clean and `--expect MIT` blocks. Under the floor the usual result is a false
block that names the path, which a `.licenscanignore` line cures; the silent case needs the
declared licence to equal the stray file's. *Criterion:* my R5; `tools/README.md` speaks of "the
LICENSE" throughout. *Counsel:* prefer a root-level file; tell the reader when more than one was
found.

**LC10 — note — fail-closed variants, recorded so nobody rediscovers them.** Unrecognised before
and after the delta, each an advisory and a block under `--expect`: ISC with the older "and
distribute" wording (ISC by SPDX's own template, where "/or" is optional; `ISC-Veillard`, `OSSP`,
`TU-Berlin-2.0` and `curl` use that grant too); Zlib with typographic or double quotes round
"as-is"; ISC as a markdown block quote; the short CC0 waiver with no legal code. A CC0 title
written with no-break spaces is read correctly. No finding against the delta: friction, never a
silent pass.

**LC11 — note — a later commit (`56d55d29`), outside the delta. The pass line no longer names the
licence when anything is excused.** `report.pass_head` (l.584–593) drops the clean detail
whenever a marker or glob excused something, so atelier's own scan now prints "all accepted —
nothing live; excused, not absent: …" and not "repo licence Apache-2.0" (the text the brief's
third re-run line recorded; `--json` still carries `repo_license`). In that shape the one place a
person could see a misread licence by hand is gone. Named because it consumes the identified id;
otherwise a non-goal.

**LC12 — note — this brief. The finding prefix `LC` was already taken.** `licenscan.py` l.241 and
l.554–556 and `CHANGELOG.md` l.4807 cite an earlier review's `LC1`, `LC2` and `LC4` on this same
tool. Two sets of `LC` ids on one file will be confused; hence `160/1730 LC<n>`.

### Per-lens answers

1. **Approach and assumptions.** An ordered first-match table of substrings is adequate for the
   bodies it has been tested against and wrong as a general recogniser: order cannot rescue a
   text that cites another licence's name (`LC1`), one phrase that is a name is not evidence
   (`LC3`), and presence is not identity (`LC5`). CC0-1.0 in the permissive family is right for
   the one decision the family drives (A4).
2. **Correctness and quality.** Claims 2, 3, 4 and 7 hold on canonical text from three
   independent sources. Overclaims: claim 1's "more specific first" (`LC1`), the reach of claim 6
   (`LC7`), and A1–A3 as tabled above. Variants are in `LC2`, `LC3`, `LC5`, `LC6`, `LC9`, `LC10`.
3. **Completeness / harvest.** One home for the list: the table (V4 holds). No mirror states the
   recognised licences or families, so none is stale. Missing: the changelog entry (`LC8`), a
   stated limit (`LC5`), tests that would fail (`LC4`), `--selftest` coverage (`LC4`).
4. **Security and privacy.** Design altitude: the misread is the publication-surface risk and it
   is real at HEAD (`LC1`, `LC3`, `LC5`); in catalogue terms it is CWE-187, partial string
   comparison. Code altitude: the matcher runs `re.sub(r"\s+", " ", text)` and substring tests,
   all linear; the file read is capped at 8 MiB (`MAX_FILE_BYTES`, ASVS V12.1.1); binary files
   are skipped; nothing is evaluated, deserialised or passed to a shell (ASVS V5.2.4, V5.5); the
   body is never echoed into output, only ids and paths. CWE-1333: at the cap, `identify` took
   0.1–2.3 s on seven hostile bodies and the whole `scan_repo` 11.4 s at worst (2.8 million
   whitespace lines through the marker lookup), growing linearly (1.2, 3.3, 4.9, 9.8 s for 1, 2,
   4, 8 MiB on a loaded machine). `_LICENSEREF_ID` backtracks at most the length of one run and
   was timed inside that. No security finding at code altitude. No personal data is read or
   written by the delta.

### The standing checklist

- **V1 — damaged.** "Clean — repo licence X" over a body that is not X (`LC1`, `LC3`, `LC5`); the
  stated limits omit the recogniser's (`LC5`); claim 6's reach (`LC7`).
- **V2 — re-run.** See the re-run ledger; the third line's recorded text no longer reproduces
  (`LC11`), its exit code does.
- **V3 — one gap.** No mirror names the licences; the changelog line is missing (`LC8`).
- **V4 — holds.** The table is the only home of the list; `coldsweep` for the ids finds no other.
- **V5 — one looseness, no contradiction.** The comment at l.175–178 promises "the more specific
  string first" and the table does not deliver it (`LC1`). Cross-references checked for the rule
  reached: `PROPAGATION.md` l.28–32 does hold the changelog rule; `tools/README.md` § *Three
  checks* does hold the gate's promise; `REPO-STANDARD.md` l.76–77 holds "one permissive default"
  and names no licence list.
- **V6 — done by hand; `/security-review` not run, with grounds.** The scanner reads the
  session's pending diff. This is a landed delta, the worktree was clean, and the skill cannot be
  aimed at a scratch clone from this session; run after this file was edited it would have read
  the brief. Lens 4 above is the code-altitude read.
- **V7 — stated** in the brief and above.

### Per-commit ledger

| Commit | Read body-free | Findings |
|---|---|---|
| `b0bb859b` (the delta) | yes, `coldsweep --commit` | `LC2`, `LC3`, `LC6`, `LC7`, `LC8`; shares `LC4` |
| `5d68d780`, `b2f9c929`, `3d5f09d5` | hunk headers only (`git diff`), no body | none; outside the table |
| `56d55d29` | hunk headers, and `report.py` l.584–593 at HEAD | `LC11` |
| before the delta (`058d4933` and earlier) | code at `b0bb859b^` exercised, no history read | `LC1`, `LC5`, `LC9`; shares `LC4` |

### Re-run ledger

| Line | Brief's result (2026-11-29, `78bf586e`) | Mine (2026-12-20, `8dba6f21`) |
|---|---|---|
| `cd tools && nice -n 10 python3 -m unittest test_licenscan` | 84 tests, OK | 89 tests, OK, rc 0 (later commits added five) |
| `nice -n 10 python3 tools/licenscan.py --selftest` | "selftest OK", rc 0 | same |
| `nice -n 10 python3 tools/licenscan.py .` | clean, "repo licence Apache-2.0", rc 0 | rc 0; headline now "all accepted — nothing live …"; the licence name is only in `--json` (`LC11`) |
| claim 7, scratch repo, `--expect CC0-1.0` | not run by the brief-writer | rc 1 at `b0bb859b^` (expect-mismatch); rc 0 at `b0bb859b` and at HEAD |
| `git log … b0bb859b..HEAD` on the two paths | three commits | four (`56d55d29` landed 2026-12-15) |

Load when the suite ran: 19.9 (1 min). One heavy process at a time, under `nice`.

### Checked and found sound

- Canonical ISC, 0BSD, Zlib and CC0-1.0 from SPDX, the publishers and GitHub's templates each read
  as themselves at HEAD (0BSD read as ISC, and Zlib and CC0 as nothing, at `b0bb859b^`).
- 0BSD with a project preamble → `0BSD`; 0BSD and ISC in one file → `ISC` (the stricter).
- MIT and CC0 in one file, either order → `MIT`; Apache-2.0 with appended MIT, Zlib and CC0
  notices → `Apache-2.0`. A CC0 phrase cannot take a file from a licence listed above it.
- No SPDX text other than CC0-1.0 contains "cc0" at all; CC-BY-4.0 and CC-BY-SA-4.0 alone are
  unrecognised.
- The four aliases and the trove string normalise; `CC0-1.0` resolves as a header and as a
  declaration; `family("CC0-1.0")` is `permissive`.
- The four later commits did not touch the table, aliases, trove map, `family` or
  `normalise_spdx`.
- Resource use on hostile input is bounded and linear (lens 4).

### Follow-up checklist

All for the principal to decide (rule 3); nothing applied. Classes per `REVIEW.md` § *When a
finding is fixed before use*.

- [ ] `160/1730 LC1` (MAJOR, issue): GPL-3.0, MPL-2.0, EPL-2.0 and SPDX's LGPL-3.0 text read as
      themselves; whole-text proof.
- [ ] `160/1730 LC2` (MODERATE, issue): 0BSD's needle ends at the full stop.
- [ ] `160/1730 LC3` (MODERATE, issue): CC0 needs more than its name.
- [ ] `160/1730 LC4` (MODERATE, issue): whole-text fixtures, must-not-match bodies, `--selftest`
      covers the table.
- [ ] `160/1730 LC5` (MODERATE, issue): state the recogniser's limit in `tools/README.md` and the
      docstring; decide whether a multi-signature body becomes an advisory.
- [ ] `160/1730 LC6` (minor): accept or state.
- [ ] `160/1730 LC7` (minor): CC0 classifier reach; the two spellings.
- [ ] `160/1730 LC8` (minor): changelog entry with the adopter action.
- [ ] `160/1730 LC9` (minor): which LICENSE file is the repo's.
- [ ] `160/1730 LC10`–`LC12` (notes): record; `LC12` asks for a fresh prefix next time.
- [ ] Whether any child repo carries GPL-3.0, MPL-2.0, EPL-2.0, a second LICENSE-named file or a
      0BSD body declared as ISC was not checked by this pass (no child was opened).
