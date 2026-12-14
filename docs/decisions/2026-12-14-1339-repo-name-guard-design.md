# A guard for private repo names: judge the reference, not the word

**Status**: draft (design only; nothing built, wired or switched on; the policy
question in § 10 is Mike's and is not decided) •
**Date**: 2026-12-14

**Review**: owed before the guard blocks anything. It would stop commits in
every public repo, and its failure is silent by nature (§ 8).

Commissioned on `320/950`, whose item holds Mike's words of 2026-12-05. Covers
`030/070`, so one guard is built and not two. This file carries counts and
classes only: no private repo is named, no offending line is quoted or located,
and every example name is invented.

## 1. Verdict

| Question | Answer |
|---|---|
| Is the problem real? | Yes. About three quarters of the raw word matches name a private repo, and a third of those lines also say something about its state or security. |
| Were ordinary words the bulk of the count? | No. They are 3% of private-name lines. But they are what would make a plain word list unusable on prose, so the guard must still tell them apart. |
| Can a machine tell "this names a private repo"? | **Yes**: 99.5% precision, 93% recall on files it was not tuned on. Fit to block. |
| Can a machine tell "this name sits beside a weakness"? | **No**: 52% precision, 67% recall at best. Fit to warn, never to block. |
| What follows? | A guard can hold *"do not name a private repo here"*. It cannot hold today's rule, *"you may name it, but not beside its state"*. Which rule atelier wants is § 10. |
| Where does it live? | In `leakscan`, as one new rule, with the name logic in one support module. `namescan` gets it free, because it already reads through leakscan's engine. |

## 2. The audit

2,071 tracked files, read against the live list of 36 repos on the account
(visibility from GitHub the same day). 1,762 whole-word hits on 1,257 lines. The
item's "about 1,150" was the same kind of raw count.

By line. A line with both a private and a public name is counted as private.

| Area | a. ordinary word | b. public repo | c. private, neutral | d1. beside security, client or secret | d2. beside a finding, failure or state |
|---|---|---|---|---|---|
| Doctrine, decisions, README | 1 | 15 | 40 | 0 | 5 |
| Board | 6 | 121 | 121 | 18 | 80 |
| Session logs | 7 | 80 | 281 | 43 | 110 |
| Reviews | 13 | 30 | 129 | 20 | 27 |
| Tools | 2 | 29 | 13 | 0 | 1 |
| Instruments | 0 | 1 | 22 | 0 | 0 |
| Other | 4 | 6 | 23 | 3 | 6 |
| **Total** | **33** | **282** | **629** | **84** | **229** |

**How sure.** All 975 private-name lines (a, c and d) were read one by one in
context; nothing was sampled. The public-only lines were classed by the list,
not read. A second reader, blind to the first, labelled 130 random lines:

| Question | Agreement |
|---|---|
| Is this a reference to a repo at all? | 129 of 130 |
| Which class (a, c or d)? | 117 of 130, kappa about 0.78 |

Twelve of the 13 disagreements were c against d. So the a and b columns are
firm, and the c/d split is good to about one line in ten. That figure matters
to the design: careful readers disagree on harm, so no word rule will settle it.

**Where the names sit now.** Of the 942 lines that do reference a private repo:

| Surface | Lines | Note |
|---|---|---|
| Records (sessions, reviews, decisions, changelog, generated index) | 737 | history, kept |
| Closed board items | 97 | history, kept |
| Open board items | 53 | 31 of them are joins |
| Live doctrine, tools, instruments, README | 55 | 50 name only the origin repo, the one the doctrine was extracted from |

The origin repo alone is 547 of the 942 lines, and 150 of the 313 joins.

**It is already slowing.** Commits whose added lines name a private repo, by the
strict rule of § 3:

| Month (2026) | Commits naming one | Of |
|---|---|---|
| July | 171 | 699 |
| August | 55 | 355 |
| September | 10 | 181 |
| October | 5 | 463 |
| November | 26 | 1,180 |
| December to date | 5 | 286 |

## 3. Telling a reference from a word

Two kinds of name, judged differently. The list marks which is which, from the
system dictionary plus a hand override.

- **Distinct name** (`acme-ops`): any whole-word match is a reference. Case,
  `-`/`_`/joined spelling, macrons and zero-width characters are folded first.
  A spaced spelling counts only in title case; folding it freely made a
  two-word name match an everyday phrase 35 times in this tree.
- **Word name** (a repo called, say, `garden`): needs evidence.

| Tier | Word name counts when | Use |
|---|---|---|
| **Strict** | exact lower case **and** a cue on the line: `../garden/`, `owner/garden`, a URL, `garden.git`, a slug or worktree name around it, a code span, a possessive, a board id after it (`garden 020/100`), "the garden repo/session/board", or another repo name listed beside it | may block |
| **Loose** | anything except clear ordinary use (a verb, "a garden", a plural, a compound) | warns only |

**Measured.** Files were split in half by hash. The rule was tuned on misses in
the dev half and scored on the test half. One weakness: the author had already
read every line while labelling, so the test half is unseen by the tuning, not
by the person.

| Test half, by line | Precision | Recall |
|---|---|---|
| Plain word list, asked "is it harm?" (whole tree) | 0.32 | 1.00 |
| **Strict, all names** | **0.995** (429 right, 2 false) | **0.931** (32 missed) |
| Strict, distinct names | 1.00 | 1.00 |
| Strict, word names | 0.986 | 0.81 |
| Loose, all names | 0.993 | 0.993 |
| Loose, word names | 0.982 | 0.982 |

That precision belongs to this corpus, where a word name usually *is* the repo.
Two harder tests:

| Test | Strict | Loose |
|---|---|---|
| Outside text: 496 uses of word names in 25,488 unrelated documents, none a reference | 67 false hits, on 143 lines counting every name on the line | 114 hits, 184 lines |
| The same, without one name that is also another vendor's product | 3 of 33 | 31 of 33 |
| Every commit since 2026-11-09 that the strict rule would have stopped, read by hand | 27 of 29 right | not measured |

So the loose tier must never block, and a name shared with a product needs a
`shared` flag in the list: for it only a path, URL or the word "repo" counts.

## 4. The join check (`030/070`), folded in

The same "is it a reference" test, then finding, secret, client or failure
vocabulary near the name. On all 975 lines:

| Window | Precision | Recall |
|---|---|---|
| Same line | 0.52 | 0.47 |
| Same sentence | 0.52 | 0.67 |
| 250 characters each side | 0.39 | 0.92 |

It does fire on the records commits of all three dates `030/070` lists. It is
also wrong about half the time, and no window is good at both. The licence for
a sentence like *"acme-ops had its pin bumped"* against *"acme-ops fails its
scan"* is its meaning, which is outside what a scanner reads, so `GUARDS.md`'s
evidence-window rule allows a warning and not a block.

If the name itself is blocked, the join check matters only for names that are
allowed through (§ 10, the origin repo).

## 5. The list of names

| Question | Answer |
|---|---|
| Where | One generated file on the machine, outside every repo, beside the leak scanner's term list. Never committed. |
| Holds | name, visibility, former names, flags (`word`, `shared`, `never`), date fetched |
| Built from | `gh repo list`, plus checkouts found by `estate.py`, so a local-only repo is not missed |
| Visibility unknown or unreadable | treated as private |
| `.atelier-floor.json` as the source? | No. 13 of 33 folders declare no visibility. |
| Offline or stale | uses the last list and prints its age; past 14 days (a proposal, not measured) it warns on every run |
| No list, in the hook | an error, as `--require-terms` is today |
| No list, on CI | prints "repo names: not judged here". Never "clean". |
| Hashes in the repo, so CI could check? | Rejected. Names are short and guessable, so a hash list is the name list. |
| A CI secret? | Rejected. leakscan holds no terms on CI by design, and a push has published before CI runs. |
| A repo turns public | the next refresh stops flagging it |
| A repo turns private | new text is flagged; text already there is not, since only added lines are read |
| A repo is renamed | the old name stays as a former name. The list cannot learn one from GitHub, so it is added by hand. |
| `never` flag | for a name that gives away a client by itself; no exception or marker passes it |

The term list stays as it is. Adding every private name to it was the option
Mike refused, and the numbers agree with him: as a test of harm it is right one
time in three.

## 6. Where it runs

| Plane | By | Today | With this |
|---|---|---|---|
| Staged text, including a filed board item | `leakscan`, hook | not seen | strict blocks, loose and join warn |
| Commit subject and branch | `namescan`, commit-msg hook | runs, but its list has no repo names | strict blocks, under that tool's own warn-until date |
| Commit body | `namescan`, commit-msg hook | same | warns only, as that tool does for every body finding |
| PR title | `namescan`, CI | same | not judged: CI has no list, and the title is already public. Slice 4 covers it. |
| PR title, body and comments, before they publish | nothing | **open** | a separate slice: a check on the text of `gh pr create`, `edit` and `comment` before it runs |
| Whole tree | on request only | n/a | a count, never a failure |
| CI | none | n/a | says "not judged here" |

The PR body is the largest open surface: of 169 pull requests, 15 bodies name a
private repo, against 1 title and 2 branches. Commit subjects have had none
since October; bodies have had 3.

Only repos that declare themselves public run the rule. Public children get it
by calling the floor, as with every other rule.

**Home.** `tools/reponames.py` loads the list and answers "is this a
reference?". It has no floor entry of its own. `leakscan.scan_lines` calls it
as the rule `repo-name`. Not `namescan`: that tool reads names *of* things
(branches, titles) and has no view of text. The rule is called `repo-name` and
not "private-repo", and its finding is redacted, because an allow-marker or a
CI log saying "this is private" would itself disclose.

## 7. On a hit

| Hit | First 30 days | After |
|---|---|---|
| Strict | warn, with the fix in the message: write "a private child", or an invented name | **block** |
| Loose | warn | warn |
| Join | warn | warn |
| `never` name | block | block |

- **What it stops.** 36 of 1,929 commits since October, about 2%, 30 of them
  naming something other than the origin repo. Commonest: citing a private
  repo's board item, a session's messaging name used as an example, a file
  whose own name holds a repo name, and a name inside a quote of Mike's words.
- **The way past.** `leakscan:allow:repo-name: <reason>` on the line, as for
  every leakscan rule. Reasons are counted; more than one commit in fifty
  using it (a proposal, not measured) means the rule is wrong, and it goes
  back to the board.
- **His quoted words.** A quote is verbatim or not used. The name becomes a
  visible editor's bracket, *"[a private child]"*, never a silent change.
- **A tension.** leakscan "gains no advisory form" (EI6). The loose and join
  tiers are advisory. They are new reports that never blocked, not a blocking
  rule weakened, but this needs saying in the review and not assuming.

**The five declared fields** (`GUARDS.md` § *What every check declares*):

| Field | Value |
|---|---|
| Rule served | `RECORD.md` § *The record is public*; `PROPAGATION.md` § *The route* rule 2 |
| Grounding and replay | `320/950` and the three breaches on `030/070`; replayed, all fire |
| Purpose gap | it sees a name, not a description that fits only one repo |
| Evidence window | strict: inside (the cue is on the line). Loose and join: outside, so warn only |
| Posture | forbids the act, at a cost of about 2% of commits |

Threat model: an honest session that forgets, holding a list of findings in its
head. Not someone trying to hide a name.

## 8. What gets past it

Each was tried against the prototype, or counted in the tree.

| Case | Result |
|---|---|
| Relative path, URL, `owner/name.git`, report branch, worktree, session messaging name, name inside a slug | caught |
| `_`, joined or title-case spelling of a distinct name; macron spelling; zero-width character inside it | caught |
| Verb, "-ing" form, name inside a longer word | correctly ignored |
| Word name with no cue ("garden fails its scan") | **strict misses**, loose warns |
| Word name in an upper-case variable (`GARDEN_ROOT`) | **missed** by both |
| A name split across two lines | **missed** |
| A former name nobody recorded | **missed**. One renamed repo's old name is on 73 lines today, outside the counts in § 2. |
| The name of a product inside a private repo | **missed** unless added as a former name; 198 lines for one such name |
| A description only one repo fits | **missed**, and no scanner can catch it |
| A fork or a stranger's repo with the same name | false hit; use the marker |
| "The garden is old", meaning a real garden | **false hit** in the strict tier |
| Another vendor's product in a code span | false hit unless flagged `shared` |
| A commit made on a machine with no list | the hook errors; a hook skipped on purpose passes |

**The worst failure** is silent: a name the list lacks publishes, and a push
cannot be recalled. Neither tests nor normal use would show it, because a miss
looks like a clean commit. Two things narrow it: the age and size of the list
are printed on every run, and a monthly whole-tree count uses the loose tier.

## 9. Left to build

| Slice | Size | Needs |
|---|---|---|
| 1. `reponames.py`, the list generator, the `leakscan` rule (warn only), `namescan` pass-through, tests from invented names, docs | one session, about 300 lines with tests | his answer to § 10 |
| 2. Swap the names on live surfaces | half a session | the same answer |
| 3. Cold review, then blocking on | one review | 30 days of warnings read |
| 4. PR title, body and comment check | half a session | slice 1 |

The prototype was scratch and is not kept: it was measured against real names.
Slice 1 re-measures against this table before it lands.

## 10. The question for Mike

**May atelier, which is public, name your private repos?**

*What the rule is now.* Yes, as long as the name does not sit beside a weakness,
a client, or what state the repo is in; then it must say "a private child".
Its present form came from options you picked on 8 and 9 November, before you
had seen these counts. Your 5 December words read as though plain naming is itself the
problem, so this asks you afresh.

*What cannot be changed.* Names already published stay published. They are in
the history of a public repo, and rewriting the current files does not recall
them. 834 of the 942 lines are past records, which we keep by rule. So this is
about what gets written from now on, plus up to 108 lines in live files and
open board items.

| | What it means | What you get | What it costs |
|---|---|---|---|
| **A. Keep today's rule** | Names are fine, names beside a weakness are not. | No change to how anyone writes. | A tool can only warn. It is wrong about half the time and misses a third. The same kind of rule failed three times in July, and it would lean on care again. |
| **B. Stop naming them, with one exception** (recommended) | Nothing new in the public repo names a private repo. It says "a private child", and the detail goes in the private repo. The exception is the one repo the rules were first drawn from, which the README already names: it may be cited as the source of a rule, never beside its condition. | A tool can enforce it and be right about 99 times in 100. Live files and open board items get cleaned. | About 2 commits in 100 get stopped and reworded. Someone reading a public record later must look in the private one to learn which repo it was. For the one exception, a name beside a weakness is still only warned about. |
| **C. Stop naming them, no exception** | As B, and the citations of that one repo are rewritten too. | The simplest rule, with nothing left to judgement. | The rules lose the visible proof of where they came from. Little secrecy is gained, since the README history already says it. |

**Recommendation: B.** It is the only option that keeps the doctrine's sources
visible and can also be enforced by a tool you could trust. If you pick B or C,
past records are left alone, and only live files and open board items are
cleaned.
