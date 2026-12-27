# Cold review — `signscan` accepts named commits by full id, and the hosted-session hand-back rule (`160/1890`)

**Status: VERDICT WRITTEN (acts 1 and 2), 2026-12-27 UTC — Sound with findings
(PASS-WITH-FINDINGS): 0 MAJOR, 5 MODERATE, 4 minor, 5 note (one note formed at reconcile).
Nothing is decided or applied: every finding is the principal's (rule 3). The held sibling and
the review log are folded in by the orchestrator.**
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
deliberate second act, after act 1 is committed, and disclose when. (Pass run: it is folded
verbatim below the verdict, under *Deferred sibling, folded below the verdict*.)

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

### Reconcile (act 2, written 2026-12-27 UTC, after act 1 was committed as `65b6f5e0`)

**Overall, restated: Sound with findings** (PASS-WITH-FINDINGS). **0 MAJOR · 5 MODERATE · 4 minor ·
5 note.** No act-1 finding is withdrawn and no severity changed. One note, SX14, was formed at
reconcile. Act-1 text above is as committed; nothing in it was revised.

#### Provenance of this act

- Before opening anything I checked that act 1 was committed as written: `git log --oneline -1` →
  `65b6f5e0`, HEAD = `origin/main`, `git diff 65b6f5e0 -- <this file>` empty.
- The held sibling was opened for the first time at 17:06 UTC, at `<HELD_COPY>`, after that check.
- The orchestrator's release message, verbatim, with the one absolute path replaced by
  `<HELD_COPY>` and the text re-wrapped to this file's width:

  > Act 2 is released: your act 1 is committed and landed on main as 65b6f5e0, unrevised. You may
  > now read the held sibling, the one file at `<HELD_COPY>`, plus the barred records the brief's
  > Phase 2 opens (the intent record, the commits' message bodies, the item, prior verdicts and the
  > session log as the brief allows). Do the brief's Phase 2 in full: append `### Reconcile`
  > beneath your verdict, with per-finding notes against the sibling's questions and the author's
  > account, any finding formed at reconcile marked as such, and the overall line restated. Never
  > revise act-1 text. Do not fold the sibling's text in yourself: I fold it verbatim below the
  > verdict and append your review log after you finish, so leave the log at its path and keep it
  > current. Update the Status line. This release message goes into your provenance verbatim, with
  > each absolute path replaced by a named placeholder (`<HELD_COPY>` for the held sibling's
  > path). The rules from your spawn prompt still hold: write only the brief file and your log, no
  > commit or push, no live write. Reply "ACT 2 SAVED" with the restated overall line and tally
  > when done.

  It carries no question about the delta and no pointer to a finding. No resume message was sent.
- **Opened in act 2:** the sibling, whole; the intent record `115/520`, whole; the item
  `160/1890`, whole; the message bodies of `454f887d` and `3ce924dd`; the session-log entries for
  the finding and the build (`docs/sessions/2026-11-23-1354-…` lines 60-68 and 86-116,
  `2026-11-27-0250-…` lines 25-40); the census finding act 1 left closed (lines 432-452, and row
  SGN13); and, for earlier answers the ask should name, parts of two prior verdicts
  (`docs/reviews/2026-07-12-signing-doctrine.md`, finding G7;
  `docs/reviews/2026-10-17-0955-adr-0008-boundary-amendment-cold.md`, findings BY1 to BY8 by
  heading, BY1 in full) and board item `020/040`.
- **Wide sweeps, disclosed:** `coldsweep --include-barred` was run in act 2 only, for the delta's
  terms and for `signfleet`, `sign-boundary` and `self-attest`.
- **Not read:** the bodies of the four later commits on delta paths, which are outside the delta.

#### The sibling's facts

- **F1** (the list is read from the tested commit; claim 5 is about a commit not naming itself):
  what act 1 found as M1 and SX1.
- **F2** (the web-flow test runs before the accepted check, on an address the committer sets):
  probe D4, SX1.
- **F3** (accepted is subtracted from good; `signatures_verified` keeps its old meaning): M6,
  confirmed; listed under *Checked and not raised*.
- **F4** (the cut-off date is prose only): act 1 leaned on this in SX3 and SX6 without stating it.
  Stated now as SX14.

#### The sibling's questions

- **Q1** (A, unsigned, then B, house-signed, adds A; is A accepted; does the server plane or
  branch protection close it; is that stated): yes, A is accepted (D1). Neither closes it: the
  server plane has nothing to say about a machine-signed B, and the `main` ruleset asks only for
  a signature GitHub verifies. It is not stated; the texts say the opposite. SX1.
- **Q2** (a merge that brings in a foreign-signed branch and edits the list in the merge
  itself): **not probed in act 1; probed now.** A merge signed by the trusted key that keeps two
  foreign-signed commits and adds their ids in the merge passes in blocking mode (`2 good, 0 bad,
  2 accepted`, exit 0). Unsigned, it fails on the merge alone (exit 1). Unsigned with the
  committer address forged to the web-flow address, `signscan` exits 0 (`1 good, 0 bad, 2
  accepted, 1 deferred`). This is the one-step way round "a merge that keeps the hosted session's
  own commits … is not a landing": keep them and list them. It adds weight to SX1 and SX3 and
  changes neither severity, since D1 and D4 already showed both halves.
- **Q3** (does the GitHub plane judge a forged web-flow commit correctly; does the list change
  that path): the list does change it (D4, Q2c): a forged deferral can now alter the verdict on
  other commits. Whether the API calls such a commit unverified I could not show live (NOT RUN:
  it needs a push). The nearest evidence is that the API reports the unsigned merge `0a949b4b` as
  `false unsigned`, and that today's step only warns on that answer.
- **Q4** (should the cut-off be enforced): SX14 below.
- **Q5** (does `commit_range` always yield lowercase full ids, SHA-1 and SHA-256): yes.
  `git rev-list` prints the full id; a SHA-256 full id matched its entry; `--rev` by a short id
  resolved to the full id and matched. A valid entry cannot silently miss; a mistyped one leaves
  its commit bad, which is loud once the scan blocks.
- **Q6** (does one stanza reason every id under it; is an id inside a comment or after `#` ever
  read): one stanza reasons the whole run (three entries under one comment); an id after `#` on a
  reasoned line is not read (probed now); an id in a comment line is not read, **except** behind
  one of seven non-LF separators (SX7).
- **Q7** (could a child excuse a commit of its own by sharing an id, or run atelier's list by
  accident): not by id (an id of no object excuses nothing). By accident, yes and harmlessly: the
  help text tells a caller to resolve the list "like the trust list", which for a child is
  atelier's at the pin; atelier's 29 ids would load and excuse nothing, silently (SX4's wording
  limb, SX10).
