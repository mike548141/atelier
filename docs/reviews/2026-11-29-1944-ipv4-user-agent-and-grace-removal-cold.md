# Cold review — `leakscan`'s ipv4 user-agent skip and the two adoption graces removed (`160/1640`)

**Status: VERDICT WRITTEN 2026-12-27 UTC, both acts — Not ready to use (2 MAJOR, 4 MODERATE, 6 minor,
1 note after the reconcile; one act-1 note withdrawn). Every finding awaits the principal's decision
(rule 3); nothing is applied.**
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
count it holds 10 questions and 5 facts. (Pass ran 2026-12-27 UTC: the sibling is now folded in
verbatim at the end of this file, under *Deferred sibling, folded below the verdict*.) Never look
for it in git history, other checkouts, scratchpads or temporary directories. Run by hand with no
orchestrator, you open it yourself, as a deliberate second act, after act 1 is committed, and
disclose when.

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

### Reconcile (act 2, 2026-12-27 UTC)

**Overall, restated: Not ready to use. 2 MAJOR, 4 MODERATE, 6 minor, 1 note.** One act-1 note (UA12)
is withdrawn below, on my own error. One minor (UA14) is formed at reconcile and marked so. No act-1
finding changed severity, and nothing above this heading was revised.

#### Provenance of act 2

