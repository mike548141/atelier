# Cold pass — the repo-groups design: one key in a satellite says which repo holds its record (`320/960`, `390/010`) (`160/2220`)

**Status: QUEUED 2026-12-20 UTC — briefed, not run. Waiting on the principal's approval of the
review tier (Fable); no pass, no review-tier model and no cold read has been started.**
Briefed 2026-12-20 UTC by a headless brief-writer (this brief-writer, transcript id `0b3ce229`,
Opus 5.5), started by a fleet health sweep.
**Board:** `docs/roadmap/160-doctrine-review-owed/2220-rule-4-cold-pass-queued-repo-groups-design.md`

**Pass type:** design cold pass, per `docs/method/REVIEW.md` rule 4 and § *Review the design, not
only the build*, as the pointer asks, before any slice is built. Nothing is built, and that is no
reason to shrink the verdict: a key every satellite's committed floor config would carry, and a
rule that work and record land in two different repos, are doctrine by function (rule 3).
**Tier:** Fable, the newest version, checked at selection by whoever takes the pass. A session
that cannot run on it stops (rule 4).
**Finding prefix:** `GR` (no use under `docs/reviews/` or `docs/roadmap/` when this brief was
written); confirm it is still free and say so in the verdict.
**Sequencing:** the design ends on four asks for the principal. They are on the board as questions
12 to 15 of `docs/roadmap/420-when-to-ask-mike-commissioned/070-the-questions-queue-run-4817-left-for-the-principal.md`,
unanswered at HEAD `4cec6f8f`. A pass can run on the draft either way; if answers have landed by
the time you run, read them as phase-2 material and say whether they change any finding.
**Size of this pass:** medium to large. A 276-line design with no code, but it rests on a dry run
of six tools over throwaway repos (re-runnable, below), on readings of about a dozen tools and
method files, and on measurements of private repos that this public pass cannot re-run.

**Why it earns a review.** It is a design others will build to (seven slices, three of them
changes to the session open and close instruments every session runs) and a decision that
forecloses alternatives (two other shapes rejected; less built than the principal picked). The
worst failures are silent: a public satellite publishes the name of its private primary; or a
session's record lands in neither repo while the close says it is ready; or a satellite and its
primary both keep a live queue and work is taken twice. Nothing is built, so no test or floor
check reads the design; its faults would first show in a live group, after records had moved.

## Spawn provenance

- **Author of the work under review:** queue run `4817868d` (Opus 5.5 orchestrating an Opus 5.5
  worker, per the pointer), which wrote the design, queued this pass and neither briefs nor takes
  it. Read the delta commits' trailers with
  `git log -1 --format='%(trailers:key=Co-Authored-By,valueonly)' <sha>`, which prints the
  trailer and no other part of the body.
- **Who wrote this brief:** this brief-writer (transcript id `0b3ce229`, Opus 5.5), a headless
  session a fleet health sweep started in this repo's worktree. It wrote no part of the delta.
  **Off-tier for review, disclosed: the brief-writer forms no finding and writes no severity**,
  ran no review, used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** this brief-writer (`0b3ce229`); queue run
  `4817868d` and everything it started or instructed; the session that started this
  brief-writer (below).
