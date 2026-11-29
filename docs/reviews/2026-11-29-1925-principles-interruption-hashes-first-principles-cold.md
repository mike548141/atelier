# Cold review — `PRINCIPLES.md` §1 interruption, §5 hashes and §11 first-principles evaluation (`160/1500`)

**Status: BRIEF ONLY — the review has NOT run.**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1500-rule-4-cold-pass-queued-principles-interruption-and-hashes.md`

**Pass type:** doctrine cold pass, per `docs/method/REVIEW.md` rule 4. `PRINCIPLES.md` is the
design doctrine every piece of work is measured against, so each bullet is doctrine by function
(rule 3). This pass carries the folded scope of `160/1580` (§11), on the board's ruling of one open
pass per subject.
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the pass. A
session that cannot run on it stops (rule 4).
**Size of this pass:** small to medium: two commits, about 130 lines of new doctrine prose in one
file and a 9-line index edit in another.
**Why it earns a review:** three new rules land in the file every design is measured against, and
each is copied by reading into every repo and session that adopts atelier. The worst failures: the
§1 threshold is set wrong, so the rule either fires on every command (and is trained away) or
misses the long, data-bearing operation it exists for; the §5 exemptions are wide enough that a
weak hash we emit passes as "not ours"; §11's grading table licenses a terminal "no" on a barrier
that is really a state of the world, which is the failure the section names. None of these reds a
test: prose rules fail silent, by being followed as written.

## Spawn provenance

- **Author of the work under review:** principal-opened queue run `78ca9153` (Opus 5.5, 2026-11-16
  UTC) and the worker it dispatched, which wrote both commits (per the board item). The author
  queued this pass and does not take it.
- **Who wrote this brief:** an Opus 5.5 subagent worker of headless brief-writer session
  `8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d` (Opus 5.5), which the principal's review drain started on
  2026-11-29 UTC to brief owed passes for the 2026-11-30 drain; the session dispatched this worker
  for a set of `160` items. Neither wrote any of this delta. **Off-tier for review, disclosed: the
  worker forms no finding and writes no severity**, ran no review, used no Fable model, and
  stops after writing.
- **Barred from running or orchestrating this pass:** `78ca9153` and everything it started or
  instructed (the authors); `8a554ca5` and its workers, this one included (whoever writes a
  brief does not run it); session `4ce066ba`
  (`atelier-c1`), which folded `160/1580` into this item (board only, no delta line, barred out of
  caution); and queue run `08cd3b95`, which closed the child-repo half of the §5 intent record
  (board only, barred out of caution).
- **Contact, disclosed (rule 4):** the worker's only instruction came from session `8a554ca5`, its
  orchestrator: the item numbers, the order, a common instruction file naming
  method, header shape, held-sibling location and hard rules, and a provenance correction (say
  this brief was written by a worker). It carried no framing of the delta. No author session
  contacted the worker.
- **Who reviews:** a fresh Fable session spawned for this pass alone by a session that passes rule
  4's criterion. An orchestrator may hold the context partition and commit the records off-tier
  only if it forms no finding, writes no severity, and is disclosed in the claim, the pointer and
  the verdict, with its spawn prompt, barred-set choice and release message in the verdict's
  provenance (rule 4).
- ⚠️ **Brief-writer's exposure, disclosed:** its launch prompt and instruction file; `REVIEW.md`
  whole; `skills/review/brief.md` whole; the brief half of two earlier briefs, for house form;
  items `160/1500` and `160/1580` whole; the intent records `340/010` (with its section README),
  `330/010` (with its section README, **including both DONE notes, the authors' account of the
  placement and the sweeps**) and `160/150` (**including its DONE note**); both delta commits read
  body-free through `coldsweep`; the precedence ladder and header of `PRINCIPLES.md` at HEAD; a
  census file under `docs/method/census/` that rows these rules (a delta-adjacent record, not a
  verdict); a grep of the tree's tools for weak-hash constructors. It did **not** open any prior
  verdict or either delta commit's message body. Its harness also loaded user-level and repo
  instruction files, which hold private context this brief does not carry. Everything evaluative it
  formed is in the held sibling.

## The acceptance test

Judge the work against what it claims and against the commissions it answers. The principal's
words, verbatim, as the section READMEs hold them:

- On hashes (2026-08-22): *"In general I don't like you using md5, I would prefer sha2 for
  basically anything"*, refined to *"sha2 or better that is"*.
- On long operations (2026-08-22): *"long running sessions, especially if they could risk data
  integrity, need recovery mechanisms for failure conditions and verification post. It goes back to
  the principle that we don't do something that we can't undo / a way back."*
- On first principles (2026-07-25): the item records his meaning **in paraphrase only** (boil a
  process down to the parts you know are true and build up from there, against reasoning by
  analogy or convention, with a named company's cost breakdown as his teaching example). No
  verbatim words of his on §11's content are on the board.

Every wording beyond those is the worker's. The doctrine it must keep: `00-APEX.md` (no claim
stronger than its evidence), `PRINCIPLES.md`'s own header (each principle carries a generalised
case; collisions resolve by the precedence ladder), `EVIDENCE.md` §1 and §19 (which §11 cites),
`docs/PERSONAL-DATA.md` (the closed list), and `docs/build/REPO-STANDARD.md` § *Repo-craft
conventions* (the public-repo purpose rule; a private child is described by class only).

## What the work is

- **`0b6e6133`** — `principles: a long operation says what interruption looks like; SHA-2 or
  stronger (340/010)`. One bullet in §1 after *build the way back before the way forward*; one
  bullet at the end of §5's list.
- **`de1049b3`** — `principles: §11, evaluate from first principles and grade every rejection
  (160/150)`. New §11; §10's opening sentence now says "Principles §1–9"; the index line for
  `PRINCIPLES.md` in `docs/method/README.md`.

Delta paths: `docs/method/PRINCIPLES.md`, `docs/method/README.md`.

First confirm the tree holds the delta, then read each commit body-free:

```
git merge-base --is-ancestor de1049b3 HEAD; echo "exit=$?"
git merge-base --is-ancestor 0b6e6133 HEAD; echo "exit=$?"
python3 tools/coldsweep.py --root . --commit 0b6e6133 --path docs/method/PRINCIPLES.md
python3 tools/coldsweep.py --root . --commit de1049b3 --path docs/method/PRINCIPLES.md \
  --path docs/method/README.md
