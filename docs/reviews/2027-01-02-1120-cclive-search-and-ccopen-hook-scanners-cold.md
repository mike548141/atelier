# Cold pass — `cclive --search` and `ccopen`'s *Hook scanners* read (`160/2300`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2300-rule-4-cold-pass-queued-cclive-search-and-ccopen-scanners.md`
**Status:** QUEUED, 2027-01-02 UTC — briefed, not started; waiting on the principal's approval of
the review tier. No pass, no review-tier model and no cold read has been started.

Briefed 2027-01-02 UTC by a headless Opus 5.6 brief-writer (transcript `16c4c568`, messaging name
`atelier-45`), started by a fleet health sweep, writing this brief only. It runs only in a drain
the principal orders.

Started by: c569bb71-4321-4a72-949f-63b12b8cb34e

**Pass type:** a first pass, code and doctrine, cold, per `docs/method/REVIEW.md` rule 4. Each
reading tells a session something it then repeats or acts on, and two method files now send
sessions to them, so both are doctrine by function (rule 3) and every finding is the principal's to
decide.
**One pass, two subjects.** They were queued as one item. They share no code, so judge each in its
own right, then give one verdict for the whole with one line for each.
**The question:** can either reading be wrong in the direction that reads as good news? For the
search that is "no match" when the thing is recorded; for the hook read it is "current" when the
scanners are old.
**Tier:** Fable, the newest version there is, checked at selection by whoever takes the pass. A
session that cannot run on it stops (rule 4).
**Effort:** `high`, named before the reviewer is spawned and read back from the reviewer's own
transcript before its verdict is accepted (§ *The reviewer's effort*).
**Approval:** owed to the principal before the pass runs; this brief does not supply it.
**Finding prefix:** `SN` (`SN1`, `SN2`, …; no use under `docs/`, `tools/`, `instruments/` or
`CHANGELOG.md` when this brief was written). Confirm it is still free and say so in the verdict.
**Size of this pass:** one reader, one undivided read: two commits, about 740 added lines across
code, tests, design notes, man pages and two method files.

## The reviewer's effort

A verdict whose effort was not read back is not accepted.

1. **Before the spawn**, the orchestrator sets the effort to `high` for the reviewer itself. A
   subagent on another model does not reliably take its parent session's setting. Say in the claim
   how it was set.
2. **After act 1 is saved, and again before the fold**, the orchestrator reads the effort each
   step recorded in the reviewer's own transcript
   (`<Claude config dir>/projects/<folder>/<session>/subagents/agent-<id>.jsonl`, or the session's
   own `.jsonl` where the reviewer is a session). This prints no message text:

   ```
   python3 - "<the reviewer's transcript>" <<'PY'
   import collections, json, sys
   c = collections.Counter()
   for line in open(sys.argv[1], encoding="utf-8"):
       r = json.loads(line)
       if r.get("type") == "assistant":
           c[((r.get("message") or {}).get("model"), r.get("effort"))] += 1
   print(dict(c))
   PY
   ```

   Every row must name the review-tier model and `high`. The output goes into the verdict's
   provenance as it stands.
3. **Any row at another effort, or with none recorded:** the verdict is not accepted. Stop, leave
   the records as they are, and put it to the principal on the item. Never relabel it.

## Spawn provenance

- **Author of the subject:** queue run `79165f65` (Opus 5.6) and its Opus 5.6 workers, 2026-12-27
  UTC. It queued this pass and neither briefs nor takes it.
- **Who wrote this brief:** brief-writer `16c4c568` (Opus 5.6). It wrote no part of the subject.
  **Off-tier for review, disclosed: it forms no finding and writes no severity**, ran no review,
  used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** `79165f65` and everything it started or
  instructed; any other session that wrote or instructed a commit in the delta; `16c4c568`; and
  `c569bb71-4321-4a72-949f-63b12b8cb34e`, which started it, with every brief-writer that sweep
  started. Whoever takes the pass checks its own id against this rule and says so in the claim.
- **Who reviews:** one fresh Fable session or subagent started for this pass alone, by a session
  that passes rule 4's criterion, and that has not reviewed `cclive` or `ccopen` before. An off-tier
  orchestrator may hold the context partition and commit the records only if it forms no finding,
  writes no severity, and is disclosed in the claim, the pointer and the verdict, with its spawn
  prompt, barred-set choice and release message in the verdict's provenance (path placeholders in
  this public repo).
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its launch prompt:
  the item and its words, the method, the landing steps, where the held sibling goes, and a note
  from the orchestrator (that this is a first pass on two readings queued as one; that the author
  judged the bar borderline, which counts as owed; that the repairs on `160/1290` are not part of
  it; who is barred; that the effort is named), with rules on how the brief addresses the reviewer.
  No author session contacted it.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account and verdict material met before
  writing): `160/2300`, `320/640` and `030/150` in full, build notes included; the message bodies of
  both delta commits and their two merges; both `CHANGELOG.md` entries; part of `160/1290`, which
  summarises an earlier verdict on `cclive`, and part of `160/1720`; two queued briefs, one of them
  on `ccopen`, and one held sibling, for house form; one session file. It read both diffs and ran
  probes of its own on synthetic data. Its harness also loaded user-level instruction files holding
  private context this brief does not carry. The claims and assumptions below were written after
  that reading and may overlap it; weigh them as possibly framed. What its probes returned, and
  every question it formed, is in the held sibling.

