# Cold review — `signscan` accepts named commits by full id, and the hosted-session hand-back rule (`160/1890`)

**Status: BRIEF ONLY — the review has NOT run.**
Briefed 2026-11-29 UTC by a subagent worker (Opus 5.5) of headless brief-writer 8a554ca5
for the 2026-11-30 drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1890-rule-4-cold-pass-queued-signscan-accepted-exceptions.md`

**Pass type:** code and doctrine cold pass, per `docs/method/REVIEW.md` rule 4: an exception list a
security guard reads, and a new rule in `SIGNING.md` that governs how every future hosted session
lands work. Both are doctrine by function (rule 3).
**Tier:** the principal-named review tier (currently Fable), checked at selection by whoever takes
the pass; it runs only on his approval under the general review-tier hold, at the next drain by
default (`460/060`, as the item records it). A session that cannot run on it stops (rule 4).
**Size of this pass:** small to medium: 122 lines of `tools/signscan.py`, 122 lines of tests, a
48-line `.signscanaccept`, a 44-line `SIGNING.md` section and a 7-line CI change, in one commit.

## Why it earns a review

The machine-plane signature check is what will, after the flip to blocking, stand between `main`
and a commit the house key did not sign. This delta adds the one way a failing commit can pass. Its
worst failure: **the list excuses more than it names**, through a parse quirk, a prefix, a commit
the list did not mean, or a way a later commit gets itself excused, so an unsigned or
foreign-signed commit lands on `main` and reads as accepted history, with no red anywhere. Under
warn-first no run can fail on signatures at all, and the tests use throwaway repositories, so a
widening would show only as a smaller bad count nobody compares. The `SIGNING.md` rule is the other
half: if it is unworkable or ambiguous, hosted sessions keep landing on `main` and the list is
pressed to grow.

## Spawn provenance

- **Author of the work under review:** session `9c5fa72c` (`atelier-fa`, Opus 5.5, principal-opened
  by `/atelier:work run`) and the Opus worker it dispatched, which wrote it, per the item. The
  session queued this pass and neither briefs nor takes it. The measurement and the question put to
  the principal came from queue run `608d8123`.
- **Who wrote this brief:** an Opus 5.5 subagent worker of headless brief-writer session
  `8a554ca5`, started 2026-11-29 UTC by the principal's review drain to write briefs for owed
  passes. Neither the worker nor `8a554ca5` wrote any of this delta. **Off-tier for review,
  disclosed: the brief-writer forms no finding and writes no severity**, and stops after writing.
  It ran no review and used no Fable model.
- **Barred from running this pass:** session `8a554ca5` and its workers (whoever writes a brief does
  not run it); session `9c5fa72c` with everything it started; and session `608d8123`, whose
  measurement and framing the rule rests on.
- **Contact, disclosed (rule 4):** the worker's only instructions came from `8a554ca5`: the item
  numbers, the order, the rules of the brief-writing run, and one provenance correction (how to name
  the worker here). They carried no framing of the work. No contact with the author session.
- **Who reviews:** a fresh session on the review tier, started for this pass by a session that
  passes rule 4's criterion. An orchestrator may hold the context partition and commit the records
  off-tier, only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch brief; `REVIEW.md` rules 1–4 and the standing checklist; the brief skill; two prior briefs
  for house form (brief halves only); the item `160/1890` whole; the intent record `115/520` whole,
  **including its done note and its answers to the bar's three questions** (the author's account);
  the delta read with `git show --format=` (stat and diff, no message body); the head of
  `.signscanaccept`; commit subjects through `git log`; the results of the re-run lines below. It
  did **not** open any prior verdict, the session log, or the commit's message body. Its harness
  also loaded user-level and repo instruction files, which hold private context this brief does not
  carry. Everything evaluative it formed is in the held sibling.

## The acceptance test

The principal's pick, 2026-11-23 UTC, recorded on `115/520` and quoted in the delta's own
`SIGNING.md` section: *"Accept + cloud hands back"*, whose option text read *"Same, and cloud
sessions never land changes on main themselves; your own sessions land them"*, "same" being: accept
the 28 hosted-session commits as past history and do not trust the vendor key. The build is right
when it excuses exactly the commits that ruling accepted (the 28 and the one unsigned merge), and
nothing else, now or later; when `allowed_signers` is unchanged; and when the hand-back rule is one
a hosted session can follow. Judge the guard's output against `REVIEW.md` V1 and
`docs/method/GUARDS.md` (a count must not read as more than it is).

## What the work is

- **`454f887d`** — `signscan: accept the 29 hosted-session and unsigned-merge commits by full id`,
  on `main`, 2026-11-27 UTC.
- **`3ce924dd`** — `board 160/1890: queue the cold pass on signscan's accepted list (115/520)`, the
  pointer's own landing; it touches the board only. The item's delta, "every commit on `main` after
  `3d3ded90` up to and including the commit that lands this pointer", is pinned here as
  `3d3ded90..3ce924dd`, which holds `454f887d` alone on the delta's paths.