Act 1 was committed by the orchestrator as `b701cd24`. Before opening anything I checked that the
commit holds the brief alone with the same line counts as my write (747 insertions, 1 deletion) and
that the worktree was clean. The release message, verbatim, with the sibling's absolute path
replaced by `<HELD_COPY>` and nothing else changed (its first and last lines are the harness's
wrapper around the orchestrator's words):

````
The coordinator sent a message while you were working:
Act 2 is released: act 1 is committed and landed on main as b701cd24, unrevised. Act 2 may now read one file, the held sibling, at <HELD_COPY>, and the records the brief's "Deferred reading" section bars until phase 2 (the session log stays barred unless the brief says otherwise). Do the reconcile as the brief's Process section asks: append `### Reconcile` beneath your verdict, per-finding notes against the sibling's questions and the author's account, any finding formed at reconcile marked as such, the overall line restated, and act-1 text never revised. Leave the verbatim fold of the sibling's text to the orchestrator. Keep your review log current. This release message goes into your verdict's provenance verbatim, with each absolute path replaced by a named placeholder (`<HELD_COPY>` for the sibling path), as your spawn prompt said. Do not commit or push. When act 2 is saved in the brief file, reply "ACT 2 SAVED" with the restated overall line and tally.

Address this before completing your current task.
````

It is process only: a path, what may be read, the deliverable's shape. It carries no question about
the delta and asks for no finding to be changed. No other message reached me.

**Opened in act 2, in this order, each for the first time:** the held sibling, whole (5 facts and 10
questions, as the brief counted); the item `160/1640`; the intent records `115/460` and `010/190`;
the message bodies of `734930ef`, `af74cf91` and the pointer commit `cbf0d67a`; `010/170`;
`020/150`, lines 26 to 97 (the principal's answers and the corrections recorded beneath them). **Not
opened:** `docs/sessions/`, which stays barred; any prior verdict in `docs/reviews/`, none being
pointed at by the brief or needed. One `coldsweep` with its default exclusions showed one line of
`160/970`.

**A provenance detail the bodies add.** The two delta commits carry a Sonnet 5.5 co-author line and
the pointer commit an Opus 5.5 one. The brief's "(Opus 5.5, principal-opened)" describes the queue
run, not the worker's model. No finding.

#### A correction to act 1, made first: UA12 is withdrawn

Act 1 said the pointer "landed thirteen minutes after the work" with "two unrelated commits"
between. That read the commits' author dates as landing times. The committer dates say otherwise:
`734930ef` was committed at 2026-11-20T08:31:35Z, `af74cf91` and `cbf0d67a` at 08:31:36Z, and in
topological order they are consecutive with nothing between. The pointer commit's body says the
same: the two closing commits "land with this one". So the three were landed together, the pointer
in the last commit of the series, which is the form rule 4 gives for a landing under an
orchestrator. There was no window. The error was mine, and the act-1 text stands above as written,
wrong on this point.

#### The principal's answers that are the removal's acceptance test

Read through the intent record, as the brief directs. `010/170`: his "I agree" (2026-10-18) to a
"one-release grace period" for the board's old index form. `020/150`: "Grace period (Recommended)"
(2026-10-18) and "Firm; queue fixes now" (2026-11-08) for the G3 rules. Both make 2026-11-18 the
first day the old behaviour ends, which is what the removed code did on and after that date and what
A3 confirmed the removal preserves. The acceptance test is met for the removal's behaviour.

#### The sibling's facts

- **F1** (four forms silent, two reported, on an address outside the documentation ranges): agrees
  with my probes line for line in kind. It is UA1.
- **F2** (documentation addresses prove nothing about the skip): the probes used RFC 1918 addresses
  for that reason.
- **F3** (does the lookbehind see before `pos`): probed in act 1; it does, and an over-long token
  reports (A2).
- **F4** (the author's three hardest questions): answered under UA1, A3 and UA9 below.
- **F5** (no reader in this tree; children not searched): the same in this tree; the children were
  searched in act 1 (UA9).

#### The sibling's questions

| Question | Where act 1 stands | Note at reconcile |
|---|---|---|
| Q1. Is the accepted cost stated narrower than it is? | UA1 | Yes. The intent record states it narrower still: "followed by a space in prose" |
| Q2. Would a token list, a preceding `Mozilla/5.0`, or quads ending `0.0` hold the 14 with fewer holes? | UA1's counsel, reached without the question | They hold the 5 browser versions. The other 9 of the author's 14 are not user-agent strings (UA11), so they would report again, which is a separate thing to decide |
| Q3. A token longer than the window; a word the window cuts | A2, confirmed | Nothing to add |
| Q4. Is `medium` plus the marker route a defence when the skip prints nothing? | UA2, UA3 | No |
| Q5. Would a skip scoped to the PDF Info field have answered `115/460`? | lens 1 | For the 5 it was filed for, yes, with no change to text scanning. The 9 others were in text |
| Q6. Is a constant known-zero line honest, or a count of nothing? | UA7 | Act 1 found where it goes wrong at HEAD. The question's own point also holds from the landing: a hard-wired 0 is a constant, and `GUARDS.md` asks for a count, "a known zero included" |
| Q7. Same exit, findings and lines at 2026-11-18 and -19 on the tree before, and at HEAD unpatched | A3, confirmed, for the trees before and after | Done in act 2 for HEAD on the real clock: 28 rows (7 fixtures, 2 planes, 2 modes) against the tree before at 2026-11-18, the same exit code in all, the same findings by rule and path. Output lines at HEAD differ by later removals, which are the brief's non-goals |
| Q8. Does every caller of `index_title` still call it in the shape it now takes? | not checked in act 1 | Checked in act 2: `board.py:539`, `:583`, `:586` and `archivecut.py:506` at HEAD, and the three callers at the landing, each pass one argument; every `run_check` call takes the new shape. Not a finding |
| Q9. Do the comment edits point at a deleted name or a stale date? | UA10 | Yes, five of them at HEAD |
| Q10. Does the delta overclaim the child probe; was "the list goes to" the principal done? | UA13 | No overclaim in the delta's text. The step toward the principal is not recorded as done: UA14, formed at reconcile |

The sibling was a floor and was treated as one. Four findings lie outside it altogether: the
shadowed test class (UA4), the surviving mutants (UA5), the vacuous test line (UA6) and the README's
residual (UA8). A fifth, the sibling repo's reader (UA9), fills the gap F5 names. The estate
figure's re-derivation (UA11) was the brief's ask, not the sibling's.

#### Per finding, against the author's account

- **UA1, MAJOR, stands.** The author asked this pass the question outright ("is that the right
  cost?"). The answer is no. The author's own record makes the case stronger than my probes did: of
  the 14 findings its estate probe removed, the intent record lists "2 in text, 7 four-part clause
  numbers after a capitalised folder in an archive manifest, and the 5 PDF Info `Chrome/…` Creator
  versions". Nine of fourteen were not browser versions. The record read that as proof of safety ("0
  of them an address"); it is also proof that the shape was never specific to a user agent, on the
  day it was measured. One correction to my own wording: act 1 judged the seven, read masked, to be
  "a version in a file name". The author, who read them in clear, calls them clause numbers. Either
  way not an address, and the author's reading is the better informed.
- **UA2, MODERATE, stands.** The silence was known: the item says "a real address the new shape
  skips reports nothing", and gives it as the reason this pass was queued.
- **UA3, MODERATE, stands, and is now shown where act 1 could only say "not shown".** `115/460`
  reads "**Owed:** decide whether `ipv4` should skip…", and its done note reads "Accepted cost,
  pinned by a test". No answer of the principal's is cited there, in the commit body or in the item.
  The deciding and the accepting were the worker's. In fairness: the roadmap record does name the
  cost in prose, which is half of what `SECRETS.md:252-258` asks, and the author queued this pass in
  the same landing with the cost as its first question. What is left is that a publication gate ran
  narrowed from 2026-11-20 until this pass on a worker's acceptance, and that the cost as recorded
  is narrower than the cost as built (Q1). The commit body repeats "the allow-marker route stays
  open for it", which is the mitigation that is none.
- **UA4, MAJOR, stands.** Nothing in the sibling or the author's account touches it. The done note
  records the rename as intended: "`BinaryGrace` (now `BinaryGate`: the post-date blocking tests
  kept)". `020/150` adds weight: that a glob cannot skip the gate for a binary is one of the
  principal's answers of 2026-11-08 (item (d), "the gate runs before the ignore file for a binary,
  so no glob skips it"), and the tests that guard that answer are among the twelve that do not run.
- **UA5, MODERATE, stands.** The commit body says "with tests both ways". That is true of the forms
  it lists and not of the neighbours and end characters the seven surviving mutants move.
- **UA6, minor, stands.** Not in the author's account.
- **UA7, MODERATE, stands** (Q6 above). The done note records the choice plainly: "`_run_check`'s
  tuple (it returns the exit code; `main` prints `board advisory: 0`)".
- **UA8, minor, stands.** Not in the author's account.
- **UA9, minor, stands.** The author's question was about the `--json` key, and no reader of the key
  exists, in this tree or in the siblings. The reader I found is of the summary field, which the
  author's question did not reach.
- **UA10, minor, stands** (Q9 above).
- **UA11, minor, stands, and is now narrower.** The intent record and the commit body give the
  breakdown the changelog leaves out: 5 PDF Creator versions, 7 clause numbers in an archive
  manifest, and 2 "in text" ("a version in a script"). My 12 are the 5 and the 7, class for class,
  found without that list. The 2 in a script I did not find on either corpus: the tracked trees as
  of the landing, or the working copies on 2026-12-27. A file that was on disk and untracked on the
  day of the probe would explain it; the record names no command and no tree, so it cannot be
  traced. A5 as reconciled: 12 of 14 reproduce; the method is still not recorded.
- **UA12: withdrawn** (above).
- **UA13, note, stands.** The intent record and the commit body carry the count the changelog lacks:
  "17 children with a board, 0 red". My 20 of 20 comes from a wider reading of which siblings count.
  The outcome is the same.

#### UA14 — minor — formed at reconcile — two steps owed toward the principal, not recorded (risk)

`010/190` set two steps before the removal. One: "check which children have not yet rebuilt their
index or listed their binaries … That list goes to" the principal, "so the cut-off reds are
expected, not a surprise". Two, added from the cold pass of `010/170`: "Put 'one release' to the
principal before the cut-off (PP11) … Raise it with the child counts at the 'list goes to' [the
principal] step, as a briefing question."

The done note records the probe (17 boards, 0 red; 29 repos leak-scanned, 2 red on the binary rules)
and then: "The per-repo list is in the run's scratch only." No open record says the list, the two
red repos or the "one release" question reached him. The item was claimed on 2026-11-20, two days
after the cut-off, so "before the cut-off" could no longer be met by this run at all.

**Its limit, stated.** The session log stays barred to me, and a closing account there may have told
him. So this is "not recorded in the item", not "not done". The harm, if any, is small: no child was
red on the board, and the two red repos were red from the date whatever this delta did. It is
recorded because the item's own text made the two steps conditions of the removal, and the record of
a condition met belongs with the condition.

> **Counsel.** One line in `010/190` saying whether the list and the "one release" question reached
> him, and when.

#### The follow-up list, as it stands after act 2

For the principal to decide (rule 3). Nothing is applied. UA1 to UA11 and UA13 are as act 1 lists
them. UA12 needs nothing: it is withdrawn. UA14 is one line owed in `010/190`. The classes I would
give them, for the decision to confirm or change (`REVIEW.md` § *When a finding is fixed before
use*): UA1, UA2, UA4, UA5, UA6 and UA7 were shown happening by a command, so they are issues; UA9
and UA10 were shown by reading the lines concerned; UA3, UA8 and UA14 are risks; UA11 is a
measurement that came back two short. Both MAJORs are issues of the silent kind. If the decision
classes them so, that section owes one re-check of their fixes, scoped to the fixes.

---

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-27)

Folded by headless orchestrator session 8c897f6a, started for this pass by drain session
6c31d9bd-5900-4cce-9a86-bbf09fc0defb, after the reviewer saved act 2. The sibling was written by a
subagent worker of brief-writer session 8a554ca5 on 2026-11-29 UTC and held user-local, outside the
repo and every worktree, from then until this fold; it was never committed. The orchestrator did not
open it until act 1 had landed (`b701cd24`) and the reviewer had reported act 2 saved; it released
the held copy's path to the reviewer only after act 1 landed. Its text follows verbatim, unedited
(its own heading levels kept).

# Deferred — seeded questions and facts for `2026-11-29-1944-ipv4-user-agent-and-grace-removal-cold` (`160/1640`)

Open only after your act-1 findings are committed. Written by a subagent worker (Opus 5.5) of
headless brief-writer session 8a554ca5, 2026-11-29 UTC, at `78bf586e`. These are the brief-writer's
attack angles plus the author's own "what to test hardest" from the item: a floor, never a fence.
Each is a lead to reconcile against, not a finding.

## Facts the brief-writer observed (5)

F1. A scratch file scanned with `leakscan --terms /dev/null` at `78bf586e`, using an address outside
    the documentation ranges (shown here as `<A>`):
    - `gateway is Gateway/<A> today` → **not reported**
    - `Host: Server/<A>` (end of line) → **not reported**
    - `dns=Primary/<A>` → **not reported** (`=` is not in the token's lookbehind set)
    - `addr ("Router/<A>")` → **not reported**
    - `Server/<A>:8080` → reported (`:` is not in the end set)
    - `plain <A> here` → reported
F2. With documentation addresses (RFC 5737) every line was silent, because `_ipv4_is_safe` already
    skips them: a probe that uses them proves nothing about the new skip.
F3. `_ipv4_is_ua_version` searches `_UA_TOKEN_RX` in `line[max(0, start-64):start]` with the `pos`
    argument; whether the `(?<![\w./:-])` lookbehind sees characters before `pos` decides whether a
    token longer than the window, or one cut by it, is judged right.
F4. The item's author asked three things hardest: the ipv4 skip's boundaries (the accepted prose
    cost, pinned by a test: "is that the right cost?"); that the grace removal left post-date
    behaviour exactly as it was the day after the date; that no reader of `binary_grace` is left.
F5. A `coldsweep` for the removed names at `78bf586e` found them only in `CHANGELOG.md`, board
    records and three `assertFalse`/`assertNotIn` lines in `tools/test_leakscan.py`; no reader in
    `instruments/` or `skills/`. Readers in child repos were not searched.

## Seeded questions (10)

Q1. F1: `Host: Server/<A>` and `dns=Primary/<A>` are config and log shapes, not prose. Is the
    accepted cost (claim 3) stated narrower than it is (V1)?
Q2. Would a narrower evidence test hold the 14 removed findings with fewer holes: a known product
    token list (`Chrome`, `Version`, `Safari`, `Firefox`, `Edg`, `OPR`, `HeadlessChrome`), a
    preceding `Mozilla/5.0` on the line, or quads whose last parts are `0.0`?
Q3. F3: probe a line where the token starts more than 64 characters before the quad, and one where
    the window cuts a lowercase-prefixed word so it looks capitalised from inside the window.
Q4. Is `medium` severity plus "the marker route stays open" a defence when the skip prints nothing,
    so nobody knows a marker is needed?
Q5. The 5 PDF `Creator` versions came from G3's document reader: would a skip scoped to the PDF Info
    field have answered `115/460` with no change to text scanning?
Q6. Board: the removed `_run_check` tuple carried an advisory count; `main` now prints
    `board advisory: 0`. Is a constant known-zero line still honest under `GUARDS.md`'s coverage
    rules, or is it a count of nothing?
Q7. On 2026-11-17 (before the cut-off) the old code warned; on 2026-11-18 it blocked. Re-drive a
    fixture at 2026-11-18 and 2026-11-19 on `734930ef^` with the clock patched, and at HEAD with no
    patch: same exit, same findings, same output lines apart from the grace text?
Q8. `index_title` lost its `escape` and `legacy` parameters: does every caller at HEAD (board,
    archivecut, any instrument) still call it in the shape it now takes?
Q9. Did the one-line comment edits in `allowmarker.py`, `attribscan.py`, `blockscan.py`,
    `pdlistscan.py` and `pins.py` leave any comment that now points at a deleted name or a stale
    date (V5)?
Q10. The intent record's child probe (17 boards, 0 red; 29 repos, 2 red on binary rules, 33
     findings, the same before and after) is the readiness claim: does anything in the delta's own
     text overclaim it, and was "the list goes to Mike" step done before the reds?

---

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

The reviewer's running log, kept outside the repo while the pass ran and read by no other session
until act 2 was saved. Appended verbatim by the orchestrator at the fold, with no form-only fixes
needed (the reviewer had already written its paths as placeholders); the file outside the repo is
deleted after this fold.

# Review log — atelier 160/1640 cold pass (reviewer's running log)

Reviewer model: claude-fable-5-2 (Fable 5.2), as reported by the harness. Tier check: Fable, proceed.
Started 2026-12-27T16:08Z. Worktree `<WORKTREE>`; HEAD 0ed32947 at start; tree clean.
Log path did not exist at start (fresh pass). Three other passes' logs sat in the same directory;
none was opened (names seen in a directory listing only).

## 0. Start-up
- `uptime` 2026-12-27T16:08Z: load averages 10.15 12.43 14.21.
- Read whole: the brief (296 lines); `docs/method/REVIEW.md` (1139 lines).
- Session-log step skipped. `docs/sessions/` not opened.
- Exposure met before the brief: the spawn prompt; repo and user instruction files loaded by the
  harness (private context, not carried here); the recent-commit subjects in the harness's git
  status (5 subjects: two name other passes' act-1 commits by item number, none describes this
  delta); the board item's file name (title only).

## 1. Floor: the tree holds the delta (2026-12-27T16:10Z)
- `git -C <WORKTREE> merge-base --is-ancestor 734930ef HEAD; echo $?` -> 0.
- `git -C <WORKTREE> merge-base --is-ancestor af74cf91 HEAD; echo $?` -> 0.
- `python3 <WORKTREE>/tools/coldsweep.py --root <WORKTREE> --commit af74cf91` -> exit 0; 3 files,
  +103/-1; "message body not printed"; 0 board-store files, 0 barred files touched. Read whole (155 lines).
- `python3 <WORKTREE>/tools/coldsweep.py --root <WORKTREE> --commit 734930ef` -> exit 0; 14 files,
  +146/-589; body not printed; 0 board-store files, 0 barred files touched. Read whole (1337 lines).
- `git log --format='%h %ad %s' --date=short af74cf91..HEAD -- tools/leakscan.py tools/board.py`
  -> 27 later commits (subjects only read). Named in the brief: 5c2fc7e6, dd429d19. Others that bear
  by subject: 149966bd (board full-form grace removed), 57e11f91 (a NEW dated board grace, 130/040),
  15a168f6 (line ends), 61521073, 2a07900f.
- Order of commits: 734930ef (2026-11-20T21:06:23+13:00) then af74cf91 (21:06:56+13:00); af74cf91's
  parent is 734930ef (`git rev-list --count 734930ef^..af74cf91` = 2).

## 2. First reading notes (candidates, not yet probed)
- leakscan.py:338 ipv4 rule is `\b(?:\d{1,3}\.){3}\d{1,3}\b`, severity medium, no octet range check.
- leakscan.py:169-199: safe set = RFC 5737 nets, 127., 33 netmasks, 8 public resolvers. RFC 1918 is
  NOT safe ("real topology and still flag", lines 192-193). So probes use 10.x addresses; the verdict
  quotes RFC 5737 forms.
- leakscan.py:649-660 the skip; :821 the validator. scan loop :1073-1079: a validator's "no" is a bare
  `continue` — nothing counted (contrast the allow-marker, `tally.note_marker`, and the header's
  "finds first and subtracts second", lines 120-122).
- Candidate C1: natural address shapes inside the skip (hostname/addr, SPN, label/addr, key=Token/addr,
  capitalised dir + extensionless name in a PATH).
- Candidate C2: the skip is uncounted (silent).
- Candidate C3: comment "the marker route stays open for that one" — an allow-marker removes a finding;
  it cannot restore a skipped one.
- Candidate C4: "The cost is accepted" names no acceptor.
- Candidate C5: `(Edg/120.0.2210.91)` in the skip test may never match the ipv4 regex at all (2210 is
  four digits) -> vacuous subtest.
- Candidate C6: `_grace_remedy` kept after `render_grace` went — check for a remaining caller.
- Candidate C7: `ItemParagraph` test class carved out of `LegacyGrace` — check it needs no setUp.
- Candidate C8: `--json` shape change (key removed) and summary field removed — find readers.

## 3. Re-run ledger (all at HEAD 0ed32947, single process, `nice -n 10`, one at a time)
Method note: the first line was run as `( cd <WORKTREE>/tools && nice -n 10 python3 -m unittest
test_leakscan )`, a subshell `cd`, against the spawn prompt's "never cd". Disclosed; the result is the
same run the brief describes. Every later line used `env -C <WORKTREE>/tools nice -n 10 python3 -m
unittest <module>` (no shell `cd`).
- test_leakscan: 16:11:45Z-16:12:38Z, exit 0, "Ran 508 tests in 52.460s", OK. (Brief: 481 at 78bf586e.)
- test_board: 16:12:54Z, exit 0, "Ran 124 tests in 15.593s", OK. (Brief: 113.)
- test_report: 16:13:10Z, exit 0, "Ran 114 tests in 14.360s", OK. (Brief: 112.)
- `nice -n 10 python3 <WORKTREE>/tools/leakscan.py --selftest`: exit 0, last line "selftest OK".
- test_floor: 16:13:32Z-16:19:55Z, exit 0, "Ran 302 tests in 382.924s", OK. (Brief: 294.) Load at start
  7.61 9.64 12.38.
Counts differ from the brief's because HEAD has moved from 78bf586e; every line green.

## 4. ipv4 skip probes (lens 2, claims 1-3, A1, A2) — 2026-12-27T16:20Z-16:22Z
Scratch trees by `git -C <WORKTREE> archive <rev> tools | tar -x` into the scratchpad (no write to the
repo's git dir): A = 734930ef^ (637a7dcb), B = 734930ef (= af74cf91^), C = af74cf91. One Python process
per tree. Probe addresses are RFC 1918 10.x (not in the safe set), so a silence is the skip's.
"before" = B, "after" = C, HEAD = <WORKTREE>/tools. Script: scratch `probe1.py` (rule membership via
`scan_text(path, line, [])`), `probe2.py` (ipv4 finding counts; `scan_path_name`).

Claim 1 (UA shape skipped) — after and HEAD silent, before REPORT, for: `Chrome/120.0.0.0`,
`Version/17.4.1.2`, `HeadlessChrome/120.0.0.0;`, the backticked form, `OPR/105.0.0.0, Chrome/120.0.0.0`, <!-- leakscan:allow:ipv4: a made-up browser version, quoted from a test -->
the full Mozilla line. CONFIRMED.
  - `(Edg/120.0.2210.91)`: silent BEFORE as well as after. The ipv4 regex takes 1-3 digits per part and
    `2210` has four, so nothing matches. That subTest of `test_the_user_agent_shape_is_skipped` passes with
    the skip deleted. (C5 reproduced.)
Claim 2 (still report) — REPORT in all three trees for: URL forms, `ip=<a>`, `gateway <a>`, bare,
`src/<a>`, `a/Chrome/<a>`, `Server/<a>.txt`, `Server/<a>/path`, `Chrome/<five-part number>`, `Server/<a>:8080`,
`host.Chrome/<a>`, `my_Chrome/<a>`, `x-Chrome/<a>`, `/<a>`. CONFIRMED as listed.
  - But `target=Server/<a>` is silent after (the `=` before the token is not in the lookbehind set): the
    "key=value still reports" wording holds only for a value that IS the address.
Claim 3 (accepted cost) — `Server/<a> down`: REPORT before, silent after. CONFIRMED as described.
A1 (no ordinary way a real address fits the shape) — DAMAGED. Each REPORT before, silent after and HEAD:
  - `Call From MASTER01/<a> to worker:8020 failed` (Java `InetAddress.toString()` is `hostname/literal`)
  - `java.net.ConnectException: Connection refused: Dbhost/<a>`
  - `setspn -S HTTP/<a> svc_web` (a Kerberos service principal name)
  - `TERMSRV/<a>` (a Windows saved-credential target)
  - `- DIRECT/<a> text/html` (a Squid access-log hierarchy field)
  - `Dial(SIP/<a>)` (an Asterisk dial string)
  - `| NAS/<a> | storage |`, `Router/<a>`, `Printer/<a>, Scanner/<a>` (label/address in notes; 2 of 2 skipped)
  - `target=Server/<a>`, `host: Gateway/<a>`, `addr = "Node/<a>"`, `C:\Backups/<a>`, `user@Server/<a>`,
    `(Host/<a>)`, `IP/<a>`, `X/<a>`, `A1/<a>`, `Chrome/<a>` (a product token with a real address)
  - `Peer/<a> Peer/<a> Peer/<a>`: 3 findings before, 0 after.
  - PATH names (`scan_path_name`): `Hosts/<a>` 1 -> 0; `Hosts/<a> notes` 1 -> 0; `Hosts/<a>,old` 1 -> 0.
    (`Logs/<a>.txt`, `docs/Hosts/<a>`, `Backups/<a>/etc.conf`, `inventory/Hosts/<a>` still 1.)
End-set edges (too-tight side; all REPORT after, so loud), `<v>` standing for the four-part version of
the test line: `Chrome/<v>.` (sentence end), `<td>Chrome/<v></td>`, `<v>}`, `<v>|`, `<v>>`, `<v>:`, NBSP
after, a typographic quote after. `Chrome/<v>\r` and `\x0b` are silent because `splitlines()` ends the
line there. (The literal forms are not written here: this log is folded into a public file, and the
scanner would report them, which is the too-tight side at work.)
Non-ASCII: `éChrome/<a>`, `École/<a>`, `Café/<a>`, fullwidth-C `Ｃhrome/<a>` all REPORT (the token class is
ASCII; `\w` in the lookbehind is Unicode). No hole found there.
A2 (fires only where a token precedes the quad, however long) — CONFIRMED for length. Token of 1, 62, 63
characters: skipped. 64, 65, 200: REPORT (the 64-character look-back cannot hold token + slash), so an
over-long token fails safe. `x-A…/<a>` REPORTS at every length. A capital inside a longer lowercase run
(`q*100 + A + b*k`) REPORTS for k = 59..99: the lookbehind reads the real character before the search
window (`re` lookbehind is not cut by `pos`; checked directly: `rx.search('x-Abc/<a>', 2, 6)` ->
None, control with a space -> match). `aB/<a>`, `1Server/<a>` REPORT. `S/<a>` at column 0 and after a
tab: skipped (a one-letter token counts).
Command-line reproduction (scratch dir `fx1`, not a git repo, `--terms` an empty scratch file): four
content lines (hostname/addr, SPN, table cell, key=Token/addr) and one file named `Hosts/<a>`:
  - tree B: `python3 B/tools/leakscan.py --root fx1 --terms empty` -> exit 1, 5 ipv4 lines.
  - tree C: same command -> exit 0, "✓ leakscan clean (structural only)", 0 ipv4 lines, every
    `suppressed:` count 0.
  - HEAD: exit 0, "✓ leakscan clean", `suppressed: 0 by allow-marker …`, nothing names the 5 skipped.
So C1 and C2 are reproduced (an issue in REVIEW.md's sense: shown happening by command).

## 5. Sweeps (lens 3; V3, V4, V5) — 2026-12-27T16:26Z-16:33Z
- The brief's `coldsweep` line, verbatim with its five `--also-exclude` paths and its pattern -> exit 0,
  192 hits over 950 files, 1199 excluded as barred. No `--include-barred` used anywhere in this pass.
- A second `coldsweep` with the same exclusions and pattern
  `user-agent|user agent|User-Agent|_UA_|Chrome/|browser version|render_grace|_grace_remedy|_index_entry_v1|
  _item_state_v1|_legacy_accepted|_today_utc|binary_grace_warnings|G3 finding\(s\) warned|PREVIOUS projection|
  first-line form|previous index form|TEST-NET|safe set` -> exit 0, 45 hits.
- Exposure through the sweeps, disclosed: one-line excerpts of four board items that are not on the
  barred list (115/090, 115/390, 115/490, 320/860, and the 110 section README), and the title line of
  160/1640 in `docs/ROADMAP.md`. One reads as an author-side account of where the shape came from:
  115/390 lines 48-49, "The 5 ipv4 hits are a browser user-agent version (`Chrome/x.0.0.0`) in a PDF
  `Creator`". Met after C1-C5 were formed and probed; it bears on lens 1 (a narrower path) and is cited
  there as such.
- `binary_grace|BINARY_GRACE|in_binary_grace|LEGACY_INDEX` at HEAD: CHANGELOG.md:2224-2225 (the removal
  entry), test_leakscan.py:4008-4009 and :4038 (assert the names are gone), and one board item's history
  line (320/860:9). No reader in `tools/`, `instruments/`, `skills/`, `docs/build/templates/`. (A4: see §7.)
- Surfaces that state the ipv4 skip at HEAD: `tools/leakscan.py:631-660` (comment and code),
  `CHANGELOG.md:2229-2236`, `tools/test_leakscan.py` (the class). `tools/README.md`: no hit for
  user-agent, `Chrome/`, or the safe set. `docs/method/SECRETS.md`: none. `--selftest`: none (see §6).

## 6. Mutation run (lens 3) — 2026-12-27T16:23Z-16:50Z
Scratch copy M0 = `git archive HEAD tools`. Baseline `env -C M0/tools nice -n 10 python3 -m unittest
test_leakscan` -> exit 0, "Ran 506 tests", OK (skipped=1) (two fewer than in the worktree: the copy has
no repo around it). Each mutant: one text replacement in M0/tools/leakscan.py (asserted to occur once),
the whole `test_leakscan` module, then `leakscan.py --selftest`; the file restored and `cmp`-checked
after the last. Script: scratch `mutate.py`. One mutant at a time. Load peaked 44 at 16:34Z.

| mutant | change | unittest | reds |
|---|---|---|---|
| L1 | token `[A-Za-z]…` (any case) | RED | lowercase_path_component |
| L2 | no lookbehind | RED | token_must_start_the_word |
| L3 | lookbehind without `-` | RED | token_must_start_the_word |
| L4 | lookbehind without `:` | **green** | none |
| L5 | lookbehind without `.` | RED | token_must_start_the_word |
| L6 | lookbehind without `/` | RED | token_must_start_the_word |
| L7 | lookbehind without `\w` | RED | token_must_start_the_word |
| L8 | token class adds `.` | **green** | none |
| L9 | token class adds `-` | **green** | none |
| L10 | token class adds `_` | **green** | none |
| L11 | token may start with a digit | **green** | none |
| E1 | end set adds `.` | RED | quad_must_end_the_token; path_name…ext |
| E2 | end set adds `/` | RED | quad_must_end_the_token |
| E3 | end set adds `:` | RED | quad_must_end_the_token |
| E4 | end set adds `-` | **green** | none |
| E5 | end set adds `|` and `>` | **green** | none |
| E6 | end check deleted | RED | quad_must_end_the_token; path_name…ext |
| T1 | token at least 2 chars | green | none (tightening) |
| T2 | look-back 16 | green | none (tightening) |
| T3 | look-back 8 | RED | user_agent_shape_is_skipped |
| T4 | skip switched off | RED | 7 fail lines: 6 of the 7 subTests of user_agent_shape_is_skipped, and accepted_cost |
| T5 | end set without `;` `,` | RED | user_agent_shape_is_skipped |
| T6 | end set without quotes/backtick | RED | user_agent_shape_is_skipped |
| T7 | end set without `)` `]` | **green** | none (tightening; the only bracket case is the vacuous Edg line) |
| W1 | look-back unbounded | green | none (cost only) |

`--selftest` exit 0 on every mutant, T4 included: the selftest holds no case for the skip either way.
Seven LOOSENING mutants survive (L4, L8, L9, L10, L11, E4, E5): each widens what the gate stops
reporting and the suite stays green. T4 confirms C5: 6 fail lines, not 7, in the skip test.

## 7. The removal's test edit shadows a test class (found while building fixtures) — 16:50Z-16:56Z
- `734930ef` renames `class BinaryGrace(_TreeCase)` to `class BinaryGate(_TreeCase)` (diff hunk at
  test_leakscan.py -3673/+3671). A `class BinaryGate(_TreeCase)` already existed (tree A line 2309: "The
  ruling's core: an unread binary BLOCKS until a reasoned, hash-bound entry accepts these exact bytes").
- AST check (scratch one-off, `collections.Counter` over top-level `ClassDef` names):
  tree A: no duplicate. tree B: `BinaryGate` x2 (line 2310, 11 tests; line 3674, 6 tests). tree C: same.
  HEAD: `BinaryGate` x2 (line 2499-2604, 12 tests; line 3983-4046, 6 tests). No other duplicate top-level
  class name in any `tools/test_*.py` at HEAD, nor in A or B.
- The second definition rebinds the module name, so `unittest` collects only it:
  `env -C <WORKTREE>/tools python3 -m unittest -v test_leakscan.BinaryGate` -> "Ran 6 tests" (the six of
  the later class). Tree A: `test_leakscan.BinaryGate` -> "Ran 11 tests", `test_leakscan.BinaryGrace` ->
  "Ran 8 tests". Tree B: `test_leakscan.BinaryGate` -> "Ran 6 tests".
- So from 734930ef on, 11 tests of the gate's core have not run; a 12th
  (`test_the_listing_names_a_glob_ignored_tracked_binary`) was added to the dead class by 89954b34
  (2026-12-21, `git log -S`), so it has never run in the suite.
- Do they still pass? Scratch copy `test_leakscan_shadow.py` = HEAD's test file with the FIRST class
  renamed `BinaryGateCore`: `python3 -m unittest -v test_leakscan_shadow.BinaryGateCore` -> "Ran 12
  tests", OK. No regression hidden today.
- Is anything else covering them? Two mutants of M0/tools/leakscan.py (scratch `shadowmut.py`):
  - SH1 `--disable` accepts the binary rule names: `test_leakscan` (506 collected) green; shadow class
    reds `test_disable_cannot_switch_the_gate_off`; `test_floor.G3GraceCannotBeExtendedTest` reds
    (`test_disabling_a_g3_rule_breaks_the_scan_rather_than_passing`). Second cover exists.
  - SH2 a `.leakscanignore` glob skips a tracked binary (the `if ignored:` branch of `scan_paths` made
    unconditional): `test_leakscan` (506) GREEN; shadow class reds
    `test_an_ignore_glob_does_not_skip_the_gate_for_a_binary` and
    `test_an_ignore_glob_still_exempts_text_and_is_counted`; `test_floor.G3GraceCannotBeExtendedTest`
    green; `test_report` (114) green. `test_floor` whole against SH2: see below.
- Criterion: brief lens 3 ("tests that stay green on a broken …"), REVIEW.md scope ("a wrong test
  verifies nothing"), and the silent kind ("a check that reads green while not checking"). Reproduced by
  command, so an issue.
  - SH2 against `test_floor` whole (scratch copy, 16:55Z-17:05Z; it ran past the 10-minute foreground
    limit and the harness moved it to the background, where it finished; nothing else heavy ran
    meanwhile): exit 1, "Ran 302 tests", failures=45 errors=1, in four tests only —
    `DeclarationRegistryTest.test_every_citation_and_incident_resolves` (42 subTests),
    `InvocationTest.test_atelier_s_own_config_parses_in_the_one_spelling`,
    `PathscanPromotionTest.test_the_registry_reproduces_the_step_it_retired`,
    `SoftenableListsPinnedToRegistry.test_contributing_template_no_advisory_list`. All four read the
    repo around `tools/` (docs, config, templates), which the scratch copy lacks; none concerns the
    binary gate. LIMIT: I did not run an unmutated `test_floor` baseline in the scratch copy to prove
    those four fail there without the mutant; the failure text (citations that do not resolve) is the
    ground. Exposure: that output printed the FILE NAMES of several prior verdicts in `docs/reviews/`
    as citation strings. Names only; no content read.
  - C6 (`_grace_remedy` kept): tree B leakscan.py:3639 still calls it (document warnings). Not a
    finding. C7 (`ItemParagraph`): one self-contained test, no setUp needed (test_board.py:594-602).
    Not a finding.

## 8. A3 — behaviour on and after 2026-11-18, before (A) vs after (B) the removal — 17:06Z-17:09Z
leakscan (scratch `grace_ls.py`, one process per tree, `_utc_today` patched; fixtures: clean, unlisted
binary, all four gate rules, listed-ok, email in text, email in PNG text metadata, binary + address;
planes: whole tree and `--staged` in a scratch git repo; modes: human and `--json`; days 2026-11-17,
-18, -19, -20):
- 84 post-date rows (7 fixtures x 2 planes x 3 days x 2 modes): exit code identical in all 84.
- `--json` (42 rows): `findings` and `clean` identical; the only key gone is `binary_grace`; every other
  key byte-equal. In A on those days `binary_grace` was `{until, active: false, warnings: []}`.
- human (42 rows): exactly 2 differing lines each, both the `suppressed:` line (the "0 G3 finding(s)
  warned, not blocking, before 2026-11-18" field gone). stderr identical in every row.
- 2026-11-17 (outside the claim): unlisted and all-four exit 0 in A, 1 in B, as expected.
board (scratch `grace_board_fx.py` builds fixtures with tree A's own renderers; `grace_board.py` runs
`board.main(["--check","--root",fx])`, `_today_utc` patched in A; fixtures: new-form index, old-form
index, junk index, old-form + a no-state item, new-form + a no-state item, missing index, each also as
a git repo for `--staged`, and a tree with no board; days as above plus 2027-06-01):
- 76 post-date rows: exit code, stdout and stderr byte-identical in all 76.
- old-form index on 2026-11-18: rc 1 "✗ board: docs/ROADMAP.md is stale …" in both trees, both planes.
- `board advisory: 0 finding(s) — reported, not blocking.` prints on every row in both trees.
- 2026-11-17: old-form passes with the notice in A and is stale in B, as expected.
A3 CONFIRMED on these fixtures. Claims 5 and 7 confirmed at the landing commit; claim 8 confirmed by
reading (`index_title` calls `_EDGE_LEAD_RE`/`_EDGE_TRAIL_RE`, board.py diff hunk -333/+329).

## 9. The board's "always 0" at HEAD — 17:09Z
- board.py:1068-1074 (docstring), tools/README.md:153-154, test_board.py:606-609 all say every board
  finding blocks, so the count is always 0. `main` prints `advisory_count_line(0)` (board.py:1561).
- HEAD also holds a later dated grace (57e11f91, 2026-12-14; board.py:186-208, :1158-1162): an index
  built under the older glyph reading passes `--check` with a ⚠ notice until 2027-01-31.
- Probe (scratch fixture `gfx`, HEAD tools, `_utc_today` patched to 2026-12-27): rc 0, a "⚠ board: …
  older glyph reading …" line, then "board advisory: 0 finding(s) — reported, not blocking."
- `python3 <WORKTREE>/tools/floor.py --plane ci --root gfx` (real clock): the summary row is
  "✅ board       enforced", not 🟡.
- So at HEAD a board notice that does not block is counted as zero, and the three texts are false.
  The cause is split: 734930ef hard-wired the zero and deleted the `(rc, advisories)` return; 57e11f91
  added a notice without restoring it. Recorded as bearing on this delta at HEAD (lens 3: surfaces
  agree at HEAD; V5).

## 10. Lens 4, code altitude — regex cost (CWE-1333; OWASP ASVS V5 input validation) — 17:18Z
`_UA_TOKEN_RX` = `(?<![\w./:-])[A-Z][A-Za-z0-9]*/$`, searched over at most 64 characters ending at the
quad (`search(line, max(0, start-64), start)`). One greedy class, one fixed-width lookbehind, anchored
`$` at `endpos`: no nested quantifier. Worst case per match is bounded by the window (at most 64 start
positions x at most 64 steps).
Timed at HEAD (`nice -n 10`, in process; validator time over all ipv4 matches of ONE line):
- `Ab/<a> ` x 100,000 (1.2 MB line): 470 ms, 4.7 us/match.
- 63-character tokens x 20,000: 32 ms. 64 capitals after `-` x 20,000: 83 ms. A word character then 200
  capitals then `/` x 10,000 (every window position a failing start): 34 ms, 3.4 us/match.
- `A/` x 32 then quad, x 20,000: 75 ms. A 2.25 MB line of bare quads: 89 ms.
- Whole `scan_text` on the 2.1 MB worst shape: 0.69 s with the skip, 0.84 s with it switched off.
Linear in matches; no super-linear growth. NOT a finding. The 4 MiB line-window path
(`LINE_WINDOW_BYTES`, leakscan.py:3333-3336, 64 KiB overlap) was read, not probed: a match in the overlap
is seen whole on the left by the earlier window and whole on the right by the later one, and both being
cut at once would need the quad's end and its token's start to be 64 KiB apart, which the 64-character
look-back rules out. Reasoned, not run (a >4 MiB single line fixture was not built).
`/security-review`: NOT RUN, discharged with grounds. It reads the session's pending diff; this delta is
landed, my worktree may hold no change but the brief, and applying the diff as a pending change would
be a write the pass does not permit. The code-altitude read was done by hand (this section and §4).

## 11. Doctrine read for the acceptance test (files and lines)
- `docs/method/SECRETS.md:223-262` § *The boundary's posture*: "Over-flagging is the fail-safe direction
  … where a tuning call is genuinely uncertain, the scan flags" (:230-233); "**Narrowing coverage is the
  principal's decision** … recorded where they will meet it — the roadmap or an ADR. Settling it at tool
  altitude, as a comment beside the pattern that does the narrowing, is how a gap becomes invisible …
  never let the code comment be the record" (:251-257); "a published address never does [re-mint]" (:248).
- `docs/method/GUARDS.md:19-27`: the principal, 2026-08-05, on "narrowing a scanner": (a) as narrow as
  possible "so … other things don't get excluded by mistake", (b) "things fail noisy … *then* the
  exceptions are applied", (c) "who allowed it, why, and when". :590-599 § *Fail noisy, then subtract*:
  "A guard that suppresses silently produces the same output for 'nothing matched' and 'forty things
  matched and all were exempted'".
- `docs/build/REPO-STANDARD.md:221-224`: estate detail (hostnames, topology) "a public repo holds none".
- `docs/method/EVIDENCE.md:256-290` §14 (an instrument states what it dropped) and :294-302 §15 (mutation
  proves wiring, never correctness).
- `tools/README.md:21-36` § *What these scans cannot see*: the standing residual, "an instrument states
  what it dropped". The leakscan bullet (:31-34) lists paraphrase, unlisted terms and non-NZ shapes; it
  does not list an address after a capitalised token and a slash.
- `tools/leakscan.py:300-302`: "fail-safe favours over-flagging: a false positive costs a
  `leakscan:allow`, a false negative costs a leak". :120-122 "The scan finds first and subtracts second".
- `docs/PERSONAL-DATA.md:20-23` read: documentation-range IPs are not personal data.

## 12. Cross-references the removal rewrote — 17:21Z
- 734930ef changed "leakscan's `BINARY_GRACE_UNTIL`" to "leakscan's `TYPE_LEVEL_UNTIL`" in six comments
  (allowmarker.py, attribscan.py, blockscan.py, pdlistscan.py, pins.py x2), each citing it as the shape
  "one dated constant compared with the UTC clock".
- At HEAD: `grep -n TYPE_LEVEL_UNTIL tools/*.py` -> attribscan.py:60, blockscan.py:282, pdlistscan.py:44,
  pins.py:119 and :238 still cite it. leakscan.py:1336-1346: `TYPE_LEVEL_UNTIL = datetime.date(2026, 11,
  20)`, "The warning path is removed (`115/490`); the constant stays because the refusal below names the
  date." It is no longer compared with the clock (`grep -n '_utc_today\|TYPE_LEVEL_UNTIL'`: uses at
  :3196 and :3635 are message text). The clock-compared constant at HEAD is `SHORT_DIGEST_UNTIL`
  (:1358, :1370-1371).
- So five cross-references reach a constant that no longer has the shape they cite it for (V5: the rule
  reached, not the file found). The replacement example was itself marked for deletion at the time
  (tree B leakscan.py: "Delete the warning path once it passes") and went four days later (dd429d19).

## 13. Readers of the removed output (claim 6, A4) — 17:35Z-17:50Z
- In tree A (before): `grep -n 'binary_grace\|G3 finding(s) warned' A/tools/{README.md,floor.py,report.py,
  floorfleet.py}` -> no hit. In-tree at HEAD: §5. A4 CONFIRMED for what atelier ships.
- Estate, read-only, counts only (30 sibling repos found through `tools/estate.py`; see §14):
  `git grep -I -c -E` for the removed names
  (`binary_grace|BINARY_GRACE_UNTIL|in_binary_grace|G3 finding\(s\) warned|LEGACY_INDEX_ACCEPTED_UNTIL|
  _index_entry_v1`) at each HEAD: 12 lines in 3 repos (10 in markdown records, 1 in a shell script, 1 in
  a Python test); as of each repo's last commit before the landing (2026-11-20T08:07Z): 11 lines in 3.
- The two code lines, read with paths masked: (1) a shell script that extracts the summary's count with
  `sed -n 's/…\([0-9][0-9]*\) G3 finding(s) warned.*/\1/p'` and tests `"${g3_warned:-0}" != 0`; its own
  comment says the tally count is read "so neither one's wording drifting can read as 'nothing was
  warned'". (2) a test whose stand-in prints the old summary line with that field. Both were there as
  of the landing.
- So one sibling reads the removed summary field, and with the field gone its `:-0` default turns
  "absent" into "zero". From the date on the true count is zero, so the answer is not wrong today; the
  reader is still left parsing a field that no longer exists. No reader of the `--json` key found.

## 14. The estate probe (claim 4, A5) — read-only, counts and classes only
Repos: 30 siblings found through `tools/estate.py` (`estate.parent` of the worktree, and the group
folders `estate.is_group_folder` accepts under it; every entry with a `.git`; atelier itself left out). Scripts in the scratchpad; nothing printed but counts, masked
shapes and a fixed list of browser token names. `--terms` an empty scratch file throughout.

### 14a. HEAD tools, working copies, whole tree, skip ON against OFF (17:10Z-17:26Z)
`estate_one.py`: one process per repo, `ls.scan_paths([repo], repo, [], frozenset(), Tally())` twice,
`_ipv4_is_ua_version` wrapped to record every match it skips that is not already safe, then replaced
by `lambda m: False`; ipv4 findings diffed by (path, line, where, excerpt).
- 30 of 30 scanned without error. Findings removed by the skip: 5, in 2 repos. Added: 0.
- All 5: `where` = PDF metadata, `.pdf` files; token `HeadlessChrome`; quad of the form N.0.0.0; first
  part >= 100; other user-agent tokens on the same line.
- Recorded skips: 12, not 5. The other 7 are in one repo and made no difference to its finding list.
### 14b. Why 7 skips made no difference: the finding cap (17:31Z-17:54Z)
- Same repo, tracked files only (`estate_one_tracked.py`, paths from `git ls-files`): same result,
  removed 0, skips 7.
- `estate_trace.py` (the recorder also reads the caller's frame): all 7 sit in ONE tracked `.json`
  file, in ordinary text lines (`scan_lines < _scan_file < scan_paths`, `honour_markers` True, no marker
  on the line). Rescanning that one file: 858 ipv4 findings with the skip, 865 without; 7 removed, all
  blocking.
- So the whole-repo diff was blind there: that repo's findings pass `MAX_MATERIALIZED_FINDINGS` (50,000),
  findings past the cap are counted and not built, and both runs built the same first 50,000. METHOD
  CORRECTION: the recorded-skip count is the true measure; the finding diff under-counts in any repo
  over the cap (1 of 30).
- What the 7 are (`estate_json.py`, letters and digits masked): one string value, 7 times, of the shape
  `"aaaa": "aaaaaaaa/aaaaaa-aaaaaa/_aaaaaaa/Aaaaaaa Aaaaaaa/<quad> Aaaaaaaa Aaaaaaaaaaa Aaaa.aaaa"`; one
  distinct quad, every part 9 or less. A file PATH inside a JSON listing: a directory whose name is two
  capitalised words, holding a file whose name opens with a four-part number. By my judgement a
  version in a file name, not an address (single-digit parts, the same in all 7, in a document's
  name). It is also not a browser version and not a user-agent string.
- HEAD totals, corrected: 12 matches skipped in 3 repos; 5 browser versions in PDF metadata, 7 a
  path-shaped version; 0 judged an address.
### 14c. The form 14b surfaced, probed on constructed strings (17:58Z)
`probe3.py`, before / after / HEAD, ipv4 finding counts:
- text `backups/Home Server/<a> config.txt`: 1 / 0 / 0. text `see docs/Old Hosts/<a> for the dump`: 1/0/0.
  text `a/b/My Chrome/<a>`: 1/0/0 (control `a/b/Chrome/<a>`: 1/1/1).
- PATH names: `docs/Old Hosts/<a>` 1/0/0; `docs/Old Hosts/<a> notes.txt` 1/0/0;
  `Network/<a> router config.txt` 1/0/0; `inventory/Home Lab/<a> switch.md` 1/0/0;
  `Logs/<a> backup.txt` 1/0/0. Controls that still report: `logs/<a> backup.txt`, `docs/Hosts/<a> notes.txt`.
- So "the token starts the word" does not keep a path out: a space inside a directory's name, or a
  capitalised top-level directory, puts `<address> <words>.<ext>` file names inside the skip. The
  delta's path test pins only `Logs/<a>.txt`.
### 14d. Other estate checks
- Readers of the removed output: §13.
- "Every probed child passed the check first" (CHANGELOG.md:2223): each sibling's `docs/roadmap` and
  `docs/ROADMAP.md` as of its last commit before 2026-11-20T08:07Z, extracted to scratch, checked with
  tree A's and tree B's `board.py --check`: 29 repos had a commit by then, 20 of them a split board;
  20 of 20 exit 0 "index current" under both trees. REPRODUCES. The entry does not say how many were
  probed.
- Duplicate names in test modules at HEAD (AST count, 68 `tools/test_*.py`, 746 classes): 1, the
  `BinaryGate` pair.

### 14e. The prescribed method: trees as of the landing, tools before against after (17:57Z-18:07Z)
`estate_then.py`. For each sibling: `git rev-list -1 --before=2026-11-20T08:07:00Z HEAD`; `git archive`
of that commit into the scratchpad; `python3 B/tools/leakscan.py --root <tree> --terms <empty> --json`
and the same with tree C (B = af74cf91^, C = af74cf91); ipv4 entries of `findings`, `advisory.findings`
and the warning blocks diffed by (path, line, where, excerpt); the all-rule totals compared as a guard
against the cap; then tree C in process with the recorder, to class the skipped matches. Each extracted
tree deleted after its repo. Started in the background (it runs past the foreground limit); nothing
else heavy ran with it.
- 29 of 30 measured (1 had no commit by then). Removed: 12, in 3 repos. Added: 0. All-rule totals,
  before minus after, summed: 12. No repo over the cap as of then.
- Exit codes: 22 repos 0 before and 0 after; 7 repos 1 before and 1 after. None changed.
- Removed by place: 5 in PDF metadata (`.pdf`), 7 in text lines of one `.json` file.
- Classes (tree C recorder, 12 skipped matches): 5 x token `HeadlessChrome`, user-agent context on the
  line, quad N.0.0.0, first part >= 100. 7 x a token that is no browser token (shape `Aaaaaaa`, 7
  letters), no user-agent context, quad not N.0.0.0, first part under 100, not RFC 1918.
- atelier's own tree at `734930ef`, same method: ipv4 0 before, 0 after.
- RESULT against claim 4: 12 gone, not 14; 0 added; 0 judged an address; 7 of the 12 are not browser
  versions. The delta records no method to trace the other 2 from.
- Judgement on the 7, and its limit: read masked, never in clear. A four-part number, every part 9 or
  less, the same all seven times, opening a file's name inside a path. A version by shape.

## 15. Drafting notes (18:00Z)
- The floor's leak scanner, run over a scratch copy of this log and of the verdict draft, reported 5
  ipv4 hits: four in this log (a five-part number after a token; a browser version before a full stop,
  before `</td>`, before `\r`) and one in the draft (a browser version before a full stop). Those are
  the too-tight side of the skip, and loud. Both texts were reworded; the scanner is then clean on
  both. `datescan` and `secretscan` clean on both.

## 16. Findings as they stand at the end of act 1, with the criterion that decides each
| id | severity | reproduced or risk | evidence | criterion |
|---|---|---|---|---|
| UA1 | MAJOR | reproduced | §4, §14b, §14c | SECRETS.md:230-233; GUARDS.md:19-23 (a); leakscan.py:160-161; the brief's named worst failure |
| UA2 | MODERATE | reproduced | §4 (the command-line run) | GUARDS.md:590-599 and :24-26 (b); EVIDENCE §14; leakscan.py:120-122 |
| UA3 | MODERATE | risk (act 2 checks the intent record) | leakscan.py:646-648, :220; CHANGELOG.md:2233-2234 | SECRETS.md:252-258; GUARDS.md:26-27 (c); V1 |
| UA4 | MAJOR | reproduced | §7 | REVIEW.md scope (tests on the same footing); the silent kind |
| UA5 | MODERATE | reproduced (mutation) | §6 | the both-directions standard REVIEW.md cites from test_leakscan; EVIDENCE §15 |
| UA6 | minor | reproduced | §4, §6 (T4, T7) | V1 |
| UA7 | MODERATE | reproduced | §9 | lens 3 (surfaces agree at HEAD); V5 |
| UA8 | minor | risk | §11 (README:21-36) | V3; EVIDENCE §14 |
| UA9 | minor | reproduced by reading | §13 | the brief's named failure for the removal; claim 6 |
| UA10 | minor | reproduced by reading | §12 | V5 (the rule reached) |
| UA11 | minor | re-derived: 12, not 14 | §14a, §14b, §14e | V2; V1; A5 |
| UA12 | note | read | commit times (§1, and `git log --diff-filter=A` on the item file) | REVIEW.md rule 4, landing = queuing |
| UA13 | note | reproduces, 20 of 20 | §14d | V1 (no count in the entry) |
Points checked and not raised: regex cost (§10); look-back window edge (§4); non-ASCII (§4); the
too-tight side (§4); CR after the quad (§4); the 4 MiB line window (reasoned, §10); `_grace_remedy` and
`ItemParagraph` (§7); the removed tests of removed code (read in the diff); README/SECRETS/docstring
agreement on the dates (§5); no in-tree reader of the removed output (§5, §13).
Overall: Not ready to use (2 MAJOR, 4 MODERATE, 5 minor, 2 notes). The removal's behaviour claim holds
(A3); the skip as shaped, and the suite's shadowed class, are what the word rests on.

## 17. Act 1 written — 2026-12-27T18:13Z
- Act 1 appended to the brief below a `---` divider; the Status line updated. `git -C <WORKTREE> status
  --short`: only the brief is modified (747 insertions, 1 deletion). No commit, no stage.
- Checks on the edited brief (all exit 0): `leakscan` (with an empty term file, then with the machine's
  own list: "clean (structural + local)"), `secretscan`, `datescan`, `linkscan`, `pathscan`,
  `reviewscan`, `harvestscan`, `conflictscan`; `python3 -m unittest test_personal_data` -> Ran 11, OK.
- The same scanners over a scratch copy of this log: clean.
- Width: no prose line of act 1 over 100 columns outside tables and the quoted spawn prompt (quoted
  verbatim, so its lines are as long as they were sent).
- Scratch: the two files listing sibling repo paths and their commits were deleted now; the rest of the
  scratchpad (trees A, B, C, the mutation copy, probe scripts, count-only results) is kept for act 2
  and deleted when the pass ends.
- Sibling opened: NO. Intent records, commit bodies, prior verdicts, session files: none opened.
- The scratchpad the harness gave me is shared with the orchestrator's session. Four files in it are not
  mine (`commit1.log`, `pull1.log`, `push1.log`, `rebuild.log`, seen in a directory listing at the end
  of act 1). I did not open them and will not delete them.

## 18. Act 2 opens — 2026-12-27T18:15Z
- Release message received from the orchestrator (quoted in the reconcile's provenance, path replaced).
- Before opening anything: `git -C <WORKTREE> log -1` -> `b701cd24 reviews: act 1 of the 160/1640 cold pass
  (findings before the reconcile)`; `git show --stat b701cd24` -> the brief only, 747 insertions, 1
  deletion, the same counts as my uncommitted write; `git status --short` empty. So act 1 is committed
  as I saved it. The held sibling is opened only now, for the first time.

## 19. Act 2 reading (2026-12-27T18:15Z-18:19Z)
Opened, in this order, each for the first time:
1. The held sibling at `<HELD_COPY>`, whole (5 facts, 10 questions, as the brief counted).
2. The item `160/1640`, whole (it carries the author's "what to test hardest" and the claim lines).
3. The intent record `115/460`, whole.
4. The intent record `010/190`, whole.
5. The message bodies of `734930ef`, `af74cf91` and `cbf0d67a` (`git log -1 --format=%B`, the trailer's
   address masked on the way out).
6. `010/170`, whole; `020/150` lines 26-97 (the principal's answers and the corrections to them).
Not opened: `docs/sessions/` (still barred); any prior verdict in `docs/reviews/` (none is pointed at by
the brief, and none was needed). One `coldsweep` with its default exclusions, pattern
`PP11|one-release|one release|list goes to Mike|goes to Mike`: 9 hits; it showed one line of `160/970`
("PP11 and PQ1 are carried on `010/`…").

What the records say that bears on act 1:
- `115/460`: "**Owed:** decide whether `ipv4` should skip a dotted quad preceded by a product token and
  slash". Done note: "Accepted cost, pinned by a test: a capitalised word, a slash and an address
  followed by a space in prose reads as a version." No answer of the principal's is cited. Estate probe:
  "14 findings removed, 0 of them an address: 2 in text, 7 four-part clause numbers after a capitalised
  folder in an archive manifest, and the 5 PDF Info `Chrome/…` Creator versions".
- `af74cf91` body: "(a clause number in an archive manifest, a version in a script, the PDF Creator
  versions)"; "the allow-marker route stays open for it".
- `160/1640`: "is that the right cost?" is put to the reviewer; "A narrowed detection rule is a
  silent-failure surface: a real address the new shape skips reports nothing."
- `010/190`: "That list goes to Mike, so the cut-off reds are expected, not a surprise"; "Put 'one
  release' to the principal before the cut-off (PP11) … Raise it with the child counts at the 'list goes
  to Mike' step". Done note: "17 children with a board, 0 red on `board --check`; 29 sibling repos
  leak-scanned, 2 red on the binary rules (33 findings, the same before and after). The per-repo list is
  in the run's scratch only." "`BinaryGrace` (now `BinaryGate`: the post-date blocking tests kept)".
- `020/150`: the principal's answers "Grace period (Recommended)" (2026-10-18) and "Firm; queue fixes
  now" (2026-11-08); and, of the same day, "Yes, all as recommended", item (d): "the gate runs before the
  ignore file for a binary, so no glob skips it".
- `010/170`: the principal's "I agree" (2026-10-18) to a "one-release grace period".
- Trailers: the two delta commits carry a Sonnet 5.5 co-author line, the pointer commit an Opus 5.5 one.

## 20. Act 2 checks
- UA12 re-checked. `git log -1 --format='%ad | %cd'`: `734930ef` author 2026-11-20T21:06:23+13:00,
  committer 21:31:35+13:00; `af74cf91` author 21:06:56, committer 21:31:36; `cbf0d67a` author 21:19:42,
  committer 21:31:36. `git log --topo-order -4 cbf0d67a`: cbf0d67a <- af74cf91 <- 734930ef <- 637a7dcb,
  nothing between. So the three were committed onto main within one second, the pointer commit last.
  Act 1 read AUTHOR dates as landing times; that was wrong. UA12 is withdrawn.
- Q8 (callers of `index_title`): `coldsweep` for `index_title\(|escape=|legacy=True|legacy=False|_entry=`
  at HEAD -> callers `tools/board.py:539`, `:583`, `:586`, `tools/archivecut.py:506`, each with one
  argument. Tree B: `board.py:457`, `:499`, `:502`, one argument each; every `run_check(` call takes the
  new shape. No caller left in the old shape. Not a finding.
- Q7 (HEAD with no patch): scratch `grace_ls2.py`, HEAD's tool on the real clock against tree A patched
  to 2026-11-18, the 7 fixtures x 2 planes x 2 modes of §8: 28 rows, exit code the same in all 28, and in
  `--json` the same findings by rule and path.
- Q10 (was the list given to the principal): the item's done note says the per-repo list "is in the
  run's scratch only"; no open record says the list or the "one release" question reached him. The
  session log, where a closing account would be, stays barred, so this is "not recorded in the item",
  not "not done".
- V5 cross-references held over from act 1: `SECRETS.md:284` and `tools/README.md:153` both point at
  `010/190`, which holds the removal's record. Reached.

## 21. Reconcile, per finding (the reasoning is in the brief's `### Reconcile`; this is the ledger)
| id | act 1 | after act 2 | what decided it |
|---|---|---|---|
| UA1 | MAJOR | MAJOR, stands | `115/460`'s own breakdown: 9 of its 14 removed findings were not browser versions; the item asks "is that the right cost?" |
| UA2 | MODERATE | stands | `160/1640`: "a real address the new shape skips reports nothing" |
| UA3 | MODERATE | stands, now shown | `115/460`: "Owed: decide whether…", "Accepted cost, pinned by a test"; no answer of the principal's cited |
| UA4 | MAJOR | MAJOR, stands | not in the sibling or the author's account; `020/150` item (d) is the answer the dead tests guard |
| UA5 | MODERATE | stands | the commit body's "tests both ways" covers the listed forms only |
| UA6 | minor | stands | not in the author's account |
| UA7 | MODERATE | stands | Q6; the done note records the hard-wired 0 |
| UA8 | minor | stands | not in the author's account |
| UA9 | minor | stands | the author asked about the JSON key only; F5: children not searched |
| UA10 | minor | stands | Q9 |
| UA11 | minor | stands, narrower | the record's 5 + 7 + 2: my 12 are the 5 and the 7; the 2 "in a script" not found; no method recorded |
| UA12 | note | WITHDRAWN | committer dates and topological order (§20): one landing, pointer last |
| UA13 | note | stands | the intent record gives the count (17 boards, 0 red) |
| UA14 | — | minor, FORMED AT RECONCILE | `010/190`'s two steps toward the principal; done note: the list "is in the run's scratch only" |
Sibling questions: Q1 UA1; Q2 UA1's counsel; Q3 A2; Q4 UA2 and UA3; Q5 lens 1; Q6 UA7; Q7 A3 plus the
act-2 HEAD run; Q8 checked in act 2, not a finding; Q9 UA10; Q10 UA13 and UA14.
Overall after act 2: Not ready to use. 2 MAJOR, 4 MODERATE, 6 minor, 1 note; one act-1 note withdrawn.

## 22. Act 2 written — 2026-12-27T18:22Z
- `### Reconcile` appended beneath the verdict; the Status line updated. `git diff` against `b701cd24`:
  the brief only, 171 insertions, 2 deletions; the only removed lines are the two of the old Status
  line. No act-1 text changed.
- The sibling's text was NOT folded in by me; the orchestrator folds it and this log.
- Checks on the brief as it now stands (all exit 0): `leakscan` (structural + local), `secretscan`,
  `datescan`, `linkscan`, `pathscan`, `reviewscan`, `harvestscan`, `conflictscan`;
  `python3 -m unittest test_personal_data` -> Ran 11, OK.
- No commit, no stage, no push. No live write at any point in the pass.
- Scratchpad: my probe scripts, scratch trees, mutation copy and count-only result files deleted now.
  The orchestrator's files in the same directory were left alone and never opened.
- After cleaning, the scratchpad holds only files that are not mine (by name: `commit1.log`,
  `commit2.log`, `pull1.log`, `pull2.log`, `push1.log`, `push2.log`, `rebuild.log`). The harness's own
  task-output files for my background runs sit outside the scratchpad and hold counts only.
- End of the reviewer's log.
