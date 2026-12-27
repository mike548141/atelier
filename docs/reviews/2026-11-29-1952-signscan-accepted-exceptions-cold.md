# Cold review — `signscan` accepts named commits by full id, and the hosted-session hand-back rule (`160/1890`)

**Status: ACT 1 WRITTEN, 2026-12-27 UTC — Sound with findings (PASS-WITH-FINDINGS): 0 MAJOR,
5 MODERATE, 4 minor, 4 note. Act 2 (reconcile) has NOT run; the held sibling is unopened.**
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

---

## Verdict, act 1 (cold reviewer, written 2026-12-27 UTC)

**Overall: Sound with findings** (in the words this brief asks for: PASS-WITH-FINDINGS).
**0 MAJOR · 5 MODERATE · 4 minor · 4 note.**

The list does what it says for atelier: it excuses exactly the 29 commits it names, by exact full
id, and nothing else in `450b10d..HEAD`; every malformed shape I could build fails closed; and
`allowed_signers` is unchanged. What is left to decide sits round the list, not in it: the
self-attestation claim is worded stronger than it holds (SX1); the hand-back rule is stated in one
place no starting session reads, and nothing checks it (SX2); a slip after the ruling has no
remedy (SX3); four children hold the same class of commit with no way to accept it (SX4); and the
tool named for the pre-flip check evaluates no child today (SX5, outside the delta).

### Provenance (rule 4, V7)

- **Reviewer:** one fresh session on the review tier, running as `claude-fable-5-2` (Fable 5.2),
  the model id as the harness states it. Tier checked at selection by the spawner
  (`model: "fable"`), and again by me before reading anything.
- **Spawned by** the per-pass orchestrator, headless Opus 5.5 session `971bc7a4`, which was
  started for this pass by drain session `6c31d9bd-5900-4cce-9a86-bbf09fc0defb`. The orchestrator
  holds the context partition and commits the records; it formed no finding and wrote no severity.
  Neither it nor the drain session wrote the brief or the delta.
- **Barred set:** the orchestrator took the brief's barred set as written and added nothing:
  `8a554ca5` and its workers, `9c5fa72c` with everything it started, and `608d8123`. None of them
  started or instructed me. No contact from any of them reached me.
- **Approval:** the principal approved this pass as part of the weekly review drain, Mon
  2026-12-28 about 00:10 NZDT, by typing the review run command with no further words (as the
  spawn prompt reports it).
- **What the orchestrator told me** is quoted in full at the foot of this act (*Spawn prompt*),
  with each absolute path replaced by a named placeholder (`<WORKTREE>`, `<REVIEW_LOG>`). No
  release or resume message existed when this act was written.
- **Review worktree:** `<WORKTREE>`, detached at `ae1bed15`, which is `origin/main`. Clean when I
  started; I wrote nothing in it but this file.
- **UTC day:** 2026-12-27 (16:24 to about 17:20).

### What I read, and what I met that I should not have

Read whole: this brief; `docs/method/REVIEW.md`; the delta through
`python3 tools/coldsweep.py --root <WORKTREE> --commit 454f887d` (subject, stat, diff; no body);
at HEAD `tools/signscan.py`, `tools/test_signscan.py`, `docs/method/SIGNING.md`,
`.github/workflows/ci.yml`, `.signscanaccept`. Read in part: `tools/allowmarker.py` (the reason
grammar, at HEAD and at `454f887d`), `.github/workflows/floor.yml` (the signature steps),
`tools/signfleet.py`, `tools/README.md` and `CHANGELOG.md` (the signscan entries),
`docs/method/GUARDS.md` (three sections), `docs/method/PRINCIPLES.md` §6, `tools/report.py`
(the verdict helpers).

Not opened: `docs/sessions/`, any prior verdict, any `160-` item body, the `115/520` record,
any commit body. The session-log step was skipped.

Exposure, disclosed: the harness loaded the repo's `CLAUDE.md` and user-level instruction files
(private context; none carried here) and a snapshot of five commit subjects (board claims and two
"fold the verdict" subjects for other items). Sweeps printed one truncated line of a census record
(`docs/method/census/2026-11-23-1651-…`, line 438: SIGNING.md had no stance on hosted-session
commits, and the figure 29); it is not barred, but it read like the measurement the ruling was put
with, so I left it for act 2. Sweeps also printed titles and a few body lines of board items
outside the barred set that mention cloud sessions (`115/350`, `115/360`, `115/410`, `020/470`,
`180/070`, `320/660`, `320/970`, `470/020`); none gives an account of this delta. The orchestrator's
own file `commit-claim.log` was in the scratchpad I was handed; I did not open it.

### Method, in order