```

Plain `git show` is barred: in its default format it prints the message body (the author's account)
before the diff, and reading is atomic (rule 1). Both commits also touch the board (the intent
records and the queue pointers); those are barred until phase 2, so always pass `--path`.

Then see what has landed on those paths since, and read anything new body-free, only as far as it
bears on the delta's lines at HEAD:

```
git log --oneline de1049b3..HEAD -- docs/method/PRINCIPLES.md docs/method/README.md
```

At `78bf586e`, when this brief was written, it listed three commits (`10b32435`, `dae1786d`,
`c78781d7`); none of their hunks on these files touches a line the delta wrote. Pin your HEAD in the
verdict.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order (`CLAUDE.md`
step 4); the log is on rule 2's barred list, whatever your spawn prompt says.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1); these are a floor, never a fence.

**§1, interruption**

1. The rule binds "an operation longer than a session, or touching data whose loss is not
   recoverable from elsewhere"; below that threshold "it is not a checklist".
2. Three questions answered in advance: survives the operator going away; resumes without redoing
   work, and can an interruption leave something that looks finished; completion proven by a
   verification that runs whether or not the operation reported success.
3. It extends *build the way back before the way forward* rather than opening a principle of its
   own, and the same shape covers a bulk API job, a long build, third-party writes and an agent
   loop that outlives its session.

**§5, hashes**

4. Any hash or checksum "the estate writes" uses SHA-2 or stronger; MD5 and SHA-1 never serve
   tamper resistance and "are out by default elsewhere too".
5. Out of scope: what we verify against (an upstream vendor's MD5), git object ids, a
   format-mandated checksum (PNG's CRC-32), a document quoting a historical digest.
6. It belongs in `PRINCIPLES.md` §5, not `CONVENTIONS.md`, because it is "a build-time security
   choice", not a frame a value is read against.
7. A class line: where the principal holds a standing preference about a primitive, do not pick one
   silently on adequacy grounds; "take the stated one, or ask".

**§11, first-principles evaluation (the folded `160/1580` scope)**

8. The rule, the teaching case ("as he gave it … not re-measured here") and the rigour ("you know
   are true") restate the principal's meaning faithfully, though the board holds it in paraphrase.
9. Five grades (`Impossible`, `Forbidden`, `Improbable`, `Not-yet-known-how`,
   `Done-but-elsewhere`) with what each licenses, and four practice points (scope on every grade;
   cost a bar not a verdict; a register of not-now grades; the decision template asks for the
   grade), "carried from" a private child's cold-reviewed decision record.
10. atelier's own decision template does not ask for the grade yet, "that is owed", and the child's
    record "becomes a pointer here once its pin reaches this section".
11. §10's opening and the index line now count the sections correctly; the header's "design
    principles §1–9" (line 14) and the precedence ladder were left as they stand.

## Scope

The widest the work admits: the three commissions, the decisions (placement, thresholds,
exemptions, grades), the prose, its cross-references and its mirror sites. The lenses organise it;
they do not bound it. Anything not named a non-goal is in scope, and a non-goal that fences off the
risk is a finding.

**Non-goals:** the child repos' own copies and boards (outside this repo; a public verdict names no
private child); the rest of `PRINCIPLES.md` except where the delta must reconcile with it; the
census record's other rows. The question whether §5 should be mechanised is in scope only as far as
the bullet itself states it.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself first. Is a threshold of
   "longer than a session, or loss not recoverable elsewhere" the right line, and can a reader tell
   from where it stands whether an operation is over it? Does §1's bullet belong under the undo rule
   or does it change what that rule says? Is "what we emit" a boundary a reader can apply? Is §11 a
   design principle, an evaluation method, or a decision-record rule, and does its home and rank
   (the ladder, the header's "§1–9") follow from that answer? Is grounding a public doctrine in a
   private child's record, described by class only, enough to call §11 grounded (`CLAUDE.md`,
   *Ground everything*)?
2. **Correctness & quality.** Re-drive each claim above. Record each overclaim against the text
   that makes it, especially where a choice that was the worker's now reads as the principal's or
   as settled. Check §11's internal logic: does each grade's licence follow from its barrier, and do
   the scope list and the grade-versus-spend line agree with `AUTONOMY.md`?
3. **Completeness / harvest.** Every surface that states or indexes these principles (V3: the
   method index, the census, the child template, skills that restate design principles, the
   decisions template that §11 says is owed); one home per rule (V4); no contradiction with
   `CONVENTIONS.md`, `DATA-PROTECTION.md`, `EVIDENCE.md`, `AUTONOMY.md`, or the header and ladder
   of `PRINCIPLES.md` itself (V5). Is the "owed" template change on the board anywhere, or announced
   and dropped (the very class §11's own grounding note warns of)?
4. **Security & privacy**, mandatory. Design altitude: §5 is a security rule, so test whether its
   exemptions and class line leave a tamper-relevant use of a weak primitive allowed, and whether
   the house's own tools obey it at HEAD (a read-only grep of the emitting code, below). Privacy:
   the delta names a private child's practice and a company in a public file; check every line
   against `docs/PERSONAL-DATA.md` and the class-only rule, and that no private repo, host or
   person is named or inferable. Code altitude: the delta is markdown, which `/security-review`'s
   own exclusions bar, so a clean pass is definitionally empty; discharge it in one line with those
   grounds, or run it only from a verifiably clean tree, never over this brief or its sibling.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it alone.

- **A1.** A reader at the moment of starting an operation can apply §1's threshold without guessing
  (probe: three or four real operation classes from this repo's own tools and instruments, sorted
  by the text alone).
- **A2.** §5's exemption list is closed: every weak-hash use left in the house's tools at HEAD is
  either compliant or exempt by a named clause (probe: the grep below, each hit classed).
- **A3.** "What we emit" excludes everything a vendor or format chose and nothing we chose.
- **A4.** §11's five grades are exhaustive and mutually exclusive for a real rejection (probe: grade
  the rejected options of two or three of atelier's own decision records under `docs/decisions/`).
- **A5.** §11's rule and teaching case say nothing stronger than the board's paraphrase of the
  principal supports.
- **A6.** The section count, header, ladder and index agree after the delta (V5).
- **A7.** No line of the delta breaks the closed personal-data list or names private context.

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once on 2026-11-29 UTC, from the worktree root,
at HEAD `78bf586e`, under `nice`, one process at a time. Read exit codes explicitly. Check `uptime`
first; the load average was above 13 on 12 cores when this was written.

```
nice -n 10 python3 tools/linkscan.py --root . docs/method/PRINCIPLES.md docs/method/README.md; echo "exit=$?"
nice -n 10 python3 tools/pathscan.py --root . docs/method/PRINCIPLES.md docs/method/README.md; echo "exit=$?"
nice -n 10 python3 tools/spellscan.py --root . docs/method/PRINCIPLES.md docs/method/README.md; echo "exit=$?"
nice -n 10 python3 tools/leakscan.py --root . docs/method/PRINCIPLES.md docs/method/README.md; echo "exit=$?"
```

Observed: each printed its clean line and exited 0 (linkscan 25 internal links checked; pathscan 5
path references checked; spellscan and leakscan 885 lines read over the 2 files).

The §5 probe (read-only; its result is held in the sibling, so record yours first):

```
grep -rnE "hashlib\.(md5|sha1)|hashlib\.new\(['\"](md5|sha1)|createHash\(['\"](md5|sha1)|md5sum|sha1sum|shasum" \
  instruments tools skills .githooks .github
