# Cold review — the bare `/atelier` menu, `ccstatusline`, `prefixhook` and `MECHANISMS.md` § *Where it lives and what it is called* (`160/1610`)

**Status: BRIEF ONLY — the review has NOT run.**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1610-rule-4-cold-pass-queued-one-prefix-menu-statusline-prefixhook.md`

**Pass type:** code and doctrine cold pass, per `docs/method/REVIEW.md` rule 4 (the queue
pointer's words): a doctrine rule, a user-level skill the installer links, a status line, and a
hook wired at every session open.
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the pass.
A session that cannot run on it stops (rule 4).
**Drain priority: low (principal, 2026-11-18).** His words, on the intent record: *"during the
drain as usual, a lower priority for these vs other work"*.
**Size of this pass:** small: one commit, 549 lines (a 126-line menu script and its skill, a
52-line status line, a 117-line hook, 154 lines of tests, a 30-line doctrine section, installer,
README and changelog lines).

## Spawn provenance

- **Author of the work under review:** principal-opened session `84b7932e` (Opus 5.5,
  2026-11-18), per the queue pointer and the intent record. It queued this pass and neither takes
  nor briefs it.
- **Who wrote this brief:** an Opus 5.5 subagent worker of headless brief-writer session
  `8a554ca5`, which the principal's review drain started 2026-11-29, writing briefs only. Neither
  wrote any part of the delta. **Off-tier for review, disclosed: the brief-writer forms no finding
  and writes no severity**, ran no review, used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** `84b7932e` and everything it started or
  instructed (the author); `8a554ca5` and its workers, this brief's writer among them (whoever
  writes a brief does not run it).
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its orchestrator:
  the item numbers, the house rules for writing a brief, where the held sibling goes, and a
  correction to how this provenance names the brief-writer. It carried no framing of the delta. No
  author session contacted the brief-writer.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes rule
  4's criterion. An off-tier orchestrator may hold the context partition and commit the records
  only if it forms no finding, writes no severity, and is disclosed in the claim, the pointer and
  the verdict, with its spawn prompt, barred-set choice and release message in the verdict's
  provenance (rule 4). Weigh that as part of V7.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch prompt; the queue pointer `160/1610` whole; the first 110 lines of the intent record
  `450/010` (the author's assessment, the principal's answers and the author's progress notes for
  these rows) and a grep of the rest of it; the delta read body-free through `coldsweep`;
  `instruments/atelier-menu/SKILL.md` at HEAD; the user-level wiring of the status line, the hook
  and the skill link; `REVIEW.md` and the brief skill; two earlier briefs, down to their verdict
  dividers, for house form. It did **not** open any prior verdict, any session file, or the delta
  commit's message body. Its harness also loaded user-level and repo instruction files, which hold
  private context this brief does not carry. Everything evaluative it formed is in the held
  sibling.

## The acceptance test

The principal's words, verbatim, as the delta quotes them: he wanted every customisation "under one
/ command so that they are easy to find as a group", because sessions had named skills "whatever
name made sense to you at the time" (`MECHANISMS.md`, `prefixhook.py`); and his condition, *"tell
me before you make changes like pulling a tool from another repo into atelier"*. On the menu (row
14 of `450/010`), asked whether to add it, his answer, 2026-11-18, verbatim: *"yes"*; and on the
colon form, *"that is fine"*. These are answers to options a session put, not rulings in his own
words. Judge each tool against those words and against what its docstring, README row, changelog
and the doctrine section claim. A status line that exists to stop expensive work on the wrong model
must not be silent when the model is wrong (V1 applies to the tool's output as much as to prose).

## What the work is

- **`71117e6b`** — `instruments, tools: the /atelier menu, the status-line badge, the prefix
  tripwire` (2026-11-18 22:42 +1300, on `main`).

Delta paths:

- `instruments/atelier-menu/` (`SKILL.md`, `menu.py`), `instruments/test_atelier_menu.py`,
  `instruments/ccstatusline`, `instruments/test_ccstatusline.py`, `instruments/install`,
  `instruments/README.md`, `tools/prefixhook.py`, `tools/test_prefixhook.py`, `tools/README.md`,
  `docs/method/MECHANISMS.md` (§ *Where it lives and what it is called*), `CHANGELOG.md`.

First confirm the tree holds the delta, then read the commit body-free:

```
git merge-base --is-ancestor 71117e6b HEAD; echo $?
python3 tools/coldsweep.py --root . --commit 71117e6b --path instruments/atelier-menu \
  --path instruments/test_atelier_menu.py --path instruments/ccstatusline \
  --path instruments/test_ccstatusline.py --path instruments/install --path instruments/README.md \
  --path tools/prefixhook.py --path tools/test_prefixhook.py --path tools/README.md \
  --path docs/method/MECHANISMS.md --path CHANGELOG.md
