# The memory store: what it is for, how the house uses it, what should change

Board item `470/010`. Run 2026-11-30 (UTC) by a worker of queue run 73f853c9.
This is a measurement record and a recommendation to rule on. It changes no
rule, no memory and no index. It lives in `census/` beside the binary-kinds
investigation (`2026-11-16-1206`), the house's precedent for a commissioned
measurement of a mechanism with a recommendation attached.

The principal's own measured evidence is private: per-memory tables, quotes,
and counts by repo. It sits in his working folder outside every repo. This
file holds classes and totals only. No memory's text appears here, and no
repo is named except atelier.

## The question

The principal, 2026-11-30: *"There is probably still a use case for memories
as Anthropic created it for but I think we are misusing it"*. So the question
is not whether to drop Claude Code's auto memory store. It is what the store
was built for, how the house's use has drifted from that, and how to bring it
back.

## The answer

**The store works as built, and the house uses it for something else.** It
was built for notes about the person: preferences, corrections, project
context the code cannot show, and pointers. It is context, never enforcement.
The house uses it as a rulebook and a lessons-learned log:

- About half of what it holds is rules and lessons.
- About four in ten memories repeat something an onramp, rulings file or repo
  document already says.
- Sessions load each memory's one-line index entry almost every time (99.9%).
  They almost never open the memory itself.
- So what reaches a later session is a short paraphrase. Several memories
  record the same failure happening again after they were written.
- The store is per repo, so a preference learned in one repo never reaches
  the next. The principal then has to say it again.

**Recommended:** keep the store on, and narrow it back to its designed use.
Anything that must *bind* goes to the surface that binds: the principal's
words to a rulings file, a repeated mistake to a gate, a repo gotcha to the
onramp, work state to the board. A write-time check keeps the narrowing in
place. A one-off triage clears the backlog, and is shown to the principal by
class before anything moves.

## 1. What the feature is for (Anthropic's documentation)

Fetched 2026-11-30 from `https://code.claude.com/docs/en/memory` (the
`docs.claude.com` address redirects there) and the error reference at
`https://code.claude.com/docs/en/errors`. Quoted:

- *"Use CLAUDE.md files when you want to guide Claude's behavior. Auto memory <!-- spellscan:allow: verbatim quote of the vendor's US-English documentation -->
  lets Claude learn from your corrections without manual effort."* Its
  comparison table puts CLAUDE.md as *"Instructions and rules"* and auto
  memory as *"Learnings and patterns"*. Auto memory is for *"Your preferences,
  corrections you give Claude, project context Claude can't derive from the
  code"*.
- *"Claude treats CLAUDE.md files and auto memory as context. They aren't
  enforced configuration. To block an action regardless of what Claude
  decides, use a PreToolUse hook instead."*
- Four types: *"user: your role, expertise, and working preferences"*;
  *"feedback: corrections you give Claude and approaches you confirm"*;
  *"project: ongoing work, deadlines, and decisions that Claude can't derive
  from the code or git history"*; *"reference: where to find information
  outside the project"*. *"Claude skips anything it can derive from the
  codebase ... It also skips anything your CLAUDE.md files already say."*
- *"the first 200 lines or 25KB of `MEMORY.md`, whichever comes first, load at
  session start."* Topic files are not loaded at start: *"Claude reads them
  on demand"*. Over the limit, *"everything past the limit is dropped on the
  next load."* The warnings sessions received give the byte limit as
  "24.4KB", which is 25,000 bytes.
- Scope: *"Per repository, shared across worktrees"*; *"machine-local"*; *"The
  main conversation's auto memory isn't loaded into subagents"*.
- Switches: `autoMemoryEnabled` (user or project settings),
  `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`, and `autoMemoryDirectory` to move the
  store.

One observation differs from the documentation. In this estate's harness the
index did load into subagents: 1,160 of 1,275 subagent transcripts since
2026-11-01 carry it. This is recorded as observed, not explained.

**The house's needs, and where each belongs.**

