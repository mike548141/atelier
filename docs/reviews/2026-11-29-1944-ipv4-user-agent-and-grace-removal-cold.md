# Cold review — `leakscan`'s ipv4 user-agent skip and the two adoption graces removed (`160/1640`)

**Status: ACT 1 WRITTEN 2026-12-27 UTC — the reviewer's verdict is below the divider: Not ready to
use (2 MAJOR, 4 MODERATE, 5 minor, 2 notes). Act 2, the reconcile, has NOT run.**
Briefed 2026-11-29 UTC by a subagent worker (Opus 5.5) of headless brief-writer 8a554ca5
for the 2026-11-30 drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1640-rule-4-cold-pass-queued-ipv4-user-agent-and-grace-removal.md`

**Pass type:** code cold pass, per `docs/method/REVIEW.md` rule 4. `leakscan` is the floor's
personal-data gate on a public repo and every child, and `board --check` gates every child's index:
both are doctrine by function (rule 3).
**Tier:** the principal-named review tier (currently Fable), checked at selection by whoever takes
the pass; it waits for the principal's explicit permission for review-tier work. A session that
cannot run on it stops (rule 4).
**Drain priority:** not set by the principal (the item records a suggestion only).
**Size of this pass:** small to medium: a 34-line validator and 62 lines of tests in one commit;
a removal of about 590 lines (code, tests, README and doctrine text) in another.

## Why it earns a review

Two changes to gates whose green exit is read as "nothing personal is being published" and "the
board index is sound".

- **The ipv4 narrowing** makes `leakscan` stop reporting a shape it used to report. Its worst
  failure is a real address, in a commit to a public repo, skipped as a "version" with nothing
  printed: a false negative that manufactures confidence. The tests that pin it were written with
  it, and the estate probe that grounds it is one snapshot.
- **The grace removal** deletes dated warn-only paths from two gates. Its worst failure is a removal
  that changes post-date behaviour (a finding that should block no longer does, or a check that
  passed now reds or crashes), or a reader of the removed `--json` field left reading a key that is
  gone, so a consumer reads "absent" as "zero".

## Spawn provenance

- **Author of the work under review:** a worker of queue run `08cd3b95` (Opus 5.5,
  principal-opened, 2026-11-20 UTC), per the item. The run queued this pass and neither takes nor
  briefs it.
- **Who wrote this brief:** an Opus 5.5 subagent worker of headless brief-writer session
  `8a554ca5`, started 2026-11-29 UTC by the principal's review drain to write briefs for owed
  passes. Neither the worker nor `8a554ca5` wrote any of this delta. **Off-tier for review,
  disclosed: the brief-writer forms no finding and writes no severity**, and stops after writing.
  It ran no review and used no Fable model.
- **Barred from running this pass:** session `8a554ca5` and its workers (whoever writes a brief does
  not run it), and session `08cd3b95` with everything it started.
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
  for house form (brief halves only); the item `160/1640` whole, **including its "what to test
  hardest" line** (the author's seeded questions, carried in the sibling, not here); both intent
  records whole, **including their done notes** (the author's account and its estate probe); the
  delta read with `git show --format=` (stat and diff, no message body) and the code at HEAD; commit
  subjects through `git log`; one `coldsweep` for the removed names; a handful of `leakscan` probes
  on a scratch file; the results of the re-run lines below. It did **not** open any prior verdict,
  the session log, or any delta commit's message body. Its harness also loaded user-level and repo
  instruction files, which hold private context this brief does not carry. Everything evaluative it
  formed is in the held sibling.

## The acceptance test

For the ipv4 skip: `docs/method/SECRETS.md` and `docs/PERSONAL-DATA.md` (what the public repo may not
carry), `leakscan`'s own docstring on rule severities and the allow-marker route, and `REVIEW.md` V1
applied to the scanner's silence. For the grace removal: the principal's answers that set the two
graces (`010/170`, `020/150`, both 2026-10-18; read them in phase 2 through the intent record, which
cites them) defined what each gate does after 2026-11-18. The removal is correct when behaviour on
and after that date is unchanged, and wrong in every other case. No record the brief-writer read
carries a ruling of the principal's on the ipv4 shape itself.

## What the work is

Both on `main`, 2026-11-20 UTC:

- **`734930ef`** — `board, leakscan: remove the two adoption graces past their date` (`010/190`)
- **`af74cf91`** — `leakscan: skip a browser version in the ipv4 rule` (`115/460`)

Delta paths: `tools/leakscan.py`, `tools/test_leakscan.py`, `tools/board.py`, `tools/test_board.py`,
`tools/test_floor.py`, `tools/test_report.py`, `tools/README.md`, `docs/method/SECRETS.md`,
`CHANGELOG.md`, and one-line comment edits in `tools/allowmarker.py`, `tools/attribscan.py`,
`tools/blockscan.py`, `tools/pdlistscan.py`, `tools/pins.py`.

First confirm the tree holds the delta, then read each commit body-free:

```
git merge-base --is-ancestor 734930ef HEAD; echo $?
git merge-base --is-ancestor af74cf91 HEAD; echo $?
python3 tools/coldsweep.py --root . --commit 734930ef
python3 tools/coldsweep.py --root . --commit af74cf91
```

Each must print `0` before any reading starts. Plain `git show` is barred: it prints the message
body (the author's account) before the diff, and reading is atomic (rule 1). With no `--path`,
`coldsweep` leaves the board store out (the commits may touch the intent records and the index).

Then see what has landed on the delta's paths since, and read anything new the same way, only as far
as it bears on this delta at HEAD. Several commits touch `leakscan.py` and `board.py` after these,
among them `5c2fc7e6` (same evening, `115/480`) and `dd429d19` (`115/490`, more warn-only paths
removed):

```
git log --format='%h %ad %s' --date=short af74cf91..HEAD -- tools/leakscan.py tools/board.py
```

## The claims the delta makes

Extracted from the delta's comments, tests and changelog, not evaluated here. They are the author's
claims to test, not settled scope. Name your own load-bearing assumptions first (lens 1).

**The ipv4 skip (`_ipv4_is_ua_version`)**
1. A dotted quad is a user-agent version when it sits directly after `Token/`, `Token` is one
   capitalised alphanumeric run that starts its word (not after a word character, `.`, `/`, `:` or
   `-`), and the quad ends the token (only whitespace, a closing bracket, `;`, `,`, a quote, a
   backtick or end of line follows).
2. A URL, `key=value`, a bare address, a lowercase directory, `a/Chrome/<addr>`,
   `Server/<addr>.txt`, `Server/<addr>/path` and a five-part number all still report.
3. "The cost is accepted": a capitalised word, a slash and an address in prose reads as a version;
   the rule is `medium` and the allow-marker route stays open.
4. "Measured on the estate: 14 findings gone, none an address."

**The grace removal**
5. Both graces were dead code after 2026-11-18; removing them leaves behaviour on and after that
   date exactly as it was (G3 binary findings block; the board's legacy index form is no longer
   accepted).
6. The `binary_grace` key in `--json` and the summary's G3 field are gone, and nothing reads them.
7. `board advisory:` still prints, now as a fixed count.
8. `_EDGE_LEAD_RE` and `_EDGE_TRAIL_RE` stay, though the removal list named them, because the
   current strip reads them.

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and live
behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in scope,
and a non-goal that fences off the risk is a finding.

**Non-goals:** the later `leakscan` and `board` changes (`5c2fc7e6`, `dd429d19` and on) except as
they bear on this delta at HEAD; the G3 binary rules themselves and the board's v2 index form, which
were reviewed with their own items. Whether every child was ready for the cut-off is in scope only
as far as the delta's own text claims it.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else. Is
   "capitalised token, slash, quad, end" evidence of a user-agent version, or evidence of something
   wider? Is skipping in the validator the right place, against a narrower path (an allow-marker,
   a `.leakscanignore` glob for the PDFs, or a check on the PDF Info field alone)? Is a one-snapshot
   estate probe a measurement of the thing the rule will meet in future commits?
2. **Correctness & quality.** Re-drive claims 1–8 by probe on scratch files. Use addresses outside
   the documentation and private ranges `leakscan` already treats as safe, or the scanner stays
   silent for another reason and the probe proves nothing. Probe the regex's search window (the
   64-character look-back) and what lookbehind sees at that window's edge. For the removal, compare
   the gates' behaviour at a fixed date on or after 2026-11-18 before and after `734930ef`, on the
   same fixtures (a scratch checkout of `734930ef^` is a sanctioned way to get "before"). Record each
   overclaim against the text that makes it.
3. **Completeness / harvest.** Every surface that states the ipv4 rule, the G3 blocking date or the
   board's legacy acceptance agrees at HEAD (V3, V5): `tools/README.md`, `SECRETS.md`, the scanner
   docstrings, the changelog, skills that tell an adopter what `--json` holds. One home for each
   (V4). Mutate scratch copies to find tests that stay green on a broken skip (loosen and tighten
   the token regex; widen the end set). Any reader of the removed `--json` field, in this tree, in
   `instruments/`, in skills or templates a child stamps.
4. **Security & privacy**, mandatory. At design altitude: the skip is a hole in a publication gate
   on a public repo; who can craft text that lands inside it, and what classes of real address sit
   naturally in the accepted shape (log lines, config, prose about hosts). At code altitude: regex
   behaviour on long or adversarial lines (catastrophic backtracking, the look-back window), checked
   against an open catalogue (OWASP ASVS V5, CWE-1333 for regex denial of service). Aim
   `/security-review` at the code only from a clean tree, as *House rules* says; weigh a clean pass
   over markdown as nothing.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Load-bearing assumptions to attack

Falsifiable; damage each with a probe or confirm it by re-driving it.

- A1. No ordinary way a real IPv4 address is written in a repo's text fits the skipped shape.
- A2. The skip fires only where a product token precedes the quad, however long the line or the
  token.
- A3. On and after 2026-11-18, `leakscan` and `board --check` give the same exit code and the same
  findings after `734930ef` as before it, on every fixture.
- A4. Nothing atelier ships reads `binary_grace` or the removed summary field.
- A5. The estate figure in claim 4 reproduces, or its method is recorded well enough to re-derive.

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, on 2026-11-29 UTC, at `78bf586e`, the unit
tests from `tools/`, single-process under `nice`; its observed results:

```
cd tools && nice -n 10 python3 -m unittest test_leakscan   # Ran 481 tests, OK (about 200 s)
cd tools && nice -n 10 python3 -m unittest test_board      # Ran 113 tests, OK
cd tools && nice -n 10 python3 -m unittest test_report     # Ran 112 tests, OK
cd tools && nice -n 10 python3 -m unittest test_floor      # Ran 294 tests, OK (about 1,160 s)
nice -n 10 python3 tools/leakscan.py --selftest            # "selftest OK"
```

Check `uptime` first (load average was between about 70 and 100 when these ran: other passes share
this machine), run one heavy line at a time, and read exit codes explicitly.

**The estate probe.** Claim 4 is an asserted proof in scope. Re-derive it read-only if your machine
holds the sibling repos: run `leakscan` from your worktree over each, once at `af74cf91^` and once at
`af74cf91` (two scratch checkouts of atelier), and diff the ipv4 findings. Report counts only
(findings removed, findings added, how many of the removed are addresses by your judgement, and
why), never a repo name, path or the address itself. If the corpus has moved or the method cannot be
recovered, say what you measured instead and how it differs. The brief-writer did not run this.

## House rules for this run

- **Live systems:** read-only reads of live systems as needed; no live writes. A check that needs a
  write is marked NOT RUN, with why. No push, no write to GitHub, no network service changed.
- **Never print a secret** or any personal data. Probe addresses are synthetic and typed by you;
  findings from sibling repos are reported by count and class only. Probes use scratch files under
  your scratchpad, deleted when you finish.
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
  is PUBLIC: quote no secret, email address, home path, private repo name or estate fact. A probe
  string quoted in the verdict uses a documentation address (RFC 5737) and says so.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it, and says whether it
  is *reproduced* or a *risk*.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order, whatever your
spawn prompt says; the log is on rule 2's barred list. If you met any of it anyway, disclose what.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material is held outside the repo under the rule-1 split and released only after the reviewer's act-1 findings are committed -->

Rule 2 bars until phase 2: `docs/sessions/`, every prior verdict in `docs/reviews/`, every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title (this pass's item included: it carries
the author's own questions), the delta commits' message bodies, and beyond their first line:

- `docs/roadmap/115-guardrail-architecture-mike-commissioned/460-ipv4-rule-reads-a-browser-version-as-an-address.md`
  (intent record; its done note carries the author's account and estate probe)
- `docs/roadmap/010-board-store-migration-per-item-files-mik/190-remove-the-two-adoption-graces-after-their-date.md`
  (intent record; its done note carries the author's account and child probe)
- `docs/roadmap/010-board-store-migration-per-item-files-mik/170-the-index-projects-the-logical-first-paragraph-with-a-grace.md`
  and `docs/roadmap/020-policy-as-code-programme-five-tracks-mik/150-e7-residue-g3-binary-media-funded-as-its-own-i.md`
  (the items that set the two graces; open them in phase 2 for the principal's answers)

The board index, `docs/ROADMAP.md`, lists items by title; read no further in it than a title.

**This brief's held-back sibling is not in the tree.** Whoever orchestrates the pass holds it
outside the repo and every worktree, and releases it to you only after your act 1 is committed; by
count it holds 10 questions and 5 facts. Never look for it in git history, other checkouts,
scratchpads or temporary directories. Run by hand with no orchestrator, you open it yourself, as a
deliberate second act, after act 1 is committed, and disclose when.

The delta's own comments, docstrings, tests, README text and `CHANGELOG.md` entries carry the
author's account of why; they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/115-guardrail-architecture-mike-commissioned/460-ipv4-rule-reads-a-browser-version-as-an-address.md \
  --also-exclude docs/roadmap/010-board-store-migration-per-item-files-mik/190-remove-the-two-adoption-graces-after-their-date.md \
  --also-exclude docs/roadmap/010-board-store-migration-per-item-files-mik/170-the-index-projects-the-logical-first-paragraph-with-a-grace.md \
  --also-exclude docs/roadmap/020-policy-as-code-programme-five-tracks-mik/150-e7-residue-g3-binary-media-funded-as-its-own-i.md \
  "ipv4|_ipv4_is_ua_version|binary_grace|BINARY_GRACE|LEGACY_INDEX|board advisory"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Phase 1 (act 1).** Reproduce the floor first; work the lenses, your own assumptions, A1–A5 and the
re-run list. Append your verdict below a `---` divider in THIS file: provenance repeated (how you
were spawned, your tier, any orchestrator with its spawn prompt and release message quoted with
paths replaced by placeholders, what you read, the UTC day), per-lens answers, V1–V7 each answered or
discharged with grounds, each load-bearing assumption damaged or confirmed with its probe, a
per-commit ledger (read body-free yes/no, findings by id), findings with stable IDs (prefix `UA`:
`UA1`, `UA2`, …) and severities (MAJOR / MODERATE / minor / note), an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts, a re-run ledger and a follow-up checklist. **Record your
method beside them** (`REVIEW.md` § *The lifecycle*): what you examined, in what order, for which
check, what you left out and why; every check with its exact command or file and line and its
result; for every finding and non-finding, the evidence and the criterion that decides it. Then
STOP: act 1 is committed, unrevised, **before** the sibling is opened. Edit no other file.

**Phase 2 (act 2).** Open the sibling and the barred records; screen the delta commits' bodies;
append `### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions
and the author's account, any finding formed at reconcile marked as such, and the overall line
restated. Never revise act-1 text. Then fold the sibling in below the reconcile.

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept beneath it.

