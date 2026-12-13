# Cold review — `PRINCIPLES.md` §1 interruption, §5 hashes and §11 first-principles evaluation (`160/1500`)

**Status: REVIEWED 2026-12-13 UTC, both acts — PASS-WITH-FINDINGS (0 MAJOR, 5 MODERATE, 10 minor, 4 notes; `PH1`–`PH19`); every finding awaits the principal's ruling; nothing applied.**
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

---

# Verdict — act 1 (written 2026-12-13 UTC, before the held sibling was released)

**Overall: PASS-WITH-FINDINGS — 0 MAJOR, 5 MODERATE, 9 minor, 2 notes (16 findings, `PH1`–`PH16`).**
Every finding is the principal's to decide (rule 3). Nothing was applied.

## Provenance (V7)

- **Reviewer:** a Fable subagent, model id `claude-fable-5-2`, the newest Fable version, tier
  checked at selection. Spawned for this pass alone.
- **Spawn chain:** headless orchestrator session `760bd378-0825-4a99-885f-dbdad03daaca` (Opus
  5.5) spawned the reviewer; that session was started by drain session
  `0c4e71bc-fe98-49a7-969d-5b0d98d7c08b` (Opus 5.5). Both are off-tier orchestrators: they hold
  the context partition and commit the records, form no finding and write no severity. Neither
  wrote the brief or the delta, and the drain session started no brief-writer.
- **Not started or instructed by a barred session:** `78ca9153` and what it started, `8a554ca5`
  and its workers, `4ce066ba`, `08cd3b95`. That is the spawn prompt's statement; the reviewer
  cannot check it from inside.
- **Authority:** the principal's drain order of 2026-12-13, quoted in the spawn prompt.
  Claim commit `f278cb98`, which is also the HEAD this pass pins.
- **Worktree:** a fresh review worktree of origin/main, `atelier-160-1500-0018`, read-only to the
  reviewer except this file.
- **The partition:** the held sibling (by count: 9 questions, 3 facts) was not in the tree and
  was not opened. The spawn prompt carried the provenance above, the house rules and the
  finding prefix; it carried no framing of the delta.
- **What the reviewer read:** the brief; `REVIEW.md` (the checklist, the lifecycle, the
  fix-before-use classes); `PRINCIPLES.md` header, §1, §5, the head of §8, §10, §11 and the
  trade-offs section; both delta commits body-free through `coldsweep`; the 330 and 340 section
  READMEs; the first line only of items `330/010`, `340/010`, `160/150`, `160/1500`, `160/1580`;
  parts of `PROPAGATION.md`, `RECORD.md`, `PERSONAL-DATA.md`, `EVIDENCE.md` §19, `AUTONOMY.md`,
  `CONCURRENCY.md` (headings by grep), `CONVENTIONS.md` (by grep); `docs/decisions/README.md`,
  both decision templates, the Rejected sections of four decision records; the emitting code the
  §5 probe hit; and, read-only, one private child's source decision record.