1. Model and tier check; brief and REVIEW.md whole; log opened.
2. Floor: the tree holds the delta; delta read body-free.
3. My own load-bearing assumptions written to the log before the parser, the gh-plane step or any
   sibling doc was read (M1 to M8 below).
4. Read the code, tests, doctrine and CI at HEAD; diffed the delta's parts against HEAD.
5. The brief's four re-run lines, one at a time under `nice`.
6. A4: set comparison of the scan reports against the list; a profile of the 29 commits; read-only
   GitHub reads (commit verification, merge settings, the ruleset, the two hosted PRs).
7. Scratch repositories with two scratch keys: 60 list variants, six same-range cases, five
   hand-back routes, a SHA-256 repository.
8. Mutants of a scratch copy of `tools/signscan.py` against the tests.
9. The fleet, by count only: `signfleet`, then raw commit headers and single-commit verifications.
10. The recorded claim about the vendor key on other owners' repos, re-driven through GitHub's
    commit search.
11. Open catalogues fetched (CWE-345, CWE-807, ASVS 4.0.3 V1 and V14, GitHub's signature
    verification page); code-altitude read by hand.
12. V1 to V7, then this act.

Left out, and why: see *Not done* below. The full record of commands and results is the review
log, appended at the fold.

### Floor

- `git merge-base --is-ancestor 3ce924dd HEAD; echo $?` → 0.
- `git log … 3d3ded90..3ce924dd -- <the five delta paths>` → `454f887d` alone.
- **The brief's "since the pin" line is stale.** It names `23af6cd4` only. At my HEAD,
  `tools/signscan.py` has three later commits (`5cbbc79a`, `b9d62291`, `9db509e2`),
  `test_signscan.py` two, `ci.yml` two, `SIGNING.md` one, and the list's parser
  `tools/allowmarker.py` eight. `.signscanaccept` and `allowed_signers` have none. I read those
  commits by subject and by their effect on the files at HEAD. `load_accepted`, the accept branch,
  the `AcceptedExceptions` test class and the SIGNING.md section are byte-identical to the delta
  (`diff`), so the delta is judged as landed and its behaviour as it runs at HEAD.

### Re-run ledger (V2)

At HEAD `ae1bed15`:

1. `(cd tools && nice -n 10 python3 -m unittest test_signscan)`, run in a subshell → Ran 29
   tests, OK (the brief saw 27; two were added since).
2. `nice -n 10 python3 tools/signscan.py --selftest` → `selftest OK — fixture verifies,
   tampering rejected`, exit 0.
3. `nice -n 10 python3 tools/signscan.py --allowed-signers allowed_signers --boundary 450b10d
   --warn` → 3619 examined, 3545 checked: 3516 good, **29 bad**, 0 accepted, 74 deferred; exit 0.
4. The same with `--accepted .signscanaccept` and no `--warn` (blocking) → 3516 good, **0 bad,
   29 accepted** (29 entries, 29 excused), 74 deferred; exit 0.

Lines 3 and 4 were run with `--repo <WORKTREE>` and absolute paths. Claim 8 reproduces on the bad
and accepted figures. Also re-driven: SIGNING.md's "the same fingerprint was found on three
unrelated owners' public repos" (39 of 40 other owners sampled carry the same key; see claims).

### My own load-bearing assumptions (lens 1, named first)

- **M1. Whoever can write the list at the tested commit is trusted to excuse a commit.** True by
  construction, and that is the whole of the list's protection: SX1.
- **M2. "Passes on its own plane" is as strong on the server plane as on the machine key.**
  False. The server plane proves GitHub minted the commit, not that the house asked for it: SX1.
- **M3. The parser hands `load_accepted` every entry line and never drops or merges one.**
  Confirmed for every LF-separated shape. Damaged at the edge: seven other separators split a line
  a reader sees as one (SX7), and an empty reason counts as a reason (SX8).
- **M4. The 29 ids are the ruling's commits, and his words cover all 29.** Confirmed for the 28.
  Not shown for the merge from text I may read in act 1: SX9.
- **M5. Nothing the tested commit holds can shrink the range or route a commit off the machine
  plane.** False, and it was false before the delta: the boundary, the workflow, the tool and both
  lists are read at the tested commit, and a committer address alone routes a commit to the server
  plane. The delta leans on the second (probe D4): SX1.
- **M6. An accepted figure cannot be mistaken for a pass.** Confirmed: counted apart in the
  headline, the coverage line and `--json`. One drift at HEAD: SX13.
- **M7. The hand-back rule reaches the sessions it binds, and something notices a breach.** False
  on both halves: SX2.
- **M8. The delta's mirrors agree at HEAD.** They do not contradict it; most do not mention it.
  The child workflow passes no list: SX4.

### The brief's assumptions