```

Plain `git show` is barred: it prints the message body (the author's account) before the diff, and
reading is atomic (rule 1).

**Later commits on these paths, outside this delta.** `git log --oneline 71117e6b..HEAD --
instruments/atelier-menu instruments/ccstatusline tools/prefixhook.py instruments/install
docs/method/MECHANISMS.md` (and the three test files) printed three when briefed, at `78bf586e`:
`0c67dc0f` (every command becomes subject, space, action), `10b32435` (a live-reference sweep) and
`4a9318b7` (narrows the skills' tool grants, the menu's among them). Each belongs to another
subject's pass. Review the tools **as they stand at your HEAD**, since that is what runs, but judge
the delta's own choices at `71117e6b` too, and attribute each finding to the commit that introduced
it; where a later commit already changed a delta choice, say so and judge the delta's choice on its
merits all the same.

**Machine-local surface no other review will catch.** All three are wired user-level, outside the
tree. Read the wiring yourself, read-only: `statusLine` and the `SessionStart` entry for
`prefixhook` in the user-level `settings.json`, and the `skills/atelier` link (when briefed, all
three pointed at the primary checkout, the hook under a named system interpreter with `-I` and
timeout 10). Report what you find, not the file's other content.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

- **Doctrine:** a skill or command "is born in the plugin", never in the user-level or a repo's
  `.claude/` dirs; the bare menu is the one exception; private content does not move the home (the
  skill is general, the estate's values sit in a private config); the tripwire "warns, never
  blocks: a misplaced skill costs findability, not harm (axis 1)"; moving a tool here is told to the
  principal first.
- **Menu:** "no plugin skill can answer a bare prefix"; the menu is built at run time from the
  plugin's own front matter, "never from a typed list, so a command added to the plugin appears
  here with no edit"; it only points, never runs the command.
- **Installer:** idempotent; "never clobbers" a real directory; links the menu into
  `<config>/skills/atelier`.
- **Status line:** silent on the build model, a red badge on the review model, a yellow one on any
  other; "no model info: don't guess"; "reads the status-line JSON on stdin once; never changes it";
  models "set by environment, not hard-coded"; then hands the same payload to `ccusage`.
- **`prefixhook`:** names every entry in the user-level skills dir other than `atelier` and
  `synced`, every user-level command, and every entry in the repo's own `.claude/skills/` and
  `.claude/commands/`; "never blocks; always exits 0"; `--check` exits 1 on any stray.
- The intent record (barred until act 2) records live proofs for the menu and the wiring; treat any
  such claim you meet as a claim to re-run.

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and live
behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in scope,
and a non-goal that fences off the risk is a finding.

**Non-goals:** the other rows of `450/010` (the estate-kit switch, `modelguard`, the guards); the
subject-and-action rename and the grant narrowing in later commits, except as they change a choice
this delta made; `ccusage` itself; the `/atelier:` to `/a:` rename ruled later (`450/040`), except
as it bears on whether the doctrine, the menu and the hook hard-code the prefix.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else. Is
   a user-level skill the only way to answer a bare `/atelier`? Is a status-line badge, keyed on a
   substring of the model id, the right guard against build work on the wrong model, given the
   house's own rule that work runs on the cheapest competent model (which is not always the
   default build model)? Is warn-only right for a rule the principal commissioned, against
   `MECHANISMS.md`'s own axes?
2. **Correctness & quality.** Re-drive each claim above with a probe: the menu over a scratch plugin
   tree (odd front matter, multi-line or quoted descriptions, a command added with no edit), the
   installer against a scratch `CLAUDE_CONFIG_DIR` (twice, and over a real directory), the status
   line over synthetic payloads (no model, a model id containing neither substring, both, a display
   name only, odd characters), `prefixhook` over scratch dirs. Record each overclaim against the
   text that makes it, including any claim the tests do not pin.
3. **Completeness / harvest.** Every surface that states where a skill or command lives, or names
   the commands (V3): `MECHANISMS.md`, the plugin's own README and skills, the instruments and tools
   READMEs, the child template, any other hook that keys on the prefix; one home for the prefix and
   the allow-list (V4); no contradiction between the doctrine, the tools and the installer (V5).
   Find tests that would stay green on a broken tool by mutating a scratch copy.
4. **Security & privacy**, mandatory. At design altitude: what each piece puts into a session (the
   hook's `additionalContext` and `systemMessage` carry file names read from user and repo dirs into
   the model's context at every session open; the menu's skill grants a tool to the model); what the
   status line runs (a binary found on `PATH` or by a fixed home path, fed the whole status-line
   payload); whether a repo the session opens can steer any of them. At code altitude, the likely
   vectors for their class: prompt injection through a crafted file name or front-matter
   description, an over-wide tool grant in a skill's front matter, command lookup on `PATH`, terminal
   escape sequences from a model id or a description; check them against an open catalogue (OWASP
   ASVS V5 and V12, and the OWASP list for LLM applications on prompt injection and excessive
   agency), not memory. `/security-review` reads the session's pending diff, not this landed commit:
   aim it only by reproducing the diff in a scratch clone from a clean tree, or discharge it in one
   line with grounds and do the code-altitude read by hand. Never run it with this brief dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once on 2026-11-29 UTC at `78bf586e`, from the
place each line names, under `nice`, single-process; results below. Check `uptime` first: other
passes run on this machine.

```
cd instruments && nice -n 10 python3 -m unittest test_atelier_menu test_ccstatusline
cd tools && nice -n 10 python3 -m unittest test_prefixhook
nice -n 10 python3 instruments/atelier-menu/menu.py --selftest; echo $?
```

Observed: `Ran 10 tests`, `OK` (menu and status line together); `Ran 4 tests`, `OK`
(`prefixhook`); the selftest printed its ✓ line and exited 0. Its wording at HEAD ("lists
subjects' actions and plain skills …") is a later commit's, not the delta's; the delta's selftest
is the one in `71117e6b`.

**The live proof, read-only.** Run `python3 instruments/atelier-menu/menu.py` from your worktree and
compare its rows with the plugin's `skills/` and `commands/` at your HEAD; run
`python3 tools/prefixhook.py --check` from your worktree with a scratch `CLAUDE_CONFIG_DIR` and once
with the live one (it only lists, and prints names; report the count and the kinds, not the
names); pipe a synthetic payload into `instruments/ccstatusline` with `CCUSAGE` pointed at a stub
that prints a marker, so no real `ccusage` runs. The brief-writer did not run these.

## House rules for this run

- **Live systems:** read-only reads only. Never run `instruments/install` against the live config
  dir or `~/.local`; use a scratch `HOME` and `CLAUDE_CONFIG_DIR`. No write to the live
  `settings.json`. A check that needs a live write is marked NOT RUN, with why. No push beyond the
  orchestrator's own landing of the records, no write to GitHub.
- **Never print a secret** or any personal data. Names of the principal's user-level skills and
  commands are reported by count and kind, not by name.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file and
  your review log. Other sessions and passes are live on this machine: touch nothing outside your
  worktree and scratchpad, and never touch the primary checkout the live wiring runs from. Child
  repos are read-only and reported by count only, never by name or path.
- One heavy process at a time, foreground. Never run an installed tool by bare name from `PATH`: use
  `instruments/<x>` or `python3 tools/<x>.py` from your worktree.
- This pass is pending while you run it: anything you write to a pointer or a commit subject before
  act 2 names the held sibling by count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at about 100 columns; NZ English. This repo
  is PUBLIC: quote no secret, email address, home path, private repo name or estate fact.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it, and says whether it
  is *reproduced* (an issue) or a *risk* (`REVIEW.md` § *When a finding is fixed before use*).

**Reviewer's start-up reading:** skip the session-log step of the repo's read order, whatever your
spawn prompt says; the log is on rule 2's barred list. If you met any of it anyway, disclose what.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material is held outside the repo under the rule-1 split and released only after the reviewer's act-1 findings are committed -->

Rule 2 bars until act 2: `docs/ROADMAP-DONE.md`, `docs/SESSIONS.md`, `docs/sessions/`, every prior
verdict in `docs/reviews/`, every item under `docs/roadmap/160-doctrine-review-owed/` beyond its
title, the delta commit's message body, and beyond its first line:

- `docs/roadmap/450-one-home-and-one-command-prefix-mike-commissioned/010-one-command-prefix-and-the-homing-sweep.md`
  (the intent record; it carries the author's assessment and progress notes; the principal's words
  that bear on this pass are quoted above)

The section's `README.md` beside it holds his commissioning words; read it only as far as those
words, and say so. The board index, `docs/ROADMAP.md`, lists items by title; read no further in it
than a title.

**This brief's held sibling is not in the tree.** Whoever orchestrates the pass holds it outside
the repo and every worktree and releases it to you only after your act 1 is committed; by count it
holds 12 questions and 5 facts. Never look for it in git history, other checkouts, scratchpads or
temporary directories. Run by hand with no orchestrator, you open it yourself, as a deliberate
second act, after act 1 is committed, and disclose when.

The delta's own docstrings, skill text, comments, README rows, doctrine section and `CHANGELOG.md`
entry carry the author's account of why; they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/450-one-home-and-one-command-prefix-mike-commissioned/010-one-command-prefix-and-the-homing-sweep.md \
  --also-exclude docs/ROADMAP.md \
  "prefixhook|ccstatusline|atelier-menu|USER_ALLOWED|Where it lives and what it is called"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Act 1.** Reproduce the floor first; work the lenses, your own assumptions and the re-run list.
Append your verdict below a `---` divider in THIS file: provenance repeated (how you were spawned,
your tier and the model you find yourself running as, any orchestrator with its spawn prompt, what
you read, the UTC day, the HEAD you pinned), per-lens answers with one line each for the menu, the
installer, the status line, the hook and the doctrine section, V1–V7 each answered or discharged
with grounds, each load-bearing assumption damaged or confirmed with its probe, a per-commit ledger
(read body-free yes/no, findings by id), findings with stable IDs (prefix `PM`: `PM1`, `PM2`, …),
severities (MAJOR / MODERATE / minor / note) and the *reproduced* / *risk* label, an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts and the MAJOR count first, a re-run ledger, a
live-behaviour ledger (each NOT RUN with its grounds), the method record `REVIEW.md`
§ *The lifecycle* requires, and a follow-up checklist. Then STOP: act 1 is committed, unrevised,
**before** the sibling is opened. Edit no other file.

**Act 2.** Open the sibling and the barred records; screen the delta commit's body. Append
`### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions and the
author's account, any finding formed at reconcile marked as such with a `PM` id after your last, and
the overall line restated, MAJOR count first. Never revise act-1 text. Then the sibling is folded in
below the reconcile.

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept beneath it. Under
the overall verdict, say plainly in two lines: whether any of the three pieces, as wired today, can
put text a repo or a file controls into a session's model context as an instruction, and whether
the status line can stay silent while a session runs on a model other than the one meant.
