# Repo groups: one line in the satellite says who holds its record

**Status**: draft (design only; nothing built, no check or rule changed) •
**Date**: 2026-12-14

**Review**: owed. A rule-4 design cold pass before anything is built to it,
because it sets a key every child's floor config may carry and moves where a
session looks for its queue.

Commissioned on `320/960` and `390/010`; same root as `320/660` and `320/180`.
The principal's words: *"this is worth extending atelier to govern it
properly"*. His pick, from options a session wrote, was *"Reopen 390/010"*, the
general model (membership, primary, credential users, dependencies) over the
narrow one. This draft recommends **building less than that pick**. That is ask
1, not a decision.

Example names are invented: `ops` is a primary, `ops-compose` its private
satellite, `ops-site` its public one, `acme-project` a satellite big enough to
keep its own board.

## Outcome

1. A satellite's own `.atelier-floor.json` carries one key: `"record": "ops"`.
   A public satellite writes `"record": "elsewhere"` and never the name.
2. The primary marks the board section that serves it, in that section's
   `README.md`: `<!-- satellite: ops-compose -->`.
3. A clone that cannot find the primary by name is told where it is by a local
   git setting, `hooks.atelierRecord`.
4. The board and the session log move to the primary. Code, tests, hooks and
   commit messages stay. No key means a repo keeps its own record, as today.
5. Nothing else in the general model is built, because nothing would read it.

**The problem is not the one that was filed.** The item says a satellite with
no board goes red. It does not: every machine check passes it. They also pass a
repo that has *lost* its board, in the same words (one check warns, on the commit
that deletes it and never again), and the close tool tells a
session that recorded nothing anywhere that it is ready to close. The work is to
make two silent cases speak, not to quieten a loud one.

## What the tools do today

Throwaway repos, real tools, 2026-12-14: a primary, a satellite with no board,
and a repo whose board was deleted.

| Tool | Satellite, no board | Lost its board |
|---|---|---|
| Floor, CI plane | exit 0 | exit 0 |
| `board.py --check` | ✓ *"not in scope"* | ✓ the same words |
| `sizescan` | ✓ | ✓ |
| `ccopen` | *"no queue file"*, then ✅ ready to start | the same |
| `ccclose`, only the satellite touched | record, board, claims and reviews all ➖, then ✅ **ready to close** | the same |
| `ccclose`, the primary touched too | ❌ for a claim left live or a commit not pushed there | not run |
| `harvestscan`, 30 items deleted with the folder | not run | Hook and CI: warn, 30 items, never block. CI compares the parent commit only, so the next push is silent |
| `.atelier-floor.json` with a `record` key | Accepted and ignored, so a mistyped key is silent too | not run |

### The items' claims, checked

| Claim | Now |
|---|---|
| The `board` check, close, `sizescan` and sweep assume the record is in the repo (`320/960`) | They assume it, but only the sweep acts on it: `sweep.md` healthy item 6 gives a repo with no board an **empty one**. That would hand a satellite a second queue |
| A finder queues into the target's own roadmap; the estate root is the fallback (`320/960`) | Still the text of `CONCURRENCY.md` |
| Cold reviews are unaffected (`320/960`) | Half true. `coldsweep.py` bars the record paths of the one repo it is pointed at, so a primary's are barred only if it is run there |
| Nothing enumerates who uses a credential (`390/010`) | Wrong for the estate root read here. Its credential register has a consumer field, its validator requires one on minted credentials, and its access and rotation tools print it |
| Discovery looks one level down (`320/660`) | Changed 2026-11-09: `tools/estate.py` and one setting; group folders are walked |
| A sibling path breaks in a worktree (`320/180`) | Fixed and closed 2026-11-16 |
| Children's onramps name `../atelier` (`320/660`) | Still true: 25 of the 25 read |

## The shapes compared