- ⚠️ **Exposure, disclosed.** One hand-written `grep` meant to exclude the barred stores did not
  (a wrong path prefix in the filter). It printed single matching lines from barred files: four
  lines of item `160/150`, two of `160/1500`, one of `160/1580` (a fragment saying the header's
  §1–9 range omits §10 and §11 and is left for this pass), three session-file heading lines, and
  two one-line fragments of an earlier verdict on another part of this file (about the "other
  nine" wording). Nothing more of any of them was opened. The header question was already put
  by the brief (claim 11, lens 1, A6). One fact was learned early that way: item `160/150`
  names the child that §11 describes by class; `PH14` rests on it and says so. Every later
  sweep went through `tools/coldsweep.py` with the brief's exclusions.
- **Also loaded by the harness:** user-level and repo instruction files, which hold private
  context this verdict does not carry.

## Method

Order of work: (1) the brief whole; (2) the delta confirmed in the tree and read body-free;
(3) the later commits' hunks on the two delta paths; (4) the delta's text at HEAD with its
neighbours in the file; (5) the review rules; (6) the floor re-run; (7) the §5 probe and three
wider greps of the emitting code; (8) the commissions in the section READMEs, set against each
bullet; (9) the privacy rules; (10) cross-reference targets, read for the rule reached; (11)
mirror sites for §11's record rule; (12) the A4 and A1 probes; (13) the grounding re-drive in
the child's source record. Lenses 1–4 and V1–V7 were answered from that evidence. Left out, and
why: the census file, prior verdicts, commit bodies and the intent records (barred until act
2); the children's own copies and boards (a non-goal), bar the one source record; the full
test suite (machine load, and no test pins these bullets). The running log of commands and
evidence is kept outside the tree and is appended at the fold.

## Re-run ledger (V2)

| Check | Command (from the worktree root, `nice -n 10`) | Result |
|---|---|---|
| Delta in tree | `git merge-base --is-ancestor de1049b3 HEAD`; same for `0b6e6133` | exit 0, exit 0 |
| Later commits | `git log --oneline de1049b3..HEAD -- <2 paths>` | `10b32435`, `dae1786d`, `c78781d7`; no hunk on a delta line |
| linkscan | `python3 tools/linkscan.py --root . <2 files>` | exit 0, 25 internal links |
| pathscan | `python3 tools/pathscan.py --root . <2 files>` | exit 0, 5 path references |
| spellscan | `python3 tools/spellscan.py --root . <2 files>` | exit 0, 885 lines |
| leakscan | `python3 tools/leakscan.py --root . <2 files>` | exit 0, 885 lines, 0 advisory |
| Closed list | `python3 -m unittest discover -s tools -p test_personal_data.py` | exit 0, 11 tests |
| §5 probe | the brief's `grep` | 4 hits, 0 emissions of a weak hash (below) |
| Child pin | `git merge-base --is-ancestor de1049b3 <the child's pin>` | exit 0 |
| `/security-review` | NOT RUN | the delta is markdown, which its own exclusions bar |

No test pins these bullets; none is claimed to have passed.

## Per-commit ledger

| Commit | Read body-free | Findings |
|---|---|---|
| `0b6e6133` (§1 interruption, §5 hashes) | yes, `coldsweep --path` | `PH1`–`PH7`, `PH16` |
| `de1049b3` (§11, §10 opening, index line) | yes, `coldsweep --path` | `PH8`–`PH15` |

## The probes

**§5 probe (A2).** The brief's grep over `instruments tools skills .githooks .github` returned
four hits. `instruments/ccfleet:3519` computes a SHA-1 name, but only inside
`review_log(legacy=True)`, which rebuilds the name an earlier version wrote so `pass_log` can
find an old log; the name written today is SHA-256 and its comment cites §5. `tools/modelguard.py:208`
and `tools/secretguard.py:19,105` are lists of command names, not a hash computed. A wider grep
added `tools/leakscan.py:4152`, a CRC-32 that builds a synthetic PNG in a self-test, exempt by
the format clause. **The house's tools emit no weak hash at HEAD.** A truncation grep found two
SHA-256 digests cut short: 8 hex characters in `instruments/ccfleet:3520` and 12 in
`instruments/ccarchive:797`.

**A1 probe.** Six operation classes, sorted by the bullet's text alone:

| Operation | Limb 1: longer than a session | Limb 2: loss not recoverable elsewhere | Sorted |
|---|---|---|---|
| Board index rebuild (seconds, derived) | no | no | below, clearly |
| A review drain (hours, many headless passes) | unclear: the driver can live as long as the drain | unclear | cannot tell |
| A fleet-wide floor push (minutes, writes to several repos) | no | no | below, yet "a batch of writes to a third party" is on the bullet's own list |
| A history rewrite (minutes, recoverable from the remote) | no | no | below, yet an interrupted one can look finished |
| An archive run that removes its source (minutes) | no | yes | above, yet the bullet's last sentence calls below-threshold "short" |
| The founding case: an hours-long copy, source kept until verified | unclear: a session can outlast hours | no, the source still exists | cannot tell |

**A4 probe.** Twelve rejected options from three of atelier's decision records, graded by the
table's text alone:

| Record | Rejected option | Recorded reason | Grade that fits |
|---|---|---|---|
| 0004 | Dual licence for prose | complexity without a customer | none cleanly; `Improbable` by force |
| 0004 | MIT | no patent grant; breaks uniformity | none |
| 0004 | No licence while private | makes publishing a licensing event | none |
| 0007 | GPG signing | extra tooling for no gain | `Done-but-elsewhere`, which licenses adopting it |
| 0007 | Keyless signing | external tooling on every commit | `Done-but-elsewhere`, likewise |
| 0007 | No signing | authorship spoofable | `Forbidden` only if a security line was set by the owner |
| 0007 | Artefact signing now | nothing published to sign | `Improbable`, clean (a not-now with an input) |
| 2026-08-15 | SQLite store | git cannot merge a binary; record leaves the repo | three at once: `Impossible` (this toolchain), `Forbidden`, `Improbable` |
| 2026-08-15 | Event log | pays in readability | none |
| 2026-08-15 | Issues as git objects | data in refs; third-party tool | `Done-but-elsewhere` |
| 2026-08-15 | Hosted issue tracker | record leaves the repo; an open ruling | `Forbidden`-like, but not a privacy, security or safety line |
| 2026-08-15 | Thin items in one file | leaves two failure classes | none |

One of twelve grades cleanly. Five fit no grade, four fit a grade whose licence contradicts the
rejection or needs a reading the table does not give, and one fits three.

## Findings

Severity, then class under `REVIEW.md` § *When a finding is fixed before use*. An **issue** is
shown happening by a command or a live instance; a **risk** is shown only by a constructed case.

### `PH1` — MODERATE — §1's threshold cannot be applied from where the reader stands

*Class: risk (the silent kind: a rule that does not fire shows nothing).*
The bullet gives three different lines: "long enough to be interrupted" (its second sentence),
"longer than a session, or touching data whose loss is not recoverable from elsewhere" (the
stated threshold), and "a short operation" (the closing sentence, which treats below-threshold
as short). "A session" has no length a reader can know at the start: nothing in the glossary
gives one, and a session can end at any minute, which is the very event the rule is about. The
A1 probe sorts two of six operation classes as "cannot tell", one of them the founding case in
the 340 section README: an hours-long copy whose source is kept until verified is not clearly
longer than a session, and its loss is recoverable from the source. Two more classes that the
bullet's own list covers ("a batch of writes to a third party") sort below the line. And the
closing sentence ("a short operation's interruption is obvious and harmless") contradicts limb
2, under which a short operation on unrecoverable data is above the line.
*Counsel:* state one trigger a reader can test at the start, for example "could the operator,
the connection or the session go away before this finishes, and would a half-finished result be
mistaken for a finished one or cost real work to redo". The examples in the bullet already
teach that reading; the threshold sentence is what departs from it.

### `PH2` — minor — the "or" widens the commission, and the attribution does not say so

*Class: risk.* The principal's words are "long running sessions, especially if they could risk
data integrity": length is the trigger and data integrity raises it. The bullet makes data a
trigger of its own ("or touching data…"), which pulls in short operations that the way-back
bullet above and `DATA-PROTECTION.md` already cover. The closing "(Mike's commission,
2026-08-22: roadmap 340/010)" covers the whole bullet, so the worker's threshold reads as his.
The same holds in §5, where the exemptions and the class line sit under his quoted words.
*Counsel:* mark the threshold and the exemption list as the house's reading, the way other
entries in this repo say "the repo's reading, not a ruling".

### `PH3` — minor — no pointer to the homes that already hold the agent-loop case

