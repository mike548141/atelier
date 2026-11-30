# Cold review — `titlehook`, the session-title hook (`160/1940`)

**Status: WITHDRAWN — not owed; never run (Mike ruled 2026-11-30, accepting the bar check).**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1940-rule-4-cold-pass-queued-titlehook.md`

**Pass type:** tool cold pass, per `docs/method/REVIEW.md` rule 4 (the queue pointer's own
words). A hook wired user-level that every session the principal opens runs on every prompt is
doctrine by function under rule 3: it decides how every session is named.
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the pass.
A session that cannot run on it stops (rule 4).
**Size of this pass:** small: one new tool of 185 lines, 86 lines of tests, a 24-line README
section and a 6-line changelog entry, in one commit.

## Spawn provenance

- **Author of the work under review:** principal-opened session `7e1d3266` (`atelier-95`, Opus
  5.5), 2026-11-29, per the queue pointer and the intent record's claim line. It wrote the tool,
  its tests, README section and changelog entry, and queued this pass in a separate later commit.
  It does not take the pass.
- **Who wrote this brief:** an Opus 5.5 subagent worker of headless brief-writer session `8a554ca5`,
  which the principal's review drain started 2026-11-29, writing briefs only. It wrote no part of the delta.
  **Off-tier for review, disclosed: the brief-writer forms no finding and writes no severity**,
  ran no review, used no Fable model, spawned no agent of its own, and stops after writing.
- **Barred from running or orchestrating this pass:** `7e1d3266` and everything it started or
  instructed (the author); `8a554ca5` (whoever writes a brief does not run it).
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its orchestrator:
  the item numbers, the house rules for writing a brief, and where the held sibling goes. It carried
  no framing of the delta. No author session contacted the brief-writer.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes rule
  4's criterion. An off-tier orchestrator may hold the context partition and commit the records
  only if it forms no finding, writes no severity, and is disclosed in the claim, the pointer and
  the verdict, with its spawn prompt, barred-set choice and release message in the verdict's
  provenance (rule 4). Weigh that as part of V7.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch prompt; the queue pointer `160/1940` whole (it carries the author's own questions for the
  pass, which are moved into the held sibling, not repeated here); the intent record `210/710`
  whole, **including its done note** (the author's account and claimed live proof); lines 40 to 70
  of `450/040` (a later prefix ruling that names this tool); the delta read body-free through
  `coldsweep`; the `CHANGELOG.md` entry; `REVIEW.md` and the brief skill; two earlier briefs, down
  to their verdict dividers, for house form. It did **not** open the session file the delta's
  commit adds, any prior verdict, or the delta commit's message body. Its harness also loaded
  user-level and repo instruction files, which hold private context this brief does not carry.
  Everything evaluative it formed is in the held sibling.

## The acceptance test

Judge the tool against what it claims (docstring, README section, changelog, tests) and against
the principal's words that commissioned it, quoted verbatim in the tool's docstring (2026-11-29):
the tab name should "better reflect the work done in the session rather than the command to start
the work", and should not carry the word Atelier. And against the house's own rules for a hook
that runs in every session: it never blocks, never slows a prompt past its timeout, never
destroys something the principal did by hand, and never puts private context where a public
record can pick it up. Where the delta says a hand-set title "is never overwritten", that is an
absolute claim (V1): one case that overwrites it is a finding.

## What the work is

- **`18540430`** — `tools: titlehook names a session for its repo and run, not the command`
  (2026-11-29 21:33 +1300, on `main`).

Delta paths:

- `tools/titlehook.py` (new), `tools/test_titlehook.py` (new), the `titlehook.py` section of
  `tools/README.md`, and the `titlehook` entry at the top of `CHANGELOG.md`.

The commit also adds a session file under `docs/sessions/` and edits the intent record; both are
barred until act 2.

First confirm the tree holds the delta, then read the commit body-free:

```
git merge-base --is-ancestor 18540430 HEAD; echo $?
python3 tools/coldsweep.py --root . --commit 18540430 --path tools/titlehook.py \
  --path tools/test_titlehook.py --path tools/README.md --path CHANGELOG.md