- **A1 — confirmed.** Code: `sha in excused`, exact membership of the full id `git rev-list`
  prints, against keys the pattern holds to 40 or 64 lowercase hex. Probes: the accepted set at
  HEAD equals the 29 listed ids; a near-miss id (last digit changed) excuses nothing; in a SHA-256
  repository the first 40 hex of an id excuse nothing. The file as it stands holds no hidden entry
  (2457 bytes, LF only).
- **A2 — false as written, by design.** Probe D1: X unsigned, then L signed by the trusted key
  adds X's id; the range passes in blocking mode, exit 0. The delta claims only that L must
  verify. What "verify" admits is SX1.
- **A3 — confirmed, with two edges.** 24 malformed shapes exit 2 under `--warn`, each naming file
  and line, and so do a missing file and a directory. Edges: a list the process cannot read
  exits 1 with a traceback, not 2 (SX11); a bare `#` above an id passes as a reason (SX8). No
  malformed list read as a smaller valid one. An empty file, a comments-only file and a
  commented-out id read as valid lists with fewer entries, which is the grammar, not a defect.
- **A4 — confirmed for 28, open for one.** Bad set without the list = the 29 listed ids = accepted
  set with it; bad with it = 0. 28 have committer `Claude`, one SSH key, 2026-10-17T23:26Z to
  2026-10-18T03:16Z; `git log 450b10d..origin/main --format=%cn` shows 28 such commits and no
  more. The 29th is an unsigned two-parent merge of 2026-09-16 by the house identity. GitHub:
  28 × `verified: true`, 1 × `unsigned`. Whether the ruling's words reach the 29th: SX9.
- **A5 — confirmed as written.** Scratch: a cherry-pick signed by the trusted key, and a local
  squash signed by it, each leave 0 bad; a signed merge that keeps the commits leaves 2 bad. What
  the rule does not carry is anything that makes a hosted session meet it: SX2, SX3.

### Claims 1 to 8

1. **Holds**, bar "each under a stated reason": an empty reason passes (SX8).
2. **Holds.** Test `test_an_unlisted_commit_by_the_same_identity_still_fails`; mutants m5 and m6
   (committer-wide, any-list-excuses-all) are killed by it.
3. **Holds** for every shape named. Loaded before the range is read (`scan`, line 214). An
   unreadable file is the exception (SX11).
4. **Holds** in the code. The second half ("a listed commit that verifies is simply good") is
   not exercised by the test named for it (SX6). Probe: a listed good commit reads good.
5. **True as arithmetic, over-read as a security property:** SX1.
6. **Holds.** `ci.yml` 226-230; `git log 3ce924dd..HEAD -- allowed_signers` is empty; `--warn`
   is still there.
7. **Stated accurately; its reach and its teeth are the findings:** SX2, SX3.
8. **Reproduces** on bad and accepted (29 → 0 bad, 29 accepted, exit 0).

Also checked, from the delta's own text: "28 … dated 2026-10-17 and 2026-10-18 … (No principal
matched)" ✓; "one unsigned merge of 2026-09-16 (`0a949b4b`)" ✓; "one published key that signs
every customer's hosted-session commits (… three unrelated owners' public repos)": re-driven
through GitHub's commit search, 39 of 40 other owners sampled carry the same key ✓ (understated,
if anything).

### Per-lens answers

**1. Approach and assumptions.** An in-tree list read at the tested commit is the same home
atelier gives its trust list, with the same exposure, and probe D3b shows that exposure exists
without the delta. So moving the list alone would buy nothing here, and the in-tree home is a
defensible choice; what is not defensible is describing it as closed to self-attestation (SX1).
Claim 5 does hold for a push of several commits in the sense it states (the adding commit must
verify, D2); it does not hold in the sense the brief's A2 asks (D1). The hand-back rule is stated,
not enforced, and not placed where a starting session reads (SX2).

**2. Correctness and quality.** The code is small, correct and fail-closed on shape. Overclaims
are SX1 (claim 5) and SX8 (stated reason). Tests leave the sharpest property unpinned (SX6).

**3. Completeness.** One home for the rule (V4 holds). `tools/README.md` defers to the docstring
(no finding). The child workflow passes no list and has no input for one, while four children
hold 35 commits of the class (SX4); `signfleet` cannot show it (SX5).

**4. Security and privacy.** Design altitude: the list is a trust input read from the tree it
judges (CWE-807); what protects it is who can push to `main`, and the platform rule there accepts
the vendor key (SX1, SX2). The delta enumerates two threats (trusting the vendor key; a commit
excusing itself) and not the third that matters, who can write the list and through which plane
(REVIEW.md lens 4, ASVS 1.1.2). Code altitude: input handling is sound except for line separators
(SX7). Privacy: the list and the SIGNING.md section hold a vendor committer name, commit ids and
dates; no personal data. `/security-review`: **not run**, discharged with grounds: it reads the
session's pending diff, this delta is landed, the worktree is clean and not mine to dirty, and a
scratch clone is outside the session's working directory. The code-altitude read was done by hand
against CWE-345, CWE-807 and ASVS V1 and V14, fetched for this pass.