---

## Verdict — act 1 (cold reviewer, 2026-12-27 UTC)

**Overall: Not ready to use** (the brief's older word for this is FAIL; `REVIEW.md` § *The
lifecycle* step 3 gives the words in use since 2026-12-13). **2 MAJOR, 4 MODERATE, 5 minor, 2
notes.**

The word judges the work, and the two halves of the work come out differently:

- **The grace removal's behaviour claim holds.** On and after 2026-11-18 both gates give the same
  exit code and the same findings before and after `734930ef`, on every fixture I drove (160 rows).
  That half is sound to rely on. What is wrong with it is in its test edit (UA4) and in three texts
  (UA7, UA9, UA10).
- **The ipv4 skip is not to be relied on as it stands.** It stops reporting far more than a browser
  version: ordinary ways of writing a real address pass the gate, with a clean line and every
  suppressed count at zero (UA1, UA2), on a cost nobody is named as having accepted (UA3).

Act 1 was written before the held-back sibling, the intent records, the delta commits' message
bodies or any prior verdict was opened. Nothing below was revised after it was saved.

### Provenance

- **Reviewer:** a fresh session running as **`claude-fable-5-2`** (Fable 5.2), the exact model id
  the harness reports. Tier: Fable, the principal-named review tier, checked before any reading.