- Started by: 5ec7b52c
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its launch
  prompt (the item number, the method, landing steps, where the held sibling goes, and the
  pointer's first line, quoted as the words that make the review owed). It carried no framing of
  the design beyond that. No author session contacted it.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (path placeholders in this public repo).
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch prompt; `CLAUDE.md`; the review skill's `brief.md`; `REVIEW.md` § *Whether work earns a
  review at all*, rule 2 and the opening of § *Review the design*; **the pointer `160/2220`
  whole; the intent items `320/960` and `390/010` whole, including the author's 2026-12-14 notes
  on each (what the dry run corrected, and the three bar answers)**; **the message bodies of
  `7e6f3e6b` and `77b6b868`** (printed by a `git show --stat` before the brief-writer knew to
  avoid it); the subject, stat and diff of `7aa2b450` through `coldsweep` (never its body); the
  design whole at HEAD; the line for it in `docs/decisions/README.md`; questions 12 to 15 and
  the head of `420/070`; `skills/fleet/sweep.md` § *What healthy means here*; the docstring of
  `tools/harvestscan.py` and its fingerprinting code; the `--help` of `floor.py`, `board.py`,
  `sizescan.py`, `harvestscan.py`, `ccopen` and `ccclose`; `cclive` output; the brief-writer's
  own runs of the re-run lines below; and, for house form, the `160/2210` fleet brief and the head
  of the board-states design brief. Its harness also loaded user-level instruction files holding
  private context this brief does not carry. Everything evaluative it formed is in the held
  sibling.

## The acceptance test

Judge the work against what it was asked to do, not against the author's account.

- **The ask (`320/960`, a hand-up from a private child on 2026-11-28; quoted here because the
  item is barred below).** The principal's words: *"this is worth extending atelier to govern it
  properly"*. What the filing records him as wanting: in a group of coupled repos one repo is the
  **primary** and holds the record for the whole group (board, session logs, changelog,
  decisions); the others are **satellites** that keep only what a machine or a deploy needs
  (code, config, their own tests and hooks), separate only where that earns its keep. *"Code
  stays split by trust domain; the record is joined."* His example of why a satellite stays
  separate: a deploy tool that clones one repo of compose files keeps that repo apart, so its
  token reads nothing else.
- **Two use cases, by class:** an operator's infrastructure group (a primary and five
  satellites, one of them public, each with its own board and log today; facts stranded between
  repos for weeks); and a long-running client engagement where a satellite may be big enough to
  keep its own board, with the primary holding the cross-cutting view. The filing left open which
  shape each case wants.
- **His pick, 2026-11-27** (from options a filing session wrote; an answer, not a ruling):
  *"Reopen 390/010"*. The option he picked read: *"atelier models repo groups by subject in
  general (membership, primary, credential users, dependencies), with record location as one
  part. One coherent model, but about 2–3× the design work and a bigger cold review, so it lands
  later. It reverses an answer you approved on 2026-11-09."* He picked it over the recommended
  narrow option (record location only).
- **What the filing said the house would need** (candidates, none chosen): a declared setting in
  a satellite naming its primary, read by every check; the *work lands* rule restated for the
  pair; a way for a primary's items to name their satellite; a migration path for satellites with
  records, with bulk moves a floor stop; the visibility rule for a public satellite with a private
  primary.
- **The house frame:** `docs/method/00-APEX.md`; `CONCURRENCY.md` § *Work lands in the repo it
  changes* and its claim and recovery rules; `RECORD.md` (§ *The session log*, § *The record is
  public*); `PROPAGATION.md` § *The route* (hold and flag) and § *The same route between any two
  repos*; `docs/build/REPO-STANDARD.md`; `AUTONOMY.md` § *Always confirm* (bulk moves of a record
  store).

## What the work is

The pointer names its delta as the path `docs/decisions/2026-12-14-1331-repo-groups-design.md`,
from the commit that adds it up to and including the commit that lands the pointer. Resolved by
the brief-writer:

- **`7aa2b450`** — `decisions: design how a satellite repo names who holds its record`. Adds the
  design (276 lines) and its line in `docs/decisions/README.md`.
- **`7e6f3e6b`** — `board: the repo-groups design waits on its review and four answers`. Lands
  the pointer. Board files only; it does not touch the design.
- **After the pointer: `77b6b868`** — `decisions: correct the repo-groups dry run on a deleted
  board`. Changes the design's *harvestscan* row and its summary sentence (5 lines), and the
  intent item. It is a later change to the same subject, so it is in scope: review the design as
  it stands at HEAD. No other commit touches the design at HEAD `4cec6f8f`; re-run
  `git log --oneline 7aa2b450..HEAD -- docs/decisions/2026-12-14-1331-repo-groups-design.md` and
  say in your scope line what you met.