| | **A. The satellite says so (picked)** | **B. The primary lists its satellites** | **C. A group register in the estate root** |
|---|---|---|---|
| Where | One key in the satellite; a marker on the primary's section | A list in the primary's config | One file: repo, relation, repo |
| A CI runner holding only the satellite | Knows why there is no board | Cannot tell satellite from lost | Cannot tell |
| A public satellite | Says "elsewhere"; no name published | Nothing published | Nothing published |
| Two sources disagree | Only over *where*, and the committed key wins | The list against the repo's own files, with no tie-break a runner can see | The register against every repo |
| An adopter with no estate root | Works | Works | Nothing to write it in |
| Carries credentials, dependencies, subjects | No | No | Yes, and nothing reads them |
| Cost | Smallest | Small, and leaves the main gap open | Largest, and needs A's key as well for CI |

A wins on the second row: the check that must tell the two cases apart runs
where only the satellite exists. Also rejected: a stub `docs/ROADMAP.md`
pointing at the primary (prose a tool must parse, and the name is published),
and a submodule of the primary (it gives a deploy token that reads one repo the
whole record).

## The declaration

| Piece | Rule |
|---|---|
| `record` | One repo name, or `elsewhere`. Absent means own record. A list or an object is a config error |
| With `"visibility": "public"` | Only `elsewhere`. A name blocks, on the hook and on CI |
| `hooks.atelierRecord` | Absolute path to the primary's main checkout, read from the clone's own config, never the global one. Needed for `elsewhere`, or where the name is found twice or not at all |
| Finding the primary by name | `estate.py`'s walk: beside the main checkout, or in any group folder. Works from a worktree |
| A repo's name | Its `origin` name, else its folder name |
| The marker | On a section's `README.md`. Several sections may carry one repo, and one section several repos |
| Truth | The committed key says *who*. The local setting says only *where*; if it points at another repo, the tools stop and show both |
| Refused | A primary that is itself a satellite; a primary with no board; a public primary over a private satellite, since the record would be published |

**Only one repo checked out.** The satellite alone: the floor passes and says
who holds the record. A session there is told the queue is out of reach, so it
takes no queued work, does what it was asked, and reports the record as owed.
That is the existing *hold and flag* shape (`PROPAGATION.md` § *The route*).
The primary alone: nothing changes.

**Lost or declared.** No board and no key is a 🟡 on every run. It stays a 🟡: a
small repo may rightly have no board, and this design gives it no way to say so.
A key with a live item still in the satellite is red: two queues. Closed items
left there are history and pass.

## What each check does, per shape

| Reader | Record held by the primary | Satellite keeps its own (`acme-project`) |
|---|---|---|
| `board.py --check` | *"record held by `ops` (declared); no live item here"* ✓, or red on a live one | As today |
| `sizescan`, `pointerscan`, `reviewscan`, `harvestscan` | No change: they read what is there | As today |
| `ccopen` | Queue, sections, 🎯 count and newest logs read from the primary; ⚠️ if it is not found or no section is marked | As today |
| `ccclose` | Runs its existing checks on the primary **even if the session never touched it**; ❌ if the satellite has commits in the window and the primary has no log from this session | As today |
| Sweep, healthy item 6 | Passes a declared satellite; never seeds it a board | As today |
| Review briefs and verdicts | In the primary, beside the pointer | In the satellite |
| ADRs | Primary; those explaining public code stay with it (ask 3) | In the satellite |
| Changelog | No check reads one. Stays where outside readers expect it, else the primary (ask 3) | In the satellite |
| A cross-cutting view in the primary | Not needed: one board | Not built (ask 4) |

`ccclose`'s log check passes on *any* session's commit to the log folder in the
window. One repo rarely shows that; a log shared by six would hide a missing
record most days. It must match the session's own id, which its log carries.

## A session in a satellite

1. **Finds its queue.** `ccopen` names the primary and the marked sections.
   `board.py --for ops-compose` prints only those. This matters: in the group
   measured, the joined index would be about 109 KB against the primary's 50 KB,
   and a small satellite's is 3 KB. It also counts live items elsewhere on
   the board that name the repo. That is a word search, not a new field.
2. **Claims** in the primary, on its `main`, as today. `wt:` names the
   satellite's worktree. One repo, one push: a claim never spans two.