- **Spawned by:** the per-pass orchestrator, headless Opus 5.5 session `8c897f6a`, started for this
  pass by drain session `6c31d9bd-5900-4cce-9a86-bbf09fc0defb`. The orchestrator holds the context
  partition and commits the records. It is **off-tier, disclosed**: it forms no finding and writes
  no severity. Neither it nor the drain session wrote the brief or the delta.
- **Barred set:** the brief's, as written: brief-writer `8a554ca5` and its workers; queue run
  `08cd3b95` and everything it started. The orchestrator's stated choice was to take that set as
  written and to check that neither it nor the drain session is in it. I was started and instructed
  by none of them.
- **The principal's approval:** given for this pass as part of his weekly review drain, on
  2026-12-27 at about 11:10 UTC, by typing the review run command with no further words (as the
  orchestrator reports it; I did not see it).
- **Contact:** none with the author session, the brief-writer or any of their workers. The only
  messages I received are the spawn prompt below and, later, the act-2 release message (quoted in
  the reconcile).
- **Worktree:** `<WORKTREE>` (a placeholder), HEAD `0ed32947` at the start, clean. Read-only to me
  except for this file.
- **Paths are replaced:** in the quoted spawn prompt each absolute path is replaced by a named
  placeholder (`<WORKTREE>`, `<REVIEW_LOG>`), as `REVIEW.md` rule 4 asks of a public repo. Nothing
  else in it is changed.

The spawn prompt, verbatim:

````
You are the cold reviewer for one rule-4 cold review pass in the public repo `mike548141/atelier`.