Delta paths: `tools/signscan.py`, `tools/test_signscan.py`, `.signscanaccept`,
`.github/workflows/ci.yml`, `docs/method/SIGNING.md`. The commit also edits the intent record and
the board index; those are barred until phase 2.

First confirm the tree holds the delta, then read it body-free:

```
git merge-base --is-ancestor 3ce924dd HEAD; echo $?
git log --format='%h %ad %s' --date=short 3d3ded90..3ce924dd -- tools/signscan.py \
  tools/test_signscan.py .signscanaccept .github/workflows/ci.yml docs/method/SIGNING.md
python3 tools/coldsweep.py --root . --commit 454f887d
```

Plain `git show` is barred: it prints the message body (the author's account) before the diff, and
reading is atomic (rule 1). With no `--path`, `coldsweep` leaves the board store out. Since the pin,
`23af6cd4` (2026-11-28, `stampscan`) touched `ci.yml` only; read it only as far as it bears on the
signature steps:

```
git log --format='%h %ad %s' --date=short 3ce924dd..HEAD -- tools/signscan.py \
  tools/test_signscan.py .signscanaccept .github/workflows/ci.yml docs/method/SIGNING.md
```

## The claims the delta makes

Extracted from the delta's docstring, comments, list header and `SIGNING.md`, not evaluated here.
They are the author's claims to test, not settled scope. Name your own load-bearing assumptions
first (lens 1).

1. One entry per line: a full commit id (40 or 64 lowercase hex), each under a stated reason (the
   house reason grammar, `allowmarker.read_reasoned_lines`); no ranges, no committer-wide entries;
   an abbreviation is refused "since a short prefix can be brute-forced onto a new commit".
2. "A full id binds the one commit and nothing else, and a new commit by the same identity still
   fails."
3. A malformed file (unreasoned entry, short or non-hex id, second field, duplicate), or an absent
   one the caller named, is an environment error, exit 2 even under `--warn`; it is loaded before
   any commit is verified.
4. An accepted commit is reported, counted apart from good and bad, and never blocks; a listed
   commit that verifies is simply good.
5. "Why a repo's own list is not a self-attestation hole: a commit cannot contain its own id, so the
   commit that adds an entry is itself outside the list and must pass on its own plane …; the
   newest commit can never be excused. The list therefore grows only through a commit that
   verifies."
6. `ci.yml` passes the list "at the tested commit, as it passes the trust list"; `allowed_signers`
   is untouched; the step stays `--warn`.
7. `SIGNING.md`: a hosted session pushes a branch or opens a PR and stops, never committing to
   `main`; a local session lands it by a cherry-pick or squash it signs, or a GitHub squash the
   server plane verifies; "a merge that keeps the hosted session's own commits … is not a landing";
   no new entry is added for work made after the ruling.
8. The measurement over `450b10d..HEAD`: before, 2826 good, 29 bad, 72 deferred; after, blocking
   with the list, 2826 good, 0 bad, 29 accepted, 72 deferred, exit 0 (as the intent record states
   it; the brief-writer's own re-run is below).

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and live
behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in scope,
and a non-goal that fences off the risk is a finding.

**Non-goals:** the flip to blocking itself (not made here); the GitHub-server plane's own logic and
the web-flow deferral, except where the accepted list interacts with them (a path that lets a
failing commit avoid the machine plane altogether is in scope as far as this delta relies on it);
`stampscan`'s change to `ci.yml`. Whether the 29 listed ids are exactly the commits the ruling
accepted is **in scope**.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else. Is
   an in-tree list, read at the tested commit, the right home for an exception a security guard
   reads, against one held outside the tree or pinned to a fixed commit? Does claim 5 hold for a
   push or a PR of several commits, not only for the newest one? Is the hand-back rule enforceable,
   or only stated?
2. **Correctness & quality.** Re-drive claims 1–8. Build scratch repositories under your scratchpad
   with commits signed by a scratch key in a scratch `allowed_signers`, unsigned commits, and
   commits signed by a second scratch key; then probe the list with case variants, whitespace,
   CRLF line ends, trailing comments, a reason in each grammar form, a SHA-256 repository if your
   git supports one, and a list edited in the same range it excuses. Check each of the 29 ids in
   `.signscanaccept` is a commit on `main` that fails on the machine plane, and that every failing
   commit in `450b10d..HEAD` other than those is still reported bad. Record each overclaim against
   the text that makes it.
3. **Completeness / harvest.** Every surface that states how signatures are verified or how hosted
   sessions land work agrees at HEAD (V3, V5): `SIGNING.md`, `tools/README.md` on `signscan`,
   `CONCURRENCY.md` or the work skills where landing is described, the child template's CI, and any
   skill or prompt that starts hosted sessions. One home for the rule (V4). Whether children that
   run `signscan` get the `--accepted` flag or need it. Mutate scratch copies of `load_accepted` and
   `scan` to find tests that stay green on a widened list.
4. **Security & privacy**, mandatory, and the centre of this pass. At design altitude: the list is a
   trust decision stored in the tree it guards; who can write it, through which path, and what an
   attacker with push access to a branch (not `main`) can make CI accept. At code altitude: input
   handling of the list, the id comparison, and any way the scanned range or the read list can be
   steered by the tested commit, checked against an open catalogue (OWASP ASVS V1 architecture and
   V14 configuration; CWE-345 insufficient verification of data authenticity; CWE-807 reliance on
   untrusted inputs in a security decision). Aim `/security-review` at the code only from a clean
   tree, as *House rules* says; weigh a clean pass over markdown as nothing.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Load-bearing assumptions to attack

Falsifiable; damage each with a probe or confirm it by re-driving it.

- A1. No commit outside the 29 listed can be counted *accepted* by any content of the list file.
- A2. No commit range CI tests can contain a commit that adds a list entry for an earlier failing
  commit in the same range and pass.
- A3. Every malformed list exits 2 under `--warn`, and no malformed list is read as a smaller valid
  one.
- A4. The 29 entries are exactly the commits the ruling accepted.
- A5. A hosted session that follows `SIGNING.md` as written leaves no failing commit on `main`.

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, on 2026-11-29 UTC, at `78bf586e`, from
the worktree root (the unit tests from `tools/`), single-process under `nice`; its observed results:

```
cd tools && nice -n 10 python3 -m unittest test_signscan     # Ran 27 tests, OK
nice -n 10 python3 tools/signscan.py --selftest              # "selftest OK — fixture verifies, tampering rejected"
nice -n 10 python3 tools/signscan.py --allowed-signers allowed_signers \
  --boundary 450b10d --warn; echo $?                         # 2991 examined, 2919 checked: 2890 good, 29 bad, 0 accepted; exit 0 (--warn)
nice -n 10 python3 tools/signscan.py --allowed-signers allowed_signers \
  --accepted .signscanaccept --boundary 450b10d; echo $?     # 2890 good, 0 bad, 29 accepted (29 entries, 29 excused); exit 0
```

The last two re-derive claim 8 at your HEAD (each took several minutes here under load); the counts grow with history, so compare the *bad* and
*accepted* figures, not the good. Check `uptime` first (other passes share this machine), run one
heavy line at a time, and read exit codes explicitly. Do not print a signature, a key or a
committer email in the verdict; short commit ids are fine.

## House rules for this run

- **Live systems:** read-only reads of live systems as needed (reading commit signatures on GitHub
  through `gh api` is a read); no live writes. A check that needs a write is marked NOT RUN, with
  why. No push, no write to GitHub, no network service changed. Never edit `allowed_signers`,
  `.signscanaccept` or CI in your worktree outside a scratch clone.
- **Never print a secret** or any personal data. Scratch keys are generated under your scratchpad
  with no passphrase and deleted when you finish; never use or read the house signing key.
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
`docs/roadmap/160-doctrine-review-owed/` beyond its title (this pass's item included), the commits'
message bodies, and beyond its first line:

- `docs/roadmap/115-guardrail-architecture-mike-commissioned/520-hosted-session-commits-fail-signscan.md`
  (the intent record; it carries the measurement put to the principal, his answer, and the author's
  done note with its own answers on what rests on the work and its worst failure; his words that
  bear on this pass are quoted above)

The board index, `docs/ROADMAP.md`, lists items by title; read no further in it than a title.

**This brief's held-back sibling is not in the tree.** Whoever orchestrates the pass holds it
outside the repo and every worktree, and releases it to you only after your act 1 is committed; by
count it holds 10 questions and 4 facts. Never look for it in git history, other checkouts,
scratchpads or temporary directories. Run by hand with no orchestrator, you open it yourself, as a
deliberate second act, after act 1 is committed, and disclose when.

The delta's own docstring, comments, list header, CI comments and `SIGNING.md` section carry the
author's account of why; they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/115-guardrail-architecture-mike-commissioned/520-hosted-session-commits-fail-signscan.md \
  "signscanaccept|--accepted|load_accepted|hosted session|hands its work back"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Phase 1 (act 1).** Reproduce the floor first; work the lenses, your own assumptions, A1–A5 and the
re-run list. Append your verdict below a `---` divider in THIS file: provenance repeated (how you
were spawned, your tier, any orchestrator with its spawn prompt and release message quoted with
paths replaced by placeholders, what you read, the UTC day), per-lens answers, V1–V7 each answered or
discharged with grounds, each load-bearing assumption damaged or confirmed with its probe, a
per-commit ledger (read body-free yes/no, findings by id), findings with stable IDs (prefix `SX`:
`SX1`, `SX2`, …) and severities (MAJOR / MODERATE / minor / note), an overall PASS /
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
