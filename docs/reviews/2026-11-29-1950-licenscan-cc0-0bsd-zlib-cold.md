# Cold review — `licenscan` reads CC0-1.0, tells 0BSD from ISC, and reads Zlib (`160/1730`)

**Status: REVIEWED 2026-12-20 UTC, acts 1 and 2 written — Not ready to use (the brief's word:
FAIL) on the whole table: 1 MAJOR, 4 MODERATE, 4 minor, 3 notes; the delta's own lines alone,
Sound with findings. Unchanged at reconcile. No finding is decided: all await the principal.**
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

### Reconcile

Act 2, 2026-12-20 UTC, by the same reviewer (`claude-fable-5-2`). Nothing above this heading was
changed. Notes on act-1 findings are notes; act-1 text stands as written.

**Release.** Act 1 was committed and pushed by the orchestrator as `764ee3b3` (checked:
`git log -1` in `<review-worktree>`, tree clean) before anything below was opened. The release
message, received 11:35Z, verbatim with the one absolute path replaced by `<HELD_COPY>` and
re-wrapped:

> Act 1 is committed and pushed (764ee3b3 on main), unrevised; act 2 is released. You may now
> read this one held file, the brief's deferred sibling: "`<HELD_COPY>`" (read-only; do not edit
> or move it). The rule-2 barred records the brief lists for phase 2 (the 160/1730 item, the
> intent record 320/890, prior verdicts, the commit's message body) are now open to you too, per
> the brief's Process. Follow the brief's Phase 2: append `### Reconcile` beneath your act 1
> verdict in the brief file, never revising act-1 text; any finding formed at reconcile marked as
> such; overall line restated. Do NOT fold the sibling into the brief yourself: the orchestrator
> does the fold. Keep appending your review log as before, and clear your scratch directories at
> the end. Same rules as before: write only the brief and your log, no commit or push, run
> datescan on the brief before finishing. End with the restated verdict, the tally and "ACT 2
> SAVED".

It is process only: a path, the order of acts, what to write. It asks nothing about the delta and
asks for no finding to be revised.

**Opened in this act, in this order:** the sibling (4 facts, 9 questions); the item `160/1730`;
the intent record `320/890`; the commit's message body (`git log -1 --format=… b0bb859b`); the
earlier verdict `docs/reviews/2026-08-06-0903-licenscan-e1e2-cold.md` (l.40–60, l.86–112,
l.140–163); and greps over that file, `2026-10-17-0955-licenscan-advisory-tier-cold.md`,
`2026-07-10-post-method-review-batch.md` and `docs/roadmap/` for any earlier record of a
misread licence body. The session log stayed unopened.

#### The commit body and the intent record, screened

| Their claim | Result |
|---|---|
| "Nine new assertions fail on the old scanner" (both) | **confirmed**: the delta's test file run over the pre-delta `tools/` gives 84 tests, 9 failures, all nine the delta's |
| ISC's old needle was 0BSD's opening grant sentence, so a 0BSD LICENSE was named ISC | **confirmed** (act 1: 0BSD → `ISC` at `b0bb859b^`) |
| Zlib was in the permissive family with no text signature | **confirmed** (act 1: Zlib → unrecognised at `b0bb859b^`) |
| the ISC fixture "now holds the real opening paragraph" | **confirmed**; it is still a one-paragraph stub (`LC4`) |
| "check the other public-domain dedications" (what was owed), "the other public-domain and near-PD texts" (what the commit says it checked) | the check stopped at that family. It is the same check that, run over the whole table, finds `LC1`. No overclaim: neither record says the rest of the table was checked |

No claim in either record failed its re-run, and neither contradicts an act-1 finding. One line of
the intent record adds weight to `LC1`: the reporting child, blocked by a wrong expect-mismatch,
"left the licence undeclared, which skips `licenscan` entirely". That is a recorded instance of
what a false block does in practice (the repo leaves the gate), and a GPL-3.0, MPL-2.0 or EPL-2.0
child meets the same block today.

#### Earlier verdicts

- **`LC9` was found and decided before.** The 2026-08-06 verdict's own `LC5` (a note) is the same
  class: several LICENSE-class files, `license_bodies[0]` picking by walk order. The principal's
  decision of 2026-08-06, as that file records it: *"[rejected: accepted as recorded] —
  pre-existing, rare; name-priority machinery not yet earned by the class"*. Rule 3 asks that he
  rule with the earlier word in front of him, so the ask on `LC9` names it. What is new since: the
  earlier probe was `LICENSE` beside `COPYING` and called the order filesystem-dependent; in a git
  tree it is deterministic byte order, a LICENSE in a sub-directory can win over the root file,
  and since this delta a vendored Zlib or CC0 file gives the repo a *name* where it used to give
  "unrecognised". Whether that earns the machinery now is his call; my severity (minor) stands.
- **`LC12` confirmed.** That verdict used `LC1`–`LC5` on this tool, and the code and changelog
  still cite them.
- **`LC1` and `LC5` have no earlier record** in the three verdicts or the board, as far as those
  searches show. The 2026-10-17 pass exercised GPL-3.0 and MPL-2.0 repos from synthetic fixtures,
  the same stub shape `LC4` describes, so it could not have met them.

#### Per finding, against the sibling

| Finding | Sibling | Note |
|---|---|---|
| `LC1` | F4 (the author's first ask: order and overlap "across every entry", "a licence quoted inside another's text") | The author's own question, answered: it fails on three of the table's own licences. Formed in act 1 from the corpus sweep, before F4 was read. Stands, MAJOR. |
| `LC2` | Q5; F4 third ask | Q5 asked whether an ISC variant "loses its id (reads as 0BSD)": yes, any whose clause is not the exact words. F4's third ask (a 0BSD body can no longer pass `--expect ISC`) is confirmed. Stands. |
| `LC3` | F1, F4 second ask, Q1, Q2 | F1's two probes re-run at HEAD: both → `CC0-1.0`, as the brief-writer saw. The author asked whether the one phrase "can fire on a file that merely mentions CC0": it does. **Q2 qualifies my fourth row:** a LICENSE holding only the summary deed is a project that means CC0, so reading it as `CC0-1.0` is defensible, and the second needle I counselled would un-read it. The first three rows carry the finding; weigh the counsel with that cost. Stands. |
| `LC4` | none | Nothing in the sibling touches the tests. Stands. |
| `LC5` | F2, F4, Q1, Q6 | F2 states the mechanism as I found it. Q1: MIT with CC0 in either order → `MIT`, and a preamble naming CC0 above an MIT body → `MIT` too, because table order decides, not text order; prose naming both with neither body → `CC0-1.0` (F1). Q6: the bzip2 texts are read as `BSD-2-Clause` (their opening sentence), before and after the delta. Stands. |
| `LC6` | Q6 | libpng: neither text reads as Zlib; "should it?": no, they are separate SPDX ids. Stands. |
| `LC7` | Q9 | Q9's suffix forms: `CC0-1.0-only`, `CC0-1.0+`, `cc0-only` all normalise to `CC0-1.0`. Those are not SPDX ids, but the strip is generic (`MIT-only` → `MIT`) and pre-dates the delta; harmless, no finding. Stands. |
| `LC8` | F3, Q8 | Same observation, reached independently. Q8: yes, a V3 gap, and the adopters it touches are exactly those whose CI passes `--expect`. Stands. |
| `LC9` | F2 | See *Earlier verdicts*: decided once on 2026-08-06. Stands as minor, with that decision named. |
| `LC10` | F1 third probe, Q4, Q7 | Q4: the older ISC wording is unrecognised now and was before. Q7: a typographic-quote Zlib body is a plausible paste and fails closed; of the other needles only EPL-2.0's (a spaced hyphen) has the same exposure, none holds a quote character. Stands. |
| `LC11`, `LC12` | none | Stand. |

Sibling questions not tied to a finding: **Q3** (does the family need a public-domain member?).
Not for any decision `family()` drives at HEAD: act 1's A4 table shows every blocking verdict
unchanged or tightened. A separate member would earn its place only if the gate started to judge
notice-bearing code inside a no-conditions repo, which it reports as an advisory today.

#### Formed at reconcile

No new finding. Three notes, each marked above where it bears: the earlier decision on `LC9`'s
class; the cost of `LC3`'s counsel to a deed-only LICENSE; the intent record's evidence for
`LC1`'s weight.

**Seeded-question check (rule 1).** The sibling's nine questions aim at CC0, ISC and 0BSD, Zlib
and the changelog, which is where act 1's `LC2`, `LC3`, `LC6`, `LC8` and `LC10` sit. `LC1`, `LC4`,
`LC5` and `LC7` have no seeded question behind them (F4 gestures at `LC1`'s class through the
author's own words). The largest finding lay outside the seeded questions and inside the brief's
scope line.

#### Overall, restated

**Not ready to use (the brief's word: FAIL), on the scope the brief sets, the whole recognition
table: 1 MAJOR (`LC1`, pre-dating the delta), 4 MODERATE, 4 minor, 3 notes. Unchanged by the
reconcile.** On the delta's own lines alone: Sound with findings (PASS-WITH-FINDINGS). Cycle
state under `REVIEW.md` § *When a finding is fixed before use*: the MAJOR is an issue, shown by
command on the publishers' texts, so on the reviewer's classing a fix of it is exercised before
the table is relied on for those three licences, and a re-check scoped to the fixes would be
owed; both are the principal's to decide (rule 3), and until he does nothing is applied.

Added to the follow-up checklist:

- [ ] The ask on `160/1730 LC9` names the 2026-08-06 decision on that class.
- [ ] The ask on `160/1730 LC3` names the deed-only trade-off.

Scratch directories cleared at the end of this act. The orchestrator folds the sibling in below.

---

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-20)

Folded by the pass's headless Opus 5.5 orchestrator (started by drain session
ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3; off-tier, forms no finding). The brief-writer's held
sibling was never committed to the tree: it was held outside the repo from 2026-11-30 and released
to the reviewer (`claude-fable-5-2`) by message only after act 1 was committed and pushed
(`764ee3b3`). Its text follows verbatim. No tool call was refused to the orchestrator or, by its
log, to the reviewer, in either act.

# Deferred — seeded questions and facts for `2026-11-29-1950-licenscan-cc0-0bsd-zlib-cold` (`160/1730`)

Open only after your act-1 findings are committed. Written by a subagent worker (Opus 5.5) of
headless brief-writer session 8a554ca5, 2026-11-29 UTC, at `78bf586e`. These are the brief-writer's
attack angles plus the author's own "what to test hardest" from the item: a floor, never a fence.
Each is a lead to reconcile against, not a finding.

## Facts the brief-writer observed (4)

F1. `identify_license_text` probes at `78bf586e`:
    - `"Code is MIT. Docs are under CC0 1.0 Universal."` → `CC0-1.0`
    - `"Licensed under CC0 1.0 Universal unless noted; some files are GPL."` → `CC0-1.0`
    - the Zlib warranty and altered-versions sentences with typographic quotes (`‘as-is’`) →
      `None` (the needle has ASCII `'as-is'`; only whitespace and case are normalised)
F2. The matcher returns the first entry whose needles are all present, and only `LICENSE_FILENAMES`
    bodies are fed to it (`license_bodies[0]`, the first such file). A body carrying two licences
    returns one id.
F3. A `coldsweep` for `0BSD|CC0` outside `licenscan.py`, its tests and the board found no other
    surface: no `CHANGELOG.md` entry and no `tools/README.md` line names the new recognitions.
F4. The item's author asked hardest about: signature order and overlap across every entry, not only
    the three touched (a body carrying two families' phrases, a licence quoted inside another's
    text); whether a single-phrase CC0 signature can fire on a file that merely mentions CC0; that a
    0BSD body can no longer pass an `--expect ISC`.

## Seeded questions (9)

Q1. F1: a dual-licence `LICENSE` ("MIT for code, CC0 for docs") is read as MIT because MIT is
    earlier; reversed wording, or a preamble that names CC0 above an MIT body, gives what? Is either
    a misread the gate's contract would call wrong (A2)?
Q2. Is "CC0 1.0 Universal" present in the canonical SPDX CC0 text exactly as the needle expects
    (case and spacing aside), and in the common short-form `LICENSE` files projects actually ship
    (some ship only the summary deed, not the legal code)?
Q3. CC0 1.0 § 4(a) says no trademark or patent rights are waived or licensed. Is "permissive" the
    right family for every decision `family()` drives (e.g. a permissive repo licence over a CC0
    dependency, or the reverse), or does the family need a public-domain member?
Q4. Older ISC texts (and OpenBSD's template) say "modify, and distribute" without "/or". Are they
    read as anything now, and were they before?
Q5. With ISC now requiring the notice clause, is there any ISC variant that loses its id (reads as
    0BSD) because its notice clause is worded differently?
Q6. Zlib: the libpng licence and the bzip2 licence share Zlib-like clauses. Does either now read as
    Zlib, and should it?
Q7. F1's typographic quote miss: is a smart-quoted Zlib body a realistic input (licences pasted
    from web pages), and is the same normalisation gap in other needles (`as-is`, `"AS IS"`)?
Q8. F3: is the absence of a changelog line a V3 gap for adopters whose CI uses `--expect`?
Q9. Are the new aliases (`cc0`, `cc0 1.0`) consistent with how `normalise_spdx` strips suffixes, so
    that `CC0-1.0-only` or `CC0-1.0+` do not normalise to something surprising?

---

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

Appended verbatim by the orchestrator at the fold; no token in it needed a placeholder.

# Review log — atelier 160/1730 (licenscan CC0 / 0BSD / Zlib cold pass)

Reviewer: claude-fable-5-2. Worktree named `<review-worktree>` below. All times UTC.

## Act 1

- 2026-12-20T11:12Z `uptime`: load 35 / 72 / 54 (high; other passes live). `date -u` checked.
  `git status --short` clean. No earlier log for this pass existed (fresh start, not a resume).
- Read the brief `docs/reviews/2026-11-29-1950-licenscan-cc0-0bsd-zlib-cold.md` whole (262 lines).
- Read `docs/method/REVIEW.md` lines 25–669 (rules 1–4, four lenses, re-run rule, V1–V7, lifecycle).
  Noted: verdict words from 2026-12-13 are Sound / Sound with findings / Not ready to use; the
  brief (2026-11-29) asks for PASS / PASS-WITH-FINDINGS / FAIL. Will give both.
- Skipped the session-log step of the read order (rule 2). Did not open docs/sessions/.
- `git merge-base --is-ancestor b0bb859b HEAD` rc=0. HEAD = 8dba6f21.
- `python3 tools/coldsweep.py --root <review-worktree> --commit b0bb859b --path tools/licenscan.py
  --path tools/test_licenscan.py`: subject, stat, diff of 2 files; body not printed; 3 board-store
  files left out. Delta = +18/-2 in licenscan.py (PERMISSIVE gains CC0-1.0; ISC gets a second
  needle; Zlib and CC0-1.0 signatures appended after 0BSD; 4 aliases; 1 trove classifier) and +42/-1
  in test_licenscan.py (ISC fixture lengthened; ZERO_BSD, ZLIB, CC0 fixtures; 5 tests).
- `git log --format='%h %ad %s' --date=short b0bb859b..HEAD -- tools/licenscan.py
  tools/test_licenscan.py`: 4 commits (5d68d780, b2f9c929, 3d5f09d5, 56d55d29); the brief knew 3.
- Read `tools/licenscan.py` at HEAD whole (1042 lines).
  - Noted l.241, l.554-556: the code cites earlier findings `LC4`, `LC1`, `LC2` "ruled 2026-08-06".
    The brief prescribes prefix `LC` for this pass -> id collision candidate (note).
- Scratch: `mktemp -d` -> `<scratch>`; sparse clone (text/ only, depth 1) of
  github.com/spdx/license-list-data at 8ef412d (2026-12-16), 831 text files. Read-only fetch.
- `<scratch>/scripts/sweep.py` (run `python3 -I`): imports licenscan from the worktree, runs
  `identify_license_text` over (a) the canonical body of each of the 17 table ids, (b) all 831 texts.
  RESULT (a), HEAD: 13 of 17 read as themselves. MISREAD: GPL-3.0-only/-or-later -> AGPL-3.0;
  LGPL-3.0-only/-or-later -> AGPL-3.0; MPL-2.0 -> AGPL-3.0; EPL-2.0 -> GPL-2.0.
  ISC, 0BSD, Zlib, CC0-1.0 canonical: each read as itself. ISC canonical also satisfies 0BSD's
  needle (order protects it).
  RESULT (b), foreign SPDX texts read as a table id: AGPL-3.0 x15 (incl. CECILL-2.1, MVT-1.1,
  OSET-PL-2.1); GPL-2.0 x22 (incl. LGPL-2.0, Python-2.0.1, Vim, LPPL, CECILL-2.0); Apache-2.0 x5
  (FSL-1.1-ALv2, SHL-*); BSD-3-Clause x30 (incl. BSD-4-Clause, Sleepycat); BSD-2-Clause x60 (incl.
  Apache-1.0/1.1, OpenSSL, PHP-3.x, ZPL, bzip2); MIT x38 (incl. JSON, OFL-1.x, FSL-1.1-MIT, NCSA,
  MIT-0); ISC x1 (pkgconf); Unlicense x1; Zlib x4 (CryptoSwift, Cube, deprecated_Nunit,
  zlib-acknowledgement); 0BSD x0; CC0-1.0 x0; MPL-2.0 x0; EPL-2.0 x0 (nothing, itself included).
- Located the phrases behind the canonical misreads: GPL-3.0 s.13 "Use with the GNU Affero General
  Public License" + "version 3" (GPL-3.0-only.txt l.182-183); MPL-2.0 s.1.12 names GPL 2.0, LGPL 2.1
  and AGPL 3.0 (MPL-2.0.txt l.69); EPL-2.0 "Secondary License" names "GNU General Public License,
  Version 2.0" (EPL-2.0.txt l.28); SPDX's LGPL-3.0 text appends the GPL-3.0 body (l.73 onward).
- Fetched publisher texts (read-only): gnu.org gpl-3.0.txt, lgpl-3.0.txt; mozilla.org MPL 2.0
  index.txt; eclipse.org EPL-2.0.txt; creativecommons.org CC0 legalcode.txt (two gnu.org fetches
  failed: agpl/gpl-2.0 reset or timeout, lgpl-2.1 a 302 page, deleted). Sparse clone of
  github/choosealicense.com `_licenses` at 08dc3d0 (47 templates, front matter stripped).
  `<scratch>/scripts/upstream.py` RESULT at HEAD: gpl-3.0 -> AGPL-3.0 (both sources); mpl-2.0 ->
  AGPL-3.0 (both); epl-2.0 -> GPL-2.0 (both); lgpl-3.0 standalone -> LGPL-3.0 (correct; only SPDX's
  composite text misreads); cc0, 0bsd, isc, zlib templates each read as themselves. Also: cecill-2.1
  -> AGPL-3.0, lppl-1.3c and vim -> GPL-2.0, bsd-4-clause -> BSD-3-Clause, ofl-1.1/ncsa/mit-0 -> MIT.
- `git archive b0bb859b^ tools | tar -x` into `<scratch>/pre` (058d4933), same for b0bb859b into
  `<scratch>/at`. Same sweeps at PRE: identical misreads for GPL-3.0/LGPL-3.0(SPDX)/MPL-2.0/EPL-2.0,
  so they pre-date the delta; PRE also 0BSD -> ISC (the reported defect), Zlib/CC0 -> None.
- Re-run lines (load 19.9 at start): `cd tools && nice -n 10 python3 -m unittest test_licenscan`
  -> Ran 89 tests, OK, rc=0 (brief saw 84; later commits added tests). `--selftest` -> "selftest
  OK", rc=0. `licenscan.py <review-worktree>` -> rc=0, headline "all accepted — nothing live;
  excused, not absent: 7 declaration(s) by allow-marker, 2 file(s) by .licenscanignore"; the words
  "repo licence Apache-2.0" the brief recorded are NOT in the human output at HEAD (since 56d55d29,
  report.pass_head l.584-593 drops the clean detail whenever anything is excused); `--json` still
  has repo_license = Apache-2.0.
- floor.py l.1782-1788: the floor runs `licenscan --expect {licence} {scope}`, opt-in on a declared
  `licence`. So under the floor every scan is an --expect scan.
- `python3 tools/checklist.py --root . --brief <brief> --commit b0bb859b`: 7 shared, 0 local, 4 brief
  sections. Worked through below.
- Claim 7 re-driven: scratch repo (SPDX CC0-1.0 text as LICENSE, .atelier-floor.json licence
  CC0-1.0, README). `licenscan.py --expect CC0-1.0`: PRE rc=1 (expect-mismatch high +
  unknown-license advisory); at b0bb859b rc=0 "clean — repo licence CC0-1.0"; HEAD rc=0 same. With a
  pyproject declaring CC0-1.0 too: rc=0. CONFIRMED.
- `<scratch>/scripts/variants.py` (PRE vs HEAD `identify_license_text`, then --expect at HEAD).
  Delta-caused changes of reading:
  - ISC grant sentence + reworded retention clause ("are included in all copies" / "appears"):
    PRE ISC -> HEAD 0BSD; passes `--expect 0BSD` clean.
  - ISC grant sentence + an invented non-commercial condition, no notice clause: PRE ISC -> HEAD
    0BSD; passes `--expect 0BSD` clean. (0BSD's needle ends "is hereby granted" with no full stop,
    so any ", provided that ..." continuation still matches.)
  - proprietary text + third-party notice quoting Zlib: PRE None -> HEAD Zlib, `--expect Zlib` clean.
  - zlib-acknowledgement: PRE None -> HEAD Zlib.
  - proprietary text saying "NOT released under CC0 1.0 Universal": PRE None -> HEAD CC0-1.0,
    `--expect CC0-1.0` clean, no advisory.
  - CC-BY-SA-4.0 body + one line "sample data is CC0 1.0 Universal": PRE None -> HEAD CC0-1.0.
  - CC-BY-4.0 + CC0 full text in one file: HEAD CC0-1.0. CC0 deed title alone: CC0-1.0.
  Sound: 0BSD canonical blocks under --expect ISC; ISC canonical blocks under --expect 0BSD; 0BSD
  with preamble -> 0BSD; 0BSD+ISC in one file -> ISC; MIT+CC0 either order -> MIT; Apache + quoted
  MIT/Zlib/CC0 -> Apache-2.0; CC0 with no-break spaces -> CC0-1.0; CC-BY-SA-4.0 alone -> None.
  Friction (not silent): Zlib with smart or double quotes -> None; ISC "and distribute" (an
  SPDX-accepted ISC variant) -> None and blocks --expect ISC (PRE the same); CC0 short waiver -> None.
  Pre-existing: MIT + one line naming "GNU General Public License version 2" -> GPL-2.0;
  proprietary + quoted MIT -> MIT.
- Read `tools/README.md` l.38-48 and l.1040-1110 (the gate's contract): "LICENSE present +
  recognised ... a LICENSE body no known SPDX licence matches" is read as custom; limits list names
  header blindness only; no list of recognised licences anywhere outside the code.
- `coldsweep` (with the brief's two --also-exclude) for "0BSD|CC0|Zlib|_TEXT_SIGNATURES|PERMISSIVE"
  and for "\bISC\b|BSD-3-Clause|Unlicense|MPL-2\.0|EPL-2\.0|BSL-1\.0": outside licenscan.py and its
  test, the only hit is this pass's title in docs/ROADMAP.md. So the table is the one home (V4 ok).
- `grep -n -i "320/890\|cc0\|0bsd" CHANGELOG.md`: no hit. Other tool changes of 2026-11-23 each
  carry an entry with an "Adopter action" line (CHANGELOG l.1079-1221). PROPAGATION.md l.28-32:
  "CHANGELOG.md carries one human-readable line per doctrine change". -> candidate LC (no entry).
  Disclosure: CHANGELOG l.4807 shows one line naming earlier findings "LC1/LC2" (a reasonless
  hatch closed); read no further.
- `git show --stat --format='%h %ad' b0bb859b` (no subject/body placeholders, so no body printed):
  5 files, 2 code + 3 board-store.
- REPO-STANDARD.md l.76-79: "LICENSE — one permissive default, chosen per repo. The house default is
  Apache-2.0". skills/repo/scan.md l.28-30 runs `licenscan.py .` by hand with no --expect.
- Mutation run, `<scratch>/scripts/mutate.py` on a `git archive HEAD tools` copy; each mutant: the
  89-test module then --selftest. KILLED: M1 ISC back to one needle (test_zero_bsd_is_not_isc); M2
  0BSD before ISC (test_isc); M7 CC0 out of PERMISSIVE (test_cc0); M12 trove entry removed; M13
  alias removed; M14 Zlib signature removed. SURVIVED (suite green): M3 Zlib without needle 2; M4
  Zlib without needle 1; M5 CC0 first in table; M6 Zlib first in table; M8 CC0 also in
  STRONG_COPYLEFT; M9 ISC with only the retention needle; M10 0BSD needle shortened to the bare
  grant opening; M11 CC0 needle weakened to "cc0"; M15 Zlib needle 1 loosened to "as-is".
  --selftest passed on every mutant, M14 included (it holds no CC0/0BSD/Zlib/ISC check).
- Several LICENSE files: scratch git repos. Root LICENSE = MIT plus `3rdparty/zlib/LICENSE` (Zlib)
  and `Data/LICENSE` (CC0): HEAD prints "clean — repo licence Zlib", repo_license_path
  3rdparty/zlib/LICENSE; PRE read the same file as unrecognised. Root MIT + `Data/LICENSE` (CC0):
  HEAD `--expect CC0-1.0` clean; `--expect MIT` blocks. Cause: scan_repo l.541 takes
  license_bodies[0], first in walk order (git ls-files byte order: digits, capitals and dot-names
  sort before "LICENSE"). Pre-existing; the delta changes the name it yields.
- `<scratch>/scripts/more.py`: claim 6 spellings all normalise at HEAD (None at PRE). Not
  normalised: "Creative Commons Zero v1.0 Universal" (SPDX's full name), badge forms "CC0_1.0",
  "CC0--1.0". `declarations_in` on a pyproject whose classifiers hold only the CC0 trove string ->
  [] (the extractor's pattern l.318-319 needs "OSI Approved ::"); MIT LICENSE + CC0 classifier ->
  no finding; control MIT LICENSE + OSI Apache classifier -> high mismatch. -> candidate LC.
  A4 matrix PRE->HEAD: copyleft header under a CC0 body blocks in both; permissive header under CC0
  body: advisory unknown-license -> advisory mismatch; CC0 header under Apache/MIT/GPL-2.0 repo:
  advisory unknown-declaration -> advisory mismatch; pyproject MIT or GPL against a CC0 body:
  nothing -> high mismatch; pyproject CC0 against MIT body: advisory -> high mismatch. No block
  lost, none added that the README's table would call wrong. A4 CONFIRMED.
  Hostile bodies at the 8 MiB cap: identify 0.1-2.3 s; scan_repo worst 11.4 s (alternating
  whitespace, 2.8M lines through the marker lookup); 1/2/4/8 MiB = 1.2/3.3/4.9/9.8 s, linear.
- `<scratch>/scripts/counsel.py`: across 831 SPDX texts the HEAD 0BSD needle is in 0BSD, ISC,
  pkgconf; with a trailing full stop, in 0BSD only. "cc0 1.0 universal" and any "cc0" are in
  CC0-1.0 only (no other SPDX text names CC0). ISC "and distribute" grant: ISC-Veillard, OSSP,
  TU-Berlin-2.0, curl. Trial table (GNU titles as "title version N" adjacency): GPL-3.0, LGPL-3.0,
  MPL-2.0, EPL-2.0 canonical all read as themselves; counsel only, not applied.
- Catalogue check (read-only fetch): CWE-1333 "Inefficient Regular Expression Complexity", CWE-187
  "Partial String Comparison" (titles confirmed from cwe.mitre.org); OWASP ASVS 4.0.3 V5.1.3/5.1.4,
  5.2.2, 5.2.4, 5.5.x and V12.1.1 read from the OWASP/ASVS repository.
- `git diff b0bb859b HEAD -- tools/licenscan.py` hunk headers + `-U0 | grep` for the table, alias,
  trove, family and normalise names: no hit; test diff touches none of the delta's fixtures. The 4
  later commits leave the table, aliases and families as the delta left them.
- CLI capture, HEAD: gnu.org gpl-3.0.txt as LICENSE + pyproject `GPL-3.0-or-later`, `--expect
  GPL-3.0` -> rc=1, "LICENSE is AGPL-3.0 but --expect GPL-3.0 was asserted" and "pyproject declares
  GPL-3.0 but LICENSE is AGPL-3.0 — the repo contradicts itself". Same body, pyproject
  `AGPL-3.0-only`, `--expect AGPL-3.0` -> rc=0 "clean — repo licence AGPL-3.0, all declarations
  agree". mozilla.org MPL 2.0 text, no --expect -> rc=0 "clean — repo licence AGPL-3.0"; `--expect
  MPL-2.0` -> rc=1.
- `<scratch>/scripts/hatch.py`: a scoped or blanket allow-marker in the LICENSE does not clear a
  wrong expect-mismatch; dropping LICENSE from the scan yields no-license (high). No hatch.
- spdx/license-list-XML src/ISC.xml l.20: "and<optional>/or</optional> distribute" (the older
  "and distribute" wording is ISC by SPDX's template; l.10 notes the 2007 change). Zlib.xml l.15
  has the straight-quote 'as-is'.
- test_licenscan.py l.1-50 and the IdentifyText list: every body fixture is a 1-3 line stub
  ("fictional fixture — the SPDX shape is what's under test"); no fixture is a whole licence text;
  no test asserts a body is NOT a given id for the delta's three.
- /security-review: NOT RUN. It reads the session's pending diff; this is a landed delta and the
  worktree is clean, and the skill cannot be aimed at a scratch clone from here. Code-altitude read
  done by hand against ASVS V5/V12.1.1, CWE-1333, CWE-187 (above).
- Tool calls refused: none so far.
- Candidate findings fixed for act 1: LC1 (MAJOR) canonical GPL-3.0/MPL-2.0/EPL-2.0/LGPL-3.0(SPDX)
  misread, pre-dates delta; LC2 (MODERATE) 0BSD needle takes any conditioned ISC grant; LC3
  (MODERATE) CC0 by one name-phrase; LC4 (MODERATE) tests: stubs, no negatives, 9/15 mutants live;
  LC5 (MODERATE) presence-not-identity design, 197 foreign SPDX texts read as table ids, limit
  unstated; LC6 (minor) Zlib needles shared by 4 variants with added duties; LC7 (minor) CC0
  classifier unreachable from pyproject scan, common spellings unread; LC8 (minor) no changelog
  entry; LC9 (minor) first LICENSE-named file in walk order is the repo licence; LC10 (note)
  fail-closed variants; LC11 (note) pass line drops the licence name when anything is excused;
  LC12 (note) `LC` prefix collides with earlier licenscan findings.
- `<scratch>/scripts/verify.py`: counts quoted in the verdict re-derived: 197 foreign SPDX texts
  read as a table id at HEAD (58 as a GNU id); trial table: all 17 canonical read as themselves, 24
  foreign as a GNU id, 27 texts become unrecognised, none takes a new wrong id. CryptoSwift and
  zlib-acknowledgement: acknowledgement "is required"; Cube: "appreciated but is not required".
- Act 1 appended to the brief below a `---` divider (2026-12-20 UTC); Status line updated. Scans of
  the brief: datescan clean rc=0; reviewscan clean; leakscan clean rc=0; secretscan clean rc=0;
  wrapscan/spellscan exempt docs/reviews by ignore file. Non-table lines <= 100 characters.
- `git status --short`: only the brief modified. No commit, no push. Sibling not opened or sought.
- ACT 1 SAVED. Waiting for the orchestrator's release message. Scratch kept for act 2.

## Act 2

- 2026-12-20T11:35Z release message received from the orchestrator: act 1 committed and pushed as
  764ee3b3, unrevised; sibling released at `<HELD_COPY>`. `git log -1` in the worktree shows
  764ee3b3 "reviews: 160/1730 act 1, ..."; `git status --short` clean.
- Read the sibling whole (4 facts F1-F4, 9 questions Q1-Q9). Did not edit or move it.
- Read item `docs/roadmap/160-doctrine-review-owed/1730-...md` whole; intent record
  `docs/roadmap/320-child-filed-findings-via-pointing-up/890-...md` whole; the commit body with
  `git log -1 --format='%an%n%ad%n%s%n%n%b' b0bb859b`.
- Commit body / intent claim "nine new assertions fail on the old scanner": copied the delta's
  test file (from `git archive b0bb859b tools`) over a copy of the pre-delta tools and ran
  `python3 -m unittest test_licenscan`: Ran 84, FAILED (failures=9): test_expect_cc0_on_a_cc0_body,
  test_cc0, test_zero_bsd_is_not_isc, test_zlib, test_cc0_spellings x5. CONFIRMED.
- Prior verdicts: `ls docs/reviews | grep -i licen` -> 2026-08-06-0903-licenscan-e1e2-cold.md,
  2026-10-17-0955-licenscan-advisory-tier-cold.md. Read the first at l.40-60, l.86-112, l.140-163:
  it used ids LC1-LC5; its LC5 (note) = several LICENSE-class files, `license_bodies[0]` picks by
  walk order; decided 2026-08-06 "[rejected: accepted as recorded] — pre-existing, rare;
  name-priority machinery not yet earned by the class". -> my LC9 is the same class, already
  decided once. Grepped both verdicts, the 2026-07-10 batch and docs/roadmap for the canonical
  misread (signature / identify_license_text / needle / "as AGPL" / whole-text fixtures): no earlier
  record of GPL-3.0, MPL-2.0 or EPL-2.0 bodies being misread; the 2026-10-17 pass used synthetic
  fixtures (its l.454-462). LC1 is new to the record as far as these searches show.
- Sibling F1 re-run at HEAD: "Code is MIT. Docs are under CC0 1.0 Universal." -> CC0-1.0;
  "Licensed under CC0 1.0 Universal unless noted; some files are GPL." -> CC0-1.0. Matches.
- Sibling Q9: normalise_spdx("CC0-1.0-only"), ("CC0-1.0+"), ("CC0-1.0-or-later"), ("cc0+"),
  ("cc0-only"), ("CC0 license") -> CC0-1.0 each; same generosity for every id ("MIT-only" -> MIT,
  "Zlib-only" -> Zlib). Pre-existing suffix strip; harmless; no finding.
- Sibling Q7: only Zlib's needle holds a quote character; EPL-2.0's holds a spaced hyphen. No
  other needle has the gap.
- No new finding formed at reconcile. Notes to add: LC9 already decided once (2026-08-06 LC5);
  LC3's fourth row (deed title only) is the weakest row and the counsel's second needle would
  un-read a deed-only LICENSE; intent record shows a false block made a child drop its declaration
  (supports LC1's weight).
- `### Reconcile` appended beneath the act-1 verdict (2026-12-20 UTC); Status line updated; act-1
  text untouched (`git diff -U0` against 764ee3b3 removes only the three Status lines). Scans of the
  brief after act 2: datescan, reviewscan, leakscan, secretscan, linkscan, pathscan, conflictscan
  all clean, rc=0. Only the brief is modified; no commit, no push. Sibling not edited, moved or
  folded (the orchestrator folds it).
- Scratch directory removed (`rm -rf <scratch>`; `ls` confirms it is gone).
- Tool calls refused in act 2: none.
- Overall restated: Not ready to use (FAIL) on the whole table: 1 MAJOR, 4 MODERATE, 4 minor,
  3 notes; the delta's own lines alone, Sound with findings. ACT 2 SAVED.