## The subject, pinned

**Pinned at `c91cc9a0`** (`main`, 2027-01-02). Confirm your tree holds it and that the subject has
not moved since:

```
git merge-base --is-ancestor c91cc9a0 HEAD; echo "exit=$?"
git log --oneline c91cc9a0..HEAD -- instruments/cclive instruments/cclive.test.js \
  instruments/cclive.design.md instruments/man/cclive.1 instruments/ccopen \
  instruments/ccopen.test.js instruments/ccopen.design.md instruments/man/ccopen.1 \
  instruments/README.md docs/method/EVIDENCE.md docs/method/PROPAGATION.md
```

The second line printed nothing when this brief was written. If it prints commits, whoever takes
the pass moves the pin to its own starting `HEAD` in its claim and lists them there, so that one
fixed commit is judged and the verdict names it.

| Commit | What it did |
|---|---|
| `c4be9baf` | `cclive --search` (`320/640`) |
| `9cc4ced7` | `ccopen`'s eleventh read, *Hook scanners* (`030/150`) |

Nothing has changed the two tools since. Read each commit body-free:

```
python3 tools/coldsweep.py --root . --commit c4be9baf --path instruments --path docs/method
python3 tools/coldsweep.py --root . --commit 9cc4ced7 --path instruments --path docs/method
```

Plain `git show <commit>`, and `git log` with bodies, are barred until act 2: they print the
author's account before the diff (rule 1).

| What | Where |
|---|---|
| The search | `instruments/cclive`: `parseArgs`, `foldText`, `holds`, `entryAt`, `searchFile`, `searchRepo`, `SEARCH_LIMITS`, `runSearch`, `renderSearch`, `rootLines`, the search branch of `main`, and the changed `STATE_MARK` |
| What the search rests on | `discover`, `newestRef`, `pickRef` and `headBranch` in `instruments/cclive`; `board`, `catBlobs` and `boardOrder` in `instruments/ccclose` |
| The hook read | `instruments/ccopen`: `RUNS_SCANNERS`, `FETCH_OLD_MS`, `lastFetched`, `readScanners`, and `verdictOf`, which leaves it out |
| What the hook read rests on | `repoFacts` in `instruments/ccclose`; the hook it describes, `tools/pre-commit.sample` and `.githooks/pre-commit`; the pin read that runs before it |
| The tests | the `--search` tests in `instruments/cclive.test.js`; the `scanners:` tests and the changed verdict and screen tests in `instruments/ccopen.test.js` |
| What the pages say | `instruments/cclive.design.md` § 9 and § 11; `instruments/ccopen.design.md` § 6 (read 11), § 7 and § 8; both man pages; both help texts; `instruments/README.md` |
| What doctrine says | `docs/method/EVIDENCE.md` § 18, the "It does not exist" paragraph; `docs/method/PROPAGATION.md`, the paragraph on the lag of the checkout a hook runs from |

