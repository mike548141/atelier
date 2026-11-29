# Cold review — `licenscan` reads CC0-1.0, tells 0BSD from ISC, and reads Zlib (`160/1730`)

**Status: BRIEF ONLY — the review has NOT run.**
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
