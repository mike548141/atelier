# Cold pass — the floor's estate bullet says to look in the estate root for access before asking the principal (`320/590`) (`160/2210`)

**Status: QUEUED 2026-12-20 UTC — briefed, not run. Waiting on the principal's approval of the
review tier (Fable); no pass, no review-tier model and no cold read has been started.**
Briefed 2026-12-20 UTC by a headless brief-writer (this brief-writer, transcript id `18500569`,
Opus 5.5), started by a fleet health sweep.
**Board:** `docs/roadmap/160-doctrine-review-owed/2210-the-floor-says-look-in-the-root-before-asking.md`

**Pass type:** doctrine cold pass, per `docs/method/REVIEW.md` rule 4, as the pointer asks: one
sentence added to the floor's *Estate resources* bullet, which every child repo copies verbatim
into its `CLAUDE.md` at its next pin bump.
**Tier:** Fable, the newest version, checked at selection by whoever takes the pass. A session
that cannot run on it stops (rule 4).
**Finding prefix:** `EQ` (no use under `docs/reviews/` or `docs/roadmap/` when this brief was
written); confirm it is still free and say so in the verdict.
**Size of this pass:** small in text, wide in reach. The delta is one sentence (four lines),
stamped identically in two files. What it touches is the line between the agent acting for the
principal and the agent widening its own access, which four other method docs draw.

**Why it earns a review.** Every session in every child repo reads this bullet as part of the
floor and acts on it. The sentence tells a session to reach for a credential, or a way to mint
one, before it asks the principal, and makes asking him the recorded exception. The worst
failure is silent: a session reads "look in the root" as leave to use any credential it finds
there, or to mint a new one, and acts at a provider past what it was granted. Such a session
looks exactly like one that obeyed. `stampscan` proves the two copies match; nothing proves the
words are safe.

## Spawn provenance

- **Author of the work under review:** queue run `4817868d` (Opus 5.5), which wrote the sentence
  and queued this pass in the same commit. Read the delta commit's trailer with
  `git log -1 --format='%(trailers:key=Co-Authored-By,valueonly)' 7b1aedc7`, which prints the
  trailer and no other part of the body.
- **Who wrote this brief:** this brief-writer (transcript id `18500569`, Opus 5.5), a headless
  session a fleet health sweep started in this repo's worktree. It wrote no part of the delta.
  **Off-tier for review, disclosed: the brief-writer forms no finding and writes no severity**,
  ran no review, used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** this brief-writer (`18500569`); queue run
  `4817868d` and everything it started or instructed; the session that started this
  brief-writer (below).
- Started by: 5ec7b52c
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its launch
  prompt (the item number, the method, landing steps, where the held sibling goes, and the
  pointer's first line, quoted as the words that make the review owed). It carried no framing of
  the delta beyond that. No author session contacted it.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (path placeholders in this public repo).
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch prompt; `CLAUDE.md`; the review skill's `brief.md`; `REVIEW.md` § *Whether work earns a
  review at all*; **the pointer `160/2210` whole; the intent item `320/590` whole, including the
  author's 2026-12-14 note (what was already in the bullet, why the floor was chosen over
  `REACH.md`, and the three bar answers)**; the `CHANGELOG.md` entry for the delta; the subject
  line and stat of `7b1aedc7` (never its body); the body-free diff of the two delta paths;
  `PROPAGATION.md` § *Doctrine — inherited from atelier* to the end of its estate-root notes;
  `REACH.md` §§ opening and *which credential stores*; `ACCESS.md` § *The onboarding sequence*
  steps 1–5; `AUTONOMY.md` § *Always confirm* (its first bullet); `tools/blockscan.py`'s header
  on unmapped bullets; `cclive` output; and, for house form, the `160/2200` fleet brief. Its
  harness also loaded user-level instruction files holding private context this brief does not
  carry. Everything evaluative it formed is in the held sibling.

## The acceptance test

Judge the work against what it was asked to do, not against the author's account.