If a section number above does not match the file, go by the words.

## The acceptance test

Neither piece was commissioned in words of the principal's that the record holds, so judge them
against the failures they were built for and the rules they serve:

- `docs/method/EVIDENCE.md` § 18: "does not exist" is never wider than the search behind it, and it
  says where it looked. A session asked "is this recorded?" must come away from `cclive --search`
  with an answer it can repeat truthfully.
- `docs/method/PROPAGATION.md`: a gate that runs old scanners says nothing. A session that opens
  with `ccopen` must come away knowing whether the gate on its own commits is old, or that this
  could not be told.

Judge separately whether each was the right thing to build for its failure.

## Why it earns a review

- **What rests on it:** a session tells the principal that something is recorded nowhere, and he is
  asked to supply it again or it is dropped; a session believes its commits meet the current checks.
- **Worst failure:** a false "no match", or a false "current".
- **Why nothing else would show it:** each looks exactly like the true answer.

The author could not settle whether a reader would search another way and find the thing anyway, and
judged the bar borderline, which counts as owed.

## The claims the work makes

Extracted from the code, tests and pages, not evaluated. They are the author's claims to test, not
settled scope. Name your own load-bearing assumptions first (lens 1).

**The search**
- It lists every board item, in every repo under the roots, that holds the text; whole items, not
  titles.
- The match is literal and ignores case. A phrase that wraps over two lines, or holds bold or code
  marks, is found.
- Section READMEs and hand-kept boards are searched, cut at state lines and headings, and shown by
  line.
- Each board is read at the newest default-branch ref on this machine, the ref its claims are read
  at.
- "No match" never stands without the files and repos searched, each repo not searched with its
  reason, and what a board search does not cover.
- With no board readable it exits 2 and never says "no match". Finding nothing exits 0.
- It writes nothing and fetches nothing.

**The hook read**
- It follows the hook's own order: `$ATELIER_TOOLS`, then `hooks.atelierTools`, then the repo's own
  `tools/`.
- Behind with no tools file differing is the same scanners, and passes.
- Behind with tools files differing warns, with a command that fixes it in every state the checkout
  can be in.
- A ref fetched more than a day ago, or at an unknown time, is never called current.
- What it cannot read is `unknown`, never current.
- It fetches nothing, writes nothing in the other checkout, and never changes the verdict or the
  exit code.

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it.

- **A1.** A person who types the words they remember finds the item that says it. Build the ways
  board text and a remembered phrase really differ.
- **A2.** The place the search reads is where a repo's records are. Look at the board shapes real
  repos have, and at what a repo looks like when its checkout is not in its usual state.
- **A3.** One ref is enough to speak for a board.
- **A4.** The printed scope is true, complete and enough: a reader who sees only the "no match" line
  is not misled, and every cause of an incomplete search shows somewhere they will look.
- **A5.** The state and title shown for a match are right, for every shape of item and board.
- **A6.** The hook read judges the code that will really run at the next commit: the hook git would
  run, the setting that hook would see, the files it would execute.
- **A7.** The date shown is the date the compared ref was last brought up to date.
- **A8.** "0 files under `tools/` differ" means the gate would give the same answer.
- **A9.** A day is the right limit for a ref that moves many times a day, and a ✅ inside it says no
  more than it knows.
- **A10.** A warning left out of the verdict line is still seen and acted on, by the sessions and
  skills that read `ccopen`.
- **A11.** Every command the read prints is safe to run as printed, in a checkout a live peer may be
  working in.
- **A12.** The tests would notice. Break one thing at a time in a scratch copy, each failure branch
  on its own among them, and record which go red.
- **A13.** No board text, repo name, path, setting or search text makes either tool hang, run code it
  should not, or print what it should not.
- **A14.** The code, its comments, the help, the design notes, the man pages, the README and the two
  method files say the same thing, and the commands the method files name do what the sentence
  around them needs.

