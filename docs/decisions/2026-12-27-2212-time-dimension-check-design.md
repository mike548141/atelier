# A check for the time dimension: measured, and not worth building now

**Status**: draft (design only; nothing built. The two questions at the end are
the principal's) • **Date**: 2026-12-27

**Review**: not warranted — it recommends building nothing, so no rule, gate or
permission changes and nothing is built to it. If the principal chooses to
build, a design pass is owed first.

- **Commitment:** a decision to leave things as they are. `PRINCIPLES.md` §9
  still binds every repo.
- **Worst failure:** the count below is wrong, and undated data goes on unseen
  in a repo it called fine.
- **Why the floor misses it:** the floor would not see that. What catches it is
  the owner's own check, or a person asking the data a question it cannot
  answer. Either is a miss to record, and *What would reopen this* counts them.

Commissioned on `115/070`. Repos are described by class and count only.

## The problem

`PRINCIPLES.md` §9 says data carries the time dimension its domain implies. Two
clocks matter: **world time**, when a thing was true, and **record time**, when
we learned it or last confirmed it. Nothing checks this in any repo.
`datescan` reads dates in prose, and passes a record that has none.

`080/010` left the retrofits untracked on purpose: if the child repos turned out
to miss the rule, that would be the evidence for a check. This is that count.

## The measurement

Taken 2026-12-27 UTC, read-only, on the local checkouts of the 25 repos that
carry `.atelier-floor.json`, without fetching first. They track 2,486 JSON, YAML
and CSV-like files. None tracks an SQL schema file; four code files create
tables.

| What the file is | Files | Should a check ask it for dates? |
|---|---|---|
| Dated raw snapshots (exports, backups, evidence) | 1,648 | No. Kept as received (`CONVENTIONS.md` rule 3) |
| Records about the world | 282 | **Yes** |
| Config, desired state, secrets | 266 | No |
| Fixtures, examples, templates | 159 | No |
| Generated or imported copies | 96 | No |
| Lookup tables and matching rules | 35 | A person has to say |

No lock file turned up. **So 11% of the files are in scope**, in seven repos.
Two of those repos hold 241 of the 282.

The 282 record files, by the clocks their field names show:

| Record time only | Both | World time only | Neither |
|---|---|---|---|
| 223 | 35 | 6 | 18, of which 6 hold a date whose name does not say which clock |

**A naive rule is wrong most of the time.** The rule tried: *a file with a list
of three or more records must have a field for each clock*.

| | It fires on | Of those, records about the world |
|---|---|---|
| Without snapshots (815 files read) | 399 | 111 (28%) |
| With snapshots (estimated from a sample of 60) | about 840 | 13% |

So 72% of its findings are on files it should never have asked, or 87% with
snapshots. I then read what the 111 hold. **Ten have a real gap**, about one
finding in 40. Six of the ten do carry dates, but in a note or a source line and
not in a field. The rest have the clock they need, or say it another way: a
law's commencement in a sentence, or a venue whose opening date nobody knows.

**The owners already check this.** In three repos the owner's own validator
requires a date on the records. Those validators cover at least 217 of the 282
files (77%). One of them also checks that events are in order and that a
reopening follows a closure, which a shared check could not know. It was written
the day §9 was. One of the three runs only by hand.

**How sure.** One reader classed the files, by folder and file name, and judged
the 111 from their field names with a look inside where those did not settle it.
Nobody checked that reading. "Has a clock" means at least one record has it, not
every record. 23 files outside the snapshots could not be read, all but one of
them config or fixtures.

**To run it again.** List `git ls-files` for `.json .jsonl .ndjson .yaml .yml
.csv .tsv .sql`. Class each by path, by hand. Parse each, and take the first 400
entries of any list. A *list of records* is three or more mappings that share a
key, in a list or as the values of a mapping. A *clock* is a field whose value
is an ISO date and whose name is in one of two sets: world (`since until from
start end opened closed effective commenced expires eol issued published
created` and similar) or record (`verified checked accessed read fetched
retrieved captured recorded as_of as_at updated last_seen` and similar). `date`,
`when`, `at` and `taken` count as neither. The hand classing names private
paths, so it is not kept here.

## Why a field name is not enough

About 90 different field names hold dates in the 282 files, and a name does not
fix the clock. `added` is record time in one repo and world time in another.
`from` is a start date in one file and an email address in the next. `captured`
is the moment of a photo or the day of a reading. A guess cannot work, so the
repo would have to declare it.

## The design, if it is wanted

**What a file must declare.** A list in the repo's own `.atelier-floor.json`. A
file nobody lists is never read.

```json
"time": {
  "data/venues/*.json": {
    "each": "$",
    "world": "opened",
    "record": "verified",
    "why": "readers ask if a place was open on a date, and how old this is"
  },
  "data/photos.json": {
    "each": "$.photos[]",
    "world": "taken",
    "record": {"none": "the photo is the record; nobody re-confirms it"}
  }
}
```

`each` says where one record is. Each clock is a field name, or `none` with a
reason, which is what §9 asks of data that needs only one.

**What it checks.** Every record in a listed file has each declared field, and
the value is an ISO date or the word `unknown`. An empty value is reported,
because §9 says unknown is not none. A listed path that matches no file is
reported too. It never asks for a confidence score, since confidence is worked
out from the source (`115/020`).

**What it cannot see.** Data nobody listed, which is the worst gap: it prints
the number of listed files, but cannot say what is missing. Also whether the
date is true, whether the right clocks were chosen, a date left in a note, data
outside git (databases, app stores), and history lost when a value is
overwritten.

**Warn first.** It would warn on both planes and change no exit code. Blocking
would need three things: a repo with every listed record clean, a probe of all
the children, and the principal's word with a date. Even then it should block
only on records the commit adds, so old gaps never stop unrelated work
(`GUARDS.md` § *Adoption*).

**The five declared fields** (`GUARDS.md` § *What every check declares*):

| Field | Value |
|---|---|
| Rule served | `docs/method/PRINCIPLES.md` § 9. Data modelling — every fact carries its time dimension |
| Grounding and replay | One incident: the venue guide §9 describes, whose records had no world time. Replay: a made-up venue list with `opened` missing must be flagged. Unmet until built |
| Purpose gap | Whether the declared clocks are the ones people will ask about |
| Evidence window | Hook: the staged copy of each listed file. CI: the tracked file. What licenses a missing clock is what the data is for, which is outside the file; the declaration brings it in, so *outside-widened* |
| Posture | Cheap-failure: the undated record still lands, and the cost is that its date may not be recoverable later |

It protects a later reader from an honest writer who forgot. It assumes one
writer, and reads the staged copy so another session's unsaved edit cannot
trip it.

## The choices weighed

| Choice | For | Against |
|---|---|---|
| **Build nothing** (recommended) | Owners already check at least 77% of the files, with better rules. One recorded incident, fixed the day the rule was written | The other files rest on care |
| Declared list, as above | No false alarms on config. Makes an owner say which clocks apply | To write the declaration you must read the data and choose its clocks, and that reading is what finds the gap. After that it only catches a forgotten field |
| Guess from field names | Nothing to declare | Wrong 72% to 87% of the time |
| Each owner adds a check of its own | Knows its own data. The floor's `local` slot already runs such a check | Not uniform. Already happening |
| Flag a yes/no field with no date beside it | Aims at §9's clearest fault | Not measured here. Needs the same declaration |

`PROPAGATION.md` § *When a rule keeps breaking* owes a check only where its
value beats its cost. Here the cost is a new config key in every repo that holds
data, a reader for three file formats, and one more floor check. The value is
ten files, and a one-off reading has already found them.

## What to do instead

1. Each of the ten goes to the board of the repo that owns it. The fix is the
   owner's (§9, *Scope*).
2. A repo that wants a guard writes its own and runs it through `local`.

**What would reopen this:** two more recorded cases, in any repo, of a question
the data could not answer because a date was never kept. Together with the venue
guide that makes three, the count at which the house acts on a pattern.

## Questions for the principal

1. **Shall we leave this rule without an automatic check for now?** Recommended:
   yes. The repos that hold most of the data already check their own.
2. **If you would rather have the check, may it only ever warn until you name a
   date for it to block?** Recommended: yes.