- **The ask (`320/590`, a hand-up filed from a private child on 2026-10-11, quoted because the
  item is barred below).** The principal's words as the filing records them, *"verbatim apart
  from two names replaced"*: *"it has been a common recurring problem that I have to keep
  reminding repo's outside of [the estate root] (like [a child]) to use the access that [the
  estate root] repo holds to build what it needs to (rather than asking me to do the work
  manually) and to update or record changes into [the estate root] repo. That is an issue we
  need to do better on no matter which option I choose."*
- **The gap as filed:** the bullet *"does not say: (a) before a session asks the principal to do
  anything at a provider by hand, it checks the root for an existing credential or a mint path
  and uses it; (b) any change to estate state — a credential minted, a hostname added, a plan
  changed, a tool adopted — is recorded in the root, by the child's own commit where its lane
  allows, otherwise by a hand-over; and 'asked the principal to do it manually' is a recorded
  exception with a reason, never the default."* The filing proposed no wording and left open
  whether (a) and (b) belong in the floor bullet, in `REACH.md`, or in `PROPAGATION.md`'s
  estate-root section: *"The ruling round decides."*
- **The acceptance test the filing names as the principal's own:** *"he stops having to remind
  children. Count the reminders in his own turns before and after."*
- **The house frame:** `docs/method/00-APEX.md` (the always-confirm exception; honest about done
  versus stubbed); `AUTONOMY.md` § *Always confirm* and its rule that the agent records a grant
  and never originates one; `REACH.md` (which credential stores the agent may draw on, and for
  what use); `ACCESS.md` § *The onboarding sequence* (whose grant a new credential is, and how
  narrow); `SECRETS.md` (the right-plane rule); `RECORD.md` § *The record is public*.

## What the work is

The pointer names its delta as the paths `docs/method/PROPAGATION.md` (the *Estate resources*
bullet) and `docs/build/templates/CLAUDE.md` (its stamped copy), over "the commit that closes
`320/590`, up to and including the commit that lands this pointer". Resolved by the
brief-writer:

- **`7b1aedc7`** — `floor: look in the estate root for access before asking; book 200/060,
  200/080, 210/140, 320/440, 320/590`. It both closes `320/590` and lands this pointer, so it is
  the whole delta. In the two delta paths it adds one sentence to the bullet and re-wraps the
  sentences after it; nothing else in those files changes. The rest of the commit is board
  items for other work and the changelog.
- **Later commits on the subject, at HEAD `61ac8e7c`:** one, `86c40506`, touches
  `PROPAGATION.md` in the bundled-mode variant's *Source & drift* bullet, not the estate bullet;
  none touch `docs/build/templates/CLAUDE.md`. Re-run `git log --oneline 7b1aedc7..HEAD --
  docs/method/PROPAGATION.md docs/build/templates/CLAUDE.md` and say in your scope line what you
  met.

First confirm your tree holds the delta, then read it body-free:

