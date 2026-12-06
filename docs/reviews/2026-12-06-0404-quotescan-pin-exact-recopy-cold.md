# Cold review — `quotescan` passes a floor copy that is exact at its own pin (`160/2040`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2040-rule-4-cold-pass-queued-quotescan-pin-exact-recopy.md`
**Status:** QUEUED, 2026-12-06 — briefed, not started; waiting on the principal's approval of
the review tier. No pass has run.

Briefed 2026-12-06 UTC by a headless Opus 5.5 brief-writer (transcript `cb2fea4d`), started by a
fleet health sweep (orchestrator session `5ceec9c9`), writing this brief only. Fable-gated: it
runs only in a drain the principal approves.

**Pass type:** code cold pass on a floor guard, per `docs/method/REVIEW.md` rule 4. The change
narrows what `quotescan` reports on every child's stamped copy of the always-confirm floor:
a guard that judges the floor is doctrine by function (`skills/review/brief.md`: "a skill,
template, schema or gate counts"), so findings are recorded and the principal rules on them
(rule 3).
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the
pass. A session that cannot run on it stops (rule 4).
**Approval:** owed to the principal before the pass runs; this brief does not supply it.
**Where it can run:** any full-history checkout of this repo (the guard reads the floor at a
pin, so a shallow clone changes its behaviour). No live system is read or written.
**Size of this pass:** medium: one commit, about 340 lines added across five files, most of it
in `tools/quotescan.py` and its tests, read against the `pins` and `stampscan` functions it
calls. It is never thinned to fit a budget.
**Finding prefix:** `QR` (`QR1`, `QR2`, …).
**Runs beside:** `160/1570`, the briefed and claimed pass on the tools around the authority
surface, `quotescan`'s authority advisory among them
(`2026-11-29-1946-flipcheck-and-quotescan-authority-cold.md`). Its delta is pinned before this
commit, so this pass keeps its own pointer. A drain may run the two together; each keeps its
own verdict and prefix.

## Spawn provenance

- **Author of the work under review:** queue run `3649656e` (`atelier-8f`, Opus 5.5
  orchestrating an Opus 5.5 worker, principal-opened by `/atelier:work run`) built and landed
  the change (`9e5d513f`, 2026-12-05 UTC) and queued this pass (`f163b687`) without taking it.
  The item it closes, `320/1000`, was filed as a hand-up from a child repo's headless work run.
- **Who wrote this brief:** headless brief-writer `cb2fea4d` (Opus 5.5), started by the fleet
  health sweep's orchestrator `5ceec9c9`. Neither wrote any part of the subject. **Off-tier for
  review, disclosed: the brief-writer forms no finding and writes no severity**, ran no review,
  used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** `3649656e`, its worker and everything it
  started or instructed; whatever session filed the `320/1000` hand-up; `cb2fea4d` (this
  brief's writer) and `5ceec9c9`, which started it, with every brief-writer that sweep started.
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its
  orchestrator: the item number, a quotation of the item's first line, the house rules for
  writing a brief and where the held sibling goes. It carried no framing of the subject. No
  author session contacted the brief-writer.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (rule 4). Weigh that as part of V7.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): the
  queue pointer `160/2040` whole (its questions for the pass, moved into the held sibling); the
  intent record `320/1000` whole (the incident and options are open to you, the done note and
  bar answers are held back); the landing commit `9e5d513f` read with plain `git show`, body
  included; the first 60 lines of `160/1570`'s item; one recent brief and its sibling, for house
  form. Its harness also loaded user-level and repo instruction files, which hold private
  context this brief does not carry. The lens prompts below were written after reading the
  pointer's questions and overlap them; weigh them as possibly framed. Everything evaluative the
  brief-writer formed is in the held sibling.

## What the work is

One commit on `main`:

| Commit | Subject | In scope |
|---|---|---|
| `9e5d513f` | `quotescan: pass a pin bump's verbatim floor re-copy (320/1000)` | `tools/quotescan.py`, `tools/test_quotescan.py`, `tools/pins.py` (two helpers factored out of `fill_placeholders`), `tools/README.md`, `CHANGELOG.md` |

First confirm the tree holds the delta, then read it body-free:

```
git merge-base --is-ancestor 9e5d513f HEAD || echo MISSING
git rev-parse --is-shallow-repository    # must print false
python3 tools/coldsweep.py --root . --commit 9e5d513f
```

Plain `git show` is barred: it prints the message body (the author's account) before the diff,
and reading is atomic (rule 1). `coldsweep` leaves the board store and the session log out by
default; do not name the queue pointer or the intent record with `--path`. When briefed (at
`5f45ffca`), one later commit touched an in-scope file: `146547f5` (`pins: show the archive
exemption before the cut-off, not only after`, a separate item), which is why `test_pins` counts
44 now. Judge the code as it stands at your HEAD.

**What it was built against.** The hand-up's incident and option (a), open to you as the top of
the intent record (see *Deferred reading* for where to stop); `quotescan`'s existing floor
surface (`floor_parts`, `authority_in`, the `QUOTE_WARN_UNTIL` date after which it blocks at
`commit-msg`); and the `pins` comparison it reuses: `pins.check_copy`, `pins.floor_region_at`,
`pins.resolve_atelier`, `pins._known`, `pins.PIN_RE`, and `stampscan.find_stamp_blocks` /
`stampscan.evaluate_block`. Those reused parts are not under review afresh; how this change
relies on them is.

## The claims the work makes

Extracted from the module docstring, `exact_recopy`'s docstring, `tools/README.md` and the
`CHANGELOG.md` entry, not evaluated. They are the author's claims to test, not settled scope.
Name your own load-bearing assumptions first (lens 1).

- A changed stamped floor copy in a `CLAUDE.md` is not a finding when all hold: the copy is word
  for word the floor at the pin its file names (`pins.check_copy` returns identical against
  `pins.floor_region_at` at that pin); the copy's own pin fill equals that pin; the file stamps
  the floor exactly once; every placeholder fill but the pin holds the value it held before.
- Anything that cannot be shown reports exactly as before: no pin, a pin the checkout does not
  hold, no checkout, a stamp missing, broken or doubled, a copy that differs anywhere, any
  exception.
- `PROPAGATION.md`'s own region is never narrowed.
- The `pins` refactor (`placeholder_values`, `placeholders_in` out of `fill_placeholders`)
  changes nothing `pins` callers see.
- What it deliberately does not judge: whether the child should have moved to that pin; a copy
  exact at an older pin passes, and `pins` reports a stale pin as `behind`.
- The narrowing reds both ways in the tests (passes an edit; reports a verbatim re-copy), and
  `--selftest` now covers a re-copy.
- In a child's CI the pin comparison runs too, because the reusable workflow's atelier checkout
  is full-history (`.github/workflows/floor.yml`, `fetch-depth: 0`).

## Scope

The widest the work admits: the choice of option (a) over the hand-up's alternatives, the
design, the code, the tests, the docs, and its behaviour on a real child's pin bump. The lenses
organise it; they do not bound it. Anything not named a non-goal is in scope, and a non-goal
that fences off the risk is a finding.

**Non-goals:** `quotescan`'s prompt-plane and authority-advisory design as landed before this
commit (`160/1570` reviews it), except where this change alters how it behaves; `pins`' own
verdict logic beyond the two factored helpers and the functions this change calls.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else.
   Among the places to look: that "word for word at the pin the file names" is the right test
   of "no authority widened" (a child could move its pin to a floor that is weaker, older or
   different, and the copy is then exact); that the pin a file names, its heading's pin fill and
   the floor the child is actually bound by are one and the same; that a check that reports
   whenever it cannot judge stays quiet enough on routine bumps to cure the noise the hand-up
   reported; that reusing `pins`' comparison is reuse and not a second path that can drift from
   `pins --floor`.
2. **Correctness & quality.** Construct edits that read as exact and try to get each through
   `exact_recopy` returning True, driving the real function, not reasoning about it: an edit
   carried inside a placeholder's fill (including a fill that spans several lines, and a
   placeholder present at the new pin but not the old); an edit `stampscan`'s comparison
   normalises away (whitespace, case, Unicode look-alikes, line endings, trailing lines); a file
   naming two `atelier@<sha>` strings, in either order and inside or outside the stamp; a pin
   given at different lengths or cases; a second floor stamp, a malformed stamp, a skip marker.
   Check the old side too: a first-ever stamp, an old pin the checkout does not hold, an old copy
   that already drifted. Then the other way: a genuine re-copy that still reports (too tight),
   and how often a real child's bump would take that path. Read `except Exception` for what it
   swallows: does a programming error in the new code turn into a silent pass, or only into a
   report? Confirm `pins`' callers and tests see no change from the factoring. Check the tests
   red on each way the narrowing can be wrong (`REVIEW.md` § *A narrowing is judged both ways*),
   including when the narrowing is undone elsewhere while its form stays.
3. **Completeness / harvest.** Every plane `quotescan` runs on (message, ci, a range scan) and
   whether each gets the same floor reference; how the guard behaves in a child's CI and at a
   child's `commit-msg` hook, where the atelier checkout `pins.resolve_atelier` finds may be
   absent, stale or a different clone. Every text that describes the floor surface or the pin
   bump: `tools/README.md`, `CHANGELOG.md`, `quotescan`'s docstring, `PROPAGATION.md`'s pin-bump
   procedure, the fleet sweep's pin-bump step. Find any that should now say something and does
   not, or says it differently (V3, V4, V5). Whether the hand-up's two "not checked" points are
   actually closed.
4. **Security & privacy**, mandatory. This is a guard on the always-confirm floor, and its
   failure direction is a silent pass of an edit to what an agent must confirm with the
   principal: treat that as the security surface (authz weakening by a crafted file). It reads
   files a child's session wrote, and runs `git` against an atelier checkout with a ref taken
   from that file: check what reaches `git` and whether a crafted pin or path can do more than
   fail. This repo is public: confirm the diff, the docs and the commit subject name no private
   repo, host, client, person or estate fact (`docs/PERSONAL-DATA.md`). Aim `/security-review`
   at the in-scope Python diff where it can reach it, as the floor under this lens, not a
   discharge of it; its markdown exclusion makes it blind to the docs. Never run it with this
   brief dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, 2026-12-06 04:06–04:12 UTC at
`5f45ffca`, from the repo root unless the line says otherwise, on Python 3.14.6, with other
sessions live on the machine. Check `uptime` first.

```
cd tools && python3 -m unittest test_quotescan test_pins test_allowmarker test_report test_templates
cd tools && python3 -m unittest test_floor
python3 tools/quotescan.py --selftest
python3 tools/pins.py --selftest
```

Observed: `test_quotescan` 40 OK (19.8 s), `test_pins` 44 OK (30.3 s; 43 at authoring, the
extra test is `146547f5`'s), `test_allowmarker` 98 OK, `test_report` 112 OK, `test_templates`
58 OK, `test_floor` 294 OK (250.6 s), both selftests OK. The authoring run's record also says
its worker mutation-tested each guard; that record is a claim, held back with the author's
account. Re-derive it: undo the narrowing and confirm the tests red; force it on and confirm
they red.

**Live reads:** none needed. A real child's pin-bump commit would be the live case; if you use
one, read it only, from a checkout you make, and name it in the verdict by class only (this
repo is public). **Live writes:** none, NOT RUN and not owed.

## House rules for this run

- **Live systems:** none read, none written. No push beyond the orchestrator's own landing of
  the records, no write to GitHub.
- **Never print a secret** or any personal data; this repo is PUBLIC. Quote no secret, email
  address, home path, private repo name or estate fact.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file, your
  review log and throwaway probe files in your scratchpad. Other sessions and passes are live on
  this machine: touch nothing outside your worktree and scratchpad.
- One heavy process at a time, foreground, with a long timeout (`test_floor` takes minutes).
- This pass is pending while you run it: anything you write to a pointer or a commit subject
  before act 2 names the held sibling by count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at about 100 columns; NZ English.
- Review deep, not fast: a finding needs a probe, a constructed case or a re-derived count
  behind it, and says whether it is *reproduced* (an issue) or a *risk* (`REVIEW.md` § *When a
  finding is fixed before use*).

**Reviewer's start-up reading:** skip the session-log step of the repo's read order, whatever
your spawn prompt says; the log is on rule 2's barred list. If you met any of it anyway,
disclose what. Do not run `ccopen` at start-up: it prints session-file names.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material is held outside the repo under the rule-1 split and released only after the reviewer's act-1 findings are committed -->

Rule 2 bars until act 2: `docs/ROADMAP-DONE.md`, `docs/SESSIONS.md`, `docs/sessions/`, every
prior verdict and brief in `docs/reviews/` other than this file (`160/1570`'s brief included),
every item under `docs/roadmap/160-doctrine-review-owed/` beyond its title (the queue pointer
carries the author's questions for the pass), the message bodies of `9e5d513f` and of
`f163b687` (which closed `320/1000` and queued this pass), and, in the intent record

- `docs/roadmap/320-child-filed-findings-via-pointing-up/1000-hand-up-quotescan-reports-every-verbatim-floor-re-copy-at-a-pin-bump.md`

everything from its `✅ **Done` paragraph on (the author's account and bar answers). Above that
line, the hand-up's incident, class, options and checks are open to you and are the intent
you judge against. The board index, `docs/ROADMAP.md`, lists items by title; read no further in
it than a title. Do not read the authoring session's transcript.

**This brief's held sibling is not in the tree.** Its file name is
`2026-12-06-0404-quotescan-pin-exact-recopy-cold.deferred.md`. Whoever orchestrates the pass
holds it outside the repo and every worktree and releases it to you only after your act 1 is
committed; by count it holds 4 questions, 6 facts of the author's account and 6 observations of
the brief-writer's. Never look for it in git history, other checkouts, scratchpads or temporary
directories. Run by hand with no orchestrator, you open it yourself, as a deliberate second act,
after act 1 is committed, and disclose when.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/1000-hand-up-quotescan-reports-every-verbatim-floor-re-copy-at-a-pin-bump.md \
  --also-exclude docs/ROADMAP.md \
  "exact_recopy|_pinned_floor|placeholder_values|placeholders_in|PIN_RE|re-copy"
```

The second exclusion bars the whole intent record from the sweep; read its open part above the
`✅ **Done` line by hand, stopping there. `--include-barred` only with disclosure in the verdict.

## Process

**Act 1.** Reproduce the floor first: the re-run lines. Work the lenses and your own
assumptions. Append your verdict below a `---` divider in THIS file: provenance repeated (how
you were spawned, your tier and the model you find yourself running as, any orchestrator with
its spawn prompt, what you read, the UTC day, the HEAD you pinned), per-lens answers, each
constructed edit with the exact probe and whether `exact_recopy` passed it, V1–V7 each answered
or discharged with grounds, each load-bearing assumption damaged or confirmed with its probe,
findings with stable IDs (prefix `QR`), severities (MAJOR / MODERATE / minor / note) and the
*reproduced* / *risk* label, an overall PASS / PASS-WITH-FINDINGS / FAIL line with counts and
the MAJOR count first, a re-run ledger, the method record `REVIEW.md` § *The lifecycle*
requires, and a follow-up checklist. Then STOP: act 1 is committed, unrevised, **before** the
sibling is opened. Edit no other file.

**Act 2.** Open the sibling and the barred records; screen `9e5d513f`'s and `f163b687`'s
bodies. Append `### Reconcile` beneath your verdict, with per-finding notes against the
sibling's questions, the author's account and the brief-writer's observations, any finding
formed at reconcile marked as such with a `QR` id after your last, and the overall line
restated, MAJOR count first. Never revise act-1 text. Then the sibling is folded in below the
reconcile, minus anything private it names (it says what).

Record every finding and apply none: a guard on the floor is doctrine by function, so the
principal rules on each after a plain-language account (rule 3). Counsel per finding is welcome,
labelled as counsel and kept beneath it. Under the overall verdict, say plainly in three lines,
for the principal deciding whether to keep the change: whether an edit to a child's floor copy
can now pass unreported; whether a real pin bump still reports; and whether anything the change
relies on is weaker than the docs claim.