*Class: risk.* The bullet says the same shape covers "an agent loop that outlives its session".
`CONCURRENCY.md` § *Surviving an interrupted session* and `AUTONOMY.md` ("Keep the work
resumable") already hold that case in detail, and the bullet links neither (V4). Separately, the
bullet says the test "is not 'is this reversible'", while the situation test *Is the action
reversible?* in the same file still sends a reversible action to "run ungated" with no line for
a long one. The file's own rule is that a generalising ruling gets a precedent line there.
*Counsel:* add the two pointers; consider one situation-test line.

### `PH4` — MODERATE — "what we verify against" holds a choice that is ours

*Class: risk, of the security kind; no demonstration beyond the constructed case.*
A3 is damaged. The exemption says an upstream vendor's published MD5 "is theirs to choose and
checking against it is right". Publishing it is theirs. Relying on it is ours: where a vendor
also publishes a SHA-256 or a signature, choosing the MD5 as the check on a download is a
tamper-relevant use of a weak primitive, chosen by us, and the bullet as written calls it
right. The bullet's own sentence two lines earlier ("MD5 and SHA-1 never serve anything that
must resist tampering") is then contradicted by its exemption for exactly the case where
tampering is the threat: fetched code or data.
*Counsel:* one clause: check against the strongest digest or signature the source offers; a
weak digest alone is evidence against corruption, never against tampering, and say so where it
is the only one on offer.

### `PH5` — minor — silent on truncation and on what a bare hash cannot do

*Class: risk.* The rule's stated reason is that a weak primitive gets copied to where collision
resistance matters. A SHA-256 cut to 8 or 12 hex characters has less collision resistance than
a whole MD5 and passes the rule by its letter; two such truncations are live in the house's
tools (both fine where they stand, as name disambiguators). The same copy argument applies to
them. And "never serve anything that must resist tampering" implies an unkeyed SHA-256 does
resist it, which it does not without a key or a signature; "any hash … SHA-2 or stronger" read
literally would also pass a plain SHA-256 over a password.
*Counsel:* one sentence each: a truncated digest is graded by its kept length; tamper
resistance needs a key or a signature, and a password needs a password hash.

### `PH6` — minor — the exemption list is not closed, and the heading says more than the body

*Class: issue for part (a), shown by a live instance; risk for the rest.* A2 is confirmed on
the main point (no weak emission) and damaged on closure. (a) `instruments/ccfleet:3519`
recomputes a SHA-1 name to find a file an earlier version wrote; it is sound, it is outside
"what we emit" on a careful reading, and no named clause covers reading our own earlier output.
(b) A protocol or a third party's interface that mandates the algorithm is not "a format".
(c) "Any hash or checksum the estate writes" also rules out a non-cryptographic checksum we
choose for speed, though the heading names only MD5 and SHA-1. (d) The heading says "never …
for what we emit"; the body says never for tamper resistance and "out by default elsewhere",
which under this file's header admits a stated reason.
*Counsel:* state the exemption as a test ("the algorithm was fixed by someone or something
other than us, or the value was already written") with the four as examples, and make the
heading match the body.

### `PH7` — minor — the class line names no place to find a standing preference

*Class: risk.* "Where the principal holds a standing preference about a primitive … take the
stated one, or ask." No file in `docs/method` or `docs/build` lists such preferences, so a
reader cannot tell whether one is held; the rule then reduces to "ask about every primitive" or
to nothing. One of its five example classes, encoding, is declared in `CONVENTIONS.md`, the
doc the bullet has just said this rule does not belong in. The line is the worker's
generalisation from the incident in the 330 README, not the principal's words (`PH2`).
*Counsel:* say where stated preferences live (this section, as they are given), and that an
unstated one is chosen and declared, not asked about each time.

### `PH8` — MODERATE — a scoped `Impossible` is a terminal, unwatched "no" on a state of the world

*Class: risk (the kind that grows with use: a record shape copied into every decision record).*
This is the failure the section names. The table licenses `Impossible` as "a terminal
rejection", with no condition. The scope bullet then admits `Impossible` at three scopes that
are states of the world: "this part", "this toolchain" and "this market today", and gives
"impossible *on that part*" as its example. The register takes only `Forbidden`, `Improbable`
and `Not-yet-known-how`. So "Impossible (this toolchain)" is, by the text, a terminal rejection
with no register row and no reopening input, on a barrier the rigour paragraph itself calls "a
state of the world, and states move". The one safeguard is the sentence that a later session
checks the scope, which relies on someone opening the record with no register to send them
there. The same barrier can also be graded `Not-yet-known-how` "at the stated scope" or
`Improbable`, and the text gives no rule to choose (A4, mutual exclusion: the SQLite row in the
probe fits three grades).
*Counsel:* make the licence follow the scope: terminal only at the scope of a law; an
`Impossible` at any narrower scope is a not-now whose reopening input is the part, toolchain or
market changing, and it takes a register row.

### `PH9` — MODERATE — the five grades do not cover the rejections decision records hold

*Class: risk (grows with use once the template asks for a grade).* A4 is damaged on
exhaustiveness. The grades sort barriers to *feasibility*. The source record in the child
grades ideas turned down in research, where the claim is "it cannot be done". The A4 probe
shows atelier's own records mostly reject options that work and lose a trade-off: five of
twelve fit no grade. Four more are mainstream alternatives that are "solved, in a different
context", so they grade `Done-but-elsewhere`, whose licence is "a presumption to adopt". And
`Forbidden` is narrowed here to "a privacy, security or safety line", which leaves out a house
rule such as the record staying in the repo. Yet the rule is universal: "before an option is
rejected, it is graded" and an ungraded rejected option "make[s] an incomplete record". Followed
as written, it produces forced grades, which is a claim stronger than its evidence in every
record (V1).
*Counsel:* bound the rule to rejections that rest on a barrier ("it cannot work, costs too
much, nobody does it"), and say that a preference among workable options states its reason and
takes no grade; or add that case to the table. Decide whether `Forbidden` covers any named
house invariant.

### `PH10` — MODERATE — §11 lands a practice its own home has not adopted, and announces one gap of four

*Class: issue (the contradiction and the missing asks are shown by file reads); the board half
is to confirm at reconcile.* §11 says the decision template "does not ask yet; that is owed".
Found: (1) `docs/decisions/README.md` specifies the Rejected section as "each alternative + why
it lost", which now contradicts §11's "incomplete record" (V5); (2) the child scaffold
`docs/build/templates/docs/decisions/template.md` has no grade either, and it is the copy every
new repo gets (V3); (3) `RECORD.md` § *Decisions* is a third home of the record's shape; (4) no
register of graded rejections exists in atelier, and §11 does not say that is owed; (5) the 18
decision records on file carry no grade, and §11 does not say whether they are swept. A
`coldsweep` of the open tree finds no board item for any of these. §11's own grounding note
warns of this class: "a rule that re-grades past verdicts has to do the sweep, not announce
it". Whether the barred items carry the owed work is checked in act 2.
*Counsel:* one board item naming all five, decided after `PH8` and `PH9`, since the template
should not ask for a grade the table cannot yet give.

### `PH11` — minor — `Forbidden` is terminal in the table and "not-now" in the register bullet

*Class: risk.* The table makes `Forbidden` a terminal rejection. The third practice point,
headed "A not-now grade is watched", lists `Forbidden` first and asks for its "reopening
input", which for this grade is the principal changing an invariant, not something a session
watches for (V5). The source record has the same wrinkle.
*Counsel:* keep the row (a record of invariants relied on is useful) and reword the heading.

### `PH12` — minor — §11's rank is unstated, and the header's range is stale for §10 as well

*Class: risk.* A6: the section count, §10's opening and the index line agree. The header's
"what follows resolves collisions among the design principles §1–9" was left as it stood. The
situation tests already carry a §10 line (*Prevention, or cheap failure?*), so the range was
stale before this delta and §11 widens the gap. §11 can pull against §2's least-surprise and
ladder rung 5 ("keep it simple and consistent"), which favour convention where §11 says a
convention is never a verdict; nothing says which wins. On lens 1's question: §11 is two
things, a method of evaluation (kin to `EVIDENCE.md` §19, which it cites) and a rule for
decision records (whose home is `docs/decisions/`). Neither is a design goal that a build is
measured against, which is what this file's header says its sections are.
*Counsel:* say in one line that §10 and §11 are not rungs: §11 governs how options are judged
before the ladder is applied. Placement itself is the principal's; the lighter fix is that line.

### `PH13` — minor — the promise about the child's record is already overdue, and is not the parent's to state

*Class: issue (shown by a command).* "The child's record becomes a pointer here once its pin
reaches this section." The one child that holds the practice pins a commit of which `de1049b3`
is an ancestor (exit 0), and its record is still the whole record. The sentence states a
child's future state from the parent, against this file's header: "the parent never points
down for truth".
*Counsel:* drop the sentence here; the re-homing is the child's board item.

### `PH14` — minor — the child §11 describes by class is named one hop away, by §11's own pointer

*Class: risk (the irreversible kind applies to anything new; what is pushed stays pushed).
Formed from the disclosed exposure.* §11 keeps to "a private child", as the worked-example rule
requires. It also cites board item `160/150`, which names that child, and §11 then states
things `RECORD.md` says go "by type only" for a private repo: what its review found, and where
its pin stands. A reader joins the name to that state in one step. Nothing sensitive in the
security sense is disclosed, and no person, host or secret is named or inferable from the
delta (A7 otherwise confirmed; the closed-list test is green).
*Counsel:* forward only, per the rule. Dropping the pin sentence (`PH13`) removes half the
join; the review finding is the lesson and may stay.

### `PH15` — note — "as he gave it" sits beside "captured in paraphrase"

*Class: risk.* A5, as far as act 1 can see: the rule paragraph is honest that the principal's
meaning is held "in paraphrase". The teaching case is introduced as "the principal's own, as
he gave it", with a figure ("about 2%") and a conclusion ("industry markup rather than
physics"). If the board holds only a paraphrase, "as he gave it" claims more fidelity than the
record supports. The child's source record carries one sentence of his, consistent with the
rule. To check against item `160/150` in act 2.

### `PH16` — note — "a scanner would fire on every exemption above" is not shown

*Class: risk.* The probe grep is such a scanner in miniature: four hits across the whole tool
tree, none an emission, each dismissed in a line. The house's scanners already carry
allow-markers for this. So the stated reason for leaving mechanisation "a separate, later
question" is weaker than it reads, and the open tree shows no board item holding that question.

## Per-lens answers

1. **Approach and assumptions.** The §1 bullet belongs under the undo rule: the principal made
   that connection himself in the 340 README, and the bullet extends the rule without changing
   it (claim 3 confirmed). Its threshold is not the right line as written (`PH1`, `PH2`). "What
   we emit" is a boundary a reader can apply to code; "what we verify against" is not purely the
   vendor's (`PH4`). §5's placement outside `CONVENTIONS.md` is sound (claim 6 confirmed). §11
   is a method and a record rule, not a design goal (`PH12`). Grounding in one private child's
   record, by class, is real: the reviewer read the source and it matches (claim 9 confirmed in
   its dates and four parts); what it does not support is the stretch from research rejections
   to every rejected option (`PH9`).
2. **Correctness and quality.** Claims 1, 2: `PH1`. Claim 4, 5: `PH4`, `PH5`, `PH6`. Claim 7:
   `PH7`. Claim 8: `PH15`. Claim 9: the licences do not all follow from the barriers (`PH8`,
   `PH11`); the grade-versus-spend line agrees with `AUTONOMY.md`'s floor, which lists spend.
   Claim 10: `PH10`, `PH13`. Claim 11: confirmed as a description; `PH12` on what was left.
3. **Completeness.** The method index line is right. No skill, template or sibling doc restates
   the §1 or §5 rules, so those have one home. §11's record rule has four other homes that were
   not swept (`PH10`). The census file is barred until act 2.
4. **Security and privacy.** Design altitude: the house's tools obey §5 at HEAD; the exemptions
   leave one tamper-relevant choice allowed (`PH4`) and the rule is silent on truncation and
   keyed use (`PH5`). Privacy: `PH14`; no entry of the closed list is breached, and the company
   named in the teaching case is not personal data. Code altitude: `/security-review` discharged
   (markdown only).

## The standing checklist

- **V1** claims against evidence: `PH2`, `PH9`, `PH15`, `PH16`.
- **V2** re-runs: the ledger above; every recorded result reproduced.
- **V3** mirror sites: `PH10`.
- **V4** one home: `PH3`; §5 and §1 have no second statement.
- **V5** contradiction: `PH1` (closing sentence against limb 2), `PH4`, `PH6` (d), `PH10` (1),
  `PH11`, `PH12`. Cross-references read for the rule reached: `EVIDENCE.md` §1 and §19,
  `AUTONOMY.md`'s floor (spend), §8 ("never re-solve a solved problem"), `DATA-PROTECTION.md`
  and `CONVENTIONS.md` by link: each holds the rule cited.
- **V6** security and privacy: lens 4.
- **V7** provenance: stated above and in the brief.

## Assumptions

| | Result | Probe |
|---|---|---|
| A1 | damaged | the six-class sort (`PH1`) |
| A2 | confirmed on emission, damaged on closure | the grep, each hit classed (`PH6`) |
| A3 | damaged | the verify-against choice (`PH4`) |
| A4 | damaged on both counts | twelve rejected options graded (`PH8`, `PH9`) |
| A5 | open until act 2 | `PH15` |
| A6 | confirmed for count and index; header range left stale | `PH12` |
| A7 | confirmed for the closed list; one join by pointer | the test, and `PH14` |

The reviewer's own assumptions, named first and tested: that "session" has a usable length
(it has none, `PH1`); that the exemptions are all non-choices (`PH4`); that a grade's licence
is independent of its scope (it is written so, `PH8`); that §11's practice is in use where it
is stated (it is not, `PH10`).

## Follow-up checklist (for the principal's rulings; nothing applied)

- [ ] `PH1`, `PH2`, `PH3`: one rewrite of the §1 threshold sentence and its closing sentence.
- [ ] `PH4`, `PH5`, `PH6`, `PH7`, `PH16`: one pass over the §5 bullet's scope and exemptions.
- [ ] `PH8`, `PH9`, `PH11`: the grading table's licences, coverage and register wording.
- [ ] `PH10`: one board item for the five adoption gaps, after the table is settled.
- [ ] `PH12`: a line on where §10 and §11 stand against the ladder.
- [ ] `PH13`, `PH14`: drop the pin sentence.
- [ ] `PH15`: check against item `160/150` at reconcile.

No finding is a MAJOR, so under `REVIEW.md` no re-check of the fixes is owed by this pass. The
reviewer's counsel on order: `PH8` and `PH9` before any template change asks for a grade.

### Reconcile

Act 2, written 2026-12-13 UTC, after act 1 was committed unrevised as `e8abb076` and the
orchestrator released the held sibling (9 questions, 3 facts). Opened now for the first time:
the sibling; both delta commits' message bodies; items `160/150`, `160/1500` and `160/1580`
whole; intent records `330/010` and `340/010` whole; the census rows for these rules (`PRI7`,
`PRI25`, `PRI26`, `PRI49`–`PRI55`); and, by grep only, earlier verdicts for the header range.
Act-1 text above is untouched. Three findings were formed at reconcile and are marked so.

**Overall, restated: PASS-WITH-FINDINGS — 0 MAJOR, 5 MODERATE, 10 minor, 4 notes (19 findings,
`PH1`–`PH19`).** No act-1 severity changes. No finding is withdrawn.

#### Against the sibling's facts

- **F1 (the ccfleet legacy SHA-1 name).** Same fact as the act-1 probe; `PH6` (a). The census row
  `PRI25` called the earlier SHA-1 name a defect before it was fixed; at HEAD the written name is
  SHA-256, so the row is stale on that point and the `330/010` note ("no break") is true at HEAD.
- **F2 (the `shasum` sink in `tools/secretguard.py`).** Act 1 read these hits as lists of command
  names and stopped there. That was too quick: see `PH17`, formed here.
- **F3 (header line 14 and the ladder).** `PH12`. One more fact from the earlier verdicts, by
  grep: when §9 was added the same header range was moved from §1–8 to §1–9 in the same change.
  The house's own precedent is to move the range with the section; §10 and §11 did not.

#### Against the sibling's questions

1. **Does the secretguard sink break §5?** Formed at reconcile as `PH17`.
2. **Is the legacy SHA-1 name "what we emit"?** `PH6` (a): it is a read of our own earlier
   output, sound, and covered by no named clause. The bullet gives no test for a permitted
   non-security use; "out by default elsewhere" leaves it to a stated reason, and the code
   states one in its comment. `PH6` stands as written.
3. **The second arm and a one-minute delete.** `PH1` (its last point) and `PH2`: the arm pulls in
   short operations that the undo rule already owns. The sibling's example is a cleaner one than
   the act-1 archive row and sorts the same way.
4. **Can a reader decide which side of "a session" an operation is on?** No: `PH1`.
5. **Does "verification must not carry the whole load" duplicate or contradict a sibling doc?**
   Checked at reconcile. `DATA-PROTECTION.md` § *A verified way back* asks for the restore path
   to be verified *before* a destructive act; the §1 bullet asks for completion to be verified
   *after* a long one. They complement each other. `EVIDENCE.md` §17 (a check in the same
   invocation as the act is not a check) is kin and is not cited. No finding; a pointer would
   help (`PH3`'s counsel covers it).
6. **Is the owed template change, or the child's pointer, on any board item?** No. A grep of the
   whole board, barred items included, finds the template debt only in the closing note of item
   `160/150`, a ticked item ("said owed in the section"), and the census row `PRI55` cites that
   note as where the debt is recorded. A closed item's note is not an owed item. `PH10` is
   confirmed in full as the announce-not-sweep pattern, and `PH13` likewise.
7. **Is §11 a principle in this file's sense?** `PH12`. The sibling adds a point act 1 touched
   only in `PH9`: the header says each principle carries a generalised case, and §11's cases are
   one external illustration and one private child by class, with none from atelier's own
   practice. The A4 probe is the nearest thing to one, and it shows the misfit.
8. **Is "as he gave it" stronger than the record?** `PH15`. Item `160/150` holds the case as the
   principal's ("Aligned meaning + teaching example", dated to him) in a session's paraphrase,
   and §11 follows that paraphrase closely, figure and conclusion included. So §11 is faithful to
   the record, and A5 is confirmed to that extent. "As he gave it" still reads as his wording,
   which the record does not hold. `PH15` stays a note.
9. **Does `Forbidden` conflict with the apex or with §10?** Not considered in act 1. Formed at
   reconcile as `PH18`.

#### Against the authors' account

- **`PH1`, `PH2`.** Item `340/010` proposed the threshold as "plausibly 'longer than a session,
  or touching data whose loss is not recoverable from elsewhere'" and added "the threshold is
  the part to get right". Its landing note says it landed "as this item proposed it", and item
  `160/1500` flags the same thing. So a tentative wording became the rule with no test between.
  That is the authors' own account agreeing with the finding. Severity unchanged.
- **`PH4`, `PH6`.** The `330/010` child sweep had to class things the bullet does not name. It
  filed a third party's signing scheme and a network handshake under "exempt by format", and
  it called four protocol uses "exempt only if the device offers nothing stronger". The second
  is the strongest-on-offer test that `PH4`'s counsel proposes, already applied by a sweeper
  and absent from the text. The first is `PH6` (b). Both findings are confirmed by use.
- **`PH7`.** The class line is carried from item `330/010` ("carry the class, not just the
  instance"), an agent's proposal, tidied on 2026-11-16 as "agent work". Confirms the
  attribution point in `PH2`.
- **`PH10`.** The census rows agree on two parts: `PRI54` ("no register exists in this repo …
  the rule cannot be walked here yet") and `PRI55` (the template has no grade slot).
- **`PH12`.** The `160/150` closing note gives the authors' reason for the placement: "it is a
  standard designs are measured against". Act 1's answer differs (a method and a record rule,
  not a design goal) and is left standing for the principal to weigh; the note does not address
  the ladder.
- **`PH14`.** Confirmed with the item open: item `160/150` names the child and describes its
  stage. The two commission READMEs and item `340/010`, all outside the delta, also name a child
  beside an account of what one of its sessions did. Those are records, kept as written.
- **`PH16`, amended.** The mechanisation question was answered after the bullet landed: item
  `330/010` closed it on 2026-11-20 with a measurement (6 true lines in 1,600 hits across the
  children) and "no scanner". So the decision rests on evidence, which act 1 could not see. What
  remains is smaller: the bullet still calls it "a separate, later question" and gives a reason
  ("would fire on every exemption") that the census row `PRI25` also disputes. Stays a note.
- **The commit bodies** add nothing against any finding. `0b6e6133`'s body says "a long or
  irreversible operation", a third wording of the §1 trigger beside the two in the bullet.

#### Findings formed at reconcile

##### `PH17` — minor — a house guard names bare `shasum` as a safe sink, and §5 gives no clause to place it (formed at reconcile)

*Class: issue (shown by a file read and by the house's own classing).* `tools/secretguard.py`
lines 19 and 105 let a secret's output through when it is piped into `sha256sum`, `sha512sum`,
`shasum` or `wc`, "which is how a secret is compared without being shown". A bare `shasum`
computes SHA-1. The `330/010` child sweep counted "a bare `shasum`, which defaults to SHA-1" in
a how-to as a break of this rule. By that same reading the guard blesses a command that emits
a SHA-1 fingerprint, and the atelier sweep's "no break found" passed over it. Whether it *is*
a break is not findable from the bullet: the digest is a fingerprint we write (in scope by the
first sentence), it resists no tampering (so "out by default"), and nothing says whether a
guard's allowlist counts as emitting. The practical harm is small: SHA-1's weakness is
collisions, not the comparison this serves.
*Counsel:* either drop bare `shasum` from the sink list or require `-a 256`; and let the §5
rewrite (`PH6`) say that a command we recommend or permit counts as one we emit.

##### `PH18` — note — `Forbidden` does not ask §10's question (formed at reconcile)

*Class: risk.* No conflict with the apex: the grade leaves the invariant the principal's to
change, which is how adaptation is meant to reach a line he set. Against §10 there is a mild
pull. §10 and its situation test ask of every prevention whether the failure could be made
cheap instead, and say an undeclared choice is the defect. A `Forbidden` grade is a prevention
that is recorded as terminal without that question being put.
*Counsel:* one clause in the `Forbidden` row: cite the invariant and say that it is a
prevention chosen on purpose.

##### `PH19` — note — the record §11 points to holds a real person's name that is not on the closed list (formed at reconcile)

*Class: risk (already published; forward only).* Item `160/150`, written 2026-07-25 and cited by
§11, names the founder of the company in the teaching case. Its own closing note says "the
person's name is not on the closed personal-data list", which is why §11 names the company
only. `docs/PERSONAL-DATA.md` counts "real people's names" and lists none but the author's. The
delta itself is clean; the gap is in a record that predates it, and the closed-list test cannot
see an unlisted string. It is the principal's to say whether a public figure's name in a
record needs an entry or the list's "what counts" needs a line for public figures.

#### Assumptions, restated

A5 moves from open to **confirmed against the record, with `PH15`'s wording point left**. A2 is
amended by `PH17`: no weak hash is *computed* by the house's tools at HEAD, and one guard
permits a weak default. The rest stand as in act 1.

#### Follow-up checklist, additions

- [ ] `PH17`: with the §5 pass; a one-line change to the sink list if he rules it a break.
- [ ] `PH18`: with the grading-table pass.
- [ ] `PH19`: his ruling on public figures and the closed list.

No MAJOR was found in either act, so no re-check of the fixes is owed by this pass.

---

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-13)

The brief-writer held this file outside the tree from the day the brief was written; it was
never committed. Headless orchestrator 760bd378-0825-4a99-885f-dbdad03daaca (Opus 5.5, off-tier,
forms no finding), started by drain session 0c4e71bc-fe98-49a7-969d-5b0d98d7c08b, released it to
the reviewer only after act 1 was committed and pushed as `e8abb076`, and folds it here verbatim
after act 2. Release message, as sent: act 1 committed unrevised; the sibling and the brief's
barred records now open; append `### Reconcile` beneath the verdict, never revising act 1; same
write, load and public-repo rules as act 1. Refused tool calls: none, the orchestrator's or the
reviewer's (its log records none in either act).

# Deferred sibling — `2026-11-29-1925-principles-interruption-hashes-first-principles-cold` (`160/1500`)

Held by the orchestrator. Open only after act 1 is committed. Written 2026-11-29 UTC by an Opus
5.5 subagent worker of headless brief-writer session 8a554ca5; it wrote none of the delta and
forms no finding. These are the worker's own attack angles: a floor, never a fence. By count: 9 questions, 3 facts.

## Facts the brief-writer observed (at HEAD `78bf586e`)

- **F1.** The brief's §5 grep returned 4 lines. The one constructor call is
  `instruments/ccfleet` `review_log` (about line 2938): the current name is SHA-256 (since
  `b95db160`, 2026-11-24, which cites §5), and SHA-1 survives only in a `legacy=True` branch that
  re-derives an earlier SHA-1 name so a pass cut off before the change still finds its log. A
  census row (`PRI25`, 2026-11-23, written before that fix) calls it a defect; the `330/010` DONE
  note of 2026-11-16 says the atelier sweep found "no break". Whether re-deriving an old weak name
  to read it back is "emitting" is question 2.
- **F2.** `tools/secretguard.py` (lines 19 and 105) treats output piped into a bare `shasum` as a
  safe sink. A bare `shasum` defaults to SHA-1; the `330/010` child sweep counted "a bare `shasum`"
  as a break of the rule when it met one in a child's how-to. `tools/modelguard.py:203` lists
  `shasum` and `md5` as command names only.
- **F3.** `PRINCIPLES.md` line 14 still says the ladder resolves collisions among "design
  principles §1–9", and the precedence ladder has six rungs that name no section numbers; §10's
  first line was changed to "Principles §1–9", so §10 and §11 sit outside the header's count. The
  folded item `160/1580` flagged this and left it for this pass.

## Questions

1. Does the secretguard `shasum` sink (F2) break §5? It hashes a secret's output to hide it, so it
   is arguably tamper-relevant or confidentiality-relevant, not a convenience key. Which clause of
   §5 governs it, and is the answer findable from the text?
2. Is the ccfleet legacy SHA-1 name (F1) "what we emit", or "what we verify against"?
   `usedforsecurity=False` declares that it is not security use; §5 says weak hashes are "out by default elsewhere too". Does the
   bullet give a reader a way to tell a permitted non-security use from a break?
3. §1's threshold has two arms joined by "or". A one-minute `rm -rf` of unrecoverable data is over
   the threshold by the second arm, but it is not interrupted in any useful sense. Does the rule
   fit it, or does the second arm belong to the undo rule above?
4. "Longer than a session": a session's length is not a fixed quantity (headless runs, resumed
   sessions, compaction). Can a reader decide in advance which side an operation is on?
5. Does §1's "verification must not be asked to carry the whole load" duplicate or contradict
   anything in `DATA-PROTECTION.md` or `EVIDENCE.md` on verification after a destructive act?
6. §11 says the child's record "becomes a pointer here once its pin reaches this section", and
   that atelier's decision template's grade question "is owed". Is either on any board item, or is
   this the announce-not-sweep pattern §11's own grounding note names?
7. Is §11's table a principle in `PRINCIPLES.md`'s sense (with a generalised case from atelier's
   own practice), or a decision-record rule whose home is `docs/decisions/` or `EVIDENCE.md`? It
   carries no atelier-grounded case: its grounding is a private child described by class only.
8. The teaching case names a company and attributes the case to the principal "as he gave it", but
   the board holds his meaning only in paraphrase. Is "as he gave it" stronger than the record?
9. `Forbidden` says reopening it "means the principal changes the invariant, never a cost or
   technology input". Does that conflict with `00-APEX.md`'s adaptation half, or with the posture
   section §10 (strength is what you are free to do)?

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

# Review log — atelier 160/1500 (cold pass, PRINCIPLES.md §1/§5/§11 + method index)

Reviewer: Fable subagent, model id claude-fable-5-2. Worktree:
/Users/mike/worktrees/fable/atelier-160-1500-0018/atelier. HEAD f278cb98 (claim commit).
Started 2026-12-13T00:21Z. Load at start: uptime load averages 9.10 10.02 7.40.

## Act 1 steps

1. `uptime`; read the brief whole (324 lines). Barred set noted (sessions, prior verdicts, commit
   bodies, 160-section items beyond title, three intent records beyond line 1, the census file,
   the held sibling).
2. `git merge-base --is-ancestor de1049b3 HEAD` exit 0; same for 0b6e6133 exit 0.
3. `python3 tools/coldsweep.py --root W --commit 0b6e6133 --path docs/method/PRINCIPLES.md`:
   41 insertions, two bullets (§1 interruption, §5 hashes). Body not printed.
4. `coldsweep --commit de1049b3 --path docs/method/PRINCIPLES.md --path docs/method/README.md`:
   §11 added (87 lines), §10 opening reworded to "Principles §1–9", index line edited.
5. `git log --oneline de1049b3..HEAD -- <2 paths>`: 10b32435, dae1786d, c78781d7 (same three the
   brief lists).
6. `git show --format= -U0 <c> -- docs/method/PRINCIPLES.md` for the three later commits (format
   empty, so no body): only 10b32435 touches PRINCIPLES.md, one line at 284 (`commands/` dropped
   from a §6 surface list), not a delta line. README.md drift since de1049b3 (`git diff de1049b3
   HEAD -- docs/method/README.md`): STORAGE line, signing line, a skill rename; none on the
   PRINCIPLES index line. Brief's "none touches a delta line" re-driven: holds.
7. Read PRINCIPLES.md 1-84, 192-264, 321-345, 496-570, 571-759 (header, §1, §5, §8 head, §10,
   §11, ladder, situation tests). Read REVIEW.md 445-640 and 774-862 (checklist, lifecycle,
   fix-before-use classes). Read both section READMEs (330, 340) whole; first line only of
   160/150.
8. Floor re-run, each `nice -n 10 python3 tools/<s>.py --root W docs/method/PRINCIPLES.md
   docs/method/README.md`, exit read directly: linkscan 0 (25 internal links), pathscan 0 (5 path
   refs), spellscan 0 (885 lines), leakscan 0 (885 lines, 0 advisory). Matches the brief.
9. §5 probe, the brief's grep over instruments tools skills .githooks .github: 4 hits.
   - instruments/ccfleet:3519 `hashlib.new('sha1', key, usedforsecurity=False).hexdigest()[:8]`:
     inside `review_log(..., legacy=True)`; read lines 3506-3521 and 3574-3584: it only rebuilds
     the name an EARLIER version wrote so `pass_log` can find an old log; the current name is
     `hashlib.sha256(key).hexdigest()[:8]` and its docstring cites PRINCIPLES §5. Not an emission.
     No exemption clause names "reading our own earlier weak-hash output".
   - tools/modelguard.py:208 and tools/secretguard.py:19,105: command-name allowlists (`shasum`,
     `md5` as words a shell command may contain), not a hash computed. Not an emission.
   Wider grep (crc32|adler32|xxhash|md5|sha1|hashlib.|createHash): one more class,
   tools/leakscan.py:4152 `zlib.crc32` building a synthetic PNG chunk in a self-test: exempt by
   the "format that mandates its checksum (PNG's CRC-32)" clause.
   Truncation grep (`hexdigest()[:N]`, `.digest('hex').slice`): instruments/ccfleet:3520 (8 hex =
   32 bits of SHA-256, a file-name disambiguator) and instruments/ccarchive:797 (`keyId`, 12 hex
   = 48 bits of SHA-256). Both compliant by the bullet's letter; the bullet is silent on
   truncation.
   RESULT for A2: no weak-hash emission in the house's tools at HEAD.
10. Greps of docs/method, docs/build, skills, README.md, CLAUDE.md for md5/sha1: no mirror or
   contradicting statement outside PRINCIPLES.md §5. No `checksum` statement in a sibling doc.
11. EXPOSURE (disclosed): a hand-written `grep -rn` for section-count phrases and "first
   principles" was meant to exclude the barred stores and did not (the `grep -v` prefix was
   wrong). It printed single matching lines from barred files: item 160/150 lines 2, 5, 11, 26;
   item 160/1500 lines 16, 42; item 160/1580 line 17 (a fragment saying the header's §1-9 range
   omits §10 and §11 and is left for this pass); three session-file heading lines; and one-line
   fragments of two prior verdicts on other subjects (a posture pass, lines 59 and 325: the
   "other nine" wording and that no "nine principles" total existed). Nothing further was opened.
   The header/ladder question was already raised by the brief (claim 11, lens 1, A6) and noted by
   me at step 7 before this grep. One fact was learned that I would not otherwise hold before act
   2: line 2 of item 160/150 names the child repo that §11 describes by class only. From here on
   every sweep goes through tools/coldsweep.py with the brief's exclusions.
12. Rules on naming private repos read: PROPAGATION.md 320-350, 694-704, 893-902; RECORD.md
   531-568; PERSONAL-DATA.md 1-60. Result: a worked example in doctrine prose says "a private
   child" (§11 does); a private repo's state (findings, pin lag) goes by type only in a public
   record; naming in other contexts is allowed.
13. `python3 -m unittest discover -s tools -p test_personal_data.py`: exit 0, 11 tests OK. (A
   first run as `-m unittest tools/test_personal_data.py` errored on an import path, my
   invocation, not the tree.)
14. Cross-reference targets read for the rule reached (V5): EVIDENCE.md 489-500 (§19 heading is
   the sentence §11 quotes; its first line says an impossibility claim is a claim, §1);
   AUTONOMY.md 130-140 (the floor lists Spend); PRINCIPLES.md 356 (§8 "never re-solve a solved
   problem"). All three reach the rule cited.
15. coldsweep with the brief's four exclusions for
   "decisions/template|Done-but-elsewhere|Not-yet-known-how|grade a rejection|rejected
   options|reopening input": 10 hits over 875 files, all in PRINCIPLES.md §11 except an
   unrelated board README and a pathscan test. No open-tree board item carries the owed
   template change; no register of graded rejections exists; no decision record uses a grade.
16. `diff docs/decisions/template.md docs/build/templates/docs/decisions/template.md`: differ
   only by the child scaffold's Review line; both have `## Rejected` as "<alternative>: <why it
   lost>", no grade. docs/decisions/README.md 14-19 specifies Rejected as "each alternative +
   why it lost". `grep -l "^## Rejected" docs/decisions/*.md | wc -l` = 19 (includes template:
   18 records + template; counted as "19 files").
17. A4 probe: read the Rejected sections of ADRs 0004, 0007, 2026-08-15-0610 (12 rejected
   options) and 0006 (3 more, read, not tabled). Graded each by §11's table text alone; table
   in the verdict. Clean single fit: 1-2 of 12.
18. A1 probe: sorted six operation classes by the bullet's text alone; table in the verdict.
   Sibling homes for interruption found by grep: CONCURRENCY.md § Surviving an interrupted
   session (867 on), AUTONOMY.md 206 "Keep the work resumable". GLOSSARY.md has no entry
   giving "session" a length.
19. Grounding re-drive (read-only, one private child, reported by count): `grep -rlE
   "Done-but-elsewhere|Not-yet-known-how"` over the sibling checkouts found the vocabulary in 1
   child. Read that child's source decision record (149 lines). It confirms: dated 2026-07-25;
   cold-reviewed 2026-07-27; addendum 2026-09-27 on the principal's rulings adding the fifth
   grade (Forbidden), the scope field, the register and the grade/spend line. Its template asks
   for the grade. Its scope is ideas rejected in research (feasibility), and its register
   sentence also names Forbidden. NOT re-driven: the "two earlier never verdicts not re-graded"
   sentence (that sits in the child's verdict; not opened).
   Child's atelier pin read from its onramp; `git merge-base --is-ancestor de1049b3 <pin>` exit
   0: the pin already includes §11. The child's record is still the whole record, not a
   pointer.
20. First lines only of 330/010, 340/010, 160/1500, 160/1580 read (titles).
21. /security-review NOT RUN: the delta is two markdown files, which that command's own
   exclusions bar; discharged on those grounds (brief lens 4).
22. Left out, and why: the census file and every prior verdict (barred until act 2); the delta
   commits' bodies (barred); children's own copies and boards (non-goal), bar the one source
   record in step 19; full test suite (load; no test pins these bullets).

## Candidate findings (act 1) — evidence pointers

PH1 threshold (steps 7, 18). PH2 "or" vs "especially if" (340 README vs line 56-57). PH3 no
pointer to sibling homes; reversible test (step 18; ladder lines 683-688). PH4 verify-against
choice (lines 252-253). PH5 truncation and purpose (step 9). PH6 exemption list not closed
(step 9; heading vs body). PH7 class line has no home (grep step 10 + CONVENTIONS line 60).
PH8 scoped Impossible is terminal and unwatched (lines 616, 624-630, 637-638). PH9 grades not
exhaustive (step 17). PH10 adoption gaps (steps 15, 16). PH11 Forbidden under "not-now"
(616-617 vs 637). PH12 header range and rank (line 14, 500, 716). PH13 pointer promise (step
19). PH14 name one hop away (step 11, 12). PH15 "as he gave it" (line 583 vs 581-582). PH16
"a scanner would fire on every exemption" (step 9: 4 hits, 0 emissions).

## Sound (act 1)

Delta in tree; later commits touch no delta line; floor scanners exit 0; no weak-hash emission
in house tools; cross-references reach their rules; closed personal-data list test green;
§10 opening and the index line count correctly; placement of the §1 bullet under the undo rule
matches the principal's own words in the 340 README; §11's dated grounding matches the source
record.

## Act 1 close (2026-12-13T00:3xZ)

23. Correction to step 16: 18 decision records carry `## Rejected` (19 files less the template).
24. Verdict appended to the brief below a `---` divider; Status line updated. Gate scanners on
   the brief, each `nice -n 10 python3 tools/<s>.py --root W <brief>`: datescan 0, spellscan 0,
   wrapscan 0, reviewscan 0, linkscan 0, leakscan 0. pathscan exit 1 with 2 findings, both at
   brief line 272 (the brief-writer's own mention of two retired record files in the barred
   list), not in the verdict text; left untouched as not mine to edit.
25. No tool call was refused by a hook or a deny rule in act 1.
26. Verdict: PASS-WITH-FINDINGS, 0 MAJOR, 5 MODERATE (PH1, PH4, PH8, PH9, PH10), 9 minor (PH2,
   PH3, PH5, PH6, PH7, PH11, PH12, PH13, PH14), 2 notes (PH15, PH16). Sibling not opened.

## Act 2 (reconcile), 2026-12-13 UTC

27. Orchestrator released act 2; `git log --oneline -2` shows act 1 committed as e8abb076 on
   top of f278cb98. Read the held sibling (the one released path): 3 facts, 9 questions.
28. `git log -1 --format=%B` for 0b6e6133 and de1049b3 (bodies). 0b6e6133's body words the §1
   trigger as "a long or irreversible operation". Nothing else bears on a finding.
29. Read items 160/150, 160/1500, 160/1580 whole. 160/150: the principal's meaning and the
   teaching case are held in a session's paraphrase dated to him; §11 follows it closely. Its
   closing note says the template debt is "said owed in the section" and that the person's name
   is not on the closed list; the item text above names that person and the child.
30. Read 340/010 and 330/010 whole. 340/010 proposes the threshold as "plausibly ..." and "the
   threshold is the part to get right"; landing note says it landed as proposed. 330/010: the
   class line and exemptions are the item's proposals; the child sweep (30 repos, 1,600 hits, 6
   true) classed protocol uses "exempt by format" or "exempt only if the device offers nothing
   stronger", counted a bare `shasum` as a break, and closed the scanner question with "no
   scanner" on 2026-11-20.
31. Census rows by grep (PRI7, PRI25, PRI26, PRI49-PRI55): PRI54 says no register exists here;
   PRI55 says the template has no grade slot and cites 160/150 for the debt; PRI25's defect
   note predates the ccfleet fix.
32. `sed -n 14,24p; 100,106p tools/secretguard.py`: SAFE_SINKS includes bare `shasum`; the
   docstring says a digest is how a secret is compared without being shown. -> PH17.
33. `grep -rn -i "decisions/template|grade slot|ask(s) for the grade" docs/roadmap
   docs/ROADMAP.md`: one hit, the closing note of ticked item 160/150. No open item. -> PH10
   and PH13 confirmed.
34. `grep -n -i verif docs/method/DATA-PROTECTION.md`: § A verified way back (verify the restore
   path before the act). Complements §1's verify-after; no finding (sibling Q5).
35. `grep -rn "§1–9" docs/reviews`: one earlier verdict records that the header range moved
   §1-8 -> §1-9 when §9 was added. Precedent for PH12.
36. `grep -n -i adaptation docs/method/00-APEX.md` (headings): no conflict with Forbidden; §10
   pull recorded as PH18.
37. Reconcile appended beneath the verdict; act-1 text untouched (`git diff e8abb076` on the
   brief: 141 insertions, 1 deletion, the deletion being the Status line). Three findings formed
   at reconcile: PH17 minor, PH18 note, PH19 note. PH16 amended in its reconcile note only.
38. Gate scanners on the brief: datescan 0, spellscan 0, wrapscan 0, reviewscan 0, linkscan 0,
   leakscan 0. pathscan not re-run: its two act-1 findings are in the brief-writer's text.
39. No tool call was refused by a hook or deny rule in act 2. Sibling not folded (the
   orchestrator's job). No commit, no push.
40. Final: PASS-WITH-FINDINGS, 0 MAJOR, 5 MODERATE, 10 minor, 4 notes (PH1-PH19).
