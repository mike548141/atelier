# Cold review — `ccclose` check 15 and its four close listings, check 14, the two session-open hooks `idhook` and `floorhook`, and a subagent's background shells with the rule that a worker's wait must be able to end (`160/1710`, with `160/1560` and `160/1910` folded in)

**Status:** ACTS 1 AND 2 WRITTEN, 2026-12-28 UTC — the cold pass ran in the principal's weekly
review drain, on his approval of the review tier (the drain ordered 2026-12-27 at about 11:10 UTC,
"Keep pushing" at about 21:55 UTC, as the orchestrator reports it). Verdict and reconcile below
the divider: **Not ready to use** (FAIL in this brief's older words). Act 1: 2 MAJOR · 8 MODERATE
· 6 minor. After the reconcile: 3 MAJOR · 8 MODERATE · 7 minor (one part of `LW7` is an earlier
pass's standing MAJOR, `DG1`; `LW17` was formed at reconcile). Every finding is owed to the
principal. The held sibling and the review log are folded below the reconcile (orchestrator,
2026-12-28). Was QUEUED 2026-12-12; widened
2026-12-12 to cover `160/1910`'s delta (the HELD state of 2026-11-30 was lifted by that widening).
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain; widened 2026-12-12 UTC by headless brief-writer af8ed913 (Opus 5.5), started by a fleet
health sweep. Fable-gated: it ran in the principal's own drain.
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

### Reconcile

Act 2, written 2026-12-28 UTC. Nothing above this heading was changed. Where act 2 corrects
something act 1 said, the correction is here and act 1's words stand as first written.

**Overall, restated: Not ready to use — 3 MAJOR · 8 MODERATE · 7 minor**, and notes. The third
MAJOR is not a new defect: it is `LW7`'s part (b), which an earlier pass had already found and
rated MAJOR (`DG1`, below). One finding was formed at reconcile (`LW17`, minor). The five plain
lines stand, with one narrowing to line 5 (under `LW9`).

**Act-2 provenance.** The orchestrator's release message, verbatim, the held file's path
replaced by its placeholder:

```text
Act 2 released: your act 1 is committed unrevised and landed on main as c014241c (after the claim, c80bdbde). Act 2 may now read this one held file: <HELD_COPY> — and the barred records the brief's § Deferred reading lists (the barred items, the intent records, prior verdicts, the session log, the delta commits' message bodies), as the brief's § Process act 2 says. Do not copy or move the held file; read it only. Append `### Reconcile` beneath your verdict in the brief without revising act-1 text, and keep your review log current. This release message goes into your provenance verbatim, with each absolute path replaced by a named placeholder (`<HELD_COPY>` for the held file). As in act 1: LW1's exact trigger and probe stay out of the brief and the log, since both will be published; the probe file may be removed from your scratchpad once act 2 is done, and leave no captures there. The orchestrator forms no finding and offers no reading of any. End your reply with "ACT 2 SAVED".
```

It is process only. Before opening anything I checked that `c014241c` exists in the tree and
that the brief in my worktree does not differ from it. The held sibling was opened at
2026-12-28 00:03 UTC and read whole (36 questions, 13 facts); I did not copy or move it.

**What act 2 read.** The three queue pointers and the nine intent records the brief bars, whole.
The eleven commit bodies, whole. The withdrawn `160/1910` brief's header (it never ran). Prior
verdicts: **searched, not read whole.** I swept `docs/reviews/` and the board with
`coldsweep --include-barred` (disclosed, as rule 2 asks) for each finding's subject, and read
the findings that overlapped: `GW5` in the 2026-10-04 pass on the git-enumerated walk, and
`DG1`, `DG15`, `DG19`, `DG20` in the 2026-12-20 verdict on `160/1980`, with that item's board
line. The eight other `ccclose` review files I read by status line and finding heads: three
never ran, and the five that did are on other parts of the tool, except one note (`FA9`, a
`failed` notice read as an end by check 15: a question already put to the principal). The five
session files of the authoring sessions I screened by keyword. **NOT DONE, disclosed:** an
earlier word on one of these findings, phrased in terms my sweeps do not match, would have been
missed; and
two of the sibling's questions were not probed (11, the reverse pid-reuse case; 20, a child
state on which check 14 and `floorhook` disagree).

#### Finding by finding

- **`LW1`.** No sibling question reaches it: questions 13 and 14 ask whose work a touched repo is
  judged on, none asks what running git there does. **Earlier word exists.** The same class was
  found once before in this repo, in another tool: the 2026-10-04 cold pass on the
  git-enumerated walk (`tools/filewalk.py`), its finding `GW5`, rated *minor* there, fixed in
  that tool with a test, and written up openly in that verdict and the changelog. Three things
  follow. First, the class is already public in this repo's own records, so the withholding I
  kept in act 1, and keep here as directed, protects little; that is for the principal to weigh.
  Second, the earlier fix was applied to one caller of git and never carried to `ccclose`'s own
  git wrapper (V3). Third, severity: the earlier reviewer called it minor for a scanner pointed
  at a tree its user chose. I keep MAJOR here because `ccclose` chooses the directories itself
  from the transcript, enters them unasked at every close, and is the tool every session is told
  to run. A decider who weighs it as the earlier pass did would count one MAJOR fewer; the
  overall verdict would not change.
- **`LW2`.** New. No sibling question, no author's account and no prior verdict has it. The
  moved-command behaviour is on record in `320/680`, `320/1040` and several reviewers' run
  notes, never set against check 15. The intent record `210/460` itself defines leg 2 as "every
  Bash call with `run_in_background`".
- **`LW3`, `LW6`.** New; no sibling question.
- **`LW4`.** The authors stated the gap, and their own intent record (`210/690`) names this
  finding's failure as the worst one: the check "reads nothing, and a session declares 'ready to
  close' over a loop that runs for hours", missed because "a clean line reads the same as a
  blind spot". So the silence was known and left. Sibling 24 (nested agents): none in the store.
  Sibling 25 (the cheap filter): sound; the notification shapes it must catch all carry the tag.
- **`LW5`.** This is the authors' own question 2 and the sibling's 13 and 14, answered by probe:
  the window does not prevent it, and a repo only read is judged on its worktrees, branches,
  pushes, claims and tree.
- **`LW7`.** The authors asked it themselves (question 4: "a pattern that misses the live
  process, a stale result file"). Part (b) **is `DG1`**, found independently on 2026-12-20 by the
  pass on `160/1980`, standing MAJOR on that item, undecided, with "where the fix is owned" left
  open because the code belongs to this pass's delta. I was barred from that verdict in act 1
  and reached the same defect by a different probe: two independent passes agree. Its reviewer's
  argument is stronger than mine: for the commonest launch shape, `nohup ./script > log 2>&1 &`,
  every pattern the rule accepts is a false one, and the ❌ line's own remedy invites pasting
  it. I rated the group MODERATE; for (b) alone I now agree with MAJOR. Parts (a) and (c) are two
  of the three "older rules met in passing" in that verdict's `DG20`; both are this delta's
  (`20fd0f09`, `05802db4`). So the ownership question has an answer: all three parts sit in this
  pass's delta. Sibling 7 asks whether form (b) is dead because an unbracketed `pgrep -f` always
  matches its own wrapper. It is not dead: it does not match its wrapper on this machine (T1),
  and `210/550` itself records a session whose `pgrep -fl` "matched nothing". Sibling 12 (stale
  files): a stated limit, shown in P6b.
- **`LW8`.** Sibling 23 and 27. New evidence from a third count-only census: a parent session's
  `TaskStop` naming a shell one of its subagents launched was tried 5 times in the store and
  **succeeded 0 times**; agents stopping their own shells succeeded 125 times of 130. So the ❌
  line's remedy, "stop it with TaskStop, or by its pid", is not available to the session that
  reads it: the stop fails from the parent, and no pid is printed or recorded for a background
  shell. `210/550` describes this very cost for the launch leg ("a session that did nothing
  wrong still cannot reach *ready*"); it was fixed there and remains in leg 2. Sibling 21: the
  store holds only the four terminal statuses (28,494 parent notices, 5,838 agent notices), so
  the parent-overwrites-agent merge cannot flip a result today. Sibling 22: no task id is
  launched in two logs of one session, and none is given to two launches in one log.
- **`LW9`.** Sibling 7, 30 and 34 ask this from the doctrine's side. The authors' account in
  `210/690` says the 16 loops were started "about every 2 minutes" on one pattern. That is the
  shape of T7, several loops on one pattern finding each other, not a loop finding itself. So
  the bracket was the right cure for what happened, for a reason other than the one written.
  Sibling 30's second half narrows my plain line 5: a worker is given a task id, not a pid, for
  a command the harness backgrounds, so "wait on the PID" is followable only for a process the
  worker's own shell started. The exit-line poll is the one form always open to it.
- **`LW10`.** The authors' question 3 and sibling 17. **A correction to act 1's lens 1.** I wrote
  that `systemMessage` is the right channel and the model-facing line a second one. The intent
  record `210/490` records that in the VS Code panel "the panel showed no separate
  `systemMessage` line … the model's line is the one that shows", and all 12 live sessions here
  are VS Code. So the model-facing channel is the necessary one, not a spare. The finding
  stands; its remedy is to sanitise the value, not to drop the channel. Sibling 18 (a collision
  with parsed headless output): `4a63f3cd`'s body shows the override is deliberate; `ccfleet`
  reads its `RESULT`, `REPO` and `ITEM` lines by prefix and position at the end, so a first line
  does not break it. No collision found.
- **`LW11`.** Sibling 29, 31, 32, 35. Sibling 32 asks whether a run really copies the skeleton.
  No skill names it (only the doctrine and a test do). Counted from the store: of 202 worker
  prompts since 2026-11-28 that carry the `WORKER DONE:` marker, 134 carry the wait bullet and
  **68 do not**. "Picked up the next time a run copies the skeleton" held for two in three.
- **`LW12`.** Sibling 15 and 33. The same lines are `DG15` in the `160/1980` verdict, minor
  there too, with the same prevention.
- **`LW13`.** The authors measured 1.4–1.6 s (the pointer and the commit body), so "about a
  second" was already under their own figure. Sibling 19.
- **`LW14`.** Sibling 26 asks whether the census is reproducible and survivor-biased. It did not
  reproduce; I cannot say why from the record.
- **`LW15`.** `DG20` has a neighbour (`cmd &word`, no space, is no launch): same family.
- **`LW16`.** The sibling's fact F1 matches what I read.
- **Notes.** N1 is the fourth instance of one class: `8556061a`'s own body, `dae742ac`, and
  `DG19` (two tests that failed past ten minutes) each fixed or named a test whose clock is
  fixed at load. A class that keeps coming back is `PROPAGATION.md`'s case for a mechanical
  check, not a fourth patch. N5 is moot: `KillShell` was called 0 times anywhere in the store.

#### Formed at reconcile

**`LW17` — minor · reproduced · formed at reconcile from sibling questions 8, 9 and 10 ·
`54f91ad3` (a), `20fd0f09`/`e4d572d1` (b).** Two of leg 1's exclusions hide real work.
(a) *The same call.* Live, as a subagent: `nohup node -e … > /dev/null 2>&1 &` then
`instruments/ccclose --json` in one Bash call. The node process was alive, carried the session
id, and was visible to `ps -E`; check 15 read `processes: 0` and listed nothing for it. It sits
under `ccclose`'s parent shell, so it is "its own command". In a parent session leg 3 may list
the `&` from the transcript (not probed); in a subagent nothing does (`LW4`); a launch inside a
script that then runs `ccclose` is read by neither.
(b) *The ten-second slack.* On a fixture, a job under a tool-call shell that started 6 s after
the first prompt was excluded, with everything under it, an hour later; the same job under a
shell started at 30 s was listed. 1,791 of 2,181 stored sessions make their first Bash call
within ten seconds of their first prompt. That first shell is usually short-lived, so the
exposure is small; with `LW2` it means a first command the harness moves is seen by no leg.
`9e42ddcb` (the later widening the sibling asks about) leaves an ordinary session's cutoff where
it was.

**Notes formed at reconcile:**

- **N7** (sibling 2 and 16, fixtures only, record shapes assumed): a prompt that is an image with
  no text is not listed; a compaction-summary record is listed as a prompt. Typed text, text
  beside an image, a slash command's arguments and a mid-turn queued prompt are all listed.
- **N8.** `210/460`'s closing note names a "known false positive: a parallel tool call of the
  same session can show as a live process". It is in the intent record only, not in the design
  note's § 11 or the manual.
- **N9** (sibling 35, 36, fact F13). Two pointers were open on check 15 at once, and what the
  sibling feared happened: `DG1` and `DG20` were found by a pass that could not own them, and
  have waited since 2026-12-20 for a decision on where the fix lives. That is the principal's to
  settle with these findings.
- **Sibling 28** (does any consumer read `counts.background` as the parent's alone): a sweep
  found no reader of it outside `ccclose`'s own files. Not raised.

#### Was the sibling a floor or a fence?

Of this pass's findings, six lie outside all 36 questions (`LW1`, `LW2`, `LW3`, `LW6`, the
leg-2 half of `LW8`, part (a) of `LW7`). Three questions pointed where act 1 had not looked
(8, 9, 10: `LW17`). The rest were answered by act 1's probes before I read them.

#### Follow-up checklist, additions

- [ ] `LW1`: carry the earlier fix of the same class from the scanner walk to every git call
      `ccclose` makes in a directory it did not choose; decide whether the withholding is still
      wanted, given the class is already written up in this repo.
- [ ] `LW7b` and `DG1`: one decision, owned here; then `DG20`'s first and third items with it.
- [ ] `LW8`: say on the ❌ line what the reading session can actually do; a parent's `TaskStop`
      of a subagent's shell does not work.
- [ ] `LW10`: keep the model-facing line; sanitise the name.
- [ ] `LW17`: narrow the same-call exclusion and the first-seconds slack, or state both.
- [ ] N1 and its three predecessors: a check for tests that fix a clock at load.
- [ ] N9: one owner for check 15's open findings.

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-28)

This is the brief's held-back sibling (`2026-11-29-1951-ccclose-launched-work-and-close-listings-cold.deferred.md`),
written by the brief-writers named in the provenance above and held user-local, outside the repo
and every worktree, from the time it was saved until this fold; it was never committed before
now. The reviewer's act 1 was committed unrevised (landed as `c014241c`) before the orchestrator,
headless session d9f1ef83 for drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb, released it
for act 2; the reconcile above answers it. Its text follows verbatim. The orchestrator forms no
finding and has added nothing to it.

# Held sibling — `2026-11-29-1951-ccclose-launched-work-and-close-listings-cold` (`160/1710`, `160/1560` and `160/1910` folded in)

Written 2026-11-29 UTC by an Opus 5.5 subagent worker of headless brief-writer session 8a554ca5;
re-written 2026-12-12 UTC by headless brief-writer af8ed913 (Opus 5.5, started by fleet health
sweep 6346300e) for the widening that folds in `160/1910`. Questions 21–33 and facts F7–F10 come
from the withdrawn `160/1910` brief's own held sibling (written by the same 8a554ca5 worker), which
stays where it is; questions 34–36 and facts F11–F13 are the widening writer's.
Open only after act 1 is committed. A floor, never a fence: these are where the authors and the
brief-writers looked, not where the risk must be.

## The authors' own questions (moved here from the queue pointers, verbatim)

From `160/1710`:

1. "the principal's ruling quoted on `210/460`, that anything the session launched is a blocker:
   which states fail and which only warn (an unreadable process table, a schedule); the harness and
   MCP-server exclusions, which must not hide a real detached run; argv never printed whole."
2. "For `210/480`: a principal prompt that the every-ask listing drops, and another repo's failure
   counted in the verdict."
3. "For `idhook`: it injects text into every session on the principal's machine at start, so what
   it may say and whether a hostile registry file could steer it."
4. "For `210/540`/`550`: whether any of the three after-the-fact forms can clear a launch that is
   still running (a pid reused, a pattern that misses the live process, a stale result file from an
   earlier run)."

From the folded `160/1560`:

5. "the orchestrator's reading, applied by the worker, that "the safety rules are up to date" means
   the floor, not the pin: the check fails on a drifted copy or a moved floor and only warns on pin
   lag, because failing on lag would fail nearly every child close and push reflex bumps the
   doctrine forbids; "no result" is a warn, not a fail; `ccclose` now fetches `origin` in the
   atelier checkout, so it is no longer strictly read-only."
6. "For the hook: it must never block a session or read a failure to measure as current; it runs at
   every child session start on the principal's machine (measured 1.4–1.6 s), wired at user level."

The folded `160/1910`'s queue pointer seeded no questions of its own.

## The first brief-writer's attack angles: check 15, the listings, check 14 and the hooks

7. **`pgrep -f` as proof of an end.** Form (b) of `05802db4` accepts an empty `pgrep -f` of a plain
   substring of the launch command, and rejects any regex syntax, so a bracketed `[m]ake` pattern is
   not accepted. `160/1910`'s doctrine says an unbracketed `pgrep -f` inside a shell matches its own
   wrapper's command line. If the Bash tool's wrapper carries the pattern, does an unbracketed read
   ever exit 1 while a shell runs it? If it never can, form (b) is dead; if it sometimes can, which
   case, and is the doctrine or the tool wrong?
8. **The parent-shell exclusion (`210/510`).** Everything under `ccclose`'s parent shell is
   excluded from leg 1. A script that starts a detached job and then runs `ccclose` (or a
   `nohup x & ccclose` line) puts the job under that parent; leg 3 reads a `&` in the command text,
   but not one inside a script file. Does the exclusion hide a real detached run?
9. **`9e42ddcb` widened the harness exclusion after this delta** and its record declines a pass,
   while this subject's pass was open and unbriefed (one open pass per subject: a later change widens
   the open pointer). Does the widening hide a real child of a resumed harness that started in its
   first ten seconds?
10. **The ten-second slack** for "a direct child of the harness that started before the first
    prompt": a session whose first prompt starts a detached job within seconds of opening, or a
    resumed session, is the case to probe.
11. **Pid reuse.** A pid read gone, then reused by an unrelated process, reads as alive (fails
    closed, stated); the reverse, a launch's pid that died and was reused before the first read,
    with a later `ps -p` of the new process printing a line: does that block a close forever?
12. **Stale result files.** A fixed result path reused across runs reads as finished (stated). Is
    the stated limit enough, given the house's dispatch skeleton tells workers to write output to
    a file and append an exit-code line, which is exactly the shape form (c) accepts?
13. **Another repo's failure fails this close.** The other-repos block runs worktree, branch, push,
    record, claim and clean-tree checks in every repo the transcript touched, judged by the same
    window heuristic. A peer's unpushed branch or dirty tree in a shared repo, inside the window,
    can fail this session's close. Does the window attribution prevent that?
14. **Which repos are "touched".** A `cd` or `git -C` into a read-only child, a file written under
    another repo by a tool, a path in a heredoc. Is a repo the session only read ever judged on its
    worktrees, branches and clean tree (only the record check is narrowed to committed repos)?
15. **Printed content into public records.** Prompt quotes (200 chars), question answers, 🎯/⏳ lines,
    other repos' names (the block notes that a private repo is named generically, but prints the
    real name for the session to change). Is the default output safe to paste, and does any record
    guidance say it is not?
16. **Every prompt listed.** A prompt delivered while the session was mid-turn as a queued command,
    a prompt with only an image or a paste, a resumed session's earlier prompts, a `/` command:
    which are dropped by `classifyUserRecord`?
17. **`idhook` and the registry `name`.** The name from `<config>/sessions/*.json` goes unescaped
    into `additionalContext`, wrapped in a "standing order" sentence. A crafted name carrying
    instructions reaches the model at every session start. Who can write that file, and is the
    channel's framing ("whatever the first prompt asks") itself an instruction that overrides a
    reviewer's or a principal's first prompt?
18. **`idhook` in every session.** The additionalContext tells every session, cold reviewers
    included, to print a line first. Does it collide with any harness or skill that requires a
    specific first output, or with a headless run whose first output is parsed?
19. **`floorhook` timing and wiring.** It runs a fetch at every child session start under a 20 s
    hook timeout with its own 10 s `pins.py` timeout, wired under bare `python3` without `-I` (unlike
    the other hooks), so it imports from whatever `python3` resolves to and its own directory. Is the
    "about a second" figure measured, and what does a session see at 10–20 s?
20. **`floorhook` and `ccclose` check 14 agree?** Two callers of `pins.py`, one with a 10 s and one
    with a 20 s timeout, different argument lists after `ccopen`'s `extraArgs` change. Construct a
    child state where they disagree.

## The first brief-writer's attack angles: a subagent's shells and the wait rules (`160/1910`)

21. **Which note wins.** `checkLaunched` builds `notes` from the agent's log, then overwrites every
    id with the parent's entry (`for (const [id, x] of t.notes) notes.set(id, x)`), whatever its
    status or timestamp. Can a parent note with a non-terminal status (or an older one) override a
    terminal one in the agent's log and turn an ended shell into a fail, or the reverse?
22. **Task-id scope.** Notes and stops are merged across the parent and every agent by task id
    alone. Are background task ids unique across agents of one session, and across a resumed
    session? A collision could clear one agent's live shell by another's end.
23. **Stops from either log.** `stopOps` are concatenated from parent and agent. Does a `TaskStop`
    issued by the parent for a subagent's shell really stop it in the harness, and does the advice
    printed on a fail ("stop it with TaskStop, or by its pid") work from the session that runs
    `ccclose`, when no pid is recorded for a background shell?
24. **Nested agents.** Does a subagent's own subagent write its log under the same `subagents/`
    folder, a nested one, or elsewhere? If elsewhere, the check is blind one level down and prints a
    clean line.
25. **The cheap filter.** A line is parsed only if it contains `run_in_background`, `TaskStop`,
    `KillShell`, `<task-notification>`, or `tool_result` while a launch awaits. Does any real
    record shape carry a launch's result or an end without those substrings (for example a
    notification delivered as a `queued_command` attachment, which the code comment names)? Are
    `wantResult` lines missed when a result arrives before its `tool_use` is seen?
26. **The census is the proof of the merge rule.** "None in neither" is what licenses reading the two
    logs together as complete. Is the census reproducible, and was it taken over sessions whose
    agents had all finished (survivor bias toward ended shells)?
27. **Fail versus warn.** A legitimately running long job a worker left in the background, with
    the worker still alive, now fails the close. Is that the right policy against `ccclose`'s
    states table, and does the design note say how a session tells the two apart?
28. **The changelog's "no field is added".** Folding into `background` changes what the existing
    count means. Does any consumer of `--json` (records, `ccfleet`, other tools) read that count as
    the parent's alone?
29. **`timeout` is not on this machine.** The doctrine says "give every wait a timeout" with no
    form; a stock macOS has no `timeout` binary. Does a worker following the rule here reach for a
    command that does not exist, and so write a wait that errors at once or never ends?
30. **Bracketing and the harness wrapper.** The Bash tool runs a command through a wrapper shell
    whose own command line carries the command text. Does `pgrep -f '[m]ake test'` still match
    only the intended process, or can it match the wrapper of a *different* shell whose text holds
    `make test` (another session's, on a shared machine)? Is `kill -0 <pid>` usable when the worker
    does not know the pid of a harness-started background command?
31. **A fourth rule in the skeleton.** The dispatch skeleton adds "Leave no background process
    running when you finish", which the canonical paragraph in `CONCURRENCY.md` does not state.
    V4: is the skeleton now a source, not a copy?
32. **Mirror sites.** Do the work-run skill, the orchestrator prompts or any child template stamp
    the dispatch bounds, and were they swept (V3)? The changelog says the line is "picked up the
    next time a run copies the skeleton": is copying the skeleton actually what a run does?
33. **Privacy of printed commands.** Subagent command text, clipped to `CMD_SHOWN`, is printed into
    `--identifiers` output that sessions paste into public records. Is any masking applied to a
    secret on a command line or a home path, as the parent leg does or does not?

## The widening writer's attack angles (2026-12-12)

34. **The subagent leg meets the after-the-fact forms.** `1de3ef1f` reads a subagent's background
    launches; `05802db4` lets a result file, an empty `pgrep -f` or a pid read gone clear a launch.
    Can a subagent's still-running shell be cleared by one of those forms written in the parent's
    log (or the reverse), and does form (b)'s plain-substring `pgrep -f` contradict the wait rule
    that an unbracketed `pgrep -f` matches its own wrapper (question 7 from the doctrine's side)?
35. **`8ba72964` beside the wait rules.** It adds, in the same § *Orchestrated queue runs* and the
    same skeleton, that a worker never ends its turn waiting on work it started, and its record
    declines a pass. Does it duplicate, contradict or become a second home for the skeleton's
    "Leave no background process running" (V4, V5), and under one open pass per subject should it
    have widened this pointer?
36. **Two open pointers on check 15.** `160/1980` (briefed 2026-12-06) owns per-unit launch proofs,
    wakeup stops and the subshell walk, and its records call it "the open pass on check 15". At
    HEAD, can a defect in this delta's leg design be masked, moved or fixed in passing by a
    `160/1980` commit, so that attributing it to one pass or the other changes whether it is seen?

## Facts the brief-writers read off the machine

- F1. Live wiring (2026-11-29, re-read 2026-12-12, unchanged): `idhook` runs under
  `/usr/bin/python3` (3.9.6) with `-I`, timeout 10; `floorhook` under bare `python3` (3.14.6 on
  2026-12-12) without `-I`, timeout 20; both on `startup|resume`.
- F2. `test_floorhook` failed once (1 failure in 20 tests, 297 s) on 2026-11-29 when run while the
  `ccclose` suite was also running, under load averages near 200; run alone it passed (20 tests,
  OK, 62.6 s, load near 250). The failing test's name was not captured. 2026-12-12, run alone:
  20 tests, OK, 28.8 s, load near 12.
- F3. 2026-11-29: `git log --oneline 05802db4..HEAD -- instruments/ccclose` printed five later
  commits; `9e42ddcb`'s intent record declines a pass ("review: not warranted"). 2026-12-12 it
  prints eight (adding `3b41d60a`, `36d5a588`, `cff1ec94`).
- F4. The `ccclose` suite held 165 top-level `test(` calls at `78bf586e` and the tool was 3,543
  lines; at `4c49e912` they are 174 and 3,719.
- F5. `8556061a` is not named on the queue pointer but sits between `e4d572d1` and `54f91ad3` on the
  same paths.
- F6. The pointer does not say which session wrote `05802db4` (2026-11-24); the intent records'
  done lines name queue run `c7a1e36e` and its Sonnet worker, and `210/490` names `057cdb77` for
  the trim. Neither is on the pointer's author line.
- F7. `command -v timeout gtimeout` printed nothing on 2026-11-29, and again on 2026-12-12 (exit 1).
- F8. On `160/1910`'s paths, `6051b8a8..7b46a16a` holds one commit, `1de3ef1f` (2026-11-29 and
  2026-12-12).
- F9. 2026-11-29: the wait rules appeared, outside the board, the session log and the delta's files,
  nowhere in `skills/`, `templates/` or `docs/build/` by a grep for `pgrep -f`, "must be able to
  end" and the exit-code line. 2026-12-12: no hit in `skills/` or `docs/build/` for `pgrep -f` or
  "must be able to end"; no top-level `templates/` exists.
- F10. The local transcript store held 472 project folders on 2026-11-29 and 605 on 2026-12-12.
- F11. Claude Code 2.1.332, node v24.18.0, on 2026-12-12 (the delta's measurement names 2.1.330).
- F12. The `ccclose` suite at `4c49e912`, 2026-12-12: 174 tests, 174 pass, exit 0, 627 s, load rising from about 7 to about 22.
- F13. Later commits on the delta's paths split as the brief's table says; `210/760` and `210/800`
  each say their cold pass "widens `160/1980`, the open pass on check 15", while `160/1710` was
  open, held, on the same check.

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

The Fable reviewer's running log for this pass, kept outside the repo while the pass ran and
read by no other session until act 2 was saved. Appended verbatim by the orchestrator; no
form-only fix was needed. The log file is deleted after this fold.

# Review log — atelier 160/1710 cold pass (reviewer's running log)

Placeholders: `<WORKTREE>` the review worktree, `<REVIEW_LOG>` this file, `<SCRATCH>` the
reviewer's scratchpad, `<HELD_COPY>` the held sibling, `<STORE>` the local transcript store,
`<USERCFG>` the user-level config dir. All times UTC from `date -u`.

## 0. Start-up (2026-12-27 22:41 UTC)

- Model I find myself running as: `claude-fable-5-2` (harness names it "Fable 5.2"). Fable: proceed.
- Harness: `claude --version` -> `2.1.332 (Claude Code)`.
- `uptime` at start: load averages 332.30 399.95 339.59 (very high; several passes live).
- Read whole: the brief (530 lines), `docs/method/REVIEW.md` (1139 lines).
- Skipped: session-log step, `ccopen`, open hand-up PR step (brief + spawn prompt).
- HEAD pinned: `c80bdbde63fc3df5efab575d0026b6cca96ecf05` (worktree clean at start, detached HEAD).
- Delta present: `git merge-base --is-ancestor <c> HEAD` for the brief's 12 ids -> no MISSING line.
- `git log --oneline 6051b8a8..7b46a16a -- <the 7 paths>` -> one line, `1de3ef1f` (matches brief).
- Commit dates (author, +13:00): 74a0ceaf 11-17, 2f9b9fb2 11-17, 9515ac7f/4a63f3cd 11-22,
  20fd0f09 11-22 16:12, e4d572d1 11-22 16:33, 8556061a 11-22 16:47, 54f91ad3 11-22 17:32,
  dc07f9d6 11-23, 05802db4 11-24, 1de3ef1f 11-28, 7b46a16a 11-28.
- Incidental: `ls docs/reviews | grep -c deferred` printed 3 (other passes' siblings exist in the
  tree by name; none opened; this brief's own sibling is not in the tree, as the brief says).
- Verdict words: brief (written before 2026-12-13) asks PASS / PASS-WITH-FINDINGS / FAIL;
  REVIEW.md lifecycle step 3 says new verdicts from 2026-12-13 use Sound / Sound with findings /
  Not ready to use. I use the new words and give the old-word mapping beside them.

## 1. Reading the delta body-free (22:42–22:50 UTC)

- `python3 tools/coldsweep.py --root <WORKTREE> --commit <c> --path ...` for each of the eleven
  commits, output to `<SCRATCH>/diffs/<c>.diff`; every run rc=0, stderr empty. Lines: 74a0ceaf 635,
  2f9b9fb2 641, 9515ac7f 219, 4a63f3cd 41, dc07f9d6 95, 20fd0f09 1396, e4d572d1 1343, 8556061a 37,
  54f91ad3 99, 05802db4 577, 1de3ef1f 348. Board files never named with `--path`; coldsweep's
  footers confirm "message body not printed" and list the board/session files it left out
  (dc07f9d6: one `docs/sessions/` file left out as barred; not opened).
- Stats read with `git show --stat --format='%h %s'` (subject only, no body).
- Read whole: 20fd0f09, e4d572d1, 8556061a, 54f91ad3, 05802db4, 1de3ef1f, 9515ac7f, 4a63f3cd,
  dc07f9d6 diffs; 74a0ceaf code/README/design hunks whole, its test and man hunks at HEAD (below);
  2f9b9fb2: `tools/floorhook.py` whole at HEAD (no later commit touches it), README hunk whole,
  test file by outline then at HEAD.
- HEAD code read whole for the delta's functions: `instruments/ccclose` 2386–2514 (leg 1),
  2756–3278 (noteLaunch … checkLaunched), 265–295 (notifications), `instruments/ccstore.js`
  120–140, 330–380 (parseRecord, lineReader, subagentLogs).

## 2. Suite run 1 (started 22:43:10 UTC, load 216/334/320)

- `nice -n 10 node --test --test-concurrency=1 instruments/ccclose.test.js` from `<WORKTREE>`,
  through the harness's background mechanism because a foreground command is capped at 10 min and
  the brief records 627 s at load ~7–22. One heavy process at a time is kept: nothing else heavy
  runs beside it. Output to `<SCRATCH>/suite1.out`.
- 22:48 UTC: 11 tests passed so far, 0 failed (slow: load ~300).

## 3. Store shape (count-only, 22:48 UTC)

- `find <STORE> ...` counts: 778 project dirs, 2295 top-level transcripts, 928 `subagents/` dirs,
  5100 `agent-*.jsonl` directly in them, 0 agent logs at any deeper level, 0 `.jsonl` of any name
  deeper; the only non-agent entries in `subagents/` dirs are 33 `model-calls` entries.
  -> nested agents: the harness keeps no nested agent-log folders in this store, so the flat
  `store.subagentLogs` listing misses none by depth. Not raised.

## 4. The doctrine's wait forms, run on this machine (22:50–22:53 UTC; macOS 26.7.3, Darwin 25.6.0, zsh, `/usr/bin/pgrep`; load 320–510)

Every loop below carried its own iteration cap so it could not outlive the probe.

- T1 (foreground harness shell, no target process):
  `n=0; while pgrep -f "zzqx-nonexistent-pattern-71" >/dev/null && [ $n -lt 4 ]; do n=$((n+1)); sleep 1; done`
  -> `iterations=0`. `pgrep -fl <pattern>` listed nothing; `pgrep -afl <pattern>` (ancestors
  included) listed 2 `zsh`. So the unbracketed loop did NOT find itself: this pgrep leaves out its
  own ancestors unless `-a` is given.
- T1bg (the same loop in a harness `run_in_background` shell, pattern `zzqx-bgpattern-73`, cap 5)
  -> `iterations=0`; with `-a`: 2 `zsh`. Same result in the background form.
- T2 (bracketed, `pgrep -f "[z]zqx-nonexistent-pattern-72"`) -> `iterations=0`. Ends.
- T6 / T6b (pipeline forms, 30 tries each, no target): `$(pgrep -f pat | wc -l)` -> 0 of 30
  matched; `pgrep -f pat | grep -q .` -> 0 of 30 matched.
- T7 (two sibling loops `( ... ) &` on the SAME unbracketed pattern, no target, cap 6 each)
  -> both ran to the cap (`iterations=6`, `iterations=6`): each loop's pgrep found the other
  loop's shell, which is not its ancestor.
- T8 (the same two loops, bracketed `[z]zqx-sibling-pattern-77`) -> `iterations=0` both.
- T3 `sleep 4 & p=$!; while kill -0 $p 2>/dev/null && [ $n -lt 30 ]; ...` -> `iterations=5`,
  `kill -0` rc after = 1. Ends when the pid ends.
- T4a `sleep 2 & p=$!; wait $p` -> rc 0. T4b `wait 1` (a pid the shell did not start) ->
  "pid 1 is not a child of this shell", rc 127 (returns at once).
- T5a `timeout 2 sleep 1` -> "command not found: timeout", rc 127; `command -v timeout` and
  `command -v gtimeout` both print nothing. T5b a count-bounded `until [ -f marker ] || [ $n -ge 3 ]`
  loop -> "timed out after 3 tries". T5c `perl -e 'alarm 2; exec @ARGV' sleep 10` -> rc 142.
- Cross-session reach of the bracketed form (22:51–22:52 UTC, counts only):
  `pgrep -f '[n]ode --test'` matched 4 processes; `ps -Eww -o command= -p <pid> | grep -q
  CLAUDE_CODE_SESSION_ID=<mine>` was true for 2 of them, false for 2. So the bracketed pattern a
  worker would write for "its" node test run was matching two processes that carry no id of this
  session.

Candidate findings from this section:
- the paragraph's stated mechanism ("the loop's own shell command line contains its pattern, so
  the loop always finds itself") does not reproduce here (T1, T1bg, T6); what reproduces is a
  match on ANOTHER process that quotes the pattern (T7). Criterion: V1.
- the first-named fix (`pgrep -f '[m]ake test'`) still matches other sessions' processes on a
  shared machine (the 4-vs-2 count). Criterion: brief lens 4, CONCURRENCY "the machine is shared".
- "give every wait a timeout" names no form, and `timeout` is absent here (T5a). Criterion: the
  brief's "followable on the machine it is handed on".

## 5. Hooks (22:53–23:00 UTC)

- User-level `settings.json`, `hooks.SessionStart`, read by a script printing allowlisted fields
  only: 1 group, matcher `startup|resume`, 4 command hooks. `idhook.py`: absolute interpreter,
  flags `-I`, timeout 10. `floorhook.py`: bare `python3`, no flags, timeout 20. (Two more hooks in
  the group are outside this delta.) Matches the brief's reading. `tools/README.md` at HEAD shows
  `python3 <atelier>/tools/idhook.py` (bare, no `-I`) for idhook: the README wiring differs from
  the live wiring by interpreter and `-I`; floorhook's README wiring matches the live one.
- idhook against a scratch `CLAUDE_CONFIG_DIR` (`<SCRATCH>/cfg`), `/usr/bin/python3 -I tools/idhook.py`:
  - H1 normal record -> one JSON object, `systemMessage` and `additionalContext` carry
    `🆔 Messaging name: scratch-9z · Transcript id: <id>`, rc 0.
  - H2 record whose `name` holds a blank line and an instruction sentence -> `additionalContext`
    carries the newline and the sentence verbatim (checked by substring), and so does
    `systemMessage`.
  - H3 a 200,000-character name -> 400,488 bytes of output: no cap.
  - H4 two records with one `sessionId` and different names -> one of them printed (which one is
    directory order).
  - H5 no record -> "not yet assigned", `real 3.27` s (2 s retry + start-up, load ~500).
  - H6 (hostile `session_id` on stdin): my probe's JSON was malformed by the shell's `echo`, so
    it tested nothing. Not counted.
  - H7 empty stdin, no id in env -> no output, rc 0.
- Live registry, count-only script over `<USERCFG>/sessions/*.json`: 12 records, 12 distinct
  `sessionId`, 0 duplicated ids, 0 dead pids; `nameSource` x shape: derived/slug 4, hook/has-space
  7, auto/has-space 1; max name length 74; all 12 `kind: interactive`. So the `name` field is
  free text in 8 of 12 live records (set by a hook or auto-titled), not only a harness slug.
- floorhook against synthetic fixtures (`<SCRATCH>/probes/floorprobe.py`, reusing
  `tools/test_floorhook.py`'s `Fixture`; `Ran 8 tests in 119.178s OK`, load 190–500):
  - F1 child directory named with a newline and an instruction: `additionalContext` carries the
    newline and the text (the repo name is not clipped). 5.3 s.
  - F2 a hostile line in the child's floor copy: `copy_detail` quotes the child's line into the
    loud context, cut by the 200 clip (about 30 characters of the child's line survived).
  - F3 pin, no stamp: 13.7 s, "no result: pins.py did not finish within 10.0 s".
  - F3b current pin, edited floor text, no stamp markers: loud ("unstamped").
  - F4 an upstream commit subject reaches the loud context (clipped at 110).
  - F5 eight hook starts at once on one atelier fixture: 8 of 8 "no result" (10 s limit), 14.8 s.
  - F6 a hanging `pins.py`, default limit: 12.6 s, "no result".
  - F7 a stand-in `pins.py` with newlines in `ref`, `behind`, `copy`: 3 newlines reach the
    context (those fields are not clipped). Stand-in only: the real `pins.py` writes them.
- As wired, once each (23:00 UTC, load 165 -> 141): floorhook with a real child repo's path as
  `cwd` (one of 25 sibling repos carrying a pin; not named): `real 4.88` and `real 4.67` s, output
  kind "loud" both times; this ran the tool's own announced fetch in the atelier checkout. idhook
  with this session's id against the live config dir: `real 1.03` s, a name found.
  Slip, disclosed: the `time` output of the floorhook run went through a transient file under
  `/tmp` rather than `<SCRATCH>`; it held two timing lines and was removed in the same command.

Correction to §5's clock: the as-wired hook runs were at about 22:56–22:57 UTC, not 23:00 (I
wrote the time from memory; `date -u` at the next command read 22:59:29).

## 6. Live proof on this review session (22:57–23:00 UTC; harness 2.1.332)

I am a subagent of the orchestrating session, so "my session" for `ccclose` is the
orchestrator's id (`$CLAUDE_CODE_SESSION_ID`), and my own calls live in its `subagents/` log.

- Run 1, `instruments/ccclose --json` from `<WORKTREE>` (20.4 s, load ~145), rc 1. 16 checks
  (`startup` is a later pass's). Check 15: `fail`, counts `{processes: 2, background: 1,
  launches: 0, harness: 0, scheduled: 0, ended: 1, excluded: 2}`, `psRead: true`. Items by type:
  2 live processes (my own `node --test` run, which carries the session id), 1 subagent
  background command with no terminal notification (the suite's shell), 1 subagent background
  command ended by a `completed` notification (probe T1bg). Check 12: 1 agent still running (me).
  Listings: `askedAll.total` 1 (1 close-shaped), `questions.total` 0, call-outs 0, `otherRepos`
  known, 0 items, 0 unresolved, `liveSessions` known, 2. Verdict `fail`: 5 fail, 0 warn, 10 pass,
  1 n/a (the other four fails are the pass's own open state: no session record, floor, the
  running agent, scratch).
- Constructed probes, all my own harmless sleeps, disclosed:
  - D: Bash `run_in_background: true`, `sleep 300` (task id from the harness).
  - C: foreground Bash `nohup sleep 301 > /dev/null 2>&1 &`; `ps -Eww -o command= -p <pid>`
    showed NO `CLAUDE_CODE_SESSION_ID` for it (an Apple platform binary), measured.
  - B: the `Monitor` tool with command `sleep 240`, timeout 300 s.
  - A: foreground Bash `sleep 20` with a 3 s time limit -> "Exit code 143 / Command timed out
    after 3s": this harness killed it; it was NOT moved to the background. (So the doctrine's
    "past the cap, moves it to the background by itself" did not reproduce for a short explicit
    limit on 2.1.332 in a subagent; not chased further here, it is `320/680`'s claim.)
- Run 2 with D, C, B all alive (22:59:29 UTC), rc 1: counts `{processes: 2, background: 2,
  launches: 0, harness: 0, ...ended: 1}`. D is listed (❌ background command, subagent, "no
  terminal notification"). **C is not listed in any leg. B is not listed in any leg.**
- `TaskStop` on D and on B (the harness answered "Successfully stopped task", task_type
  `local_bash` for both: a Monitor is a background shell to the harness); `kill <pid>` on C, then
  `kill -0` says gone.
- Run 3 (22:59:57 UTC): counts `{processes: 2, background: 1, ..., ended: 2}`; D now reads
  ✅ "stopped (TaskStop)". No probe sleep left alive (`pgrep` count 0).
- Result: the subagent background leg works as claimed for a `run_in_background` shell (listed
  while alive, cleared by a stop in the agent's own log). A subagent's detached launch of a
  platform binary and a subagent's Monitor are invisible to every leg (candidate finding).

## 7. Synthetic probes of check 15 (`<SCRATCH>/probes/p15.js`, in-process, `cc.readTranscript` +
`cc.checkLaunched` with an empty stub process table; 23:01 UTC)

- P1 `run_in_background: true` call whose command is `nohup sh -c "while true; do sleep 5; done"
  > /dev/null 2>&1 &`, then a `completed` notification for its task -> status `pass`, the item
  reads ✅ "completed notification". P1b the same command as a foreground call -> `fail`
  (❌ detached launch, `& + nohup`). So the launch forms of a backgrounded call are never read
  (`noteLaunch` returns before `launchForms` when `run_in_background === true`, HEAD line 2788).
- P2 `sleep 5 & wait; nohup python3 server.py > s.log 2>&1 &` -> `pass`, "the command waited for
  its own jobs". P3 `... & disown; wait` -> `pass`. P3b `( ... & ); wait` -> `pass`.
  Live semantics (23:03 UTC): `sleep 1 & wait; nohup sleep 304 > /dev/null 2>&1 &` returned and
  the later launch was alive.
- P4 zsh `sleep 999 &!` and `cmd &|` -> no launch seen, `pass`. Live: `sleep 305 &!` ran in the
  background, `jobs` listed 0. P4b `docker run -d`, a Python `Popen`, `ssh host "nohup job &"`,
  `open -g -a`, `claude --bg` -> none seen (the Popen and ssh forms are stated limits).
- P5 launch `nohup python3 worker.py > out.log 2>&1 &`, later `pgrep -f 'worker.py > out.log'`
  exit 1 -> `pass`, "gone, by command line". P5b pattern `worker.py --name "big` -> `pass`.
  Live: `pgrep -f 'sleep 304 > /dev/null'` exit 1 while that sleep was alive.
- P6 result file read showing `step 1 exited with code 0` then `step 2 running` -> `pass`.
  P6b a `>>` file read at once showing an old `exit=0` -> `pass` (the stale-file limit is
  stated). P6c `grep rc= <its log>` printing `shard 1 rc=0` -> `pass`.
- P8 a background command that starts with an environment assignment (a name ending in TOKEN, a
  token-shaped value) before `./deploy.sh` -> the value is printed in
  the item line (first 70 characters of the command, unmasked). P8b `argvShown`:
  `sshpass -p <password word> ssh host` -> the password word is printed (words 2 and 3 are
  shown when they hold no `=`, `:` or `@` and are under 40 characters); `mysql -p<password>
  prod` -> printed whole; `python3 x.py <token-shaped word>` -> printed whole. (The literal test
  words are left out of this log so a secret scanner does not trip on it.)
- P9 a subagent log holding a detached nohup (foreground call), a 60-minute Monitor, a durable
  `CronCreate` and a `Workflow`, none ended -> status `pass`, zero items, zero counts.
- P10 a parent-log notification for the same task id ends a subagent's shell (by design).
  P10b in one log the last notification wins. P10c a stop made by a different subagent is not
  taken (stays ❌; fail-closed).
- P11 an agent log whose launch line is torn -> `pass`, nothing said (only a last line can be
  torn, and it is whole at the next read: not raised). P11b launch recorded, result not yet
  written -> ❌ "no result was recorded". P11c empty log -> `pass`.
- P12 a notification block inside a tool RESULT -> not taken (stays ❌). P12b a plain `user`
  text record in the agent log opening with the tag -> taken as an end (pre-existing
  `taskNotifications` rule; needs the task id; not raised beyond a note).
- P13 a subagent shell with a later `ps -p` gone-read in its log -> stays ❌: the after-the-fact
  forms of `05802db4` do not reach the background leg (parent's or subagent's).

Suite run 1 progress at 23:03:39 UTC: 55 passed, 0 failed; load 810/439/349.

## 8. Harvest and doctrine surfaces (23:05–23:12 UTC)

- Brief's `coldsweep` command, with every `--also-exclude` it lists, over the pattern
  `pgrep -f|must be able to end|Waits must be able|every wait a timeout|Leave no background
  process|floorhook|idhook|Launched work finished|Asked in this session|Asked of this
  close|other launched work|fill in by hand` -> rc 0, 145 hits over 947 files, 1205 excluded.
  Read by file-name counts first; hit lines read only outside `docs/roadmap/` and
  `docs/method/census/`. No `--include-barred`.
- Wait rules live in: `docs/method/CONCURRENCY.md` 1170–1189 (canonical), the skeleton
  `docs/method/session-open/dispatch-brief.md` 30–33 and its table row 67, `CHANGELOG.md`.
  No skill or template restates them; `docs/method/session-open/README.md` 78–83 says an
  orchestrator copies the skeleton from its own checkout.
- `CONCURRENCY.md` 1418 names the renamed list "*Asked in this session*": swept. No surviving
  "Asked of this close" outside tests/changelog history.
- Skeleton line 33 "Leave no background process running when you finish." has no sentence in
  the paragraph its table row points at (1170–1189). At HEAD the paragraph above it (1157–1168,
  a later commit, `8ba72964`) says a worker "never ends [its turn] while a command or agent it
  started is still running", which is close. The skeleton's header says it "holds no rule of its
  own".
- Skeleton lines 34–37 (a later commit, `c6275a20`, owned by `160/2060`) say "`timeout` (macOS
  has none)", two lines under "give every wait a timeout".
- Session-open prompt, § *Ending the session* (lines 136–140): "run `ccclose` and keep working
  until it says ready: fix every ❌, fix or name every ⚠️". Bears on what a ❌ on another repo
  asks a session to do.
- `RECORD.md` 139–141: the identifiers field is "**Other repos** it wrote to, with their
  commits"; `ccclose` lists every repo touched, a read included (`0 commit(s) in the window`).
- Check counts agree at HEAD: README 515, design 680/801/898, man 34/793, `--help` all say
  sixteen; man 529 "It is the fifteenth check" still true of check 15. Seven identifier fields:
  design 345/898, man 938. Not raised.
- Mutation on a scratch export (`git archive HEAD tools docs/method docs/build CLAUDE.md
  README.md` into `<SCRATCH>/mut-doc`), `python3 tools/test_templates.py DispatchBriefTest`:
  baseline `Ran 3 tests OK`; MD1 (skeleton's wait bullet cut to "Waits must be able to end.",
  the three rules and the last sentence deleted) -> `OK`; MD2 (the three rule bullets also
  deleted from the canonical paragraph) -> `OK`. Only the phrase "Waits must be able to end."
  and the table row are pinned. (Two earlier attempts of this probe failed on my own export
  command: a pathspec that does not exist. No result from them.)
- `tools/pins.py` 1013: `git -C <atelier> fetch -q origin` on every run that check 14 or
  floorhook makes; `floor_moved` is `bool | None` (663), so the "could not be read" branch is
  reachable.

## 9. Other repos: whose work fails the close, and whose touches are read (`<SCRATCH>/probes/peer.js`)

CLI-level, scratch repos with local bare origins, fake `HOME`, `CCCLOSE_PS` stub, no `gh`.
- R1: the session's transcript holds ONE command touching the other repo, a read
  (`git -C <other> log -1 --oneline`). In that repo another author ("Peer Session") made an
  unpushed commit 15 minutes ago, and a branch and a linked worktree now, all inside the
  session's window. `ccclose --session sess-read --json` -> exit 1; `verdict.otherRepoFail` 4;
  the other repo's checks: `worktrees=fail branches=fail pushed=fail session-record=fail
  claims=na tree=pass`, `commitsInWindow` 1. The four ❌ lines name the peer's worktree, branch
  and commit as "created in the window", and ask for a session file because "the session
  committed there" (it did not: the commit is the peer's).
  Code: `otherRepoReport` (HEAD 4376–4390) runs `checkWorktrees`, `checkBranches`,
  `checkPushed`, `checkSessionRecord`, `checkClaims` on the other repo with the window only
  (1260–1333, 1416–1438, 1523–1565); nothing ties an item to the session's own commands.
- R2: the session's own log holds nothing about the other repo; its SUBAGENT's log holds a
  Bash record with `cwd` in the other repo, a `cd` there and a commit command.
  -> `otherRepos.items` 0, `unresolved` 0, `verdict.otherRepos` 0; `--identifiers` prints
  "- **Other repos**: none found". `noteDirs` is called only from the parent's read
  (`readTranscript`); `readSubagentShells` reads no directory.
- Criterion: brief's acceptance test ("must not fail a close on a peer's work"; "must not state
  that nothing is owing more strongly than its evidence holds"), V1.

Suite run 1 at 23:08:02 UTC: 55 passed, 0 failed (load 187 -> 84 by 23:10).

## 10. Re-run ledger so far

- Suite run 1: `nice -n 10 node --test --test-concurrency=1 instruments/ccclose.test.js`, start
  22:43:10 UTC (load 204/328/318), end 23:15:41 UTC (load 68/119/225; peak seen 810):
  `tests 230`, `pass 229`, `fail 1`, `duration_ms 1949668`, exit 1.
  The one failure: `instruments/ccclose.test.js:3447`, "490/080 live sessions: a registered
  session waiting on its person is listed as quiet; …". Expected
  `/quiet \d+m\d*s? \(idle\), registered, process alive/`, got `quiet 1h18m (idle), …`. The
  fixture registers the peer with `updatedAt: NOW - 50 min`, where `NOW` is the file's load
  time; the test was reached about 28 minutes after load, so the age printed in hours and
  minutes. So this test fails whenever the suite takes more than about ten minutes to reach it.
  It is not this delta's test: `git log -L3447,3449:instruments/ccclose.test.js -s` names
  `71414d39` (`490/080`), a later commit on the live-sessions listing. Reported, not counted
  as this pass's finding beyond a note; the cause is the slow run under load.
- The same test alone, 23:16:30 UTC (load 38): `--test-name-pattern='490/080 live sessions'`
  -> `tests 1`, `pass 1`, rc 0 (16.8 s).
- `mandoc -T lint -W style instruments/man/ccclose.1` -> no output, rc 0 (23:16 UTC).
- Suite run 2 started 23:17 UTC at load ~38, same command, to `<SCRATCH>/suite2.out`.

## 11. The process-environment measurement, re-measured (23:17 UTC; harness 2.1.332, Darwin 25.6.0)

Nine harmless 25-second probes started with `nohup … &` from one foreground call, read 2 s later
with `ps -Eww -o command= -p <pid> | grep -c CLAUDE_CODE_SESSION_ID=<this session>`:
- shows the id (1): `node -e` (not a system path), `/usr/bin/python3 -c` and `python3 -c` (both
  run as the framework `Python`, not a system-path binary).
- hides it (0): `/bin/sleep`, `/bin/sh -c 'sleep 25'` (exec'd to sleep), `/bin/bash -c`,
  `/bin/zsh -c`, `/usr/bin/perl -e`, `/usr/bin/tail -f`.
- After the launching shell exited: the `node` and two `Python` probes showed `ppid=1` and still
  carried the id (etime 19 s). So: inherited yes; a detached child keeps it after reparenting
  yes; Apple platform binaries hide it yes, including `bash`, `zsh`, `perl` and `tail`, not only
  `sleep` and `sh`.
- MCP servers carrying the id: NOT re-measured. Of 7 carriers at that moment, 0 were the harness
  pid itself and 0 were direct children of it; this headless session showed no MCP child to
  measure. The claim stands unverified on 2.1.332 by this pass.
- Slip, disclosed: the probe's clean-up killed nothing (the pids were collected inside `$( )`
  subshells, so the list was empty), and its "left: 0" line was therefore wrong. Eight probes
  ended by their own 25 s limit; the ninth, `tail -f /dev/null`, did not. The next read of the
  carriers showed the survivors; I found the one `tail -f /dev/null` with `ppid=1`, my user and
  etime 32 s (exactly one candidate on the machine), killed it by pid at 23:17:51 UTC, and
  confirmed it gone. It ran about 35 s. Nothing else of the probe remained (checked by exact
  command and `ppid=1`).
- Suite run 2: same command, start 23:16:54 UTC (load 33/97/208), end 23:30:46 UTC (load
  21/30/96): `tests 230`, `pass 229`, `fail 1`, `duration_ms 832322`, exit 1. The same one test
  failed (`ccclose.test.js:3447`, `490/080`), this time printing `quiet 1h (idle)`: it was
  reached about 10–12 minutes after the file loaded. Slowest passing tests 11–14 s each. So on
  this machine today the brief's first re-run line does not return exit 0 even at load ~20–30,
  for a reason that is the test's own clock assumption (`updatedAt: NOW - 50 min` against a
  minutes-only pattern), in a commit (`71414d39`) outside this delta. Every test the delta's
  eleven commits added passed in both runs.
- Census (`<SCRATCH>/probes/census.js`) started 23:31 UTC at load ~21, one process, niced.

## 12. Security catalogue and a code-altitude probe (23:31–23:34 UTC)

- Catalogue consulted, not recalled: OWASP ASVS 4.0.3 V5 (5.1.3, 5.1.4, 5.2.2, 5.3.8), V8
  (8.3.4, 8.3.5), V12 (12.1.1, 12.3.5, 12.3.6), fetched from the OWASP/ASVS repository's
  v4.0.3 pages; OWASP LLM01:2025 (indirect prompt injection; strategies 3 "input filtering" and
  6 "segregate and identify external content"), fetched from genai.owasp.org.
- Mapping:
  - 5.3.8 OS command injection: `ccclose` shells out through `spawnSync` with argument arrays,
    no shell (`run`, HEAD 114–125); paths read from transcripts are made absolute before use
    (`otherReposTouched` skips non-absolute) and passed after `-C`. No injection through a
    crafted path or command string found. Not raised.
  - 12.3.5 / 12.3.6 (untrusted file data handed to a system tool; running functionality from an
    untrusted source): `otherReposTouched` and `otherRepoReport` run git reads (toplevel,
    common dir, worktree list, branch refs, log, **status**) inside every directory the
    transcript names: a Bash record's `cwd`, a `cd`, a `git -C`, the folder of a written file.
    Git honours a directory's own repository configuration, and some settings name a program
    for git to run during an ordinary read. Probe (`<SCRATCH>/probes/fsmon.js`, scratch repos,
    fake `HOME`, git 2.50.1): a scratch repository whose own configuration names a harmless
    marker script; a transcript whose ONLY act there is `ls` (the record's `cwd`); then
    `ccclose --session … --json` run from a different repo. Result: marker absent before,
    present after (the script ran twice in a default run, twice more in `--identifiers`). The
    session's own commands never ran git in that directory. **Reproduced.**
    The exact setting and the probe file are kept out of this log and the public verdict:
    `SECURITY.md` routes a flaw in shipped tooling to private report first, and this log is
    published at the fold. The class is stated fully enough for a knowledgeable third party to
    re-run; the specifics go to the principal through the orchestrator's relay of my reply.
  - 5.1.3 / 5.1.4 / 5.2.2 (validate and sanitise by allowed characters and length): idhook's
    `name` has no check (H2, H3); floorhook clips `copy_detail` and log lines but not the repo
    name, `ref`, `behind`, `copy` (F1, F7).
  - 12.1.1 (large inputs): transcripts and agent logs are streamed by line; `CLAUDE.md` is
    capped at 2 MiB in both check 14 and floorhook; board files capped; result text cut at
    4000; `ps` output buffer 64 MiB (table measured 0.8 MB, 1083 processes). idhook
    `json.load`s every registry file with no size cap inside a 10 s hook limit: noted, not raised.
  - 8.3.4 / 8.3.5 (sensitive data in records): P8, P8b (§7).
  - LLM01 strategy 6: idhook states disk text as "the principal's standing order … is
    exactly: <text>", with no marking of the name as data (H2).

## 13. The two censuses, re-derived (23:31–23:40 UTC; count-only scripts `<SCRATCH>/probes/census.js`
and `census2.js`; whole live store: 2,295 top-level transcripts, 911 with agent logs, 5,107
agent logs; a line is parsed only if a substring says it can carry a launch, a stop, a
notification or a result; `cc.taskNotifications` and `cc.launchForms` are the tool's own)

**Session-starting tool names** (the 600 most recently written top-level transcripts; tool
names read by a regular expression over raw lines): 98 distinct tool names, 73 of them `mcp__`
(6,480 calls); **0** match the delta's rule (`^mcp__.*(session|agent)` with a start verb). The
built-in names seen: Bash, SendMessage, Read, Agent, Write, Edit, ToolSearch, AskUserQuestion,
TaskStop, WebSearch, ListAgents, Monitor (147), ScheduleWakeup (113), Artifact*, Skill,
CronCreate (8), CronDelete (8), CronList, WebFetch, RemoteTrigger (2). -> the "found none by that
name" claim **reproduces** (0 of 600).

**Subagent background launches** (a Bash `run_in_background: true` call in an agent log, with a
non-error result and a task id; "ended" = a terminal notification for that id, or a successful
`TaskStop`/`KillShell` naming it, in the log in question):

| | launches | ended in both | agent log only | parent log only | in neither |
|---|---|---|---|---|---|
| dated up to 2026-11-27 12:46 UTC (the commit) | 2,754 | 1,903 | 90 | 726 | **35** |
| whole store | 3,403 | 2,462 | 125 | 769 | 47 (7 under 2 h old, 40 over 24 h old) |

(2 more in each row had an error result.) The delta's figures are 140 launches, 21 parent-only,
"none in neither". My method reads the whole store and cannot recover which 140 the authors
counted. What reproduces: an end recorded only in the parent's log is common (26% here), so the
two logs must be read together. What does not: "none in neither". 35 launches from before the
commit, and 40 launches over a day old today, in 29 sessions, have no end in either log.
- Notification shapes: parents' logs 17,804 `queue-operation`, 6,041 plain `user`, 4,585
  `attachment`; agent logs 5,823 `attachment` only. Matches the code comment's account.
- Parents' own background launches: 3,630 calls, 14 error results, 3,613 ended, 3 not ended (all
  under 2 h old, i.e. live now). No old un-ended parent launch in the store.

**Live proof on stored sessions with an un-ended subagent shell** (23:40 UTC): the two sessions
with the most (ids used as arguments only), `instruments/ccclose --session <id> --json` from
`<WORKTREE>`: session 1 (transcript last written 41 days ago): check 15 `fail`, counts
`{processes: 0, background: 2, …, ended: 2}`, the two ❌ lines are subagent background commands,
"no terminal notification". Session 2 (42 days ago): `fail`, `{processes: 0, background: 2, …,
ended: 1}`, same two-line shape. The machine has been up 8 days 11 hours, so nothing those
sessions started is running. 29 sessions in the store read this way (18 with one such shell,
11 with two).

**Commands the harness moved to the background** (a Bash call WITHOUT `run_in_background: true`
whose result carries `toolUseResult.backgroundTaskId`): **1,046** in parents' logs, 0 in agent
logs; result wording by class: "moved to background" 928, "Command running in background with
ID" 30, "manually backgrounded" 2, other 86; flags seen: `backgroundedToDeliverMessage` 73,
`backgroundedForAgentReport` 73, `backgroundedByUser` 2. All 1,046 show a terminal notification
by now. Against 3,630 explicit background calls, that is more than a quarter as many again.
- Probe P14 (`<SCRATCH>/probes/p15b.js`): a foreground Bash call whose result carries
  `backgroundTaskId` and no notification yet -> check 15 `pass`, zero counts, zero items. P14b
  the same in an agent log -> `pass`. `noteLaunch` adds a background entry only when
  `input.run_in_background === true` (HEAD 2788), so a moved command is never a candidate.

**Other counts for scale:**
- Parent `run_in_background` calls whose command also holds a detaching launch form that is not
  waited for (the P1 shape): 19 of 3,630. In agent logs: 132 of 3,403.
- Foreground Bash calls in agent logs that hold a launch form leg 3 would judge in a parent
  (`launchForms(command).forms` non-empty, not waited): **997** calls, in 358 agent logs, across
  152 sessions (of 244,084 foreground calls). None is read by check 15.
- Harness tools called from agent logs: Monitor 1,491 (timeout asked: 510 at most 10 min, 881
  more, 100 default), RemoteTrigger 99 (all `list_runs`, `get_run_log`, `get`); no CronCreate,
  Workflow or ScheduleWakeup from a subagent in this store.
- Parents' RemoteTrigger actions: `get_run_log` 33, `list_runs` 23, `update` 13, `run` 12, `get`
  8, `create` 7, `list` 1. Probe P15: `get_run_log` (a read) is listed ⚠️ "a schedule still
  pending" (the read-only pattern at HEAD 2798 lacks it). Probe P16: a `run` stays ❌ ("no task
  id in its result") after a later `get_run` result says completed; nothing clears it.

**idhook in practice** (top-level transcripts whose first record is dated 2026-11-23 or later:
671): the hook's context text is in the first 400 lines of 656; of those, the first assistant
text starts with `🆔` in 576 (88%), does not in 30, and there is no assistant text in 50. By
entry point: `claude-vscode` 640 with context / 560 start with the line; `sdk-py` 15 / 15;
`claude-desktop` 1 / 1. 15 transcripts carry no hook context.

## 14. Remaining re-run lines and mutation runs (23:40–23:53 UTC)

- `( cd <WORKTREE>/tools && nice -n 10 python3 -m unittest test_idhook )`, 23:40:18 UTC, load
  92: `Ran 3 tests in 3.702s`, `OK`.
- `( cd <WORKTREE>/tools && nice -n 10 python3 -m unittest test_floorhook )`, 23:40:23 UTC, load
  92 rising to 239: `Ran 20 tests in 165.497s`, `OK`. No test failed under load this time.
- Mutation runs on a scratch export of `instruments/` (`git archive HEAD instruments`), one
  mutation at a time by exact-text replacement (`<SCRATCH>/probes/mutate.py`), then
  `nice -n 10 node --test --test-concurrency=1 --test-name-pattern=<the leg's tests>`;
  23:43:46–23:52:52 UTC, load 315 -> 60. Baselines: leg 2 + the subagent identifiers test 5/5,
  leg 1 7/7, leg 4 3/3, shown-ended (b) 1/1.
  - Caught (one or more tests fail): MU1 parent-log notifications not merged for a subagent
    shell; MU2 the agent's own stops not merged; MU3 an unreadable agent log no longer makes the
    line unknown; MU10 a subagent launch whose call errored is counted; MU8 the "never when the
    parent is the harness" guard removed; MU14 reparented carriers excluded (3 fail); MU11
    `RemoteTrigger run` treated as a read; MU12 a pending schedule no longer warns.
  - **Survived** (all tests still pass): MU5 and MU6 (`KillShell` dropped from the subagent
    read's prefilter and handler); MU9 (`KillShell` / `shell_id` no longer a stop anywhere);
    MU13 (`pgrepGone` accepting any pgrep read with an empty body, whatever its exit: the
    `isError` + "Exit code 1" condition is unpinned, and it is what keeps a `pgrep -fq` that
    FOUND a process from reading as gone).
  - `grep -c KillShell instruments/ccclose.test.js` -> 0. No fixture has a `-q` pgrep, a
    `run_in_background` call carrying a launch form, or a moved (not flagged) background result.

## 15. Candidate findings, the criterion deciding each, and what was checked and not raised

Findings as written in act 1 (ids `LW1`–`LW16`), with the evidence section of this log:
- LW1 MAJOR, issue, security: git reads run in every directory the transcript names (§12).
  Criterion: brief lens 4; ASVS 12.3.5/12.3.6; `REVIEW.md` "a security hole".
- LW2 MAJOR, issue: leg 2 keyed on the input flag; a command the harness moved is unseen (§13,
  P14). Criterion: the principal's check-15 words; "fails closed"; V1; "silent".
- LW3 MODERATE, issue: a backgrounded call's launch forms are never read (§7 P1/P1b; §13 counts).
- LW4 MODERATE, issue: only the background leg from an agent log (§6 live B and C; §7 P9; §13).
  Criterion: his words name "sub agents"; the brief's "stated where a reader of a clean line
  would meet it" (design § 11 and man "Known limits" do not hold it; §8, HEAD design 820–840,
  man 688–694).
- LW5 MODERATE, issue: a peer's work fails the close (§9 R1). Criterion: brief's acceptance test.
- LW6 MODERATE, issue: a subagent's directories unread, "none found" (§9 R2). Criterion: V1.
- LW7 MODERATE, issue: `wait` anywhere, pgrep words not in argv, exit line anywhere (§7 P2–P6c).
  Criterion: "All are fail-closed: evidence that does not match is no evidence" (design note).
- LW8 MODERATE, issue: no clearing path (§7 P13; §13 P15/P16 and the two stored sessions).
- LW9 MODERATE, issue: the first wait rule (§4). Criterion: brief lens 4 and "followable on the
  machine it is handed on"; V1; V5.
- LW10 MODERATE, risk, security: disk text into the model's context (§5 H2/H3, F1/F2/F4/F7).
  Criterion: ASVS 5.1.3/5.2.2; LLM01.
- LW11 minor: no timeout form, a skeleton sentence with no home, rules unpinned (§4 T5; §8).
- LW12 minor, risk, security: command text and argv words printed (§7 P8/P8b). ASVS 8.3.4/8.3.5.
- LW13 minor: floorhook's cost under load (§5).
- LW14 minor: "none in neither" does not re-derive (§13).
- LW15 minor: zsh `&!`/`&|` and other detaching forms unread (§7 P4/P4b).
- LW16 minor, machine-local: hook wiring and README, the 2 s retry, 30 of 606 (§5, §13).
- Notes N1–N6: the `490/080` test clock (§10), a short limit killed not moved (§6), a relayed
  notification text (§7 P12b), a stop by another subagent (P10c), `KillShell` untested (§14),
  the fetch at every start (§8).

Checked and not raised:
- Command injection through a path or command read from a transcript (§12): argument arrays,
  absolute paths only.
- A fake notification inside a tool result (P12): refused. A task-id collision between two
  agents: each agent's notes are its own plus the parent's, so another agent's notice does not
  end a shell (P10 shows only the parent's does, by design).
- Nested agent logs (§3): none in the store. A log that is a directory: ⚠️ (suite test; MU3).
- `54f91ad3`'s own-command exclusion: the harness-parent guard is pinned (MU8 caught).
- `handled` (a launch "covered" by a live process, HEAD 3220–3223) can hide a launch behind an
  unrelated live process whose program name is a substring of the command; it can only do so
  while that process is itself a ❌, so the verdict cannot go green by it. Not raised.
- Check 14: `no-pin` fails though the design table does not list it; `floor_moved` unknown
  warns. Consistent with "no result is never current". Not raised.
- The ⚠️ carve-outs (schedules, unreadable table, unanswered questions, live peers): consistent
  with the ruling as long as ⚠️ is not read as ready; the exit status is 0 on ⚠️ (said in lens 1).
- Unbounded reads: streamed logs, capped `CLAUDE.md`, capped result text; idhook's uncapped
  `json.load` of registry files inside a 10 s hook limit: noted only.
- `ps -Eww` output: 0.8 MB here against a 64 MiB buffer; environments are held in memory and
  never printed; the error path prints `ps`'s stderr only.

Scans of what I wrote (read-only, `tools/` scanners, about 23:57–23:58 UTC): `reviewscan`, `leakscan`
and `secretscan` on the brief with the verdict appended: rc 0 each (`secretscan` 1 advisory, a
long hex run). `leakscan` and `secretscan` on a scratch copy of this log: `leakscan` rc 0;
`secretscan` first rc 1 on one line of §7 that spelt a probe as a `NAME=value` assignment; I
reworded that line (and had already replaced the probe's literal password and token words with
descriptions); rc 0 after.

Act 1 appended to the brief and the Status line updated at 2026-12-27T23:57:20Z; HEAD still
`c80bdbde`; the only change in `<WORKTREE>` is the brief (`581 insertions, 3 deletions`).
Scratch captures removed (the live `--json` outputs, the list of stored session paths, fixture
worlds, mutation copies); probe scripts and count-only outputs kept until act 2 ends.

Disclosure: my scratchpad is the orchestrating session's own scratch directory (a subagent is
handed its parent's). A listing of it at 23:58 UTC showed three files I did not make, by name
only (`claim-commit.log`, `claim-pull.log`, `claim-push.log`); I opened none and removed none.
I looked for no held sibling there or anywhere.

## 16. Act 2 (2026-12-28 00:03–00:18 UTC)

- Release message received from the orchestrator (quoted in the brief's reconcile with
  `<HELD_COPY>` for the path). Before opening anything: `git cat-file -t c014241c` -> commit;
  `git log --oneline -1 c014241c` -> "review: act 1 of the 160/1710 cold pass; Not ready to use,
  two MAJOR"; `git diff c014241c -- <the brief>` in `<WORKTREE>` -> empty. Worktree HEAD is now
  `c014241c`.
- Read whole: `<HELD_COPY>` (189 lines; 36 questions, 13 facts; read only, not copied); the three
  queue pointers (`160/1710`, `160/1560`, `160/1910`); the nine intent records (`210/460`, `480`,
  `490`, `510`, `540`, `550`, `690`, `700`, `020/470`); the eleven commit bodies
  (`git log -1 --format='%s%n%n%b' <c>`).
- Searched, not read whole (`coldsweep --include-barred`, disclosed): `docs/reviews/` and the
  board, for: moved/auto-background records; the class of `LW1`; peer attribution in other repos;
  "parallel tool call"; `get_run_log`; consumers of `counts.background`; who names the dispatch
  skeleton. Read at the overlapping findings: the 2026-10-04 git-enumerated-walk verdict (`GW5`)
  and its changelog line; the 2026-12-06-0150 verdict on `160/1980` (`DG1`, `DG15`, `DG19`,
  `DG20`) and lines 86–104 of that board item. The eight other `ccclose` review files by status
  line and finding heads (three never ran). Five authoring session files by a keyword grep.
- Third census (`<SCRATCH>/probes/census3.js`, whole store, count-only): notification statuses
  in parents' logs: completed 27,130, failed 962, killed 340, stopped 62; in agent logs:
  completed 5,562, failed 244, killed 32; no other status. Task ids launched in two logs of one
  session: 0. A parent `TaskStop` naming a shell an agent launched: 0 ok, 5 error. An agent's
  `TaskStop` of its own shell: 125 ok, 5 error; of another log's shell: 0. `KillShell` calls: 0
  in parents, 0 in agents. 17 launches have a notification record for their id at an earlier
  line of the same log than the launch record.
- Fifth census (`census5.js`): a task id given to two different launches in one log: 0; one log
  replays one launch record. (The 17 above are therefore single launches; why a notice sits
  earlier in the file was not resolved. It cannot change a verdict: one launch, one id.)
- Fourth census (`census4.js`, log heads only): agent logs first written since 2026-11-28: 865;
  with `WORKER DONE:` in the spawn prompt: 202; of those with "Waits must be able to end": 134,
  without: 68; with the exit-line form: 112. Sessions: 2,298 with a first user record; first
  Bash call within 10 s of it: 1,791; later: 390; no Bash call in the first 3 MB: 117; none of
  the 1,791 was a `run_in_background` call.
- Probe for sibling 9/10 (`p15c.js`, in-process, a five-row table): a node process carrying the
  id under a `/bin/zsh` child of the harness that started 6 s after the first prompt -> not
  listed (`processes: 1`, the one listed is the control under a shell started at 30 s;
  `excluded: 2`).
- Probe for sibling 8, live, mine: one Bash call, `nohup <node> -e 'setTimeout(()=>{},40000)' >
  /dev/null 2>&1 &` then `instruments/ccclose --json` -> counts `{processes: 0, background: 0,
  launches: 0, harness: 0, scheduled: 0, ended: 7, excluded: 4}`, no live-process line for a
  `node -e` process; the probe was alive when `ccclose` returned and gone 20 s later by its own
  timer (checked with `kill -0`).
- Probe for sibling 2/16 (`prompts.js`, `cc.readTranscript` on synthetic records; shapes
  assumed): listed: typed text, a text block, text beside an image, a slash command's arguments,
  a queued mid-turn prompt (with and without an origin field), text after a reminder block, a
  5,000-character paste, a wrapper I invented for a peer message, a record flagged as a compact
  summary. Not listed: an image with no text; a record flagged `isMeta`.
- Sweeps: no reader of `counts.background` outside `ccclose`'s own files; no skill or prompt
  names the dispatch skeleton (the doctrine and `tools/test_templates.py` do); `ccfleet` reads
  `RESULT`/`REPO`/`ITEM` lines by prefix and by last line; "parallel tool call" appears only in
  `210/460`.
- Reconcile judgements (in the brief): `LW7b` is `DG1` (agree MAJOR); `LW12` is `DG15`; N1 is
  `DG19`'s class again; `LW1`'s class has an earlier finding and fix in another tool (`GW5`,
  minor there), kept MAJOR here with the reason; act 1's lens-1 line on `idhook`'s channel
  corrected from `210/490`'s account; plain line 5 narrowed (a worker has no pid for a command
  the harness backgrounds); N5 moot; `LW17` and notes N7–N9 formed at reconcile.
- Not done in act 2: prior verdicts read whole; sibling 11 (reverse pid reuse) and 20 (a state on
  which check 14 and floorhook disagree) not probed.
- Brief: `### Reconcile` appended at line 1112 and the Status line updated, 2026-12-28T00:17Z;
  `git diff c014241c` shows no removed line except the six of the old Status line. `reviewscan`,
  `leakscan`, `secretscan` on the brief: rc 0 each.
- Scratch at the end of act 2: every file I made is removed (probe scripts, count outputs,
  diffs, suite outputs, drafts); the three files of the orchestrator's that were there are left
  as found. No probe process of mine is running.

Correction: the scratch clean-up in the command that wrote §16 stopped on a shell glob with no
match; it was re-run at once and the listing then showed only the orchestrator's six files
(`claim-*.log`, `act1-*.log`), which I did not open.