First confirm your tree holds the delta, then read it body-free:

```
git merge-base --is-ancestor 77b6b868 HEAD; echo "77b6b868 exit=$?"
python3 tools/coldsweep.py --root . --commit 7aa2b450
python3 tools/coldsweep.py --root . --commit 77b6b868 \
  --path docs/decisions/2026-12-14-1331-repo-groups-design.md
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). Then read the design whole at HEAD; its text is the delta, and reading it is never
barred.

## The claims the design makes

Extracted from the design, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

1. **The filed problem is the wrong one.** A satellite with no board does not go red: every
   machine check passes it, and passes a repo that lost its board in the same words. Only
   `harvestscan` warns, on the commit that deletes the board, never after; `ccclose` tells a
   session that recorded nothing that it is ready to close; only the fleet sweep acts on a
   missing board, by seeding an empty one.
2. **Shape A wins** over B (the primary lists its satellites) and C (a group register in the
   estate root) because only A lets a CI runner holding the satellite alone tell declared from
   lost. A stub `ROADMAP.md` and a submodule are rejected too.
3. **The declaration:** `record` is one repo name or `elsewhere`; absent means own record; a list
   or object is a config error; a public repo may write only `elsewhere`, and a name blocks on the
   hook and on CI.
4. **Truth is split:** the committed key says *who*; a clone-local git setting,
   `hooks.atelierRecord`, says only *where*, never read from global config; if they disagree the
   tools stop and show both.
5. **Refused configurations:** a primary that is itself a satellite; a primary with no board; a
   public primary over a private satellite.
6. **Keyless repos are unchanged** apart from slice 1's 🟡 (no board, no key) and slice 3's
   stricter log match; the no-board 🟡 stays a 🟡 permanently, since the design gives a small repo
   no way to say it rightly has no board.
7. **A session in a satellite** finds its queue through `ccopen` and `board.py --for`, claims in
   the primary, works in the satellite, lands the satellite first and then closes the item in the
   primary, and logs once in the primary. "Landed but still open" becomes a normal state, and the
   recovery sweep must search the satellite's log.
8. **`ccclose`'s log check** today passes on any session's commit to the log folder in the window,
   and must match the session's own id once a log is shared.
9. **Cold reviews:** `coldsweep.py` bars only the record of the repo it is pointed at, so a
   primary's record must be barred by name and searched through `coldsweep.py --root`.
10. **Public satellite with a private primary:** `elsewhere` publishes no name; `leakscan` blocks
    a listed name; `namescan` only warns on commit messages; a bare item number or a paraphrase
    passes everything (discipline only).
11. **The rest of the general model:** membership is already declared by group folders
    (`320/660`); credential consumers are already recorded in the estate root's register;
    dependency on atelier is the pin; dependencies between repos and subject groups are not
    built because nothing would read them. Building less than the principal picked is ask 1, not
    a decision.
12. **Migration** of a satellite that has a record is lossless: live items move into a reserved
    block of section numbers, the old file stays closed with a forward line, history stays, a
    proof script rebuilds each old file before anything is written, and each satellite's move
    needs the principal's word with the list shown first.
13. **The build order** (seven slices) has slice 1 useful alone; slices 1 to 3 change nothing for
    a keyless repo beyond claim 6; slice 4 (the rules) needs its own cold pass.
14. **Measured figures** (private repos, see *Not run* below): 463 items, 269 live in five
    satellites; 96 number clashes; about 1,500 bare citations; 30 cross-repo citations in 900
    commits; 25 of 25 children's onramps name `../atelier`; one child of 25 would show slice 1's
    🟡, and it is archived; a joined index of about 109 KB against 50 KB.

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it. For a design the
probe is a re-run of its dry run where one exists, a read of the tool's code where it claims a
behaviour, and otherwise a concrete scenario walked through the design as a session would read
it (a private satellite, a public satellite, the keeps-its-own client case, a fresh machine, a CI
runner, an outsider's fork).

- **A1.** The two silent cases are real and are the work: re-run the dry run (below) and the
  `ccclose` rows; a row that does not reproduce changes what the design is for.
- **A2.** B and C genuinely cannot tell a declared satellite from a lost board on a runner that
  holds only the satellite, and A can; and nothing simpler (a one-line marker file, a
  `REPO-STANDARD.md` exemption, a floor-config flag meaning only "no board here, by design")
  would close both silent cases at less cost.
- **A3.** `elsewhere` in a public repo is a safe disclosure, and the rule "a name blocks when
  public" can be enforced on CI, which has no term list: any value but `elsewhere` blocks, and no
  other committed file in the public satellite (onramp, CI workflow, README, commit trailers)
  will need to name the primary for the tools to work.
- **A4.** The split of truth between a committed key and a clone-local setting is unambiguous and
  safe: a satellite renamed or moved, a primary renamed on the forge, two clones of one name,
  a worktree, and a hostile or stale local setting all end in a stop the session can read, never
  in a record written to the wrong repo. Check the setting's name against the house's other
  git-config settings for the same kind of thing.
- **A5.** A two-repo, non-atomic close is safe in the order given: satellite first, then the
  primary. Walk each failure row of the design's table against `CONCURRENCY.md`'s claim, stale
  claim and recovery rules, and ask whether the recovery sweep and `cclive` as built can find
  "landed but still open" without the satellite checked out.
- **A6.** A session given the satellite alone can do useful work under *hold and flag* without
  taking queued work twice or losing its record, and that is coherent with `ccclose` and the
  close's "ready" verdict.
- **A7.** "Nothing would read it" is true for dependencies between repos and for subject groups,
  and a sound reason to build less than the principal picked; and the design presents that as an
  ask with its cost, not as a decision already taken.
- **A8.** A no-board 🟡 that can never be silenced is acceptable on every run in every keyless
  repo without a board, and will not train sessions to ignore it.
- **A9.** The refusals (claim 5) are detectable from where the check runs; in particular, a
  public primary over a private satellite, which was not prototyped, can be seen by a check that
  runs in either repo alone.
- **A10.** Moving the record cuts no reader the house relies on: a public satellite's outsiders,
  a changelog reader, a reviewer of a public satellite's code, `reviewscan` and `pointerscan`
  (which "read what is there"), and the fleet sweep's healthy items other than item 6.
- **A11.** The migration plan is lossless and stays inside the bulk-move floor stop: the reserved
  number block, the forward line, rewritten relative links, and the proof script together let any
  old citation be resolved, with nothing deleted.
- **A12.** The slice order is right: tools before rules (slice 4 after 1 to 3), one small pilot
  before the move tool, and slice 1 truly useful in a repo with no satellite.

## Scope

The widest the work admits: the ask and the principal's pick, the problem restatement, the three
shapes and the two rejected mechanisms, the declaration, each reader's planned behaviour, the
satellite session's flow and its failure table, the public-satellite guards, the rest of the
general model, the migration plan, the build order and the four asks (whether each is put fairly,
with what is lost). The lenses organise it; they do not bound it. Anything not named a non-goal
is in scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** building or prototyping any slice; the principal's answers to the four asks (judge
whether each ask is fairly put, not which answer is right); the private repos the design measured,
which are outside this tree; `320/660` and `320/180`, beyond whether the design reads their
outcome correctly.

## The four lenses

1. **Approach & assumptions.** Is "two silent cases" the right restatement of the filed problem,
   and does the design still serve the principal's stated want (record joined, code split by
   trust domain) for both use cases? Is a declared key the right lever, or does a record that
   lives in another repo need something the floor can see from both sides? Is cutting the general
   model down to record location honest to his pick, and is the cut well grounded? Work A1–A12.
2. **Correctness & quality.** Work claims 1–14 against the tools as built and the method as
   written. Where the design describes a tool's behaviour (`board.py`, `sizescan`,
   `harvestscan`, `coldsweep.py`, `estate.py`, `ccopen`, `ccclose`, `cclive`, `namescan`,
   `leakscan`, the sweep's healthy item 6), read the code or re-run it; "read in its code, not
   run" in the design is a claim to re-drive where you can. Check internal consistency: the
   failure table against the flow; the per-shape reader table against the declaration; the
   *Not solved* list against the outcome.
3. **Completeness / harvest.** Every place in the house that assumes a repo keeps its own record
   and would read or break on the key: start with `docs/build/REPO-STANDARD.md`,
   `CONCURRENCY.md`, `RECORD.md`, `REVIEW.md`, `PROPAGATION.md`, `skills/fleet/sweep.md`,
   `skills/review/*`, `docs/build/templates/`, `tools/floor.py`, `tools/board.py`,
   `tools/coldsweep.py`, `tools/estate.py`, `instruments/ccopen`, `instruments/ccclose`,
   `instruments/cclive`. Start from this sweep and widen it:

   ```
   python3 tools/coldsweep.py --root . --also-exclude docs/roadmap/160-doctrine-review-owed \
     --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/960-a-primary-repo-cannot-hold-the-record-for-satellite-repos.md \
     --also-exclude docs/roadmap/390-repo-relationships-beyond-the-tree-mike-comm/010-consumer-and-subject-cluster-relationships-have-no-model.md \
     "own roadmap|docs/sessions|no board|record store|satellite|primary repo"
   ```
4. **Security & privacy**, mandatory. Design altitude: what a public satellite discloses about a
   private primary through the key, its onramp, its CI, its commit messages and cited numbers;
   whether `hooks.atelierRecord` (a path in local git config that tools follow and run checks
   against) can be pointed somewhere harmful; whether the finder's folder walk can be fooled into
   choosing a lookalike repo; the rejected submodule's token reasoning; and the reviewer bar on a
   second repo's record. Read the likely vectors off the open catalogues, not from memory (OWASP
   Top 10 2021 A01 *Broken Access Control*, A04 *Insecure Design*, A05 *Security
   Misconfiguration*; ASVS V1 architecture). Privacy of the text: the design names no real repo,
   person, host or client beyond `docs/PERSONAL-DATA.md`'s closed list (its example names are
   invented, it says). `/security-review` cannot reach this delta: it is markdown, which the
   scanner's own exclusions bar, so a clean pass is empty by definition; say so in one line
   rather than run it for show.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The design's *What the tools do today* table is a recorded proof, and its
later correction (`77b6b868`) shows one row has already been wrong once. The brief-writer ran
each line below once, on 2026-12-20 UTC, at HEAD `4cec6f8f`, from the worktree root, with
Python 3.14.6 and a machine load near 10 on 12 cores (the checklist line after this brief was
written); its results are in the held sibling. Read exit codes explicitly.

**The dry run.** Save this script in your scratchpad (not in the tree) and run it as
`nice -n 10 bash <scratchpad>/dryrun.sh . <scratchpad>/rg` from your worktree root. It builds a
primary with a 30-item board, a satellite with no board and a `"record": "ops"` key, and a repo
whose board is deleted, then runs the floor's CI plane, `board.py --check`, `sizescan --check`,
`harvestscan` (hook plane on the staged deletion, CI plane on the deleting commit, and CI plane
again one commit later) and `ccopen --no-fetch` on each.

```
#!/bin/bash
# Throwaway re-run of the repo-groups design's "What the tools do today" table.
# Usage: dryrun.sh <atelier-worktree> <empty-scratch-dir>
set -u
A=$(cd "$1" && pwd); S=$2; mkdir -p "$S"; cd "$S" || exit 2
g() { git -C "$1" -c user.name=t -c user.email=t "${@:2}"; }
mk() { rm -rf "$1"; mkdir -p "$1"; git -C "$1" init -q -b main
  printf '{\n  "licence": "Apache-2.0",\n  "visibility": "private",\n  "docs": "docs"%b\n}\n' "${2:-}" > "$1/.atelier-floor.json"
  echo "# $1" > "$1/README.md"; cp "$A/LICENSE" "$1/LICENSE"; }
board() { mkdir -p "$1/docs/roadmap/010-work"; echo "# Board" > "$1/docs/roadmap/README.md"
  echo "# Work" > "$1/docs/roadmap/010-work/README.md"
  W=(alpha bravo charlie delta echo foxtrot golf hotel india juliet kilo lima metro november oscar papa quebec romeo sierra tango uniform victor whiskey xray yankee zulu amber cobalt indigo saffron)
  for i in $(seq 1 30); do n=$(printf '%03d' $i); w=${W[$((i-1))]}
    printf -- '- [ ] **Item %s: rebuild the %s %sgateway relay.**\n      The %s %sbridge wants %sflange calibration, %sharness rewiring, %scoupling torque and %smanifold pressure tested.\n' "$n" "$w" "$w" "$w" "$w" "$w" "$w" "$w" "$w" > "$1/docs/roadmap/010-work/$n-item.md"; done
  python3 "$A/tools/board.py" --rebuild --root "$1" >/dev/null; }
mk ops; board ops; g ops add -A; g ops commit -qm init
mk ops-compose ',\n  "record": "ops"'; g ops-compose add -A; g ops-compose commit -qm init
mk lost; board lost; g lost add -A; g lost commit -qm init
g lost rm -rq docs/roadmap docs/ROADMAP.md
run() { echo "--- $1 :: ${*:2}"; ( cd "$1" && "${@:2}" ) 2>&1 | sed -n '1,2p;$p'; echo "exit=${PIPESTATUS[0]}"; }
echo "=== lost: hook plane on the staged deletion"
run lost python3 "$A/tools/harvestscan.py" --root . --staged
g lost commit -qm "drop board"
for r in ops-compose lost; do
  echo "=== $r"
  run $r python3 "$A/tools/floor.py" --plane ci --root . --tools "$A/tools"
  run $r python3 "$A/tools/board.py" --check --root .
  run $r python3 "$A/tools/sizescan.py" --root . --check
  run $r python3 "$A/tools/harvestscan.py" --root . --against HEAD~1
  run $r "$A/instruments/ccopen" --root . --no-fetch
done
echo "=== lost: one more commit, then the CI plane's parent comparison again"
echo x >> lost/README.md; g lost commit -qam "next push"
run lost python3 "$A/tools/harvestscan.py" --root . --against HEAD~1
```

Two notes on building it, both met by the brief-writer: `harvestscan` skips an item with fewer
than eight distinctive words, and reads a continuation line only at the board's six-space indent,
so thinner fake items make it report clean for the wrong reason; and `ccopen`'s verdict depends
on the scratch repo having an onramp and on machine load, so compare its board and queue lines
with the design's row, and say what you varied.

**The `ccclose` rows.** The brief-writer did not re-run them end to end: they need a session that
touched only the satellite. Re-drive them read-only, either by reading `instruments/ccclose`'s
record, board, claims and review checks for a repo with no `docs/sessions/` or `docs/roadmap/`,
or by running `instruments/ccclose --root <scratch satellite> --session <your own session id>`
and reading the satellite's own rows (the overall verdict will also count whatever else your
session touched). Claim 8 (any session's log commit passes) is a code read: name the lines.

**The floor and the checklist:**

```
git merge-base --is-ancestor 77b6b868 HEAD; echo "77b6b868 exit=$?"
nice -n 10 python3 tools/floor.py --plane ci --root .; echo "exit=$?"
nice -n 10 python3 tools/checklist.py --root . \
  --brief docs/reviews/2026-12-20-1556-repo-groups-design-cold.md; echo "exit=$?"
```

The last line is the reviewer's checklist: work through what it prints. It carries no `--commit`
because the subject is a design, not a landing.

**Live reads:** none needed. **Not run, and not to be run in this pass:** any read of a private
repo or of the estate root. The design's figures in claim 14, its reading of the estate root's
credential register (claim 11), and its count of children's onramps all come from there, and this
pass's record is public. Weigh them as unverified, say in the verdict which conclusions rest on
them, and leave any recount to the principal: he may grant a read-only one that reports numbers
only.

## House rules for this run

- **Live systems:** none. Everything is local files and git, read-only outside your worktree and
  scratchpad. The dry run writes only under the scratch directory you give it.
- **Never print a secret** or any personal data.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file.
  Other sessions may be live on this machine: touch nothing outside your worktree and
  scratchpad.
- One heavy process at a time, foreground, niced.
- This pass is pending while you run it: anything you write to the session log, the pointer or
  a commit subject before phase 2 names the sibling by file only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo
  is PUBLIC: quote no secret, email address, private repo name or path, and name no child,
  provider account, host or client. The design's example names (`ops`, `ops-compose`,
  `ops-site`, `acme-project`) are invented; use them.
- The pass applies nothing. This is self-authored doctrine by function (rule 4): the findings are
  the principal's to decide, after the plain-language account the apex requires. Write that
  account into the verdict, and keep it apart from his four asks: a finding may bear on an ask,
  but it does not answer one.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order; the log is
on rule 2's barred list.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's phase-1 findings are committed -->

Rule 2 bars until phase 2: `docs/sessions/`, `docs/roadmap/990-done-before-the-split/`, every
prior verdict in `docs/reviews/`, the message bodies of `7aa2b450`, `7e6f3e6b` and `77b6b868`,
every item under `docs/roadmap/160-doctrine-review-owed/` beyond its title (this pass's pointer
included), and the two intent items whole, since each carries the author's account (what the dry
run corrected, and the bar answers):

- `docs/roadmap/320-child-filed-findings-via-pointing-up/960-a-primary-repo-cannot-hold-the-record-for-satellite-repos.md`
- `docs/roadmap/390-repo-relationships-beyond-the-tree-mike-comm/010-consumer-and-subject-cluster-relationships-have-no-model.md`

The parts of the ask this brief needs are quoted above. `320/660` and `420/070` are not barred:
the first is a separate item the design cites, the second holds the four asks as questions. The
held sibling, `atelier--2026-12-20-1556-repo-groups-design-cold.deferred.md`, is kept outside the
tree and released to you once your findings are committed. The design's own text is the delta,
and reading it is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/320-child-filed-findings-via-pointing-up/960-a-primary-repo-cannot-hold-the-record-for-satellite-repos.md \
  --also-exclude docs/roadmap/390-repo-relationships-beyond-the-tree-mike-comm/010-consumer-and-subject-cluster-relationships-have-no-model.md \
  "record|satellite|primary|elsewhere|atelierRecord"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the delta is in your tree (`merge-base`, above), pin your HEAD, run the re-run lines.
2. Phase 1: name your load-bearing assumptions, work the four lenses and V1–V7, and write your
   findings, numbered `GR1`…, each with its evidence and a counselled fix, below a divider in
   this file. Commit them. That commit is the point after which deferred material may be read.
3. Phase 2: open the barred items, then the released sibling, and any answers the principal has
   given to questions 12 to 15 of `420/070`. Reconcile: say for each seeded question whether your
   findings already answer it, and add any finding the reconcile surfaces as formed at reconcile.
   Fold the sibling below the verdict, verbatim.
4. Close with **Sound**, **Sound with findings** or **Not ready to use** (`REVIEW.md`
   § *The lifecycle* step 3). Record your method beside the findings: what you examined, in
   what order, for which check, each with its exact command or file and line and its result,
   and what you left out and why. Every finding here is on doctrine by function, so none is
   applied by the pass or the author: they are the principal's to decide.