```

Plain `git show` is barred: it prints the message body (the author's account) before the diff,
and reading is atomic (rule 1).

Then see what has landed on those paths since, and read anything new the same way, only as far as
it bears on this delta: `git log --oneline 18540430..HEAD -- tools/titlehook.py
tools/test_titlehook.py tools/README.md` (empty when this brief was written, at `78bf586e`).

**Machine-local surface no other review will catch.** The tool is wired user-level, outside the
tree. Read it off the machine yourself, read-only: the `UserPromptSubmit` entry in the user-level
`settings.json` (when briefed it ran the tool from the primary checkout with a named system
interpreter and `-I`, timeout 5 — not the bare `python3` the README's wiring shows; check what the
interpreter is and which version it is), the state directory the tool writes
(`<config>/session-titles/`), and the session registry it reads (`<config>/sessions/*.json`).
Report file counts only, never content or session ids beyond what the verdict needs.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

- An unnamed session takes its title from its first prompt, and every `/atelier:work run` expanded
  to the same text, so tabs read alike.
- "Only SessionStart and UserPromptSubmit hooks can set a title", measured on Claude Code
  2.1.332; "a session cannot rename itself".
- The hook input's `prompt` for a slash command is the typed command (`/atelier:<subject>
  <action> …`), so a regex over it can tell which command ran.
- A hand-set title is detectable: when the input carries a custom `session_title` that is not the
  one the hook last wrote to `<config>/session-titles/<session id>`, the session was named by hand.
  "A title set by hand (`/rename`, the tab's Rename action, `--name`) is never overwritten."
- "The messaging name already carries the repo and a per-session tag, and matches the session's
  opening id line"; with no registry record it falls back to the folder name.
- Commands absent from the label table (session, worktree, bare menus) "say nothing about the
  session's work" and leave the title alone.
- "A paste is not a brief"; a long brief is clipped on a word.
- "It never blocks and always exits 0."
- The changelog marks wiring as optional adopter action; "the plugin does not wire it for you."

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and live
behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in scope,
and a non-goal that fences off the risk is a finding.

**Non-goals:** the later retitle the intent record leaves open (naming the work a run picked),
except where the delta claims something about it; the `/atelier:` to `/a:` rename ruled on
`450/040`, which is unbuilt, except as it bears on whether this tool's hard-coded prefix is
recorded where that build will find it; `idhook`, `prefixhook` and the registry's writer, except as
this tool depends on them.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else.
   Is a title built from the messaging name and the command's label the thing the principal asked
   for, given that he asked for the work done in the session? Is "only these two hooks can set a
   title" true of the installed build, and is the hand-set detection sound on the fields the
   harness really sends?
2. **Correctness & quality.** Re-drive each claim above with a probe: synthetic payloads piped to
   the hook from a scratch config dir (set `CLAUDE_CONFIG_DIR` to your scratchpad), never your live
   one. Record each overclaim against the text that makes it, including any claim the tests do not
   pin.
3. **Completeness / harvest.** Every surface that names the commands or states how sessions are
   named (V3): the label table against the commands the plugin really ships (`skills/` and the menu),
   the README wiring against the live wiring, the changelog against the code. One home for the
   label vocabulary and the prefix (V4). Find tests that would stay green on a broken tool by
   mutating a scratch copy of it.
4. **Security & privacy**, mandatory. At design altitude: what the hook writes and where (a state
   file per session under the user config dir), what a title exposes (typed words from a prompt,
   shown in tabs, in the session registry and in tools such as `cclive` whose output is pasted into
   records of a public repo), and every name in the delta's examples and fixtures, checked against
   `docs/PERSONAL-DATA.md` and the house rule that a private repo is named by class only. At code
   altitude, the likely vectors for a hook that reads untrusted JSON and turns a field into a file
   path: path traversal, collision, unbounded input, a slow or hung read; check them against an
   open catalogue (OWASP ASVS V5 and V12, or equivalent), not memory. `/security-review` reads the
   session's pending diff, not this landed commit: aim it only by reproducing the diff in a scratch
   clone from a clean tree, or discharge it in one line with grounds and do the code-altitude read
   by hand. Never run it with this brief dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once on 2026-11-29 UTC at `78bf586e`, from
the place each line names, under `nice`, single-process; results below. Check `uptime` first: other
passes run on this machine.

```
cd tools && nice -n 10 python3 -m unittest test_titlehook
```

Observed: `Ran 11 tests`, `OK` (Python 3.14.6).

```
cd tools && nice -n 10 /usr/bin/python3 -m unittest test_titlehook
```

Observed: `Ran 11 tests`, `OK` (Python 3.9.6, the interpreter the live wiring named when briefed;
the tests launch the hook with `sys.executable`, so this line exercises the hook on that
interpreter). If your wiring names another interpreter, run the suite under that one instead and
say so.

**The full suite** is the orchestrator's to run before this brief lands (`CONCURRENCY.md`
§ *Orchestrated queue runs*); a reviewer may re-run it single-process if load allows:
`cd tools && nice -n 10 python3 -m unittest discover -p 'test_*.py'`.
Observed for the brief-writer (`8a554ca5`, this line's runner under `CONCURRENCY.md`), once,
niced, single-process, from `tools/` at HEAD `78bf586e`, 2026-11-29 20:16–20:53 UTC (load
average 13–80 at start): `Ran 3737 tests in 2244.394s`, `OK`, exit 0.

**The live proof.** The intent record claims a fresh headless session recorded the hook's title
for a slash-command prompt. Re-derive it read-only if you can: from the local transcript store,
with a scratch script that prints record types and counts only, never content, find whether any
session records a title the hook set and whether any hand-set title was later replaced. Do not
start a session to provoke one unless it is a headless run with a harmless prompt, on the cheapest
model, with no repo writes, and you say so. The brief-writer did not run this.

## House rules for this run

- **Live systems:** read-only reads only. Never write to the live user config dir, its
  `session-titles/` directory or its `settings.json`; every probe runs against a scratch config
  dir. A check that needs a live write is marked NOT RUN, with why. No push beyond the
  orchestrator's own landing of the records, no write to GitHub.
- **Never print a secret** or any personal data. Transcripts and registry records are read only
  through a script that prints counts and types; quote none of their content.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file and
  your review log. Other sessions and passes are live on this machine: touch nothing outside your
  worktree and scratchpad, and never touch the primary checkout the live hook runs from. Child
  repos are read-only and reported by count only, never by name or path.
- One heavy process at a time, foreground. Never run an installed tool by bare name from `PATH`:
  use `python3 tools/<x>.py` from your worktree.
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

Rule 2 bars until act 2: `docs/ROADMAP-DONE.md`, `docs/SESSIONS.md`, `docs/sessions/` (the delta
adds `docs/sessions/2026-11-29-0705-session-tab-titles.md`), every prior verdict in
`docs/reviews/`, every item under `docs/roadmap/160-doctrine-review-owed/` beyond its title (the
queue pointer carries the author's questions), the delta commit's message body, and beyond their
first line:

- `docs/roadmap/210-instruments-open-features/710-a-session-is-named-for-its-repo-and-run-not-the-command.md`
  (the intent record; its done note is the author's account and claimed proof)
- `docs/roadmap/450-one-home-and-one-command-prefix-mike-commissioned/040-a-shorter-prefix-and-a-home-for-worktree.md`
  (names this tool in a later plan; its ruling on the prefix is summarised in *Scope* above)

The board index, `docs/ROADMAP.md`, lists items by title; read no further in it than a title.

**This brief's held sibling is not in the tree.** Whoever orchestrates the pass holds it outside
the repo and every worktree and releases it to you only after your act 1 is committed; by count it
holds 14 questions and 5 facts. Never look for it in git history, other checkouts, scratchpads or
temporary directories. Run by hand with no orchestrator, you open it yourself, as a deliberate
second act, after act 1 is committed, and disclose when.

The delta's own docstring, comments, tests, README section and changelog entry carry the author's
account of why; they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/210-instruments-open-features/710-a-session-is-named-for-its-repo-and-run-not-the-command.md \
  --also-exclude docs/roadmap/450-one-home-and-one-command-prefix-mike-commissioned/040-a-shorter-prefix-and-a-home-for-worktree.md \
  --also-exclude docs/ROADMAP.md \
  "titlehook|sessionTitle|session_title|session-titles"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Act 1.** Reproduce the floor first; work the lenses, your own assumptions and the re-run list.
Append your verdict below a `---` divider in THIS file: provenance repeated (how you were spawned,
your tier and the model you find yourself running as, any orchestrator with its spawn prompt, what
you read, the UTC day, the HEAD you pinned), per-lens answers, V1–V7 each answered or discharged
with grounds, each load-bearing assumption damaged or confirmed with its probe, a per-commit ledger
(read body-free yes/no, findings by id), findings with stable IDs (prefix `TH`: `TH1`, `TH2`, …),
severities (MAJOR / MODERATE / minor / note) and the *reproduced* / *risk* label, an overall PASS /
PASS-WITH-FINDINGS / FAIL line with counts and the MAJOR count first, a re-run ledger, a
live-behaviour ledger (each NOT RUN with its grounds), the method record `REVIEW.md`
§ *The lifecycle* requires, and a follow-up checklist. Then STOP: act 1 is committed, unrevised,
**before** the sibling is opened. Edit no other file.

**Act 2.** Open the sibling and the barred records; screen the delta commit's body. Append
`### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions and the
author's account, any finding formed at reconcile marked as such with a `TH` id after your last, and
the overall line restated, MAJOR count first. Never revise act-1 text. Then the sibling is folded in
below the reconcile.

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept beneath it. Under
the overall verdict, say plainly in two lines: whether the hook can block, slow or break any of the
principal's sessions as it is wired today, and whether it can overwrite a title he set by hand.