```
git merge-base --is-ancestor 7b1aedc7 HEAD; echo "7b1aedc7 exit=$?"
python3 tools/coldsweep.py --root . --commit 7b1aedc7 \
  --path docs/method/PROPAGATION.md --path docs/build/templates/CLAUDE.md
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). Always pass `--path`: `7b1aedc7` also edits this pointer, the intent item and the
changelog.

## The claims the delta makes

Extracted from the sentence and its placement, not evaluated here. They are the author's claims
to test, not settled scope. Name your own load-bearing assumptions first (lens 1).

1. Before asking the principal to do something at a provider by hand, a session looks in the
   estate root for a credential that reaches the provider, or a way to mint one.
2. It uses what it finds "within this repo's grants".
3. Asking the principal instead is an exception, recorded with its reason.
4. The sentence sits in the floor bullet, which every child copies verbatim; the two atelier
   copies are identical.
5. Together with the bullet's existing write-up duty, the bullet now covers both halves of the
   filed gap, (a) and (b).

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it. For doctrine text
the probe is a read against the rest of the method: name the file and line that holds or breaks
each, and where it helps, write two or three concrete sessions (a child with the full standing
grant, a child with a narrow one, the estate root itself) and walk each through the bullet as a
session would read it.

- **A1.** "Within this repo's grants" keeps `AUTONOMY.md`'s always-confirm list and `REACH.md`'s
  boundary in force for a session that reads only the floor, without its having to know those
  docs exist.
- **A2.** "A credential that reaches it" and "a way to mint one" fit `REACH.md`'s purpose test
  (a provisioned credential is in scope for the use it was provisioned for) and `ACCESS.md`'s
  onboarding sequence (a new credential's grant is the owner's, for one domain, and narrow). A
  session that mints a credential under this sentence is not originating a grant.
- **A3.** "Something at a provider" is clear enough that a session can tell what falls under it:
  which acts, at which kinds of provider, and whether an act that spends money, publishes or
  cannot be undone is inside it.
- **A4.** Making the ask the exception does not tilt a session away from confirming where the
  floor says it must. A session can tell an ask that is a needless reminder from an ask the
  floor requires.
- **A5.** "Recorded with its reason" names somewhere a session can find, and something a later
  reader or the principal's acceptance test can count.
- **A6.** The sentence reads true in every repo that carries the floor, the estate root included
  (`PROPAGATION.md` says the bullet "states where the facts live … so the root reads it true of
  itself").
- **A7.** The floor bullet is the right home for this rule rather than `REACH.md`, `ACCESS.md` or
  `PROPAGATION.md`'s estate-root notes, and the rule is stated once, with no second statement
  elsewhere that now disagrees or lags (V3, V4).
- **A8.** The sentence answers the ask: a child that had read the old bullet and still needed
  reminding would, reading this one, act without the reminder and write the change back.

## Scope

The widest the work admits: the ask, the choice of home, the wording, how it sits with the docs
that draw the access line, the explanatory notes around the floor, the tools that check the
floor, and what a child will do with it. The lenses organise it; they do not bound it. Anything
not named a non-goal is in scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** the rest of the *Estate resources* bullet as it stood before `7b1aedc7` (the
write-up duty, the naming rule), beyond how the new sentence sits with it; child repos' own
copies of the floor, which are private and outside this tree (judge what a child will receive,
not what any child holds); the other items `7b1aedc7` books.

## The four lenses

1. **Approach & assumptions.** Is a sentence in the floor the right lever for a behaviour the
   principal keeps having to ask for, given the filing's own measurement that the child which
   needed the reminder already carried the bullet? Is "look before you ask" safe to state
   without the boundary beside it, or does a floor sentence that grants need its limit in the
   same place a session reads it? Does the sentence carry the filed gap's half (b) for state the
   session itself changes (a credential minted, a hostname added), or only for facts it learns?
2. **Correctness & quality.** Work claims 1–5 and A1–A8 against the text. Read each phrase
   ("a provider", "by hand", "reaches", "a way to mint one", "within this repo's grants",
   "recorded with its reason") as a hurried session would, and as a careful one would; a
   phrase that reads differently to the two is a finding to weigh.
3. **Completeness / harvest.** Every place in the method that speaks to the same act: start with
   `REACH.md`, `ACCESS.md`, `AUTONOMY.md` (§ *Always confirm* and widening your own authority),
   `SECRETS.md`, `PROPAGATION.md`'s notes on the estate-resources line (the paragraph after the
   floor region), `ECONOMICS.md`'s estate-root paragraph, `TOOLBOX.md`, and
   `tools/blockscan.py` with `tools/blockscan_map.json` (which leave this bullet unmapped because
   it cites no source doc). Start from this sweep and widen it:

   ```
   python3 tools/coldsweep.py --root . --also-exclude docs/roadmap/160-doctrine-review-owed \
     --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/590-the-estate-resources-bullet-covers-facts-not-access-or-write-back.md \
     --also-exclude CHANGELOG.md \
     "estate.root|by hand|mint|provisioned|always.confirm|originate"
   ```
4. **Security & privacy**, mandatory. Design altitude: a rule that tells an agent to reach for
   credentials is a permission boundary; read it against the open catalogues (OWASP Top 10
   A01:2021 *Broken Access Control* and A04:2021 *Insecure Design*; ASVS V1 architecture and V2
   authentication, read off the catalogues, not recalled) for privilege the agent can take for
   itself, and for a credential's value reaching a record. Privacy of the text: the sentence and
   the notes name no real provider, person, host or repo beyond `docs/PERSONAL-DATA.md`'s closed
   list. `/security-review` cannot reach this delta: it is markdown, which the scanner's own
   exclusions bar, so a clean pass is empty by definition; say so in one line rather than run
   it for show.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The delta records no proof of its own beyond the stamp matching; the lines
below re-drive the floor's checks over the two copies. The brief-writer ran each line below once,
on 2026-12-20 UTC, at HEAD `61ac8e7c` (the checklist line after this brief was written), from the
worktree root, with Python 3.14.6 and a machine load near 14 on 12 cores; its results are in the
held sibling. Read exit codes explicitly.

```
git merge-base --is-ancestor 7b1aedc7 HEAD; echo "7b1aedc7 exit=$?"
nice -n 10 python3 tools/stampscan.py --root .; echo "exit=$?"
nice -n 10 python3 tools/blockscan.py --root .; echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_stampscan test_blockscan); echo "exit=$?"
nice -n 10 python3 tools/checklist.py --root . \
  --brief docs/reviews/2026-12-20-1541-floor-look-in-the-root-before-asking-cold.md \
  --commit 7b1aedc7; echo "exit=$?"