## Scope

Both pieces, whole: the intent, the decisions and assumptions, the code, the tests, the text and
the behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in
scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** the live-work view of `cclive` and its repairs (`160/1290`); the ten other reads of
`ccopen` (`160/1720` and `160/1780` queue those); making the hook take its scanners from a ref
instead of a path, which `030/150` sets aside; and `cctranscript`'s own search, except where a page
in scope says what it does. Code outside the delta that either piece rests on is in scope for what
it does to them. A MAJOR met outside the delta is still reported, marked as outside it.

## The four lenses

1. **Approach & assumptions.** Is a literal search over boards the right answer to "is this recorded
   anywhere"? Is the age of a checkout, read when a session opens, the right answer to an old gate,
   and is a warning the right strength?
2. **Correctness & quality.** Drive both tools; do not reason about them. The two test files' own
   helpers build throwaway repos, remotes and checkouts: use them for A1 to A11.
3. **Completeness / harvest.** Every place that reads a board, a fetch date or the hook's setting;
   what `tools/floorhook.py`, `tools/deadhook.py`, `tools/estate.py` and `tools/floorfleet.py`
   already decide about the same setting and hook, and whether they agree (V3, V4, V5).
4. **Security & privacy**, mandatory. Treat board text, repo names, a git config value and a
   `FETCH_HEAD` as written by someone who wants a clean answer or a hang. Then the other way: the
   search prints titles from every repo on the machine, private ones included, into a session that
   may be writing a public record (`docs/PERSONAL-DATA.md`); say whether the tool or its pages deal
   with that. Check the likely vectors against open catalogues (OWASP Top 10 and ASVS; CWE-78,
   CWE-88, CWE-117, CWE-150, CWE-200, CWE-1333), not from memory. `/security-review` reads a pending
   diff and this pass has none: aim it at the two scripts by adding them to an empty scratch repo, or
   discharge it in one line with grounds. Never run it with this brief or its sibling dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once on 2027-01-02 UTC at `c91cc9a0`, from the
worktree root, with Node v24.18.0, Python 3.14.6 and git 2.50.1; its results are in the held
sibling. Read exit codes explicitly. Check `uptime` first. The lines do not depend on each other.

```
nice -n 10 node --test instruments/cclive.test.js; echo "exit=$?"
nice -n 10 node --test instruments/ccopen.test.js; echo "exit=$?"
node --test --test-name-pattern '^--search' instruments/cclive.test.js; echo "exit=$?"
node --test --test-name-pattern '^scanners:' instruments/ccopen.test.js; echo "exit=$?"
mandoc -T lint instruments/man/cclive.1; echo "exit=$?"
mandoc -T lint instruments/man/ccopen.1; echo "exit=$?"
python3 tools/checklist.py --root . \
  --brief docs/reviews/2027-01-02-1120-cclive-search-and-ccopen-hook-scanners-cold.md \
  --commit c4be9baf --commit 9cc4ced7; echo "exit=$?"
```

**That the new tests fail on the code before each commit** can be re-driven:

```
mkdir -p "<scratchpad>/c" "<scratchpad>/o"
git archive c4be9baf^ instruments tools | tar -x -C "<scratchpad>/c"
git archive 9cc4ced7^ instruments tools | tar -x -C "<scratchpad>/o"
cp instruments/cclive.test.js "<scratchpad>/c/instruments/now.test.js"
cp instruments/ccopen.test.js "<scratchpad>/o/instruments/now.test.js"
node --test --test-name-pattern '^--search' "<scratchpad>/c/instruments/now.test.js"
node --test --test-name-pattern '^scanners:' "<scratchpad>/o/instruments/now.test.js"
```

The checklist line prints the reviewer's checklist: work through it. Every measured statement in
the code's comments and the pages is a recorded proof in scope (V2): "66 commits behind
`origin/main`, with six files under `tools/` differing" and "moves many times a day" among them.
List any that cannot be re-driven, with the reason.