### Standing checklist

- **V1** — SX1 and SX8 are claims stronger than their evidence. Claims 1 to 4, 6 and 8 hold.
- **V2** — all four lines re-run; the vendor-key claim re-driven; the 28 + 1 measurement redone.
- **V3** — the delta adds a rule and changes none, so no stale mirror; but the rule has no pointer
  from any surface a session starts at (SX2), and the child workflow was left as it was (SX4).
- **V4** — one home: SIGNING.md. The list header and the CI comment point at it. No finding.
- **V5** — cross-references reach the rule they name: `.signscanaccept` and `ci.yml` →
  "SIGNING.md § Commits made by hosted sessions" (the section, both rules) ✓; that section → "the
  adoption boundary above" (history is never rewritten) ✓; "board `115/520`" (the item exists;
  title only read) ✓. Contradictions: SIGNING.md's own trust-list paragraph ("the attacker
  self-attests in one push") against the new section's "only grows through a commit that
  verifies" (SX1); `ci.yml` line 55 and GUARDS § *Fail noisy* at HEAD (SX13).
- **V6** — done by hand at both altitudes; scanner discharged with grounds (lens 4 above).
- **V7** — provenance stated in the brief and above.

### Findings

Each says *reproduced* (a probe or command showed it) or *risk* (reasoned, not shown). All are the
principal's to decide (rule 3). Counsel is mine, labelled, and applies nothing.

**SX1 — MODERATE — "not a self-attestation hole" is stronger than the list's real protection.**
*Reproduced (D3, D4); one limb a risk.*
`tools/signscan.py` 57-61 and SIGNING.md 193-196 argue that the newest commit can never be
excused, "so it only grows through a commit that verifies on one of the two planes", and conclude
the in-tree list is not a self-attestation hole. The arithmetic is right. The conclusion needs
"a commit that verifies" to mean "a commit the house made", and it does not:

- **D3.** With the trust list read at the tested commit, as atelier's `ci.yml` reads it, a tip
  signed by an untrusted key that adds its own key to `allowed_signers` and an earlier unsigned
  commit's id to the list passes in blocking mode: `2 good, 0 bad, 1 accepted`, exit 0.
- **D4.** A tip that is unsigned, with its committer address set to GitHub's web-flow address,
  adds the entry and `signscan` exits 0: `1 good, 0 bad, 1 accepted, 1 deferred`. Only the
  separate gh-api step would object, and today that step is a `::warning::`. Before the delta a
  forged deferral affected only the forged commit; now it can change the verdict on others.
- **Server plane (risk; NOT RUN, it needs a live write).** GitHub signs a web edit, a merge and
  a squash for whoever is acting through the account. PRs 118 and 119, which landed the 28, were
  each merged under the same account that opened them. So a session with the account's
  credential and no house key can mint the "commit that verifies".
- **Under `--warn`, which is today's state, nothing enforces the property at all**: D2 (an
  unsigned commit adds the entry) exits 0 with `--warn`.

