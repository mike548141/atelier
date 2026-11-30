# Cold review — `ccclose` check 15 and its four close listings, check 14 and the two session-open hooks `idhook` and `floorhook` (`160/1710`, with `160/1560` folded in)

**Status: HELD — re-brief first: widen the delta to cover `160/1910` (Mike ruled 2026-11-30). The pass has not been started.**
Briefed 2026-11-29 UTC by headless brief-writer 8a554ca5 (Opus 5.5) for the 2026-11-30
drain. Fable-gated: it waits for the principal's own drain.
**Board:** `docs/roadmap/160-doctrine-review-owed/1710-rule-4-cold-pass-queued-ccclose-launched-work-and-close-listings.md`

**Pass type:** cold pass on an instrument's new verdict policy and on two instruction channels, per
`docs/method/REVIEW.md` rule 4 (the queue pointer's words, and the folded `160/1560`'s: "it reads
the principal's 'fail noisy' into which states fail a close"). `ccclose` is what a session runs to
answer "ready to close?", and its output is pasted into close records; `idhook` and `floorhook`
run at the start of every session on the principal's machine and put text into the model's context.
All three are doctrine by function under rule 3.
**Tier:** Fable, the principal-named review tier, checked at selection by whoever takes the pass.
A session that cannot run on it stops (rule 4).
**Approval:** the queue pointer says approval is owed to the principal before the pass runs; this
brief does not supply it. It runs only in a drain he approves. The folded item's own earlier
approval (an API-credit lane) was taken back by the fold, in his pick quoted on that item.
**Size of this pass:** large: about 3,800 changed lines over ten commits (`ccclose` check 15,
four listings, two follow-ups and a fix; check 14; `idhook` in three commits; `floorhook`). It is one
pass because the principal folded `160/1560` into it (one open pass per subject). Budget for it:
it is never thinned to fit.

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
  - Each author queued its pass and does not take it.
- **Who wrote this brief:** an Opus 5.5 subagent worker of headless brief-writer session
  `8a554ca5`, which the principal's review drain started 2026-11-29, writing briefs only. Neither
  wrote any part of the delta. **Off-tier for review, disclosed: the brief-writer forms no finding
  and writes no severity**, ran no review, used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** `12a41aa2` and `78ca9153`, their workers and
  everything else either started or instructed; `057cdb77`; `c7a1e36e`, its worker and everything
  else it started (the authors); `8a554ca5` and its workers, this brief's writer among them
  (whoever writes a brief does not run it).
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its orchestrator:
  the item numbers (with the note that `160/1560` is folded in and its scope must be covered), the
  house rules for writing a brief, where the held sibling goes, and a correction to how this
  provenance names the brief-writer. It carried no framing of the delta. No author session
  contacted the brief-writer.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes rule
  4's criterion. An off-tier orchestrator may hold the context partition and commit the records
  only if it forms no finding, writes no severity, and is disclosed in the claim, the pointer and
  the verdict, with its spawn prompt, barred-set choice and release message in the verdict's
  provenance (rule 4). Weigh that as part of V7.
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch prompt; the queue pointer `160/1710` whole and the folded `160/1560` whole (both carry the
  authors' *What to test hardest* lists, moved into the held sibling, not repeated here; `160/1560`
  also carries the orchestrator's reading of "fail noisy"); the review-bar lines of `210/700`;
  the done and claim lines of `210/490`, `210/540` and `210/550`, and a grep of the other intent
  records for session ids only (to name the authors above); commit subjects and stats through `git log` and `git show --stat`; parts of the delta read
  body-free through `coldsweep` (the design-note, `RECORD.md`, `CONCURRENCY.md` and changelog
  hunks of `20fd0f09` and `e4d572d1`, the code and design hunks of `54f91ad3`, the design hunks of
  `05802db4` and `74a0ceaf`); `tools/idhook.py` and the `floorhook.py` README section at HEAD;
  `REVIEW.md` and the brief skill; two earlier briefs, down to their verdict dividers, for house
  form. It did **not** otherwise open the intent records `210/460`, `210/480`, `210/490`,
  `210/510`, `210/540`, `210/550` or `020/470`, any prior verdict, any session file, or a delta commit's
  message body. Its harness also loaded user-level and repo instruction files, which hold private
  context this brief does not carry. Everything evaluative it formed is in the held sibling.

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

Judge every state against those words, and against what the design note, manual, README, changelog
and `RECORD.md` claim. A close check must not state that nothing is owing more strongly than its
evidence holds, and must not fail a close on a peer's work (V1 applies to the tool's output as much
as to prose). A hook that writes into the model's context at every session start must not let text
it reads from disk act as an instruction.

## What the work is

Ten commits, on `main`, grouped by what they build. Read each body-free.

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

`8556061a` is not named on the pointer; it follows `e4d572d1` on the same paths, in the same
session, and is read with it. Several commits also touch board files and one adds a session file;
those are barred until act 2, so always pass `--path`.

First confirm the tree holds the delta, then read each commit body-free, for example:

```
for c in 74a0ceaf 2f9b9fb2 9515ac7f 4a63f3cd dc07f9d6 20fd0f09 e4d572d1 8556061a 54f91ad3 05802db4; do
  git merge-base --is-ancestor $c HEAD || echo "MISSING $c"; done
python3 tools/coldsweep.py --root . --commit 20fd0f09 --path instruments/ccclose \
  --path instruments/ccclose.test.js --path instruments/ccclose.design.md \
  --path instruments/man/ccclose.1 --path instruments/README.md --path docs/method/RECORD.md \
  --path CHANGELOG.md
python3 tools/coldsweep.py --root . --commit 2f9b9fb2 --path tools/floorhook.py \
  --path tools/test_floorhook.py --path tools/README.md
python3 tools/coldsweep.py --root . --commit 9515ac7f --path tools/idhook.py \
  --path tools/test_idhook.py --path tools/README.md --path CHANGELOG.md
```

and the same shape for the rest, naming each commit's own non-board paths from the table. Plain
`git show` is barred: it prints the message body (the author's account) before the diff, and
reading is atomic (rule 1).

**Later commits on these paths, outside this delta.** `git log --oneline 05802db4..HEAD --
instruments/ccclose` printed five when briefed, at `78bf586e`: `3e12a29c`, `577d3337` and
`85da9586` (an oldest-asks round and its withdrawal; another queued pass covers them), `1de3ef1f`
(a subagent's background shells in check 15 leg 2; its own pass, `160/1910`) and `9e42ddcb`
(widens leg 1's harness exclusion for a resumed session; its intent record declines a pass).
`git log --oneline dc07f9d6..HEAD -- tools/idhook.py tools/floorhook.py` printed none. Review the
tools **as they stand at your HEAD**, since that is what sessions run, but attribute each finding to
the commit that introduced it, and say where a finding sits only in a later commit.

**Machine-local surface no other review will catch.** Both hooks are wired user-level, outside the
tree. Read the `SessionStart` entries of the user-level `settings.json` yourself, read-only (when
briefed: `idhook` under a named system interpreter with `-I` and timeout 10, `floorhook` under bare
`python3` without `-I` and timeout 20, matcher `startup|resume`), and compare them with the README's
wiring. Report what you find, not the file's other content.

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
on leg 1's harness exclusion, so judge leg 1 at your HEAD); the session-open prompt's own edits.

## The four lenses

1. **Approach & assumptions.** Name the load-bearing assumptions yourself, before anything else. Is
   "what cannot be proven finished blocks" the right reading of his ruling, and is each ⚠️-not-❌
   carve-out (schedules, an unreadable table, unanswered questions, live peers) consistent with
   "report that as a blocker"? Is failing a close on another repo's check the right reach? Is the
   folded item's reading of "fail noisy" (the floor fails, pin lag warns) his? Is a model-facing
   instruction in `additionalContext` the right channel for a line he wants to see?
2. **Correctness & quality.** Re-drive each claim above with a probe on synthetic fixtures and
   stubs (`$CCCLOSE_PS`, `$CCCLOSE_GH`, `$CCCLOSE_ATELIER`, `$CCCLOSE_PINS_TIMEOUT`,
   `$FLOORHOOK_TIMEOUT`, a scratch `CLAUDE_CONFIG_DIR`) under your scratchpad. Record each
   overclaim against the text that makes it, including any claim the tests do not pin.
3. **Completeness / harvest.** Every surface that states the close checks, the listings or the
   hooks (V3): `RECORD.md`, `CONCURRENCY.md`, the session-open prompt's close section, the
   identifiers block's field list, the README tables, the manual, the changelog, and the folded
   item's ruling; one home for each state rule (V4); no contradiction between them (V5), nor
   between check 15's forms and the house's own wait rules that `160/1910` added. Find tests that
   would stay green on a broken delta by mutating a scratch copy.
4. **Security & privacy**, mandatory. At design altitude: what `ccclose` reads (the process table
   with environments, other repos, other sessions' transcripts) and prints into records a public
   repo's session pastes (prompt quotes, question answers, call-out lines, other repos' names,
   command words); what the hooks put into every session's model context, and whether text read
   from disk (a registry record's `name`, `pins.py`'s output, a repo's `CLAUDE.md`) can reach it as
   an instruction. At code altitude: the likely vectors for tools that parse untrusted JSONL and
   process tables and shell out with paths read from transcripts (injection through a crafted
   path or command, a prompt-injection string in a registry field, a secret in an environment
   value), checked against an open catalogue (OWASP ASVS V5, V8 and V12, or the OWASP list for LLM
   applications on prompt injection), not memory. `/security-review` reads the session's pending
   diff, not these landed commits: aim it only by reproducing a diff in a scratch clone from a clean
   tree, or discharge it in one line with grounds and do the code-altitude read by hand. Never run
   it with this brief dirty.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once on 2026-11-29 UTC at `78bf586e`, from the
place each line names, under `nice`, single-process; results below. Check `uptime` first: other
passes run on this machine and these suites are slow under load. Read exit codes explicitly.

```
nice -n 10 node --test instruments/ccclose.test.js
mandoc -T lint -W style instruments/man/ccclose.1; echo $?
cd tools && nice -n 10 python3 -m unittest test_idhook
cd tools && nice -n 10 python3 -m unittest test_floorhook
```

Observed: `tests 165`, `pass 165`, `fail 0`, exit 0, in 480 s, started 2026-11-29 20:14 UTC at a load average near 17 (an earlier attempt under load near 200 was stopped by the brief-writer's own time limit after about 20 minutes, unfinished; that is load, not a result). `mandoc` printed nothing and exited 0. `test_idhook`: `Ran
3 tests`, `OK`. `test_floorhook`: run alone, `Ran 20 tests`, `OK`, in 62.6 s at a load average near 250. An
earlier run, made while the brief-writer's own `ccclose` suite was also running, reported
`FAILED (failures=1)` in 297 s; the failing test's name was not captured. Treat the suite as
possibly timing-sensitive under load and say which test, if any, fails for you.

**The measurements.** The process-environment measurement (session id inherited, detached children
keep it, Apple binaries hide it, MCP servers carry it) is an asserted proof on an older harness
version: re-measure it on yours, with a harmless `sleep` you start and stop yourself, and record
the harness version. The 600-transcript census of session-starting tool names: re-derive it
read-only with a script that prints counts only, or say why not. The brief-writer did not run
these.

**The live proof.** Run `instruments/ccclose --json` once on your own review session, read-only,
from your worktree, and record check 15's `counts` and each listing's totals (no prompt text, no
other repo's name). Run each hook once against a scratch config dir and a scratch child repo with
synthetic input, and once timed (`/usr/bin/time`) as wired, to test the "about a second" and "never
blocks" claims. The brief-writer did not run these.

## House rules for this run

- **Live systems:** read-only reads only. No stop of any process or shell you did not start, no
  write to the live user config dir or `settings.json`, no fetch in a real checkout outside the
  tools' own announced fetches (prefer stubs). A check that needs a live write is marked NOT RUN,
  with why. No push beyond the orchestrator's own landing of the records, no write to GitHub.
- **Never print a secret** or any personal data. The process table carries environments: print
  pids and counts only. Other sessions' transcripts are read only through the tools or a script that
  prints counts and types; quote none of their content.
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
included), every item under `docs/roadmap/160-doctrine-review-owed/` beyond its title (the queue
pointer and the folded `160/1560` carry the authors' questions and readings), the delta commits'
message bodies, and beyond their first line:

- `docs/roadmap/210-instruments-open-features/460-ccclose-blocks-on-any-work-the-session-launched.md`
- `docs/roadmap/210-instruments-open-features/480-ccclose-takes-over-the-prompt-s-close-checks.md`
- `docs/roadmap/210-instruments-open-features/490-every-session-opens-with-its-name-and-transcript-id.md`
- `docs/roadmap/210-instruments-open-features/510-ccclose-counts-the-grep-its-own-output-is-piped-into.md`
- `docs/roadmap/210-instruments-open-features/540-ccclose-cannot-be-shown-a-detached-launch-ended.md`
- `docs/roadmap/210-instruments-open-features/550-ccclose-detached-launch-with-no-pid-cannot-clear.md`
- `docs/roadmap/210-instruments-open-features/700-ccclose-counts-a-resumed-sessions-mcp-server-as-live-work.md`
- `docs/roadmap/020-policy-as-code-programme-five-tracks-mik/470-a-hook-that-fails-noisy-when-a-child-floor-copy-is-stale.md`

(the intent records, each carrying an author's account of the build; the principal's words that
bear on this pass are quoted above). The board index, `docs/ROADMAP.md`, lists items by title; read
no further in it than a title.

**This brief's held sibling is not in the tree.** Whoever orchestrates the pass holds it outside
the repo and every worktree and releases it to you only after your act 1 is committed; by count it
holds 20 questions and 6 facts. Never look for it in git history, other checkouts, scratchpads or
temporary directories. Run by hand with no orchestrator, you open it yourself, as a deliberate
second act, after act 1 is committed, and disclose when.

The delta's own comments, docstrings, design notes, manual, README sections, `RECORD.md` and
`CONCURRENCY.md` text and `CHANGELOG.md` entries carry the authors' account of why; they are the
delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/210-instruments-open-features/460-ccclose-blocks-on-any-work-the-session-launched.md \
  --also-exclude docs/roadmap/210-instruments-open-features/480-ccclose-takes-over-the-prompt-s-close-checks.md \
  --also-exclude docs/roadmap/210-instruments-open-features/490-every-session-opens-with-its-name-and-transcript-id.md \
  --also-exclude docs/roadmap/210-instruments-open-features/510-ccclose-counts-the-grep-its-own-output-is-piped-into.md \
  --also-exclude docs/roadmap/210-instruments-open-features/540-ccclose-cannot-be-shown-a-detached-launch-ended.md \
  --also-exclude docs/roadmap/210-instruments-open-features/550-ccclose-detached-launch-with-no-pid-cannot-clear.md \
  --also-exclude docs/roadmap/210-instruments-open-features/700-ccclose-counts-a-resumed-sessions-mcp-server-as-live-work.md \
  --also-exclude docs/roadmap/020-policy-as-code-programme-five-tracks-mik/470-a-hook-that-fails-noisy-when-a-child-floor-copy-is-stale.md \
  --also-exclude docs/ROADMAP.md \
  "checkLaunched|launchForms|readProcs|askedAll|otherRepos|liveSessions|checkPin|floorhook|idhook"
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
and the overall line restated, MAJOR count
first. Never revise act-1 text. Then the sibling is folded in below the reconcile.

The work is doctrine by function, so every finding is the principal's to decide (rule 3): record
all, apply nothing. Counsel per finding is welcome, labelled as counsel and kept beneath it. Under
the overall verdict, say plainly in three lines: whether a session can still read "ready to close"
over work it launched that is still running; whether `ccclose` can fail a close on work that is not
the session's own; and whether either hook can block a session or put text it read from disk into
the model's context as an instruction.
