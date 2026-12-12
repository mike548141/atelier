# Cold review — `ccclose` check 15 and its four close listings, check 14, the two session-open hooks `idhook` and `floorhook`, and a subagent's background shells with the rule that a worker's wait must be able to end (`160/1710`, with `160/1560` and `160/1910` folded in)

**Status:** QUEUED, 2026-12-12 — briefed and not yet run; waiting on the principal's approval of
the review tier. Widened 2026-12-12 to cover `160/1910`'s delta (the HELD state of 2026-11-30 is
lifted by this widening). No pass has started.
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain; widened 2026-12-12 UTC by headless brief-writer af8ed913 (Opus 5.5), started by a fleet
health sweep. Fable-gated: it waits for the principal's own drain.
Started by: 6346300e
**Board:** `docs/roadmap/160-doctrine-review-owed/1710-rule-4-cold-pass-queued-ccclose-launched-work-and-close-listings.md`

**Pass type:** cold pass on an instrument's new verdict policy, on two instruction channels and on
a dispatch rule every worker is handed, per `docs/method/REVIEW.md` rule 4 (the queue pointers'
words, and the folded `160/1560`'s: "it reads the principal's 'fail noisy' into which states fail
a close"; the folded `160/1910`'s: "a close check every session trusts to say nothing it launched
is still running, and a bound every dispatch carries"). `ccclose` is what a session runs to answer
"ready to close?", and its output is pasted into close records; `idhook` and `floorhook` run at the
start of every session on the principal's machine and put text into the model's context; the
dispatch skeleton is stamped into every worker's prompt. All four are doctrine by function under
rule 3.
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the pass.
A session that cannot run on it stops (rule 4).
**Approval:** the queue pointer says approval is owed to the principal before the pass runs; this
brief does not supply it. It runs only in a drain he approves. The folded `160/1560`'s own earlier
approval (an API-credit lane) was taken back by that fold, in his pick quoted on that item. The
principal's 2026-12-12 brief command ordered the writing of this widening only; it approves no
review-tier work.
**Size of this pass:** large: about 4,000 changed lines over eleven commits (`ccclose` check 15,
four listings, two follow-ups and a fix; check 14; `idhook` in three commits; `floorhook`; the
subagent-shells and wait-rules commit). It is one pass because the principal folded `160/1560` and
then `160/1910` into it (one open pass per subject). Budget for it: it is never thinned to fit.

## Spawn provenance

- **Authors of the work under review:**
  - `ccclose` check 15, the listings, `210/510`, `210/540`/`550` and `idhook`: principal-opened
    session `12a41aa2` (Opus 5.5, 2026-11-22 UTC), which wrote `idhook`, and the Sonnet worker it
    dispatched, which wrote the `ccclose` changes (per the queue pointer).
  - `idhook`'s trim (`dc07f9d6`): session `057cdb77`, named on the intent record `210/490`.
  - `210/540` and `210/550` (`05802db4`): queue run `c7a1e36e` and the Sonnet worker it
    dispatched, named on those intent records' done lines.
  - `ccclose` check 14 and `floorhook`: queue run `78ca9153` (Opus 5.5, principal-opened,
    2026-11-16 UTC) and the worker it dispatched (per the folded `160/1560`).
  - The subagent-shells and wait-rules commit (`1de3ef1f`): principal-opened session `a2097e54`
    (`atelier-b2`, Opus 5.5, opened by `/atelier:work run`) and the Sonnet worker it dispatched,
    which wrote the delta (per the folded `160/1910`'s queue pointer).
  - Each author queued its pass and does not take it.
- **Who wrote this brief:** first, an Opus 5.5 subagent worker of headless brief-writer session
  `8a554ca5`, which the principal's review drain started 2026-11-29, writing briefs only (it also
  wrote the withdrawn `160/1910` brief this widening draws on). Then, for the widening, headless
  brief-writer session `af8ed913` (Opus 5.5, messaging name `atelier-41`), started by a fleet
  health sweep, orchestrator session `6346300e`, writing this one brief only. None of them wrote
  any part of the delta. **Off-tier for review, disclosed: the brief-writers form no finding and
  write no severity**, ran no review, used no Fable model, and stop after writing.
- **Barred from running or orchestrating this pass:** `12a41aa2`, `78ca9153` and `a2097e54`, their
  workers and everything else they started or instructed; `057cdb77`; `c7a1e36e`, its worker and
  everything else it started (the authors); `8a554ca5` and its workers; `af8ed913`; and
  `6346300e`, which started this brief's widening writer (whoever writes a brief, or starts its
  writer, does not run it).
