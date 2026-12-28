# Cold review — `ccclose` check 15 and its four close listings, check 14, the two session-open hooks `idhook` and `floorhook`, and a subagent's background shells with the rule that a worker's wait must be able to end (`160/1710`, with `160/1560` and `160/1910` folded in)

**Status:** ACT 1 WRITTEN, 2026-12-27 UTC — the cold pass ran in the principal's weekly review
drain, on his approval of the review tier (the drain ordered 2026-12-27 at about 11:10 UTC, "Keep
pushing" at about 21:55 UTC, as the orchestrator reports it). Verdict below the divider: **Not
ready to use** (FAIL in this brief's older words), 2 MAJOR · 8 MODERATE · 6 minor. Act 2, the
reconcile against the held sibling, is pending. Was QUEUED 2026-12-12; widened 2026-12-12 to cover
`160/1910`'s delta (the HELD state of 2026-11-30 was lifted by that widening).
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

---

## Verdict — cold pass on `160/1710` (act 1, written 2026-12-27 UTC)

**Overall: Not ready to use** (in this brief's older words, FAIL) — **2 MAJOR · 8 MODERATE ·
6 minor**, and 6 notes. The verdict word judges the work, not the review (`REVIEW.md` lifecycle
step 3). It rests on the two MAJORs: `LW1` and `LW2`. Every finding is the principal's to decide
(rule 3); nothing here is applied.

The five plain lines the brief asks for:

1. **Can a session still read "ready to close" over work it launched that is still running?**
   Yes. Check 15 printed ✅ with every count at zero over a command the harness had moved to the
   background (`LW2`), over a backgrounded call that detached a loop (`LW3`), and after three
   kinds of "proof" that do not show the work ended (`LW7`). All reproduced on fixtures; the
   moved-command shape occurs 1,046 times in this machine's store.
2. **Can it over a background shell one of its subagents left running?** A shell the subagent
   started with `run_in_background` is caught: shown live, listed ❌ while alive and ✅ after a
   stop. A shell the subagent detached itself (`nohup … &`), and a subagent's Monitor, are read by
   no leg: shown live, both ran unlisted (`LW4`).
3. **Can `ccclose` fail a close on work that is not the session's own?** Yes. One read of another
   repo put four ❌ on a peer's worktree, branch, unpushed commit and "missing" session record
   (`LW5`). It also fails on its own old shells that cannot be running and cannot be cleared
   (`LW8`).
4. **Can either hook block a session, or put text it read from disk into the model's context as
   an instruction?** Block: no; both always exit 0, in every test and probe. They delay the start
   (floorhook 4.7–4.9 s as wired at load ~165, up to ~14 s when it times out). Disk text: yes.
   `idhook` passes the registry's `name` verbatim, newlines and all, under the words "the
   principal's standing order … is exactly:". `floorhook` passes the repo folder's name verbatim,
   and clipped pieces of the child's `CLAUDE.md` and of upstream commit subjects (`LW10`).
5. **Does a worker following the wait rules as written, on this machine, write a wait that
   ends?** By PID (`kill -0`, `wait`): yes, shown. By the bracketed `pgrep -f`: only when no
   process of any session on the machine matches; it matched two foreign processes when run
   (`LW9`). By "a timeout": no form is given and `timeout` does not exist here (`LW11`).

### Provenance (rule 4, V7)

- **Reviewer:** a fresh subagent started for this pass alone. Model I find myself running as:
  `claude-fable-5-2` (the harness names it Fable 5.2). Review tier Fable, checked at selection by
  the orchestrator.
- **Spawned by:** the per-pass orchestrator, headless Opus 5.5 session `d9f1ef83`, itself started
  for this pass by drain session `6c31d9bd-5900-4cce-9a86-bbf09fc0defb`. The orchestrator holds
  the context partition and commits the records. Its spawn prompt is attached at the end of this
  verdict, verbatim, with each absolute path replaced by a named placeholder (`<WORKTREE>`,
  `<REVIEW_LOG>`); I made those replacements and no other change. It carries process only: paths,
  the barred set, the log, load rules, the deliverable's shape, release timing. It holds no
  question about the delta, no pointer to where risk lives, and no severity. The release message
  and any resume message will be quoted in act 2.
- **Barred-set choice (the orchestrator's, as told to me):** it checked `12a41aa2`, `78ca9153`,
  `a2097e54`, `057cdb77`, `c7a1e36e`, their workers and everything they started or instructed,
  `8a554ca5` and its workers, `af8ed913` and `6346300e` against itself and the drain session;
  neither is on the list. What I could check myself: my environment's session id begins
  `d9f1ef83`. I cannot check from inside who started that session.
- **Approval:** the orchestrator reports the principal approved this pass as part of his weekly
  review drain, by typing the review run command at about 2026-12-27 11:10 UTC and "Keep
  pushing" at about 21:55 UTC. I did not see those words myself.
- **Contact:** none with any author or brief-writer. The only messages I received are the spawn
  prompt and the harness's own task notices.
- **Pinned HEAD:** `c80bdbde63fc3df5efab575d0026b6cca96ecf05`, in the review worktree `<WORKTREE>`
  (a fresh detached worktree of mainline, clean at start). Harness: Claude Code 2.1.332; macOS
  26.7.3, Darwin 25.6.0.
- **What I read:** this brief whole; `docs/method/REVIEW.md` whole; each of the eleven delta
  commits body-free through `tools/coldsweep.py --commit` (never plain `git show`); at HEAD the
  check-15 code whole (`instruments/ccclose` 2386–2514, 2756–3278), the listings code
  (4296–4455 at HEAD, the rest through its commit's diff), the check-14 code (2236–2357), the
  notification and store readers,
  `tools/floorhook.py` and `tools/idhook.py` whole, their tests, the wait-rule paragraph and its
  neighbours in `CONCURRENCY.md` (1125–1215), the dispatch skeleton whole, `RECORD.md` 108–150,
  the session-open prompt's *Ending the session*, `SECURITY.md`, and the cited sections of the
  design note and manual. The design note and the manual were read through the delta's hunks and
  the sections cited, not end to end at HEAD.
- **Barred material:** none opened. I skipped the session-log step, `ccopen` and the open-PR
  step. File names only reached me in three places: coldsweep's "left out" footers and
  `git show --stat --format='%h %s'` printed the titles of board items and of one
  `docs/sessions/` file the delta touched; a count of `deferred` file names in `docs/reviews/`
  printed 3; and the brief's sweep listed hit counts per file under `docs/roadmap/` (I read no
  hit line there). The harness also loaded user-level and repo instruction files, which hold
  private context this verdict does not carry.
- **The held sibling:** not looked for. Act 2 follows its release.

### Method

Order: the floor (tree holds the delta, 12 ancestors present); the delta read body-free; my own
assumptions named; then probes, each against a claim: the doctrine's wait forms in a scratch
shell; both hooks against a scratch config dir and synthetic repos, then once as wired; the live
proof on this session, with three constructed probes of my own; 27 synthetic transcripts through
the tool's exported functions; two CLI-level scratch worlds for the other-repo listing; the
process-environment measurement; two count-only censuses of the whole local store (2,295
transcripts, 5,107 agent logs); the four re-run lines; 14 mutations on scratch copies; the
security catalogue (OWASP ASVS 4.0.3 V5, V8, V12 and OWASP LLM01:2025, fetched, not recalled).
Every command and its result is in the review log, folded in below this verdict by the
orchestrator. Suites ran under `nice -n 10`, one at a time; the load average was between 21 and
810 throughout and is recorded beside each result.

**Not done, and why:**

- `/security-review`: NOT RUN. It reads the session's pending diff, and this delta is landed;
  the only pending change in my tree is this brief, which it must never be aimed at. I am also a
  subagent inside the orchestrator's session. The code-altitude read was done by hand against
  the catalogue instead.
- The fourth leg of the process-environment measurement (the harness's MCP servers carry the
  session id): NOT DONE. This headless session showed no child of the harness carrying the id, so
  there was nothing to measure. The other three legs were re-measured.
- A real session start under the two hooks: NOT RUN. A subagent sees no `SessionStart` hook. I
  measured the hooks as wired by hand and counted their effect in stored transcripts instead.
- Check 14 on a real child repo through `ccclose`: NOT RUN (not asked; `floorhook` as wired ran
  the same `pins.py` against one real child).
- `LW1`'s exact trigger and probe file are **withheld from this public file and from the log**:
  `SECURITY.md` asks that a flaw in shipped tooling be reported privately first, and this file is
  published when it is pushed. The class is stated fully enough to re-run. The specifics go to the
  principal through the orchestrator's relay of my reply. This narrows "a third party could
  re-run the method" for that one finding, on purpose.

**My own slips, disclosed:** a `time` capture went through a file under `/tmp` instead of my
scratchpad (two timing lines, removed in the same command). One measurement probe's clean-up
killed nothing because of a subshell error, and a `tail -f /dev/null` of mine ran for about 35
seconds before the next read showed it and I stopped it by pid. Two section times in the log
were written from memory and are corrected there. One hook probe (H6) tested nothing and is not
counted.

### Load-bearing assumptions, named first, then tested

| # | Assumption the delta rests on | Result | Probe |
|---|---|---|---|
| A1 | The session id in a process's environment finds the session's live work | **Damaged** | Re-measured: `node` and the framework Python show it; `sleep`, `sh`, `bash`, `zsh`, `perl`, `tail` do not. Shell-script work is invisible to leg 1. |
| A2 | The transcript's tool *inputs* list everything launched | **Damaged** | The harness moves foreground commands to the background (1,046 in the store); a backgrounded call can detach; subagents' logs hold their own launches (997 launch-form calls). |
| A3 | Every ended background shell gets a terminal notification | **Damaged for subagents**, holds for parents | 40 subagent launches over a day old have no end in either log; 0 parent launches do. |
| A4 | The time window attributes work in a repo to the session, in other repos too | **Damaged** | `LW5`: a peer's work, four ❌. |
| A5 | The session's own log names every directory it worked in | **Damaged** | `LW6`: a subagent's commit in another repo, "none found". |
| A6 | A git read in any directory a transcript names has no side effect | **Damaged** | `LW1`. |
| A7 | The registry `name` and `pins.py`'s output are safe to put in front of the model | **Partly damaged** | 8 of 12 live names are free text set by a hook or auto-titled; `LW10`. |
| A8 | `pgrep -f` matches the loop's own shell | **Damaged on this machine** | T1, T1bg, T6: 0 self-matches. |
| A9 | A command-line pattern identifies the worker's own process on a shared machine | **Damaged** | 4 matches, 2 foreign. |
| A10 | The model prints the id line when `additionalContext` asks | Mostly **confirmed** | 576 of 606 stored sessions with a first reply start with it. |
| A11 | A hook cannot block a session | **Confirmed** | exit 0 in every test and probe; the delay is bounded by the wired timeout. |
| A12 | `pins.py` is the one judge, and "fail noisy" means the floor | **Confirmed** | both callers only read its JSON; see lens 1. |
| A13 | A subagent shell's end may be in either log | **Confirmed** | 726 of 2,754 ends are in the parent's log only. |

### Lens 1 — approach and assumptions

- **Check 15.** "What cannot be proven finished blocks" is the right reading of his words. The
  build does not hold to it: the legs read what a call *asked for*, not what happened (`LW2`,
  `LW3`), and three clearing forms accept evidence that is not proof (`LW7`). The ⚠️ carve-outs
  (a schedule, an unreadable table, an unanswered question, a live peer) are consistent with
  "report that as a blocker" as long as ⚠️ is never read as ready: the verdict line says "no check
  fails; some need a look" and the prompt says "fix or name every ⚠️". One caution: the exit
  status is 0 on ⚠️, so anything keyed to the exit code reads an unreadable process table as
  clean.
- **Listings.** Listing every prompt and question is sound and cheap. Failing the close on
  another repo's check is the wrong reach as built: the checks there attribute by time alone, and
  the session-open prompt tells the session to "fix every ❌" (`LW5`).
- **Subagent shells.** Reading each agent's log is the right evidence, and "either log shows it
  ended" is right (A13). A still-running shell as ❌ is right against his words. The cost is that a
  shell with no recorded end blocks for ever (`LW8`).
- **Wait rules.** A written rule plus the close check is a proportionate remedy. The rule's first
  remedy is the weak one: it keeps matching by name on a shared machine. The PID and the
  exit-line forms are the ones that hold (`LW9`).
- **Check 14 and `floorhook`.** The reading of "fail noisy" is defensible and I confirm it: his
  words, as the tool quotes them, are about "the safety rules" being up to date, which is the
  floor copy, not the pin's age. A pin merely behind warns; a drifted copy or a moved floor
  fails. One soft spot: when `pins.py` cannot say whether the floor moved, `floorhook` tells the
  model "not urgent" and tells the user nothing.
- **`idhook`.** `systemMessage` is the right channel for a line he wants to see. The
  model-facing instruction is a second channel that works about 95% of the time and costs an
  injection surface (`LW10`). It reaches SDK sessions too: 15 of 15 stored `sdk-py` sessions
  start their first reply with the line.

### Lens 2 — correctness, one line per group

| Group | Answer |
|---|---|
| Check 15 (`20fd0f09`) | Legs 1, 3, 4 behave as described on their own fixtures. Leg 2 misses moved commands (`LW2`) and never reads a backgrounded call's own launch (`LW3`). `wait` anywhere clears a launch (`LW7a`). A `RemoteTrigger run` and a shell with no notice cannot be cleared (`LW8`). "Numbers 13 and 14 stay put" and "seven fields" hold at HEAD. The 600-transcript census reproduces: 0 session-starting tool names. |
| Listings (`e4d572d1`) | Prompts, questions, call-outs, live sessions: as claimed on fixtures and on this session (1 prompt, 0 questions, 2 live peers). Other repos: `LW1`, `LW5`, `LW6`. `--json` only gained fields. |
| Listings fix (`8556061a`) | As claimed; no finding. |
| `210/510` (`54f91ad3`) | The pipe sibling is excluded and the harness-parent guard is pinned by a test (mutation MU8 is caught). No finding. Its claim that a `&` in the same command "is still read by leg 3" was not probed live. |
| `210/540`, `550` (`05802db4`) | The three forms work as written. Two accept non-proof (`LW7b`, `LW7c`). The pid form is sound. None of them reaches leg 2 (`LW8`). |
| `idhook` (three commits) | Shows both ids; a missing name says so; never errors. The name is unsanitised (`LW10`). |
| Check 14 (`74a0ceaf`) | Sound. `pins.py` stays the judge; no result is never "current". No finding. |
| `floorhook` (`2f9b9fb2`) | Verdicts match its table on fixtures (20 tests pass). Disk text reaches the model (`LW10`); the cost claim does not hold under load (`LW13`). |
| Subagent shells, wait rules (`1de3ef1f`) | The background leg works, shown live. Everything else a subagent launches is unread (`LW4`). "None in neither" does not re-derive (`LW14`). The wait rules: `LW9`, `LW11`. |

The subagent leg's edges, as the brief lists them: notifications from the two logs are merged
into one map, the parent's entry overwriting the agent's for the same id, the last one in a log
winning, with no use of order or time (P10, P10b); a stop counts from the parent or the *same*
agent, not from another agent (P10c, fail-closed); nested agents: the store holds no nested
agent-log folder (0 of 5,107), so the flat listing misses none; a log that is a directory makes
the line ⚠️ (the suite's own test, and mutation MU3 is caught); a log mid-write: a launch with no
result yet is ❌ (P11b), a torn last line is skipped silently (P11, transient); an empty folder
or log passes (P11c); the after-the-fact forms of `05802db4` do not apply to a background shell,
the parent's or a subagent's (P13).

### Lens 3 — completeness and harvest

- **V3 sweep** (the brief's `coldsweep` command with every exclusion; 145 hits over 947 files).
  The renamed list reached `CONCURRENCY.md` (line 1418). The wait rules live in the canonical
  paragraph, the skeleton and the changelog only; no skill restates them. `RECORD.md`'s Agents
  line and close-evidence bullet were widened. Check counts agree at HEAD in the README, the
  design note, the manual and `--help` (sixteen, after a later pass's check).
- **Not harvested:** the harness's own record of a moved command (`backgroundTaskId` on a result)
  was already in every transcript and already written up in `CONCURRENCY.md` (`320/680`); leg 2
  did not use it (`LW2`). The subagent reads that `commitEvidence` already does were not reused
  for directories (`LW6`).
- **Tests that stay green on a broken delta** (mutations on scratch copies): `KillShell` handling
  can be deleted everywhere (MU5, MU6, MU9; the test file never mentions `KillShell`); `pgrepGone`
  can drop its exit-code condition (MU13); all three wait rules can be deleted from the skeleton
  and from the canonical paragraph (MD1, MD2). No fixture carries a backgrounded call with a
  launch form, a moved command, or a `pgrep -q`. Eight other mutations were caught.

### Lens 4 — security and privacy

Design altitude: `ccclose` reads the whole process table with environments into memory and
prints only pids, ages and a few argv words; it reads every agent log of the session and other
sessions' transcript tails through `cclive`; it prints prompt quotes (200 characters, up to 40),
question answers, call-out lines, other repos' names and the first 70 characters of commands
into output that sessions paste into records in a public repo. Code altitude, against the
catalogue: no command injection through a crafted path or command string (argument arrays, no
shell; ASVS 5.3.8); a fake notification inside a tool result is not accepted (P12); a task-id
collision across agents cannot end another agent's shell, but the same id in the parent's log
does, by design (P10); reads are bounded where it matters (line streaming, 2 MiB cap on
`CLAUDE.md`, 4,000-character result cut). Findings: `LW1` (ASVS 12.3.5, 12.3.6), `LW10` (ASVS
5.1.3, 5.2.2; LLM01 strategies 3 and 6), `LW12` (ASVS 8.3.4, 8.3.5). On the wait forms: none of
the recommended forms kills anything; the bracketed `pgrep -f` *matches* outside the worker's
scope (`LW9`). `/security-review`: discharged above, with grounds.

### Standing checklist

- **V1 no claim stronger than its evidence:** `LW2`, `LW3`, `LW4`, `LW7` (each against "fails
  closed" / "each fail-closed"), `LW6` ("none found"), `LW9` (the stated mechanism), `LW13`
  ("about a second"), `LW14` ("none in neither").
- **V2 re-run every recorded proof:** done; ledger below. Two recorded proofs do not reproduce
  in full: the subagent census (`LW14`) and the first re-run line's exit 0 (note N1).
- **V3 a changed rule swept to every mirror:** swept, lens 3. One stale mirror, machine-local:
  the README's `idhook` wiring is not the live wiring (`LW16`).
- **V4 one fact, one home:** the skeleton's "Leave no background process running" has no
  sentence in the paragraph its table row cites (`LW11`). `ccclose` and `floorhook` each locate
  the atelier checkout by a different list (noted, not raised: both end at the script's own
  checkout in the house's layout).
- **V5 no contradiction:** the wait rule says bracket a `pgrep -f` pattern; check 15's own
  "gone, by command line" form refuses any pattern with a bracket (`LW9c`). `RECORD.md` says
  "Other repos it wrote to"; the tool lists repos it only read (under `LW5`). Cross-references
  checked for the rule reached: the skeleton's row "Waits that can end" reaches the paragraph at
  `CONCURRENCY.md` 1170, which holds the three rules; `RECORD.md`'s teardown reference reaches
  § *Orchestrated queue runs*.
- **V6 security and privacy:** lens 4.
- **V7 spawn provenance:** stated in the brief, repeated above, spawn prompt attached. The
  off-tier orchestrator is disclosed here; I saw nothing in its prompt that forms a finding.

### Findings

Each carries its severity, whether it is *reproduced* (an issue) or a *risk*, and the commit
that introduced it. Counsel is mine, labelled, and decides nothing.

**`LW1` — MAJOR · reproduced (issue) · security · `e4d572d1`.** The *Other repos touched*
listing runs git reads, a status read among them, inside every directory the transcript names:
a Bash record's working directory, a `cd`, a `git -C`, the folder of a written file. Git honours
a directory's own repository configuration, and that configuration can name a program for git
to run during an ordinary read. So content on disk decides what `ccclose` executes. Probe, all
in scratch with a harmless marker script: a scratch repository carrying such a setting; a
transcript whose only act there was `ls`; `ccclose --session … --json` run from a different
repo. The marker was absent before and present after: the script ran twice in a default run and
twice more under `--identifiers`. The session never ran git there itself. Before this commit
`ccclose` ran git only in the repo it was started from. The case that matters is an unpacked
archive or a received folder with a `.git` directory, which a careful session would not run git
in and which `ccclose` then enters for it at every close. Class: a security hole, shown by a
constructed case. *Recurrence prevention:* one hardened git wrapper for every read made outside
the home repo, which switches off the settings that name programs, or a rule that the listing
only enters repos the session's own git commands already ran in; and a fixture with a hostile
configuration that fails the suite if a program runs. The exact setting is withheld here (see
*Not done*). *Counsel:* fix before the tool is next run after touching any folder not created by
the estate; consider whether the private-report path in `SECURITY.md` should have carried this
before any public text.

**`LW2` — MAJOR · reproduced (issue) · `20fd0f09`.** Leg 2 counts a background command only when
the call's *input* says `run_in_background: true` (HEAD line 2788). The harness also moves
foreground commands to the background by itself, and records that on the *result*
(`backgroundTaskId`). Such a command is never a candidate. Probe P14: a foreground call whose
result carries a background task id and no notification yet → check 15 ✅, every count zero, no
item. The store holds **1,046** such moved commands in parents' logs (against 3,630 flagged
ones); `CONCURRENCY.md` already documents the behaviour (`320/680`). Leg 1 covers a moved
command only when its process shows its environment, which shells and platform binaries do not
(A1). This is the plainest way a session reads "0 background command(s) not ended" while one is
running. Class: silent. *Counsel:* key leg 2 on the result's task id, whatever the input said;
add the fixture.

**`LW3` — MODERATE · reproduced (issue) · `20fd0f09`.** For a `run_in_background` call,
`noteLaunch` returns before it reads the command's launch forms. Probe P1: a backgrounded call
whose command is `nohup sh -c "while true; …" > /dev/null 2>&1 &`, then the shell's own
`completed` notice → ✅ "completed notification"; the same command in the foreground → ❌ (P1b).
The shell ends at once, the loop does not, and nothing judges the loop. 19 parent calls and 132
subagent calls in the store have this shape. Class: silent.

**`LW4` — MODERATE · reproduced (issue) · `1de3ef1f`.** Only `run_in_background` shells are read
from a subagent's log. Live, as a subagent of this session: my detached `nohup sleep … &` (a
platform binary, no environment shown) and my Monitor (the harness calls it a `local_bash`
task) were listed by no leg while alive; my `run_in_background` sleep was listed. On a fixture
(P9) a subagent's detached loop, 60-minute Monitor, durable `CronCreate` and Workflow gave ✅ with
no item. The store holds 997 launch-form calls in 358 agent logs across 152 sessions, and 1,491
subagent Monitor calls, none of them read. The limit *is* stated: in the design note's leg-2
paragraph and in one sentence of the manual. It is not in the design note's § 11 list of what
is not mechanised, not in the manual's "Known limits", and not in the output: a reader of a
clean line does not meet it. The Monitor part is bounded by the harness's own expiry. His words
name "sub agents". Class: silent. *Counsel:* read legs 3 and 4 from agent logs as well, or print
on the check-15 line, whenever a session has subagents, that only their background shells were
read.

**`LW5` — MODERATE · reproduced (issue) · `e4d572d1`.** A check that fails in another repo fails
the close, and those checks attribute by the time window alone. Probe R1: the session ran one
read (`git -C <other> log -1`); a peer had an unpushed commit, a branch and a worktree there,
all inside the window → exit 1, four ❌: the peer's worktree and branch as "created in the
window", "1 commit(s) from the window on no remote", and "no commit in the window adds a session
file" (the peer's commit makes the session owe a record). The design note's own limit
names only "a warning … the session did not make". The session-open prompt then says "fix every
❌". The suite's own test for this listing uses reads only, so it pins this behaviour. Also:
`RECORD.md` asks for "Other repos it wrote to"; the block lists repos it only read. *Counsel:*
fail elsewhere only on what the session's own commands made (the identifiers block already
matches commits to commands); print the rest as ⚠️.

**`LW6` — MODERATE · reproduced (issue) · `e4d572d1`.** Directories are read from the parent's
log only. Probe R2: a subagent's log holds a `cd` into another repo and a commit there; the
parent's holds nothing → `otherRepos.items` 0, and the identifiers block prints "Other repos:
none found". In orchestrated runs the workers do the work. The limits in the design note do not
mention subagents. Class: silent.

**`LW7` — MODERATE · reproduced (issue) · `20fd0f09` (a), `05802db4` (b, c).** Three accepted
proofs do not show the launch ended, against "All are fail-closed: evidence that does not match
is no evidence".
(a) `wait` anywhere in the command clears every launch in it: `sleep 5 & wait; nohup python3
server.py … &` → ✅ "the command waited for its own jobs" (P2; also after `disown`, P3, and for
a launch inside a subshell, P3b). Live: that command returned with the later launch alive.
(b) "Gone, by command line" takes any plain substring of the command *text*, including words
that are never in a process's arguments: `pgrep -f 'worker.py > out.log'` → ✅ (P5; a quoted
form, P5b). Live: `pgrep -f 'sleep 304 > /dev/null'` exited 1 while that sleep was alive.
(c) The exit-line pattern matches anywhere in a line, so a progress line clears the launch:
`step 1 exited with code 0` followed by `step 2 running` → ✅ (P6); `shard 1 rc=0` from a `grep`
of the log → ✅ (P6c). The design note says a progress line is not an end; the pattern does not
hold that. The ❌ message itself invites these three forms. *Counsel:* tie `wait` to position and
to jobs the shell still owns; match (b) against words outside redirects and quotes; anchor (c) to
a whole line.

**`LW8` — MODERATE · reproduced (issue) · `20fd0f09`, widened to subagents by `1de3ef1f`.** Some
blockers have no way to clear. A background shell with no terminal notice stays ❌ for ever: no
later read counts for leg 2 (P13), a stop of a task that is gone is an error and is not taken,
and a kill by pid leaves nothing the check reads. Live: `ccclose --session` on two stored
sessions last written 41 and 42 days ago, on a machine up 8 days, reads ❌ with two subagent
"background command(s) not ended" each; 29 stored sessions read this way. A `RemoteTrigger run`
stays ❌ after a later `get_run` shows it completed (P16; 12 such calls in the store). And
`RemoteTrigger get_run_log`, a read, is listed ⚠️ as "a schedule still pending" (P15; 33 calls):
the read-only pattern lacks it. This is the other half of plain line 3: a close failed on work
that is not running. *Counsel:* let a session show a shell ended (the pid forms of `05802db4`
could serve), and age out what a reboot must have ended.

**`LW9` — MODERATE · reproduced (issue) · `1de3ef1f`.** The first wait rule.
(a) Its first-named remedy, `pgrep -f '[m]ake test'`, still matches by name across the whole
machine. Live: `pgrep -f '[n]ode --test'` matched 4 processes; 2 carried this session's id, 2
did not. A worker waiting that way waits on other sessions' runs, and on a busy machine ends
only by its timeout. The same file's kill rule says "never by a name pattern"; the wait rule
recommends one.
(b) The stated mechanism does not happen here: "the loop's own shell command line contains its
pattern, so the loop always finds itself". This `pgrep` leaves out its own ancestors: an
unbracketed loop with no target ran 0 iterations, in a foreground shell and in a background
shell (T1, T1bg), and 0 of 30 in two pipeline forms (T6). What does reproduce is two loops on
one pattern finding each other, which the bracket does cure (T7, T8). The rule is still a good
rule; its reason is wrong for the machine it is handed on (V1).
(c) Check 15's own "gone, by command line" form refuses a bracketed pattern, so the doctrine's
form and the instrument's form are opposites (V5).
*Counsel:* make the PID and the exit-line the rule and `pgrep -f` the exception, and say "another
process that quotes the pattern" rather than "itself".

**`LW10` — MODERATE · risk (mechanism reproduced) · security · `9515ac7f`/`4a63f3cd`,
`2f9b9fb2`.** Both hooks put text read from disk in front of the model without marking it as
data. `idhook`: a registry record whose `name` holds a blank line and an instruction sentence
reaches `additionalContext` verbatim, after the words "the principal's standing order … is
exactly:" (H2); a 200,000-character name passes whole (H3). The name is not only a harness
slug: of 12 live records, 7 names were set by a hook and 1 auto-titled, all free text with
spaces. `floorhook`: the repo folder's name is not clipped (F1, a newline reaches the context);
`ref`, `behind` and `copy` are not clipped (F7, stand-in only); `copy_detail` quotes a line of
the child's `CLAUDE.md` (F2) and up to three upstream commit subjects (F4) into a sentence that
ends in an order to the model, both clipped and stripped of control characters. Whether a model
obeys is the risk; the channel is shown. A hostile `CLAUDE.md` is already in the context by
itself, so the `floorhook` half adds little; the `idhook` half is new. *Recurrence prevention:*
one function in each hook through which every disk-derived field passes (allowed characters, a
length cap, no newlines), the text presented as a quoted value, and a test with a hostile
field. *Counsel:* fix as a risk of the named security kind; cheap.

**`LW11` — minor · risk · `1de3ef1f`.** "Give every wait a timeout" names no form, where the
other two rules do. `timeout` and `gtimeout` do not exist on this machine (`timeout 2 sleep 1`
→ "command not found", rc 127); the skeleton itself says so two lines lower, in a later pass's
line about CI. A count-bounded loop and `perl -e 'alarm …'` both work (T5b, T5c). The skeleton's
"Leave no background process running when you finish" has no sentence in the paragraph its row
cites, though the skeleton says it "holds no rule of its own" (a later commit's neighbouring
paragraph comes close). And no test pins the three rules (MD1, MD2).

**`LW12` — minor · risk · security · `20fd0f09`.** "The argv is never printed whole: a command
line can hold a secret" holds for leg 1 only in part and not for the other legs. Legs 2 to 4
print the first 70 characters of the command unmasked: a `NAME=value` prefix on a background
command is printed with its value (P8). `argvShown` masks a word with `=`, `:` or `@`, and
prints a positional password or token in words 2 and 3 (P8b). These lines go into the
identifiers block, which records paste. The pre-commit scans are the backstop. *Recurrence
prevention:* one masking function for every command word any leg prints.

**`LW13` — minor · reproduced · `2f9b9fb2`.** "It costs about a second a session." As wired, on
one real child: 4.88 s and 4.67 s at load ~165. On fixtures at higher load: 13.7 s and "no
result" (the 10 s limit); eight starts at once, 8 of 8 "no result". Under the load this estate
runs at during a drain, the hook is slow and often says the floor was NOT checked, to the model
in every child session.

**`LW14` — minor · reproduced · `1de3ef1f`.** The recorded census ("140 … launches … every one
ended or stopped … 21 of them only in the parent's … none in neither") does not re-derive on
the store as it stands. Launches dated up to the commit: 2,754; parent-only 726; **in neither
35**. The design conclusion it supports (read both logs) holds more strongly than stated; the
"none" does not, and it is what makes `LW8` look impossible. I could not recover which 140 were
counted.

**`LW15` — minor · reproduced · `20fd0f09`.** The harness shell is zsh, and zsh's `&!` and `&|`
(background and disown) are not read as `&`: `sleep 999 &!` → no launch seen (P4); live, it
backgrounds and leaves `jobs` empty. `docker run -d` and `claude --bg` are likewise unread; the
script, `Popen` and `ssh` forms are stated limits.

**`LW16` — minor · machine-local.** The README wires `idhook` as bare `python3`; the live wiring
uses a named interpreter with `-I`. `floorhook` is wired, and documented, as bare `python3`
without `-I`, so it resolves its interpreter by `PATH` at every session start while its sibling
does not. With no registry record `idhook` waits its 2 s retry before saying "not yet assigned"
(3.3 s measured under load). 30 of 606 stored sessions did not start their first reply with
the line.

**Notes (not findings of this pass):**

- **N1.** The first re-run line cannot exit 0 on this machine today. `ccclose.test.js:3447`
  (`490/080`, commit `71414d39`, a later change to the live-sessions listing) registers a peer
  "50 minutes ago" from the file's load time and expects an age in minutes; reached more than
  ten minutes after load it prints `1h…` and fails. It failed in both full runs (1,950 s and
  832 s) and passed alone. It needs an owner; I found no pass in the brief's table for it.
- **N2.** A foreground command with a 3 s limit was killed (exit 143), not moved, on 2.1.332 in
  a subagent. The store shows moving does happen (`LW2`); the trigger is the harness's.
- **N3.** A plain `user` text record that opens with a notification block is taken as an end
  (P12b). It needs the task id; pre-existing rule; noted.
- **N4.** A stop made by a different subagent is not taken (P10c): fail-closed.
- **N5.** `KillShell` is untested anywhere (mutations MU5, MU6, MU9 survive).
- **N6.** `floorhook` runs `git fetch origin` in the atelier checkout at every child session
  start, and check 14 at every close in a child: stated, and by design.

### Per-commit ledger

| Commit | Read body-free | Findings |
|---|---|---|
| `74a0ceaf` check 14 | yes | none |
| `2f9b9fb2` `floorhook` | yes | `LW10`, `LW13`, `LW16` |
| `9515ac7f` `idhook` | yes | `LW10`, `LW16` |
| `4a63f3cd` `idhook` | yes | `LW10` (the "standing order … is exactly" wording) |
| `dc07f9d6` `idhook` | yes | none |
| `20fd0f09` check 15 | yes | `LW2`, `LW3`, `LW7a`, `LW8`, `LW12`, `LW15` |
| `e4d572d1` listings | yes | `LW1`, `LW5`, `LW6` |
| `8556061a` listings fix | yes | none |
| `54f91ad3` `210/510` | yes | none |
| `05802db4` `210/540`, `550` | yes | `LW7b`, `LW7c` |
| `1de3ef1f` subagent shells, wait rules | yes | `LW4`, `LW8` (subagent half), `LW9`, `LW11`, `LW14` |

No finding sits only in a later commit. The later commits I judged at HEAD as the brief asks
(`9e42ddcb` on leg 1, `8ba72964` beside the wait rule) change none of the states found.

### Re-run ledger

| Line | Result | When (UTC) and load |
|---|---|---|
| `nice -n 10 node --test instruments/ccclose.test.js` (run 1, `--test-concurrency=1`) | `tests 230`, `pass 229`, `fail 1`, exit 1, 1,950 s | 22:43–23:15, load 204 → 810 → 68 |
| the same (run 2) | `tests 230`, `pass 229`, `fail 1`, exit 1, 832 s | 23:16–23:30, load 33 → 21 |
| the one failing test alone | `pass 1`, rc 0 | 23:16, load 38 |
| `mandoc -T lint -W style instruments/man/ccclose.1` | no output, rc 0 | 23:16 |
| `cd tools && nice -n 10 python3 -m unittest test_idhook` | `Ran 3 tests`, `OK` | 23:40, load 92 |
| `cd tools && nice -n 10 python3 -m unittest test_floorhook` | `Ran 20 tests in 165.5s`, `OK` | 23:40–23:43, load 92 → 239 |

The suite ran through the harness's background mechanism because a foreground command is capped
at ten minutes; nothing else heavy ran beside it. The failure in both runs is note N1, a later
commit's test; every test the delta added passed twice. The brief's 174-test figure is now 230.

**Measurements.** Process environment: inherited, yes; a detached child keeps it after
reparenting, yes (`ppid=1`, id still shown); platform binaries hide it, yes, and more of them
than the note lists; MCP servers, not measurable here. Session-starting tool names: 0 of 600,
reproduces. Subagent launches: `LW14`.

**The doctrine's forms.** `pgrep -f "[z]…"` loop: ends (0 iterations, no target). `kill -0 <pid>`
loop: ends when the pid ends (5 iterations for a 4 s sleep; rc 1 after). `wait <pid>`: rc 0 in
the shell that started it; rc 127 at once elsewhere. Timeout: `timeout` absent; a counted loop
ends and says so; `perl -e 'alarm 2; exec @ARGV' sleep 10` ends with rc 142.

### Live-behaviour ledger

| Proof | Result |
|---|---|
| `ccclose --json` on this session | rc 1; check 15 `fail`, counts `processes 2, background 1, launches 0, harness 0, scheduled 0, ended 1, excluded 2`; listings: 1 prompt (1 close-shaped), 0 questions, 0 call-outs, 0 other repos, 2 live sessions |
| A subagent's `run_in_background` shell (mine) | listed ❌ while alive; ✅ "stopped (TaskStop)" after |
| A subagent's detached `nohup sleep` and Monitor (mine) | never listed (`LW4`) |
| Stored sessions with a subagent shell left un-ended | 29 exist; two run: ❌, 2 background commands each, 0 live processes (`LW8`) |
| `idhook`, scratch config dir | H1–H5, H7 in the log; as wired on this session's id: 1.03 s, a name found |
| `floorhook`, scratch child | F1–F7 in the log; as wired on one real child (of 25 pinned siblings, not named): 4.88 s, 4.67 s, a loud verdict |
| `/security-review` | NOT RUN (grounds above) |
| MCP leg of the measurement | NOT DONE (grounds above) |
| A real `SessionStart` under the hooks | NOT RUN (grounds above); counted in 671 stored transcripts instead |

All probe processes were mine and are stopped; no other session's shell or transcript was
touched; other sessions' logs were read only by `ccclose` and by scripts that print counts.

### Follow-up checklist (for whoever the principal has decide and apply)

- [ ] `LW1`: decide whether to treat as a private security report; harden or narrow the
      other-repo git reads; add the hostile-configuration fixture.
- [ ] `LW2`: key leg 2 on the result's background task id; fixture for a moved command.
- [ ] `LW3`: read launch forms of a backgrounded call.
- [ ] `LW4`: read more than the background leg from agent logs, or say on the line what was not
      read; add the limit to § 11 and "Known limits".
- [ ] `LW5`, `LW6`: other repos fail only on the session's own work; read subagents' directories.
- [ ] `LW7`: tighten `wait`, the pgrep pattern and the exit-line pattern; fixtures for each.
- [ ] `LW8`: a clearing path for a shell with no notice and for a `RemoteTrigger run`; add
      `get_run_log` to the read-only actions.
- [ ] `LW9`, `LW11`: reword the wait rules (PID and exit line first; name a timeout form that
      exists on macOS; give the last sentence a home; pin the rules).
- [ ] `LW10`, `LW12`: one sanitising function per hook; one masking function for printed
      command words.
- [ ] `LW13`, `LW14`, `LW15`, `LW16`: correct the cost claim, the census line, the zsh forms and
      the README wiring.
- [ ] N1: find an owner for the `490/080` test's clock assumption.

### Attached — the orchestrator's spawn prompt, verbatim, paths replaced by placeholders

```text
You are the cold reviewer for one review pass in the atelier repo.

WHO YOU ARE
- Item: `atelier:160/1710`. Worktree: `<WORKTREE>` (a fresh worktree of atelier's mainline). Use absolute paths and `git -C "<WORKTREE>"` everywhere; never `cd`. Double-quote every path you put in a shell command.
- Brief: `<WORKTREE>/docs/reviews/2026-11-29-1951-ccclose-launched-work-and-close-listings-cold.md`. Read the brief in full first and follow it, with `docs/method/REVIEW.md` (in the worktree) for the verdict shape.

START-UP READING
- Skip the repo's session-log step (`docs/sessions/`), whatever the repo's CLAUDE.md read order says: the log is on the barred list (REVIEW.md rule 2), and this prompt and the brief both say so. Do not run `ccopen`. Do not run the open hand-up PR step either (the brief's house rules: no write mid-pass, and a child's account). If you meet barred material anyway, disclose what.

PROVENANCE (put this in the verdict's provenance)
- Review tier: Fable, checked at selection by your orchestrator (it passed `model: "fable"` to the spawn).
- You were spawned by the per-pass orchestrator, headless Opus 5.5 session d9f1ef83, which was started for this pass by drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb. The orchestrator holds the context partition, commits the records, forms no finding and writes no severity. Drain session 6c31d9bd wrote no brief, started no brief-writer and built none of the work under review.
- Barred-set choice: the orchestrator checked the brief's barred list (`12a41aa2`, `78ca9153`, `a2097e54`, `057cdb77`, `c7a1e36e`, their workers and everything they started or instructed; `8a554ca5` and its workers; `af8ed913`; `6346300e`) against itself and the drain session; neither is on it, and you were not started or instructed by any of them.
- The principal approved this pass as part of his weekly review drain: Mon 2026-12-28 ~00:10 NZDT (2026-12-27 ~11:10 UTC), typing the review run command with no further words, his standing form for ordering the weekly drain; then ~10:55 NZDT, "Keep pushing". That is the approval of the review tier the brief's Status line says it waits on; update the Status line accordingly.
- The orchestrator claimed the board item before spawning you (commit `c80bdbde` on main).
- Quote this spawn prompt, the act-2 release message and any resume message in the verdict's provenance (REVIEW.md rule 4), verbatim or as an attached section, so a reader can check the orchestrator formed no finding. This repo is PUBLIC: replace each absolute path in those quotes with a named placeholder (`<WORKTREE>` for the worktree, `<REVIEW_LOG>` for the review log, `<HELD_COPY>` for the held sibling's path, `<SCRATCH>` for a scratchpad), and say in the verdict that you did.

THE MODEL YOU RUN AS
- State in the verdict's provenance the model you find yourself running as (its exact id as you see it). If it is not Fable, stop at once, review nothing, and say so to the orchestrator in your reply.

THE PARTITION
- The brief's held sibling was removed from the tree on purpose. Never look for it in git history, other checkouts, scratchpads or temp directories. The orchestrator releases it to you after your act 1 is committed.

THE REVIEW LOG
- A review earns trust only if its method can be checked, so keep a running log at `<REVIEW_LOG>` (one path per pass, outside the repo, so it survives a reboot). It does not exist yet; create it. Record each check and its result, with the exact command or file and line; each candidate finding with its evidence and the criterion that decides it; each point checked and not raised. Enough for a third party to re-run the method and reach the same verdict. No secrets or live captures in it. Keep the wording to checks and evidence.
- Private while running, open once done: until act 2 is saved, no other session reads, edits or comments on the log or steers the review, except on the principal's order or to stop harm. At the fold the orchestrator appends it verbatim to the review under "Review log (reviewer, verbatim; private while the pass ran, opened at the fold)" and deletes the file. Since it will be published in a public repo, keep it free of home paths, private repo names, personal data and estate facts (use the same placeholders). If you are ever revived, read your own log first.

WHAT YOU MAY WRITE
- The review log, and otherwise only the brief file: act 1 appended below a `---` divider, an updated Status line, the file's own column width (about 100), absolute dates from `date -u`. No other file in the repo. Scratch work goes in your own scratchpad, outside the worktree; leave no captures there when you finish.

LIVE SYSTEMS
- Read-only reads as the review needs them. A verb of unsure effect counts as a write. No live write of any kind: a check that needs one is NOT RUN, with the reason. Allowlist fields before printing, because provider and process reads can carry credentials (the process table carries environments: print pids and counts only), and leave no captures in scratch. The brief's own house rules on live systems and transcripts bind too (other sessions' transcripts and subagent logs only through the tools or a count-and-type script).

LOAD
- Several passes run at once on this machine and the load average is very high right now. Run any test suite under `nice -n 10`, one suite at a time, single process (no parallel runners), foreground with a long timeout, and prefer the targeted tests a finding needs over the whole suite where the brief allows; the brief's re-run lines are still owed in full. Check `uptime` first and record the load beside each result. A run stopped by load is load, not a result: say so and re-run.

THE WHOLE REVIEW
- Every part the brief and REVIEW.md ask for is done in full, in both acts: each file read whole where the brief says to read it, each re-run line run, each lens, V1–V7, the per-commit ledger, the measurements, the doctrine's wait forms, the live proof, the five plain lines under the overall verdict. No part is skipped, sampled or cut short to finish sooner. A part that truly cannot be done is named NOT DONE, with the reason, beside the verdict, never left for a reader to infer.

WHAT YOU MUST NOT DO
- Commit or push (the orchestrator commits); open GUI apps; print a secret; write to a live system; stop any process or shell you did not start.

PUBLIC REPO
- Refer to orchestrators by session id only. Never write a private repo's name or path, a child repo's name or path, an estate fact, personal data, or a home path. Child repos are reported by count only.

HOW TO FINISH
- Act 1: append your verdict to the brief as the brief's § Process asks, then reply to the orchestrator with the verdict line, the tally (MAJOR count first), the brief's path, and the words "ACT 1 SAVED". Then stop and wait: the orchestrator commits act 1 and sends you the held sibling's path in a release message.
- Act 2 (only after the release): read the held copy and the barred records as the brief says, append `### Reconcile` beneath your verdict without revising act-1 text, and reply ending "ACT 2 SAVED".
```