```

The last line is the reviewer's checklist: work through what it prints.

**Live reads:** none needed. **Not run, and not to be run:** any look into the estate root or
any child repo (both private; this pass judges the text a child receives), any use of a
credential, any act at a provider.

## House rules for this run

- **Live systems:** none. Everything is local files and git, read-only outside your worktree and
  scratchpad.
- **Never print a secret** or any personal data.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file.
  Other sessions may be live on this machine: touch nothing outside your worktree and
  scratchpad.
- One heavy process at a time, foreground, niced.
- This pass is pending while you run it: anything you write to the session log, the pointer or
  a commit subject before phase 2 names the sibling by file only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo
  is PUBLIC: quote no secret, email address, private repo name or path, and name no child,
  provider account, host or client.
- The pass applies nothing. This is self-authored doctrine (rule 4): the findings are the
  principal's to decide, after the plain-language account the apex requires. Write that account
  into the verdict.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order; the log is
on rule 2's barred list.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's phase-1 findings are committed -->

Rule 2 bars until phase 2: `docs/sessions/`, `docs/roadmap/990-done-before-the-split/`, every
prior verdict in `docs/reviews/` (including the earlier passes on the estate-root wording and the
floor bundle), the delta commit's message body, every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title (this pass's pointer included),
`CHANGELOG.md`'s entry for this delta, and the intent item whole, since it carries the author's
account (what it found already in the bullet, why it chose the floor, and the bar answers):

- `docs/roadmap/320-child-filed-findings-via-pointing-up/590-the-estate-resources-bullet-covers-facts-not-access-or-write-back.md`

The parts of the ask this brief needs are quoted above. The held sibling,
`atelier--2026-12-20-1541-floor-look-in-the-root-before-asking-cold.deferred.md`, is kept outside
the tree and released to you once your findings are committed. The delta's own text is the
delta, and reading it is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/590-the-estate-resources-bullet-covers-facts-not-access-or-write-back.md \
  --also-exclude CHANGELOG.md \
  "Estate resources|estate root|a way to mint|within this repo's grants"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the delta is in your tree (`merge-base`, above), pin your HEAD, run the re-run lines.
2. Phase 1: name your load-bearing assumptions, work the four lenses and V1–V7, and write your
   findings, numbered `EQ1`…, each with its evidence and a counselled fix, below a divider in
   this file. Commit them. That commit is the point after which deferred material may be read.
3. Phase 2: open the barred item, then the released sibling. Reconcile: say for each seeded
   question whether your findings already answer it, and add any finding the reconcile surfaces
   as formed at reconcile. Fold the sibling below the verdict, verbatim.
4. Close with **Sound**, **Sound with findings** or **Not ready to use** (`REVIEW.md`
   § *The lifecycle* step 3). Record your method beside the findings: what you examined, in
   what order, for which check, each with its exact command or file and line and its result,
   and what you left out and why. Every finding here is on doctrine by function, so none is
   applied by the pass or the author: they are the principal's to decide.