**Who you are and what you review**
- Item: `atelier:160/1640` (board item `docs/roadmap/160-doctrine-review-owed/1640-rule-4-cold-pass-queued-ipv4-user-agent-and-grace-removal.md`; read no further in it than its title before act 2, as the brief says).
- Worktree: `<WORKTREE>`. Use absolute paths and `git -C "<path>"` everywhere; never `cd`. Double-quote every path you put in a shell command (a path may hold a space).
- Brief: `<WORKTREE>/docs/reviews/2026-11-29-1944-ipv4-user-agent-and-grace-removal-cold.md`. Read the brief in full first and follow it, with `docs/method/REVIEW.md` for the verdict shape. (The brief's re-run lines say `cd tools && ...`; run them without `cd`, e.g. `python3 -m unittest` with the tools directory as the working path via `-C`-style absolute paths or `PYTHONPATH`, whatever reproduces the same tests.)

**Start-up reading**: skip the repo's session-log step (`docs/sessions/`), whatever the repo's CLAUDE.md read order says: the log is on the barred list (REVIEW.md rule 2), and the brief says so too. If you meet any of it anyway, disclose what.

**Provenance (put this in your verdict's provenance)**
- Review tier: Fable, the principal-named review tier, checked at selection.
- You were spawned by the per-pass orchestrator, headless Opus 5.5 session 8c897f6a, which was started for this pass by drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb. The orchestrator holds the context partition, commits the records, forms no finding and writes no severity. Neither it nor the drain session wrote the brief or the delta.
- Barred sessions (per the brief): brief-writer session `8a554ca5` and its workers, and queue run `08cd3b95` with everything it started. You were not started or instructed by any of them. Barred-set choice: the orchestrator took the brief's barred set as written and checked that neither it nor the drain session is in it.
- The principal approved this pass as part of his weekly review drain, Mon 2026-12-28 ~00:10 NZDT (2026-12-27 ~11:10 UTC), by typing the review run command with no further words, his standing form for ordering the drain.
- Quote in the verdict's provenance what the orchestrator told you: this spawn prompt, the release message for act 2, and any resume message, verbatim or as an attached file (REVIEW.md rule 4), so a reader can check the orchestrator formed no finding. This repo is PUBLIC: quote them with each absolute path replaced by a named placeholder (`<WORKTREE>` for the worktree, `<REVIEW_LOG>` for the review log path, `<HELD_COPY>` for the held sibling path you will be given later), and say in the verdict that this was done.

**The model you run as**: state in the verdict's provenance the model you find yourself running as (exact model id). If it is not Fable, stop at once, review nothing, and tell the orchestrator so in your reply.

**The partition**: the brief's held-back sibling was removed from the repo on purpose. Never look for it in git history, other checkouts, scratchpads or temp directories. It is released to you by message after act 1 is committed.

**The review log**: a review earns trust only if its method can be checked, so keep a running log at `<REVIEW_LOG>` (one path per pass, outside the repo, so it survives a reboot; create the directory if needed). Record each check and its result, with the exact command or file and line; each candidate finding with its evidence and the criterion that decides it; each point checked and not raised. Enough for a third party to re-run the method and reach the same verdict. No secrets or live captures in it. Keep the wording to checks and evidence. This is a fresh pass: no log should exist at that path when you start; if one does, it is an earlier pass's, so do not read it and tell the orchestrator.

**Private while running, open once done**: until act 2 is saved, no other session reads, edits or comments on the log or steers the review, except on the principal's order or to stop harm. At the fold the orchestrator appends the log verbatim to the review under *Review log (reviewer, verbatim; private while the pass ran, opened at the fold)* and deletes the file. If you are ever revived, read your own log first.

**What you may write**: the review log, and otherwise only the brief file: act 1 below a `---` divider, an updated Status line, at the file's own column width (about 100), absolute ISO 8601 dates from `date -u`, NZ English. Scratch probe files go in your own scratchpad and are deleted when you finish.

**Live systems**: read-only reads as the review needs them. A verb of unsure effect counts as a write. No live write of any kind: a check that needs one is NOT RUN, with the reason. Allowlist fields before printing, because provider reads can carry credentials, and leave no captures in scratch.

**Load**: several review passes run at once on this machine. Check `uptime` first. Run any test suite under `nice -n 10`, one suite at a time, single process (no parallel runners), foreground with a long timeout, and prefer the targeted tests a finding needs over the whole suite where the brief does not require the whole suite. The brief's re-run list does require its listed suites: run each, one at a time.

**The whole review**: every part the brief and REVIEW.md ask for is done in full, in both acts: each file read whole where the brief says to read it, each re-run line run, the estate probe attempted as the brief describes (counts only, never a repo name, path or address). No part is skipped, sampled or cut short to finish sooner. A part that truly cannot be done is named NOT DONE, with the reason, beside the verdict, never left for a reader to infer.

**What you must not do**: commit or push (the orchestrator commits); open GUI apps; print a secret or personal data; write to a live system; touch any file outside the worktree's brief file, the review log and your scratchpad.

**Public repo**: refer to orchestrators by session id only; never write a private repo's name or path, a home path, or any fact about the principal's estate. Probe addresses quoted in the verdict use RFC 5737 documentation addresses and say so.

**How to finish act 1**: when act 1 is saved in the brief file (and the log is current), reply with the overall verdict line, the tally of findings by severity, the brief path, and the words "ACT 1 SAVED". Then wait: the orchestrator commits act 1 and sends you a release message for act 2. Act 2 (the reconcile, per the brief's Process section) ends with your reply "ACT 2 SAVED". Do not fold the sibling's text into the file yourself in act 2 beyond what the brief's Process asks of you in the reconcile; the orchestrator does the verbatim fold below the verdict.
````

**What I read before the brief, disclosed.** The spawn prompt; the repo and user instruction files
the harness loads (they hold private context this file does not carry); five recent commit subjects
the harness printed (two name other passes' act-1 commits by item number; none describes this
delta); this pass's item by its file name only. I skipped the session-log step and opened nothing in
`docs/sessions/`.

**What I met during the pass that reads as an author's account, disclosed.** (1) One-line sweep
excerpts from board items that are not on the barred list, one of which says where the shape came
from: `115/390` lines 48 to 49, "The 5 ipv4 hits are a browser user-agent version (`Chrome/x.0.0.0`)
in a PDF `Creator`". I met it after candidates C1 to C5 were formed and probed, and I use it under
lens 1, named as such. (2) The title line of `160/1640` in `docs/ROADMAP.md`. (3) The file names
(names only) of several prior verdicts in `docs/reviews/`, printed as citation strings by a test
run in a scratch copy. (4) Commit subjects on the delta's paths, the pointer commit's among them
(`cbf0d67a`). No prior verdict, no barred item, no message body and no session file was opened.
`--include-barred` was never used.

### Method

A running log of every check, with its command or file and line and its result, was kept outside
the repo while the pass ran; the orchestrator appends it verbatim at the fold. This section is the
summary; the log is the record. Order of work:

1. **Floor.** Both `merge-base --is-ancestor` lines printed 0. Both commits read whole and body-free
   with `coldsweep --commit` (155 and 1,337 lines of output). Later commits on the two tools listed
   by subject (27).
2. **Candidates named before any probe** (log §2): what the token shape is evidence of; whether a
   validator's silence is counted; who accepted the cost; whether the new tests pin the skip both
   ways; what the kept and renamed test code does; who reads the removed output.
3. **The re-run list**, five lines, one at a time under `nice -n 10`.
4. **Probes of the skip** on scratch strings and a scratch tree, in three trees extracted with
   `git archive` (before the removal, between the two commits, after the skip) and at HEAD.
5. **Sweeps** with `coldsweep` (the brief's line verbatim, and a second pattern).
6. **Mutation** of a scratch copy of HEAD's `leakscan.py`: 25 mutants of the skip, each against the
   whole `test_leakscan` module and `--selftest`; 2 more of the binary gate.
7. **Before/after comparison of the removal** at fixed dates, both tools, both planes.
8. **HEAD checks** on the surfaces the delta wrote (README, SECRETS, changelog, docstrings,
   cross-references).
9. **The estate probe** and two smaller estate checks (readers of the removed output; the children's
   boards as of the landing), read-only, counts and classes only.
10. **Doctrine for the acceptance test:** `SECRETS.md` § *The boundary's posture*, `GUARDS.md` (the
    intent and *Fail noisy, then subtract*), `REPO-STANDARD.md`, `EVIDENCE.md` §14 and §15,
    `PERSONAL-DATA.md`, `SECURITY.md`, the README's *What these scans cannot see*.

`tools/checklist.py --brief … --commit 734930ef --commit af74cf91` printed 7 shared lines, 0 local
lines and the brief's four sections; I worked from that list.

**Left out, and why.** `leakscan.py` (4,403 lines) and `board.py` (1,566) were read in the regions
the delta touches and the regions my probes needed, not end to end: the brief asks for the commits
whole, which were read whole. The later commits on the two tools were read by subject only, except
where a probe led into them (`57e11f91`, `dd429d19`, `89954b34`). The G3 rules themselves and the
board's index form are the brief's non-goals.

**Departures from my instructions, disclosed.** The first re-run line was started with a subshell
`cd` into `tools/`, against the spawn prompt's "never `cd`"; every later line used `env -C`. Four
long runs passed the harness's ten-minute foreground limit and were finished in the background by
the harness, and two were started there for that reason; no two heavy processes ran at once.

### The brief's framing, attacked first (rule 1)

- **"A browser version"** (the subject line, the changelog heading, the function's name). The code
  does not test for a browser, a user agent or a version. It tests for a capital letter, letters or
  digits, a slash, four dotted numbers, and an ending. The name states the intent; the shape is far
  wider than the name (UA1).
- **"The cost is accepted"** is carried into the brief's claim 3 in the passive, as the delta
  writes it. Accepted by whom is the question the delta does not answer (UA3).
- **Claim 6, "nothing reads them"**: I found no such sentence in the delta. The changelog says the
  JSON block and the summary field are gone and says nothing about readers. I tested it as the
  brief words it.
- **The non-goals** fence off later commits "except as they bear on this delta at HEAD". Two of my
  findings sit on that edge (UA7, UA10) and say so.

### My own load-bearing assumptions (lens 1, named before the probes)

| | Assumption the work rests on | Result |
|---|---|---|
| M1 | A capitalised run, a slash and a quad is evidence of a user-agent version | **False** (UA1) |
| M2 | A validator may stay silent, as the safe set does, because what it drops is known safe | **False here** (UA2) |
| M3 | Someone with the authority to narrow the gate accepted the cost | **Not shown** (UA3) |
| M4 | The tests written with the skip pin it in both directions | **False in part** (UA5, UA6) |
| M5 | A green suite after the removal means the same tests ran | **False** (UA4) |
| M6 | A removed output field has no reader | **False for the estate** (UA9) |
| M7 | No board notice will ever again be non-blocking, so the count can be a constant | **False at HEAD** (UA7) |
| M8 | One day's estate snapshot measures what the rule will meet | **It cannot** (lens 1, below) |

### The four lenses

#### 1. Approach and assumptions

**Is "capitalised token, slash, quad, end" evidence of a user-agent version?** No. It is evidence
that something with a capital letter sits before a slash. Every one of these has that shape and
carries a real address (quoted here with RFC 5737 documentation addresses; the probes used RFC 1918
addresses, which the scanner does not treat as safe):

- a Java log line, where `InetAddress.toString()` prints `hostname/literal`:
  `Call From MASTER01/192.0.2.10 to worker:8020 failed`;
- a Kerberos service principal name: `setspn -S HTTP/192.0.2.10 svc_web`;
- a Windows saved-credential target: `TERMSRV/192.0.2.10`;
- a proxy access log's hierarchy field: `DIRECT/192.0.2.10 text/html`;
- a dial string: `Dial(SIP/192.0.2.10)`;
- a label and an address in notes or a table: `Router/192.0.2.1`, `| NAS/192.0.2.5 | storage |`;
- a value under a key: `target=Server/192.0.2.10`, `addr = "Node/192.0.2.10"`;
- a path through a directory whose name has a space: `backups/Home Server/192.0.2.10 config.txt`;
- a file's own name: `Hosts/192.0.2.10`, `Network/192.0.2.1 router config.txt`.

The problem is real and worth solving. The evidence chosen for it is not the evidence the problem
offers. On both my measurements (UA11) the estate holds 12 matches inside the skip. Five are the
case the fix was written for: a `HeadlessChrome/N.0.0.0` string, on a line that also carries other
user-agent tokens, inside a PDF's metadata. The other seven are not a user agent at all: a file path
in a JSON listing, where a directory whose name ends in a capitalised word holds a file whose name
opens with a four-part number. So the shape was already catching something other than its subject
on the day it landed. Each of these narrower tests removes all five browser versions and lets the
address shapes above report (the first alone would still pass an address written after a
browser's own token):

- the token is one of a short list of browser product tokens;
- the line also carries a user-agent marker (`Mozilla/`, `AppleWebKit/`);
- the quad is `N.0.0.0`, the reduced form Chrome-family browsers send (from my own knowledge, not
  checked against a source in this pass), which as an address would name a network and not a host;
- the match sits in a document's metadata field, where the false positive was found and where no
  allow-marker can be written.

**Is the validator the right place?** It is a defensible place: a hit in a PDF's metadata cannot
carry an allow-marker, and an ignore glob cannot be the hatch for a binary, so the rule is where the
false positive has to be fixed. The fault is the width, and the seam: validators are a place where
a match vanishes uncounted (UA2).

**Is a one-snapshot estate probe a measurement of what the rule will meet?** No. It measures the
false positives the skip removes on one day. It says nothing about the false negatives the skip
will admit, because a gate exists to catch what has not been committed yet. "None an address" on
one day is not evidence that the address shapes above will not be written; it is only evidence that
they had not been.

#### 2. Correctness and quality

Claims 1 to 8, each re-driven (evidence in the log, §4, §8, §9):

| Claim | Result |
|---|---|
| 1. The user-agent shape is skipped | **Confirmed** for six of the seven test lines. The seventh, `(Edg/120.0.2210.91)`, never matched the ipv4 rule at all (UA6) |
| 2. A URL, `key=value`, a bare address, a lowercase directory, `a/Chrome/…`, `….txt`, `…/path`, a five-part number still report | **Confirmed as listed.** `key=value` holds only where the value is the address: `target=Server/<address>` is skipped (UA1) |
| 3. "The cost is accepted"; the rule is `medium`; the marker route stays open | The skip of `Server/<address> down` is **confirmed**. The two mitigations are **not mitigations** (UA3) |
| 4. "14 findings gone, none an address" | **Does not reproduce as written:** 12 gone, not 14, on the siblings' trees as of the landing; 0 added; none judged an address; 7 of the 12 are not a browser version either (UA11) |
| 5. Behaviour on and after 2026-11-18 is unchanged | **Confirmed**: 84 `leakscan` rows and 76 `board` rows, exit codes and findings identical |
| 6. The JSON key and the summary field are gone, and nothing reads them | Gone: **confirmed**. Nothing in this tree reads them: **confirmed**. One sibling repo reads the summary field (UA9) |
| 7. `board advisory:` still prints, as a fixed count | **Confirmed** at the landing. At HEAD the fixed count is wrong on a notice run (UA7) |
| 8. `_EDGE_LEAD_RE` and `_EDGE_TRAIL_RE` stay because the current strip reads them | **Confirmed** by reading: `index_title` calls both |

**The removal, before against after.** `leakscan`: 7 fixtures (clean, an unlisted binary, all four
gate rules, a listed binary, an email in text, an email in PNG text metadata, a binary beside an
address), 2 planes (whole tree; `--staged` in a scratch git repo), 2 modes (human, `--json`), on
2026-11-18, -19 and -20: 84 rows, exit code identical in all. In `--json` the findings and `clean`
are identical, `binary_grace` is the only key gone, every other key is byte-equal. In human output
exactly one line differs, the `suppressed:` line, by the one field. `board --check`: 13 fixtures
built with the before-tree's own renderers (new form, old form, junk, each with and without a
no-state item, a missing index, each also staged, and a tree with no board), on four dates from
2026-11-18: 76 rows, exit code, stdout and stderr byte-identical. On 2026-11-17 the two trees
differ, as they should.

#### 3. Completeness and harvest

- **Surfaces that state the ipv4 rule.** At HEAD the skip is stated in the source comment
  (`leakscan.py:631-660`), the changelog (`CHANGELOG.md:2229-2235`) and the test class. It is not in
  `tools/README.md` § *What these scans cannot see*, the place the README tells a reader to look
  before trusting a clean run (UA8). `--selftest` has no case for it in either direction.
- **Surfaces that state the G3 date and the board's legacy acceptance.** `SECRETS.md:277-287`,
  `tools/README.md:150-154` and `:694-708`, the `leakscan.py` docstring and block comment, and the
  changelog agree with each other on 2026-11-18 and on the removal (V5 holds there). One sentence in
  three places is false at HEAD: "every board finding blocks, so it is 0" (UA7).
- **Tests that stay green on a broken skip.** Seven loosening mutants survive (UA5). One subtest is
  vacuous (UA6).
- **Tests that stopped running.** The removal's rename shadows a test class (UA4).
- **Readers of the removed output.** None in `tools/`, `instruments/`, `skills/` or the templates.
  One in a sibling repo (UA9).
- **Cross-references the removal rewrote** reach a constant that no longer has the cited shape
  (UA10).

#### 4. Security and privacy

**Design altitude.** The skip is a hole in a publication gate on a public repo, where a push cannot
be retracted. Who can land text inside it: anyone who commits, an agent session above all, with no
intent needed, because the shapes in lens 1 are how logs, service names, paths and notes are
ordinarily written. A committer who means to get an address past the gate has easier ways than this
one, so the adversarial case adds little; the unintended case is the risk. The route is also quieter
than the sanctioned one. An allow-marker is counted, carries a reason and is attributable; the skip
prints nothing and leaves `suppressed: 0 by allow-marker` (UA2). The threats the design had to
answer were not enumerated anywhere in the delta: the comment lists what still reports and one
accepted cost, and stops there.

**Code altitude.** Checked against CWE-1333 and OWASP ASVS V5 (input validation). The token regex
has one greedy class, one fixed-width lookbehind and an end anchor, searched over at most 64
characters before the quad. Timed on single lines of 1.2 to 2.25 MB with up to 250,000 matches: 0.4
to 4.7 microseconds a match, linear, no super-linear growth; a whole `scan_text` over the worst
shape took 0.69 s with the skip and 0.84 s without. An over-long token fails safe: 63 characters is
skipped, 64 and up report. The lookbehind reads the real character before the search window, so a
token cut by the window is not taken for a word start. The 4 MiB line-window path was reasoned
through and not probed (log §10). No finding at code altitude.

**`/security-review`: not run, discharged with grounds.** It reads the session's pending diff. This
delta is landed, my worktree may hold no change but this file, and applying the diff as a pending
change is a write this pass does not permit. The code-altitude read was done by hand.

**Routing.** UA1 is a false negative in a scanner this repo ships, which `SECURITY.md` puts in
scope. The behaviour is already stated in the public source and changelog ("Accepted cost: a
capitalised word, a slash and an address in prose reads as a version"), so this file discloses a
class the repo has already published. Whether it takes the private path is the principal's call.

### The standing checklist

- **V1, no claim stronger than its evidence.** Not met: "a browser version" against the shape
  (UA1); "the cost is accepted" (UA3); "nothing reads them" as the brief words claim 6 (UA9);
  "always 0" (UA7); claim 4's figure, which does not reproduce as written and carries no method
  (UA11).
- **V2, re-run every recorded proof.** Done: the five re-run lines; the estate figure (claim 4);
  the changelog's "every probed child passed the check first" (UA13).
- **V3, a changed rule swept to every mirror.** Not met for the skip: the README's standing residual
  is not updated (UA8). Met for the removal's dates: README, SECRETS, docstring and changelog agree.
- **V4, one fact, one home.** The skip's home is the source comment, and `SECRETS.md:252-258` says
  a narrowing's record is never the code comment (UA3). `SECRETS.md:285-287` names its copies, which
  hold.
- **V5, no internal contradiction; a cross-reference reaches its rule.** Not met at HEAD in two
  places (UA7, UA10). The cross-references I followed and the rule each reaches: `SECRETS.md:284`
  to `010/190` (barred until act 2, checked then); `tools/README.md:153` to `010/190` (the same);
  `leakscan.py:55-57` to "the G3 block below", which holds the ended-grace comment (reached).
- **V6, security and privacy.** Lens 4, with `/security-review` discharged on grounds.
- **V7, spawn provenance.** In the brief (*Spawn provenance*) and repeated above.

### The brief's assumptions

- **A1. No ordinary way a real address is written fits the skipped shape. DAMAGED.** 26 probe
  lines and 8 path names in ordinary forms were reported before `af74cf91` and are silent after it
  and at HEAD (UA1).
- **A2. The skip fires only where a product token precedes the quad, however long the line or the
  token. CONFIRMED for length, with "product token" read as the code reads it.** A token of 63
  characters is skipped; 64, 65 and 200 report. A capital inside a longer lowercase run reports at
  every length tried, because the lookbehind sees past the window's edge. A one-letter token counts
  (`S/192.0.2.10` is skipped).
- **A3. Same exit code and findings on and after 2026-11-18, on every fixture. CONFIRMED** on the
  160 rows above.
- **A4. Nothing atelier ships reads `binary_grace` or the removed summary field. CONFIRMED** for
  this tree, before and after. Outside it, one sibling reads the summary field (UA9).
- **A5. The estate figure reproduces, or its method is recorded well enough to re-derive.**
  **DAMAGED in part.** The delta records no method (which repos, which trees, which command).
  Re-derived two ways it gives 12, not 14, with 0 added and 0 judged an address (UA11).

### Per-commit ledger

| Commit | Read body-free | Findings |
|---|---|---|
| `734930ef` board, leakscan: remove the two adoption graces past their date | yes, whole, `coldsweep --commit` | UA4, UA7, UA9, UA10, UA13 |
| `af74cf91` leakscan: skip a browser version in the ipv4 rule | yes, whole, `coldsweep --commit` | UA1, UA2, UA3, UA5, UA6, UA8, UA11 |
| later commits on the two tools (27) | subjects only; code read where a probe led | bear on UA4 (`89954b34`), UA7 (`57e11f91`), UA10 (`dd429d19`) |
| `cbf0d67a` (the pointer commit) | subject and time only | UA12 |

### Findings

Each finding says whether it is **reproduced** (shown happening by a command, so an *issue* in
`REVIEW.md`'s sense) or a **risk**. The work is doctrine by function, so every finding is the
principal's to decide (rule 3): all are recorded, nothing is applied. Counsel is labelled and sits
beneath the finding. Probe strings are quoted with RFC 5737 documentation addresses; the probes
themselves used RFC 1918 addresses, because the scanner treats the documentation ranges as safe and
would have been silent for that reason alone.

#### UA1 — MAJOR — the skip is far wider than a browser version: real addresses pass (reproduced)

**What.** `_ipv4_is_ua_version` (`tools/leakscan.py:649-660`) skips any dotted quad that follows one
capitalised alphanumeric run and a slash and ends its token. Nothing in it tests for a browser, a
user agent or a version. 26 probe lines and 8 path names that carry an address were reported before
`af74cf91` and are silent after it and at HEAD. Among them, with a documentation address standing
in for the probe's:

| Form | Example | Before | After, and HEAD |
|---|---|---|---|
| Java `hostname/literal` in a log | `Call From MASTER01/192.0.2.10 to worker:8020 failed` | reported | silent |
| Kerberos service principal | `setspn -S HTTP/192.0.2.10 svc_web` | reported | silent |
| Windows credential target | `TERMSRV/192.0.2.10` | reported | silent |
| proxy log hierarchy field | `- DIRECT/192.0.2.10 text/html` | reported | silent |
| dial string | `Dial(SIP/192.0.2.10)` | reported | silent |
| label and address in a table | `\| NAS/192.0.2.5 \| storage \|` | reported | silent |
| a value under a key | `target=Server/192.0.2.10` | reported | silent |
| after a backslash | `C:\Backups/192.0.2.10` | reported | silent |
| a product token with a real address | `Chrome/192.0.2.10` | reported | silent |
| three on one line | `Peer/192.0.2.1 Peer/192.0.2.2 Peer/192.0.2.3` | 3 findings | 0 |
| a path through a directory whose name has a space | `backups/Home Server/192.0.2.10 config.txt` | reported | silent |
| a tracked file's own name | `Hosts/192.0.2.10` | reported | silent |
| a tracked file's own name, with a description | `Network/192.0.2.1 router config.txt` | reported | silent |

**The command-line reproduction.** A scratch directory holding four such lines and one file named
in that form: `leakscan.py --root <dir> --terms <empty file>` exits 1 with 5 `ipv4` findings in the
tree before the skip, and exits 0 with "✓ leakscan clean (structural only)" and no `ipv4` line in
the tree after it and at HEAD.

**What decides it.** The brief names this as the work's worst failure. The house rule is
`SECRETS.md:230-233`: "Over-flagging is the fail-safe direction … where a tuning call is genuinely
uncertain, the scan flags"; and the principal's own words on narrowing a scanner, `GUARDS.md:19-23`
(his point (a)): "as specific or narrow an allowance as possible, so it only applies to what we want
it to and other things don't get excluded by mistake". `leakscan.py:160-161` says of real private
addresses that they "are estate topology and must be flagged", and `REPO-STANDARD.md:221-224` that a
public repo holds none. Two of the delta's own sentences are narrower than they read. "`key=value` …
still report" is true of `ip=192.0.2.10` and false of `target=Server/192.0.2.10`. "The token starts
the word … so `a/Chrome/192.0.2.4` … still report" does not keep a path out: a space in a
directory's name starts a new word, and the delta's one path test pins only `Logs/<address>.txt`.

**What the estate shows.** No real address was found skipped: on both my measurements (UA11) the
skip removes 12 matches and I judge none of them an address. But only 5 of the 12 are browser
versions. The other 7 are one string, seven times, in a tracked JSON file: a path through a
directory whose name is two capitalised words, to a file whose name opens with a four-part number.
That is the directory-with-a-space row of the table above, with a version where an address would
go. So the wider shape is not only constructed: it fired on real data on the day the skip landed,
and the changelog's "none an address" passes over it. The snapshot measures the false positives
removed on one day; it cannot measure the false negatives a later commit brings.

**Class** (for the decision, `REVIEW.md` § *When a finding is fixed before use*): an issue, and of
the kinds fixed before use on their own account: silent, irreversible (a publication) and a way
round a check.

> **Counsel (reviewer's, not a decision).** Keep the fix; narrow its evidence to what the problem
> actually offers. Any one of these removes all five browser-version findings in the estate: a short
> list of browser product tokens; a second user-agent marker on the line (`Mozilla/`,
> `AppleWebKit/`); the reduced `N.0.0.0` form; or confining the skip to document metadata, where the
> false positive arose and no allow-marker can be written. The last three let every form in the
> table report; the first alone still passes `Chrome/<address>`. Two together cost nothing more. The
> seven path-shaped matches would report again under any of them; they sit in a file that already
> carries several hundred ipv4 findings, so that file is someone's decision to make in any case.
> Recurrence prevention for the class (a detection narrowed by a heuristic wider than its evidence):
> a narrowing lands with a table of real-data shapes that must still report, pinned as tests, and
> its cost goes to the principal before it lands (UA3).

#### UA2 — MODERATE — the skip is uncounted: a skipped address prints like a clean run (reproduced)

**What.** A validator's "no" is a bare `continue` (`leakscan.py:1073-1079`). Nothing is tallied. The
reproduction under UA1 ends with `suppressed: 0 by allow-marker · 0 file(s) by .leakscanignore · …`
and a clean line; nothing says five matches were read as versions. The source's own header says
"The scan finds first and subtracts second, so a clean run states what it removed rather than
looking identical to a run that found nothing" (`leakscan.py:120-122`).

**What decides it.** `GUARDS.md:590-599`, *Fail noisy, then subtract*: "A guard that suppresses
silently produces the same output for 'nothing matched' and 'forty things matched and all were
exempted'". The principal's requirement (b), `GUARDS.md:24-26`. `EVIDENCE.md` §14: an instrument
announces what it dropped.

**Fairness to the delta.** The seam was silent before this delta: the safe set, a failed card
checksum and a placeholder value are dropped there uncounted. Those drop values that are decided
safe or provably not the thing. This is the first heuristic with a known false negative to be put
in that seam, and that is what makes its silence a defect.

**Class:** an issue; silent.

> **Counsel.** One more field on the `suppressed:` line and in `--json` (`N ipv4 match(es) read as
> a user-agent version`), zero included. With the count, the accepted cost becomes something a
> reader can see growing.

#### UA3 — MODERATE — "the cost is accepted" names nobody, and its two mitigations are not (risk)

To be checked against the intent record in act 2.

**What.** The comment at `leakscan.py:646-648` and the changelog (`CHANGELOG.md:2233-2234`) say the
cost "is accepted". Neither says by whom or when. The brief records that no document its writer
read carries a ruling of the principal's on the ipv4 shape. `SECRETS.md:252-258` is exact on this:
"**Narrowing coverage is the principal's decision** … recorded where they will meet it — the
roadmap or an ADR. Settling it at tool altitude, as a comment beside the pattern that does the
narrowing, is how a gap becomes invisible … never let the code comment be the record."
`GUARDS.md:26-27` asks for "who allowed it, why, and when".

The comment then offers two things that bound the cost. Neither does:

- **"The rule is `medium`."** Severity is "confidence only, never the response"
  (`leakscan.py:220`). An `ipv4` finding blocks like any other, so a missed one is a missed block.
- **"The marker route stays open for that one."** An allow-marker removes a finding. It cannot
  restore one the validator never made. For a false negative there is no route to open.

**What decides it.** V1, and the two rules quoted. If the intent record carries the principal's
informed acceptance of this cost, this finding falls to the wording of the comment; act 2 checks.

**Class:** a risk, of the security kind (a narrowing with no named owner).

> **Counsel.** Put the narrowing and its cost to the principal in plain words, with UA1's table in
> front of him, and record his answer in the item; then let the comment point at it.

#### UA4 — MAJOR — the removal's rename shadows a test class: 12 gate tests do not run (reproduced)

Eleven stopped running at `734930ef`; a twelfth has been added to the dead class since.

**What.** `734930ef` renames `class BinaryGrace(_TreeCase)` to `class BinaryGate(_TreeCase)`. A
`class BinaryGate(_TreeCase)` already existed earlier in `tools/test_leakscan.py` ("The ruling's
core: an unread binary BLOCKS until a reasoned, hash-bound entry accepts these exact bytes"). The
second definition rebinds the module's name, and `unittest` collects by name, so the first class is
never run.

- Before the commit: `python3 -m unittest test_leakscan.BinaryGate` ran 11 tests, and
  `test_leakscan.BinaryGrace` ran 8.
- At the commit and at HEAD: `test_leakscan.BinaryGate` runs 6, all from the later class
  (`tools/test_leakscan.py:3983-4046`). The earlier class (`:2499-2604`) now holds 12 test methods;
  none runs.
- The twelfth, `test_the_listing_names_a_glob_ignored_tracked_binary`, was added to the dead class
  by a later commit (`89954b34`, 2026-12-21), so it has never run in the suite.
- It is the only duplicate: an AST count over all 68 `tools/test_*.py` modules (746 classes) finds
  no other repeated class, function or method name.

**Nothing has regressed behind it yet.** Copied under a new name in a scratch file, all 12 pass.

**What it costs.** With the class dead, a change that lets a `.leakscanignore` glob hide a tracked
binary (the `if ignored:` branch of `scan_paths` made unconditional, which undoes the rule that a
glob "cannot be the hatch for a binary") leaves the collected `test_leakscan` module green (506
tests in the scratch copy), `test_report` green (114), and `test_floor`'s G3 class green; only the
two shadowed tests red. (`test_floor` whole was also run against that mutant in the scratch copy:
its 45 failures and 1 error are all in four tests that read the repo around `tools/`, which the copy
lacks; none concerns the gate. I did not run an unmutated baseline there to prove it, and say so.) A
second mutant, `--disable` accepting a binary rule's name, is still caught, by `test_floor`.

**What decides it.** `REVIEW.md`'s scope: "a wrong test verifies nothing, so tests are reviewable
on the same footing as the code". The delta's claim 5 rests on a suite that stayed green while the
same commit took eleven tests out of it. The silent kind, in the doctrine's own words: "a check
that reads green while not checking".

**Class:** an issue; silent, and it grows with use (a later session has already added a test to
the dead class).

> **Counsel.** Rename one of the two classes and confirm the count rises by 12. Recurrence
> prevention: a small floor test that fails on a repeated top-level name in any test module.

#### UA5 — MODERATE — seven loosenings of the skip leave the whole suite green (reproduced)

**What.** 25 single-edit mutants of the skip, each against all of `test_leakscan` and `--selftest`
in a scratch copy of HEAD (the table is in the log, §6). Fourteen are caught. Of the eleven that
survive, four tighten the skip or only change its cost. Seven WIDEN what the gate stops reporting:

| Mutant | What it would newly skip |
|---|---|
| the lookbehind loses `:` | `scheme:Token/<address>` |
| the token class gains `.` | `Nas.local/<address>` |
| the token class gains `-` | `DESKTOP-AB12/<address>` |
| the token class gains `_` | `My_Host/<address>` |
| the token may start with a digit | `3Com/<address>` |
| the end set gains `-` | `Server/<address>-<address>` (a range) |
| the end set gains `\|` and `>` | a quad before a pipe or a closing tag |

`--selftest` exits 0 on every mutant, the one that switches the skip off included: it holds no case
for the skip in either direction, so the re-run line "selftest OK" is no evidence about this delta.

**What decides it.** The house standard `REVIEW.md` cites from this very test file: a narrowed rule
is pinned in both directions "because a tightening is the one kind of change that can quietly
become a hole". `test_the_token_must_start_the_word` pins four of the five excluded characters and
misses the colon; nothing pins the token's character class or the end set beyond `.`, `/` and `:`.
`EVIDENCE.md` §15 applies as a caution on my own method: surviving mutants prove tests are not
wired to a behaviour; killed ones do not prove the behaviour right (UA1 is the proof of that here).

**Class:** an issue (shown by mutation); silent.

> **Counsel.** Whatever shape the skip takes after UA1, pin each excluded neighbour and each end
> character with one must-still-report line, and add one skip case and one must-report case to
> `--selftest`.

#### UA6 — minor — one of the seven "skipped" test lines never matched the rule (reproduced)

`(Edg/120.0.2210.91)` in `test_the_user_agent_shape_is_skipped` (`tools/test_leakscan.py:1305`). The
ipv4 rule takes one to three digits a part (`leakscan.py:338`); `2210` has four, so nothing matches,
with or without the skip. The tree before `af74cf91` is already silent on it, and the mutant that
switches the skip off produces six failing subtests, not seven. It is also the test's only
closing-bracket case, so the mutant that drops `)` and `]` from the end set survives. Decided by V1:
the line asserts a skip that never happens.

#### UA7 — MODERATE — at HEAD a board notice is counted as zero, against three texts (reproduced)

The cause is shared with a later commit.

**What.** `734930ef` deleted the `(exit code, advisories)` return of `_run_check`, hard-wired
`print(advisory_count_line(0))`, and wrote the reason in three places: the docstring ("Every board
finding blocks, so for the board the count is always 0", `tools/board.py:1068-1074`),
`tools/README.md:153-154` ("every board finding blocks, so it is 0") and the test class docstring
(`tools/test_board.py:606-609`). All true at the landing (claim 7 confirmed there).

On 2026-12-14 a later commit (`57e11f91`) added a new dated notice: an index built under the older
glyph reading passes `--check` with a `⚠` line until 2027-01-31 (`tools/board.py:186-208`,
`:1158-1162`). It did not restore the count. At HEAD, on a scratch board in that state:
`board.py --check` exits 0, prints the `⚠` line, then `board advisory: 0 finding(s) — reported, not
blocking.`; and `floor.py --plane ci` shows `✅ board       enforced`, not `🟡`.

That is the thing the count line was built to prevent: the removed README text said the notice shows
"as `🟡 board` on its summary, so the notice survives a green run".

**What decides it.** Lens 3 (every surface agrees at HEAD) and V5. The brief's non-goals let later
commits in "as they bear on this delta at HEAD": the three sentences are this delta's, and they are
false at HEAD. The missing count is the later commit's omission, made easy by this one's removal of
the mechanism in place of leaving it at zero.

**Class:** an issue; silent (a green tick over a dated warning).

> **Counsel.** Restore the count's plumbing (a notice run reports a count of 1) and correct the
> three sentences. If the later commit has its own pass queued, this belongs in it too.

#### UA8 — minor — the accepted false negative is not in the README's standing residual (V3)

`tools/README.md:21-36`, *What these scans cannot see (read this before trusting a clean run)*, is
where the repo states "the classes each scan *structurally* cannot catch", and `SECURITY.md` rests
on it: a miss in a documented class "is a documentation pointer, not a vulnerability". The leakscan
bullet lists paraphrase, unlisted terms and non-NZ shapes. It does not list an address after a
capitalised word and a slash. The cost is stated only in a source comment and the changelog. A risk,
not reproduced as a harm; decided by V3 and `EVIDENCE.md` §14.

#### UA9 — minor — one sibling reads the removed summary field, and reads "absent" as "zero"

Reproduced by reading; reported by count and class only.

Nothing in this tree read `binary_grace` or the summary's G3 field, before or after (A4 confirmed).
Across the 30 sibling repos on this machine, the removed names appear on 12 lines in 3 repos at
their heads: 10 in markdown records, 2 in code. Both code lines were there as of the landing.

- One is a shell script that pulls the count out of the summary line with `sed` (matching the text
  `G3 finding(s) warned`) and tests it with a default of 0 when empty. Its own comment says the
  tally is read so that wording drift cannot "read as 'nothing was warned'". With the field gone the
  default supplies the zero.
- The other is a test whose stand-in prints the old summary line.

From 2026-11-18 the true count is zero, so the script's answer is not wrong today. It is the
brief's named failure all the same, in its harmless form: a reader left parsing a field that is
gone. No reader of the `--json` key was found. The changelog entry records no check for readers;
the next removal of the same kind does ("nothing in the estate read either key",
`tools/README.md:729-730`).

> **Counsel.** Tell the child (one line, by the usual route down). For removals of output, make the
> estate-reader check and its count part of the entry, as the later one did.

#### UA10 — minor — five rewritten cross-references reach a constant without the cited shape (V5)

`734930ef` changed "leakscan's `BINARY_GRACE_UNTIL`" to "leakscan's `TYPE_LEVEL_UNTIL`" in six
comments, each citing it as the model of "one dated constant compared with the UTC clock". Five
remain at HEAD: `attribscan.py:60`, `blockscan.py:282`, `pdlistscan.py:44`, `pins.py:119` and
`:238`. At HEAD `TYPE_LEVEL_UNTIL` is no longer compared with the clock: "The warning path is
removed (`115/490`); the constant stays because the refusal below names the date"
(`leakscan.py:1344-1346`). The replacement was itself marked for deletion when it was chosen, and
its warn path went four days later (`dd429d19`). The constant that has the shape at HEAD is
`SHORT_DIGEST_UNTIL` (`leakscan.py:1358`). V5: the pointer finds its name and not its rule.

> **Counsel.** Describe the shape in the comment itself, with no named example to go stale.

#### UA11 — minor — "14 findings gone, none an address" does not reproduce as written

`CHANGELOG.md:2235`: "Measured on the estate: 14 findings gone, none an address."

**Re-derived two ways** (read-only; counts and classes only; no name, path or address left the
probe):

| Measurement | Repos | Removed by the skip | Added | Judged an address |
|---|---|---|---|---|
| each sibling's tracked tree as of its last commit before the landing, scanned through the command line by the tools before and after `af74cf91`, ipv4 findings diffed | 29 of 30 (one had no commit by then) | **12**, in 3 repos | 0 | 0 |
| each sibling's working copy on 2026-12-27, HEAD's tool with the skip on against off, every skipped match recorded | 30 | **12** matches, in 3 repos | 0 | 0 |

Both give 12, not 14. atelier's own tree at the landing commit gives 0 by the first method. On the
first measurement no repo's exit code changed (22 exit 0 both ways, 7 exit 1 both ways).

**What the 12 are.** 5 are `HeadlessChrome/N.0.0.0` in PDF metadata, with other user-agent tokens
on the line: browser versions. 7 are one string, seven times, in one tracked `.json` file: a path
to a file whose name opens with a four-part number, under a directory whose name ends in a
capitalised word. I judge those a version in a file name, not an address: every part is 9 or less,
it is the same number all seven times, and it leads a document's name. I read them masked (letters
and digits replaced), not in clear, so that is a judgement from shape.

**What decides it.** V2: a recorded measurement is re-run, and this one comes back two short. V1:
"none an address" is true on my reading and still says less than the measurement showed, since 7
of the 12 were not browser versions either (UA1). A5: the delta gives no repo list, no tree
(tracked or working copy) and no command, so the two missing findings cannot be traced from it.
The intent record may hold the method; act 2 checks.

**A caution for whoever re-runs it.** A whole-repo diff of findings goes blind in a repo whose
findings pass the 50,000 materialisation cap: both runs build the same first 50,000 and the
difference disappears. One sibling's working copy is over the cap on 2026-12-27, and my first diff
there read 0 where the truth is 7. Counting the skipped matches directly is the safe method.

#### UA12 — note — the pass's pointer landed thirteen minutes after the work, in a commit of its own

Neither landing commit touches the board store (`coldsweep` reported "0 board-store file(s)" for
both). The item `160/1640` was created by `cbf0d67a` at 2026-11-20T08:19:42Z; the two landing
commits are at 08:06:23Z and 08:06:56Z, and two unrelated commits sit between. Rule 4 puts the
pointer "in the same commit that lands the work", or, under an orchestrator, at the orchestrator's
merge. Whether `cbf0d67a` was that merge's own push cannot be told from the tree, so this is a note
for the principal and no more: for thirteen minutes two changes to publication gates sat on `main`
with no pointer.

#### UA13 — note — "Every probed child passed the check first" reproduces, and does not say how many

`CHANGELOG.md:2223`. I rebuilt each sibling's board as of its last commit before the landing and ran
`board.py --check` from the trees before and after the removal: 20 siblings had a split board then,
and 20 of 20 were current under both. The claim holds. The entry gives no count and no method, so a
reader cannot tell 20 of 20 from 2 of 20 (V1).

### Checked and not raised

Each was looked at, with the evidence in the log, and is not a finding:

- **Regex cost** on long and hostile lines (CWE-1333): linear, microseconds a match (lens 4).
- **The look-back window's edge:** an over-long token reports; the lookbehind reads the character
  before the window. No hole.
- **Non-ASCII neighbours and tokens** (`éChrome/…`, `École/…`, a full-width capital): all report.
- **The too-tight side of the skip:** a browser version at a sentence end (the version, then a full
  stop), inside `<td>…</td>`, or before `}`, `|`, `>`, `:` or a non-breaking space still reports.
  That costs a marker and is loud, so it is not raised. (It bit this file's own draft once.)
- **A carriage return after the quad:** `splitlines()` ends the line there, so the version is
  skipped as intended.
- **The 4 MiB line-window path:** reasoned through, not probed (log §10).
- **`_grace_remedy` kept by the removal:** it had a second caller at the landing.
- **`ItemParagraph`**, the test class carved out of `LegacyGrace`: self-contained.
- **The removed tests of the removed code** (`LegacyGrace`, the grace cases of `BinaryGrace`,
  `AdvisoryCount`, `StagedPlane`, `BracketsInATitle`, `test_floor`'s graced board): each tested only
  the path that went.
- **`test_report`'s summary pin** and the `suppressed:` line agree after the removal.
- **`SECRETS.md`, the README and the `leakscan.py` docstring** agree on the G3 date and its end.
- **The README never documented `binary_grace`**, so no text was left describing a key that is gone.

### Re-run ledger

All at HEAD `0ed32947`, 2026-12-27 UTC, one at a time, single process, `nice -n 10`. Load average at
the start 10.15; it peaked near 44 during the mutation runs.

| Line | Result | The brief's figure (at `78bf586e`) |
|---|---|---|
| `python3 -m unittest test_leakscan` (from `tools/`) | exit 0, Ran 508 tests in 52.5 s, OK | 481, OK |
| `python3 -m unittest test_board` | exit 0, Ran 124 tests in 15.6 s, OK | 113, OK |
| `python3 -m unittest test_report` | exit 0, Ran 114 tests in 14.4 s, OK | 112, OK |
| `python3 -m unittest test_floor` | exit 0, Ran 302 tests in 382.9 s, OK | 294, OK |
| `python3 tools/leakscan.py --selftest` | exit 0, "selftest OK" | "selftest OK" |

The counts differ because HEAD has moved. Every line is green. Green is weaker evidence than it
reads: twelve tests in `test_leakscan` are not among the 508 (UA4), and `--selftest` holds no case
for the skip (UA5).

Other recorded proofs re-run: claim 4 (UA11); "every probed child passed" (UA13); the two
`merge-base` lines and the two `coldsweep --commit` lines (all 0).

### Not done, and limits

- **`/security-review`: NOT RUN**, discharged with grounds (lens 4).
- **The 4 MiB line-window path: NOT PROBED**, reasoned (log §10).
- **An unmutated `test_floor` baseline in the scratch copy: NOT RUN.** It bears on one sentence of
  UA4 only, which says so.
- **The estate probe is of this machine's copies.** 30 sibling repos, found through
  `tools/estate.py`; a repo that is not checked out here was not measured.
  The working-copy measurement scans whatever is on disk in each repo, a peer session's uncommitted
  work included. The seven path-shaped matches were judged from their masked shape, not in clear.
- **`leakscan.py` and `board.py` were not read end to end** (see *Method*).

### Follow-up checklist

For the principal to decide (rule 3). Nothing here is applied.

- [ ] UA1: decide whether the skip stays as shaped, is narrowed, or is withdrawn until narrowed.
- [ ] UA2: decide whether a heuristic skip must be counted on the `suppressed:` line.
- [ ] UA3: accept or refuse the cost, in the item, with UA1's table in view.
- [ ] UA4: rename one `BinaryGate` class; confirm the suite's count rises by 12; decide on a
      duplicate-name check for test modules.
- [ ] UA5, UA6: pin the surviving loosenings; replace or remove the vacuous line; add the skip to
      `--selftest`.
- [ ] UA7: restore the board's advisory count for a notice run; correct the three sentences.
- [ ] UA8: add the accepted class to the README's standing residual, or remove the class.
- [ ] UA9: tell the one child its script reads a field that is gone.
- [ ] UA10: reword the five cross-references.
- [ ] UA11 to UA13: as recorded.
- [ ] Act 2: the reconcile against the held sibling, the intent records and the commit bodies.