- **Q8** (is an entry for a commit that now verifies reported): no. Only "N entr(ies) …, M
  excused" shows it. SX10.
- **Q9** (is the hand-back rule wired into anything that starts hosted sessions): no. Checked
  again in act 2 across `skills/`, the instruments' docs and the child `CLAUDE.md` template for a
  never-land-on-main line or a cloud flag: none. SX2.
- **Q10** (is "a GitHub squash, which the server plane verifies" true as built; does a squash
  carry the vendor identity as author): the first half is true as built: the one squash on
  `main` since the ruling (`146547f5`) is committed by GitHub and reads `verified: true, valid`.
  On the second half, neither plane reads the author, so an author identity cannot fail either;
  not a finding. What act 1 raised stands: the plane cannot tell who asked for the squash (SX2).

Seven of the ten were answered by act 1's own probes before the sibling was opened; Q2, Q4 and
the author half of Q10 were not, and are answered above.

#### The author's account

The done note on `115/520`, its three answers, both commit bodies and the 2026-11-27 log entry
make no claim the delta's own text does not make, so claims 1 to 8 as tested in act 1 cover them.
Three points from the record bear on findings:

- **Its worst-failure answer** names "a prefix, a parse quirk, or a later commit treated as
  listed". Act 1 found the first unpinned by any test (SX6, mutant m4), an instance of the second
  (SX7), and the third working as designed for any commit that verifies (SX1, D1). The author
  named the right risks; the build closes the first in code, not in tests.
- **Its floor answer** says the tests use throwaway unsigned repositories. That is why mutant m1
  survives: no test holds a signed commit that is also listed (SX6).
- **The record does not mention children.** The measurement it holds is of atelier's `main`
  (29 bad), and nothing in `115/520` shows the 35 commits in four children being put to the
  principal beside the 28. SX4 stands as written.

The build note asked for "the 2026-10-17/18 range" to be recorded; the author recorded 28 ids
instead of a range, which is the narrower reading and the better one.

#### Earlier answers already on the board (for the ask; rule 3)

