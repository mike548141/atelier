# ccopen — the session-open reads, run as code

Status: **built 2026-11-22** (board `210/520`; design committed first).
It is the twin of `ccclose` (`ccclose.design.md`, which it follows in shape:
home, four states, read-only, stable fields, one verdict line) and scales that
design down: eleven reads instead of sixteen checks, and no transcript to
attribute work from, because a session that has only just opened has done
nothing yet.

## 1. What it is, in one line

A read-only CLI a session runs when it opens, from the session-open prompt. It
answers, from a fresh read of the repo, the host and GitHub, *what am I opening
onto, and is anything owing before I start?*, and ends with one verdict line.

## 2. Why it exists

The opening reads are today prose: `CLAUDE.md`'s read order, the session-open
prompt's "Anchor to doctrine", "Assume another session may be live" and "If a
session gets interrupted", and `CONCURRENCY.md` § *Surviving an interrupted
session*. A session narrates them from habit, and the one that skips a step
(the dirty tree it autostashed, the hand-up PR it never listed) skips it
silently. The principal, 2026-11-22, verbatim:

> *"Also do the same for anything else that we can build as deterministic code
> and hook into sessions instead of using the prompt. But be mindful in all of
> these changes that I only use the prompt when I think its useful too, there
> are some sessions where I purposely dont want to give some of the commands
> that are in the template prompt"*

**So `ccopen` is a command the prompt runs, never a hook.** A session he opens
without the prompt never runs it, because nothing wires it to session start.
The prompt gains one line that names it; the doctrine text it replaces stays,
since a session without the prompt still reads `CLAUDE.md`.

## 3. Home, language, name

`instruments/ccopen`, Node, zero dependencies, for the reasons `ccclose` is
(ADR 0006: invoked by a session at a moment of its choosing, never by a hook).
It `require`s `ccclose` (repo facts, the board adapter, the pin check, `gh`
readiness, `FRESH_MS`) and `cclive` (the live-work read), and does not copy
either. Where a helper was not exported, the build exports it, and that tool's
own tests run. The name pairs with `ccclose`.

## 4. The surface

```
ccopen [--root <dir>] [--json] [--no-fetch]
ccopen -h | --help
```

`--root` names the checkout (default: the current directory, resolved to its
git top level), as `ccclose` spells it. `--json` is the same data, every field
present on every run. `--no-fetch` skips the one write (below). No `--fix`:
read-only by contract.

Exit 0 unless a read is ❌ (1) or the usage is wrong (2).

## 5. Read-only, except one fetch

Every git call runs with `--no-optional-locks`, as `ccclose` does. The single
exception is `git fetch origin` in the repo, which `ccopen` says it did: ahead
and behind are meaningless against a stale ref, and `CLAUDE.md` step 1 syncs
first. It updates remote-tracking refs and touches no working tree.
`--no-fetch` skips it, and the sync line then says "as of the last fetch". The
pin read also fetches (inside `pins.py`, in the atelier checkout); under
`--no-fetch` it is measured offline against atelier's local `HEAD` instead
(`pins.py --head`) and says so.

## 6. The reads

Fixed set, fixed order, every run. Each ends in ✅ ready · ⚠️ look · ❌ recover
· ➖ not applicable (its input is absent; the line says why). A read never
passes on something it could not read: an unreadable input prints ⚠️
`unknown — <why>`. Details are indented under the line, lists capped at five
with the cut counted, and known zeros are printed.

1. **Kind of session** (*Anchor to doctrine first*). Atelier itself
   (`tools/pins.py` beside `docs/method/PROPAGATION.md`, as `ccclose` check 14
   tells it); a child (a pin `atelier@<sha>` or a floor stamp in `CLAUDE.md`),
   naming the pin; a repo without doctrine (⚠️: the prompt's minimum viable
   version applies, and the line names the queue file it found, `docs/ROADMAP.md`
   or `ROADMAP.md`, or says none); not a repo (➖).
2. **Sync** (`CLAUDE.md` step 1). Working-tree files changed (listed), and
   ahead/behind against the branch's upstream, else the default branch's remote
   ref. Dirty is ⚠️ *someone else may be editing: take a worktree, never
   autostash*. Behind and clean is ⚠️ with the pull command (`git pull
   --rebase` on a clean tree only). Ahead, diverged, detached and a failed
   fetch are ⚠️ too, each said in words.
