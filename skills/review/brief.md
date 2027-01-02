---
action: brief
description: Write a peer-review brief and run an independent review of work before it is trusted — atelier's enforcement half. Use when work earns a review — the trigger is commitment, not artefact: a design others will build to, a decision that forecloses alternatives, or a diff that ships (structural/first-of-kind work, doctrine, a silent-failure surface, anything irreversible or public) — when the user asks to review a design/diff/branch "properly", or to draft the brief a fresh session will run cold.
---

<!--
  STAMPED COPY, NOT A SECOND SOURCE. The canonical trigger, calibration and
  lifecycle live in docs/method/REVIEW.md (bundled with this plugin). This
  skill compresses them for the point of use; narrowing-free — it may compress
  the parent, never contradict it. (2026-07-19 cold-pass F3: this file was an
  unmarked copy still carrying the artefact-grammar trigger the parent had
  retired — the same drift class as the reviews template, one sweep later.)
-->

# Atelier — the peer-review lifecycle

A doctrine that is *read* is not a doctrine that is *complied with*. Documents
inform; the review is what enforces. The work makes the claim; the review earns
the right to believe it. Full doctrine: `docs/method/REVIEW.md`, bundled with
this plugin under the plugin's own install directory (and `ECONOMICS.md`
beside it for which reviewer, and whether work earns a review at all).

## Which work: named, or the plan's unbriefed list