Criterion: V1; CWE-807; REVIEW.md lens 4 (enumerate who can attack the surface). What keeps this
MODERATE and not MAJOR: probe D3b shows the same self-attestation with no list at all, and
SIGNING.md 63-66 already states that residual for the trust list ("the attacker self-attests in
one push; branch protection is the compensating control"). The delta adds no power an attacker
lacked. It adds a sentence saying the opposite of the residual beside it, and the compensating
control it leans on is, at HEAD, one ruleset on `main` with `required_signatures` only (no pull
request rule, no required check, read through `gh api`), whose predicate accepts the vendor key
(28 of 28 `verified: true`).
*Counsel:* reword both texts to the true strength (the list is as protected as the trust list
beside it: by who can push to `main`), cite the existing residual, and say that the property
needs both planes blocking. Class: the wording is an issue (shown); the exposure is a standing
risk that predates the delta.

**SX2 — MODERATE — the hand-back rule is stated where no starting session reads it, and nothing
checks it.** *Reproduced for reach and for the platform; the breach itself is a risk on atelier.*

- **Reach.** The sweeps find the rule in SIGNING.md, the list header and the changelog, and
  nowhere else: not `CLAUDE.md`, `ADOPT.md`, `AUTONOMY.md`, `CONCURRENCY.md`, any skill or any
  template. `CLAUDE.md` tells every session it has "commit + push + manage PRs at discretion" and
  to read the rest of `docs/method/` "on demand when a change touches it". A hosted session that
  follows the onramp is granted the push and is never sent to the rule.
- **Platform.** The `main` ruleset passes any commit GitHub verifies, and GitHub verifies the
  vendor key, so a hosted session's direct push to `main` is accepted. Merge commits are enabled
  on the repository (`allow_merge_commit: true`), so the web merge the rule calls "not a landing"
  is one click, and it is how the 28 landed (two server-minted merge commits, `0aff4d8d` and
  `b6be2637`, bringing in 1 and 27).
- **Detection.** Warn-first today. After the flip, a red run on `main` after the fact.
- **The squash route cannot be told apart.** "A GitHub squash, which the server plane verifies":
  the server plane verifies GitHub's signature, not who pressed the button. A hosted session that
  squash-merges its own PR lands a change on `main` itself, against the ruling's words, and both
  planes read green.

Evidence that the rule has held on atelier so far: 0 commits by the hosted committer among the
1063 on `main` since 2026-11-23. Evidence that the behaviour continued elsewhere after the
ruling: SX3's two commits. Criterion: V3; lens 1 (enforceable or only stated); the brief's
acceptance test ("one a hosted session can follow").
*Counsel:* one line in the onramp surfaces a hosted session reads (the repo `CLAUDE.md` and the
child template) pointing at the rule; decide whether merge commits stay enabled; say in the rule
that the scan cannot tell who squashed. Class: risk.

**SX3 — MODERATE — a failing commit that lands after the ruling has no remedy, and the rule's own
sanctioned state reads red after the flip.** *Reproduced in scratch; one live instance, in a
child.*

- `main` is append-only (ruleset `non_fast_forward`; SIGNING.md § *The adoption boundary*), and
  the list is closed to "work made after the ruling". So the first hosted or unsigned commit that
  reaches `main` after 2026-11-23 can be neither re-signed nor accepted, and every later blocking
  run is red for good. The only ways out are to break the list's own rule or to move the
  boundary. SIGNING.md names neither, nor who decides.
- **Live instance:** one child holds 2 commits by the hosted committer on its default branch
  dated 2026-11-25 UTC, after the ruling's date and two days before the rule's text landed. Under
  the rule as written they fit neither "the past" nor any landing.
- **The hand-back branch is red by design.** `ci.yml` runs on every push to every branch and
  scans `boundary..HEAD`. A branch holding a hosted session's commits (the state the rule asks
  for) exits 1 in blocking mode (scratch: `1 good, 2 bad`). After the flip every hand-back branch
  and PR shows a failed floor, with the scanners' own result behind it, and nothing says that
  this red is expected.

Criterion: lens 1; the brief's own worst case ("the list is pressed to grow").
*Counsel:* name the remedy and its owner in the rule (a new entry only on the principal's word,
quoted in the stanza, is the obvious one), and say what a hand-back branch's run should look
like once the scan blocks. Class: risk, with one instance that becomes an issue for that child at
its flip.

