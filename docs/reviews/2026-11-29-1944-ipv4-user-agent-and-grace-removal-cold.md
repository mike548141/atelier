# Cold review — `leakscan`'s ipv4 user-agent skip and the two adoption graces removed (`160/1640`)

**Status: BRIEF ONLY — the review has NOT run.**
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