- **G7, 2026-07-12 signing review:** the residual SX1 cites ("repo-write compromise self-attests;
  branch protection compensates") was put there by that pass. SX1 asks that the new section stop
  contradicting it.
- **BY1, 2026-10-17 pass on ADR 0008's amendment (MAJOR there), and BY3:** that pass showed live
  that the `main` ruleset passed the hosted key (`911827f`) and a web-minted merge (`0aff4d8`),
  and concluded that a holder of the owner credential needs no signing key. BY3 is why SIGNING.md
  135-146 now says the ruleset's predicate is weaker than the floor's. So the server-plane limb
  of SX1 and the platform limb of SX2 **repeat BY1 in part**, and what act 1 called a risk there
  was observed live by that pass. What is new: the delta's text, written about six weeks after BY1,
  rests "not a self-attestation hole" on that same plane, and the list is a new thing that plane
  can write.
- **`020/040`:** thirteen scanners took the honest-verdict headline on 2026-12-14; `signscan` is
  neither among them nor named as left out. SX13 stands as a note.
- **SX5:** no record found, by sweep, that `signfleet` does not read the `sign-boundary` input.
  Census row SGN13 (2026-11-23) still gives `SIGN_BOUNDARY` in the child's `floor.yml` as the
  boundary's home and says `signfleet` reads it for every child.
- **SX4:** no board item or log entry records hosted-session commits in a child failing the
  machine plane.

#### Per-finding notes

- **SX1 — stands, MODERATE.** Anticipated by F1, F2, Q1, Q2 and Q3. Strengthened: Q2a to Q2c; and
  its server-plane limb is no longer only reasoned (BY1 observed it). Not raised to MAJOR: the
  exposure predates the delta and is recorded twice already (G7, BY1); the defect here is the
  sentence.
- **SX2 — stands, MODERATE.** Anticipated by Q9 and half of Q10. Its platform limb repeats BY1.
- **SX3 — stands, MODERATE.** Not anticipated as a whole; F4 and Q4 touch its edge. Q2a is the
  path a session under pressure would take.
- **SX4 — stands, MODERATE.** Not anticipated (Q7 asks about a child copying atelier's list, not
  about children's own hosted commits). The record confirms it was not put to the principal.
- **SX5 — stands, MODERATE, outside the delta.** Not anticipated. No earlier record found.
- **SX6 — stands, minor.** Not anticipated by a question; the author's own floor answer explains
  it.
- **SX7 — stands, minor.** Q6 asks the question; the sibling does not have the answer.
- **SX8 — stands, minor.** Not anticipated.
- **SX9 — stands, minor, with its source corrected.** In the record, his pick and its option
  text speak of the 28; "(and the unsigned 2026-09-16 merge)" first appears in the recording
  session's build note (608d8123), beside words that are not his. The record's own finding gives
  the figure 29 and names the unsigned merge, so he may well have meant it; the record does not
  show him saying so. The author built what the note asked, so this is not the author's reading,
  as act 1 guessed it might be. One confirming line from him would close it.
- **SX10 — stands, note.** Anticipated by Q8.
- **SX11, SX12 — stand, notes.** Not anticipated.
- **SX13 — stands, note.** `020/040` confirms `signscan` was not in the sibling set.

**SX14 — note — formed at reconcile (from F4 and Q4): the list's cut-off is prose, and a date
check would not be the way to give it teeth.** *Reproduced.*
Nothing in `load_accepted` reads a date: atelier's list with a 30th entry for a commit made
minutes ago loads as 30 entries. The only tripwire on "No new entry for work made after
2026-11-23" is the test's count of 29 (SX6). On Q4's proposal: a committer date is the
committer's to set (SIGNING.md § *Key handling* says so of the verify time), so a date rule would
stop an honest slip and nothing else, and it would turn SX3's missing remedy into a hard stop
with no way out. *Counsel:* pin the 29 ids in the test and say there that the set is closed on
the principal's word; decide SX3's remedy first. Class: risk.

#### What act 1 missed or got wrong

- Q2's merge shape was not probed until the sibling asked.
- F4 was used but not stated (now SX14).
- SX1 called the server-plane limb a risk; an earlier verdict had already shown it live.
- SX9 guessed the 29th entry might rest on the author's reading; it rests on the recording
  session's note.

#### Not done in act 2

- A live answer to Q3 (the API's verdict on a forged web-flow commit): NOT RUN, it needs a push.
- The bodies of the four later commits on delta paths: not read; outside the delta.
- Prior verdicts were read only where a sweep showed they bear on a finding (two files, in part).

#### Follow-up checklist, as it stands after reconcile (nothing applied)

- [ ] SX1: reword the self-attestation paragraph in `tools/signscan.py` and SIGNING.md; the ask
      names G7 and BY1.
- [ ] SX2: where a hosted session meets the rule; whether merge commits stay enabled.
- [ ] SX3: the remedy for a failing commit after the ruling, and who grants it; what a hand-back
      branch's run should read once the scan blocks.
- [ ] SX4: the children's 35 commits, put to the principal before any child flips.
- [ ] SX5: a board item for `signfleet`'s boundary reader (outside this delta).
- [ ] SX6, SX14: a near-miss test, a signed-and-listed test, the id set pinned.
- [ ] SX7, SX8: two refusals in `load_accepted`.
- [ ] SX9: one confirming line on the 29th entry.
- [ ] SX10 to SX13: notes.

---

# Deferred sibling, folded below the verdict (orchestrator, 2026-12-27)

The text below is the brief-writer's held sibling,
`atelier--2026-11-29-1952-signscan-accepted-exceptions-cold.deferred.md`, copied verbatim. It
was written with the brief on 2026-11-29, held outside the repo and never committed, and released
to the reviewer only after act 1 was committed as `65b6f5e0`. The reviewer's act 2 above
reconciles against it. The orchestrator (session 971bc7a4, started by drain session
6c31d9bd-5900-4cce-9a86-bbf09fc0defb) did not read it before this fold, formed no finding from
it and changed none of its words.

# Deferred — seeded questions and facts for `2026-11-29-1952-signscan-accepted-exceptions-cold` (`160/1890`)

Open only after your act-1 findings are committed. Written by a subagent worker (Opus 5.5) of
headless brief-writer session 8a554ca5, 2026-11-29 UTC, at `78bf586e`. These are the brief-writer's
attack angles: a floor, never a fence. Each is a lead to reconcile against, not a finding.

## Facts the brief-writer observed (4)

F1. `scan` loads the list from the path the caller passes, and `ci.yml` passes `.signscanaccept`
    from the checkout of the tested commit. The docstring's self-attestation argument (claim 5) is
    about the commit that adds an entry not being able to name itself.
F2. The web-flow committer test (`committer_email(...) == web_flow_email` → deferred to the GitHub
    plane, never machine-verified) runs before the accepted check and is unchanged by the delta;
    the committer email is set by whoever makes the commit.
F3. `_counts` and `render_human` subtract accepted from the machine total to get good; the
    `--json` keeps `signatures_verified` with its old meaning and adds `signatures_accepted`.
F4. `.signscanaccept`'s header says "No new entry for work made after 2026-11-23"; nothing in the
    code reads a date, so that rule is prose only.

## Seeded questions (10)

Q1. A2, the main one: on a branch (or PR) holding commit A, unsigned, then commit B, signed by the
    house key, which adds A's full id to `.signscanaccept`, CI tests B and reads the list from B.
    Is A accepted? If so, claim 5's "the list grows only through a commit that verifies" is true of
    B and still lets A in. Does the GitHub-server plane, or branch protection, close it, and is that
    stated?
Q2. The same with a merge: a merge commit that brings in a foreign-signed side branch and edits the
    list in the merge itself.
Q3. F2: a commit with a forged web-flow committer email is deferred, never machine-checked. Does the
    GitHub plane then judge it correctly, and does the accepted list change anything about that path?
Q4. F4: should the cut-off date be enforced (an entry whose commit's date is after 2026-11-23 is
    malformed), since the ruling says the list holds past history only?
Q5. Case and form: uppercase hex is refused (by `_FULL_OID_RE`) — good; but does `commit_range`
    always yield lowercase full ids, in both SHA-1 and SHA-256 repositories, so a valid entry can
    never silently miss?
Q6. `read_reasoned_lines`: does a reason stanza above a group of ids reason every id under it, or
    only the first? Is an id inside a comment, or after `#` on a reasoned line, ever read as an
    entry?
Q7. Claim 2's grounds: a full id binds one commit, but `--accepted` excuses that commit on every
    range, in every repository that runs with the same file. Could a child that copies atelier's CI
    and list excuse a commit in its own history that shares an id (it cannot by hash; confirm) or
    run atelier's list by accident?
Q8. Is a list entry for a commit that now verifies (claim 4, "simply good") reported anywhere, so a
    stale entry is noticed and removed?
Q9. Is the hand-back rule (claim 7) wired into anything that starts hosted sessions (a skill, a
    prompt, a setting), or only into `SIGNING.md`? A rule a hosted session never reads cannot be
    followed.
Q10. Is "a GitHub squash, which the server plane verifies" true of the server plane as built, and
     does a squash of a hosted session's PR carry the vendor identity as author into `main`?

---

# Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

The reviewer's running log of checks and evidence, kept outside the repo while the pass ran and
read by no other session until act 2 was saved. Appended here verbatim by the orchestrator, with
one form-only fix the commit gate needed: a `linkscan` allow marker (an HTML comment) at the end
of the line that starts "Second sweep, same exclusions", whose search pattern, split across a
line wrap, reads to `linkscan` as two links. No word of the log was changed.

# Review log — atelier 160/1890 (signscan accepted exceptions), cold pass

Reviewer: claude-fable-5-2 (Fable 5.2), spawned by per-pass orchestrator 971bc7a4.
Worktree: `<WORKTREE>`; log: `<REVIEW_LOG>`; scratch: `<SCRATCHPAD>`.
All times UTC from `date -u`. Commands are run with absolute paths (shown here relative to
`<WORKTREE>`); no `cd`.

## Start-up (2026-12-27 16:24 UTC)

- `date -u` -> Sun Dec 27 16:24:38 UTC 2026. `uptime` -> load 10.83 9.40 10.77 (heavy; other
  passes share the machine).
- `git status --short` -> clean. HEAD `ae1bed15` (subject: board claim for this pass).
- Read whole: the brief (289 lines); `docs/method/REVIEW.md` (1139 lines, whole).
- Session-log step skipped (rule 2). Not opened: `docs/sessions/`, any prior verdict, any
  `160-` item body, the `115/520` record, commit bodies.
- Exposure met at start-up: the harness loaded the repo's `CLAUDE.md` and user-level
  instruction files (private context, carried nowhere here); the harness's git snapshot showed
  five recent commit subjects (three board claims, two "fold the verdict" subjects for other
  items, 160/2150 and 160/2170). No account of this delta in them.
- Verdict words: REVIEW.md lifecycle step 3 (from 2026-12-13) uses Sound / Sound with findings /
  Not ready to use; the brief (2026-11-29) and the spawn prompt ask for PASS /
  PASS-WITH-FINDINGS / FAIL. I will give both.

## Floor: the tree holds the delta (16:27 UTC)

- `git merge-base --is-ancestor 3ce924dd HEAD; echo $?` -> 0.
- `git log --format='%h %ad %s' --date=short 3d3ded90..3ce924dd -- <5 delta paths>` -> one commit,
  `454f887d 2026-11-27 signscan: accept the 29 hosted-session and unsigned-merge commits by full id`.
- `python3 tools/coldsweep.py --root <WORKTREE> --commit 454f887d` -> subject, stat, diff of 5
  files (323 insertions, 20 deletions); body not printed; 2 board-store files left out
  (`docs/ROADMAP.md`, the `115/520` item); 0 rule-2 files touched. Diff read whole (548 lines).
- The brief's "since the pin" line is stale: it names `23af6cd4` alone. At my HEAD (`ae1bed15`)
  `git log 3ce924dd..HEAD -- <path>` gives, per path:
  - `tools/signscan.py`: `5cbbc79a` (12-14), `b9d62291` (12-14, merge PR 169), `9db509e2` (12-21).
  - `tools/test_signscan.py`: `b9d62291`, `9db509e2`.
  - `.signscanaccept`: none. `allowed_signers`: none.
  - `.github/workflows/ci.yml`: `23af6cd4` (11-28), `b9d62291`.
  - `docs/method/SIGNING.md`: `9db509e2`.
  - `tools/allowmarker.py` (the list's parser, not a delta path): 8 commits, 11-28 to 12-21.
  Consequence for method: the delta is judged as landed (`454f887d`), and its live behaviour and
  its mirrors are judged at HEAD, where later commits have changed the engine round it. Subjects
  only were read for those commits; their bodies are barred like any other.

## My own load-bearing assumptions (named before deeper reading; lens 1)

Formed from the diff alone, before reading the parser, the gh-plane step or any sibling doc.

- M1. Whoever can write `.signscanaccept` at the tested commit is trusted to excuse a commit. The
  list is read from the tree under test, so this equals "whoever can produce a tip commit that
  passes on either plane".
- M2. "Passes on its own plane" is as strong for the GitHub-server plane as for the machine key:
  a server-signed commit that adds an entry was made by someone the house trusts.
- M3. The parser (`allowmarker.read_reasoned_lines`) hands `load_accepted` every non-comment line,
  and never drops, merges or rewrites one so that a malformed list reads as a smaller valid one.
- M4. The 29 ids are the ruling's commits: 28 hosted-session commits and one unsigned merge, and
  the ruling's words cover the merge as well as the 28.
- M5. The scanned range is fixed by the caller (boundary, HEAD), and nothing the tested commit
  holds can shrink it or route a commit off the machine plane.
- M6. An "accepted" figure cannot be mistaken for a pass, at the flip or before it (V1, GUARDS).
- M7. The hand-back rule reaches the sessions it binds: a hosted session reads it, and something
  other than its good will notices when it is not followed.
- M8. The delta's mirrors (tools README, child template CI, skills that start hosted sessions)
  say the same thing as SIGNING.md at HEAD.

## Reading (16:27 to 16:45 UTC)

Read whole at HEAD: `tools/signscan.py` (432 lines), `docs/method/SIGNING.md` (321),
`.github/workflows/ci.yml` (243), `.signscanaccept` (48, through the diff; unchanged since),
`tools/test_signscan.py` (459). Read in part: `tools/allowmarker.py` lines 384-485 (the reason
grammar: `reasoned_parts_from_text`, `read_reasoned_lines`) at HEAD and the same function at
`454f887d` (`git show 454f887d:tools/allowmarker.py`, same grammar); `.github/workflows/floor.yml`
lines 150-240 (the child workflow's signature steps); `tools/signfleet.py` lines 150-230;
`tools/README.md` lines 3350-3400; `CHANGELOG.md` lines 1520-1540.

- `diff` of the `AcceptedExceptions` test class at `454f887d` against HEAD -> identical.
- `git diff 454f887d HEAD -- tools/signscan.py`: `load_accepted` and the accept branch
  (`if not ok and sha in excused`) unchanged; the changes are the thread pool, `env`, the forced
  `gpg.ssh.program=ssh-keygen` and `--json-out`.

## Re-run ledger (V2)

1. `(cd <WORKTREE>/tools && nice -n 10 python3 -m unittest test_signscan)` (a subshell; the
   brief's line is from `tools/`) -> `Ran 29 tests in 59.479s`, `OK`. The brief saw 27 on
   2026-11-29; two tests were added by later commits (`test_the_written_report_is_the_printed_one`,
   `test_a_signing_only_program_does_not_read_as_a_bad_signature`). 16:29 UTC, load 12.8.
2. `nice -n 10 python3 tools/signscan.py --selftest` -> `selftest OK — fixture verifies, tampering
   rejected`, exit 0.
3. `nice -n 10 python3 tools/signscan.py --repo <WORKTREE> --allowed-signers allowed_signers
   --boundary 450b10d --warn --json-out <SCRATCHPAD>/scan_nolist.json` -> exit 0;
   `3516 good, 29 bad, 0 accepted, 74 deferred (github plane) over 3619 commit(s) — WARN`;
   coverage `3545 signature(s) checked (3516 good · 29 bad · 0 accepted)`. 28 lines say
   `No principal matched.`; the 29th (`0a949b4b4a36`) has an empty detail. 94 s.
4. Same with `--accepted .signscanaccept`, no `--warn`, `--json-out <SCRATCHPAD>/scan_list.json`
   -> exit 0; `3516 good, 0 bad, 29 accepted, 74 deferred`; `accepted-exception list: 29
   entr(ies) …, 29 excused a failure in this range`. 89 s. Load reached 57 during the pair
   (the tool runs 8 readers); later heavy lines were spaced.
   HEAD = `origin/main` = `ae1bed15` (`rev-list --count` both ways = 0), so this is `main`.

Claim 8 reproduces at HEAD on the bad and accepted figures (29 -> 0 bad, 29 accepted, exit 0).

## A4 measurements (16:36 to 16:41 UTC)

- Set comparison from the two JSON reports (python, in scratch): bad set without the list (29) ==
  ids in `.signscanaccept` (29 unique) == accepted set with the list (29); bad with the list = 0.
  So every listed id is on `main`, fails the machine plane, and no other commit in
  `450b10d..HEAD` fails it.
- Per listed id, `git show -s --format='%h %cd c=%cn a=%an p=%p'` with `TZ=UTC`: 28 have
  committer name `Claude`, SSH-signed, committer dates 2026-10-17T23:26Z to 2026-10-18T03:16Z
  (27 single-parent, one two-parent merge, `9e9260b0`); 1 (`0a949b4b`) has the house committer
  name, no signature header, two parents, 2026-09-16T07:28Z.
- `git log 450b10d..origin/main --format=%cn | sort | uniq -c`: 28 `Claude`, 74 `GitHub`, 3517
  house name. So the list holds every commit by the hosted committer in range, and no other.
- `git log origin/main --since=2026-11-23 --format=%cn | sort | uniq -c`: 2 `GitHub`, 1061 house
  name. No hosted-committer commit on `main` since the ruling's date.
- GitHub read (`gh api repos/<owner>/<repo>/commits/<sha> --jq '[.commit.verification.verified,
  .commit.verification.reason]'` over the 29): 28 x `true valid`, 1 x `false unsigned`.
- `gh api repos/<owner>/<repo> --jq '{allow_merge_commit, allow_squash_merge,
  allow_rebase_merge}'` -> merge commit true, squash true, rebase false.
- `gh api repos/<owner>/<repo>/rulesets` and the one ruleset by id, fields allowlisted (rule
  types, status-check contexts, merge methods, bypass count): one active ruleset on the default
  branch with three rules, `deletion`, `non_fast_forward`, `required_signatures`; no
  `pull_request` rule, no required status check, 0 bypass actors.
- `gh pr list --state all --json number,mergedAt,headRefName` filtered to hosted-style head
  names: PRs 118 and 119, merged 2026-10-17T23:34Z and 2026-10-18T03:25Z; `gh pr view` shows each
  merged by the same account that opened it, through a merge commit (not a squash).

## Sweeps (lens 3; V3, V4, V5)

- The brief's sweep, as given: `python3 tools/coldsweep.py --root <WORKTREE> --also-exclude
  docs/roadmap/160-doctrine-review-owed --also-exclude docs/roadmap/115-…/520-….md
  "signscanaccept|--accepted|load_accepted|hosted session|hands its work back"` -> 28 hits over
  953 files (1196 excluded as barred). Hits in: `ci.yml`, `.signscanaccept`, `CHANGELOG.md`
  (1528-1534), `SIGNING.md`, `tools/signscan.py`, `tools/test_signscan.py`, and one line of a
  census record (`docs/method/census/2026-11-23-1651-…`, line 438, shown truncated). No hit in
  `CLAUDE.md`, `ADOPT.md`, `AUTONOMY.md`, `CONCURRENCY.md`, `PROPAGATION.md`, `tools/README.md`,
  `skills/`, `docs/build/templates/`, `.github/workflows/floor.yml`, `tools/signfleet.py`.
  The census record is not on the barred list; it looked like the measurement the ruling was put
  with, so I did not open it in act 1 (deferred to act 2 with the intent record). Exposure: that
  one truncated line, which says SIGNING.md had no stance on hosted-session commits and gives 29.
- Second sweep, same exclusions, `-i "hosted[- ](agent|session|run)|cloud[- ](agent|session)s?| <!-- linkscan:allow:missing-file: a search pattern in a code span the line wrap splits, not a link; marker added at the fold -->
  claude code on the web|remote session"` -> 40 hits; the hand-back rule appears nowhere but
  `SIGNING.md` and the list header. Board titles met in the output (titles and a few body lines
  of board items outside the barred set: `115/350`, `115/360`, `115/410`, `020/470`, `180/070`,
  `320/660`, `320/970`, `470/020`): they say cloud sessions have run on atelier and on children
  since 2026-10-17. Nothing in them gives an account of this delta.
- Third sweep, same exclusions, `-i "must verify|every commit.{0,40}(signed|verif)|after the
  (adoption )?boundary|signature verification|verify-commit"` -> `ci.yml` line 55 says
  "Everything after it must verify" (the list's 29 exceptions are named 170 lines lower);
  `floor.yml` (child workflow) calls `signscan` with no `--accepted`; nothing else restates the
  rule.
- `grep -n "SIGNING\|signed\|sign " CLAUDE.md ADOPT.md docs/method/AUTONOMY.md
  docs/method/CONCURRENCY.md docs/method/00-APEX.md README.md` -> no line names SIGNING.md or
  the hand-back rule. `CLAUDE.md` § Autonomy grants "commit + push + manage PRs at discretion"
  and its read order ends "Read the rest of `docs/method/` on demand".
- `tools/README.md` 3354-3362: the signscan entry says "Each module's docstring is its full
  manual" and names no flag. Not raised: it defers to the docstring, which carries the list.
- `CHANGELOG.md` 1528-1534: matches the delta; "Adopter action. None. A child's floor passes no
  list."
- `python3 tools/checklist.py --brief <brief> --commit 454f887d` -> 7 shared lines, 0 local
  (`.atelier-floor.json` declares none), 4 sections from the brief.
- `docs/method/GUARDS.md` read at 240-262, 401-434, 590-668. Line 247: "Reasoned" is "a non-empty
  reason". § Fail noisy (bullet landed `e48d6dad`, 2026-12-15, found with `git log -S"gives an
  honest final verdict"`): every guard gives an "all accepted" headline and a `verdict` in
  `--json`. `grep -ln "report.verdict\|accepted_head\|pass_head" tools/*.py` -> 16 scanners;
  `signscan.py` is not among them.

## Scratch probes (lens 2 and 4), 16:38 to 16:52 UTC

All under `<SCRATCHPAD>/probe`, with `GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null`.
Two scratch ed25519 keys, no passphrase (k1 trusted in a scratch `trust` file, k2 not). git
2.50.1. The house key was never used or read. Repo `r1`: C1 signed k1, C2 unsigned, C3 signed
k2, C4 signed k1. Baseline, blocking, no list -> `2 good, 2 bad`, exit 1.

Grammar (`probe1.py`, each list passed with `--accepted`, `--warn` unless said):

| list content | exit | good/bad/accepted | entries, excused |
|---|---|---|---|
| stanza reason + C2 | 0 | 2/1/1 | 1, 1 |
| C2 + C3 (blocking) | 0 | 2/0/2 | 2, 2 |
| C2 only (blocking) | 1 | 2/1/1 | 1, 1 |
| bare id, no reason | 2 | | |
| reason, blank line, id | 2 | | |
| `id  # why`; `id#why` | 0 | 2/1/1 | |
| `id #` (empty), no stanza; `id #   ` | 2 | | |
| **`#` alone above the id; `#   ` above the id** | **0** | **2/1/1** | 1, 1 |
| uppercase; mixed case | 2 | | |
| leading spaces; tab + trailing spaces; CRLF; lone CR; no final newline; NBSP after id | 0 | 2/1/1 | |
| zero-width space after id; UTF-8 BOM (before stanza, before id); UTF-16; NUL; bad UTF-8 byte | 2 | | |
| 12 hex; 39 hex; 41 hex; second field; `a..b`; two ids; comma list; glob; `HEAD` | 2 | | |
| duplicate (plain; second with trailing reason) | 2 | | |
| conflict markers | 2 | | |
| empty file; comments only; commented-out id | 0 | 2/2/0 | 0, 0 |
| 64-hex in this SHA-1 repo; id of no object; a good commit's id | 0 | 2/2/0 | 1, 0 |
| `--rev C2` listed, blocking; by short id | 0 | 0/0/1 | |
| `--rev C3` unlisted, blocking | 1 | 0/1/0 | |
| near-miss: C3 with its last hex digit changed, `--rev C3` | 1 | 0/1/0 | |
| **`# why` + U+2028 + C3** (also U+2029, U+0085, 0x0c, 0x0b, 0x1c, lone 0x0d), blocking | 1 | **2/1/1 (C3 accepted)** | 1, 1 |
| control: `# why <C3>` on one plain line, blocking | 1 | 2/2/0 | 0, 0 |

- Error text checked for six malformed cases: each names file and line and the reason; exit 2.
  Missing file -> "accepted-exception file not found", exit 2. A directory -> same, exit 2.
  A file with mode 000 -> Python traceback (`PermissionError`), **exit 1**. `--accepted ""` ->
  runs as if no list was named, exit 0 under `--warn` with both commits bad.
- The real `.signscanaccept`: 2457 bytes, 48 LF, no other control byte, 2 non-ASCII bytes (one
  section sign in line 2); `str.splitlines()` equals a split on LF. No hidden entry.
- SHA-256 repo (`git init --object-format=sha256`): a 64-hex entry excuses its commit; the first
  40 hex of that id loads as well-formed and excuses nothing.

A list edited in the range it excuses (in-tree `allowed_signers` and `.signscanaccept`, scanned
as atelier's CI does, from the repo root, blocking):

- D1: X unsigned, then L signed by the trusted key adds X's id -> at X exit 1; at L `2 good,
  0 bad, 1 accepted`, exit 0.
- D2: L unsigned adds X -> `1 good, 1 bad, 1 accepted`, exit 1 (the adding commit is bad).
- D3: L signed by the untrusted key adds X's id and its own key to the in-tree trust list ->
  `2 good, 0 bad, 1 accepted`, exit 0.
- D3b: no list at all; X and L signed by the untrusted key, L adds the key to the in-tree trust
  list -> `3 good, 0 bad`, exit 0. (The same route without the delta.)
- D4: L unsigned, committer address set to GitHub's web-flow address, adds X ->
  `1 good, 0 bad, 1 accepted, 1 deferred`, exit 0 from `signscan`.
- D5: L (trusted) lists X's id while X is on a side branch -> `1 entr(ies) …, 0 excused`, exit 0;
  a later trusted merge brings X in -> `3 good, 0 bad, 1 accepted`, exit 0.

Hand-back routes (branch `hosted` holds two commits signed by the untrusted key):

- cherry-pick of both, signed by the trusted key -> `3 good, 0 bad`, exit 0.
- `merge --squash` + one trusted signed commit -> `2 good, 0 bad`, exit 0.
- trusted signed `merge --no-ff` -> `2 good, 2 bad`, exit 1. Fast-forward -> `1 good, 2 bad`,
  exit 1. The `hosted` branch itself, scanned as a push to it would be -> `1 good, 2 bad`, exit 1.

Mutants (`mutate.py`, a scratch copy of `tools/` plus the list; per mutant
`python3 -m unittest test_signscan.AcceptedExceptions test_signscan.CoverageLine
test_signscan.Reporting test_signscan.Planes test_signscan.Range`; `BoundedMemory` left out as
it does not touch the list):

- SURVIVED: m1 (`if sha in excused`: a listed commit that verifies reads as accepted); m2 (the
  64-hex form dropped from the pattern); m4 (match on the first 12 hex of the id); m17 (the
  per-commit `=` lines and the list line not printed); m19 (`--json` returns 0 on a bad commit
  when a list is passed).
- KILLED: m5 committer-wide and m6 any-list-excuses-all (by
  `test_an_unlisted_commit_by_the_same_identity_still_fails`); m15, m16 (status and count); m21
  second field, m22 upper case, m24 unreasoned, m25 duplicate, m26 not raised (by
  `test_malformed_lists_red_loudly_even_under_warn`); m23 missing list.
- `test_the_repo_list_is_well_formed` asserts `29 == len(entries)`: it pins the count, not the
  ids.

## The fleet (lens 3), 16:44 to 16:57 UTC — counts only, no names

- `nice -n 10 python3 tools/signfleet.py --json` and `--check`: 25 children discovered, **25
  `skip`**, each "no floor.yml (or no SIGN_BOUNDARY in it)"; `--check` prints "all 0 evaluated
  children would pass ✓" and "25 not evaluated (see reasons above) — not a green result", exit 0.
  Cause, read from the 25 workflow files: all 25 call the reusable floor and declare
  `sign-boundary: "<sha>"` (13) or `sign-boundary: ""` (12) as an input; none declares
  `SIGN_BOUNDARY:`; `tools/signfleet.py` line 95 reads only `^[ \t]*SIGN_BOUNDARY:`.
  `tools/test_signfleet.py` fixtures use the `SIGN_BOUNDARY:` form. No board title in
  `docs/ROADMAP.md` names signfleet (`grep -n -i signfleet`).
- None of the 25 has a `.signscanaccept`; none of their workflow files names one.
  `.github/workflows/floor.yml` 200-204 calls `signscan` with no `--accepted` and has no input
  for one.
- From raw commit headers only (`git rev-list --header <sign-boundary>..HEAD`, no signature
  verified): 17075 commits after the boundaries; **4 children hold 35 commits by the hosted
  committer**; 2 children hold 12 unsigned machine-plane commits. (A first attempt with
  `git log --format=%G?` was stopped: it verified every signature and was too heavy.)
- `signscan.verify_machine_commit` on each of the 35 against atelier's `allowed_signers` at HEAD
  -> 35 x "No principal matched". All 35 are on their repo's default branch. By UTC committer
  date: 27 on 2026-10-17, 2 on 2026-10-19, 4 on 2026-11-14, **2 on 2026-11-25** (one child).
- Key fingerprints (computed from the key blob inside each SSH signature; none printed): one key
  over atelier's 28; the same key over all 35 child commits; not in `allowed_signers` (1 key).
- SIGNING.md's "same fingerprint was found on three unrelated owners' public repos", re-driven
  through `gh api search/commits` (committer address of the hosted commits, four single-day
  queries) and one `gh api repos/<owner>/<repo>/commits/<sha>` read per owner: 363 other owners in
  the hits; of 40 sampled, one commit each, **39 carry the same key**, 1 is unsigned. The search
  API then returned a secondary rate limit and I stopped; earlier query shapes returned nothing
  useful (the search result carries no signature; date-range queries returned no items).

## Catalogue (lens 4)

Fetched 2026-12-27: CWE-807 (description: a protection mechanism relies on an input an untrusted
actor can modify); CWE-345 (does not sufficiently verify origin or authenticity; children 346,
347, 348, 349 among others); OWASP ASVS 4.0.3 V1 (1.1.2 threat modelling per design change, 1.1.4
trust boundaries documented, 1.4.1 enforcement at trusted points, 1.5.3 input validation on a
trusted layer) and V14 (14.1.5 integrity of security-relevant configuration can be verified);
GitHub's "About commit signature verification" (web-interface commits are signed by GitHub;
rebase-and-merge commits are not verified; verification records persist).
`/security-review` NOT RUN: it reads the session's pending diff; this delta is landed, the
worktree is clean and I may not dirty it, and a scratch clone is outside the session's working
directory. Code-altitude read done by hand instead (below).

Code-altitude points checked and not raised: the id pattern is anchored and matched on
whitespace-split fields, so no newline bypass; comparison is exact dict membership on
`git rev-list` output; `--end-of-options` guards boundary and rev; no shell; the file is read
whole (size is the caller's); error text echoes the entry (a writer of the list in CI also
writes the workflow, so nothing is gained); no secret is handled; the list and the SIGNING.md
section hold no personal data (a vendor committer name, commit ids, dates).

## Housekeeping

Scratch private keys deleted (16:59 UTC); captures of provider reads deleted from scratch. A file
`commit-claim.log` was already in `<SCRATCHPAD>` when I started (not mine); not opened.

## Two late checks (17:00 to 17:04 UTC)

- `git show -s --format='%h c=%cn parents=%p'` on the two hosted PRs' merge commits (`0aff4d8d`,
  `b6be2637`): both committed by GitHub, two parents each; `git rev-list <m>^1..<m>^2
  --committer=<hosted name>` -> 1 and 27. So the 28 landed through two server-minted merge
  commits that kept the hosted commits.
- `diff` of SIGNING.md's hosted-sessions section at `454f887d` against HEAD -> identical. The 13
  lines `9db509e2` added to SIGNING.md are the paragraph on what a push to `main` must satisfy
  (lines 135-146), which states the `main` ruleset's predicate as I read it from the API.

## Candidate findings: evidence and deciding criterion

| id | severity | evidence (section above) | criterion |
|---|---|---|---|
| SX1 | MODERATE | D3, D4 reproduced; D2 under `--warn`; D3b (same route without the list); ruleset read; PRs 118/119; SIGNING.md 63-66 against 193-196; signscan.py 57-61 | V1; CWE-807; REVIEW lens 4 threat enumeration |
| SX2 | MODERATE | sweeps (rule in one doc); CLAUDE.md autonomy text; ruleset and merge-setting reads; 28 of 28 `verified: true`; merge commits of PRs 118/119; 0 hosted commits in 1063 since the ruling | V3; lens 1; the brief's acceptance test |
| SX3 | MODERATE | ruleset `non_fast_forward`; list header's cut-off; one child with 2 hosted commits dated 2026-11-25; scratch `hosted` branch exits 1; `ci.yml` `on: push` | lens 1; the brief's stated worst case |
| SX4 | MODERATE | 4 children, 35 commits, 35 x "No principal matched", one key; `floor.yml` 202-204; CHANGELOG 1534; help text and docstring wording | lens 3; V3 |
| SX5 | MODERATE (outside the delta) | `signfleet --check`: 25 skip, exit 0; `signfleet.py` line 95 against 25 `sign-boundary:` inputs | GUARDS § Fail noisy |
| SX6 | minor | mutants m1, m2, m4, m17, m19 survive; the 29-count pin | tests are reviewable as code; REVIEW § a narrowing is judged both ways |
| SX7 | minor | seven separator probes accept C3; control does not; the real list is LF-only | lens 4 input handling; CWE-345 |
| SX8 | minor | `#` above an id -> accepted; GUARDS line 247 "a non-empty reason" | V1 |
| SX9 | minor (to reconcile) | SIGNING.md 178-182 ("accept the 28"); list lines 45-48; the 29th is not a hosted commit | brief A4; ground everything |
| SX10 | note | inert-entry probes; D5 | GUARDS (a count's meaning) |
| SX11 | note | mode-000 list -> traceback, exit 1 | the docstring's own claim |
| SX12 | note | accepted line for `0a949b4b` ends "verification said: " | legibility |
| SX13 | note | GUARDS bullet of 2026-12-15; 16 adopters, not signscan; `ci.yml` line 55 | V5 at HEAD |

Severity reasoning kept in the verdict. No MAJOR: the list as it stands excuses exactly what it
names (A1, A4 for 28), the shape checks fail closed (A3), and SX1's exposure exists without the
delta (D3b). SX6 was weighed MODERATE (the unpinned property is the brief's worst case) and set
at minor: the code is right today and the gap is two tests.

Checked and not raised: listed in the verdict under that heading (seven points).

## Act 1 written (17:04 UTC)

- Act 1 appended to the brief below a `---` divider; Status line updated (two lines, ISO date).
  `git status --short` -> only the brief modified (566 insertions, 1 deletion). All lines I wrote
  are at most 100 columns.
- Pre-check of my own text, each `python3 tools/<x>.py --root . <brief>`: secretscan, leakscan
  (structural + local), conflictscan, linkscan, reviewscan, datescan, pathscan, attribscan ->
  clean, exit 0. `pdlistscan` takes no path argument (not run on the file). `wrapscan` and
  `spellscan` are scoped to `docs/method`, `docs/build`, `docs/decisions` (`.atelier-floor.json`).
- Verdict words: "Sound with findings", with the brief's older word beside it.

## Act 2 opened (2026-12-27 17:06 UTC)

- Release message received from orchestrator 971bc7a4 (quoted in the reconcile's provenance).
- Before opening anything: `git log --oneline -1` -> `65b6f5e0 reviews: act 1 of the 160/1890
  cold pass, before the held sibling opens`; HEAD = `origin/main`; `git status --short` empty;
  `git diff 65b6f5e0 -- <brief>` empty. Act 1 is committed as I wrote it.
- The held sibling opened now, for the first time (49 lines), at `<HELD_COPY>`.

## Act 2 reading (17:06 to 17:09 UTC), in order

1. The held sibling, whole (49 lines: 4 facts, 10 questions).
2. `docs/roadmap/115-…/520-hosted-session-commits-fail-signscan.md`, whole (the intent record: the
   finding, the measurement, his answer, the build note, the done note, the three answers).
3. `docs/roadmap/160-doctrine-review-owed/1890-….md`, whole (the pointer and this pass's claim).
4. Commit bodies: `git show -s --format=%B` for `454f887d` and `3ce924dd`. The later commits on
   delta paths (`23af6cd4`, `5cbbc79a`, `b9d62291`, `9db509e2`) are outside the delta; their
   bodies were not read.
5. `python3 tools/coldsweep.py --root <WORKTREE> --include-barred
   "signscanaccept|load_accepted|hands its work back|115/520|160/1890"` (a wide sweep, disclosed):
   hits in two session-log files, two verdicts on the review bar (which cite `115/520` as an
   example of a record with three answers), and the item.
6. `docs/sessions/2026-11-23-1354-…md` lines 60-68 and 86-116; `docs/sessions/2026-11-27-0250-…md`
   lines 25-40.
7. `docs/method/census/2026-11-23-1651-…md` lines 432-452 (the census finding act 1 left closed)
   and line 220 (row SGN13).
8. Earlier answers on the board for the ask (REVIEW.md rule 3, AR8), found with `--include-barred`
   sweeps for `signfleet`, `sign-boundary`, `self-attest`, and `grep` for `BY3|BY7`:
   `docs/reviews/2026-07-12-signing-doctrine.md` lines 160-175 and 225-231 (G7);
   `docs/reviews/2026-10-17-0955-adr-0008-boundary-amendment-cold.md` lines 244-252, 410-424 and
   its finding headings (BY1 to BY8); `docs/roadmap/020-…/040-…md` lines 77-112.
   `grep -rn "sign-boundary" docs` -> no record that `signfleet` does not read the input form.
   `grep -rln "No principal matched|hosted…signscan|cloud…signscan|signscanaccept" docs/roadmap
   docs/sessions docs/ROADMAP-DONE.md` -> only `115/520` and `160/1890`: no record of the
   children's hosted commits.
9. `grep -rn -i` over `skills`, `instruments/*.md` and the child `CLAUDE.md` template for a
   never-push-to-main line or a cloud flag in a session-starting prompt -> none.

## Act 2 probes (17:08 UTC; two fresh scratch keys, deleted after)

- Q2a: a merge signed by the trusted key that keeps a foreign-signed branch's two commits and adds
  their ids to the in-tree list in the merge itself -> `2 good, 0 bad, 2 accepted`, exit 0.
- Q2b: the same merge unsigned -> `1 good, 1 bad, 2 accepted`, exit 1.
- Q2c: the same merge unsigned with the committer address forged to the web-flow address ->
  `1 good, 0 bad, 2 accepted, 1 deferred`, exit 0.
- Q6: `<id> # reason <other id>` -> the first is accepted, the id after `#` is not read
  (`2 good, 1 bad, 1 accepted`).
- Q4/F4: atelier's list with a 30th entry for a commit made minutes ago ->
  `load_accepted` returns 30 entries; nothing reads a date.
- Q10: `git show -s` on `146547f5` (the one squash on `main` since the ruling): committer GitHub,
  one parent; `gh api repos/<owner>/<repo>/commits/<full id> --jq
  '[.commit.verification.verified, .commit.verification.reason]'` -> `true valid`.

## Reconcile ledger

- F1, F2, F3 match what act 1 found (M1/SX1, D4, M6). F4 (the cut-off is prose) was inside SX3
  and SX6 but never stated on its own: SX14, formed at reconcile, a note.
- Q1 -> D1, SX1. Q2 -> not probed in act 1; Q2a to Q2c now; feeds SX1 and SX3. Q3 -> D4, SX1;
  the live half (what the API says of a forged commit) NOT RUN, it needs a push. Q4 -> SX14.
  Q5 -> confirmed by the act-1 probes (SHA-256 full id matches; `--rev` by short id resolves).
  Q6 -> confirmed, with SX7 as the one way an id inside a comment line is read. Q7 -> SX4's
  wording limb and SX10. Q8 -> SX10. Q9 -> SX2. Q10 -> first half true as built (a squash reads
  `true valid`); second half not a finding (neither plane reads the author); SX2's limb that the
  plane cannot tell who squashed stands.
- The author's account (done note, three answers, both commit bodies, the 11-27 log entry) adds
  no claim the delta's own text did not make. It names "a prefix, a parse quirk, or a later commit
  treated as listed" as the worst failure: SX6 (prefix unpinned), SX7 (a parse quirk found), SX1.
  It says nothing of children: SX4 stands, and the measurement put to him was atelier's `main`.
- SX9: the record's question and option speak of "the 28"; "(and the unsigned 2026-09-16 merge)"
  first appears in the recording session's build note (608d8123), not in his words. The author
  built what that note asked. SX9 stands, minor, and its source is the note, not the author.
- Earlier answers: G7 (2026-07-12) is the stated residual SX1 cites. BY1 (2026-10-17, MAJOR, on
  ADR 0008's amendment) showed live that the `main` ruleset passes the hosted key and web-minted
  commits; BY3 led to SIGNING.md 135-146. So SX1's server-plane limb and SX2's platform limb
  repeat BY1 in part; what is new is that the delta's text, written after BY1, rests its claim on
  that plane, and that the list is a new thing that plane can write.
- No severity changed. Tally after reconcile: 0 MAJOR, 5 MODERATE, 4 minor, 5 note.

## Act 2 written (2026-12-27 17:12 UTC)

- `### Reconcile` appended beneath the act-1 verdict; Status line updated. Act-1 text checked
  unrevised: everything from the `---` divider to the end of the file at `65b6f5e0` is still
  present, byte for byte, in the file (python substring check). `git diff` shows the two old
  Status lines as the only lines removed.
- One finding formed at reconcile: SX14 (note), marked as such. No finding withdrawn; no severity
  changed. Restated overall: Sound with findings (PASS-WITH-FINDINGS), 0 MAJOR, 5 MODERATE,
  4 minor, 5 note.
- Pre-check of the whole file: secretscan, leakscan, conflictscan, linkscan, reviewscan, datescan,
  pathscan -> clean, exit 0. attribscan warned once on a reconcile sentence that attributed a
  ruling without citing it; I reworded that sentence to cite `115/520`, and it reads clean.
- The sibling's text is not folded in by me; the orchestrator folds it and this log.
- Scratch private keys from the act-2 probes deleted. No provider capture left in scratch.
