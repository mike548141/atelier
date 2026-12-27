# Cold review — `leakscan`'s G3 reader for Office and PDF metadata (`160/1600`)

**Status: VERDICT WRITTEN (acts 1 and 2), 2026-12-27 UTC — Not ready to use (FAIL in this brief's
words): 3 MAJOR · 5 MODERATE · 5 minor · 4 notes (one MODERATE formed at reconcile). Nothing is
decided or applied: every finding is the principal's (rule 3). The held sibling and the review
log are folded in below the reconcile by the orchestrator.**
Briefed 2026-11-29 UTC by a subagent worker (Opus 5.5) of headless brief-writer 8a554ca5
for the 2026-11-30 drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1600-rule-4-cold-pass-queued-office-pdf-metadata-reader.md`

**Pass type:** cold pass on a blocking guard's new read surface, per `docs/method/REVIEW.md` rule 4:
`leakscan` is the floor's personal-data gate (doctrine by function, rule 3), and this delta makes
it parse untrusted zip, XML and PDF bytes in every child that runs atelier's tools.
**Tier:** the principal-named review tier (currently Fable), checked at selection by whoever takes
the pass. A session that cannot run on it stops (rule 4).
**Approval, as the item records it:** the principal, 2026-11-17 UTC, his pick verbatim: *"API
credit if parity"* (option text: *"Run them on the API credit lane where a pass can match laptop
quality; any that can't wait for the drain."*). So the pass runs on the API credit lane only where
it reaches laptop parity, and otherwise in his weekly drain, which is where this brief is aimed.
Whoever takes it checks the lane question at selection; this brief does not decide it.
**Size of this pass:** medium to large: about 810 lines added to `tools/leakscan.py` (the *G3
documents* block and its wiring), 454 lines of tests, and README text, in one commit.

## Why it earns a review

The reader is first-of-kind on this floor: a standard-library parser of hostile binary formats
inside a gate whose green exit is read as "nothing personal is in this commit". Its worst failures,
in order:

1. **A silent false negative.** A document carrying an author, a company, a comment or a custom
   property that names a person passes as clean, because the reader looked at the wrong revision,
   part or stream, or decided "nothing to read" where it should have said `unknown`.
2. **A parser that can be made to misbehave by its input**: memory or time blown by a crafted zip
   or PDF (a decompression bomb, an XML entity expansion, a window or budget that does not bound
   what it claims), on a pre-commit hook or CI job.
3. **A parser that crashes the scan** where it should fail closed.

The tests were written with the reader; the estate probe that grounds it is one snapshot; and
normal use, in a public repo that tracks no documents, never exercises it at all.

## Spawn provenance

- **Author of the work under review:** a worker dispatched by queue run `78ca9153` (Opus 5.5,
  principal-opened, 2026-11-16 UTC), per the item. The run queued this pass and neither takes nor
  briefs it.
- **Who wrote this brief:** an Opus 5.5 subagent worker of headless brief-writer session
  `8a554ca5`, started 2026-11-29 UTC by the principal's review drain to write briefs for owed
  passes. Neither the worker nor `8a554ca5` wrote any of this delta. **Off-tier for review,
  disclosed: the brief-writer forms no finding and writes no severity**, and stops after writing.
  It ran no review and used no Fable model.
- **Barred from running this pass:** session `8a554ca5` and its workers (whoever writes a brief does
  not run it), and session `78ca9153` with everything it started. Session `08cd3b95` and queue run
  `c7a1e36e`, which later changed this delta's rollout (below), should not take it either.
- **Contact, disclosed (rule 4):** the worker's only instructions came from `8a554ca5`: the item
  numbers, the order, the rules of the brief-writing run, and one provenance correction (how to name
  the worker here). They carried no framing of the work. No contact with the author session or its
  workers.
- **Who reviews:** a fresh session on the review tier, started for this pass by a session that
  passes rule 4's criterion. An orchestrator may hold the context partition and commit the records
  off-tier, only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch brief; `REVIEW.md` rules 1–4 and the standing checklist; the brief skill; two prior briefs
  for house form (brief halves only); the item `160/1600` whole, **including its "what to test
  hardest" line** (the author's seeded questions, carried in the sibling, not here); the intent
  record `115/390` whole, **including its built note and estate probe**; the items `115/480` and
  `115/490` whole (the later rollout changes, with their authors' accounts); the reader's code at
  HEAD and the commit's stat; commit subjects through `git log`; the results of the re-run lines
  below. It did **not** open any prior verdict, the session log, the census file, or any commit's
  message body. Its harness also loaded user-level and repo instruction files, which hold private
  context this brief does not carry. Everything evaluative it formed is in the held sibling.

## The acceptance test

`docs/method/SECRETS.md` and `docs/PERSONAL-DATA.md` (what may not be published), `tools/README.md`
§ *Binary files (G3)* (the gate's contract: a named set blocks until a reasoned line keeps it; what
cannot be read is `unknown`, never clean), and `REVIEW.md` V1 applied to the gate's silence. The
principal's answer that commissioned it, *"Build the reader"*, and the option text it picked (a
~300–450 line standard-library reader for Office then PDF metadata under the binary-file check,
plus one review-tier cold pass) are on the intent record; his later answer on the rollout,
*"Move both to blocking from today"* (2026-11-20), is on `115/480`. Both are quoted here because
they bear on the pass; the records' other content is barred until phase 2.

## What the work is

- **`51720d97`** — `leakscan: G3 reads Office and PDF metadata, warning until 2027-01-18 (115/390)`,
  on `main`, 2026-11-16 UTC.

Delta paths: `tools/leakscan.py` (the *G3 documents* block, its set descriptions and its wiring into
the metadata dispatch), `tools/test_leakscan.py` (classes `OfficeReader`, `PdfReader`,
`DocumentGate`, `DocumentBoundedMemory` and others), `tools/test_report.py`, `tools/README.md`. The
commit also creates this pass's item and edits the intent record and the board index; those are
barred until phase 2.

**The rollout has moved since.** The subject's "warning until 2027-01-18" is no longer true at HEAD:
`5c2fc7e6` (2026-11-20, `115/480`) set the documents cut-off to 2026-11-20 on the principal's
answer, and `dd429d19` (2026-11-23, `115/490`) removed the warn-only path and `DOCUMENT_UNTIL`. So
**the reader blocks at HEAD**. Review the reader as a blocking gate, at HEAD; read those two commits
only as far as they change this delta's code.

First confirm the tree holds the delta, then read it body-free:

```
git merge-base --is-ancestor 51720d97 HEAD; echo $?
python3 tools/coldsweep.py --root . --commit 51720d97 --path tools/leakscan.py \
  --path tools/test_leakscan.py --path tools/test_report.py --path tools/README.md
python3 tools/coldsweep.py --root . --commit 5c2fc7e6 --path tools/leakscan.py
python3 tools/coldsweep.py --root . --commit dd429d19 --path tools/leakscan.py
```

Plain `git show` is barred: it prints the message body (the author's account) before the diff, and
reading is atomic (rule 1). Then see what else has landed on `tools/leakscan.py` since (ten commits
when this brief was written, at `78bf586e`), and read anything that touches the documents block the
same way:

```
git log --format='%h %ad %s' --date=short 51720d97..HEAD -- tools/leakscan.py
```

## The claims the delta makes

Extracted from the delta's comments, set descriptions and README text, not evaluated here. They are
the author's claims to test, not settled scope. Name your own load-bearing assumptions first
(lens 1).

1. The zip is opened "only inside caps": the end-of-central-directory record is read first, and a
   Zip64 archive, more than `_ZIP_MAX_MEMBERS` members or a central directory over
   `_ZIP_MAX_CD_BYTES` is `unknown` "before `zipfile` builds its member list"; a zip declaring more
   than `_ZIP_MAX_UNCOMPRESSED` in all is `unknown` too.
2. Only the property and comment parts are inflated, each through `read(cap + 1)` so a member that
   inflates past `META_SEGMENT_CAP` is refused "whatever its header claims", under a whole-file
   budget of parts and bytes.
3. XML is parsed by expat as a stream, never a tree, with a DOCTYPE, an entity declaration or an
   external entity refused, "which closes entity expansion".
4. A zip with no `[Content_Types].xml` is not an Office file and is not read.
5. Office properties gate only where a person or organisation is named (core `creator`,
   `lastModifiedBy`; app `Company`, `Manager`); every other value is text-scanned; custom properties
   gate field by field; comment parts gate as one set.
6. A PDF is read in bounded windows, never whole: the trailer's last `/Info` reference ("the newest
   revision's"), any `/Encrypt`, object streams, XMP packets and XML metadata streams; streams are
   inflated with `zlib` only, each to `META_SEGMENT_CAP` and all to `_PDF_INFLATE_BUDGET`.
7. PDF `Author` and every non-standard Info key gate as `pdf-info`; Title, Subject, Keywords,
   Creator, Producer and the dates are text-scanned only; a PDF's XMP is the `xmp` set.
8. An encrypted PDF, an Info reference that resolves to nothing readable, or a stream the reader
   cannot decode is `unknown`, never clean; a reader that raises "fails CLOSED".
9. What it cannot see is listed: a document's body, tracked changes, embedded files and images,
   macros, external links, legacy `.doc`/`.xls`, OpenDocument, strings in an encrypted PDF.
10. Standard library only; memory is bounded (the `DocumentBoundedMemory` test).
11. The estate probe: no sibling's blocking findings or exit code changed; 53 new warnings in three
    siblings (as the intent record states it).

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and live
behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in scope,
and a non-goal that fences off the risk is a finding.

**Non-goals:** the image walkers (PNG, JPEG, WebP, Exif, IPTC, XMP-in-images) except where the
documents block shares their code (`META_SEGMENT_CAP`, the XMP walker, `_inflate`); the G3 file gate
and its manifest; the ipv4 user-agent skip (its own pass, `160/1640`); the rollout decisions of
`115/480` and `115/490` as decisions. That the reader now blocks, and what that means for each claim
above, is **in scope**.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else. Is
   a metadata-only read the right first cut against what a document can hide? Is the split between
   gating fields and text-scanned fields (claims 5 and 7) the right line, and is the Office/PDF-Info
   rule consistent with PDF XMP gating every field? Is "not an Office file, not read" (claim 4) and
   "last `/Info`" (claim 6) a place a false negative lives? Is a reader of about 800 lines the right
   size against the commissioned 300–450?
2. **Correctness & quality.** Re-drive claims 1–10 with crafted fixtures built by a scratch script
   under your scratchpad: zips with a fake or duplicated end record, lying headers, duplicate member
   names, Zip64 markers, oversized members and encrypted members; XML with a DOCTYPE, an internal
   subset, entities, deep nesting and namespaced attributes; PDFs with incremental updates, object
   streams, hex and UTF-16 strings, a `/Info` token split across a window boundary, non-Flate
   filters, predictors, and an `/Encrypt` key. For each, say what the reader returns and whether
   that is `unknown`, a finding, or clean. Record each overclaim against the text that makes it.
3. **Completeness / harvest.** Every surface that states the reader's contract agrees at HEAD (V3,
   V5): the code comments, the set descriptions, `tools/README.md` § *Binary files (G3)*,
   `CHANGELOG.md`, and anything still saying "warning until 2027-01-18". One home for the caps and
   the field lists (V4). Mutate scratch copies of the reader (remove a cap, a refusal, a fail-closed
   branch) to find tests that stay green on a broken reader.
4. **Security & privacy**, mandatory, and the centre of this pass. At code altitude: the parser is
   an input-handling surface for hostile bytes; check it against an open catalogue (OWASP ASVS V5
   and V12 file handling, CWE-409 decompression bombs, CWE-776 XML entity expansion, CWE-611 XXE,
   CWE-400 resource exhaustion, CWE-834 excessive iteration). Measure time and peak memory on your
   worst fixtures (`/usr/bin/time -l` on macOS), with the inputs capped so the probe cannot harm the
   machine. At design altitude: what the reader puts in its output (a finding quotes an excerpt of a
   value it found; is that excerpt itself a leak on CI logs?), and what it over-collects. Aim
   `/security-review` at the code only from a clean tree, as *House rules* says; weigh a clean pass
   over markdown as nothing.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Load-bearing assumptions to attack

Falsifiable; damage each with a probe or confirm it by re-driving it.

- A1. No crafted zip, XML part or PDF makes the reader use memory or time beyond what its caps
  state.
- A2. Every path by which the reader fails to read something ends in `unknown`, never in clean.
- A3. A document that names a person in any field the reader claims to see is reported.
- A4. The reader sees the same zip `zipfile` sees: the caps are checked on the structure that is
  later opened.
- A5. The estate figures (claim 11) reproduce, or the method is recorded well enough to re-derive.

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, on 2026-11-29 UTC, at `78bf586e`, from
`tools/`, single-process under `nice`; its observed results:

```
cd tools && nice -n 10 python3 -m unittest test_leakscan   # Ran 481 tests, OK (about 200 s)
cd tools && nice -n 10 python3 -m unittest test_report     # Ran 112 tests, OK
nice -n 10 python3 tools/leakscan.py --selftest            # "selftest OK"
```

Check `uptime` first (load average was between about 70 and 100 when these ran: other passes share
this machine), run one heavy line at a time, and read exit codes explicitly. To run only the
document classes while you work: `cd tools && nice -n 10 python3 -m unittest
test_leakscan.OfficeReader test_leakscan.PdfReader test_leakscan.DocumentGate
test_leakscan.DocumentBoundedMemory` (not run by the brief-writer on its own; the full module above
covers them).

**The estate probe.** Claim 11 is an asserted proof in scope, and its meaning has changed: the 53
were warnings then and would block now. Re-derive it read-only if your machine holds the sibling
repos: run `leakscan` from your worktree over each with documents read, and report counts only (how
many repos track Office or PDF files, findings by set, how many `unknown`, and how many you judge
true positives, with why), never a repo name, path, file name or value. If the corpus has moved,
say what you measured instead. The brief-writer did not run this.

## House rules for this run

- **Live systems:** read-only reads of live systems as needed; no live writes. A check that needs a
  write is marked NOT RUN, with why. No push, no write to GitHub, no network service changed.
- **Never print a secret** or any personal data. Documents in sibling repos are read only through
  `leakscan` and reported by count and class; quote none of their values. Fixtures are synthetic,
  built by your own script, and carry invented names only.
- **Probe safely:** a crafted bomb is capped by construction (build it to a size that would exceed
  the reader's cap by a small factor, not by gigabytes), run under a time limit, and deleted when
  you finish.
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
the author's own questions), every commit's message body, and beyond their first line:

- `docs/roadmap/115-guardrail-architecture-mike-commissioned/390-investigate-scanning-inside-binary-files.md`
  (the intent record; its built note carries the author's account and estate probe)
- `docs/roadmap/115-guardrail-architecture-mike-commissioned/480-both-leakscan-metadata-cut-offs-move-to-today.md`
  and `docs/roadmap/115-guardrail-architecture-mike-commissioned/490-remove-leakscan-s-dead-type-level-and-document-warn-paths.md`
  (the later rollout changes, with their authors' measured reach; the principal's answer they hold
  is quoted above)
- `docs/method/census/2026-11-16-1206-binary-kinds-investigation.md` (the authoring run's census
  and ranking: the author's case for the approach; the reader's comments cite it, and you open it
  in phase 2 to reconcile, not before)

The board index, `docs/ROADMAP.md`, lists items by title; read no further in it than a title.

**This brief's held-back sibling is not in the tree.** Whoever orchestrates the pass holds it
outside the repo and every worktree, and releases it to you only after your act 1 is committed; by
count it holds 12 questions and 4 facts. Never look for it in git history, other checkouts,
scratchpads or temporary directories. Run by hand with no orchestrator, you open it yourself, as a
deliberate second act, after act 1 is committed, and disclose when.
*(Orchestrator, 2026-12-27: released after act 1 landed as `d13f8575`; now folded verbatim
below the verdict, under* Deferred sibling, folded below the verdict*.)*

The delta's own comments, set descriptions, tests and README text carry the author's account of
why; they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/115-guardrail-architecture-mike-commissioned/390-investigate-scanning-inside-binary-files.md \
  --also-exclude docs/roadmap/115-guardrail-architecture-mike-commissioned/480-both-leakscan-metadata-cut-offs-move-to-today.md \
  --also-exclude docs/roadmap/115-guardrail-architecture-mike-commissioned/490-remove-leakscan-s-dead-type-level-and-document-warn-paths.md \
  --also-exclude docs/method/census/2026-11-16-1206-binary-kinds-investigation.md \
  "office-props|office-custom|office-comments|pdf-info|_ooxml_metadata|_pdf_metadata|DOCUMENT_UNTIL"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Phase 1 (act 1).** Reproduce the floor first; work the lenses, your own assumptions, A1–A5 and the
re-run list. Append your verdict below a `---` divider in THIS file: provenance repeated (how you
were spawned, your tier and lane, any orchestrator with its spawn prompt and release message quoted
with paths replaced by placeholders, what you read, the UTC day), per-lens answers, V1–V7 each
answered or discharged with grounds, each load-bearing assumption damaged or confirmed with its
probe, a per-commit ledger (read body-free yes/no, findings by id), findings with stable IDs (prefix
`DR`: `DR1`, `DR2`, …) and severities (MAJOR / MODERATE / minor / note), an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts, a re-run ledger and a follow-up checklist. **Record your
method beside them** (`REVIEW.md` § *The lifecycle*): what you examined, in what order, for which
check, what you left out and why; every check with its exact command or file and line and its
result; for every finding and non-finding, the evidence and the criterion that decides it. Then
STOP: act 1 is committed, unrevised, **before** the sibling is opened. Edit no other file.

**Phase 2 (act 2).** Open the sibling and the barred records; screen the commits' bodies; append
`### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions and the
author's account, any finding formed at reconcile marked as such, and the overall line restated.
Never revise act-1 text. Then fold the sibling in below the reconcile.

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept beneath it.