3. **Live work** (*Assume another session may be live*). `cclive`'s own read
   for this repo: transcripts written in the last ten minutes and sessions in
   Claude Code's registry with a live process (490/080, shown as quiet; the
   line says so when the registry could not be read), whose working
   directory is in it, `[~]` claims matched to them, worktrees they are in. The
   calling session (`$CLAUDE_CODE_SESSION_ID`) is excluded. Any other live
   session, live claim or live worktree is ⚠️ *coordinate; skip claimed items*.
   No board means claims print unknown, never zero.
4. **Interrupted predecessor** (*If a session gets interrupted*;
   `CONCURRENCY.md` sweep table). Residue no live session explains: dated `[~]`
   claims no live session or worktree matches, linked worktrees other than this
   one that no live session is in (each with its changed-file count), local
   branches (not the default, not this one, not at a live worktree, not the head
   of an open PR; each `merged` or `not merged`), and stash entries. Any is ❌
   *recover first*. The sweep is run on every open, not only on the tell
   ("a last commit, then silence, and no closing session file"), because a tool
   cannot read silence; the tell's number (commits after the newest session
   file's commit) is printed as context and drives no state, since in a repo
   with parallel sessions it is nonzero most of the time.
5. **Hand-up PRs** (`CLAUDE.md` step 6). `gh pr list --state open`, read to its
   end or to 1000 by ccclose's own reader (`openPrs`); when cut it says so, and
   finding none is then ⚠️, not ✅ (`350/020`; `data.listed`, `data.listCut`). A PR reads
   as a hand-up by its head ref, its title or the first line of its body, the
   three places `PROPAGATION.md` § *Report without harming the parent* has a
   filer say so. Head: `report-` (the doctrine's form,
   `report-<subject>-<HHMM>`), and `handup-` or `handup/` read as the same
   family, since a child filed on `handup-…` (`210/680`) and a read that knew
   only `report-` called it "other open". Title: *hand-up*. Body: *hand-up*,
   *filed finding* or *a private child* at the start of its first non-blank
   line (after an optional "This is a"); a body that mentions a hand-up further
   down or in passing ("Lands the hand-up PRs") is not one. Every
   other open PR is **listed** (number, title, head; the first five, the rest
   counted) as well as counted, so a filing none of the three tests catches is
   in front of the reader, who judges it. The three tests are a net, not a
   proof. In atelier itself any is ❌
   (landing one is the first act of the session that finds it); in another repo
   it is ⚠️, since landing is atelier's. `gh` missing or not authenticated is ⚠️
   unknown; no GitHub remote is ➖. The count of other open PRs is printed, and
   `--json` carries them as `data.other`, beside `data.list` (the hand-ups, each
   with the place it was read by); both are present, empty when none.
6. **Published CI** (board `320/520`: nothing else at open reads the repo's
   published CI conclusion, and a gate red for weeks went unseen while local
   suites and the floor hook read green). Answers: *was the default branch's
   last finished CI green?* One call, `gh run list --branch <default> --event
   push --limit 100 --json databaseId,workflowName,event,headBranch,headSha,
   createdAt,status,conclusion,url`, under `ccclose`'s `gh` timeout. Push only:
   a merged pull request reaches the branch as a push, and a scheduled, manual
   or pull-request run is not the gate a commit passes. The limit is `ccci`'s:
   at one to three workflows it reaches back past thirty commits, enough to
   date a red and to look past cancelled runs, in one call. Each workflow is
   judged alone, on the newest commit with a **finished, non-cancelled** run:
   a cancelled run is no pass and no red (a repo that cancels superseded runs
   leaves many), so it is looked past, and the line says how many commits back
   the judged run is. A run still going at the head is named, not waited for.
   The run conclusions are `ccclose`'s own (`runState`, the sets `checkFloor`
   uses), required, not copied. ✅ every workflow's last finished run is green.
   ❌ any is red: the line names the workflow, the commit, the run URL and the
   date of the first red run after the last green in the list, *at least* that
   date when the list ends before a green. ⚠️ unknown when `gh` is missing,
   unauthenticated or fails (its own error text is printed), when no push run is
   listed, or when a workflow has only cancelled or unfinished runs; never ✅ on
   an unreadable answer. ➖ with no GitHub remote or no workflows under
   `.github/workflows`. A red makes the verdict say *CI red since <date>: fix
   it, or say who holds it, before calling anything verified*, after the
   hand-up PRs. Limits: a workflow deleted or renamed keeps its last run in the
   list, so a red from it reads until it falls out of the last 100 runs; and a
   workflow that runs only on some paths is judged at the commit it last ran.
   `--json` carries `data.workflows` (per workflow: `state`, `sha`, `url`,
   `commitsBack`, `pending`, `cancelledNewer`, `redSince`, `redRuns`,
   `atLeast`), `data.red`, `data.limit`, `data.listed` and `data.commits`.