| Need | Designed for the store? | Better home that already exists |
|---|---|---|
| The principal's working preferences | Yes | The user-level onramp for the cross-repo ones. The per-repo store splits them: one preference class sat in 23 memories across 7 stores |
| His rulings, in his words | No (rules are CLAUDE.md's job) | A rulings file; the memory may point at it |
| A correction, to stop a repeat | In letter, yes. But context cannot stop a repeat | A gate or hook where a machine can judge it (`AUTONOMY.md` *Encode the policy*; `GUARDS.md` § *A rule with no home is not a rule*) |
| Repo gotchas (tool quirks, CI triggers) | Partly | The repo onramp or a test, so other machines, cloud sessions and cold reviewers get it too |
| General engineering lessons | No | atelier doctrine, through a board item |
| Work state, hand-offs | Barely ("ongoing work") | The board and the session log (`RECORD.md`) |
| Pointers to where things live | Yes | The store is a good home |

## 2. Transcript study

**Method.** 4,647 of 6,295 session transcripts on the machine mention a
memory path. Every Write, Edit and Read tool call on a memory path was taken
from them. Bash commands that write memory paths were counted on their own.
Each session's index load was read from its instructions attachment: 998
sessions, 2026-09-05 to 2026-11-30.

The sample is the first write of each memory that still exists, created
2026-09-06 to 2026-11-16, so each had two weeks or more of later sessions. It
takes six at random (fixed seed) from each of seven stores: 42 memories.

Repeats were looked for two ways:

- hand-written patterns for the 15 corrections the principal can see, run over
  4,558 prompts he typed;
- later edits to any memory that record a recurrence, hand-read.

| Measure (42 memories, 7 stores) | Result |
|---|---|
| Indexed, so loaded at session start | 40; listed in 3,993 of 3,996 later loads of that repo's index |
| Not indexed | 2; loaded in 0 of 86 and 11 of 155 later sessions |
| Body opened by a session that did not write it | 7 |
| Edited after creation | 11 |
| Duplicates a source (script) | 12 |
| Stale (hand) | 3: live-fault snapshots and a dated errand |
| Over-reads the principal (hand) | 1: one session's picks generalised into a trait |
| Same failure again after it existed (detected) | 2 |

The two repeats show the two ways it fails:

- **A repeat in the same repo.** A memory's own later edit records that the
  failure "happened AGAIN" two weeks on. Days later the principal corrected it
  once more in his own words.
- **A repeat across repos.** A preference about how an ask names who acts was
  saved in one repo's store. Two days later the principal had to give it again
  in another repo: *"I've told you before."*

**Across the whole store:**

- Writes: 1,722 tool writes to memories and 404 to indexes. 237 more went
  through shell scripts (120 to an index), which the harness's index-size
  check never sees.
- Reads: only 78 of 954 current memories (8%) were ever opened with the Read
  tool by a session that did not write them. Shell reads, including bulk
  audits, name up to 288, so the true share is between 8% and about 30%.
- Index limits: 15 sessions in 4 stores got the "approaching the read limit"
  warning; none got the over-limit error.
- Hubs: the largest store moved 163 of its 338 memories into hub files to stay
  under the limit. Those load only if a session follows a link.

**Repeats despite the memory.** Of 22 memories with a later edit that matches
recurrence words, 10 record the same failure happening again after the memory
existed. They say "third recurrence", "breached again ... despite this memory
existing", "10th instance". One records what finally stopped it: a mechanical
backstop, after which the recurrence was blocked. Another says it plainly:
"the doctrine was already written, already specific, and still did not stop
the act." The principal's user-level onramp records one more in his own
words. It is about host access, a fact that memories in two stores had held for
months: *"This has come up in dozens of sessions and I keep having to correct
you"*.

## 3. Audit of all 954 memories

There are 954 memories in 15 non-empty stores, out of 48 project folders.
Read-only: nothing was deleted or edited.

**Method.** A script compared every memory with its sources: the user-level
onramps, the repo's tracked markdown and YAML, the estate's rulings and
standards files, and atelier's `docs/method/`. A memory counts as a
*duplicate* when a quoted passage appears verbatim in a source, or when 30% or
more of its seven-word runs do.

A hand judgement of 41 memories, picked at random in fixed numbers per store,
calibrated the script:

- The duplicate test was right 13 times in 13. It found 13 of the 16 the hand
  found.
- The stale and contradiction tests flagged far too much: 4 right in 12, and
  0 in 8.

So the figures below use the script for duplicates and the hand sample for
the other classes.

| Class | Script, all 954 | Hand, random 41 |
|---|---|---|
| Duplicates a record, rule or onramp | 298 (31%); about 37% allowing for misses | 16 (39%) |
| Stale | 169 flagged; about 1 in 3 real | 3 (7%) |
| Contradicts a source | 11 that say so of themselves | 0 (see below) |
| Paraphrases the principal, as the whole memory | 19 | 0 (the risk sits in the index; see below) |
| Unique and still true | 457 | 22 (54%) |

**Contradictions found by hand, elsewhere in the store:**

- a memory whose name says a gate is live while its index line says it is
  unwired;
- a memory that says a tool is installed even though the onramp says it is
  not, kept as a patch instead of fixing the onramp;
- a "do not touch" bar kept after it was lifted;
- the pacing memory from the item, whose number reads backwards.

**Where the paraphrase risk sits.** 220 of the 789 indexed one-line entries
state one of the principal's positions in a session's words. That line is what
nearly every later session reads.

**What the memories are for (hand, 41):**

| Kind | Memories |
|---|---|
| Preferences and corrections | 11 |
| Pointers | 6 |
| Project state | 3 |
| Repo or tool gotchas | 11 |
| General engineering lessons | 10 |

The designed use (preferences, pointers, context the code cannot show) covers
20 of 41. The other 21 are rules and lessons the house needs to bind. Context
cannot make them bind. By type across all 954: feedback 613, project 214,
reference 110, user 16.

**The only copy of his words.** 129 memories quote the principal, and no
source holds the quote. A cleanup that deletes them loses his words. They
move, verbatim, into a rulings file first.

**Index sizes.** One index sits at 24,841 bytes, 99.4% of the limit, so its
next entry or two will be cut. One is at 175 lines. The rest are under 22 KB.
Nothing was cut at 2026-11-30T12:00Z. The overflow earlier that day was
cleared by shortening index lines with a script, and that rewrote what every
later session reads without review.

**The same topics, store after store.** Matched by keyword on names and
descriptions:

| Topic | Memories | Stores |
|---|---|---|
| Asking the principal in plain language | 23 | 7 |
| Worktrees and autostash | 44 | 7 |
| Review budget | 35 | 7 |
| Credentials printed | 20 | 6 |
| Date stamping | 9 | 6 |

## 4. Options

| Option | Benefits | Risks and issues | Cost |
|---|---|---|---|
| A. Narrow to preferences only | Matches the design; small index; less to drift | A per-repo store still splits cross-repo preferences; useful pointers lost; needs a triage | One triage, one write rule |
| B. Memory as a pointer only | Ends paraphrase drift: the index line points, it does not restate; the principal's words live once | Pointers rot when files move; a pointer still stops no repeat | About 220 index lines rewritten; 129 sole-copy quotes moved first |
| C. Rules into gates, hooks and onramps; no lesson memories | The only option that stops a repeat (the docs say so, and the repeats above agree) | Onramps already run 2 to 7 times the documented 200-line target (one child's is 1,452 lines), and adherence falls with length; not every rule can be a gate | Highest: a gate per rule worth one |
| D. Scheduled expiry or review | Catches stale entries | Treats the symptom; expiry deletes sole-copy rulings; a 954-item review spends the principal's attention on records | Recurring |
| E. Turn the store off | Ends drift and splitting at once | Loses the designed use; sole-copy quotes lost unless moved; falls back on onramps already too long | Low to switch, real loss |
| **F. Designed-use lane, write-time gate, one triage** (found here) | Keeps what works; sends rules to where they bind; the gate holds the line; the triage clears duplicates and moves his words verbatim | The gate must also see shell writes (237 skipped the size check); false positives could block a good memory, so warn first; the triage is a bulk deletion from a record store, so it goes to the principal first | Small hook, one scripted triage, no recurring review |

## 5. Recommendation

**F**, in four parts:

1. **A charter for the store** in the user-level onramp. A memory may hold the
   principal's preferences and corrections, pointers, and context the code
   cannot show. Everything else goes where it binds:
   - a ruling, in his words, to the rulings file, with the memory pointing at
     it;
   - a repeated mistake to the board as a gate candidate;
   - a repo gotcha to that repo's onramp or a test;
   - work state to the board or the session log.
2. **A hook on every write to a memory path**, covering Write, Edit and shell
   writes. It warns first and blocks later, on any of these:
   - a rule-shaped memory with no pointer;
   - a quote of the principal that no rulings file holds;
   - a "next session" hand-off;
   - an index line that restates one of his positions.
3. **One triage, by script**, shown to the principal by class before anything
   moves:
   - duplicates removed, keeping a pointer where it helps;
   - sole-copy quotes moved, verbatim, into rulings files;
   - lessons and gotchas filed as board items in their repos;
   - stale entries archived, not deleted;
   - cross-repo preferences merged into the user-level file.
4. **The same scripts re-run after 30 days.** Success means fewer new
   rule-shaped memories, no new recurrence notes, and index lines that point
   rather than restate.

**Why F beats the others:**

- **C alone** is right for every rule a machine can judge. But on its own it
  piles the rest onto onramps that are already too long.
- **E** throws away the use the store was built for.
- **D** keeps writing the wrong things, then spends the principal's attention
  reviewing them.
- **A and B alone** point the right way. Without a gate they decay, as
  `RECORD.md`'s own "nothing reusable is left only in the person's memory
  store" line already has.

**A doctrine defect, for the board.** `RECORD.md` § *Record and close*
describes the memory store as one *"which no future session of the repo will
read."* That is not accurate:

- The index loads in nearly every later session of the same repo, and here in
  subagents too.
- What is true: the body is rarely opened, and the store reaches no other
  repo, machine or cloud session.

The wrong premise makes a memory look harmless because unread. In fact its
one-line paraphrase is read every time. Under atelier's own rule, this
goes to the board as an item, not fixed in passing.

## What this does not say

- Index loads are visible only from 2026-09-05, when transcripts began
  carrying them. Earlier sessions are not counted.
- "Acted on" is seen only when a session opened, edited or cited a memory. A
  silent effect of the index line on behaviour cannot be measured from
  transcripts.
- Repeats are found only where the principal typed a correction that matches a
  pattern, or a session wrote "again" into the memory. Both undercount.
- The stale, contradiction and paraphrase figures come from a hand sample of
  41: roughly ±15 points.
- The duplicate test reads markdown and YAML in the repo and the named rulings
  files. A duplicate in a skill, another repo's board or code is missed.
- Old transcripts expire, so the oldest memories' creation writes are partly
  missing: 782 creation writes found, 551 still present as memories.