3. **Works** in a worktree of the satellite, through its hooks.
4. **Lands the satellite first, then closes the item** in the primary, with the
   commit it landed. A board that says done before the work is pushed is a false
   claim; the other order is only late.
5. **Logs** in the primary's `docs/sessions/`, one file however many repos.

| What fails | What is left | What shows it |
|---|---|---|
| The claim's push | Nothing started | The push, as today |
| Session dies after the claim | A stale claim; its worktree is in the satellite | `cclive` matches worktree names across repos (read in its code, not run) |
| Dies after the satellite's push, before the close | Work landed, item still `[~]` | The satellite's commit cites the item, so the recovery sweep must search that log before retaking it |
| The close's push is refused | As above, plus a local commit | `ccclose` ❌ on the primary (run: it fires) |

**What is lost:** today one commit can finish the work and close its item. Across
two repos it cannot, so "landed but still open" becomes a normal state.

**Citing.** A private satellite's commit body says `ops 120/030`, already the
habit (30 citations of another repo's item in the last 900 commits of three
private repos). A public one cites nothing; the primary's item names the public
commit instead.

**A cold reviewer** works in the satellite, whose barred record is mostly absent.
The new door is the primary. The spawn prompt names it as barred, except the
item under review, and any search of it goes through `coldsweep.py --root`.

## A public satellite with a private primary

| Guard | Stops | Measured |
|---|---|---|
| The key refuses a name when public | The name in the config, on CI too | New. Today CI passes it, having no term list |
| `leakscan` at the hook, machine-local terms | A listed name in any file | Blocks |
| `namescan` on the commit message | A listed name in a title or body | **Warns only**; titles block from 2027-05-03, bodies have no date |
| Nothing | A bare item number, or a paraphrase | Passes both. Discipline only, as `RECORD.md` says |

Lost from the public side: the plan, the session logs and the reasons in them. An
outsider sees code and commit messages, and needs an issue tracker to ask for
anything. What was already published stays published. A satellite whose owner
wants no hint of a primary at all should not use the key: `elsewhere` says there
is one.

## The rest of the general model

| Relation | Who would read it | Verdict |
|---|---|---|
| Where the record lives | Floor, open, close, sweep | **Build** |
| Membership of a working folder | `pins`, `floorfleet`, `pathscan`, `linkscan` | **Built** (`320/660`): the folder is the declaration |
| Credential consumers | Rotation and access tools, in the estate root | **Already there**. atelier keeps its one line pointing at it |
| Dependency on atelier | `pins.py` | **Built**: the pin |
| Dependency on another repo | Nothing found | **Not built** |
| Grouping by subject | Nothing beyond the folder | **Not built**. A repo may sit in two subjects; it has one record |

## Trying to break it

A throwaway prototype of the finder, over scratch repos (the refusal of a public
primary over a private satellite was not prototyped):

| Scenario | Result |
|---|---|
| Satellite renamed on the forge | Primary found, section not: ⚠️. Fix is the marker line |
| Satellite's folder renamed, or a linked worktree | Holds |
| Primary renamed on the forge | Stops and shows both names. **Every satellite's key needs an edit** |
| Primary missing (new machine, cloud, CI) | Floor passes; a session gets *"not on this machine"* |
| Primary archived | Not run. The claim's push is refused, so it is loud; each satellite needs a new home |
| Two repos naming each other, or a chain | Refused from both ends |
| One name in two group folders | Refused until the local setting picks one |
| A repo in two groups | One record holder; a list is a config error |
| An outsider's fork of a public satellite | Floor passes; learns a record exists elsewhere, not where |
| Mistyped key | 🟡 no board, none declared. Today: silent |

**Not solved:**

- A session given access to the satellite alone can neither claim nor log.
- Every session in the group commits to one primary checkout, so index conflicts
  rise. Rebuilding still resolves them.
- A review pass runs, and is billed, in the repo whose board queued it: the
  primary.
- A new item that concerns a satellite, filed in an unmarked section, is found
  only by the word search.

## Migrating a satellite that has a record