```

The prose carries no runnable claim of its own; there is no test that pins these bullets. Say so
rather than infer one passed.

## House rules for this pass

- **Live systems:** read-only only; no push, no write to GitHub, no network service changed. A
  check that needs a write is marked NOT RUN, with why.
- **Never print a secret** or any personal data. Child repos are read-only to you and reported by
  count only, never by name or path.
- Name your review worktree in the verdict. It is read-only to you except for THIS file. Other
  sessions are live on this machine: touch nothing outside your worktree and scratchpad.
- One heavy process at a time, foreground, under `nice -n 10`, never a parallel test runner. Never
  run an installed tool by bare name from `PATH`: use `python3 tools/<x>.py` from your worktree.
- This pass is pending while you run it: anything you write before phase 2 names the sibling by
  file and count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo is
  PUBLIC: quote no secret, email address, private repo name, host or path.
- Rule 3 and rule 4: this is self-authored doctrine, so **every finding is the principal's to
  decide**. Record all; apply nothing. Counsel per finding is welcome, labelled as counsel and kept
  beneath it, and each finding names its class (issue, or which kind of risk) so he can decide what
  is fixed before use (`REVIEW.md` § *When a finding is fixed before use*).
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in a held sibling under the rule-1 split, released by the orchestrator only after the reviewer's phase-1 findings are committed -->

Rule 2 bars, until phase 2: `docs/ROADMAP-DONE.md`, `docs/SESSIONS.md`, `docs/sessions/`, every
prior verdict in `docs/reviews/` (prior passes exist on other parts of `PRINCIPLES.md` and on
`EVIDENCE.md`; reconcile against them only after act 1), both delta commits' message bodies, every
item under `docs/roadmap/160-doctrine-review-owed/` beyond its title (this item and the folded
`160/1580` carry the authors' framing of what to test), and these intent records beyond their first
line, which carry the authors' account of placement and of the sweeps:

- `docs/roadmap/340-long-running-operations-need-a-way-back-mike-comm/010-the-rule-and-where-it-attaches.md`
- `docs/roadmap/330-sha-2-or-better-for-every-hash-mike-commissioned/010-name-the-rule-and-find-where-the-house-already-br.md`
- `docs/roadmap/160-doctrine-review-owed/150-elevate-the-first-principles-doctrine-to-ateli.md`

The two section READMEs (`docs/roadmap/330-…/README.md`, `docs/roadmap/340-…/README.md`) hold the
principal's commissions and are open to you. The census file
`docs/method/census/2026-11-23-1559-access-conventions-documentation-glossary-mechanisms-principles.md`
rows these rules with another session's assessment; it is barred until phase 2 too.

The held sibling is not in the tree. The orchestrator holds it at
`~/.claude/fable-held/atelier--2026-11-29-1925-principles-interruption-hashes-first-principles-cold.deferred.md`
(by count: 9 questions, 3 facts) and releases it after your act 1 is committed. Do not open that
path yourself before then.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/340-long-running-operations-need-a-way-back-mike-comm/010-the-rule-and-where-it-attaches.md \
  --also-exclude docs/roadmap/330-sha-2-or-better-for-every-hash-mike-commissioned/010-name-the-rule-and-find-where-the-house-already-br.md \
  --also-exclude docs/method/census/2026-11-23-1559-access-conventions-documentation-glossary-mechanisms-principles.md \
  "interrupt|SHA-2|first principles|Impossible|Done-but-elsewhere"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Phase 1 (act 1).** Reproduce the floor first; work the lenses, your own assumptions, A1–A7 and
the re-run list. Append your verdict below a `---` divider in THIS file: provenance repeated (how
you were spawned, your tier, any orchestrator, what you read, the UTC day), per-lens answers, V1–V7
each answered or discharged with grounds, each assumption damaged or confirmed with its probe, a
per-commit ledger (read body-free yes/no, findings by id), findings with stable IDs (prefix `PH`:
`PH1`, `PH2`, …), each with a severity (MAJOR / MODERATE / minor / note) and a class, an overall
PASS / PASS-WITH-FINDINGS / FAIL line with counts, a re-run ledger and a follow-up checklist, and
the method record `REVIEW.md` § *The lifecycle* requires. Then STOP: act 1 is committed, unrevised,
**before** the sibling is released. Edit no other file.

**Phase 2 (act 2).** Receive the sibling; open the barred records and the commit bodies; append
`### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions and the
authors' account, any finding formed at reconcile marked as such, and the overall line restated.
Never revise act-1 text. Then fold the sibling in below the reconcile.

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing.