- **Contact, disclosed (rule 4):** the first brief-writer's only instruction came from its
  orchestrator: the item numbers (with the note that `160/1560` is folded in and its scope must be
  covered), the house rules for writing a brief, where the held sibling goes, and a correction to
  how this provenance names the brief-writer. The widening writer's only instruction came from
  `6346300e`: the item, the line on the item that holds the brief, the principal's words that a
  brief is written only for owed work, this file's and the withdrawn brief's names as the sources,
  an instruction to re-pin and to say which later commits belong to this pass and which to another
  (naming `160/1950`), to re-run every re-run line, the status wording, and that `a2097e54` and its
  worker are barred. Neither instruction carried a framing of the delta beyond item titles. No
  author session contacted either brief-writer.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes rule
  4's criterion. An off-tier orchestrator may hold the context partition and commit the records
  only if it forms no finding, writes no severity, and is disclosed in the claim, the pointer and
  the verdict, with its spawn prompt, barred-set choice and release message in the verdict's
  provenance (rule 4). Weigh that as part of V7.
- ⚠️ **First brief-writer's exposure, disclosed** (author-account material met before writing):
  its launch prompt; the queue pointer `160/1710` whole and the folded `160/1560` whole (both carry
  the authors' *What to test hardest* lists, moved into the held sibling, not repeated here;
  `160/1560` also carries the orchestrator's reading of "fail noisy"); the review-bar lines of
  `210/700`; the done and claim lines of `210/490`, `210/540` and `210/550`, and a grep of the
  other intent records for session ids only (to name the authors above); commit subjects and stats
  through `git log` and `git show --stat`; parts of the delta read body-free through `coldsweep`
  (the design-note, `RECORD.md`, `CONCURRENCY.md` and changelog hunks of `20fd0f09` and
  `e4d572d1`, the code and design hunks of `54f91ad3`, the design hunks of `05802db4` and
  `74a0ceaf`); `tools/idhook.py` and the `floorhook.py` README section at HEAD; `REVIEW.md` and
  the brief skill; two earlier briefs, down to their verdict dividers, for house form. For the
  withdrawn `160/1910` brief it also read the queue pointer `160/1910` whole and the intent record
  `210/690` whole, **including its done note, its stated gap and its answers to the review bar's
  three questions**, the delta `1de3ef1f` body-free through `coldsweep`, and a grep of the tree for
  the wait rules' mirror sites. It did **not** otherwise open the intent records `210/460`,
  `210/480`, `210/490`, `210/510`, `210/540`, `210/550` or `020/470`, any prior verdict, any session
  file, or a delta commit's message body.
- ⚠️ **Widening writer's exposure, disclosed:** its launch prompt; the queue pointers `160/1710`
  and `160/1910` whole (the latter carries the principal's pick on the fold, quoted below, and the
  bar check that withdrew it); this brief and the withdrawn `160/1910` brief whole; **both held
  siblings whole** (so every author question and brief-writer angle in them); to sort the later
  commits, the title and review lines of `210/730`, `210/740`, `210/760`, `210/800`, `320/1040`,
  `010/250` and `160/1780` (lines that carry those authors' accounts of later, adjacent work), the
  pointer `160/1980` in full through its brief line (its authors' bar answers and questions on
  adjacent `ccclose` commits outside this delta), and the header lines and commit-id counts of the
  `160/1950`, `160/1980` and `160/2060` briefs; commit subjects and stats through `git log` and
  `git show --stat`; `1de3ef1f`'s stat through `coldsweep`; the user-level `SessionStart` hook
  entries, read for interpreter, flags, file name, timeout and matcher only; grep hits for the
  dispatch-rule paragraphs at HEAD. It did not open `210/690` or any other intent record of this
  delta, any prior verdict, any session file, or a delta commit's message body. Both writers'
  harnesses also loaded user-level and repo instruction files, which hold private context this
  brief does not carry. Everything evaluative they formed is in the held sibling.

## The acceptance test

The principal's words, verbatim, as the delta itself quotes them (the changelog, the design note and
`RECORD.md`):

- On check 15 (2026-11-22, `210/460`): *"Any work started by a session including sub agents,
  background tasks, sessions spawned or whatever must be checked for by ccclose and it must report
  that as a blocker to the session closing."*
- On the listings (2026-11-22, `210/480`): *"I want you to look at everything in the lastest
  version of the prompt in session-open-prompt.md and look at what would be more effectively built
  into ccclose rather than being in the prompt"*.
- On `idhook` (2026-11-22, `210/490`, in the tool's docstring): *"when a new session opens it must
  print the session ID (what other sessions would use to communicate with that session) and session
  transcript ID to the transcript so that I see both from the time I first start a new session"*,
  and on the line's content, *"I only want the first two"*.
- On check 14 (`020/470`, in the design note): *"build it into ccclose as a post tidy up"*; on the
  hook, his pick *"Build the open hook (Recommended)"* (README). The meaning of "fail noisy" that
  decides which pin states fail is the authors' reading, not his words: test it against his words.
- On the subagent shells and the wait rules (`210/690`): no record either brief-writer read carries
  a ruling of his on this design. His check-15 words above name "sub agents" and "background tasks",
  and the subagent leg is judged against them. 💬 His only words on `160/1910` are an answer, his
  pick of 2026-11-30, quoted on that item: *"Accept both (Recommended)"*, which sent this delta to
  this pass; it settles where the delta is reviewed, not whether it is right.

Judge every state against those words, and against what the design note, manual, README, changelog,
`RECORD.md` and `CONCURRENCY.md` claim. A close check must not state that nothing is owing more
strongly than its evidence holds, and must not fail a close on a peer's work (V1 applies to the
tool's output as much as to prose). A hook that writes into the model's context at every session
start must not let text it reads from disk act as an instruction. A rule every worker is handed
must be followable on the machine it is handed on, and must guard the hazard it exists for: a
worker's background shell left running after the worker stopped, unseen at close.

## What the work is

Eleven commits, on `main`, grouped by what they build. Read each body-free.

| Group | Commit | Subject | Paths |
|---|---|---|---|
| Check 15 | `20fd0f09` | `ccclose: block a close while anything the session launched still runs (210/460)` | `instruments/ccclose`, `.test.js`, `.design.md`, `man/ccclose.1`, `instruments/README.md`, `docs/method/RECORD.md`, `CHANGELOG.md` |
| Listings | `e4d572d1` | `ccclose: list every ask, question, other repo and live session at close (210/480)` | the same `ccclose` paths, `instruments/README.md`, `docs/method/CONCURRENCY.md`, `CHANGELOG.md` |
| Listings fix | `8556061a` | `ccclose: a live session's age prints whole milliseconds; the test takes 3m flat` | `instruments/ccclose`, `.test.js` |
| `210/510` | `54f91ad3` | `ccclose: the grep it is piped into is its own command (210/510)` | `ccclose` paths |
| `210/540`, `550` | `05802db4` | `ccclose: let a session show a detached launch ended (210/540, 210/550)` | `ccclose` paths |
| `idhook` | `9515ac7f`, `4a63f3cd`, `dc07f9d6` | `idhook: …` (three commits) | `tools/idhook.py`, `tools/test_idhook.py`, `tools/README.md`, `CHANGELOG.md` |
| Check 14 | `74a0ceaf` | `ccclose: check a child's atelier pin and floor copy; fail when the floor moved (020/470)` | `ccclose` paths, `instruments/README.md` |
| `floorhook` | `2f9b9fb2` | `tools: floorhook, a warn-only SessionStart check of a child's pin and floor (020/470)` | `tools/floorhook.py`, `tools/test_floorhook.py`, `tools/README.md` |
| Subagent shells, wait rules (`160/1910`) | `1de3ef1f` | `ccclose, concurrency: count a subagent's background shells; waits must be able to end (210/690)` | `instruments/ccclose`, `.test.js`, `.design.md`, `man/ccclose.1`, `docs/method/CONCURRENCY.md` (§ *Orchestrated queue runs*: the paragraph *A wait the worker writes must be able to end* and the edit to the dispatch-prompt sentence), `docs/method/session-open/dispatch-brief.md`, `CHANGELOG.md` |

`8556061a` is not named on the pointer; it follows `e4d572d1` on the same paths, in the same
session, and is read with it. `160/1910`'s bound is every commit on `main` after `6051b8a8` up to
and including `7b46a16a` (the commit that lands its pointer) on its paths; re-run 2026-12-12, that
range holds `1de3ef1f` alone. Several commits also touch board files and one adds a session file;
those are barred until act 2, so always pass `--path`.

First confirm the tree holds the delta, then read each commit body-free, for example:

```
for c in 74a0ceaf 2f9b9fb2 9515ac7f 4a63f3cd dc07f9d6 20fd0f09 e4d572d1 8556061a 54f91ad3 05802db4 1de3ef1f 7b46a16a; do
  git merge-base --is-ancestor $c HEAD || echo "MISSING $c"; done
git log --oneline 6051b8a8..7b46a16a -- instruments/ccclose instruments/ccclose.test.js \
  instruments/ccclose.design.md instruments/man/ccclose.1 docs/method/CONCURRENCY.md \
  docs/method/session-open/dispatch-brief.md CHANGELOG.md
python3 tools/coldsweep.py --root . --commit 20fd0f09 --path instruments/ccclose \
  --path instruments/ccclose.test.js --path instruments/ccclose.design.md \
  --path instruments/man/ccclose.1 --path instruments/README.md --path docs/method/RECORD.md \
  --path CHANGELOG.md
python3 tools/coldsweep.py --root . --commit 2f9b9fb2 --path tools/floorhook.py \
  --path tools/test_floorhook.py --path tools/README.md
python3 tools/coldsweep.py --root . --commit 9515ac7f --path tools/idhook.py \
  --path tools/test_idhook.py --path tools/README.md --path CHANGELOG.md
python3 tools/coldsweep.py --root . --commit 1de3ef1f --path instruments/ccclose \
  --path instruments/ccclose.test.js --path instruments/ccclose.design.md \
  --path instruments/man/ccclose.1 --path docs/method/CONCURRENCY.md \
  --path docs/method/session-open/dispatch-brief.md --path CHANGELOG.md
```

and the same shape for the rest, naming each commit's own non-board paths from the table. Plain
`git show` is barred: it prints the message body (the author's account) before the diff, and
reading is atomic (rule 1).

**Later commits on these paths, and which pass owns each.** Re-pinned 2026-12-12 at `4c49e912`.
`git log --oneline --no-merges 78bf586e..HEAD` over the delta's paths less `CHANGELOG.md` (which
nearly every commit touches) prints sixteen commits since the first writer's pin; four earlier ones
on `instruments/ccclose` were named by that writer and stand. **None of them joins this pass.** On
the `ccclose` files and the wait-rule doctrine:

| Commit | Subject (short) | Owned by |
|---|---|---|
| `3b41d60a` | `ccclose` lists a reopened board item as reopened (`210/720`) | `160/1950`, its own queued pass |
| `36d5a588` | per-unit proof for a multi-launch command; reads `ccfleet` END lines | `160/1980`, queued (brief `2026-12-06-0150-…-cold.md`) |
| `dae742ac` | test: widens check 15 leg 4's clock margin | `160/1980`, as above |
| `cff1ec94` | ends wakeups a stop cancels; sees through a subshell fallback; drops the index grace | `160/1980`, as above (the index-grace part's record, `010/250`, declines a pass) |
| `8ba72964` | a worker never ends its turn waiting on work it started (`320/1040`), in `CONCURRENCY.md` § *Orchestrated queue runs* and the dispatch skeleton | no pass: its record declines one |
| `c6275a20` | the dispatch skeleton names `ccci wait` as the CI wait (`320/1030`) | `160/2060`, queued |
| `5770b2cc` | `ccci wait` (touches `RECORD.md` and `instruments/README.md`) | `160/2060`, as above |
| `6f42a7fa` | `pins.py --child-ref remote` (changes `pins.py`, which check 14 and `floorhook` call, without that flag) | `160/2060`, as above |
| `9e42ddcb` | judges a helper's "early" start against its parent harness | no pass: its record declines one |
| `3e12a29c`, `577d3337`, `85da9586` | the oldest-asks round and its withdrawal | `160/1780`, queued |

The rest (`149966bd`, `788885fc`, `7e7b2ef6`, `9e5d513f`, `a436df73`, `40b4c06b`, `1595f531`,
`8a8b8082`) touch only other tools' sections of `tools/README.md`, `instruments/README.md` and
`CHANGELOG.md`; between and after the delta's own commits, `dae1786d`, `8fedad63`, `10b32435`,
`f239dc3b` and `ec294f16` edit other sections of `CONCURRENCY.md` and `RECORD.md`, outside this
delta. `git log --oneline dc07f9d6..HEAD -- tools/idhook.py tools/test_idhook.py
tools/floorhook.py tools/test_floorhook.py` prints none. Review the tools and the doctrine **as they
stand at your HEAD**, since that is what sessions run and workers are handed, but attribute each
finding to the commit that introduced it; where a finding sits only in a later commit, say so and
name the pass that owns it rather than counting it here. `160/1980` also describes itself as an
open pass on check 15; its commits are its subject, not this pass's.

**Machine-local surface no other review will catch.** Both hooks are wired user-level, outside the
tree. Read the `SessionStart` entries of the user-level `settings.json` yourself, read-only (re-read
2026-12-12, unchanged from 2026-11-29: `idhook` under a named system interpreter with `-I` and
timeout 10, `floorhook` under bare `python3` without `-I` and timeout 20, matcher
`startup|resume`), and compare them with the README's wiring. Report what you find, not the file's
other content. The subagent logs live in the local transcript store, under each session's
`subagents/` folder; read them only through `ccclose` or a script that prints counts and types.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the authors' claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

**Check 15.**
- Four legs, "each fail-closed": live processes whose environment carries the session id (less the
  harness, its early or MCP children and `ccclose`'s own chain and, since `54f91ad3`, everything
  under `ccclose`'s parent shell); background Bash calls with no terminal notification, stop or
  terminal result; launch forms in the commands (`&`, `nohup`, `setsid`, `disown`, `screen`,
  `tmux`, `launchctl`, `crontab`, `at`) nothing shows finished; harness tools that start work
  elsewhere.
- A schedule is ⚠️, never ❌, because "whether he asked for it is not in the transcript"; an
  unreadable process table is ⚠️, never a pass.
- "The argv is never printed whole: a command line can hold a secret" (pid, age and the first three
  words, a `name=value` word as `name=…`).
- The measurement: the harness puts the session id into every process a session's shell starts and a
  detached child keeps it; Apple platform binaries show no environment to `ps -E`; the harness's own
  MCP servers carry the same id (Darwin 25.6, Claude Code 2.1.330).
- A census of 600 recent transcripts found no session-starting tool by name.
- `05802db4`: three after-the-fact forms clear a launch (a pid read gone; an empty `pgrep -f` of a
  plain substring of the command, "weaker than a pid"; the launch's own result file with an exit or
  end line), each fail-closed; "a stale result file from an earlier run reads as finished".
- Numbers 13 and 14 "stay put"; the identifiers block keeps seven fields.

**A subagent's background shells (`1de3ef1f`, check 15 leg 2).**
- A subagent's own Bash calls live in `<session>/subagents/agent-<id>.jsonl` "in the same record
  shapes as the parent's", and the parent's log never held its background launches.
- A census of 2026-11-27 over 140 subagent background launches found every one ended or stopped
  once both logs are read together, 21 of them only in the parent's log, "and none in neither"; so a
  launch is judged by the two logs together.
- A child's queue run left 21 shells running (the oldest 5 h 10 min) while the check reported 0.
- Subagent shells fold into the existing `background` count, so "no field is added" and the field
  set holds.
- "An unreadable agent log makes the line unknown", never a pass.
- "Only the background leg is read from a subagent's log"; a detached `&`, `nohup` or `setsid` a
  subagent ran is left to leg 1's process read.
- A shell still running reads "no terminal notification", which cannot tell a never-ending loop
  from a command legitimately still working (stated as a limit).
- The parse is "cheap on purpose": a line is parsed only if it can carry a launch, a stop, a
  notification, or a result while a launch awaits one.

**The wait rules (`1de3ef1f`, doctrine).**
- Three rules make a worker's wait able to end (no `pgrep -f` on a pattern the loop contains, with
  `[m]ake` or the PID as the fix; no wait on a marker the command does not print; a timeout on every
  wait), and the dispatch skeleton carries them. The skeleton's line adds "Leave no background
  process running when you finish."
- Changelog: "Adopter action. None; the new dispatch-brief line is picked up the next time a run
  copies the skeleton."

**The four listings.**
- Every principal prompt, turn and mid-turn, is listed (cap 40 on the page, the whole count
  printed); a `[close]` tag keeps the old keyword signal; the JSON `asked` field is unchanged.
- Questions put to the principal: an unanswered one is ⚠️, never ❌; 🎯 and ⏳ lines in the session's
  replies are listed.
- Other repos touched are read from the transcript; the local repo checks run on each over the same
  window, and "a failing check in another repo is ❌ like at home"; the session-record check is
  judged only where the session committed in the window.
- Other live sessions are ⚠️, never ❌; the identifiers block's *Other repos* line names repos, with a
  note that a private repo is named generically in a public record.
- "Compatible": `--json` only gains fields.

**Check 14 and `floorhook`.**
- `pins.py` stays "the one judge"; a drifted copy, a pin behind with the floor changed, or a pin
  ahead, diverged or unknown is ❌; a pin merely behind is ⚠️; no result is ⚠️, never "current".
- It is the exception to read-only: `pins.py` fetches `origin` in the atelier checkout.
- `floorhook` "never blocks and always exits 0", a crash inside it is itself "no result", it costs
  "about a second a session", and its verdicts match check 14's.

**`idhook`.**
- It shows the messaging name and transcript id from the first moment, through a `systemMessage`
  and an `additionalContext` that tells the model to print the line first "whatever the first
  prompt asks"; a missing name prints "not yet assigned", never a guess; it never blocks.

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and live
behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is in scope,
and a non-goal that fences off the risk is a finding.

**Non-goals:** `ccclose` checks 1 to 13 except as this delta changes what they see, count or print;
`pins.py`'s own judgement beyond how check 14 and `floorhook` call it and state its result; the
later commits named above except as they change a state this delta built (`9e42ddcb` bears directly
on leg 1's harness exclusion, so judge leg 1 at your HEAD; `8ba72964` sits beside the wait-rule
paragraph and the skeleton line, so judge those at your HEAD for V4 and V5); the rest of
`CONCURRENCY.md` beyond the paragraphs this delta adds or edits; the session-open prompt's own
edits. The subagent leg's own stated gap (detached launches inside a subagent) is in scope as a
claim: judge whether it is stated where a reader of a clean line would meet it.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else. Is
   "what cannot be proven finished blocks" the right reading of his ruling, and is each ⚠️-not-❌
   carve-out (schedules, an unreadable table, unanswered questions, live peers) consistent with
   "report that as a blocker"? Is failing a close on another repo's check the right reach? Is the
   folded item's reading of "fail noisy" (the floor fails, pin lag warns) his? Is a model-facing
   instruction in `additionalContext` the right channel for a line he wants to see? Is reading each
   agent's log the right evidence for a subagent's shells, and is "either log shows it ended" the
   right rule? Is a still-running shell rightly a *fail* of the close, against a close that must not
   be blocked by a legitimate long job? Is a written rule the right remedy for the wait loops,
   against a mechanical one?
2. **Correctness & quality.** Re-drive each claim above with a probe on synthetic fixtures and
   stubs (`$CCCLOSE_PS`, `$CCCLOSE_GH`, `$CCCLOSE_ATELIER`, `$CCCLOSE_PINS_TIMEOUT`,
   `$FLOORHOOK_TIMEOUT`, a scratch `CLAUDE_CONFIG_DIR`) under your scratchpad. For the subagent leg:
   how notifications from the two logs are merged (which wins on a conflict, and does order or
   timestamp matter), how stops in either log are matched, nested agents, a log that is a
   directory, a log mid-write, an empty `subagents/` folder, and how the subagent leg meets
   `05802db4`'s after-the-fact forms. Record each overclaim against the text that makes it,
   including any claim the tests do not pin.
3. **Completeness / harvest.** Every surface that states the close checks, the listings, the hooks
   or the wait rules (V3): `RECORD.md`, `CONCURRENCY.md`, the session-open prompt's close section,
   the dispatch skeleton and any skill or prompt that stamps a dispatch from it, the identifiers
   block's field list, the README tables, the manual, the changelog, and the folded items' rulings;
   one home for each state rule and each wait rule, including any rule the skeleton states that the
   canonical paragraph does not (V4); no contradiction between them (V5), nor between check 15's
   after-the-fact forms and the wait rules (both speak of `pgrep -f`). Find tests that would stay
   green on a broken delta by mutating a scratch copy.
4. **Security & privacy**, mandatory. At design altitude: what `ccclose` reads (the process table
   with environments, other repos, other sessions' transcripts, every subagent log of a session) and
   prints into records a public repo's session pastes (prompt quotes, question answers, call-out
   lines, other repos' names, command words, subagent command text); what the hooks put into every
   session's model context, and whether text read from disk (a registry record's `name`,
   `pins.py`'s output, a repo's `CLAUDE.md`) can reach it as an instruction; whether any wait form
   the doctrine recommends matches or kills something outside the worker's own scope
   (`CONCURRENCY.md`, the machine is shared). At code altitude: the likely vectors for tools that
   parse untrusted JSONL and process tables and shell out with paths read from transcripts
   (injection through a crafted path or command, a prompt-injection string in a registry field, a
   secret in an environment value or on a command line, a record crafted to steer the parse such as
   a fake notification inside a tool result or a task-id collision across agents, unbounded reads),
   checked against an open catalogue (OWASP ASVS V5, V8 and V12, or the OWASP list for LLM
   applications on prompt injection), not memory. `/security-review` reads the session's pending
   diff, not these landed commits: aim it only by reproducing a diff in a scratch clone from a clean
   tree, or discharge it in one line with grounds and do the code-altitude read by hand. Never run
   it with this brief dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The widening writer ran each line once on 2026-12-12 UTC at `4c49e912`, from
the place each line names, under `nice`, single-process, one at a time; results below (the first
writer's results of 2026-11-29 at `78bf586e` follow them). Check `uptime` first: other passes run on
this machine and these suites are slow under load. Read exit codes explicitly.

```
nice -n 10 node --test instruments/ccclose.test.js
mandoc -T lint -W style instruments/man/ccclose.1; echo $?
cd tools && nice -n 10 python3 -m unittest test_idhook
cd tools && nice -n 10 python3 -m unittest test_floorhook
```

Observed 2026-12-12: `tests 174`, `pass 174`, `fail 0`, exit 0, in 627 s, started 03:35 UTC at a
load average near 7, rising to about 22 during the run. `mandoc` printed nothing and exited 0. `test_idhook`:
`Ran 3 tests`, `OK`, exit 0. `test_floorhook`, run alone after the suite: `Ran 20 tests`, `OK`, exit
0, in 28.8 s at a load average near 12. The suite now holds later passes' tests as well
(`160/1950`, `160/1980`); a failure in one of those is that pass's evidence, not this one's, but
report it.

Observed 2026-11-29 at `78bf586e`: `tests 165`, `pass 165`, `fail 0`, exit 0, in 480 s, at a load
average near 17 (an earlier attempt under load near 200 was stopped unfinished after about 20
minutes; that is load, not a result). `mandoc` clean. `test_idhook`: `Ran 3 tests`, `OK`.
`test_floorhook`: run alone, `Ran 20 tests`, `OK`, in 62.6 s at a load average near 250; an earlier
run, made while the `ccclose` suite was also running, reported `FAILED (failures=1)` in 297 s, the
failing test's name not captured. Treat that suite as possibly timing-sensitive under load and say
which test, if any, fails for you.

**The measurements.** The process-environment measurement (session id inherited, detached children
keep it, Apple binaries hide it, MCP servers carry it) is an asserted proof on an older harness
version: re-measure it on yours, with a harmless `sleep` you start and stop yourself, and record
the harness version (2.1.332 on 2026-12-12). The 600-transcript census of session-starting tool
names, and the 140-launch census of subagent background launches ("21 only in the parent's",
"none in neither"): re-derive each read-only with a script that prints counts only, never content,
or with `instruments/ccclose --json` against sessions that have subagents; if the store has moved or
the method cannot be recovered, say what you measured instead and how it differs. Neither
brief-writer ran these: they read other sessions' transcripts, which is the pass's own act.

**The doctrine's own forms.** Each wait form the doctrine recommends should be run once in a
scratch shell on this machine and shown to end: the bracketed `pgrep -f`, `kill -0 <pid>`, and
whatever the doctrine means by "give every wait a timeout". Record the exact commands and exit
codes. Neither brief-writer ran these: what "a timeout" means is a judgement the pass makes.

**The live proof.** Run `instruments/ccclose --json` once on your own review session, read-only,
from your worktree, and record check 15's `counts` and each listing's totals (no prompt text, no
other repo's name). If the store holds a session whose subagent left a background shell, run
`instruments/ccclose --session <that id> --json` and record check 15's `counts` and the subagent
lines' state only (no command text); if none exists, say so. You may construct one safely: in your
own session, a subagent that starts a harmless `sleep` in the background and is then stopped by you,
with `ccclose` read before and after; disclose it, and touch no other session's shells. Run each
hook once against a scratch config dir and a scratch child repo with synthetic input, and once timed
(`/usr/bin/time`) as wired, to test the "about a second" and "never blocks" claims. Neither
brief-writer ran these.

## House rules for this run

- **Live systems:** read-only reads only. No write to any transcript, no stop of any process or
  shell you did not start, no write to the live user config dir or `settings.json`, no fetch in a
  real checkout outside the tools' own announced fetches (prefer stubs). A check that needs a live
  write is marked NOT RUN, with why. No push beyond the orchestrator's own landing of the records,
  no write to GitHub.
- **Never print a secret** or any personal data. The process table carries environments: print
  pids and counts only. Other sessions' transcripts and subagent logs are read only through the
  tools or a script that prints counts and types; quote none of their content.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file and
  your review log. Other sessions and passes are live on this machine: touch nothing outside your
  worktree and scratchpad. Child repos are read-only and reported by count only, never by name or
  path.
- One heavy process at a time, foreground, with a long timeout. Never run an installed tool by bare
  name from `PATH`: use `instruments/<x>` or `python3 tools/<x>.py` from your worktree.
- This pass is pending while you run it: anything you write to a pointer or a commit subject before
  act 2 names the held sibling by count only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at about 100 columns; NZ English. This repo
  is PUBLIC: quote no secret, email address, home path, private repo name or estate fact.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it, and says whether it
  is *reproduced* (an issue) or a *risk* (`REVIEW.md` § *When a finding is fixed before use*).

**Reviewer's start-up reading:** skip the session-log step of the repo's read order, whatever your
spawn prompt says; the log is on rule 2's barred list. If you met any of it anyway, disclose what.
Do not run `ccopen` at start-up: it prints session-file names.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material is held outside the repo under the rule-1 split and released only after the reviewer's act-1 findings are committed -->

Rule 2 bars until act 2: `docs/ROADMAP-DONE.md`, `docs/SESSIONS.md`, `docs/sessions/` (one delta
commit adds a session file), every prior verdict in `docs/reviews/` (earlier passes on `ccclose`
included), the withdrawn brief `docs/reviews/2026-11-29-1941-ccclose-subagent-shells-cold.md`
(its matter is folded in here; its text carries nothing this brief does not), every item under
`docs/roadmap/160-doctrine-review-owed/` beyond its title (the queue pointers and the folded
`160/1560` and `160/1910` carry the authors' questions and readings), the delta commits' message
bodies, and beyond their first line:

- `docs/roadmap/210-instruments-open-features/460-ccclose-blocks-on-any-work-the-session-launched.md`
- `docs/roadmap/210-instruments-open-features/480-ccclose-takes-over-the-prompt-s-close-checks.md`
- `docs/roadmap/210-instruments-open-features/490-every-session-opens-with-its-name-and-transcript-id.md`
- `docs/roadmap/210-instruments-open-features/510-ccclose-counts-the-grep-its-own-output-is-piped-into.md`
- `docs/roadmap/210-instruments-open-features/540-ccclose-cannot-be-shown-a-detached-launch-ended.md`
- `docs/roadmap/210-instruments-open-features/550-ccclose-detached-launch-with-no-pid-cannot-clear.md`
- `docs/roadmap/210-instruments-open-features/690-worker-background-waits-never-end-and-ccclose-misses-them.md`
- `docs/roadmap/210-instruments-open-features/700-ccclose-counts-a-resumed-sessions-mcp-server-as-live-work.md`
- `docs/roadmap/020-policy-as-code-programme-five-tracks-mik/470-a-hook-that-fails-noisy-when-a-child-floor-copy-is-stale.md`

(the intent records, each carrying an author's account of the build; `690` also carries its stated
gap and its answers to the review bar's three questions; the principal's words that bear on this
pass are quoted above). The board index, `docs/ROADMAP.md`, lists items by title; read no further
in it than a title.

**This brief's held sibling is not in the tree.** Whoever orchestrates the pass holds it outside
the repo and every worktree and releases it to you only after your act 1 is committed; by count it
holds 36 questions and 13 facts. Never look for it, or the withdrawn brief's own held
sibling, in git history, other checkouts, scratchpads or temporary directories. Run by hand with no
orchestrator, you open it yourself, as a deliberate second act, after act 1 is committed, and
disclose when.

The delta's own comments, docstrings, design notes, manual, README sections, `RECORD.md` and
`CONCURRENCY.md` text, the dispatch skeleton and `CHANGELOG.md` entries carry the authors' account
of why; they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/reviews/2026-11-29-1941-ccclose-subagent-shells-cold.md \
  --also-exclude docs/roadmap/210-instruments-open-features/460-ccclose-blocks-on-any-work-the-session-launched.md \
  --also-exclude docs/roadmap/210-instruments-open-features/480-ccclose-takes-over-the-prompt-s-close-checks.md \
  --also-exclude docs/roadmap/210-instruments-open-features/490-every-session-opens-with-its-name-and-transcript-id.md \
  --also-exclude docs/roadmap/210-instruments-open-features/510-ccclose-counts-the-grep-its-own-output-is-piped-into.md \
  --also-exclude docs/roadmap/210-instruments-open-features/540-ccclose-cannot-be-shown-a-detached-launch-ended.md \
  --also-exclude docs/roadmap/210-instruments-open-features/550-ccclose-detached-launch-with-no-pid-cannot-clear.md \
  --also-exclude docs/roadmap/210-instruments-open-features/690-worker-background-waits-never-end-and-ccclose-misses-them.md \
  --also-exclude docs/roadmap/210-instruments-open-features/700-ccclose-counts-a-resumed-sessions-mcp-server-as-live-work.md \
  --also-exclude docs/roadmap/020-policy-as-code-programme-five-tracks-mik/470-a-hook-that-fails-noisy-when-a-child-floor-copy-is-stale.md \
  --also-exclude docs/ROADMAP.md \
  "checkLaunched|launchForms|readProcs|askedAll|otherRepos|liveSessions|checkPin|floorhook|idhook|readSubagentShells|subShells|subUnreadable|run_in_background|pgrep -f|must be able to end"
```

`--include-barred` only with disclosure in the verdict.

## Process

**Act 1.** Reproduce the floor first; work the lenses, your own assumptions and the re-run list.
Append your verdict below a `---` divider in THIS file: provenance repeated (how you were spawned,
your tier and the model you find yourself running as, any orchestrator with its spawn prompt, what
you read, the UTC day, the HEAD you pinned), per-lens answers with one line for each group in the
table above, V1–V7 each answered or discharged with grounds, each load-bearing assumption damaged
or confirmed with its probe, a per-commit ledger (read body-free yes/no, findings by id), findings
with stable IDs (prefix `LW`: `LW1`, `LW2`, …), severities (MAJOR / MODERATE / minor / note) and
the *reproduced* / *risk* label, an overall PASS / PASS-WITH-FINDINGS / FAIL line with counts and
the MAJOR count first, a re-run ledger, a live-behaviour ledger (each NOT RUN with its grounds), the
method record `REVIEW.md` § *The lifecycle* requires, and a follow-up checklist. Then STOP: act 1 is
committed, unrevised, **before** the sibling is opened. Edit no other file.

**Act 2.** Open the sibling and the barred records; screen the delta commits' bodies. Append
`### Reconcile` beneath your verdict, with per-finding notes against the sibling's questions and the
authors' account, any finding formed at reconcile marked as such with an `LW` id after your last,
and the overall line restated, MAJOR count first. Never revise act-1 text. Then the sibling is
folded in below the reconcile.

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept beneath it. Under
the overall verdict, say plainly in five lines: whether a session can still read "ready to close"
over work it launched that is still running; whether it can over a background shell one of its
subagents left running; whether `ccclose` can fail a close on work that is not the session's own;
whether either hook can block a session or put text it read from disk into the model's context as
an instruction; and whether a worker following the wait rules as written, on this machine, writes a
wait that ends.