🛑 **Moving a record store in bulk needs the principal's word, per satellite,
with the list shown first.** Nothing here grants it.

The infrastructure group, measured: five satellites hold 463 items, 269 live. Of
the live ones 96 share a number with an item already in the primary, and the
largest board's live items cite their own board by bare number about 1,500 times.

| Part | Plan |
|---|---|
| Live items | Move, into a block of section numbers reserved per satellite (`020/140` becomes `520/140`), so the map is one rule and nothing clashes |
| The old file | Stays, closed, with a line naming its new number. Nothing is deleted |
| Closed items, session logs, ADRs, reviews | Stay as frozen history; old commits still resolve |
| Citations in moved items | To a moved item: the new number. To a closed one: `ops-compose 020/140` |
| Relative links in moved items | Rewritten to the satellite's commit on the forge |
| When | No live session or claim in either repo (`cclive`); one commit per repo, primary first |
| Proof | A script rebuilds each old file from the new one and the map; on any mismatch nothing is written |
| Public satellite | Items move by hand, read one by one |

## The build, in order

| # | Slice | Files | Size | Proves alone |
|---|---|---|---|---|
| 1 | The key, the finder, and the check that tells declared from lost (🟡) | a new `record.py` in `tools/`; `floor.py`, `board.py`, their tests; `tools/README.md`, `REPO-STANDARD.md` | M | A lost board speaks. Useful with no satellite at all |
| 2 | Open: queue, sections, 🎯 and logs from the primary; `board.py --for` | `ccopen`, `board.py`, tests, man page | M | A satellite session finds its queue |
| 3 | Close: the primary always checked; the log matched to the session | `ccclose`, tests, man page | M | The false "ready to close" is gone |
| 4 | The rules: where work and record land, claim and close order, citing, the reviewer's bar, the sweep's exemption | `CONCURRENCY.md`, `RECORD.md`, `REVIEW.md`, `PROPAGATION.md`, `sweep.md`, `adopt-prompt.md`, the child template | S–M | Needs its own cold pass |
| 5 | Pilot in **one** small private satellite, by hand (13 items, 7 live) | That child and its primary | S | The whole loop, for two weeks |
| 6 | The move tool with its proof | a new `recordmove.py` in `tools/`, tests | M–L | Dry run on the largest board |
| 7 | Review passes whose subject is in a satellite | `skills/review/*`, `ccfleet` | S–M | Only when one is first owed |

The finder is Python, and the Node instruments call it, as `ccclose` already
calls `board.py`: one module. Slices 1 to 3 change nothing for a repo without the
key, apart from slice 1's 🟡 and slice 3's stricter log match. One child of
twenty-five would show that 🟡 today, and it is archived.

## Asks for the principal

1. **Build only the record part?** You picked the full model: who shares what
   key, what depends on what, which repos belong together. **Recommended: build
   where the record lives, and stop there.** Your key register already lists who
   uses each key, folders already group repos, and nothing would read a list of
   dependencies, so it would go stale unseen. *What you lose:* no one place shows
   every group, and you cannot ask "what breaks if I change this repo". *If you
   want it anyway:* a register in your private estate repo, one small piece of
   work plus keeping it true.
2. **What moves when a repo hands over its record?** **Recommended: open work
   moves; finished work and old session logs stay where they are, untouched.**
   *Moving everything* gives one complete history but rewrites thousands of
   references. *Moving nothing* is free and leaves you two lists until the old
   one drains. Either way you see the list first, starting with one small repo.
3. **What stays with the code?** You described the main repo as holding the
   changelog and decisions too. **Recommended: yes, with two exceptions.** A
   repo that ships something to other people keeps its changelog, and a public
   repo keeps the decisions that explain its public code. Without them, outsiders
   see what changed and never why. With them, two kinds of record stay split.
4. **The long client project with its own board?** **Recommended: build nothing
   yet.** It works today, because a repo with its own board is the normal case.
   What is missing is one view across both, and no such split exists to design it
   against. *What you lose by waiting:* until then you would ask each repo
   separately.