---

# Verdict (act 1) — cold pass `160/1600`, 2026-12-27 UTC

**Not ready to use** (this brief's word: **FAIL**) — **3 MAJOR · 4 MODERATE · 5 minor · 4 notes**
(16 findings, `DR1`–`DR16`). The word judges the work, not the review (`REVIEW.md` § *The
lifecycle*, step 3): the pass finished and every part the brief asks for was done.

In one paragraph: on Office files the reader does what it says for ordinary documents, and it fails
closed on the hostile ones I built, with the cost and cap gaps below. On PDFs its green cannot be
relied on. A PDF with no NUL byte in its first 8 KiB never reaches it (`DR1`, shown with a real
library's default output), and an author removed by an incremental save is still in the bytes while
the file reads clean (`DR2`, shown with a real library). The central safety claim, that a zip part
"that inflates past the cap is refused whatever its header claims", is false for bzip2, LZMA and
zstd parts: a 503-byte file made the reader inflate 64 MiB (`DR3`). Nothing here argues for taking
the reader out: it only ever adds blocks, so it is safer running than absent while these are
decided.

## Provenance (rule 4, V7)

- **Reviewer:** a fresh subagent session, model id **`claude-fable-5-2`** (Fable, the named review
  tier), which holds no memory of the authoring or briefing sessions. Local lane (the principal's
  weekly drain on this machine); I did not weigh the API-credit lane question, which the brief
  leaves to whoever selects.
- **Spawned by** headless per-pass orchestrator session `406637a6` (Opus 5.5, off-tier), itself
  started for this pass by drain session `6c31d9bd`. The orchestrator holds the context partition
  and commits the records; by its own statement it forms no finding and writes no severity. I
  received one message from it before act 1 (the spawn prompt, quoted below) and none since. It
  asked no question about the delta and pointed at no risk.
- **Barred set:** taken by the orchestrator from the brief as stated (`8a554ca5` and its workers,
  `78ca9153` and all it started, `08cd3b95`, queue run `c7a1e36e`); it says it checked itself and
  the drain session against that list. I cannot check session lineage from inside the pass.
- **Approval:** as the orchestrator reports it, the principal approved this pass on 2026-12-27
  about 11:10 UTC by typing the review run command with no further words.
- **Review worktree:** `<WORKTREE>`, HEAD `7271d7ca` at start, clean before and after every run. I
  wrote only this file and my review log. Fixtures and scripts lived under `<SCRATCHPAD>/r1600/`.
- **Contact with the author or brief-writer:** none.
- **What I read, in order:** this brief whole; `REVIEW.md` lines 1–672 and 805–893; the three
  commits body-free through `coldsweep --commit` (no plain `git show` at any point); `leakscan.py`
  at HEAD lines 44–60, 597–625, 1013–1160, 1180–1368, 1700–1740, 2030–2260, 2460–3240 (the whole
  documents block and its dispatch), 3340–3640, 3689–3724, 3760–3934, 4120–4165, 4370–4392;
  `test_leakscan.py` 4840–5384; `tools/README.md` 22–34, 424–432, 596–662, 706–735;
  `CHANGELOG.md` 1958–1972 and 2190–2200; `PROPAGATION.md` 24–34 and 388–416;
  `REPO-STANDARD.md` 70–76; `SECRETS.md` 262–292; `PERSONAL-DATA.md` 1–30; `estate.py` 1–60;
  CPython 3.14.6's `zipfile` (`_EndRecData`, `_EndRecData64`, `_RealGetContents`,
  `ZipExtFile._read1/_read2`).
- **Exposure, disclosed.** (1) A harvest sweep with `coldsweep` and the brief's five exclusions
  printed two body lines of board item `115/460` (the ipv4 item, a non-goal, not on the barred
  list). They say document hits "warn until 2027-01-18"; I took from them only the stale-date
  point in `DR9`. The same sweep printed one-line hits from other items about unrelated
  "warn-first" rollouts. (2) `git log` subjects for the 20 later commits on `leakscan.py`, some of
  which name other passes' finding ids; no bodies. (3) The harness loaded the repo's `CLAUDE.md`
  and a user-level instruction file holding private context, none of it about this delta, none
  carried here. (4) The scratchpad the harness gave me is shared with the orchestrator session
  and holds three small log files of its own; I did not open them. I did not open the session
  log, `docs/ROADMAP.md`, any prior verdict, any `160-…` item beyond this one's title, the three
  barred `115/…` records, the census file, any commit message body, or the held sibling.
  `--include-barred` was never used.
- **What the orchestrator told me.** The spawn prompt, verbatim. As the rule for a public repo
  requires, every absolute path in it is replaced by a named placeholder (`<WORKTREE>`,
  `<REVIEW_LOG>`); nothing else is changed. The act-2 release message is quoted under
  *Reconcile* when it arrives, since act-1 text is not revised.

```text
You are the cold reviewer for one rule-4 review pass in the atelier repo. This message is your whole instruction list, together with the brief it points you to.

WHO YOU ARE AND WHAT YOU REVIEW
- Item: `atelier:160/1600` (board item `docs/roadmap/160-doctrine-review-owed/1600-rule-4-cold-pass-queued-office-pdf-metadata-reader.md` — read no further in it than its title; the brief bars the rest until act 2).
- Worktree: `<WORKTREE>`. Use absolute paths and `git -C "<worktree>"` everywhere; never `cd`. Double-quote every path you put in a shell command (a path may hold a space). Where the brief says to run something "from tools/" or with a relative path, pass the absolute path instead, or use `git -C`/`--root` forms; if a command truly needs a working directory, run it in a subshell `( cd "<path>" && ... )` and say so in your log.
- Brief: `<WORKTREE>/docs/reviews/2026-11-29-1947-office-pdf-metadata-reader-cold.md`. Read it in full first and follow it; use `docs/method/REVIEW.md` for the verdict shape (rules 1–4, the standing checklist V1–V7, § The lifecycle).

START-UP READING
- Skip the repo's session-log step (`docs/sessions/`), whatever the repo's CLAUDE.md read order says: the log is on the barred list (REVIEW.md rule 2), and the brief says so too. If you meet any of it anyway, disclose what.

PROVENANCE (put this in your verdict's provenance)
- Review tier: Fable, checked at selection.
- You were spawned by headless per-pass orchestrator session 406637a6 (Opus 5.5, off-tier), which was started for this pass by drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb. The orchestrator holds the context partition and commits the records; it forms no finding and writes no severity.
- Barred sessions, from the brief: 8a554ca5 and its workers, 78ca9153 and everything it started, 08cd3b95, queue run c7a1e36e. Neither the orchestrator nor the drain session is one of them, was started or instructed by one of them, wrote the brief, or wrote the delta. Barred-set choice: the orchestrator took the brief's barred list as stated and checked itself and the drain session against it.
- The principal approved this pass on Mon 2026-12-28 ~00:10 NZDT (2026-12-27 ~11:10 UTC) by typing the review run command with no further words, his standing form for ordering the weekly review drain.
- Quote in your verdict's provenance what the orchestrator told you: this spawn prompt, the act-2 release message and any resume message, verbatim (REVIEW.md rule 4), so a reader can check that the orchestrator formed no finding. This repo is PUBLIC: in each quoted message replace every absolute path with a named placeholder — `<WORKTREE>` for the worktree, `<REVIEW_LOG>` for the review log path, `<HELD_COPY>` for the held sibling path (and `<SCRATCHPAD>` for your scratchpad if any appears) — and say in the verdict that you did so.

THE MODEL YOU RUN AS
- State in the verdict's provenance the model you find yourself running as (its exact model id as you know it). If that is not a Fable model, stop at once, review nothing, write nothing, and reply to the orchestrator saying so.

THE PARTITION
- The brief's held-back sibling was removed from the tree on purpose. Never look for it in git history, other checkouts, scratchpads or temp directories. The orchestrator releases it to you after act 1 is committed.

THE REVIEW LOG
- A review earns trust only if its method can be checked. Keep a running log at `<REVIEW_LOG>` (outside the repo, so it survives a reboot; create it). Record: each check and its result, with the exact command or file and line; each candidate finding with its evidence and the criterion that decides it; each point checked and not raised. Enough for a third party to re-run the method and reach the same verdict. No secrets or live captures in it. Keep the wording to checks and evidence.
- This is a fresh pass and no log existed at that path when you were spawned.
- Private while running: until act 2 is saved, no other session reads, edits or comments on the log or steers the review, except on the principal's order or to stop harm. At the fold the orchestrator appends it verbatim to the review under "Review log (reviewer, verbatim; private while the pass ran, opened at the fold)" and deletes the file. If you are ever revived mid-pass, read your own log first.

WHAT YOU MAY WRITE
- The review log, and otherwise only the brief file: act 1 below a `---` divider, an updated Status line, the file's own column width (prose wrapped at about 100 columns), absolute ISO 8601 dates from `date -u`. Scratch fixtures and scripts go only in your own scratchpad, and are deleted when you finish.

LIVE SYSTEMS
- Read-only reads as the review needs them. A verb of unsure effect counts as a write. No live write of any kind: a check that needs one is NOT RUN, with the reason. Allowlist fields before printing, because provider reads can carry credentials, and leave no captures in scratch.

LOAD
- Several review passes run at once on this machine. Check `uptime` before heavy runs. Run any test suite under `nice -n 10`, one suite at a time, single process (no parallel runners), foreground with a long timeout, and prefer the targeted tests a finding needs over the whole suite where the brief allows; the brief's re-run obligation lines are still run in full.

THE WHOLE REVIEW
- Every part the brief and REVIEW.md ask for is done in full, in both acts: each file read whole where the brief says to read it, each re-run line run. No part is skipped, sampled or cut short to finish sooner. A part that truly cannot be done is named NOT DONE, with the reason, beside the verdict, never left for a reader to infer.

WHAT YOU MUST NOT DO
- Commit or push (the orchestrator commits); open GUI apps; print a secret or personal data; write to a live system.

PUBLIC REPO
- Refer to orchestrators by session id only. Never write a private repo's name or path, a home path, or any estate fact; child repos are reported by count only, as the brief says.

HOW TO FINISH
- Act 1: append your verdict to the brief below a `---` divider as the brief's Process section asks, update the Status line, then reply to the orchestrator with: the verdict line, the tally, the brief path, and the words "ACT 1 SAVED". Then wait: the orchestrator commits act 1 and sends you the release for act 2.
- Act 2 (only after the release message): read the one file it names and the records the brief unbars, append `### Reconcile` beneath your verdict without revising act-1 text, and reply ending with "ACT 2 SAVED". The orchestrator folds the sibling in afterwards; you do not need to.
```

## Parts not done, or done another way

- **`/security-review`: NOT RUN, discharged on grounds** (lens 4, V6). It reads the session's
  pending diff. This delta is landed and my worktree is read-only to me but for this file, so the
  scanner could only be aimed by making the delta pending in a tree I may not write, or by running
  it with this brief dirty, which `REVIEW.md` forbids. The code-altitude read was done by hand
  against CWE-409, 776, 611, 400, 834, 117/150 and 22, and ASVS 4.0 items 5.5.2 and 12.1.2.
- **No Office application was opened** (not allowed in this run), so what Word or Excel does with
  an odd zip is not known; `DR12` is a risk for that reason.
- **No decompression probe above 64 MiB**, and no run on another OS or Python (3.14.6 with expat
  2.8.1 here). The scale-up in `DR3` is arithmetic from the measured point.
- **One background run:** the 24 surviving mutants against the whole suite ran as one background
  process (about 35 minutes) while I read; nothing heavy ran beside it.
- **Unittest and `checklist.py` runs used a subshell `cd`** (`( cd <WORKTREE>/tools && … )`), as
  the modules import by name.
- Nothing else the brief or `REVIEW.md` asks for was skipped or sampled.

## Method

A third party can re-run this from the review log, folded in below at the end of the pass; it
holds every command, fixture and result. In outline, and in order:

1. Read the brief, the rules, then the delta: the commit diffs body-free, and the documents block
   whole at HEAD. A line comparison of the block at `51720d97` and at HEAD shows one changed
   docstring sentence (`2a07900f`), so **the reader at HEAD is the delta's reader**.
2. Named my own load-bearing assumptions before probing (lens 1, below).
3. Built synthetic fixtures with scratch scripts (invented names only) and drove the reader
   directly (`inspect_media_fields`), through the gate (`check_binary`) and through the CLI
   (`leakscan.py --root … --terms <empty file>`), about 150 fixtures in 14 scripts: zips, XML parts,
   PDFs, two real-library writers (pypdf 6.14.2, openpyxl 3.1.5).
4. Measured time and peak memory per file in its own process under
   `nice -n 10 /usr/bin/time -l` with a CPU limit, one at a time.
5. Mutated a scratch copy of the reader 46 ways, one at a time, against the four document test
   classes and the selftest; re-ran every survivor against the whole `test_leakscan` and
   `test_report` modules.
6. Swept the contract's surfaces with `coldsweep` (lens 3), ran the re-run lines, then the estate
   probe (read-only, counts only).

Left out, and why: the image walkers and the G3 manifest (non-goals), except the shared
`_looks_binary` test, which decides whether the reader runs at all and is therefore the delta's
wiring; the ipv4 skip (its own pass); the rollout decisions as decisions.

## Lens 1 — approach and assumptions

**My own load-bearing assumptions, named first, and how each fared.**

| # | Assumption the reader's worth rests on | Result |
|---|---|---|
| LA1 | A document reaches the reader at all (it is keyed on "binary", then on magic bytes) | **False for PDFs with no early NUL** — `DR1` |
| LA2 | The zip caps are checked on the structure `zipfile` then opens (= A4) | **False** — `DR4` |
| LA3 | The last `/Info` reference and the object found by text search are what the file discloses | **False** — `DR2`, `DR6` |
| LA4 | XMP found by signature is all the XMP there is | False for unwrapped or untyped streams — `DR6` |
| LA5 | Every not-read path ends in `unknown` (= A2) | **False** in a dozen reproduced forms — `DR1`, `DR2`, `DR6`, `DR12` |
| LA6 | A budget is charged on every path that does work | **False** — `DR3`, `DR5` |
| LA7 | What the reader hands on (text to the line scanner, labels to the report) is cheap and safe | Text: bounded, linear, slow at the cap (`DR5`). Labels: unsafe — `DR7` |
| LA8 | The tests fail when a cap, refusal or fail-closed branch is removed | **False** for 23 of 46 — `DR8` |

**The brief's lens-1 questions.**

- *Is a metadata-only read the right first cut?* Yes, as a cut: it reads the carriers that most
  often name the author without parsing page content, and the file line still requires a person
  to look. The cut is drawn less cleanly than it reads, though: carriers of the same kind sit
  outside it unnamed (`DR11`), most visibly PDF review comments beside gated Office comments.
- *Is the gate/scan split the right line, and consistent?* The split (people-naming fields gate,
  the rest is text-scanned) is defensible. It is not applied consistently: a PDF's XMP gates
  every field while its Info dictionary and an Office file gate only the people fields, so the
  same fact (a title, a producer) needs a reasoned line in one carrier and none in the other
  (`DR13`). That errs toward noise, not toward a miss.
- *Is "not an Office file, not read" (claim 4) a place a false negative lives?* Not for real
  Office files (Word will not open a package without the part). The neighbouring choices are:
  which copy of `[Content_Types].xml` counts, and which member spellings match (`DR12`).
- *Is "last `/Info`" a place a false negative lives?* **Yes, the main one on the PDF side**
  (`DR2`).
- *Is about 800 lines the right size against 300–450?* The block is about 660 lines at HEAD (811
  added by the commit, with the warn path since removed). I do not find fat in it: object
  streams, XMP streams and the zip pre-check are each needed for the reader to see ordinary
  modern files. The honest reading is that a safe parser of two hostile formats does not fit in
  450 lines, and at 660 it still has the gaps below. Whether the principal was told the size
  doubled is a reconcile question (`DR14`).

## Lens 2 — correctness: the claims, re-driven

| Claim | Result | Evidence |
|---|---|---|
| 1 zip opened only inside caps, `unknown` before `zipfile` builds its list | **False twice** | `DR4` |
| 2 parts inflate to the cap whatever the header claims | True for deflate; **false for bzip2, LZMA, zstd** | `DR3` |
| 3 XML streamed; DOCTYPE, entity, external entity refused | **Holds** (five fixtures); untested (`DR8`) | X1–X5, X17–X19 |
| 4 no `[Content_Types].xml`, not read | Holds as stated | Z8b; `DR12` on the edges |
| 5 Office gating fields, text scan, custom fields, comments | Holds on ordinary files and a real openpyxl workbook | Z0, Z3a/b, X6–X8, X13–X15, X20–X23, RW3 |
| 6 PDF in bounded windows; last `/Info`; streams to 1 MiB each and 64 MiB a file | Windows hold. "Newest revision" is not always what is read (`DR2`). The 64 MiB budget is not charged on a failed inflation (`DR5`) | P4a, R1–R3, P1c, perf table |
| 7 Author and non-standard keys gate; standard keys text-scanned | Holds for direct strings; a standard key held as a reference, array or dictionary is neither scanned nor flagged (`DR6`) | P0, P3a–P3i |
| 8 encrypted, unresolved Info, undecodable stream are `unknown`; a raising reader fails closed | The listed cases hold. The wider sentence "never clean" does not (`DR6`). The fail-closed branch works when reached (H1, H2) and no test pins it (`DR8`) | P6a/b, P2b–P2g, P5b–P5d, P13a/b |
| 9 what it cannot see is listed | The list is formally complete ("everything but the metadata above") and its examples omit the carriers most like the gated ones (`DR11`), earlier PDF revisions (`DR2`) and text-judged PDFs (`DR1`) | X25–X28, U1–U4 |
| 10 standard library only; memory bounded | Standard library: holds. Memory: bounded for benign padding, which is all the test proves; not for `DR3`, `DR4` | imports; p3, p9 |
| 11 estate figures | "Three siblings" reproduces; 53 does not re-derive today (`DR15`) | estate probe |

What each hostile fixture returned is tabulated in the review log (Z*, C*, X*, P*, R*, U*, H*).
In brief: every deflate bomb, lying header, encrypted or unsupported member, truncated or broken
zip, DOCTYPE or entity, non-Flate or predictor stream and `/Encrypt` key came back `unknown`; the
clean results are the ones the findings list.

## Lens 3 — completeness and harvest

- **Surfaces at HEAD.** `leakscan.py`'s head docstring, G3 header and cut-off notes agree with the
  code (no warn path remains). `tools/README.md` § *Binary files (G3)* agrees on sets, fields and
  cap numbers, and still names a removed constant (`DR9`). `CHANGELOG.md` has entries for the
  date move and the warn-path removal and **none for the reader's landing** (`DR10`). One board
  item still says the reader warns until 2027-01-18 (`DR9`).
- **One home (V4).** Caps and field lists live in constants and are restated by value in the set
  descriptions and the README. They agree today; nothing binds them (`DR16`).
- **Tests on a broken reader.** 46 single-change mutants; 20 killed; 26 survive the four document
  classes and the selftest, three of them harmlessly; the 24 re-run against the whole of
  `test_leakscan` and `test_report` all still pass (`DR8`).

## Lens 4 — security and privacy

**Code altitude**, against the open catalogue the brief names:

| Vector | Result |
|---|---|
| CWE-409 decompression bomb | Deflate: bounded. bzip2, LZMA, zstd parts: **unbounded** (`DR3`). PDF Flate streams: bounded per stream |
| CWE-776 entity expansion, CWE-611 external entities | Closed (X1–X5); parameter entities never parsed |
| CWE-400 resource exhaustion | Memory grows with file size past the stated caps (`DR4`); 120 MiB and 25 s from an 18 KiB file inside the caps (`DR5`) |
| CWE-834 excessive iteration | 68 s of CPU from a 3.4 KiB PDF (`DR5`) |
| CWE-117 / CWE-150 output neutralisation | Member names reach the terminal raw (`DR7`) |
| CWE-22 path traversal | Not reachable: nothing is extracted; names are used only as labels |
| Regular-expression cost | Seven PDF patterns and the dictionary parser linear on every shape tried |
| ASVS 5.5.2, 12.1.2 | XML parser configured restrictively; decompression limit incomplete (`DR3`) |

**Design altitude.** What the reader puts in its output: a gate finding prints set names, field
names and part labels, never a value. A text hit prints the rule engine's standing excerpt (first
three and last two characters, and the length), which is not this delta's and is not raised here.
Custom-property names and Info keys are printed, and written to the manifest, percent-encoded;
they are already in the tracked file, so the report and the manifest publish nothing the file
does not. The reader over-collects nothing: values live in memory for the scan and are not
written anywhere. The one output defect is `DR7`.

Mechanical floor: `/security-review` not run, on the grounds above.

## Standing checklist

- **V1 no claim stronger than its evidence.** Bites: `DR1`, `DR3`, `DR4`, `DR9`.
- **V2 re-run recorded proofs.** The three re-run lines pass (ledger below). The estate proof
  does not re-derive as a number (`DR15`).
- **V3 mirror sweep.** `DR9` (README, a board item), `DR10` (CHANGELOG). No child template, skill
  or hook text describes the reader (swept).
- **V4 one fact, one home.** `DR16`.
- **V5 no contradiction.** The README's "blocks like an image's until a line keeps it" against
  `DR1`; `inspect_media_fields`'s "peak memory is independent of the file's size" against `DR3`
  and `DR4`. Cross-references checked for the rule reached: `PROPAGATION.md` lines 28–32 hold
  the CHANGELOG rule `DR10` cites; the README's census path exists and I have not opened it
  (barred), so the rule it reaches is unchecked until act 2.
- **V6 security and privacy.** Lens 4 above; `/security-review` discharged with grounds.
- **V7 provenance.** Stated in the brief and repeated above.

## The brief's assumptions

- **A1** (no input drives memory or time past the caps): **damaged** — `DR3`, `DR4`, `DR5`.
- **A2** (every not-read path ends in `unknown`): **damaged** — `DR1`, `DR2`, `DR6`, `DR12`.
- **A3** (a named person in a field the reader claims to see is reported): **holds for Office
  files as ordinarily written; damaged for PDFs** — `DR1`, `DR2`.
- **A4** (the caps are checked on the structure later opened): **damaged** — `DR4`.
- **A5** (the estate figures reproduce or re-derive): **partly** — `DR15`.

## Findings

Each finding names its **class** (`REVIEW.md` § *When a finding is fixed before use*): an *issue*
is shown happening by a command I ran; a *risk* is not. Security findings carry a
recurrence-prevention step. The work is doctrine by function, so every finding is the principal's
to decide (rule 3): all recorded, nothing applied. Counsel is labelled and sits beneath its
finding. Line numbers are `tools/leakscan.py` at HEAD unless a file is named.

### DR1 — MAJOR — a PDF with no NUL byte in its first 8 KiB never reaches the reader

**Class: issue, of the silent kind** (a check that reads green while not checking).

The reader runs only for a file `_looks_binary_file` calls binary, and that test is "a NUL byte in
the first 8192 bytes" (lines 1151–1152, 1712–1717; full-tree plane 3507–3515, staged plane
4147–4158). A zip always has one. A PDF need not: its conventional binary comment is four bytes
above 127, not NULs, and a file whose first streams are ASCII-encoded, or which has none in its
first 8 KiB, is all text to this test. Such a file is line-scanned as text: no `pdf-info` gate, no
`xmp` gate, no `unknown`, and no file gate either.

Reproduced, each from a clean scratch tree with an empty term list:

- pypdf 6.14.2, default `PdfWriter`, one blank page, `/Author` set to an invented name: 468
  bytes, 0 NUL bytes. `leakscan.py --root <dir> <dir>` prints "leakscan clean" and exits 0. The
  reader called directly on the same bytes returns `pdf-info:Author`.
- A hand-built PDF in the layout another common Python library writes by default (ASCII85 over
  Flate): same result, exit 0. The same bytes with one added `%`-comment line holding a NUL: exit
  1, `binary-metadata → pdf-info: pdf-info:Author` and `binary-unlisted`.
- Estate: 1 of the 27 tracked PDFs in the sibling repos is judged text today and has never
  reached the reader (it happens to carry nothing the reader would gate).

What still protects such a file: the text scan reads its literal strings, so a name on the term
list or an email address in `/Author (…)` is a hit. A name not on the list, or any value in a hex
or UTF-16 string, passes.

The tests cannot see this: the suite's PDF fixture writes its binary comment as `%\x00\xe2\xe3`
(`test_leakscan.py` line 4884), commented "so it is read as a binary". Real writers do not put a
NUL there. `tools/README.md` line 604 ("Office and PDF files: their metadata, read") and line 608
("each document set blocks like an image's") carry no such condition; the general note at lines
29–31 says a file with an early NUL is gated as a binary and does not say what follows for a PDF
without one.

*Counsel:* decide the reader's dispatch by magic bytes (`%PDF-` in the first 1024 bytes, as line
3102 already tests) before the NUL test, on both planes; give the suite a fixture with a real
binary comment; say in the README what happens to a text-judged PDF until then.

### DR2 — MAJOR — the Info dictionary is read from one revision, and not always the newest

**Class: issue, of the silent kind.**

A PDF saved incrementally keeps every earlier revision in its bytes. The reader takes the last
`/Info N G R` in the file (lines 2999–3001), then the last top-level `N G obj` (2963–2970), and
reports that one dictionary.

(a) **An author removed by an incremental save is still in the file, and the file reads clean.**
Reproduced with pypdf 6.14.2: write a PDF with `/Author`; reopen with
`PdfWriter(reader, incremental=True)`; delete `/Author`; write. The file grows from 468 to 675
bytes, the original bytes are its prefix, the invented name is still in it, and the reader returns
no set at all. Hand-built forms of the same thing (new Info object number; same number redefined;
author only in an old object stream) all return clean (R1–R3). As I understand those tools (general knowledge, not run here), an ordinary "edit the properties
and save" in the common desktop editor is an incremental save, and the best-known command-line
metadata tool edits PDFs this way by design. So the natural answer to a `pdf-info:Author` block ("strip every set
and field you do not need", the report's own remedy, line 3926) can turn the gate green with the
name still published. XMP is not affected: packets are found by signature in every revision.

(b) **"Newest" is not what the object search implements.** Any top-level definition wins over any
object-stream definition, whatever their order in the file (2968–2970 return before the object
streams are searched). A first revision with a clean top-level Info and a later revision that
redefines it, with an author, inside an object stream reads clean and shows the old value (P1c).

Neither case is in the cannot-see list, and the code comment and README both say "newest"
(lines 2500–2501; README line 644).

*Counsel:* read every revision: every distinct `/Info` target, every top-level definition of it
and every object-stream copy, and gate the union. It is cheaper than getting "newest" right and it
is the reading a leak gate wants. Say in the README that stripping must rewrite the file.

### DR3 — MAJOR — a zip part compressed with bzip2, LZMA or zstd is inflated without limit

**Class: issue. Security: severity MAJOR (availability; fails closed).**

`part()` reads through `m.read(META_SEGMENT_CAP + 1)` (line 2646), and the block comment says a
member "that inflates past `META_SEGMENT_CAP` is refused at the cap whatever its header claims"
(lines 2481–2483; README lines 640–641). That bounds what `read` returns, not what is inflated.
CPython's `ZipExtFile._read1` passes a maximum length to the decompressor for deflate only; for
every other method it calls `decompress(data)` on up to the requested number of *compressed*
bytes and trims to the declared size afterwards. The declared-size guard (line 2640) reads the
header an attacker writes.

Reproduced, one process per file, member declares 100 bytes and holds 64 MiB of zeros:

| part's method | file on disk | reader's answer | peak memory |
|---|---|---|---|
| (ordinary docx, for scale) | 574 bytes | gate | 21.6 MiB |
| deflate | 65,656 bytes | `office-props:unknown` | 23.9 MiB |
| bzip2 | **503 bytes** | `office-props:unknown` | **153.2 MiB** |
| LZMA | 9,975 bytes | `office-props:unknown` | 157.7 MiB |
| zstd (Python 3.14) | 2,490 bytes | `office-props:unknown` | 152.0 MiB |

The answer is right (`unknown`); the memory is not bounded. I stopped at 64 MiB on purpose. The
ratio is the format's: a single `read` hands the decompressor up to 1 MiB of compressed input, and
64 MiB of zeros is 79 bytes of bzip2 (measured), so a part of one kilobyte asks for about 800 MiB
and one of a few kilobytes for gigabytes. The
handler at line 3111 would catch a `MemoryError`; the operating system may act first. It needs no
Office part name: `[Content_Types].xml` itself goes through `part()` (line 2655).

*Recurrence-prevention step:* refuse any member whose `compress_type` is not stored or deflate
before opening it (Office writes nothing else), and add a test per method that fails when the
refusal is removed (see `DR8`). More generally: a cap claimed for a library call is proved by a
fixture that lies to the library, never by reading the call.

### DR4 — MODERATE — the zip caps are checked on a record `zipfile` does not use

**Class: issue. Security: severity MODERATE (memory and time grow with file size; fails closed).**

(a) **Zip64 hidden behind a full-length comment.** `_zip_refusal` looks for the Zip64 locator
only when the end record sits at index 20 or later of the tail it read (the `at >= 20` guard,
line 2604). With a 65,535-byte archive comment the end record is at index 0 and the locator lies
just outside the tail. `zipfile` reads the locator wherever the end record is, and takes its
member count and directory size from the Zip64 record whatever the 32-bit fields say. Reproduced:
32-bit record declares one member and a 46-byte directory; `_zip_refusal` returns None; `zipfile`
builds 200,002 members; the reader then reports "Office zip of 200002 members, past the 10000
cap: not read", a sentence that shows the list was built past both caps. 10.9 MiB file: 152 MiB
peak (ordinary file: 22 MiB), 1.8 s. Both grow in step with the file.

(b) **The member count checked is a field `zipfile` never reads.** `_RealGetContents` loops on
the directory's size, not the count. A record that says 2 members over a 0.77 MiB directory of
15,002 passes `_zip_refusal`, and the list is built before line 2629 fires. Here the 1 MiB
directory cap does bound it (about 22,800 entries), so this limb is an overclaim in the text
("before `zipfile` builds its member list", lines 2476–2479), not a hole.

*Recurrence-prevention step:* refuse on the locator signature at `record offset − 20` read from
the file, not from the tail slice; or parse the directory yourself to the caps and hand `zipfile`
nothing it has not been measured against. Test with the hidden-locator fixture.

### DR5 — MODERATE — the caps bound bytes, not work: seconds to a minute of CPU from a tiny file

**Class: issue. Security: severity MODERATE (availability; fails closed).**

| fixture | on disk | wall time | peak memory | cause |
|---|---|---|---|---|
| one object stream, 64 `/Type /ObjStm` marks in its dictionary, index naming the Info object 30,000 times | **3.4 KiB** | **67.7 s** | 41 MiB | every mark re-inflates the same stream (2972–2973); every index pair that names the object copies a slice of up to 1 MiB (2984–2987) |
| 64 `<?xpacket begin` starts sharing one 1 MiB body | 1 MiB | 65.1 s | 92 MiB | each start re-reads and re-scans up to 1 MiB (3051–3060) |
| 15 Office parts of 1 MiB of empty elements | 17.8 KiB | 24.6 s | 120 MiB | inside the stated caps; a Python callback per element (2554–2576) |
| 15 comment parts of 1 MiB of text | 55.7 KiB | 15.1 s | 42 MiB | inside the stated caps; the line scanner at about 1.4 MiB/s on its slowest shape |
| 512 Flate streams that inflate about 1 MiB and then fail their checksum | 585 KiB | 0.5 s | 24 MiB | a failed inflation is not charged to `_PDF_INFLATE_BUDGET` (returns at 2939, 2944, 2951 precede 2952); 512 valid ones stop at 64 |

All fail closed. The last row is small in effect and makes the README's "64 MiB a file"
(line 646) untrue as written. A pre-commit hook has no time limit of its own, so a handful of the
first kind of file holds a commit for minutes.

*Recurrence-prevention step:* budget work, not only output: inflate each distinct stream offset
once; find the wanted object's last index pair and slice once; charge the inflate budget on every
attempt; de-duplicate packet starts that fall inside a packet already read; and give the reader
one per-file deadline that ends in `unknown`.

### DR6 — MODERATE — PDF forms the signature search does not match read as clean, not `unknown`

**Class: issue** (each shown with a constructed file). Most need an author who means to hide
something; the first two do not.

The reader finds things by text signature and treats "no match" as "nothing there". Reproduced,
each returning no set and no `unknown`:

- **A standard Info key whose value is not a direct string** (`/Title 9 0 R`, an array, a
  dictionary): neither scanned nor flagged (P3h, P3i; lines 3035–3045 gate an unread value only
  for gated keys). Indirect strings are legal PDF. The README's "every value read … goes through
  the normal rules" is true only because such a value is silently not read.
- **An uncompressed XMP stream with no `<?xpacket` wrapper** (the wrapper is optional): skipped
  by the `/Filter` test at line 3063 on the stated ground that "an uncompressed one is a packet
  above" (P9a).
- Info held as a direct dictionary in the trailer; `/Info`, a comment, then the reference;
  `/#49nfo` (P7a–P7c). A compressed XML stream without `/Type /Metadata`, or with neither key
  (reachable only through the catalogue's `/Metadata`), or with the key written `/Fi#6cter`
  (P9b–P9d). A UTF-16 packet (P9e). `/#45ncrypt`, so an encrypted file is not seen as one (P6d).
- `/Info`, 9,000 blanks, then the reference, straddling a window limit (P4b; the same blanks
  inside one window are read). A decoy object named after `%%EOF`, or decoy `N G obj` text in a
  later stream (P1d, P1f). A duplicate `/Author` key where the last is empty (P3f). An Info
  reference to an object that is not a dictionary: the next object's dictionary is read (P13c).
  A UTF-16LE string decodes to text the rules cannot match (P3c).

*Counsel:* the general repair is the one line 3035 already uses for gated keys: where the reader
can see that something is there and cannot read it, say `unknown`. Cheapest steps: a non-string
value under any Info key is `pdf-info:unknown`; a `/Subtype /XML` stream the reader does not
decode is `xmp:unknown` whatever its other keys; a file with `/Info` or `/Metadata` text and no
resolved target is `unknown`; decode `#xx` in the trailer keys the regexes look for.

### DR7 — minor — control bytes from a zip member's name reach the terminal

**Class: issue. Security: severity minor** (the exit code is unaffected).

A part's label is `Office {member}` (line 2688), and labels go raw into a gate finding's excerpt
(3191, 3202) and into `Finding.where` (3181). `_where` passes the path through
`report.safe_text` and not `where` (3769–3771). Reproduced: an xlsx whose person-list part is
named with erase-line, cursor-up, a carriage return, forged "leakscan clean" text and a newline
puts four ESC bytes, two CRs and a line beginning with the forged text into the human report.
`--json` is clean (escaped) and the exit code is still 1. The repo already treats this class as a
defect for paths (`report.safe_text`'s own docstring cites it).

*Recurrence-prevention step:* neutralise at the one place lines are rendered (`_where` and the
excerpt, in `render_human` and `render_advisory`), not at each site that builds a label, so a
future walker cannot forget.

### DR8 — MODERATE — the tests stay green with most caps, refusals and the fail-closed branch removed

**Class: issue** (each a run that stays green).

46 single-change mutants of a scratch copy of the reader. 20 are killed by the four document
classes. **26 survive** them and the selftest. Two of those I set aside as harmless before going
further (a second guard gives the same answer) and ran the other 24 against the whole of
`test_leakscan` and `test_report`: **all 24 still pass**. One of the 24 is harmless too on a second
look (returning over-cap data: `zipfile` never returns more than the declared size, so that check
cannot fire while the declared-size guard stands). That leaves **23 real gaps**. Some guard little
(the key-count and nesting-depth caps); the first three groups are the ones that matter.

- **Fail closed:** the `except` at line 3111 appending nothing (a raising reader then reads as
  clean); an unreadable `[Content_Types].xml` saying nothing.
- **XML:** DOCTYPE not refused; entity declarations not refused; external entities not refused;
  all three removed at once. The suite's entity-bomb test still passes with all three gone,
  because libexpat 2.8.1 itself stops the amplification; with them gone a small internal entity
  is simply expanded and the part reads as an ordinary `creator`.
- **Zip:** the Zip64 refusal; the directory-size refusal; the member cap after opening;
  `read()` with no limit (the only over-cap fixture declares its true size, so the declared-size
  guard answers first and "whatever its header claims" is never exercised); the part and byte
  budgets.
- **PDF:** predictor not refused; the per-stream inflate cap (the over-cap test passes because
  megabytes of blanks fail to parse as XMP, whether or not inflation stopped); the file budget
  never charged, or never checked; the key-count, nesting-depth and stream-count caps; the
  over-cap `unknown`; the *first* top-level definition kept instead of the last; `/Encrypt <<`
  not seen; a compressed metadata stream's text not scanned; an over-long field name not
  `unknown`.

Also: `DocumentBoundedMemory` shows that memory does not grow with benign padding from 1 to 16
MiB. Claim 10 cites it for "memory is bounded"; it says nothing about hostile input (`DR3`,
`DR4`). And the PDF fixture's NUL hides `DR1`.

*Counsel:* one test per cap, refusal and fail-closed branch, each written so that removing the
line reds it; the survivors above are the list.

### DR9 — minor — contract text stronger than the code, and two stale texts

**Class: issue** (text against a command's result).

- "`unknown` before `zipfile` builds its member list (a list as long as the archive says, so the
  cap is what bounds memory)", lines 2476–2479; README lines 636–639. See `DR4`.
- "refused at the cap whatever its header claims", lines 2481–2483; README lines 640–641. True
  of deflate only (`DR3`).
- "streams are inflated to 1 MiB each and 64 MiB a file", README line 646; comment 2504–2505.
  Not charged on failure (`DR5`).
- `inspect_media_fields`: "Every read is bounded …, so peak memory is independent of the file's
  size" (3084–3086). Not for the zip directory (`DR4`) or a non-deflate part (`DR3`).
- "It is never clean", README line 649: true of the four cases the sentence lists; it reads as
  wider than that (`DR6`).
- README lines 717–720 say the reader's findings "warned until `DOCUMENT_UNTIL` (2026-11-20,
  UTC)". No such constant exists since `dd429d19`.
- Board item `115/460`, body lines 5–8, still says document hits "warn until 2027-01-18
  (`DOCUMENT_UNTIL`)" and sets work against that date. Stale since 2026-11-20.

### DR10 — minor — the CHANGELOG has no entry for the reader's landing

**Class: issue.** `51720d97` did not touch `CHANGELOG.md` (`git diff --stat 51720d97^ 51720d97 --
CHANGELOG.md` is empty) and no later entry describes the reader. Its first mention is the
2026-11-20 entry that moves its date ("the document reader's findings now block", lines
2197–2198), which presumes an entry that is not there. `PROPAGATION.md` lines 28–32: the
CHANGELOG carries one line per doctrine change and is what a child reads to learn what changed;
this change is a new blocking read in every child that tracks a document.

### DR11 — minor — carriers that name people are neither read nor named as unseen

**Class: risk** (a boundary, shown where it lies; no claim is broken).

The cannot-see sentence is formally complete ("everything but the metadata above") and its
examples are body, tracked changes, embedded files, macros and external links. Unread, and not
among the examples (each shown clean):

- **PDF:** a review comment's author and text (`/T`, `/Contents`), which is the twin of the
  Office comments the reader gates; a signature dictionary's signer name, contact and location;
  form field values; a file specification's name (U1–U4).
- **Office:** `customXml/item*.xml` (document-library properties, which commonly include owner
  and editor); `docMetadata/LabelInfo.xml` (a sensitivity label's tenant identifier);
  `xl/workbook.xml` `fileSharing userName`; a comment part renamed and typed
  `…commentsExtended+xml` (X24, X26–X28).
- A password-protected Office file is not a zip and falls under no named case; the list's
  "legacy `.doc`/`.xls`" does not obviously cover a `.docx` in that container.

*Counsel:* name these in the list first (a paragraph). Reading PDF annotation authors is the one
I would build next, for symmetry with `office-comments`.

### DR12 — minor — zip structure variants that read as clean

**Class: risk** (shown returning clean; whether an Office application opens them is untested,
since none may be run here). Each needs an author who means to hide a part.

- Two `[Content_Types].xml` members: only the last is read (line 2655), so an override naming a
  renamed properties part in the first is missed (Z3c).
- `docProps\core.xml` and `/docProps/core.xml` are not matched (Z3e, Z3f).
- Any bytes before `PK` and the file is not dispatched at all (Z8a; line 3102).
- An end record inside the real record's comment that describes an empty archive: the reader and
  `zipfile` agree (both take the last signature) and read nothing (Z1a). Whether another zip
  reader prefers the record whose comment length reaches end-of-file is the open question.

*Counsel:* read every content-types member; normalise separators and a leading slash; and treat
an Office-looking zip (it has the content-types part) in which no properties part was found by
either route as worth one `unknown`.

### DR13 — note — the gating line differs by carrier

A PDF's XMP gates every property (the image rule, inherited), while its Info dictionary and an
Office file gate only the people-naming fields. The same title or producer needs a reasoned line
as XMP and none as Info. In the estate today that is 57 XMP field keys over 5 PDFs. And an
encrypted PDF returns at line 3016 before its XMP is looked at, though XMP is often left in clear
(P6c); it is `unknown`, so it blocks, and once `unknown` is kept nothing reads the packet.

### DR14 — note — about 660 lines against a commissioned 300–450

Stated under lens 1. Not a defect in itself; a reconcile question is whether the principal was
told the size, and with it the review surface, had doubled.

### DR15 — note — the estate figure does not re-derive, and its counting unit is not stated

Measured 2026-12-27, read-only, counts only: 25 sibling repos; **3 track Office or PDF files**
(14 Office, 27 PDF). Sets present, kept or not: `office-props` in 14 files, `office-custom` in 13
(199 field keys), `xmp` in 5 PDFs (57 field keys); no `pdf-info`, no `office-comments`, no
`unknown`. Blocking today: 2 `binary-metadata` findings in 1 repo. Text-rule hits inside document
metadata: 0. Of the 14 gated `creator` values, classed in memory and never printed, 13 are free
text that is not a known tool default, which I judge true positives of the set as defined (a
person or organisation is named), and 1 is a generic default.

"Three siblings" reproduces. 53 (the claim) and 48 (README line 727) do not re-derive from
today's corpus under any unit I tried (2 unkept, 32 sets present, 270 fields), which is expected
if files were listed or cleaned since; no surface open to me in act 1 says how they were counted.

### DR16 — note — caps and field lists are restated by value, unbound

The constants (lines 2150, 2517–2521, 2724–2729, 2737–2738) are repeated as numbers and names in
`METADATA_SETS`, `_FIELD_HELP` and the README. They agree at HEAD. No stamp or test ties them, so
the first change to a constant leaves the README wrong without a red.

## Per-commit ledger

| Commit | Read body-free | Findings |
|---|---|---|
| `51720d97` reader, tests, README | yes (`coldsweep --commit`, four paths); block read whole at HEAD and shown equal to the delta's but for one docstring sentence | `DR1`–`DR16` |
| `5c2fc7e6` cut-off moved | yes, whole (`--path tools/leakscan.py`) | none of its own; its README wording is in `DR9` |
| `dd429d19` warn path removed | yes, every changed line | none of its own; the README's leftover constant name is in `DR9` |
| `2a07900f` (later; one docstring sentence in the block) | that hunk only, by diff | `DR9` quotes the sentence it edits |

The other 17 later commits on `leakscan.py` do not touch the documents block (line comparison).

## Re-run ledger (2026-12-27, 16:28–16:31 UTC, load average 9–17)

| Line | Result |
|---|---|
| `( cd tools && nice -n 10 python3 -m unittest test_leakscan )` | Ran 508 tests, OK, exit 0 (brief: 481 at `78bf586e`) |
| `( cd tools && nice -n 10 python3 -m unittest test_report )` | Ran 114 tests, OK, exit 0 (brief: 112) |
| `nice -n 10 python3 tools/leakscan.py --selftest` | "selftest OK", exit 0 |
| The four document classes alone (scratch copy, unmodified) | Ran 36 tests, OK |
| Estate probe | run; `DR15` |

## Follow-up checklist (for whoever applies, after the principal decides)

- [ ] `DR1` dispatch the reader on magic bytes, both planes; a fixture with a real binary comment.
- [ ] `DR2` gate the union of every revision's Info; say that stripping must rewrite the file.
- [ ] `DR3` refuse non-deflate members before opening; a lying-header test per method.
- [ ] `DR4` look for the Zip64 locator in the file, not the tail slice; hidden-locator test.
- [ ] `DR5` inflate each stream once; slice once; charge the budget on every attempt; a deadline.
- [ ] `DR6` `unknown` for a seen-but-unread Info value and XML stream; decode `#xx` in keys.
- [ ] `DR7` neutralise `where` and excerpts where lines are rendered.
- [ ] `DR8` a test per surviving mutant.
- [ ] `DR9` correct the six texts; refresh `115/460`.
- [ ] `DR10` add the missing CHANGELOG entry.
- [ ] `DR11` name the unread carriers; decide on PDF annotation authors.
- [ ] `DR12` every content-types member; separator and leading-slash normalisation.
- [ ] `DR13`–`DR16` the principal's call whether any is worth a change.
- [ ] Re-check: under `REVIEW.md` § *When a finding is fixed before use*, `DR1`–`DR3` are MAJOR
      issues, so one re-check pass scoped to their fixes is owed if they are fixed.

**Overall: Not ready to use (FAIL) — 3 MAJOR · 4 MODERATE · 5 minor · 4 notes.** Act 1 ends
here; the sibling and the barred records are unopened.

### Reconcile (act 2, written 2026-12-27 UTC, after act 1 was committed as `d13f8575`)

**Overall, restated: Not ready to use (FAIL) — 3 MAJOR · 5 MODERATE · 5 minor · 4 notes** (17
findings; one MODERATE, `DR17`, formed at reconcile and marked so). No act-1 finding is withdrawn
and no act-1 severity changes. Act-1 text above is untouched.

#### Provenance of act 2

- **Order.** I opened nothing barred until the orchestrator's release arrived. Before reading, I
  checked that `d13f8575` is HEAD of `<WORKTREE>`, touches only this file (661 insertions, 1
  deletion) and leaves the tree clean, so the committed act 1 is the text I wrote.
- **The release message, verbatim**, the one absolute path replaced by `<HELD_COPY>` as the rule
  for a public repo requires. The harness delivered it framed as a message from "the coordinator"
  sent while I was working; the text between those frame lines is:

```text
Act 2 is released: your act 1 is committed and landed on main as d13f8575, unrevised.

You may now read this one held file, the brief's held-back sibling: `<HELD_COPY>`. Read it there; do not copy, move or edit it. The brief's Phase 2 also unbars the records it lists (the barred items, the census file, the commits' message bodies, prior verdicts as the brief allows); open those as the brief says.

Append `### Reconcile` beneath your verdict in the brief, as the brief's Process section asks, without revising any act-1 text; do not fold the sibling in yourself (the orchestrator folds it below the verdict afterwards). Keep your review log current. Delete your scratch probe scripts and outputs when you finish. Do not commit or push.

This release message goes into your verdict's provenance verbatim, with each absolute path replaced by a named placeholder (`<HELD_COPY>` for the held file) as your spawn prompt said. Reply ending with "ACT 2 SAVED".
```

  It is process only: it asks no question about the delta, points at no risk and asks for no
  finding to be changed. No resume message was sent at any point.
- **Read in act 2, in order:** the held sibling whole, in place (4 facts, 12 questions); item
  `160/1600` whole; the intent record `115/390` whole; `115/480` and `115/490` whole; the census
  file whole; the message bodies of `51720d97`, `5c2fc7e6`, `dd429d19` and `2a07900f`; and, found
  by one wide sweep (`coldsweep --include-barred`, used now that it is allowed, disclosed here),
  three passages of the authoring run's session-log file (its account of the recommendation, the
  pick and the build) and two lines of item `160/990`.
- **Prior verdicts.** The wide sweep finds no other file under `docs/reviews/` that mentions the
  reader, so there is no prior verdict to reconcile with. Item `160/1600` records that an earlier
  claim on this pass (2026-11-29) was released after its reviewer did start-up only, and that its
  log was withdrawn to the drain's private record; I have not seen it and took nothing from it.
- **New probes in act 2** (five fixtures for the sibling's questions I had not driven, and two
  read-only estate counts) are in the review log and are named where used below.

#### The sibling's facts and questions against act 1

| Sibling | Act-1 finding or result | Note |
|---|---|---|
| F1 the author's own "test hardest" list | bounds → `DR3`, `DR4`, `DR5`; "unreadable is `unknown`" → `DR1`, `DR2`, `DR6`; nothing blocks before the date → moot at HEAD; estate probe → `DR15`; the two open choices → `DR13`, `DR14` | The author named both open choices itself; act 1 reached them unprompted |
| F2, Q1 dispatch by leading bytes; prefix or late header | `DR12` (bytes before `PK`), P12 | **Probed now:** both files are still held by the file line (`binary-unlisted`) because both are judged binary; only the reader is skipped. F2 looked at the magic-byte test; the test above it, binary or text, is `DR1`, which no seeded question reaches |
| F3 can the two end-record searches land on different records | Z1a: they agree (both take the last signature) | The hole in A4 is elsewhere: the Zip64 locator, `DR4` |
| F4, Q2 losing the content-types match | `DR12` (duplicate: last wins; case is handled) | **Probed now:** a member named `/[Content_Types].xml` reads as "not Office", clean from the reader. Whether Word opens such a file is untested |
| Q3 duplicate `docProps/core.xml` | Not a finding: every copy is read and gated (Z3a, Z3b) | Which copy Word shows is untested, and does not matter while both are read |
| Q4 author removed by an incremental update; in the cannot-see list? | **`DR2`**, the same case; no, it is not in the list | The brief-writer suspected it; act 1 shows it with a real library |
| Q5 `/Info` or `/Encrypt` split across a window by more than 8 KiB | `DR6` (P4b: a missed `/Info` reads as clean) | **Probed now for `/Encrypt`:** missed too; the file is then read as if clear, so its strings are scanned as ciphertext and it is not `unknown` |
| Q6 octal, hex, UTF-16BE strings decoded before the rules | Not a finding: all decoded (P3a, P3b, P3d) | UTF-16LE is not (P3c, in `DR6`) |
| Q7 one 64 MiB budget across every stream, both passes | `DR5`, last row | **Probed now:** one budget does span object streams and XMP streams, and when spent the later stream is `xmp:unknown` (fails closed). The first pass inflates nothing. The gap is only that failed inflations are not charged |
| Q8 is `read(cap + 1)` bounded when the declared size is small and the stream is a bomb | **`DR3`**: bounded for deflate, not for bzip2, LZMA, zstd | The brief-writer's suspicion ("zipfile's own decompressor buffers") is right for three of four methods |
| Q9 expat set-up on this version | Not a finding: holds on expat 2.8.1 (X1–X5) | **Probed now:** an external DTD reference with no internal subset is refused too. `DR8` stands: nothing pins it |
| Q10 is a document value's excerpt masked like a text finding's | Not a finding: same path, same mask; gate findings print no value | The mask itself (first three, last two characters, length) is the rule engine's and outside this delta |
| Q11 client names in title, subject, keywords, description | Lens 1 called the split defensible; `DR13` | See the note on `DR13` below: this question moves me |
| Q12 size against the commissioned figure, and was he told | `DR14` | Answered below |

The seeded questions did not reach `DR1`, `DR5`'s work bounds, `DR7`, `DR8`, `DR9`, `DR10`,
`DR11` or `DR17`. Act 1 did not, before the sibling, drive the five items marked "probed now".

#### Per-finding notes against the author's account

- **`DR1`.** The census that grounds the reader counted documents by `file`'s type (27 PDFs) and
  itself records that the line rules skip a file "with a NUL byte in its first chunk"; nothing in
  the build's record connects the two. The built note's "every value read goes through the
  ordinary rules" is silent on a PDF that is never handed to the reader. Stands as written.
- **`DR2`.** Between the build's probe (2026-11-16) and 2026-12-27 the same 27 PDFs went from 6
  `pdf-info` sets to 0 and from 14 `xmp` sets to 5: the siblings stripped PDF metadata once it
  blocked, which is the flow `DR2` is about. A read-only count over those PDFs (raw bytes and
  every Flate stream) finds a non-empty `/Author` string in none, so **there is no live instance
  in the estate on 2026-12-27**; they were rewritten or replaced. The finding stands on its constructed
  and real-library cases, and the estate shows the stripping habit is real.
- **`DR3`, `DR4`, `DR5`.** The intent record's built note and the landing commit's message both
  say "every read capped" and "bounded", listing the zip directory, member count, declared size
  and per-part inflation. Those sentences are history and stay; they are further places the
  overclaim of `DR9` was written down.
- **`DR6`, `DR12`.** Extended by the two probes above (`/Encrypt` split; leading-slash
  content-types member). No change in weight.
- **`DR8`.** The built note cites "a bounded-memory regression test in the `020/380` shape" for
  the memory claim; that is the benign-padding test act 1 describes. Stands.
- **`DR9`, `DR10`.** The landing commit's message does not mention the CHANGELOG. Stand.
- **`DR11`.** The census names PDF form fields and annotations as carriers and counted them in
  the estate's PDFs at the time (4 with forms, 5 with annotations, by a byte probe that would
  count link annotations too). So the carriers were known when the cut was drawn; the README's
  examples still omit them. Stands as minor.
- **`DR13`.** The author flagged the XMP-versus-Info asymmetry itself, as an open choice for this
  pass. Q11 adds the sharper half: title, subject, keywords and description are where a client's
  name sits, and a term list cannot hold every client. The build's own probe found 5 term-list
  hits in document metadata, so such values do occur. *Counsel, changed by the sibling:* gate
  those four Office fields and the PDF's Title, Subject and Keywords as named fields, which makes
  the three carriers consistent at the cost of a few more reasoned lines; or accept the asymmetry
  in the README in so many words. The principal's call either way.
- **`DR14`.** Answered. The size is disclosed in one place: this pass's own board item lists
  "about 700 lines against the 300–450 estimate" as an open choice for the reviewer. The intent
  record's built note, the landing commit's message and the authoring run's log do not mention
  it, and I find no record that it was put to the principal. The census's sizing was 120–200
  lines for Office and 150–250 for PDF.
- **`DR15`.** Answered. The intent record gives the unit: one finding per set per file, plus text
  hits: 41 (`office-props` 12, `office-custom` 9, `pdf-info` 6, `xmp` 14) and 12 (ipv4 5, term
  list 5, phone 2), over 29 sibling repos. Re-run over every sibling git repo, not only pinned
  children (30 on 2026-12-27): the same three repos, 14 Office and 27 PDF files; by that unit 32 sets
  present (14, 13, 0, 5) and no text hit. The drop is the PDF cleaning noted under `DR2`; the
  Office rise is two more files. `115/480` records 48 (22, 25, 1) on 2026-11-20. The figures are
  consistent with a corpus that moved; the method re-derives. A5 is **confirmed as to method**.
- **`DR16`, `DR7`.** Nothing in the records bears on them.

#### A finding formed at reconcile

##### DR17 — MODERATE — the Office body text the census ranked first is not read, and no record says it was cut (formed at reconcile)

**Class: issue** (one record against another, and a fixture).

The census ranks "OOXML text and properties" first and gives the reason: the full text is
recoverable without fuzzy decoding, and "spreadsheets are where financial detail lives" (census
lines 132–150, 234). Its recommendation, carried onto the intent record, is to "build the Office …
read first, then the PDF metadata slice", covering "text and author fields no guard sees" at the
time (`115/390`). The option the principal answered with *"Build the reader"* reads "a ~300–450
line standard-library reader for Office then PDF metadata", which can be read either way.

What was built reads Office **metadata** only: properties, custom properties and comment parts. A
workbook's cells, a document's paragraphs and a slide's text are not read (X25; the README's
cannot-see list says so plainly). The built note on the intent record lists the new sets and does
not say that the text, the census's stated reason for ranking Office first, was left out. Nor are
the cheap name flags the census costed in: `vbaProject`, `embeddings/`, `externalLinks/` for
Office; `/EmbeddedFile`, `/JavaScript`, `/Launch` for PDF (census lines 121–122, 145–146). Only
`/Encrypt` is flagged.

So the reader came in at twice the estimate (`DR14`) while delivering the smaller half of the
investigated scope, and the one place the principal would learn that is a list of limits in a
README. This is not a defect in the reader's code. It is a gap between what he was told he was
choosing and what the record says he got, and under rule 3 his decisions on this pass are owed
that account first.

*Counsel:* put it to him as it is: Office body text is unread at HEAD; reading it is the census's
rank-1 item and would need its own caps and its own pass; the name flags are a few lines.

#### Follow-up checklist, additions

- [ ] `DR17` tell the principal that Office body text is unread, and ask whether metadata-only is
      what he chose; decide the name flags.
- [ ] `DR13` put Q11's choice to him with `DR17` (they are one question about where the line sits).
- [ ] `DR9` note, beside the intent record's built note, that "every read capped" is corrected by
      this pass (the record itself is history and is not edited).

**Overall: Not ready to use (FAIL) — 3 MAJOR · 5 MODERATE · 5 minor · 4 notes.** Nothing is
decided or applied: every finding is the principal's (rule 3). The orchestrator folds the held
sibling and the review log in below.

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-27)

The text below is the brief's `.deferred.md` sibling, verbatim, as the brief-writer wrote it. The
orchestrator (headless session `406637a6`, started by drain session
`6c31d9bd-5900-4cce-9a86-bbf09fc0defb`; off-tier, forms no finding) held it user-local, outside the
repo and every worktree, while the pass ran; it was never committed. It was released to the
reviewer only after act 1 was committed and landed (`d13f8575`), and is folded here at the close so
the questions and facts the reconcile answers sit beside it. Nothing in it is a finding; the
verdict and reconcile above are the reviewer's.

# Deferred — seeded questions and facts for `2026-11-29-1947-office-pdf-metadata-reader-cold` (`160/1600`)

Open only after your act-1 findings are committed. Written by a subagent worker (Opus 5.5) of
headless brief-writer session 8a554ca5, 2026-11-29 UTC, at `78bf586e`. These are the brief-writer's
attack angles plus the author's own "what to test hardest" from the item: a floor, never a fence.
Each is a lead to reconcile against, not a finding.

## Facts the brief-writer observed (4)

F1. The item's author asked hardest about: the parsers' bounds (zip directory checked before
    `zipfile` opens it, 1 MiB per part, DOCTYPE and entities refused, PDF read in 1 MiB windows
    under a 64 MiB inflation cap; unreadable reads `unknown`, never clean); that nothing new blocks
    before `DOCUMENT_UNTIL`, 2027-01-18; the estate probe; and two open choices: Office and PDF Info
    gate only person or organisation fields while PDF XMP gates every field, and the reader is about
    700 lines against the 300–450 estimate. The second of these is moot at HEAD: the reader blocks
    from 2026-11-20 (`115/480`, `115/490`).
F2. Dispatch (`tools/leakscan.py`, the metadata entry): a file is read as PDF when `%PDF-` occurs
    anywhere in its first 1024 bytes and it does not start with `PK`; as a zip when it starts
    `PK\x03\x04`. A document that starts with anything else (a prepended stub, a self-extracting
    zip, a PDF with more than 1 KiB of junk before its header, which readers accept) is not read
    and returns no format.
F3. `_zip_refusal` finds the end record with `tail.rfind(b"PK\x05\x06")` over the last 64 KiB +
    22 bytes; `zipfile` does its own search. Whether the two can land on different records (a
    record inside the archive comment) is the A4 question.
F4. The document reader's errors are caught by a bare `except Exception` and become `unknown`
    (fail closed), and `zipfile.ZipFile(fh)` in `_ooxml_metadata` runs inside that `try`; but a
    zip with no `[Content_Types].xml` returns None (not an Office file),
    which the caller treats as no format rather than `unknown`.

## Seeded questions (12)

Q1. F2: is a PDF whose header sits past byte 1024, or a zip with a prefix, read at all, and if not,
    does the G3 file line still hold it, or is it clean?
Q2. F4: can an Office file be made to lose its `[Content_Types].xml` match (case, a leading `/`, a
    duplicate entry) while Word still opens it, so it is read as "not Office" and passes clean?
Q3. Duplicate member names: with two `docProps/core.xml` entries, which does the reader read, and
    which does Word show?
Q4. PDF incremental updates: an `Author` set in the first revision and removed in an update stays
    in the bytes. Does reading only the last `/Info` leave the first one unseen (claim 6), and is
    that in the "cannot see" list (claim 9)?
Q5. A `/Info` reference, or an `/Encrypt` key, whose tokens are split across a window boundary with
    more whitespace than `_PDF_OVERLAP` (8 KiB): missed? What does a missed `/Info` read as?
Q6. PDF strings: are literal strings with octal escapes, hex strings, and UTF-16BE with a BOM all
    decoded before the text rules see them? A name the rules miss because it arrived as `<FEFF…>`
    is a false negative.
Q7. Is `_PDF_INFLATE_BUDGET` (64 MiB) checked across every stream in a file, including object
    streams and XMP metadata streams, and across both passes?
Q8. Is a per-part `read(cap + 1)` on a `zipfile` member truly bounded when the member's declared
    size is small but its compressed stream is a bomb (zipfile's own decompressor buffers)?
Q9. Is the expat setup enough on this Python's expat version (`pyexpat.EXPAT_VERSION`)? Do parameter
    entities, an external DTD reference with no internal subset, or a `<!ENTITY` inside an internal
    subset all hit `refuse` before any expansion?
Q10. Is a finding's printed excerpt for a document value masked the way text findings are, so a
     CI log does not carry the name the gate found?
Q11. Office field split (claim 5): `title`, `subject`, `keywords` and `description` are often where
     a client's name sits. Is text-scanning them (term list only) enough, given most children's
     term lists cannot name every client?
Q12. Is the reader's size (about 800 lines against the commissioned 300–450) a sign of scope beyond
     the option the principal picked, and is that told to him anywhere?

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

The reviewer's running log, appended verbatim by the orchestrator at the fold; no form-only fix was
needed. The file it was kept in, outside the repo, is deleted.

# Review log — atelier 160/1600 (cold pass, Office/PDF metadata reader)

Reviewer: fresh subagent session, model id `claude-fable-5-2` (Fable tier), spawned by orchestrator
session 406637a6. Log opened 2026-12-27T16:04Z. HEAD at start: 7271d7ca. Tree clean at start.
`<W>` below = the review worktree.

## Start-up

- 16:04Z `date -u`, `uptime` (load 11.3/14.4/15.4), `git -C <W> status --short` (empty),
  `git -C <W> rev-parse HEAD` = 7271d7ca0874. Log path did not exist before this write.
- Read the brief `docs/reviews/2026-11-29-1947-office-pdf-metadata-reader-cold.md` whole (322 lines).
- Session-log step of the repo read order skipped (barred, rule 2). Harness loaded the repo CLAUDE.md
  and a user-level instruction file (private context; none of it about this delta).
- Read `docs/method/REVIEW.md` lines 1-672 (rules 1-4, lenses, re-run rule, V1-V7, lifecycle) and
  805-893 (issue/risk classes). Verdict words: REVIEW.md lifecycle step 3 gives Sound / Sound with
  findings / Not ready to use for verdicts from 2026-12-13; the brief (2026-11-29) asks for
  PASS / PASS-WITH-FINDINGS / FAIL. I give both.
- `git -C <W> merge-base --is-ancestor 51720d97 HEAD` -> exit 0 (delta is in the tree).
- `python3 <W>/tools/coldsweep.py --root <W> --commit 51720d97 --path tools/leakscan.py --path
  tools/test_leakscan.py --path tools/test_report.py --path tools/README.md` -> 1588 lines, saved to
  scratch; same for 5c2fc7e6 and dd429d19 with `--path tools/leakscan.py` (49 and 357 lines). No
  plain `git show` used at any point.
- `git -C <W> log --format='%h %ad %s' --date=short 51720d97..HEAD -- tools/leakscan.py` -> 20
  commits (brief said ten at 78bf586e; ten more since, 2026-12-15 and 2026-12-21).
- The scratchpad directory the harness gave me is shared with the orchestrator session; it holds
  three small files of the orchestrator's (commit/pull/push logs by name). Not opened. I work in a
  subfolder `r1600/` of it.

## Reading (order)

1. Delta diff, README hunk and leakscan head hunks (scratch d1.txt lines 1-330).
2. `tools/leakscan.py` at HEAD, lines 1180-1368 (G3 header, set descriptions, cut-off notes),
   2030-2260 (XMP walker, token_field, field_valid), 2460-3240 (the whole G3 documents block,
   dispatch, check_binary).

## My load-bearing assumptions (named before probing; lens 1)

- LA1 dispatch: a document reaches the reader at all. It is keyed on (a) the file being judged
  binary and (b) `PK\x03\x04` at byte 0 or `%PDF-` in the first 1024 bytes (leakscan.py:3102).
- LA2 the zip caps are checked on the structure `zipfile` later opens (brief A4): `_zip_refusal`
  parses the 32-bit end record itself; `zipfile` has its own end-record and Zip64 logic.
- LA3 PDF: the last textual `/Info N G R` in the file is the Info a viewer shows; the Info object
  found by text search (last top-level `N G obj`, else object streams) is the live one.
- LA4 PDF XMP is found by signature (`<?xpacket begin`, or `/Subtype /XML` with `/Type /Metadata`
  and `/Filter`), not by following the catalogue's `/Metadata` reference.
- LA5 every not-read path ends in `unknown` (brief A2), including values that are not direct strings.
- LA6 the caps bound work as well as output: a budget is charged on every path that does work.
- LA7 what the reader appends to `texts` is safe and cheap for the ordinary line scanner (size,
  line length), and what it puts in labels is safe to print.
- LA8 the tests fail when a cap, refusal or fail-closed branch is removed.

3. `tools/test_leakscan.py` lines 4840-5384 (fixtures, `OfficeReader`, `PdfReader`, `DocumentGate`,
   `DocumentBoundedMemory`). Noted: the `_pdf` test fixture writes its binary comment as
   `%\x00\xe2\xe3` (test_leakscan.py:4884) with the comment "so it is read as a binary".
4. `tools/leakscan.py` 597-625 (Finding, redact), 1013-1160 (scan_lines, scan_text, `_looks_binary`
   = a NUL in the first 8192 bytes), 1700-1740, 3340-3640 (line reader, scan_paths dispatch,
   binary_entries), 3760-3934 (`_where`, render_human).
5. CPython 3.14.6 `zipfile/__init__.py`: `_EndRecData64` (l.285), `_EndRecData` (l.345),
   `_RealGetContents`, `ZipExtFile._read1/_read2`. Environment: Python 3.14.6, expat 2.8.1.

## Probes (scripts in scratch `r1600/`; all fixtures synthetic, invented names; deleted at the end)

Helper `fx.py` builds zips/PDFs and prints, per fixture, the format returned, sets, field keys and
the texts, classed UNKNOWN / FINDING(gate) / CLEAN(no gate).

### p1_zip.py (reader called on bytes)
- Z0 honest docx -> gate `office-props:creator`.
- Z1a real end record whose archive comment holds a second, valid, empty end record -> fmt None,
  CLEAN; `zipfile` itself lists [] for the same bytes (reader and zipfile agree; both take the
  last signature).
- Z1b signature appended after the real record -> UNKNOWN ("no end-of-central-directory record").
- Z1c 10 NUL bytes appended -> still read, gate.
- Z3a/Z3b duplicate `docProps/core.xml`, one named one empty, either order -> gate (both read).
- Z3c two `[Content_Types].xml`, the override naming a renamed core part only in the FIRST -> CLEAN
  (reader uses the last, leakscan.py:2655).
- Z3d upper-case names -> gate. Z3e `docProps\core.xml` -> CLEAN. Z3f `/docProps/core.xml` -> CLEAN.
- Z4a member with a Zip64 extra field in a non-Zip64 archive -> gate. Z4b total=0xFFFF -> UNKNOWN.
- Z5a honest >1 MiB member -> `office-props:unknown`. Z5b headers say 100 bytes, deflate stream
  inflates >1 MiB -> `office-props:unknown`. Z5c headers say 2 MiB, real small -> unknown.
- Z6a encryption flag -> unknown. Z6b method 9 -> unknown. Z6c bzip2 and Z6d LZMA members, honest
  -> read, gate.
- Z8a 4 junk bytes before `PK` -> fmt None, CLEAN (not dispatched, leakscan.py:3102). Z8b no
  content types -> None. Z8c truncated -> UNKNOWN. Z8d content types not XML -> `unknown` plus the
  usual-name parts still read. Z8e empty zip -> None.

### p2_zipcaps.py (hand-built archives; claim 1, A4)
- C1: end record's count field says 2, central directory holds 15,002 entries in 0.77 MiB.
  `_zip_refusal` -> None; `zipfile.ZipFile(...).infolist()` -> 15,002 members; reader then says
  "Office zip of 15002 members, past the 10000 cap: not read". The list was built before the cap
  fired; the count field is one zipfile never reads (`_RealGetContents` loops on size_cd). Bound
  that does hold: the 1 MiB directory cap (about 22,800 minimal entries).
- C2a Zip64 locator directly before the end record -> UNKNOWN "is a Zip64 archive".
- C2b the same Zip64 records with a 65,535-byte archive comment, so the end record sits at tail
  index 0 and the locator is outside the tail `_zip_refusal` reads (the `at >= 20` guard,
  leakscan.py:2604); 32-bit record declares 1 member and a 46-byte directory. `_zip_refusal` ->
  None. `zipfile` follows the locator (`_EndRecData64` is tried whenever the locator signature is
  at record-20, whatever the 32-bit fields say) and builds 30,002 and 200,002 members. Reader:
  "Office zip of 200002 members, past the 10000 cap: not read" (the wording itself shows the list
  was built past both caps).
- C2c same, no content types -> fmt None, CLEAN (after building the list).

### p3_mkbombs.py + run_inspect.py (claim 2; separate process per file, ru_maxrss)
Member `docProps/core.xml` holds 64 MiB of zeros; both headers patched to declare 100 bytes.
| file | bytes on disk | result | max RSS |
|---|---|---|---|
| base.docx | 574 | gate creator | 21.6 MiB |
| bomb64_deflate.docx | 65,656 | office-props:unknown | 23.9 MiB |
| bomb64_bz2.docx | 503 | office-props:unknown | 153.2 MiB |
| bomb64_lzma.docx | 9,975 | office-props:unknown | 157.7 MiB |
| bomb64_zstd.docx | 2,490 | office-props:unknown | 152.0 MiB |
Cause read in CPython: `ZipExtFile._read1` passes a max length to the decompressor for
ZIP_DEFLATED only; for every other method it calls `decompress(data)` with no limit, on up to
`n` compressed bytes (`_read2`), and trims to the declared size afterwards. So `read(cap + 1)`
bounds what is returned, not what is inflated. Not run above 64 MiB (probe-safely rule).

### p4_ascii_pdf.py, p7_real.py (LA1 dispatch)
- Hand-built PDF in the form a common Python PDF library writes by default (binary comment of four
  bytes above 127, ASCII85+Flate streams), `/Author (Tane Madeup)`: 0 NUL bytes. Reader called
  directly -> gate `pdf-info:Author`. `_looks_binary_file` -> False.
  `python3 <W>/tools/leakscan.py --root <dir> --terms <empty> <dir>` -> "leakscan clean", exit 0.
  Same bytes plus one `%\x00` comment line -> exit 1, `binary-metadata pdf-info:Author` and
  `binary-unlisted`.
- pypdf 6.14.2 (installed on this machine), default `PdfWriter` output with `/Author`: 468 bytes,
  0 NUL bytes, judged text; full scan -> "leakscan clean (structural only)", exit 0. Reader called
  directly on the same bytes -> gate `pdf-info:Author`.
- With a term list holding the surname, the text scan does hit the literal string (line 22).
- openpyxl 3.1.5 workbook with creator, lastModifiedBy and a cell comment -> gate office-props
  creator and lastModifiedBy, `office-comments`; comment author and text in the scanned text.

### p5_pdf.py, p6_rev.py (claims 6-8, A2, A3, LA3-LA5)
Read as expected (gate or unknown): P0 literal, P3a hex UTF-16BE, P3b literal UTF-16BE, P3d octal,
P3e `/#41uthor`, P3g author as indirect reference (gates, unread), P1a two trailers newest names
author, P1b redefined later, P1e `/Info 1 0 R` inside a later string (resolves to the catalogue,
which has no gated string... result here: gate on Author because obj 1? no: see note) , P7e xref
stream dictionary, P2a info in object stream, P2b predictor -> unknown, P2c ASCII85+Flate ->
unknown, P2d `[ /FlateDecode ]` read, P2e unfiltered object stream -> unknown, P2g corrupt ->
unknown, P5a Flate XMP stream read, P5b/P5c/P5d other filters or predictor -> `xmp:unknown`,
P6a/P6b/P6c `/Encrypt` -> unknown, P4a reference straddling the 1 MiB limit -> read, P4c 9,000
blanks inside one window -> read, P13a Info dictionary over 64 KiB -> unknown, P13b 1,100 keys ->
unknown.
Returned CLEAN (no gate, no unknown):
- P3c Title in UTF-16LE with BOM: text decoded as Latin-1 with NULs between letters.
- P3f `/Author (name) /Author ()`: last duplicate wins.
- P3h `/Title 9 0 R /Subject 10 0 R` (indirect strings, a name and an email address): nothing
  scanned, nothing gated.
- P3i `/Keywords [(name)]`, `/Subject << /A (email) >>`: nothing scanned.
- P1c obj 2 top-level and clean in the first revision, redefined WITH an author inside an object
  stream later: reader takes the top-level copy (leakscan.py:2968-2970), shows "Producer: old".
- P1d decoy object and `% /Info 99 0 R` after `%%EOF`; P1f decoy `2 0 obj` text inside a later
  stream: decoy read.
- P7a trailer holds `/Info << /Author (...) >>` directly; P7b `/Info%x\n2 0 R`; P7c `/#49nfo`.
- P9a uncompressed `/Type /Metadata /Subtype /XML` stream with no `<?xpacket` wrapper; P9b
  compressed XML stream with no `/Type /Metadata`; P9c compressed stream with neither key; P9d
  `/Fi#6cter`; P9e UTF-16 packet.
- P6d `/#45ncrypt`: not seen as encrypted.
- P4b `/Info`, 9,000 blanks, `2 0 R` straddling the first window limit.
- P13c object 2 is a bare string; the next object's dictionary is read as Info.
- P12 `%PDF-` at byte 2000: not dispatched.
- R1 first revision's Info (obj 2) has the author; appended revision names a new clean Info obj 5.
- R2 same object number redefined clean in an appended revision.
- R3 author in an old object stream; appended revision redefines the object top-level and clean.
  (R4 appended trailer with no /Info -> the old reference is still the last one -> gate.)
- RW2 (p7_real.py): pypdf `PdfWriter(reader, incremental=True)`, `/Author` deleted, written:
  file grew 468 -> 675 bytes, original bytes kept as prefix, the author's name still in the file,
  pypdf reports no author; reader -> CLEAN.
- Correction to the list above: P1e is not a test of anything (the later string sits before the
  trailer in my builder, so the trailer's reference is still last); disregard it.

### Performance probes (p8-p10, run_gate.py = `check_binary` on one file in its own process, under
`nice -n 10 /usr/bin/time -l`, `ulimit -t` set; one at a time; uptime load 7-10 at the time)
- p8_scantime.py: `scan_text` on single lines of 16, 64, 256 KiB in 16 shapes (runs of letters,
  digits, `a@`, `1-`, `https://`, ...): all linear; slowest `a@` repeated, 0.18 s per 256 KiB
  (about 1.4 MiB/s). No super-linear line found. (No term list in this probe.)
| fixture | bytes on disk | result | wall | max RSS |
|---|---|---|---|---|
| base.docx | 574 | gate | 0.17 s | 21.8 MiB |
| perf_kids_1.docx (custom.xml = 1 MiB of `<p/>`) | 1,452 | office-custom:unknown | 1.7 s | 122 MiB |
| perf_kids_15.docx (15 such parts) | 17,784 | unknown | 24.6 s | 120 MiB |
| perf_text_15.docx (15 comment parts, 1 MiB text each) | 55,730 | office-comments | 15.1 s | 42 MiB |
| perf_objstm_fail_64.pdf (64 streams, ~1 MiB each, bad checksum) | 73,135 | pdf-info:unknown | 0.24 s | 23 MiB |
| perf_objstm_fail_512.pdf | 584,725 | pdf-info:unknown | 0.49 s | 24 MiB |
| perf_objstm_ok_512.pdf (same, valid: budget stops at 64) | 584,725 | pdf-info:unknown | 0.32 s | 28 MiB |
| perf_objstm_index_1.pdf (index names obj 2 30,000 times) | 1,843 | pdf-info:unknown | 1.3 s | 33 MiB |
| perf_objstm_index_8.pdf | 13,967 | pdf-info:unknown | 8.4 s | 40 MiB |
| perf_objstm_index_shared64.pdf (ONE such stream, 64 `/Type /ObjStm` marks in its dictionary) | 3,408 | pdf-info:unknown | 67.7 s | 41 MiB |
| perf_xpackets.pdf (64 `<?xpacket begin` starts sharing one 1 MiB body) | 1,048,628 | xmp:unknown | 65.1 s | 92 MiB |
| perf_zip64_hidden_200k.docx (C2b) | 10,866,322 | unknown, "200002 members" | 1.8 s | 152 MiB |
  Reading: a failed inflation is not charged to `_PDF_INFLATE_BUDGET` (leakscan.py:2939, 2944,
  2951 return before 2952), so 512 failing streams all inflate where 512 valid ones stop at 64;
  the cost is small (0.49 s). The object-stream index loop slices `data` once per pair that names
  the wanted object (leakscan.py:2984-2987) and every `/Type /ObjStm` match re-inflates the stream
  it sits in (2972-2973), so one small stream is worked 64 times: 3.4 KiB -> 68 s. Each of up to
  64 packet starts re-reads and re-scans up to 1 MiB (3051-3060): 1 MiB -> 65 s.

### p11_labels.py (what the report prints)
- xlsx whose `xl/persons/<name>.xml` member name holds ESC[2K, ESC[1A, CR, a forged
  "leakscan clean" text and a newline. `ls.main([...])` human report: 4 ESC bytes and 2 CR in
  stdout, and a line that starts with the forged text; exit code still 1. `--json`: no raw
  control bytes (JSON-escaped). `--binary-entries` stdout: none. Cause: `_where` passes `f.path`
  through `report.safe_text` but not `f.where`, and gate excerpts join raw labels
  (leakscan.py:3769-3771, 3191, 3202); labels are `Office {member}` (2688).

### p12_xml.py (claim 3 and part shapes)
- X1 DOCTYPE, X2 internal subset with entity, X3 external entity, X4 parameter entity, X5
  undeclared entity -> all `office-props:unknown`. X6 character references, X7 CDATA, X8 nested
  child text, X11 other namespace same local name, X13 UTF-16, X14 windows-1252, X15 -> gate.
  X12 undeclared prefix, X16 trailing junk -> unknown. X17 depth 100,000 parsed 0.30 s; X18
  60,000 attributes 0.14 s; X19 40,000 namespace declarations 0.07 s.
- CLEAN: X9 creator in an attribute; X10 properties one level deeper (text still scanned); X24
  a renamed part typed `...commentsExtended+xml`; X25 tracked-change author in
  `word/document.xml` (listed as unseen); X26 `customXml/item1.xml`; X27
  `docMetadata/LabelInfo.xml`; X28 `xl/workbook.xml` `fileSharing userName`.
- X21 empty and 300-byte custom property names -> `office-custom:unknown`; X22 a property named
  `unknown` -> `office-custom:%75nknown`; X23 comments part found by content type; X29 300
  comment parts -> parts past the 256 budget are `unknown`.

### Harvest sweeps (lens 3)
- `python3 <W>/tools/coldsweep.py --root <W> --also-exclude ... (the brief's five)
  "office-props|office-custom|office-comments|pdf-info|_ooxml_metadata|_pdf_metadata|DOCUMENT_UNTIL"`
  -> hits in CHANGELOG.md (2), tools/README.md (8), tools/leakscan.py (34),
  tools/test_leakscan.py (43), and one board item `115/460` (1).
- Second sweep, same exclusions, `2027-01-18|DOCUMENT_UNTIL|in_document_grace|document_warnings|
  binary_documents|warns first|warn-first`. DISCLOSURE: this printed two body lines (5 and 8) of
  board item `115/460` (the ipv4 user-agent item, a non-goal, not on the brief's barred list),
  which say document hits "warn until 2027-01-18 (`DOCUMENT_UNTIL`)". It also printed one-line
  hits from other board items and docs about unrelated "warn-first" rollouts. None is an account
  of this delta's design; I formed nothing from them except the stale-date observation below.
- tools/README.md:717-729 at HEAD says the reader "warned first, until 2026-11-20, and now
  blocks" and names `DOCUMENT_UNTIL (2026-11-20, UTC)`; the constant no longer exists in
  leakscan.py (removed by dd429d19; CHANGELOG.md:1963-1967 says so).
- CHANGELOG: `git -C <W> diff --stat 51720d97^ 51720d97 -- CHANGELOG.md` -> empty; grep for
  PDF/docx/document reader/115/390 in CHANGELOG.md finds no entry for the reader's landing; the
  first mention is the 2026-11-20 entry that moves its date (CHANGELOG.md:2193-2199).
  Rule reached: PROPAGATION.md:28-32 ("CHANGELOG.md carries one human-readable line per doctrine
  change") and REPO-STANDARD.md:73-75.
- `( cd <W> && python3 tools/checklist.py --brief <brief> --commit 51720d97 )` (subshell cd, the
  tool takes paths relative to the root) -> 7 shared lines, 0 local lines, the brief's sections.

### Mutation probes (lens 3; mutate.py; scratch copy of tools/, one mutant at a time)
Each mutant is one exact-string replacement in a scratch copy of leakscan.py, then
`python3 -m unittest test_leakscan.OfficeReader test_leakscan.PdfReader test_leakscan.DocumentGate
test_leakscan.DocumentBoundedMemory` (baseline: 36 tests OK) and `leakscan.py --selftest`.
KILLED by the four classes: M02 member-count refusal, M05 declared-uncompressed cap, M15, M16,
M18 encrypted, M20 unresolved Info, M24, M25, M28, M30 first-not-last /Info, M32, M33, M34, M35,
M36, M37, M39 window overlap, M41 (also killed by selftest), M42, M43.
SURVIVED the four classes and the selftest: M01 Zip64 refusal removed; M03 directory-size refusal
removed; M04 post-open member cap removed; M06 encrypted-flag check removed (equivalent: zipfile
raises, caught); M07 declared-size check removed (equivalent: the read limit catches it); M08
`read()` with no limit; M09 over-cap data returned as read; M10 part and byte budgets removed;
M11 DOCTYPE not refused; M12 entity declaration not refused; M13 external entity not refused;
M13b none of the three refused; M14 unreadable content types silent; M17 the fail-closed
`except` appends nothing; M19 over-cap stream counts silent; M21 predictor not refused; M22
per-stream inflate cap removed; M23 budget never charged; M23b budget check removed; M26 key
cap; M27 depth cap; M29 stream-count caps; M31 first top-level definition kept; M38 token
length; M40 compressed-stream text not scanned; M44 `/Encrypt <<` not seen.
- M13b behaviour check: with the three handlers removed, an internal entity is expanded and the
  part reads as `office-props:creator` (not unknown); the suite's billion-laughs test still
  passes because libexpat 2.8.1 itself raises on the amplification.
- Document tests outside the four classes: test_leakscan.py:3132 and 4081-4084 only (grep).
- Survivors re-run against the WHOLE `test_leakscan` and `test_report` modules: mutate_full.py,
  running in the background, results below when done.

### Re-run obligation (brief § Re-run obligation), 2026-12-27 16:28-16:31Z, load 9-17
- `( cd <W>/tools && nice -n 10 python3 -m unittest test_leakscan )` -> "Ran 508 tests in
  69.847s", OK, exit 0. (Brief: 481 at 78bf586e. A first run piped through `tail` showed exit 0
  but hid the count; re-run to a scratch file to read it.)
- `( cd <W>/tools && nice -n 10 python3 -m unittest test_report )` -> "Ran 114 tests", OK, exit 0
  (brief: 112).
- `nice -n 10 python3 <W>/tools/leakscan.py --selftest` -> "selftest OK", exit 0.
- `git -C <W> status --short` after the runs: empty.
- mutate_full.py (16:32-17:07Z, background, one process, `nice`): each of the 24 survivors
  (M01 M03 M04 M08 M09 M10 M11 M12 M13 M13b M14 M17 M19 M21 M22 M23 M23b M26 M27 M29 M31 M38 M40
  M44; the two equivalents M06/M07 left out) run against the WHOLE `test_leakscan` and
  `test_report` modules in the scratch copy -> all 24 "OK (skipped=1)": every one survives the
  full suite. Scratch copy restored to the original afterwards.

### Later commits on the documents block
- `git -C <W> diff 51720d97 HEAD -- tools/leakscan.py` (a diff, no message bodies), and a
  difflib comparison of the block from `# --- G3 documents` to `def metadata_fields` at the delta
  and at HEAD: 658 lines vs 659; the only change is one docstring sentence of
  `inspect_media_fields` (commit 2a07900f). So the reader at HEAD is the delta's reader.
- dd429d19 read body-free (changed lines of scratch d3.txt, all of them): removes the warn-only
  path, `DOCUMENT_UNTIL`, `DOCUMENT_FORMATS`, `in_document_grace`, `render_documents`; `gate` and
  the text loop in `check_binary` now always record. 5c2fc7e6 read body-free whole (49 lines).
- Callers of the reader (grep): `check_binary` (3174), `binary_entries` (3585), selftest. The
  full-tree plane (3496, 3507) and the staged plane (4147-4153) both reach `check_binary` only
  when `_looks_binary_file` is true.

### Estate probe (estate_probe.py; READ-ONLY; counts only; 17:07Z)
Children found the way `floorfleet` finds them (`pins.discover([estate.parent(main)], main)`);
tracked files from `git -C <child> ls-files -z`; a file is a document if `%PDF-` is in its first
1024 bytes or it is a zip the reader calls `ooxml`/`zip`; each judged-binary document goes
through `ls.check_binary` with the child's own manifest and the machine's default term list (as
a normal run does). Nothing but counts printed; no value, name or path left in scratch.
- children: 25; tracking Office or PDF files: 3; files: 14 Office, 27 PDF (2 other zips, not
  Office, not read).
- sets present, kept or not: `office-props` in 14 files (14 `creator` fields), `office-custom`
  in 13 files (199 field keys in all), `xmp` in 5 PDFs (57 field keys in all); `pdf-info` in 0;
  `office-comments` in 0; `unknown` in 0.
- blocking today: 2 `binary-metadata` findings (1 `office-props`, 1 `office-custom`) in 1 child,
  beside 1 `binary-changed` on the same kind of file (a working-tree state; not mine to read
  further). Text-rule hits inside document metadata: 0.
- 1 of the 27 PDFs has no NUL in its first 8 KiB, so it is scanned as text and never reaches the
  reader; called directly, the reader finds nothing to gate in that one.
- 2 PDFs hold more than one `%%EOF`; in none does an earlier Info definition carry an Author the
  reader misses.
- gated `creator` values classed in memory, never printed: 13 free text that is not a known
  tool default (a person or organisation, most likely), 1 generic default.
- Against claim 11: "three siblings" reproduces. 53 (and the README's 48) do not re-derive from
  today's corpus: unkept sets are 2, sets present are 32, fields present are 270. The counting
  unit of the 53 is not stated on any surface open to me in act 1.

### p13_pdfunseen.py
- U1 annotation `/T` author and `/Contents`, U2 signature dictionary name and contact, U3 form
  field value, U4 file specification name: all CLEAN, as the code predicts (the reader looks at
  Info and XMP only).

### p14_redos.py and two handler probes
- Seven PDF regexes on 1 MiB (window) or 64 KiB (object) adversarial buffers, 2-6 shapes each:
  worst 74 ms. `_pdf_dict` on seven 64 KiB shapes (13,000 keys, 60,000 open brackets, open
  parens, long hex string, 9,000 literals, 30,000 comments, 20,000 name escapes): worst 75 ms.
  No super-linear behaviour found.
- H1 valid end record, central-directory signature overwritten -> fmt zip, `unknown` "ZIP
  structure cannot be read (BadZipFile)": the fail-closed `except` (leakscan.py:3111) works when
  reached. H2 object-stream index holding one 300,000-digit number -> `unknown` "PDF structure
  cannot be read (ValueError)" (Python's int-conversion limit), 4 ms.
- Imports of leakscan.py (lines 76-102): standard library plus the repo's own filewalk,
  allowmarker, anchoredrx, commitmsg, report. Claim 10's "standard library only" holds.

### /security-review
- NOT RUN, discharged on grounds: it reads the session's pending diff. This delta is landed; my
  worktree is clean and is read-only to me but for the brief, so the only way to aim the scanner
  is to make the delta pending in a tree I may not write, or to run it with the brief dirty. The
  code-altitude read was done by hand against CWE-409, 776, 611, 400, 834, 117/150, 22 and ASVS
  v4 5.5.2 (XML parser configuration) and 12.1.2 (decompression), with the probes above.

## Candidate findings, evidence, deciding criterion

- DR1 MAJOR. PDFs with no NUL in the first 8 KiB never reach the reader. Evidence: p4, p7 (pypdf
  default output: full scan "clean", exit 0; reader direct: gate), staged plane same test
  (leakscan.py:4147-4153), estate 1 of 27 PDFs. Criterion: brief worst failure 1 (silent false
  negative); README "Office and PDF files: their metadata, read"; V1.
- DR2 MAJOR. Info is read from one revision, not always the newest. Evidence: R1-R3, RW2 (pypdf
  incremental removal, name still in bytes, reader clean), P1c. Criterion: worst failure 1
  ("looked at the wrong revision"); claim 6; A3.
- DR3 MAJOR. bzip2/LZMA/zstd members inflate without limit. Evidence: p3 table; CPython
  `_read1`. Criterion: claim 2 ("whatever its header claims"); CWE-409; worst failure 2.
- DR4 MODERATE. Zip64 locator outside the tail read; count field unread by zipfile. Evidence:
  C1, C2b, perf_zip64_hidden_200k. Criterion: claim 1, A4; CWE-400.
- DR5 MODERATE. CPU not bounded by the caps. Evidence: perf table (68 s from 3.4 KiB; 65 s from
  1 MiB; 25 s from 18 KiB). Criterion: A1; CWE-834/400.
- DR6 MODERATE. PDF forms the signature search misses read clean, not unknown. Evidence: P3h,
  P3i, P7a, P7b, P7c, P9a-P9e, P6d, P4b, P1d, P1f, P3f, P3c, P13c. Criterion: A2; claim 8.
- DR7 minor (security). Raw control bytes from member names in the human report. Evidence: p11.
  Criterion: CWE-117/150; the repo's own `report.safe_text` rule for echoed tracked text.
- DR8 MODERATE. 24 of 45 mutants survive the whole suite. Evidence: mutate.py, mutate_full.py.
  Criterion: brief lens 3; REVIEW.md "a wrong test verifies nothing".
- DR9 minor. Contract text stronger than the code, and stale text. Evidence: the text sites
  against DR3-DR5; README:717-720; board item 115/460. Criterion: V1, V3, V5.
- DR10 minor. No CHANGELOG entry for the reader's landing. Criterion: PROPAGATION.md:28-32.
- DR11 minor. Person-naming carriers neither read nor named as unseen. Evidence: X26-X28, U1-U4.
  Criterion: lens 3; claim 9.
- DR12 minor. Zip structure variants read as clean (duplicate content types, backslash and
  leading-slash names, bytes before `PK`, decoy end record). Evidence: Z3c, Z3e, Z3f, Z8a, Z1a.
  Criterion: A2; hostile-only, hence minor.
- DR13 note. Gating line differs by carrier (XMP every field; Info and Office people fields);
  an encrypted PDF's clear XMP is not looked at (P6c). Criterion: lens 1.
- DR14 note. About 660 lines at HEAD against a commissioned 300-450. Criterion: lens 1; to check
  at reconcile what the principal was told.
- DR15 note. Claim 11: three siblings reproduces, 53 does not re-derive. Criterion: A5, V2.
- DR16 note. Caps and field lists restated by value in README and set descriptions, unstamped;
  they agree at HEAD (read side by side: 10,000 / 1 MiB / 1 GiB / 256 / 16 MiB / 1 MiB / 64 MiB;
  creator, lastModifiedBy, Company, Manager; the eight standard Info keys). Criterion: V4.

## Checked and not raised

- Claim 3 (XML): DOCTYPE, internal subset, entity, external and parameter entities all refused
  (X1-X5); deep nesting, many attributes, many namespace declarations cheap (X17-X19).
- Deflate members: bounded by `read(cap + 1)` and the CRC check (Z5a-Z5c, bomb64_deflate).
- Encrypted member, unsupported method, truncated zip, broken content types, broken directory:
  all `unknown` (Z6a, Z6b, Z8c, Z8d, H1).
- Duplicate member names: every copy is read (Z3a, Z3b). Case-insensitive names (Z3d).
- PDF strings: literal, hex, UTF-16BE, octal escapes, `#xx` key names (P0, P3a, P3b, P3d, P3e);
  an indirect Author gates as unread (P3g); references across the window edge inside the 8 KiB
  overlap (P4a, P4c).
- PDF filters: predictor, ASCII85, ASCIIHex, corrupt, unfiltered object stream -> unknown (P2b,
  P2c, P2e, P2g, P5b-P5d). `/Encrypt` as reference or dictionary -> unknown (P6a, P6b).
- Regexes and the dictionary parser: linear on every shape tried (p14). Line scanner: linear on
  16 shapes (p8).
- What a finding prints: a gate finding prints set names, field names and part labels, never a
  value; a text hit prints `redact()` (first three and last two characters and the length), the
  rule engine's standing behaviour, not this delta's. Custom-property names and Info keys are
  printed and written to the manifest percent-encoded; they are already in the tracked file, so
  nothing is published that the file does not publish. The reader writes nothing to disk.
- Real-writer files: openpyxl workbook read correctly (RW3); pypdf PDF read correctly when the
  reader is reached (RW1).
- The rollout text in leakscan.py (lines 48-53, 1249-1252, 1360-1362) agrees with the code at
  HEAD: no warn path remains.

## Corrections and close of act 1 (17:10-17:15Z)

- Mutant count, corrected: mutate.py holds 46 mutants (M01-M44 plus M13b and M23b), not 45. 20
  killed by the four document classes; 26 survive them and the selftest. M06 and M07 were judged
  equivalent beforehand and not re-run; the other 24 were re-run against the whole suite and all
  pass. On a second look M09 (over-cap data returned as read) is equivalent too: `ZipExtFile`
  never returns more than the declared size, and the declared-size guard (2640) already refuses
  a declared size over the cap, so line 2650's length test cannot fire while that guard stands.
  Real gaps: 23. `DR8` and the lens tables say 46 / 20 / 26 / 23.
- bzip2 ratio measured: `len(bz2.compress(b"\0" * (64 << 20)))` = 79 bytes. `DR3` uses it.
- README line numbers re-checked by grep (604, 608, 627, 636-649, 720, 727).
- Later commits on leakscan.py not touching the block: 17 (20 less 5c2fc7e6, dd429d19, 2a07900f).
- DR2's sentence about what a desktop editor and a command-line metadata tool do on save is from
  general knowledge, not a probe; the verdict says so. The pypdf incremental run is the probe.
- Verdict written to scratch, then appended to the brief below a `---` divider; Status line
  replaced. `git -C <W> status --short` -> only the brief modified (661 insertions, 1 deletion).
- The floor's text scanners run on the brief file alone, `( cd <W> && python3 tools/<x>.py
  docs/reviews/<brief> )`: reviewscan, pathscan (27 references resolve), datescan, linkscan,
  leakscan, secretscan -> clean, exit 0; wrapscan and spellscan -> the file is on their ignore
  lists, nothing scanned.
- Scratch: fixtures (`fix/`), the scratch copy of tools (`mut/`) and the two extracted source
  files deleted now. Scripts and their text outputs kept until act 2 ends, then deleted.
- Act 1 saved 2026-12-27T17:15Z (`date -u`). Sibling, barred records, commit bodies: unopened.

## Act 2 (reconcile), 2026-12-27 17:16-17:30Z

- 17:16Z release message received from the orchestrator (quoted in the Reconcile, path replaced by
  `<HELD_COPY>`). Checked first: `git -C <W> log --format='%h %s' -3` -> HEAD is d13f8575 "review:
  act 1 of the cold pass on 160/1600, before the held sibling opens"; `git show --stat
  --format='%h %s' d13f8575` -> this file only, 661 insertions, 1 deletion; `git status --short`
  empty, so the committed text is what I wrote.
- Read, in this order, all after that check: the held sibling whole (59 lines: 4 facts, 12
  questions), in place, not copied; board item `160/1600` whole; `115/390` whole; `115/480` whole;
  `115/490` whole; the census file whole (285 lines); the message bodies of 51720d97, 5c2fc7e6,
  dd429d19, 2a07900f (`git log -1 --format=%B`).
- `python3 <W>/tools/coldsweep.py --root <W> --include-barred "office-props|office-custom|
  office-comments|pdf-info|_ooxml_metadata|_pdf_metadata|_zip_refusal|document reader"` (the wide
  sweep, phase 2, disclosed): hits in the two tool files, README, CHANGELOG, this brief, `115/390`,
  `115/480`, item `160/990` (2 lines, a later repair naming the document sets), and the authoring
  run's session-log file (2 lines). No other file under docs/reviews mentions the reader: there is
  no prior verdict on it to reconcile with.
- Read from the authoring run's session-log file lines 80-84, 134-138 and 172-186 only (its account
  of the recommendation, the principal's pick and the build).
- p15_reconcile.py (new probes for the sibling's questions I had not driven in act 1):
  - Q1: `check_binary` on junk+docx and on a PDF whose header sits at byte 2000 (both judged
    binary) -> `binary-unlisted` only: the file line still holds them; the reader does not run.
  - Q2: member named `/[Content_Types].xml` -> fmt None, CLEAN from the reader.
  - Q5: `/Encrypt`, 9,000 blanks, reference, straddling the first window limit -> not seen as
    encrypted; the file is read as if clear (here: gate on the clear Author).
  - Q9: `<!DOCTYPE p SYSTEM "x.dtd">` and a PUBLIC form, no internal subset -> `office-props:unknown`.
  - Q7: 70 valid object streams of about 1 MiB (Info not in them), then a small valid Flate XMP
    stream -> `pdf-info:unknown` and `xmp:unknown`; the same XMP stream alone -> `xmp:dc:creator`.
    One budget spans both stream kinds (leakscan.py:3020, 3023, 3062), and it fails closed.
- estate_probe_all.py: the same counts-only probe over EVERY sibling git repo under the estate
  folder (the census's population), not only pinned children: 30 repos; identical document
  figures (3 track documents; 14 Office, 27 PDF; office-props 14, office-custom 13, xmp 5,
  pdf-info 0; 2 blocking; 1 PDF judged text).
- With the intent record's unit (one finding per set per file, plus text hits): then 41 + 12 = 53
  (office-props 12, office-custom 9, pdf-info 6, xmp 14; ipv4 5, local-term 5, nz-phone 2); today,
  sets present whether kept or not: 32 (14, 13, 0, 5) and 0 text hits. Same 27 PDFs by count;
  their Author sets went 6 -> 0 and XMP 14 -> 5.
- estate_dr2.py (READ-ONLY, counts only): over the 27 PDFs, a non-empty `/Author` string anywhere
  in the raw bytes or inside any Flate stream (each inflated to at most 8 MiB): 0 files. So no
  live instance of DR2 in the estate today; the cleaning was by rewrite or replacement.
- A token in dd429d19's body (the estate folder's home-relative name) checked with `git grep -c`:
  already in 16 tracked files, so not raised.
- Finding formed at reconcile: DR17 MODERATE. Evidence: census lines 132-150 and 232-235 (rank 1
  "OOXML text and properties", value "high" for the recoverable text), 118-122 and 145-146 (flags
  by name), `115/390` lines 17-22 ("text and author fields no guard sees today") against the
  build (metadata only; X25 clean; README 650-656 lists the body as unseen) and the BUILT note,
  which lists the sets and does not say the text was left out. Criterion: lens 2 (silent
  scope-cut); rule 3's "informed" condition.
- `### Reconcile` appended beneath the verdict; Status line replaced (the form the repo's last
  folded review used: "VERDICT WRITTEN (acts 1 and 2)"). `git -C <W> diff d13f8575`: 154
  insertions, 3 deletions, the deletions being the three Status lines only, so no act-1 verdict
  text changed.
- datescan flagged a relative-time word in my Reconcile; four of my sentences now carry
  2026-12-27 or "at HEAD" instead, and one quotation of the intent record is cut one word
  shorter (still a true fragment). Re-run on the file: datescan, reviewscan, pathscan, linkscan,
  leakscan, secretscan clean, exit 0.
- Overall after reconcile: Not ready to use (FAIL) - 3 MAJOR, 5 MODERATE, 5 minor, 4 notes; DR17
  formed at reconcile; no act-1 finding withdrawn or re-rated.
- Scratch folder `r1600/` deleted whole (scripts, outputs, drafts). The held sibling was read in
  place and not copied. Nothing committed or pushed by me.
- Act 2 saved 2026-12-27T17:22:35Z.