With a subject named after `/atelier:review brief` (a design, a diff, a
branch), brief that. With none, run `/atelier:review plan` ([`plan.md`](plan.md))
and take the work from its **owed, not yet briefed** list: the plan is the one
finder of owed reviews (the principal, 2026-11-24, verbatim: *"Also I think
/atelier:review brief should use /atelier:review plan to find the work that
requires a brief to be written"*).

**No brief is started, by you or by a writer you launch, until the item holds a
`Review bar` note that says owed.** With no subject named, the plan's step 1a
writes those notes. With a subject named, answer the bar on its item yourself
with `tools/reviewbar.py record`, or write the brief on the principal's word
with `--result ordered`. Show him what was answered not owed in the same table
as what will be briefed, before the first writer starts.

Never brief a review of work this session
built; leave that one on the list and say so.

## First: does the work even earn a review?

**The trigger is commitment, not artefact** — ask *what will come to rest on
this once it is trusted*; the question parses the same holding a paragraph, a
plan, or a patch. Ceremony is *spend* — apply it in proportion to the cost of
being wrong, not uniformly. **Earns the full ceremony:** a design others will
build to or a decision that forecloses alternatives, first-of-kind or
structural work, a silent-failure surface (a check whose green exit is read as
"safe"), doctrine text that adds or changes a rule, anything irreversible or
public. **Self-verifying** (tests + dogfooding over already-reviewed
machinery): most routine, mechanical changes. **The bar:** the intent record
answers what will rest on the work, its worst failure, and why the tests, the
floor and normal use would not surface that failure; with no answer to the
last, no pass is owed. Never a pass of its own: a correction that adds no rule,
a sync to a reviewed source, a loud-failing fix to a reviewed, tested tool (a
narrowing counts only when it reds both ways it can be wrong: too tight, and
not holding).
"Doctrine by function" (rule 3) decides who rules on findings, not whether a
pass is owed. If it doesn't earn one, say so and stop — don't manufacture
ceremony (REVIEW.md § *Whether work earns a review at all*).
That proportion decides whether a review is owed and of what kind, never how
much of one runs: once owed, no budget thins it.

## Independence is the core, not capability

The builder is the worst-placed judge of its own work — it shares every blind
spot that made it. So the reviewer must have **fresh context**: a separate
session, even the *same model*, delivers most of the value (independence +
different blind spots + fresh context). A more capable tier is a *multiplier* on
top, deployed where stakes are highest — not a precondition. **Run the review
cold**, not in the window that built the work.

## Writing the brief (the ask, on top)

A good brief is falsifiable and attackable, and it is never cut to fit a
budget. Every part below that applies goes in. A cheaper shape, such as a
leaner brief, a dropped re-run line or one reviewer shared across several
passes, is a downgrade and not an option to offer. Out of allowance, stop at a
safe point and record the pause; the work resumes when the budget replenishes.
Canonical: `REVIEW.md` § *When to review — inline or batched*, the paragraph
*Budget decides how many reviews run and when, never how a review is run*,
which also lists the whole process at both scales, the pass and the brief.
Include:

1. **Subject under review** — point at the exact thing: the commits / files /
   branch if it's built, the design record or decision if it isn't; include
   anything machine-local that no other review will catch. Where a commit's
   message body is barred until phase 2, **name the command that reads it
   body-free**: `tools/coldsweep.py --commit <sha> [--path <p>]` (subject,
   stat and diff, never the body, with rule-2 barred files left out and, with
   no `--path`, the board store too; name a board file with `--path` only where
   it is the delta). Say why plain `git show` is barred: it prints the body
   before the diff, and reading is atomic (`REVIEW.md` rule 1). **Give the reviewer's
   `tools/coldsweep.py` sweep command one `--also-exclude` for every path the
   brief's *Deferred reading* section bars**, not only the queue pointer: a
   path the section lists and the command does not exclude is read by the
   sanctioned command itself (2026-09-25, SK9).
   **And name the check that the reviewer's tree has the delta at all:**
   `git merge-base --is-ancestor <landing commit> HEAD` exits 0 before any
   reading starts, and an orchestrator merges `origin/main` into the review
   branch before it spawns, because a review branch forked before the delta
   shows the reviewer a tree with nothing to review (2026-10-03, DK8).
   **Tell the reviewer to skip the session-log step of its read order** — in
   the brief and in the spawn prompt, which should not say "read everything
   first": the log is on rule 2's barred list, and the reviewer meets the
   author's words before the brief if it reads its tail (`REVIEW.md` rule 2,
   *the reviewer's start-up reading*; `160/910`).
2. **Why it earns a review** — name the worst failure mode (e.g. a false negative
   that manufactures confidence).
3. **Scope, and the four lenses — run all four.** Scope is the whole
   commitment, never just the artefact in hand: intent, decisions,
   assumptions, design, docs, code, test code, real-world behaviour
   (exercised live where possible; an impossibility claim states its
   grounds). Non-goals are the only legitimate narrowing, and the narrowing
   is itself reviewable. The lenses organise that scope, never bound it:
   - **Approach & assumptions** (most important): *is this the right problem,
     solved the right way?* Attack the load-bearing assumptions **by name**.
   - **Correctness & quality**: does it do what it claims; honest about done vs
     stubbed; any overclaim or silent scope-cut.
   - **Completeness / harvest**: what it should have covered and didn't; what it
     duplicated or ignored.
   - **Security & privacy** — a must on every review, never a specialist
     add-on: design-altitude exposure, over-collection and
     privacy-by-design-weakness, through code-altitude injection, XSS,
     authn/authz and secret handling; *likely* vectors checked against open
     catalogues (OWASP Top 10 / ASVS), not recalled. Where the harness ships
     a security scanner (Claude Code's `/security-review`), aim it at the
     in-scope diff where it can reach one — the floor under the lens, never a
     discharge of it; where it can't reach the work, or the work has no
     surface, one explicit line with grounds. A clean pass over a file class
     the scanner's own exclusions bar (markdown, for `/security-review`) is
     definitionally empty — weigh it as nothing. Never run it over a brief
     carrying deferred material before findings are committed.
4. **Load-bearing assumptions to attack** — list them as falsifiable claims,
   under a `##` heading that says *claims* or *assumptions*: that is how
   `tools/checklist.py` finds them. The reviewer must *damage each with a probe
   or confirm it by re-driving* — not reason about it.
5. **Re-run every "live-proven" claim in scope.** A recorded proof is a claim that
   can be stale by the commit that recorded it. The reviewer re-runs the work's
   asserted proofs; a proof that no longer reproduces is a finding. A proof you
   have not re-run is not one you can close on. The brief-writer runs every
   re-run line once, from where the brief says to run it, before writing it
   down; a worker under an orchestrator hands a full-suite line to it to run
   before the brief lands (`320/910`). For this repo's Python tests the line is `cd tools && python3 -m
   unittest test_<name>` (or `python3 -m unittest discover -s tools -p
   'test_<name>.py'`); the dotted `python3 -m unittest tools.test_<name>` raises
   `ModuleNotFoundError`, because the test files import their siblings as
   top-level names. The same goes for every environment fact and file name the
   brief states (the interpreter's version, a file it says exists): read it
   off the machine before writing it down, never from memory (AR7).
   **One of these lines is the reviewer's checklist command**, with this brief's
   path and one `--commit` per landing commit (none for a design):
   `python3 <atelier>/tools/checklist.py --brief <brief> --commit <sha>`. An
   exit 2 when you run it is yours to fix.
6. **Two header lines** — `**Board:** <the board item's file>` (or `none —
   <grounds>`) and `**Status:** <state, with its ISO date>`, above the first
   `##` heading. `reviewscan` warns, never blocks, on a new file without them.

## Running it and landing the verdict

Reproduce the floor first (build, tests, any selftests). Work the lenses and the
assumptions. **Run the standing checklist unasked** (`REVIEW.md` § *The
standing checklist*; a brief need not list it). `tools/checklist.py` prints it
as one list with the repo's own lines and the brief's. The shared lines: V1 no
claim stronger than its evidence · V2 re-run every recorded proof in scope · V3 a
changed rule swept to every mirror site · V4 one fact, one home · V5 no internal
contradiction · V6 security & privacy · V7 a rule-4 pass states its spawn
provenance. A line
with nothing to bite on is discharged in one line with grounds. Land findings
numbered, each with the reasoning from evidence to conclusion and a counselled
fix where you can. **Record your method beside them**: what you examined, in
what order, for which of the brief's checks, and what you left out and why;
every check with its exact command or file and line, and its result; and for
every finding and every non-finding, the evidence and the criterion that decides
it. The method is as much the result as the verdict is: a third party should be
able to re-run it and reach the same verdict, and a verdict they cannot is
incomplete (`REVIEW.md` § *The lifecycle*, the principal's ruling of
2026-11-15).
Close with a verdict (**Sound**, **Sound with findings** or **Not ready to
use**: they judge the work, never the review, and `REVIEW.md` § *The lifecycle* step 3 defines
them and how to report one) appended below a divider in the brief, so the brief and its
verdict live together as the record. **Who applies a finding depends on what was
reviewed** (`REVIEW.md` rules 3 and 4):
- **Ordinary code:** the author may apply a finding, re-drive it the same
  session, and record `[fixed]`, `[backlog]` or `[rejected: grounds]`. A finding
  fixed but not re-driven is not closed.
- **Self-authored doctrine** (judged by function, not file type, so a skill,
  template, schema or gate counts): **the author applies nothing on its own.**
  It records the verdict verbatim. The findings are the principal's to decide,
  after he has the plain-language account the apex requires. And the review
  itself must come from a session the author neither started nor instructed
  (rule 4's single criterion): an author-spawned agent fails it, and so does
  an author-written brief queued into a batch the author scheduled.

**Deferred material lives in its own file** — `<slug>.deferred.md`, never a
section below a divider in the brief. Reading is atomic: a deferred section is
consumed by the act of reading the brief it sits in, which made the old rule
unfollowable rather than merely unfollowed. Open the sibling file only once
your own findings are durably written, then fold it into the brief below the
verdict and delete it — split for the duration, one file at rest.
`reviewscan` reds a brief that carries a deferred section with no verdict —
keyed on `deferred`/`seeded` heading vocabulary, so use those words for the
section name; a renamed section escapes the net (the doctrine names this
limit).