7. **Pin currency** (*If a peer or parent repo has moved on*). `ccclose`'s
   check 14, unchanged: `tools/pins.py --json --child <repo>`. A pin behind with
   the floor unchanged is ⚠️ (read the delta, then decide); a floor that moved,
   a floor copy that differs, or a pin ahead, diverged or unknown is ❌. ➖ for
   atelier itself and for a repo with no pin.
8. **Newest session files** (`CLAUDE.md` step 4). The newest three names in the
   session folder at the integration ref, so the session reads them. ➖ with no
   session folder; a repo that only keeps the retired one-file index says so.

9. **Machine load** (board `180/220`: a run waits for a quiet machine; the
   reading is `ccfleet`'s, `490/120`). The machine is read by
   `ccfleet status --machine --json`, the one reading of load, memory, swap,
   CPU speed limit and disk that the start gate also takes, so the two tools
   cannot disagree about the same machine. The limits stay ccopen's own: load
   as below, and free memory under `$CCOPEN_MIN_MEM_PCT` (default 25, the
   gate's own) is busy too; swap, heat and disk are said, not held on; an
   unreadable memory figure is said and asks for a look. If `ccfleet` or
   Python is missing, gives no answer in eight seconds, or prints what this
   cannot read, the line falls back to the load reading below, as before, and
   says why. The load is the 1-, 5- and 15-minute load averages against the
   core count (`ccfleet`'s `load` and `cpus`, else `os.loadavg()`,
   `os.cpus().length`). Quiet only when **both** the 5- and
   the 15-minute averages are under the threshold, so a momentary dip (the
   5-minute average falling while the 15-minute one is still high) is still
   busy, and a 1-minute burst alone judges nothing. The threshold is
   `$CCOPEN_MAX_LOAD` when set, else the core count (a load of 1.0 per core is
   as much runnable work as the CPUs can run), and the line says which
   applied. Busy is ⚠️ `busy: ... don't start; re-check in N min`, where N is
   `$CCOPEN_RECHECK_MIN`, default 30: long enough for the 15-minute average to
   turn over twice, so a wait sees a trend and not a blip (Mike, 2026-11-24:
   *"I want long enough that the trend has clearly changed rather than a
   momentary dip"*). The verdict says `machine busy`; otherwise ✅ `quiet`.
   The JSON always carries `load1`, `load5`, `load15`, `cores`, `threshold`,
   `threshold_source`, `busy`, `recheck_min` and `recheck_source`. Test seams
   `$CCOPEN_LOADAVG` (`a,b,c`) and
   `$CCOPEN_CORES` make it deterministic.
10. **Waiting on the principal** (board `180/220`: skip what waits on him). On a
   per-item board, read at the integration ref: the open items with 🎯 on the
   state line, how many are parked, and which parks changed. A parked item is
   an open item with a line beginning `💤 PARKED YYYY-MM-DD` (the newest line
   is the park); it has **changed** when, after the commit that added that
   line, a later commit touched its own file or the file of an item it cites
   as a backticked `NNN/NNN`. Changed parks are listed (capped, the cut
   counted) with what changed, and the read is ⚠️; unparked 🎯 items are
   counted and not listed (they belong to `ccclose`'s oldest-asks check, which
   shares the parsing). ➖ with no per-item board. The parsing helpers live in
   `ccclose` and are required, not copied.

11. **Hook scanners** (board `030/150`). A repo's pre-commit hook runs atelier's
   scanners from the checkout `$ATELIER_TOOLS`, else the git config
   `hooks.atelierTools`, names (the hook's own order), so that checkout's age is
   the age of the gate. The line says how many commits that checkout is behind
   its own remote's default branch, how many files under its `tools/` differ,
   whether it is dirty, on another branch or ahead, and when the ref was last
   fetched. The date is the newest `FETCH_HEAD`, in the checkout or one of its
   linked worktrees, that names the branch: a failed fetch leaves the file
   empty. ✅ not behind, or behind with no tools file differing. ⚠️ behind with
   tools files differing, with the exact command. ⚠️ too when the ref was
   fetched more than a day ago or at an unknown time: atelier's main moves many
   times a day, so an old ref cannot show that a checkout is current. ⚠️
   `unknown` when the setting is unset with no in-repo `tools/floor.py`, is
   relative, or holds no `floor.py`, and when it names a copy no git repository
   tracks (an installed plugin's). ➖ when no pre-commit hook here runs the
   scanners, or the hook runs this repo's own `tools/` (atelier itself; `Sync`
   covers that checkout). It makes no network call of its own and writes nothing
   in that checkout. It runs last, so a child's pin read has usually just fetched
   the same refs. **It never enters the verdict or the exit code**: a stale
   scanner still scans, and CI takes its scanners from a ref. `--json` carries
   `source`, `setting`, `checkout`, `branch`, `head`, `ref`, `behind`, `ahead`,
   `toolsDiffer`, `toolsDifferList`, `dirty`, `dirtyTools`, `lastFetch`,
   `fetchOld` and `command`, null where not read.

**Verdict**: `✅ ready to start`, `⚠️ look first: <each ⚠️ read, in words>`, or
`❌ recover first: <each ❌ read, in words>` (❌ wins when both). Read 11 is left out of it.

## 7. Honest limits, printed or in the man page

- **No live session is not proof of none.** A session open and waiting on its
  operator writes nothing, so a quiet claim or worktree can still be live; the
  read says "no live session matched", and ❌ in read 4 means *read the residue
  and decide*, never *it is yours to delete* (`CONCURRENCY.md`: an orphan is
  reclaimed on the evidence, not a timer; and another session's recovery is not
  yours, § *Stay in your lane*).
- **Another machine's sessions are invisible**, and a claim made there reaches
  a ref here only after a fetch.
- **A branch no live worktree holds** may belong to a live session between
  commits; read 4 lists it and the session judges.
- **A hook run between two sessions still says nothing** about its scanners' age:
  read 11 is taken at open, and only in a session that runs `ccopen`.
- **Counts from a stale ref** after `--no-fetch` are as of the last fetch.

## 8. What is not mechanised

- **Which of the principal's words govern this run**: the prompt's *This run*
  section is his, not the repo's.
- **Reading `00-APEX.md`, `README.md`, `ROADMAP.md` and the session files'
  contents.** `ccopen` names the files; reading them is the point.
- **The reflog after the last close** (a sweep row): local, noisy and
  unattributable. **Whether a dirty tree is the session's own predecessor's or
  a peer's**: the read says what proves each (a live session) and no more.
- **A cold reviewer.** The session log is on the review rules' barred list
  (`REVIEW.md` rule 2); a cold pass does not run `ccopen`, whose reads 4 and 8
  look at the record. This is a property of the prompt (a review brief never
  includes it), stated in the man page.

## 9. Changes the build made to this note

- **Test seams are `ccclose`'s, shared**: `$CCCLOSE_GH`, `$CCCLOSE_ATELIER`,
  `$CCCLOSE_PINS_TIMEOUT`. `ccopen` calls `ccclose`'s `ghReady` and `checkPin`,
  so a second set of names would only have been a second thing to keep equal.
- **Undated `[~]` lines are counted and not judged** (read 4): `cclive` reads an
  item's stamp from the first lines of its first paragraph, so a claim whose
  stamp sits further down (this item's own is the worked case) reads as
  undated, with no session or worktree named. Judging those would make most
  boards recover-first, so they print as `(+N undated, not judged)`; a claim
  matched to a live session is live whether dated or not (read 3).
- **`ccclose`'s `checkPin` takes optional extra `pins.py` arguments**, so
  `--no-fetch` can pass `--head`; and `ccclose` exports the helpers `ccopen`
  reuses, `cclive` exports `readRepo`. Their own tests still pass.
- **A worker's worktree can read as left.** A session working by absolute path
  from another directory writes a transcript whose `cwd` is not its worktree,
  and its claim may be undated, so nothing matches the worktree to it. Read 4
  then lists it, and says that no live session matched is not proof of none.