**SX4 — MODERATE — the fleet half is missing: four children hold 35 commits of the same class and
have no way to accept them.** *Reproduced by count.*
SIGNING.md presents the hosted-session history as atelier's 28. Read from the 25 children on this
machine (raw commit headers after each child's own boundary, then one verification per commit;
counts only): 4 children hold 35 commits by the hosted committer, all on default branches, all
signed by the one vendor key, all "No principal matched" against atelier's trust list. 33 predate
the ruling. `.github/workflows/floor.yml` 202-204 calls `signscan` with no `--accepted` and has no
input for a list; the changelog says "Adopter action. None. A child's floor passes no list." So
the flip, whose instructions SIGNING.md says "live in both workflows", turns those four red with
no exit. Two wording points belong here: `--accepted`'s help and the docstring say the list is
"resolved by the caller like the trust list" / "exactly as it passes the trust list", but a
child's trust list is atelier's at the pin and a child's accepted list could only be its own
file, in its own tree, a weaker home than its trust list has. (Separately, 2 children hold 12
unsigned machine-plane commits; not this delta's class.)
Criterion: lens 3; V3; the acceptance test's "nothing else, now or later" cuts both ways.
Whether the children's commits were put to the principal with the 28 is for act 2.
*Counsel:* put the 35 to him as the 28 were, before any child flips. Class: shown by count; it
bites at a child's flip, not at atelier's.

**SX5 — MODERATE — outside the delta, pre-existing: `signfleet` evaluates no child at HEAD.**
*Reproduced.*
`python3 tools/signfleet.py --check` → 25 children, 25 `skip` ("no floor.yml (or no SIGN_BOUNDARY
in it)"), "all 0 evaluated children would pass ✓", exit 0. It does print "25 not evaluated … not
a green result". Cause: all 25 children declare the boundary as a `sign-boundary:` input to the
called floor (13 with an id, 12 empty); `tools/signfleet.py` line 95 reads only the older
`SIGN_BOUNDARY:` form, as do its test fixtures. SIGNING.md § *Answering "would the flip pass?"*
names this tool as the check to run before the flip. It is not this delta's code, and I raise it
because it is what hides SX4. I found no board title naming it; it may be known elsewhere.
Criterion: GUARDS § *Fail noisy* (a scan that examined nothing must not pass for clean).
*Counsel:* a board item of its own. Class: issue (shown).

**SX6 — minor — the tests do not pin the list's sharpest properties.** *Reproduced (mutants).*
Five mutants of a scratch copy survive the five relevant test classes: **m4**, matching on the
first 12 hex of the id (the widening this brief names as the worst case; nothing pins exact
comparison, though one near-miss entry would); **m1**, a listed commit that verifies reads as
accepted (`test_a_listed_commit_that_verifies_is_just_good` builds a report by hand and never
calls `scan`); m2, the 64-hex form dropped; m17, the per-commit `=` lines and the list line not
printed; m19, `--json` exits 0 on a bad commit when a list is passed
(`test_json_exit_ignores_accepted_but_not_bad` holds no bad commit). And
`test_the_repo_list_is_well_formed` pins the count 29, not the 29 ids, and does not say the
count is a tripwire on a closed list. The code is right today. Criterion: REVIEW.md, tests are
reviewable as code; a narrowing is judged by whether a test reds when it stops holding.
*Counsel:* a near-miss test and a signed-and-listed test; pin the id set. Class: risk.

**SX7 — minor — an entry can hide inside what reads as one comment line.** *Reproduced.*
The parser splits with `str.splitlines()`, which also breaks on U+2028, U+2029, U+0085, form
feed, vertical tab, 0x1c and a lone carriage return. `# why` + any of those + an id is one line
to `git diff`, `grep` and a web diff, and an entry to `signscan`: in all seven probes the id's
commit was accepted, while the same text with a space was not. It needs a commit that verifies to
carry it, so it gets past a reader, not past the scan, and the entry count would move. The real
file is clean (LF only). Criterion: lens 4, input handling; CWE-345.
*Counsel:* refuse a list holding any control or separator character other than LF and CRLF.
Class: risk.

**SX8 — minor — an empty reason counts as a stated reason.** *Reproduced.*
`#` alone on the line above an id satisfies `load_accepted` (it tests `reason is None`, and the
shared grammar returns an empty string for a stanza of bare `#` lines). Claims 1 and 3 and
SIGNING.md say each entry is "under a stated reason" and that an unreasoned entry exits 2;
GUARDS line 247 defines reasoned as "a non-empty reason". The real list's reasons are full and
dated. Criterion: V1. *Counsel:* refuse an empty reason here. Class: issue (shown), small.

**SX9 — minor — the ruling as quoted accepts "the 28"; the list holds 29.** *From the delta's own
text; to be settled at reconcile.*
SIGNING.md quotes the pick and glosses "same" as "accept the 28 as past history". The 29th entry
is not a hosted-session commit: it is an unsigned merge by the house identity, six weeks older,
and the list says of it "Same board item and ruling". Nothing I may read in act 1 shows his words
reaching it. If the intent record shows he was asked about 29, this falls away; if not, one entry
rests on the author's reading. Criterion: the brief's A4; CLAUDE.md, ground everything.

**SX10 — note — an entry that excuses nothing is silent.** *Reproduced.*
An id of no object, a good commit's id, a 64-hex id in a SHA-1 repository and a mistyped id all
load and exit 0; only "N entr(ies) …, M excused" shows the gap, and an entry can land before the
commit it will excuse (D5). On atelier the two figures are equal today (29, 29).

**SX11 — note — an unreadable list exits 1 with a traceback, not 2.** *Reproduced.* The docstring
says every defect is a `SignscanError`. It still fails closed. `--accepted ""` runs as if no list
were named, which also fails closed.

**SX12 — note — the unsigned entry's line gives no reason for the failure.** *Reproduced.*
`= 0a949b4b4a36  accepted exception (line 48); verification said: ` and nothing after it, on
every run: `git verify-commit` prints nothing for an unsigned commit. The same blank predates the
delta on bad lines.

**SX13 — note — drift at HEAD, not the delta's.** Since `e48d6dad` (2026-12-15) GUARDS § *Fail
noisy* asks every guard for an "all accepted" headline and a `verdict` in `--json`; 16 scanners
use the shared helper and `signscan` does not, so its all-accepted run prints `✓ signscan: … 0
bad, 29 accepted` and its JSON has no `verdict`. The count is in the headline, so it does not
read as clean. And `ci.yml` line 55 still says "Everything after it must verify", 170 lines above
the comment that names 29 exceptions.

### Checked and not raised

- Full-id binding: SHA-1 second pre-images are not practical, and the 29 were not built by an
  attacker; no finding.
- `tools/README.md` names no flag for `signscan` and points at the docstring, which is current.
- The reason stanzas in `.signscanaccept` carry who ruled and when, which GUARDS § *Who, why,
  when* asks of exceptions; the tool does not require it, the author wrote it.
- The JSON key `signatures_verified` counts checked signatures, accepted and bad included; the
  docstring says so and the honest keys sit beside it.
- CRLF, lone CR, tabs, a missing final newline and a no-break space after an id are tolerated;
  none widens the list.
- Error text echoes the entry into the CI log; whoever can write the list in CI can write the
  workflow too.
- A rebase-and-merge is not named by the rule; it is disabled on the repository.

### Per-commit ledger

- `454f887d` (the delta): read body-free, through `coldsweep --commit`. Findings SX1 to SX4 and
  SX6 to SX12.
- `3ce924dd` (the pointer): subject only; it touches the board alone. No finding.
- `23af6cd4`, `5cbbc79a`, `b9d62291`, `9db509e2` (later commits on delta paths): subjects, and
  their effect on the files at HEAD; no body read. SX13 in part.
- Not a commit of the delta: `tools/signfleet.py` as it stands at HEAD. SX5.

### Not done, and why

- `/security-review`: NOT RUN (grounds under lens 4).
- A live proof of the server-plane limb of SX1: NOT RUN, it needs a write to GitHub.
- The census record line 438 points into: not opened in act 1 (left for act 2).
- The full `tools/` suite: not run; the brief asks for `test_signscan`, and the machine was
  loaded (load reached 57 during the two long scans). `BoundedMemory` was left out of the mutant
  runs because it does not touch the list.
- The cross-owner key sample stopped at 40 owners when GitHub's search returned a secondary rate
  limit.
- Children were read from the clones on this machine, at their checked-out HEADs, by count only.

### Follow-up checklist (nothing applied)

- [ ] SX1: decide the wording of the self-attestation paragraph in both homes.
- [ ] SX2: decide where a hosted session meets the rule, and whether merge commits stay enabled.
- [ ] SX3: decide the remedy for a post-ruling failing commit, and who grants it.
- [ ] SX4: decide the children's 35, before any child's flip.
- [ ] SX5: board item for `signfleet`'s boundary reader.
- [ ] SX6 to SX8: tests and two small refusals in `load_accepted`.
- [ ] SX9: settled or kept at reconcile.
- [ ] SX10 to SX13: notes; board at low priority or none.

### Spawn prompt, verbatim

Absolute paths are replaced by `<WORKTREE>` and `<REVIEW_LOG>`; the text is re-wrapped to this
file's width and its words are unchanged.

> You are the cold reviewer for one review pass in the atelier repo. Your instructions follow in
> full.
>
> **Who you are and what you review**
> - Item: `atelier:160/1890` (signscan accepts named commits by full id, and the hosted-session
>   hand-back rule in SIGNING.md).
> - Worktree: `<WORKTREE>`. Use absolute paths and `git -C "<WORKTREE>"` everywhere; never `cd`
>   (where the brief says to run tests "from tools/", run them as `nice -n 10 python3 -m unittest`
>   with the working directory set by a subshell-free method, e.g. `python3 -m unittest discover
>   -s "<WORKTREE>/tools" -p test_signscan.py`, or a `(cd ... && ...)` subshell if nothing else
>   works, and record which in your log). Double-quote every path you put in a shell command: a
>   path may hold a space.
> - Brief: `<WORKTREE>/docs/reviews/2026-11-29-1952-signscan-accepted-exceptions-cold.md`. Read it
>   in full first and follow it: its scope, lenses, assumptions A1–A5, re-run obligation, house
>   rules, deferred-reading bars and process. Use `docs/method/REVIEW.md` for the verdict shape
>   (rules 1–4, the standing checklist V1–V7, the lifecycle).
>
> **Start-up reading**
> Skip the repo's session-log step (`docs/sessions/`), whatever the repo's CLAUDE.md read order
> says: the log is on the barred list (REVIEW.md rule 2), and the brief says so too. If you meet
> any of it anyway, disclose what.
>
> **Provenance (put this in the verdict)**
> - Review tier: Fable (the principal-named review tier), checked at selection when you were
>   spawned with `model: "fable"`.
> - You were spawned by the per-pass orchestrator, headless Opus 5.5 session 971bc7a4, which was
>   started for this pass by drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb. The orchestrator
>   holds the context partition, commits the records, forms no finding and writes no severity.
>   Neither it nor the drain session wrote the brief or the delta.
> - Barred sessions (per the brief), none of which started or instructed you: `8a554ca5` and its
>   workers (the brief-writer), `9c5fa72c` with everything it started (the author), and `608d8123`
>   (whose measurement the rule rests on). Barred-set choice: the orchestrator took the brief's
>   barred set as written and added nothing.
> - The principal approved this pass as part of the weekly review drain: Mon 2026-12-28 ~00:10
>   NZDT, by typing the review run command with no further words, his standing form for ordering
>   the weekly drain.
> - Quote what the orchestrator told you, verbatim, in the verdict's provenance (REVIEW.md rule
>   4): this spawn prompt, the release message for act 2 and any resume message, so a reader can
>   check the orchestrator formed no finding. This repo is PUBLIC: quote them with each absolute
>   path replaced by a named placeholder (`<WORKTREE>` for the worktree, `<REVIEW_LOG>` for the
>   review log path, `<HELD_COPY>` for the held sibling's path, `<SCRATCHPAD>` for your
>   scratchpad), and say in the verdict that you did so. Attaching it as quoted text in the brief
>   file is fine.
>
> **The model you run as**
> State in the verdict's provenance the model you find yourself running as (exact id as you know
> it). If it is not Fable, stop at once, review nothing, and tell me so in your reply.
>
> **The partition**
> The brief's held-back sibling was removed on purpose. Never look for it in git history, other
> checkouts, scratchpads or temp directories. I release it to you only after your act 1 is
> committed.
>
> **The review log**
> A review earns trust only if its method can be checked, so keep a running log at
> `<REVIEW_LOG>` (one path per pass, outside the repo, so it survives a reboot; create the parent
> directory if it is missing). In it: each check and its result, with the exact command or file
> and line; each candidate finding with its evidence and the criterion that decides it; each
> point checked and not raised. Enough for a third party to re-run the method and reach the same
> verdict. No secrets or live captures in it. Keep the wording to checks and evidence. The log is
> private while the pass runs: until act 2 is saved no other session reads, edits or comments on
> it or steers the review (except on the principal's order or to stop harm). At the fold I append
> it verbatim to the review under "Review log (reviewer, verbatim; private while the pass ran,
> opened at the fold)" and delete the file, so write it knowing it will be published in a public
> repo (no home paths, no emails, no private repo names). If you are ever revived, read your own
> log first.
>
> **What you may write**
> Only the review log, and the brief file: act 1 below a `---` divider, an updated Status line,
> the file's own column width (about 100), absolute dates from `date -u`. Scratch repositories,
> scratch keys and mutated scratch copies go under your scratchpad only, and you delete scratch
> keys when done. Nothing else in the worktree.
>
> **Live systems**
> Read-only reads as the review needs them (e.g. `gh api` reads of commit signatures). A verb of
> unsure effect counts as a write. No live write of any kind: a check that needs one is NOT RUN,
> with the reason. Allowlist fields before printing, because provider reads can carry
> credentials, and leave no captures in scratch.
>
> **Load**
> Several review passes run at once on this machine. Check `uptime` before heavy lines. Run any
> test suite under `nice -n 10`, one suite at a time, single process (no parallel runners), and
> prefer the targeted tests a finding needs over the whole suite. One heavy process at a time,
> foreground, with a long timeout.
>
> **The whole review**
> Every part the brief and REVIEW.md ask for is done in full, in both acts: each file read whole
> where the brief says to read it, each re-run line run. No part is skipped, sampled or cut short
> to finish sooner. A part that truly cannot be done is named NOT DONE, with the reason, beside
> the verdict, never left for a reader to infer.
>
> **What you must not do**
> Commit or push (I commit). Open GUI apps. Print a secret. Write to a live system. Edit
> `allowed_signers`, `.signscanaccept` or CI in the worktree.
>
> **Public repo**
> Refer to orchestrators by session id only. Never write a private repo's name or path, an estate
> fact, an email address or a home path in anything that lands in the repo (the brief file and
> the log).
>
> **How to finish act 1**
> Write act 1 into the brief file per the brief's Process section, update its Status line, then
> reply to me with: the verdict line (PASS / PASS-WITH-FINDINGS / FAIL), the tally by severity,
> the brief's path, and the words "ACT 1 SAVED". Then wait: I commit act 1 and send you a release
> message with the held sibling's path. Act 2 (reconcile, per the brief) ends with your reply
> "ACT 2 SAVED". If a commit gate blocks act 1, I will send you the gate's message to fix your
> own text.
