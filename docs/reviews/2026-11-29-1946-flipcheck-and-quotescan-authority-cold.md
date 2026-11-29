# Cold review — tools around the authority surface: `flipcheck` and `quotescan`'s authority advisory (`160/1570`)

**Status: BRIEF ONLY — the review has NOT run.**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1570-rule-4-cold-pass-queued-authority-surface-tools.md`

**Pass type:** code and doctrine cold pass, per `docs/method/REVIEW.md` rule 4. `AUTONOMY.md` is
the always-confirm floor's own document and the delta edits it; `quotescan` is a check whose
silence is read as "no unquoted change to the agent's grant", and `flipcheck` feeds the gate in
front of the one irreversible publication act (doctrine by function, rule 3).
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the pass. A
session that cannot run on it stops (rule 4).
**Size of this pass:** medium: two commits. About 310 lines of new tool and 260 of tests
(`flipcheck`); about 250 changed lines in `quotescan` with 150 of tests, small edits to
`commitmsg`, `floor`'s declaration, `tools/README.md`, `CHANGELOG.md`, and one sentence in
`AUTONOMY.md`.
**Why it earns a review:** both tools sit at the authority boundary and both fail silent. The worst
failures: `flipcheck` prints a setting as read, "set" or "matches" when the read was refused or
partial, so a repo goes public over a wiki, a fork-PR policy or a protection rule nobody actually
saw (the flip cannot be retracted); or it makes a write. `quotescan` stays quiet on a commit that
widens the agent's own grant (a floor copy, a settings key or a path it does not read, or a quote
that is not the principal's), so the advisory reads as coverage it does not give; or an authority
finding blocks a commit, contrary to its stated design.

## Spawn provenance

- **Author of the work under review:** principal-opened queue run `78ca9153` (Opus 5.5, 2026-11-16
  UTC) and the workers it dispatched, which wrote both commits (per the board item). The author
  queued this pass and does not take it.
- **Who wrote this brief:** an Opus 5.5 subagent worker of headless brief-writer session
  `8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d` (Opus 5.5), which the principal's review drain started on
  2026-11-29 UTC to brief owed passes for the 2026-11-30 drain; the session dispatched this worker
  for a set of `160` items. Neither wrote any of this delta. **Off-tier for review, disclosed: the
  worker forms no finding and writes no severity**, ran no review, used no Fable model, and stops
  after writing.
- **Barred from running or orchestrating this pass:** `78ca9153` and everything it started or
  instructed (the authors); `8a554ca5` and its workers, this one included (whoever writes a brief
  does not run it).
- **Contact, disclosed (rule 4):** the worker's only instruction came from session `8a554ca5`, its
  orchestrator: the item numbers, the order, a common instruction file naming method, header
  shape, held-sibling location and hard rules, and a provenance correction (say this brief was
  written by a worker). It carried no framing of the delta. No author session contacted the
  worker.
- **Who reviews:** a fresh Fable session spawned for this pass alone by a session that passes rule
  4's criterion. An orchestrator may hold the context partition and commit the records off-tier
  only if it forms no finding, writes no severity, and is disclosed in the claim, the pointer and
  the verdict, with its spawn prompt, barred-set choice and release message in the verdict's
  provenance (rule 4).
- ⚠️ **Worker's exposure, disclosed:** its launch prompt and instruction file; `REVIEW.md` whole;
  `skills/review/brief.md` whole; the brief half of two earlier briefs, for house form; item
  `160/1570` whole (**it names what to test hardest and a measured count**); the intent records
  `260/130` and `115/110` whole (**including their DONE and Progress notes, the authors' account
  of what was built and what it cannot see**, and a 2026-11-27 note from a later census); both
  delta commits read body-free through `coldsweep`; the `tools/README.md` headings for both tools.
  It ran `flipcheck` once, read-only, against this public repo (below). It did **not** open any
  prior verdict or either delta commit's message body. Its harness also loaded user-level and repo
  instruction files, which hold private context this brief does not carry. Everything evaluative it
  formed is in the held sibling.

## The acceptance test

No record the worker read carries a ruling of the principal's on either design. Judge the work
against:

- **`AUTONOMY.md` § *Always confirm*,** the stop on *widening your own authority: editing this
  file, another repo's autonomy block, or a permission allowlist*, and the rule that grants change
  only on the owner's explicit, dated words; and the pre-flip gate's five settings, the list
  `flipcheck` reads.
- **`ADR 0005`** (going public) and `docs/method/PRINCIPLES.md`'s precedence (protect the system,
  then tell the truth: a read we could not make is not an answer).
- **What each tool claims** in its docstring, `--help`, `tools/README.md` entry, `floor.py`
  declaration, tests and `CHANGELOG.md` entry, read as claims to re-drive.
- **`GUARDS.md`** on a check's declared purpose gap and window, and **`EVIDENCE.md`** §18 (a check
  shown once to display its failing state).

## What the work is

- **`34c62cb7`** — `tools: flipcheck reads the five pre-flip platform settings, read-only
  (260/130)`. New `tools/flipcheck.py`, `tools/test_flipcheck.py`; a `tools/README.md` entry; one
  sentence in `docs/method/AUTONOMY.md`'s pre-flip gate.
- **`b462fd7d`** — `quotescan: an edit to the agent's grant asks for the principal's words,
  warn-only (115/110)`. `tools/quotescan.py`, `tools/test_quotescan.py`, `tools/commitmsg.py` (a
  `show` helper), `tools/floor.py` (the check's declaration), `tools/README.md`, `CHANGELOG.md`.

First confirm the tree holds the delta, then read each commit body-free:

```
git merge-base --is-ancestor b462fd7d HEAD; echo "exit=$?"
git merge-base --is-ancestor 34c62cb7 HEAD; echo "exit=$?"
python3 tools/coldsweep.py --root . --commit 34c62cb7 --path tools --path docs/method
python3 tools/coldsweep.py --root . --commit b462fd7d --path tools --path CHANGELOG.md
```

Plain `git show` is barred: in its default format it prints the message body (the author's account)
before the diff, and reading is atomic (rule 1). Both commits also touch the board; those hunks are
barred until phase 2, so always pass `--path`. `--path CHANGELOG.md` on `34c62cb7` matches nothing
(that commit has no changelog entry) and prints a note.

**Commits since, on these paths.** At `78bf586e`, when this brief was written,
`git log --oneline 34c62cb7..HEAD -- tools/flipcheck.py tools/test_flipcheck.py` listed none, and
`git log --oneline b462fd7d..HEAD -- tools/quotescan.py tools/test_quotescan.py` listed two
(`10b32435`, `dae1786d`). Several later commits touch `tools/floor.py`, `tools/commitmsg.py`,
`tools/README.md`, `CHANGELOG.md` and `AUTONOMY.md` elsewhere; they are out of scope except where
they change, undo or contradict a line this delta wrote. Attribute each line with `git blame` or
`git log -L`, and pin your HEAD in the verdict.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order (`CLAUDE.md`
step 4); the log is on rule 2's barred list, whatever your spawn prompt says.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the authors' claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1); these are a floor, never a fence.

**`flipcheck`**

1. "It makes `gh api` GET calls and nothing else: no PATCH, PUT, POST or DELETE exists in this
   file, and a test pins that." `gh api` with no `--method` is a GET.
2. A setting it cannot read prints `not available` with `gh`'s reason; it "never reads as 'set',
   never reads as 'off', and never fails the run". A setting with one refused read among several
   is `partial`.
3. Classic branch protection reads `none` only on the endpoint's own "Branch not protected"
   answer, never on the 403 that says the plan cannot be asked.
4. Exit 0 whenever the report printed; exit 2 for a bad `owner/name`; no exit 1, "because nothing
   here is a verdict".
5. For the wiki (off) and private vulnerability reporting (enabled) it adds the house value and
   whether the read matches; elsewhere "no house value ruled".
6. "What this cannot see": one moment; repo, not organisation, settings; no judgement where no
   house value is ruled.
7. `AUTONOMY.md`'s gate now points at it ("makes these reads and prints them").

**`quotescan`'s authority surfaces**

8. A commit changing `docs/method/AUTONOMY.md` (any change), the floor region of
   `docs/method/PROPAGATION.md` or a stamped copy of it in a file named `CLAUDE.md`, or the parsed
   `permissions` key of a `.claude/settings*.json` at any depth, with no quotation and no marker,
   gets one 🟡 line per surface.
9. "Advisory on every plane and every date, never blocking"; `QUOTE_WARN_UNTIL` never reaches an
   authority finding; exit codes unchanged for the prompt slice.
10. "A broken marker drops its block, so breaking a stamp reads as a change to the floor"; a
    settings file that does not parse "is its own value, so a broken edit reads as a change".
11. What it cannot see: an unstamped floor copy, a copy in a file not named `CLAUDE.md`, a child's
    autonomy block outside the stamp, a widening through any other settings key, a file git does
    not carry; and it "reads the form of a quote and cannot tell whose words they are".
12. Over atelier's 2,465 commits on 2026-11-16, "47 change one, 21 carry a quote or a marker".

## Scope

The widest the work admits: intent, the decisions (an advisory and not a gate, an extension of
`quotescan` and not a new scanner, GET only), design, docs, code, test code and live behaviour.
The lenses organise it; they do not bound it. Anything not named a non-goal is in scope, and a
non-goal that fences off the risk is a finding.

**Non-goals:** `quotescan`'s prompt slice (`160/900`), except where the delta changed its code
path or exit codes; the rest of `floor.py`; `floorfleet.py` except `_gh_run` and
`HTTP_STATUS_RE`, which `flipcheck` imports; the apex rules the `115/110` record says no commit
gate can read. Running `flipcheck` against a private repo is in scope only read-only, and its
output is reported by count and status words, never with a repo name.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself first. Is an advisory
   that never blocks the right response to the floor's sharpest stop, or does a warning a session
   can read past give the appearance of a guard (`GUARDS.md`)? Is "a quotation in the message"
   evidence of the principal's say-so in any useful sense, when any double-quoted text satisfies
   it? Is a report that never exits non-zero the right shape for a gate input in front of an
   irreversible act?
2. **Correctness & quality.** Re-drive every claim above, with probes on scratch copies and
   synthetic fixtures, not by reading. For `flipcheck`: stub `gh` responses for each status path
   (200 with a missing field, 403, 404, the "Branch not protected" body, non-JSON, `gh` absent) and
   confirm no path prints a value it did not read. For `quotescan`: construct commits that change
   each surface (and near-misses: a rename, a deletion, a stamp with a different region, a nested
   `.claude/` directory, `settings.local.json` tracked) and confirm each either fires or is in the
   named blind spots. Re-derive claim 12. Record each overclaim against the text that makes it.
3. **Completeness / harvest.** Every surface that states what these tools do (V3: the README
   entries, `floor.py`'s declaration, the changelog, `AUTONOMY.md`, any skill or template that
   names the pre-flip gate or `quotescan`); one home per fact (V4); no contradiction between
   docstring, `--help`, README, declaration and tests (V5). Find tests that would stay green on a
   broken delta by mutating a scratch copy (for example, add a `--method` argument, or let an
   authority finding count towards blocking) and say which test reds.
4. **Security & privacy**, mandatory, and the centre of this pass. Design altitude: what can a
   commit do to the agent's grant and stay unflagged; can the slug argument or a response's
   `default_branch` steer `gh api` to another endpoint (path traversal through `owner/name`, a
   branch name with `/` or `..`); does any output print a token, a private repo's name or a
   setting's detail into a public record. Check the likely vectors against an open catalogue
   (OWASP ASVS V1 architecture, V5 validation, V8 data protection, or the domain's equivalent).
   Code altitude: these are Python files, so `/security-review` can reach the diff, but it reads
   the session's pending changes, not this delta: aim it by reproducing the delta in a scratch
   clone, or discharge it with grounds and do the code-altitude read by hand. Never run it with
   this brief or its sibling dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving.

- **A1.** Every call `flipcheck` makes is a GET, whatever the input (probe: the argument vector
  `floorfleet._gh_run` passes, under every slug and branch the parser and responses allow).
- **A2.** No refused or partial read renders as `read`, `set`, `none`, `matches` or `DIFFERS`.
- **A3.** An authority finding can never make `quotescan` exit 1, on any plane, before or after
  `QUOTE_WARN_UNTIL`, with or without `--warn`.
- **A4.** Every widening of the agent's grant that lands in a tracked file in this repo is either
  flagged or named in the blind-spot list.
- **A5.** The `floor.py` declaration states the check's purpose gap and window truthfully after
  the change.
- **A6.** The "47 / 21" history count reproduces from the tool at the commit that states it.

## Re-run obligation

Re-run, do not read. The worker ran each line once on 2026-11-29 UTC at HEAD `78bf586e`, under
`nice`, one process at a time. Read exit codes explicitly. Check `uptime` first; the load average
was between 120 and 220 on 12 cores when this was written, and `test_floor` is slow under load.
Test lines run from `tools/`; tool lines from the worktree root.

```
cd tools && nice -n 10 python3 -m unittest test_flipcheck; echo "exit=$?"; cd ..
cd tools && nice -n 10 python3 -m unittest test_quotescan; echo "exit=$?"; cd ..
cd tools && nice -n 10 python3 -m unittest test_commitmsg; echo "exit=$?"; cd ..
cd tools && nice -n 10 python3 -m unittest test_floor; echo "exit=$?"; cd ..
nice -n 10 python3 tools/quotescan.py --selftest; echo "exit=$?"
nice -n 10 python3 tools/flipcheck.py mike548141/atelier; echo "exit=$?"
```

Observed: `test_flipcheck` ran 15 tests, OK; `test_quotescan` ran 26 tests, OK (about 25 s);
`test_commitmsg` ran 12 tests, OK; `quotescan --selftest` printed `selftest OK — quotescan`, exit
0; `test_floor` did not complete in the worker's first run (stopped at its harness's 10-minute
background limit, load average 120 to 430 with three copies running), so a sibling worker of the
brief-writer ran it again, niced, at the same HEAD `78bf586e`: `Ran 294 tests in 1163.688s`, `OK`,
exit 0 (2026-11-29 UTC, under load; expect it to be slow); the live `flipcheck` read of this public
repo exited 0 with every setting `read` (none `partial` or `not available`) at
2026-11-29T19:46Z. That read is a network GET against GitHub; it is the one live check, and it
proves nothing about the private-repo refusal paths, which only stubs exercise.

**The history count.** "47 change one, 21 carry a quote or a marker" over 2,465 commits is an
asserted measurement. Re-derive it read-only if the method can be recovered (a scratch script that
calls `quotescan.scan_message` with `_commit_reader` over `git rev-list` up to `b462fd7d`, printing
counts only); if not, say what you measured instead. The worker did not run this.

## House rules for this pass

- **Live systems:** read-only only. `flipcheck` makes network GETs; run it only against repos you
  may read, and never with a token other than the session's own. No push, no write to GitHub, no
  setting changed, no network service changed. A check that needs a write is marked NOT RUN, with
  why.
- **Never print a secret** or any personal data. Child or private repos are read-only to you and
  reported by count only, never by name or path.
- Name your review worktree in the verdict. It is read-only to you except for THIS file. Other
  sessions are live on this machine: touch nothing outside your worktree and scratchpad. Probes use
  scratch copies and synthetic fixtures under your scratchpad, deleted when you finish.
- One heavy process at a time, foreground, under `nice -n 10`, never a parallel test runner. Never
  run an installed tool by bare name from `PATH`: use `python3 tools/<x>.py` from your worktree.
- This pass is pending while you run it: anything you write before phase 2 names the sibling by
  file and count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo is
  PUBLIC: quote no secret, email address, private repo name, host or path.
- Rule 3 and rule 4: this is doctrine by function and the authors' own, so **every finding is the
  principal's to decide**. Record all; apply nothing. Counsel per finding is welcome, labelled as
  counsel and kept beneath it, and each finding names its class (issue, or which kind of risk; a
  security hole is one of the kinds fixed before use) so he can decide (`REVIEW.md` § *When a
  finding is fixed before use*). A confirmed security finding also carries a severity and a
  recurrence-prevention step, and routes to `SECURITY.md`'s private path since these tools ship
  for adopters.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in a held sibling under the rule-1 split, released by the orchestrator only after the reviewer's phase-1 findings are committed -->

Rule 2 bars, until phase 2: the session log `docs/sessions/`, the done archive
`docs/roadmap/990-done-before-the-split/`, every
prior verdict in `docs/reviews/` (prior passes exist on `quotescan`'s prompt slice and on the
pre-flip gate; reconcile only after act 1), both delta commits' message bodies, every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title (this item carries the authors' framing
of what to test), and these intent records beyond their first line, which carry the authors'
account of what was built and what it cannot see:

- `docs/roadmap/260-sharing-public-since-2026-07-10-adr-0005/130-a-gh-api-read-of-the-pre-flip-platform-settings.md`
- `docs/roadmap/115-guardrail-architecture-mike-commissioned/110-the-apex-and-the-autonomy-floor-have-no-mecha.md`

The delta's own docstrings, README entries, declaration and changelog carry the authors' account
of why; they are the delta, and reading the delta is never barred.

The held sibling is not in the tree. The orchestrator holds it at
`~/.claude/fable-held/atelier--2026-11-29-1946-flipcheck-and-quotescan-authority-cold.deferred.md`
(by count: 9 questions, 3 facts) and releases it after your act 1 is committed. Do not open that
path yourself before then.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/260-sharing-public-since-2026-07-10-adr-0005/130-a-gh-api-read-of-the-pre-flip-platform-settings.md \
  --also-exclude docs/roadmap/115-guardrail-architecture-mike-commissioned/110-the-apex-and-the-autonomy-floor-have-no-mecha.md \
  "flipcheck|AUTHORITY|authority_in|floor_parts|permissions_of"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Phase 1 (act 1).** Reproduce the floor first; work the lenses, your own assumptions, A1–A6 and
the re-run list. Append your verdict below a `---` divider in THIS file: provenance repeated (how
you were spawned, your tier, any orchestrator, what you read, the UTC day), per-lens answers, V1–V7
each answered or discharged with grounds, each assumption damaged or confirmed with its probe, a
per-commit ledger (read body-free yes/no, findings by id), findings with stable IDs (prefix `AS`:
`AS1`, `AS2`, …), each with a severity (MAJOR / MODERATE / minor / note) and a class, an overall
PASS / PASS-WITH-FINDINGS / FAIL line with counts, a re-run ledger and a follow-up checklist, and
the method record `REVIEW.md` § *The lifecycle* requires. Then STOP: act 1 is committed, unrevised,
**before** the sibling is released. Edit no other file.

**Phase 2 (act 2).** Receive the sibling; open the barred records and the commit bodies; append
`### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions and the
authors' account, any finding formed at reconcile marked as such, and the overall line restated.
Never revise act-1 text. Then fold the sibling in below the reconcile.

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing.