**Live reads, all read-only:** `node instruments/cclive --search <text> --json` over the real
boards, reported by count alone, never a repo name, a title or an item's text; a comparison of its
count with a search of the same boards done another way; `node instruments/ccopen --no-fetch` from
inside your own worktree; `git log` of this repo, for how often `main` moves.

**NOT RUN, and not to be run:** `ccopen` without `--no-fetch` on any real checkout, because it
fetches; `ccopen` in an adopting repo; any command the hook read prints, outside a scratch repo; any
change to a real `hooks.atelierTools`; any push. Say in the verdict what each would have shown.

## House rules for this run

- **Live systems:** read-only. A check that needs a write is marked NOT RUN, with why.
- Build every repo, remote, checkout and hook under your scratchpad, with a throwaway `HOME` and git
  config, as the test files do, and delete them when you finish.
- Your review worktree is read-only to you except for THIS file. Other sessions are live on this
  machine: touch nothing outside your worktree and scratchpad, and stop only processes you
  started, by the process id you recorded, never by name.
- Give a probe of slow input its own limit (`ulimit -t`), so a hang is a result and not a stall.
- Run the worktree's own copies (`node instruments/cclive`, `python3 tools/<x>.py`), never an
  installed tool by bare name.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo is
  PUBLIC: quote no secret, email address, home path, private repo name or estate fact, and nothing
  from another repo's board.
- Rule 3: the findings are the principal's to decide; nothing is applied by the pass.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it, and says whether
  the failure was shown happening or is reasoned.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order; the log is on
rule 2's barred list. Skip the hand-up pull request step too. Do not run `ccopen` as a start-up
step: run it only as a probe, after your own assumptions are written down.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's act-1 findings are committed -->

Barred until act 1 is committed: `docs/sessions/`; every other file in `docs/reviews/`; every item
under `docs/roadmap/` beyond its title, `160/2300`, `320/640`, `030/150`, `160/1290` and `160/1720`
above all; `docs/method/census/`; `CHANGELOG.md`, whose entries carry the author's account of each
change; and every commit's message body.

The subject's own comments, tests and pages cite board items by id and say why the code is as it
is. That is the subject, and reading it is never barred. Treat each as a claim, and do not follow
the id before act 2. A live search over the real boards reads item titles by design: print counts
only, so that no barred item is read through it.

The held sibling, `2027-01-02-1120-cclive-search-and-ccopen-hook-scanners-cold.deferred.md`, is kept
outside the tree and released to you once act 1 is committed. Do not look for it.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root "<your worktree>" \
  --also-exclude docs/roadmap \
  --also-exclude docs/reviews \
  --also-exclude docs/method/census \
  --also-exclude docs/sessions \
  --also-exclude CHANGELOG.md \
  "<pattern>"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the pin and the empty since-line, reproduce the re-run lines, and print the checklist.
2. **Act 1.** Name your own assumptions; then the search; then the hook read; then the pages and the
   two method files; then the four lenses, A1–A14 and V1–V7. Write each part down before the next is
   opened. Findings are numbered `SN1`…, each with its evidence and a counselled fix, below a `---`
   divider in this file, with a provisional verdict. The orchestrator commits them unrevised. That
   commit is the point after which barred material may be read.
3. **Act 2.** Read `160/2300`, `320/640`, `030/150`, the two `CHANGELOG.md` entries and the two
   message bodies, and say where the code and its record disagree, and whether the part of `320/640`
   this was built to close is closed. Then the released sibling: say for each seeded question
   whether act 1 already answers it, and add any finding it surfaces as formed at reconcile.
4. **The effort is read back** (§ *The reviewer's effort*) before the verdict is accepted.
5. Close with **Sound**, **Sound with findings** or **Not ready to use** (`REVIEW.md` § *The
   lifecycle* step 3): one verdict for the whole, with one line for the search and one for the hook
   read, naming each finding's class (issue, or which kind of risk) as § *When a finding is fixed
   before use* asks. Record your method beside the findings: what you examined, in what order, for
   which check, each with its exact command or file and line and its result, and what you left out
   and why.
6. The sibling is folded in below the verdict, verbatim, and the held copy deleted once the fold is
   checked.
