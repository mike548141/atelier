# tools/ — atelier's mechanical controls

<!-- indexscan:maps dir=. match=*.py exclude=test_*.py -->

Doctrine informs; a *check* enforces. These are the checks. Zero third-party
dependencies — run them with the system `python3`.

**A scanner's `--selftest` prints one verdict line and nothing else**
(`320/690`). It proves the engine against deliberate fixtures, whose findings
are not the floor's. The shared form, which 13 of the 22 registry scanners
print and `test_selftest_quiet.py` pins for eight of them, is `selftest OK —
<scanner>` on a pass; a failure prints `selftest FAILED — <scanner>` and then
what it captured, each line prefixed `selftest (<scanner>):`. The other nine
still print exactly one line on a pass, in an older form: `selftest OK` with no
name (`secretscan`, `leakscan`, `linkscan`, `indexscan`, `licenscan`),
`<scanner> selftest: OK` (`reviewscan`, `publishscan`) and `<scanner> selftest:
ok (0 failure(s))` (`harvestscan`, `pointerscan`). Counted 2026-11-27; moving
those nine to the shared form is not done. So a CI log never holds a fixture's
`✗ <scanner>: N finding(s)` beside a real one.

## What these scans cannot see (read this before trusting a clean run)

A clean scan means **"no known shape matched"**, not "safe to publish". Per
EVIDENCE §14, an instrument states what it dropped — this is the triad's
standing residual, the classes each scan *structurally* cannot catch:

- **All three** scan line-by-line and text-only: anything **split across
  lines** (a concatenated secret, a PEM body pasted without its header, a
  folded YAML scalar) and anything inside a **binary container** (docx, PDF,
  sqlite, images) is invisible as text. A file with a NUL byte in its first
  8 KiB is not read as text (`secretscan` and `conflictscan` skip it; `leakscan`
  gates it as a binary); a NUL later in a file does not stop it being read.
  `leakscan` also gates a PDF that has no such byte, and reads it as text too.
- **leakscan** matches literal terms and NZ-tuned structural shapes: a
  **paraphrased** personal fact ("the dog", "the house we bought last year"),
  a term not on the machine-local list, or a non-NZ address/phone shape sails
  through. The term list is only as good as its curation. One address form is
  skipped on purpose: a three-digit number and `.0.0.0` straight after a browser's
  name and a slash (`Chrome/120.0.0.0`) is read as the browser's version, so a
  network written that way is missed. Each skip is counted on the `suppressed:`
  line (`N ipv4 match(es) read as a browser version`).
- **secretscan** no longer trades single-case hex away entirely — since E6b
  (2026-08-06) a **hex-encoded token outside a secret-named assignment** is
  REPORTED as an advisory finding rather than passing in silence. It still does
  not *block* on one, so the residual is now about response rather than
  blindness. Still uncaught in either tier: a novel vendor format that is
  neither assignment-anchored nor high-entropy-mixed-class, a literal secret
  that *begins* like an indirection (`$uperS3cret…` reads as `$VAR`), and a
  context-free credential shorter than 32 characters.
- **licenscan** sees SPDX-tagged headers and metadata declarations only: a
  vendored file carrying the **traditional prose licence header** with no
  `SPDX-License-Identifier` tag — the commonest real-world copyleft shape — is
  invisible. Dual-licence (`A OR B`) and `LicenseRef-` ids degrade to an
  *unknown-declaration* advisory: reported and counted, never a silent pass,
  but exit 0, so it does not block. A legitimately
  bundled copyleft component (the NOTICE case) **will block**; the
  allow-marker/ignore hatch, reason recorded, is the sanctioned way to say
  "bundled, not relicensed".

**conflictscan** is anchored-line-based, so a conflict marker without its own
line — one folded mid-paragraph, or split by a hard line-wrap — is invisible,
same residual as the triad above. Its `--staged` (hook) mode reads only the
**added lines** of the staged diff, matching `secretscan`'s/`leakscan`'s own
hot-path shape: a marker that predates this scanner's adoption, or one that
enters a file by some route other than `git commit` on this machine, is not
in that diff and is caught only by the CI plane's whole-tree pass.

**linkscan** (a doc-integrity check, not a leak scan) is line-based too: it reads
inline `[text](path)` links and Markdown (ATX `#` + setext underline) headings
only. **Reference-style links** (`[text][ref]` + a `[ref]: …` definition), links
inside raw **HTML**, and a link whose `](…)` **spans two lines** are invisible to
it — as is any anchor slug where atelier's simplified slugger diverges from
GitHub's full CommonMark render (an exotic heading). Anchors minted by raw HTML
(`<a id=…>`, `<h2>`) aren't seen either, so a valid link into one **false
positives** (one `linkscan:allow` fixes it); the same goes for a link-shaped
example inside an **indented (4-space) code block**, which linkscan reads as
live text (GitHub renders it as code — fixing that would risk missing real
links in indented list items, the worse trade). It never touches the network,
so it says nothing about whether an external URL is alive.

Where the replacement path is **computable**, linkscan prints it (`↳ did you
mean: ../../tools/x.py`). Two cases qualify, both requiring a *unique* answer:
the path resolves from the **repository root** — the commonest break by far, a
root-relative path written inside a file two levels down — or exactly **one**
file in the tree carries that basename, the moved-or-renamed case. Two
candidates means guessing which, so it stays silent; a confident wrong
suggestion costs more than none. Suggestions are **advisory text only**: they
never change a verdict or an exit code, and nothing is rewritten for you.

**sizescan** (a hygiene check, not a safety scan) gates on **relocatable cold
content** — a completed `[x]` item on a checkbox-worklog file, whose fix is a
lossless move to the history store — and on live state in an archive store. It
has **no size check**: a file is never reported for its length (Mike's ruling,
2026-10-05; the old length advisory was removed 2026-10-16). Cost is
size × read-frequency, so the enemy is cold content sitting on the hot path,
never fulsomeness: a roadmap that is long purely from a genuine list of *open*
items is not mentioned at all. The judgement of whether a long all-open file is
hiding resolved narrative is detected by nothing: no tool and no scheduled
review looks for it, and keeping it out is the writing session's discipline.

**board** (a records-hygiene check, board-store ADR 2026-08-15) guards the one
derived file the split board keeps: `ROADMAP.md` is generated from the per-item
files under `docs/roadmap/`, and a commit whose index is stale against them
fails with the remedy printed (`board.py --rebuild`; after a merge conflict on
the index, rebuilding *is* the resolution). CI checks the worktree against
itself, since a CI checkout already *is* the committed tree. The hook checks the
**staged plane** instead (`--staged`; harvestscan's HV4 shape, reused rather
than reinvented): it builds the wanted index from the item files as staged and
compares it against `ROADMAP.md` as staged, so it answers "does what's about to
be committed already agree with itself", never "does the working directory agree
with itself". That catches, at the hook and not only on CI, an index rebuilt on
disk but never `git add`ed, and a rebuild that read a sibling's **unstaged**
item edit off the worktree and baked it into the committed index (BS1,
2026-08-15; `010/020`). A sibling's **staged** line is this commit's content
whoever staged it, so `git diff --cached` before the commit is the check for
that. `--rebuild --from-index` regenerates from the same staged plane, so a
claimer at a dirty primary checkout (`CONCURRENCY.md` § Claiming work) never
absorbs a sibling's unstaged line; it is the remedy the hook prints on a
staged-plane failure. The docstring of `tools/board.py` is canonical for the
mechanism and its live residuals. The index opens with a summary table of
sections (open, claimed, `🎯` and `⏳` counts) and lists only unfinished items
beneath it; a section with nothing owed keeps its table row alone (`010/210`).
It never writes `[x]`, so sizescan's cold-content gate cannot fire on a
generated line.
A repo with no `docs/roadmap/` directory (worktree plane) or none tracked in
the index (staged plane) is out of scope and passes saying so.
Every string the generator writes into the index has to be true in a repo that
is **not** this one — children call the floor's tools and never vendor them, so
the rebuild instruction is resolved per root (repo-relative here, the hook's
own resolution order in a child, never an absolute path) and the banner names
no path at all. The index passes `wrapscan` and `pathscan` unscoped, with no
ignore file: an item line ends in its store path and the renderer keeps every
space of it inside 85 columns. `test_board.py` and `--selftest` run the real
`wrapscan` over generated output to hold that. Stated residual: an item whose
state line carries a sibling scanner's allow-marker (`datescan:allow`, …) and
no `wrapscan:allow` projects the marker onto its index line, and `wrapscan`
exempts marker padding only when the text before the marker fits in 85
columns, which the path seldom allows. Add `wrapscan:allow: <reason>` to the
source marker (`<!-- datescan:allow: r; wrapscan:allow: r -->`); it travels
with the rest. A child may instead scope `wrapscan` off the index. Whether a
generated marker should exempt a file from the prose gates fleet-wide is a
floor-policy question the board does not decide (board item `010/070`).
Run with no `--root`, `board` uses the git toplevel of the current directory,
so a run from a subdirectory finds the board.

The archive section (`990-done-before-the-split`, `archivecut`'s) is history: a
done item in it is neither listed nor counted, so a `⏳` its old board left on a
`[x]` line does not show as review-queued (`010/280` item 4). Done items
elsewhere that still carry a `⏳` are counted and listed as before.

Each index line is projected from the item's **logical first paragraph** (board
`010/170`): the state line plus the indented lines that continue it, up to a
blank line, an unindented line or a line that opens a new block. A bold title
that wraps renders whole and a `(claimed …)` fragment wrapped onto line two
shows; flags still read the state line alone, and a code span is read across the
joined paragraph, so an odd backtick pairs with one on a later line. Until
2026-11-18 `--check` also accepted an index in the previous first-line form;
that grace is removed (`010/190`) and the old form is stale like any other
mismatch. `--check` always prints a `board advisory: N finding(s)` line, which
`floor.py` reads into its summary: 1 while a dated notice is printed (until
2027-01-31, an index built under the older glyph reading), otherwise 0.

**reviewscan** (a records-hygiene check) proves only **presence**: a decision
record carries *a* review line. Whether "not warranted" was the honest call —
or a queued pointer was ever taken — is exactly the judgement a validator
can't make; the review practice owns it. Roadmap sections aren't scanned at
all (deliberate — see the tool's docstring), so a design entry there rests on
convention alone.

**publishscan** judges the **path, never the contents** — the one scanner here
that does. It cannot tell you a tracked `.env` is empty or a tracked allowlist
is harmless; it says the file should not be in the repo at all. It is a
denylist, so it knows only the shapes it was taught, and it deliberately
*allows* the guard declarations (`.atelier-floor.json`, the `.<scanner>ignore`
files) that also map where the defences are weak — they must travel for the
floor to run, so that exposure is accepted and mitigated by requiring a stated
reason for every exemption, not by hiding the files.

**Bounded memory, and what each bound costs** (`020/370`, `020/380`; table
`160/370` BL4). Every guard reads a file in fixed-size pieces, so no one file
or tree can push its memory past a constant. How each does it, and what the
bound gives up:

| Tool | Mechanism | Constant | What is counted, what is lost |
|---|---|---|---|
| `secretscan`, `leakscan`, `conflictscan` | an over-long line read in overlapping windows; findings held capped | 4 MiB window, 64 KiB overlap; 50,000 findings | nothing dropped: a token in the overlap is listed once; past the cap a finding is counted, not listed (`secretscan` still names the place of a blocking one). `leakscan` ends a line wherever `splitlines()` does, lone CR included, so a line-scoped marker stays on its line (`160/640` BP2); `secretscan` and `conflictscan` still split on LF alone |
| `linkscan`, `pathscan`, `reviewscan` | the same windows, smaller | 256 KiB window, 4 KiB overlap | a link or path whose syntax straddles one cut, or is longer than the overlap, can be missed; a link inside the overlap is listed once (`160/370` BL3). `linkscan` and `pathscan` end a line wherever `splitlines()` does (lone CR included), so only a 256 KiB stretch with no line end at all is windowed; `linkscan` carries code-span state across windows; both clip a held finding's text to 512 characters (`160/640` BP1 to BP4) |
| `datescan`, `spellscan`, `wrapscan`, `stampscan`, `sizescan` | an over-long line truncated | 8 KiB per line | the tail past 8 KiB is not read; each counts it as `over-long line(s) scanned truncated` (`sizescan` does not: its patterns sit at line start). `datescan` and `wrapscan` also fail closed: a content line past the cap is a finding (`over-long-line`, or a wrap finding), exempted by a marker in the read part or an ignore glob (`160/370` BL1); `spellscan` and `stampscan` only count it |
| `licenscan` | a file truncated | 8 MiB per file | the rest of the file is not read, counted as `file(s) over 8 MiB scanned truncated` |
| `pins`, `floorfleet`, `signfleet` | a child's config file refused over a cap | 2 MiB per file | the file is not read; each warns |

A new scanner ships bounded the same way: it reuses `filewalk` and one of the
readers above, and carries a `BoundedMemory` test class built on
`memprobe.py`.

The scans are the mechanical floor, not the whole boundary: the human
pre-publish scrub (and the review practice) owns the residual above.

## `--root` and path arguments — one root, and it means one thing

Almost every scan takes `--root <repo>` plus an optional list of paths. **A
relative path argument resolves against `--root`, never against your current
directory** (since 2026-08-23, roadmap `010/110`). So from atelier:

```sh
python3 tools/wrapscan.py --root ~/code/child docs/method   # child's docs
python3 tools/wrapscan.py --root ~/code/child               # the whole child
```

Before that fix the target resolved against **cwd** while everything else the
run depends on — the `.<scanner>ignore` lookup, the repo-relative anchors, the
`docs/` default — resolved against `--root`, so the run read one repo's file
under another repo's rules and said nothing about it. That shape lost a child
session a full round of readings. Two consequences worth knowing:

- **`--root repo repo` now means `repo/repo`** and exits 2. Say `--root repo`
  (or `--root repo .`) instead. Exiting loudly on a path that is not there is
  the design — a scan covering nothing must never read as a clean pass.
- **An absolute target is taken as given**, `--root` or not. Naming a path in
  full is an explicit act; only the silent mis-resolution was the defect.

## Supply chain — zero-dep *is* the control, and its residual

These tools take **zero third-party dependencies** (stdlib Python, and Node's
built-in `node:test` for `instruments/`), and that is a deliberate
**supply-chain control**, not merely a convenience: a dependency you do not have
is a dependency that cannot ship a vulnerability into the build
(`method/PRINCIPLES.md` §8, *design out the work* — depending on nothing designs
out the whole class of dependency-vulnerability screening). It is the reason this
repo runs no SCA scanner, no Dependabot, no lockfile audit: there is almost
nothing to screen. **"Almost"** is the honest word — the control shrinks the
surface to near-zero, it does not zero it, and the residual is named here rather
than pretended away:

- **CI actions are SHA-pinned, not tag-pinned.** The floor and CI workflows
  consume a few third-party GitHub Actions (`actions/checkout`,
  `actions/setup-python`, `actions/setup-node`). A version *tag* (`@v5`) is
  mutable — its owner can repoint it at new code — so every such action is pinned
  to a **full commit SHA** with the tag kept as a trailing comment
  (`@<sha> # v5`), in `.github/workflows/ci.yml` and in the child
  `docs/build/templates/workflows/` a child copies. A pin is bumped
  deliberately, re-resolving the SHA (`gh api repos/<owner>/<repo>/git/ref/tags/<tag>`
  — checking `.object.type` first: an **annotated** tag returns a *tag object*,
  not a commit, so dereference it
  (`gh api repos/<owner>/<repo>/git/tags/<sha> --jq .object.sha`, or
  `git ls-remote --tags <url> '<tag>^{}'`) before pinning;
  a moved tag can no longer ship code into a trusted build silently. (Grounded:
  the 2026-07-22 security-canon gap map; SC3, 2026-07-23.)
- **The toolchain is a trusted, unpinned dependency — stated, not hidden.** The
  scanners still trust the runner's `python3`, `node`, `git`, and `gh`, the OS,
  and the runner image itself. These are dependencies even though no manifest
  lists them; the floor pins the *actions* but not the interpreter builds
  (`setup-python`/`setup-node` request a version line, not a SHA of the
  toolchain). That is an accepted residual for a zero-dep doctrine repo, named
  here so it is a known limit rather than an invisible one.
- **No SBOM / artefact signing yet — deferred with a stated trigger.** There is
  no software bill of materials at rest and no release-artefact signing; both are
  deferred to the first published *artefact* (`method/SIGNING.md`, layer 2 — the
  trigger is a package or binary someone else installs). Until an artefact
  exists there is nothing to bill or sign, and standing the machinery up would be
  ceremony.
- **Scanner distribution to children is decided — fetch at CI.** A child's CI
  floor checks atelier out beside the repo and runs these scanners from that
  checkout (`docs/build/templates/workflows/floor.yml` — one source, no
  vendored copy); the per-clone hook covers the local clone. (SC2 sweep,
  2026-07-23 — the earlier "deferred call" wording predated floor.yml.)
- **Child CI trusts `atelier@main` for scanner code — by design.** The floor
  template fetches the scanners at floating `main` (newest detection is
  safest — rationale in floor.yml's header) while the *trust list* and
  doctrine are read at the child's pinned SHA. Detection floats, trust roots
  pin — the asymmetry is deliberate, named here where the residuals live
  (SC5, 2026-07-23). Stated at strength: the float is also a standing grant —
  a write to atelier's `main` runs code in every child's floor job, bounded
  by the job's `contents: read` permissions and no step secrets; a child
  wanting the opposite trade pins `ref:` exactly as the trust list pins
  (SCA1, 2026-07-23).

## `leakscan.py` — catch the shape of personal/estate data before it is committed

A repo holds personal data only for a purpose, with every exception recorded
(`docs/build/REPO-STANDARD.md` § Personal data); a public repo holds only a
closed list its principal has granted (atelier's is `docs/PERSONAL-DATA.md`).
`leakscan` is the machine behind that rule, so a leak fails the commit instead of
reaching the remote. It reads shapes and listed terms, not purpose, and an
allow-marker on a line is not a grant of an exception.

### Two layers (why the scanner itself leaks nothing)

| Layer | Where it lives | What it catches |
|---|---|---|
| **Structural patterns** | in `leakscan.py` (shareable) | the *shape* of sensitive data — emails, IPv4/IPv6, MACs, private-key headers, AWS keys, JWTs, NZ address/phone shapes, coordinates. Names no real value. **Always runs.** |
| **Literal terms** | `~/.claude/leakscan-terms.txt` (**machine-local, never in a repo**) | the actual names, addresses, medications, device IDs, deal figures of one estate. This list *is* the leak if committed, so it stays outside every repo. |

If no local list is found, the scan runs structural-only and **says so loudly** —
partial cover, never silently weaker. For automation that only reads exit codes,
loud isn't enough: pass **`--require-terms`** on a hook/CI line that *expects*
full cover and the scan fails closed (exit 2) when the list is absent, instead
of reporting a degraded pass a script can't tell from a full one. A list that is
there but loads **no terms** (a zero-byte file, comments only) is the same
partial cover: under `--require-terms` it is exit 2 too; without the flag it
degrades with a warning naming the file, and the pass line says "structural
only". A list that exists but cannot be read (a directory, a mode-000 file) is
exit 2 with a remedy, never a traceback. A set-but-empty `--terms ""` or
`$ATELIER_LEAKSCAN_TERMS=` is refused under `--require-terms` and means "not
set" without it. The CI form passes no `--require-terms`, so none of this
reddens a child's CI.

### Usage

```sh
python3 tools/leakscan.py                 # scan the whole repo
python3 tools/leakscan.py --staged        # scan only staged additions (the hook)
python3 tools/leakscan.py path/to/file    # scan specific paths
python3 tools/leakscan.py --json          # machine-readable, for CI/composition
python3 tools/leakscan.py --binary-entries  # print .leakscanbinaries lines to review (G3)
python3 tools/leakscan.py --selftest      # prove the engine on this box
```

Exit codes follow the shared contract (`report.py`, below): `0` includes report-only
findings, and `1` blocks the commit.

### Three verdicts, two exit codes (020/040)

A scan that found nothing and a scan that found things and excused every one both
exit `0`, and they are opposite states, so the headline says which:

| Verdict | Human headline | Exit |
|---|---|---|
| `clean` | `✓ leakscan clean (structural + local).` | 0 |
| `accepted` | `✓ leakscan all accepted — nothing live; excused, not absent: 35 by allow-marker, 7 file(s) by .leakscanignore (…).` | 0 |
| `blocked` | `✗ leakscan: N finding(s) — commit blocked.` | 1 |

`--json` carries `"verdict"` (those three strings) and `"accepted"` (the count behind
it: allow-markers, ignored files and manifest binaries, summed) beside `clean`, which
keeps its meaning: `true` when nothing blocks, so `clean: true` with `verdict:
"accepted"` is a pass that excused something. A consumer that wants the honest
reading gates on `verdict`; one that gates on `clean` or the exit code sees no change.
`accepted` counts what a repo wrote down to excuse (markers, `.leakscanignore` globs,
`.leakscanbinaries` entries). Rules turned off report as advisory, and files a walk
did not open say so on the coverage line; neither makes a run `accepted`. The wording
and the `verdict()` helper live in `report.py` (`accepted_head`, `verdict`,
and the one-call forms `pass_head` and `verdict_fields`).

Adopted by leakscan and by `secretscan`, `pathscan`, `datescan`, `linkscan`, `spellscan`, `sizescan`,
`licenscan`, `conflictscan`, `wrapscan`, `indexscan`, `publishscan`, `stampscan`, `blockscan`, `pointerscan` and
`reviewscan`. The others keep their two-state line. What each
counts as accepted, always something the repo wrote down:

| Scanner | Counted as accepted |
|---|---|
| secretscan, pathscan, datescan, linkscan, spellscan, conflictscan, wrapscan | allow-markers, ignore-file globs |
| licenscan | declarations excused by a marker, ignore-file globs |
| sizescan | `sizescan:allow` headers on archive stores, ignore-file globs |
| indexscan | allow-markers, ignore-file globs, an index's own `exclude=` and `before=` |
| publishscan | tracked never-publish paths a `.publishscanignore` glob exempts (it has no line marker) |
| stampscan, blockscan | blocks or comparisons an allow-marker skipped (stampscan also ignore-file globs) |
| pointerscan | items or files a `pointerscan:allow` marker exempted (including a bar finding's `pointerscan:allow:grammar:`) |
| reviewscan | decision records a `reviewscan:allow` marker exempted (a brief's `reviewscan:allow:deferral:` is not in its tally, so not counted) |

Never counted: a scanner's own built-in exclusions (`pathscan`'s record files, `secretscan`'s public-key
fingerprint, public-key-line and published-URL carve-outs, `spellscan`'s allowlist, `sizescan`'s
store-directory roadmaps), rules switched off, inert markers, and coverage gaps (pruned or truncated
files). Where a scan runs `--warn` (or `sizescan` without `--check`, or `pointerscan` without `--block`, which is
advisory), a live finding is `blocked` in the verdict while the exit stays 0. A `reviewscan` run that
matched no decision record prints `not in scope`, or `read none of` when it found only numbered ones, never `clean`, and its verdict is `clean` (nothing blocks,
nothing excused; `checked` is empty and the coverage line says what it read). `licenscan`'s glob count is the scan's own and counts a hit once per
walk of the tree (it walks twice), so it reads high; the verdict does not depend on the number.

### The `coverage:` line every scanner prints (115/130)

Beside the `suppressed:` line, each scanner says what it looked at, on a clean run
and on one with findings: `coverage: 12 file(s) opened · 340 line(s) read`. The
two counts name what that check reads (links, items, commits, rules). Three endings:

| Ending | Means |
|---|---|
| none | something was read |
| `— ⚠️ scanned nothing: …` | the check should have had something to read and read none of it |
| `— not in scope here: <why>` | there was nothing for this check to read: an opt-in nobody took up, a rule for public repos, or a commit that stages no file of its kind |

`--json` carries the same as `coverage` (`files_opened`, a second count named for
its unit, `scanned_nothing`, and `in_scope` where the check can be out of scope).
It never moves an exit status. The rule is `docs/method/GUARDS.md`, the paragraph
that opens *Coverage is accounted the same way*; the shape is
`report.coverage_line`; a test in `tools/test_floor.py` runs every registry
scanner and fails one that prints no line.

### Rules that are off report, and never block (115/090)

A rule that is off still runs. Its hits are listed in a `🟡 REPORT-ONLY
FINDINGS` block, counted on a line printed on every run, zero included
(`leakscan advisory: N finding(s) — reported, not blocking.`), and carried on
the floor board as `🟡 leakscan enforced`. None of them moves the exit code.
Two kinds of rule are off:

- **A rule a repo turns off** with `--disable` (in a child, the `flags` entry
  in `.atelier-floor.json`). Before this, its hits were dropped unseen.
- **A withdrawn rule**, taken out of the blocking set for noise:
  `diagnosis-key`, the diagnosis/diagnoses key G1 tried and withdrew. It has
  no blocking form, so `--disable` refuses its name.

Nothing that blocks stops blocking: no rule that blocked is demoted, and
`test_leakscan.BlockingSetPinned` pins every one. This narrows the EI6 ruling
(leakscan gains no advisory form) for rules that are off only, on Mike's
answer of 2026-10-16 (`SECRETS.md` § *The boundary's posture*). An allow-marker
or a `.leakscanignore` glob exempts a report-only hit as it does a blocking
one. `--json` keeps `clean` and `findings` for blocking findings, as before,
and adds `blocked`, `counts` and `advisory`. Design and residuals:
`leakscan.off-rules.design.md`.

### The local term list

Point the scanner at your literal terms one of three ways (first that exists
wins): `--terms <path>`, `$ATELIER_LEAKSCAN_TERMS`, or the default
`~/.claude/leakscan-terms.txt`. Format — one per line, `#` comments, blank lines
ignored:

```
# literal, matched case-insensitively on whole words
Some Person
23 Example Road                     # leakscan:allow: doc example
# a raw pattern for families of identifiers
regex:ACME-\d{4}
```

A plain or `forms:` term also matches its plural and plural possessive, always
on (`320/240`): one optional trailing `s`, so `Term` catches `Terms` and
`Terms'` (`Term's` was already a match). It is not English pluralisation:
an `-es` or `-ies` plural (`Boxes`, `Parties`) is missed, and so is the real
plural of a term already ending in `s`. List such a form as its own term.
`regex:` terms are used verbatim and never get the suffix.

See `leakscan-terms.example.txt` for a fuller template. **Never commit your real
list** — it belongs in `~/.claude/`, which travels with you, not with any repo.

### Exempting a false positive

A leak-scanner over-flags on purpose (a false positive costs a comment; a false
negative costs a leak). Two escape hatches, both visible and greppable:

- **Per line** — append `# leakscan:allow: <reason>` (or `<!-- leakscan:allow:
  … -->` in Markdown) to the offending line.
- **Per path** — add a glob to `.leakscanignore` at the repo root. Keep it short;
  every entry is a hole in the boundary.

A binary file has its own hatch, below. It can't carry a line marker, and a
glob is the wrong tool for it.

### Binary files (G3): blocked until a person has looked

leakscan can't read the body of a binary file: the pixels of an image, the
pages of a PDF, an archive, a font. Until G3 it skipped them in silence. Now a **tracked**
binary blocks (Mike ruled this 2026-08-04, funded 2026-08-09). It passes once
a reasoned entry in **`.leakscanbinaries`** at the repo root accepts its exact
bytes, and a reasoned line keeps each metadata set it carries:

```
# Project logo and a docs diagram, drawn for this repo. Looked at: no
# people, screenshots or personal data.
3f1c9a0d5e7b2a64  docs/img/logo.png
9b04e6d1c2a8f357  docs/img/flow.webp

c81d07a2e4f9b613  docs/img/site.jpg  # our own photo of the product; looked at
c81d07a2e4f9b613:icc  docs/img/site.jpg  # keeps the brand colours true on wide-gamut screens
```

- **Format.** A file line is the file's whole SHA-256 (64 hex characters),
  then the repo-relative path. An older line with only the first 16 or more
  characters is still read **before 2027-03-15 (UTC)**, with a warning that
  names its line and prints the whole digest to write in its place; from that
  date a short line accepts nothing and its file blocks as `binary-changed`.
  The date is a run's choice (350/020), not the principal's. A set line is the same digest,
  `:<scope>`, then the path; the scope names the sets and fields it keeps
  (below). The reason uses the same grammar
  as `.leakscanignore` (`allowmarker.read_reasoned_parts`): a comment stanza
  above the line, or a trailing `# reason`. A line with no reason is a config
  error (exit 2). So is a malformed line, an unknown set, a path or set listed
  twice, a path that is absolute or climbs out with `..` (it could match no
  file, so it would sit in the inventory doing nothing), and a set line with
  no file line or a different digest. A path can't contain `#`.
- **Who allowed it, and when.** Mike, 2026-10-03, on every exception: it is
  to be *"recorded so that its clear that the exception exists, why it is
  necessary, who created it (e.g. session transcript ID, did I rule or did
  you do it automatically etc), when the exception was granted"*, and on
  2026-11-08 he answered that each manifest line records who and when, not a
  reason alone. So each line's comment, trailing or in its stanza, also
  carries `by=<principal-ruled|principal-answer|agent> session=<id|human>
  on=<YYYY-MM-DD>`. `principal-ruled` is his own words, `principal-answer` a
  pick he made from a session's options, `agent` a session's own judgement; the
  session is the transcript id (`$CLAUDE_CODE_SESSION_ID`) or `human`. These
  are not a reason: a line that holds only them is still unreasoned, and a
  stanza of them over lines needing their own reason still counts as one
  blanket. A `by=` that doesn't read as the whole form, an unknown kind, a
  date not written `YYYY-MM-DD`, or two different who/whens for one line (one
  trailing, one in the stanza) is a config error, never a quiet pass. The three
  fields are the writer's word, checked for form only, never for truth: the gate
  does not establish that a `principal-ruled` line was ruled; the exception
  register (`110/100`) is where a grant would be verified (`160/1080` WM9).
  `--binary-entries` prints the note on every line (`by=agent` with the session id inside a Claude
  session; `by=CHOOSE` otherwise, which is refused until a person picks).
  **A line written before this, with a reason and no who/when, still loads and
  prints a warning that names its line and never blocks**, unless its reason
  happens to hold a `by=` token (`supplied by=vendor`): that reads as the
  start of a who/when, so the line is a config error that names the fix
  (`160/1080` WM10). No date turns that warning into a block: whether and when it should is Mike's to rule. It is the
  minimum his answer needed; the held exception register (`110/100`) would
  carry the same three fields as `file` entries.
- **One-time, because the entry is tied to the hash.** If the file changes it
  blocks again as `binary-changed`, and whoever re-lists it is looking at the
  new bytes. The whole digest is listed and compared, and printed whole by
  `--binary-entries`, because a prefix would let a different file that shares
  it pass. The cost is a report-only secretscan advisory (`low-variety-entropy`,
  exit 0) on each 64-character line, which a 16-character prefix avoided
  (sha256sum's ` *path` binary-mode form parses too).
- **Metadata, set by set.** Read for PNG, JPEG and WebP using only the
  standard library, with every read size-capped. Each segment found belongs to
  one named set:

  | Set | What it is |
  |---|---|
  | `exif` | Exif (camera, time, place): PNG `eXIf`, JPEG APP1 Exif, WebP `EXIF`, ImageMagick's raw exif profile |
  | `iptc` | IPTC / Photoshop resources: JPEG APP13, ImageMagick's raw iptc/8bim profile |
  | `xmp` | XMP packet: JPEG APP1 (and extended), WebP `XMP `, PNG `XML:com.adobe.xmp` |
  | `icc` | ICC colour profile: PNG `iCCP`, JPEG APP2 `ICC_PROFILE`, WebP `ICCP` |
  | `png-text` | PNG `tEXt`/`zTXt`/`iTXt` text chunks other than XMP |
  | `jpeg-comment` | JPEG `COM` segments |
  | `unknown` | what the walker can't identify or read: an unrecognised APP1, a segment over the 1 MiB cap or undecodable, a structure it can't walk |

  Mike, 2026-10-18: *"that reason for the image metadata must be specific to
  the sets of metadata it wants to keep. It should only keep the metadata it
  has a need for"*. And, 2026-10-19: *"I am fine with one reason applying
  to multiple fields of metadata, but it should be specific e.g. fields A,
  B, and C allowed because of X"*. These sets are **data types** (Exif, XMP,
  and so on), not the fields he meant; the field-level keep he asked for, GPS
  versus the camera model, is the next bullet (`020/450`). So every set present
  in the file blocks as `binary-metadata`, naming the set, until a line names it. One line may
  name one set (`<digest>:icc  path`) or several (`<digest>:icc,xmp  path`)
  under one reason, the need for exactly those sets. There is no wildcard.
  Keeping `icc` never keeps the `exif` beside it. A set line's reason may not
  repeat the file line's own reason, so one comment over a file and its sets
  (a blanket) does not load. Strip
  what you don't need (for example `exiftool -all= file`, or
  `exiftool -all= -tagsfromfile @ -icc_profile file` to keep only the colour
  profile). A set line for a set the file doesn't carry is stale and blocks:
  the hash binds the bytes, so the line was wrong when it was written.
- **Fields, for Exif, GPS, IPTC, XMP and PNG text.** Mike, 2026-10-19: *"I did mean fields as in
  GPS versus the camera model. Things like exif, iptc, xmp are data types,
  nto fields"*. So each of these blocks is read field by field (names only,
  never the values), and a line keeps named fields, not the whole set:

  ```
  c81d07a2e4f9b613:exif:Make,Model,LensModel  docs/img/site.jpg  # the shop shows which camera
  c81d07a2e4f9b613:gps:GPSLatitude,GPSLongitude  docs/img/site.jpg  # the venue pin on the map
  ```

  A field is `exif:<TagName>` or `gps:<TagName>`, with the tag names of the
  Exif / TIFF / GPS specifications (`exif:Model`, `exif:DateTimeOriginal`,
  `gps:GPSLatitude`). After one `set:Field`, bare names continue the same
  set, so `exif:Make,Model` keeps two fields, except the word `unknown`,
  which is both a set and a field of most sets: after a field it is refused
  as ambiguous (write `exif:unknown` for the field, or `unknown,exif:Model`
  to name the set first). One reason may cover several
  fields, so long as the line lists each. Rules: no wildcard; `gps` alone is
  refused, because it would keep every GPS tag under a reason that names none
  (list them); a name that is not a real tag is refused as a typo; a tag the
  table does not name is written by its number, `exif:0x9999`; and a set and
  its own fields (`exif` with `exif:Model`) cannot both be named. Any field
  present and not named blocks as `binary-metadata`, naming it. A field the
  file lacks is a stale line. A block the reader cannot walk (a short header,
  an offset outside the block, more than 16 directories) is the field
  `exif:unknown`, which blocks until it is named. `MakerNote` is one field:
  naming it keeps the camera maker's whole opaque block, so say so in the
  reason.

  The other three sets follow the same rules, and each has an `unknown` field
  for what the reader cannot walk, which blocks until it is named:

  ```
  c81d07a2e4f9b613:iptc:By-line,Credit  photo.jpg  # the credit line the licence needs
  c81d07a2e4f9b613:xmp:dc:creator,xmp:dc:rights  photo.jpg  # same, in the XMP copy
  c81d07a2e4f9b613:png-text:Author,Creation%20Time  chart.png  # the tool's own stamp
  ```

  - **IPTC**: `iptc:<dataset>`, the IPTC IIM names of the Photoshop 8BIM
    resource 0x0404 (`iptc:By-line`, `iptc:City`, `iptc:Caption-Abstract`). A
    dataset the table does not name is `iptc:<record>:<number>`
    (`iptc:2:250`); another Photoshop resource in the same APP13 is
    `iptc:8BIM-0x03ED`. Bare `2:090` continues the same set; names are
    case-sensitive.
  - **XMP**: `xmp:<prefix>:<Property>` (`xmp:dc:creator`,
    `xmp:exif:GPSLatitude`), one field per top-level property of the packet's
    `rdf:Description` elements, attribute or element form. A property's value,
    structure included, is one field. Well-known namespaces use their usual
    prefix whatever the packet declares; another uses the prefix it declares.
    Write every XMP field in full: `xmp:dc:creator,xmp:dc:rights`, not
    `xmp:dc:creator,dc:rights` (a prefix could be a set's name, and
    `xmp:dc:creator,exif:Make` keeps the Exif field `Make`). A packet with a
    DOCTYPE or entity, an element outside the xmpmeta / RDF / Description
    skeleton, a property with no prefix, or over 1,024 properties is
    `xmp:unknown`. JPEG extended XMP is joined before it is read.
  - **PNG text**: `png-text:<keyword>` for a tEXt, zTXt or iTXt chunk (XMP in
    iTXt is XMP). A byte outside `A-Z a-z 0-9 _ . -` is written `%XX`, so
    `Creation Time` is `png-text:Creation%20Time`. A keyword that is itself
    `unknown` is `png-text:%75nknown`; an empty or over-long keyword is
    `png-text:unknown`.

  A set with over 1,024 distinct fields adds `<set>:unknown`. JPEG comments
  and ICC profiles have no fields to name and stay kept by set.
- **Type-level lines no longer keep a set whose fields are read (since
  2026-11-20).** A line written before fields were read (`<digest>:exif  path`,
  or `:iptc`, `:xmp`, `:png-text`) kept the whole set, GPS included for Exif,
  and until `TYPE_LEVEL_UNTIL` (2026-11-20, UTC) each scan warned and asked for
  field-level lines. From that day it keeps nothing: the set blocks as
  `binary-metadata` until fields are named. The date was first a run's pick,
  2026-12-18; the principal moved it to 2026-11-20, *"Move both to blocking
  from today"* (`115/480`), when no child carried a whole-set line. The warning
  path is removed (`115/490`), with its `--json` block `binary_type_level` and
  its summary count. `icc`, `jpeg-comment` and `unknown` have no fields and are
  unaffected.
- **Text sets are still scanned.** `png-text`, `xmp` and `jpeg-comment` are
  decoded and run through the normal rules and term list, kept or not.
  Keeping a set states a need; it doesn't stop the scan. Allow-markers
  inside metadata are ignored, because nobody reviews text hidden in a
  binary. That includes XMP in ImageMagick's `Raw profile type xmp` PNG chunk,
  which is a hex dump of the packet: it is decoded and scanned like XMP in a
  JPEG or WebP. A raw `exif`, `iptc` or `xmp` profile that doesn't decode is
  reported as **UNREADABLE** and blocks as `<set>:unknown`; it is never
  clean.
- **Office and PDF files: their metadata, read since `115/390`.** The census
  of binary kinds (`docs/method/census/2026-11-16-1206-binary-kinds-investigation.md`)
  ranked these first, and the principal's answer to options offered on
  2026-11-16 was *"Build the reader"*. It uses only the standard library, and
  each document set blocks like an image's until a line keeps it:

  | Set | What it is | Kept by |
  |---|---|---|
  | `office-props` | `docProps/core.xml` `creator` and `lastModifiedBy`, `docProps/app.xml` `Company` and `Manager`: the properties that name a person or organisation | field: `office-props:creator,lastModifiedBy` |
  | `office-custom` | `docProps/custom.xml` custom properties, named by the file | field: `office-custom:Client%20Name` |
  | `office-comments` | comment parts and their author lists: Word comments and people, Excel comments, threaded comments and persons, PowerPoint comments and comment authors | the set: `office-comments` |
  | `pdf-info` | the PDF Info dictionary's `Author`, and every key outside the standard `Title`, `Subject`, `Keywords`, `Creator`, `Producer`, `CreationDate`, `ModDate`, `Trapped` | field: `pdf-info:Author` |
  | `xmp` | a PDF's XMP packets and compressed XMP metadata streams, read field by field as an image's are | field: `xmp:dc:creator` |

  ```
  5e0a91c7d2b84f36:office-props:creator  docs/plan.docx  # the author credit the licence needs
  b7c2e8a0f4d61935:pdf-info:Author  docs/brochure.pdf  # our organisation as author
  ```

  `office-props`, `office-custom` and `pdf-info` have no type-level form: the
  set's name alone is refused, as `gps` alone is, so a line always names its
  fields. Every other property value (title, subject, keywords, description,
  sheet and slide titles, a PDF's Title, Creator and Producer) is not gated,
  but every value read, gated or not, goes through the normal rules and term
  list, so a listed name in a title or an email in a comment is a finding. The
  one exception is a PDF `CreationDate` or `ModDate` that is a well-formed PDF
  date (`D:` and digits): its 14-digit run passes the card checksum often
  enough to be noise, so it is not scanned; any other value there is.
  Parts are found by their usual paths and by the content types the package
  declares, every copy of each, in any case and with either slash. A zip with no
  `[Content_Types].xml` is not an Office file and is not read; the file line
  still accepts it whole.

  **A PDF is known by its header**, not by looking binary: many writers put no
  NUL byte in the first 8 KiB, and such a PDF is gated like any other and read
  line by line as text as well (`160/1600` DR1). **Every revision of its Info
  dictionary is read**, not the newest: an edit saved onto the end of a PDF
  leaves the old author in the file, where anyone can read it. So to strip a
  PDF, write the whole file out again; an edit that only adds to it still blocks.

  The reader is untrusted-input code, so it is capped, and what it sees and
  cannot read is `unknown` or `<set>:unknown`, which blocks until named. A zip's
  own end record and directory are read before `zipfile` opens it: a Zip64
  archive, more than 10,000 members, a central directory over 1 MiB, or two
  end records are `unknown`, and so is a zip declaring more than 1 GiB uncompressed.
  Only the properties and comment parts are inflated, each to 1 MiB (a part that
  inflates further is `<set>:unknown`, whatever its header claims), and only from
  a stored or deflated member: nothing holds the inflater of any other method to
  a limit, so a part in one is not opened. The reader takes at most 256 parts, 16 MiB and
  200,000 XML elements a file. XML is parsed as a stream by expat with any
  DOCTYPE, entity declaration or external entity refused, so no entity is ever
  expanded. A PDF is read in 1 MiB windows, never whole: every `/Info` and
  `/Metadata` reference, then every copy of what it names, top level or inside a
  plain or FlateDecode object stream, and the strings an Info value refers to.
  Streams are read to 1 MiB each and 64 MiB a file, failed attempts included. A
  PDF gets 8 MiB of parsing, and either kind of document 4 MiB of text for the
  rules; both count work and not time, so a busy machine gives the same answer
  as an idle one. An encrypted PDF, a reference that resolves to nothing
  readable, an Info value that is not a string or a name, a stream in another
  filter, malformed XML, a dictionary that does not parse, or any cap reached is
  one of those unknowns.
- **What it can't see.** The pixels: no OCR, so the reason *is* the human
  check. Metadata in any other format (GIF, TIFF, HEIC/AVIF, fonts, archives,
  legacy `.doc`/`.xls`, OpenDocument), where the file line accepts the whole
  file, metadata included. In an Office or PDF file, everything but the
  metadata above: the body (page, cell and slide text), tracked changes,
  embedded files and images (a photo's Exif inside a docx or PDF), macros and
  external links. Some of what is not read names people. In a PDF: a comment's
  author and text, a signature's name, contact and place, form field values, the
  names of attached files, every string of an encrypted file, and everything when
  the header is not in the first 1,024 bytes. In an Office file: `customXml/` (a
  document library's owner and editor), `docMetadata/LabelInfo.xml` (a
  sensitivity label's tenant), a workbook's `fileSharing` user name, and a
  comments part whose name and declared type both look like something else. A
  password-protected Office file is not a zip, so nothing in it is read. Two
  guards are weaker than they may read: a set line's reason may
  not repeat the file line's, but that is textual equality, so a one-character
  difference loads, and whether a reason is specific stays the person's call;
  and the JPEG walker's cost is linear in a run of degenerate markers (a
  million RST markers took 0.5 s), bounded by the file's size and not
  budgeted. The values of Exif and IPTC fields, which are named and never read
  (the human who writes the reason reads them in the file); XMP and PNG text
  values are matched by the text rules, which do not understand them. The
  contents of an ICC block, which are named by presence and never read. JPEG segments after the first start-of-scan, JPEG
  APPn segments other than APP1, APP2 (ICC) and APP13, and bytes after a
  format's end marker. A Git LFS pointer: a tracked text file that publishes a
  binary to the same remote, which leakscan reads as text and never gates
  (`160/1080` WM7).
- **Which files are gated.** In a git work tree, a whole-tree scan gates the
  files `git ls-files` lists. It counts untracked binaries such as `.DS_Store`
  as "not gated" in the summary. Outside git, every binary is gated. The
  staged hook gates every binary the commit adds, modifies or renames. It reads
  the index copy, not the working tree, and so does it read
  `.leakscanbinaries`: the manifest the commit holds, and none when the commit
  holds none, whatever the working copy says (it prints a note when the two
  differ, so a hook and CI cannot disagree about the same commit). It also now path-scans the names of
  binaries, empty new files and pure renames, which the added-lines diff never
  showed. A file git marks `binary` that is really text is read in full.
- **Deleted or renamed.** An entry that accepts nothing blocks as
  `binary-stale-entry`. That covers a file that's gone, untracked, read as
  text, or removed or renamed by the staged commit. A renamed file's finding
  names its old entry ("same bytes as the entry for …"), so the fix is
  re-pathing its lines.
- **`.leakscanignore` does not skip the gate.** For a binary the gate runs
  *before* the ignore file (Mike's answer, 2026-11-08): a glob is path-wide
  and blind to content, so it can't be the hatch for an image, and a reasoned
  `docs/img/` glob would otherwise pass every present and future image unread.
  A tracked binary under a glob is gated like any other and needs its
  hash-bound entry; the glob still skips text, and still skips an untracked
  file. `--disable` can't turn the gate off, because the binary rules aren't
  structural rules. Every accepted binary is counted in the `suppressed:`
  line.

**The adoption grace ended 2026-11-18 and is removed (`010/190`).** On roadmap `020/150`
(2026-10-18) Mike chose, through the decision device, the option labelled
*"Grace period (Recommended)"*. The option's own text was the queue run's, not
his words: *unlisted files print a warning naming a cut-off date (~30 days),
then start blocking; no child goes red today; each lists its files when
convenient*. So from 2026-10-18 to 2026-11-18 (UTC) the four gate
findings, `binary-unlisted`, `binary-changed`, `binary-metadata` and
`binary-stale-entry`, printed as warnings naming the date and the remedy, and
none failed the exit code. The day was the queue run's pick on "~30 days";
Mike made it firm on 2026-11-08 (*"Firm; queue fixes now"*): **2026-11-18
stood for every child.** The date has passed and the warn-only path is gone:
the four findings block exactly as above, and leakscan is back to having no
advisory form for a rule that blocks (E6a; rules that are off report, above).
There was never a flag, env var or config key that moved it, and there is none
that softens the gate now. floor.py refuses any `flags` argument that is, or abbreviates, a mode flag
(`--binary-entries`, `--selftest`, `--warn`, `--json`, `--check`) or one that
re-aims the check (`--root`, `--terms`, `--staged`), and any `scope` path
starting with `-`. Those were the only *unrecorded* ways to skip the gate,
setting aside a Git LFS pointer, which the gate never reads (above): a
reasoned floor `scope` that leaves a tree out is still on the record, and
declared, not quiet. (A `.leakscanignore` glob used to be a second one; it no
longer is, above.) leakscan's floor entry still has no advisory form.

**The document reader warned first, until 2026-11-20, and now blocks.**
Children run this floor at `@main`, so a reader that blocked on landing would
have turned a child red the day it shipped; its findings warned until
2026-11-20 (UTC). From that date they block like any other:
a `binary-metadata` finding for a document's sets (the five above, and
`unknown`), and a rule's hit in a document's metadata. The file's own gate is
not the reader's, so `binary-unlisted`, `binary-changed` and
`binary-stale-entry` on an Office or PDF file have blocked since the adoption
grace ended. The date was first the queue run's pick, 2027-01-18; the principal
moved it, with the type-level cut-off, to 2026-11-20: *"Move both to blocking
from today"* (`115/480`), told that 48 document findings in three siblings
would block from it (one finding per set per file, plus each rule's hit in a
document's text). The warning path is removed (`115/490`), with its `--json`
block `binary_documents` and its summary count; nothing in the estate read
either key.

**Adopting it: one commit, before the cut-off.**

```sh
python3 <atelier>/tools/leakscan.py --root . --binary-entries   # prints the lines
```

`--binary-entries` prints a file line for every tracked binary that no entry
accepts yet (new, or changed since listed), and one `<digest>:<set>` line for
each metadata set it carries that no line keeps, or one `<digest>:<set>:<Field>`
line for each Exif, GPS, IPTC, XMP, PNG text, Office or PDF Info field. A type-level line on one
of those sets is listed again as its field lines, with a note that it is replaced. Merge the fields that share
one need into one line. Each line ends with the who/when note
(`# by=… session=… on=…`, above). It writes **no reason**, and
the scan refuses the lines until a person adds one. Its notes go to stderr:
which entries replace a changed line, and which sets each file carries. Look
at each file. Strip every set you have no need for, then re-run, because
stripping changes the bytes. Append the lines with a true reason per file and
a need-specific reason per set kept, and commit.

### Networking repos & scanning a subtree

A networking codebase is *full* of IPs and MACs by nature — scanning it whole
buries the real signal (leaked names, addresses, subnets) under thousands of
legitimate structural hits. Two levers handle this:

- **`--disable ipv4,ipv6,mac-address`** stops the network-shape rules blocking
  while keeping the PII/secret catches (email, address, coordinates, private
  keys, AWS keys) and *all* local-term matching blocking. Their hits still
  report, counted and listed, without blocking (115/090). Unknown rule names
  are a usage error.
- **Positional paths in `--staged` mode** restrict the scan to a subtree — so a
  mostly-private repo can guard only its shareable part. `leakscan --staged
  tiki/` scans only staged additions under `tiki/`; the private inventory/secrets
  are left alone (they hold real data by design).

Together they give the pattern for a private repo with an open-sourceable
subtree — scan the new lines of that subtree only, minus the network noise:

```sh
leakscan --staged --disable ipv4,ipv6,mac-address tiki/
```

### Wiring it in

- **Pre-commit hook** — copy `tools/pre-commit.sample` to
  `.githooks/pre-commit` (`chmod +x`) and run `git config core.hooksPath
  .githooks` once per clone (ADR 0008: the tracked form; `.git/hooks/` is
  untracked and `deadhook.py` flags a copy left there). It names no scanner (ADR 0008): it hands
  the commit to `floor.py`, which runs the registry's checks (`secretscan` and
  `leakscan` over the staged diff, `linkscan` over the **whole tree**, and the
  rest) and aborts the commit on any finding. This is the primary control.
  (linkscan is whole-tree, not staged, on purpose: a link breaks when a
  *different* file is renamed or deleted, so the file that goes stale is usually
  not the one in your diff — see `linkscan.py` below.) To scope a check to a
  subtree (a networking repo, a private repo with a shareable `tiki/`), declare
  it in the repo's `.atelier-floor.json`, never in the hook: `"scope":
  {"leakscan": {"paths": ["tiki/"], "why": "..."}}`, and `flags` for
  `--disable`. On a check that may be softened the object carries `paths` (or
  `args`) with no `why`. The bare-list spelling of `advisory`, `scope` and
  `flags` is retired (C1 phase 2, `020/070`): it is a config error that names
  the object spelling. The floor renders the paths as the guard's staged
  positionals.
  A staged positional is a repo-root-relative path in git's own spelling and
  case: the guard lets git say what it names and exits 2 for one git does not
  know (a typo, `Docs` for `docs`), never a clean pass over nothing.
  - **In a repo that doesn't carry the scanners** (any child scaffolded by `/atelier:repo create` — the
    scanners live only here), point the hook up:
    `git config hooks.atelierTools <atelier-path>/tools` (or `ATELIER_TOOLS`
    env, which wins). The hook **fails closed**: if a scanner it's asked to run
    can't be resolved, the commit is *blocked with an explanation*, never
    silently skipped — the pre-fix hook skipped silently and committed a planted
    secret (2026-07-10, the create-repo exercise). Contract pinned by
    `tools/test_precommit.py`.
  - **Merges.** Git does not run `pre-commit` for a clean `git merge --no-ff`;
    copy `tools/pre-merge-commit.sample` to `pre-merge-commit` beside it and the
    same checks run over the merged tree (it hands over to the sibling
    `pre-commit` and names no scanner). Which other commands run a hook, and
    which land commits only CI reads, is one table:
    `docs/method/GUARDS.md` § *Which commits the hook plane reaches*.
  - **The commit-message plane.** Git runs `pre-commit` before the message
    exists, so checks that read a commit message run one hook later:
    `tools/commit-msg.sample`, copied to `commit-msg` beside `pre-commit`,
    hands `floor.py --plane msg` the message file. It names no scanner and
    fails closed if `floor.py` or the message file is missing. A check joins
    this plane by declaring a `msg` template in the registry, absent by
    default, so nothing else changes. **A clone that predates this hook finds
    out on its own next commit**: the hook plane prints one `⏭ commit-msg`
    line saying the commit-message checks did not run and where to copy the
    file. Nothing reaches into a clone to install it.
- **CI** — in a repo that carries the scanners (atelier itself), run both with
  `--json` on every push (belt and braces; a hook only protects the clone that
  has it installed). A child repo runs the same scanners through its **CI
  floor**, which checks atelier out beside the repo and fetches them at CI
  time (`docs/build/templates/workflows/floor.yml`); the per-clone hook still
  guards local commits. (Swept 2026-07-23, SC2 — this note predated floor.yml.)
- **What the floor board's state column says.** Four states, on every plane and
  in `--list` and `--json` alike (`floor.py`'s docstring, *Four states*):
  `✅ enforced` (its findings block), `👁️ warn-only` (the parent wired it to
  report only, and it can never block), `⏳ warns until <date>` (a dated warning
  period in the scanner: it reports until that UTC date and blocks from it), and
  `⚠️ advisory` (this repo softened it, with a why and a review date). The date
  in the third is read out of the scanner's own constant, which the registry
  entry names in `warn_until`, so the board turns `enforced` on the day the
  scanner does (`115/550`). `--list` keeps the state one word, `warns-until`,
  and ends the line `[until <date>]`; `--json` carries `warns_until` on every
  result, empty for the other states. A test reds on any `*_UNTIL` or `*_FROM`
  date constant in `tools/` that is neither named in `warn_until` nor listed,
  with why, as not a check's state.

## `secretscan.py` — keep plaintext credentials out of git history

leakscan guards the *public* boundary; `secretscan` guards one that exists in
**every** repo, private ones included: a credential committed in plaintext is
burned the moment it lands in history — history is forever and a private repo can
be shared or leaked later. So this runs everywhere, and pairs with the SECRETS
doctrine's other half: **detect → rotate immediately → the burn cost is minutes.**

### Two detector classes

| Class | Catches | How sure |
|---|---|---|
| **Named credentials** | vendor formats that are a secret by construction — private-key/PGP headers, AWS/GitHub/Slack/Google/Stripe/Anthropic/OpenAI/Twilio/SendGrid/npm tokens, JWTs, `user:pass@host` URLs | high; flags on shape alone |
| **Assigned + entropy** | a key that *names* a credential (`password`, `api_key`, `token`, `client_secret`…) assigned a long, high-entropy value that isn't a placeholder or indirection; plus a conservative context-free high-entropy net | medium; the workhorse for home-grown secrets matching no vendor format |

### Two responses (E6b, 2026-08-06)

A finding carries a **response** as well as a rule, and only one of them touches
the exit code:

| Response | Rules | Exit code |
|---|---|---|
| **block** | every named format, `assigned-secret`, and `high-entropy` — unchanged, byte for byte, from before the tier existed; and either rule below on a line that names a key the repo declares `estate` (§ *Impact*, below) | `1` |
| **advisory** | `low-variety-entropy` — an unbroken 32+ character run with no credential-named key beside it (hex digests, single-case blobs) | `0` |
| **advisory** | `exempt-private-key` — real private-key material in a file a `.secretscanignore` glob skips (below) | `0` |

The blocking set never shrinks; the advisory tier is coverage that did not exist
before, opened on the path `HIGH_ENTROPY_RX`'s mixed-class requirement had shut.
An advisory finding nobody reads is cover rather than coverage, so it ships with
its consumers: the pre-commit hook prints them at the commit that would introduce
them, every CI push re-prints **all** of them tree-wide, and `floor.py`'s board
carries a `🟡 N advisory finding(s)` count read from that run's output — no state
file, so nothing to go stale and nothing to quietly vanish.

### Impact: what a credential opens (E6d, `020/140`)

The scan knows how sure it is that a string is a credential. It cannot know what a
home-grown one opens. A repo says so, by key name, in `.atelier-floor.json`:

```json
{
  "visibility": "private",
  "impact": {"secretscan": {"mesh_join_code": "estate"}}
}
```

| Level | The credential opens |
|---|---|
| `estate` | more than this repo: the whole estate, or a good part of it |
| `repo` | this repo and what it runs. A key not declared is this |
| `local` | something small and contained |

Each finding then carries three fields, and the response follows from them:

| `confidence` | impact `estate` | impact `repo` or `local` |
|---|---|---|
| `high` or `medium`: named formats, `assigned-secret`, `high-entropy` | severity `high`, blocks | severity `high`, blocks |
| `low`: `low-variety-entropy` | severity `high`, **blocks** | severity `low`, reported |

`exempt-private-key` stands apart. It is of high confidence and only reported,
because it reads inside a repo's own exemptions (below). It blocks when the line it
is reported at names an `estate` key, and in no other case.

- **The name on the line decides.** The level applies to a finding on a line that
  names the key, in any spelling: `mesh_join_code`, `MESH-JOIN-CODE`,
  `meshJoinCode`, `PROD_MESH_JOIN_CODE`. A line that names two takes the higher.
- **By key name, not by rule or path.** The low-confidence rule also reports every
  digest and commit id. `estate` on the rule would block each of those in the repo,
  and on a path each one in the file. The key name is the narrowest that reaches one
  home-grown credential.
- **It only raises.** Nothing declared makes a finding answer below what its rule
  does with no declaration, and it adds and removes no finding, so there is no `why`
  and no end date. Allow-markers, vouched values and ignore globs work on a raised
  finding as on any other.
- **Class words only, unless the repo declares itself private.** Which credential
  opens the most is useful to an attacker. So where `visibility` is `public` or not
  given, a name is built from the words in `CLASS_WORDS` (`tools/impact.py`: `token`,
  `join`, `fleet`, `root` and the like) and any other word is refused. There is no
  free-text field in any repo.
- **A bad declaration stops the scan.** An unknown level, guard or shape, a name
  given twice, or a file that cannot be read exits `2` here, and `floor.py` blocks on
  it too, because both read it through `impact.load`.
- **It is visible.** `floor.py`'s `secretscan` line and `--declarations` say how many
  names are declared at each level, never which. This scan's own report says it when
  there are any, and `--json` always (`impact_declared`).

**What it cannot tell.** Whether a class word is also something's name (a server
called `vault`). Whether a repo declared `private` is. Whether a misspelt top-level
key (`impcat`) was meant as this one: the floor passes a key it does not know, so
check that the floor line shows the count. A key on one line with its value on the
next is not joined, and neither is a name more than one read window (4 MiB) from its
value on one line. A credential the rules do not find is not found for being
declared: a value under 32 characters, beside a key that is not a credential word, is
one. Neither does it work with the rule off: `--disable low-variety-entropy` leaves
an `estate` declaration nothing to raise. The declaration is read from the working tree, as `.secretscanignore` is, and
taking one out puts the finding back to reported with nothing said. A commit message
or pull-request text (`namescan.py`) is scanned with no declaration.

**What a reader of `--json` changes.** `severity` held confidence under the wrong
name. Read `confidence` where you read `severity`: the values are the same (`high`,
`medium`), except that `low-variety-entropy` was `medium` and is now `low`.
`severity` is now the computed result, `high` or `low`. `impact` on each finding and
`impact_declared` at the top are new. `response`, `counts`, `blocked` and the exit
code mean what they did. The old meaning is not kept under the old key: the key is in
use for the new one, this repo tags no releases to keep it for, and no reader of it
was found.

It deliberately does **not** flag the safe indirections — `!secret foo` (tiki),
`${VAR}`, `$(cmd)`, `<placeholder>` — those are the *correct* way to reference a
secret. It skips variable/attribute/call values (`password=admin_password`),
public-key material (`ssh-ed25519 …`, `public_key:`, and the body of a closed
public certificate or public-key PEM block, below), **public-key fingerprints**
(`SHA256:…`, colon-joined hex — public by definition, matched whole-shape so a
near-miss still flags), and a token in a **published URL's host+path**
(320/290, 2026-09-18, tightened same day) — which are the dominant false
positives in real source, including hyphenated documentation links that
otherwise read as one long high-entropy run. The exclusion stops at the URL's
first `?` or `#`: a query string or fragment is exactly where a signed-URL
credential lives in practice, so it is scored as a live entropy candidate
throughout, on top of the assigned-secret rule already catching a named key
there (`?token=…`, `?api_key=…`) regardless of URL shape. The span also starts
after any userinfo, so a token between `://` and an at-sign is scored too
(160/320 RC2). A bare `http://` glued to a real secret with no host/path shape
buys no suppression either, though one trailing slash is enough to give it that
shape, so the residual is a token in a URL's path, final segment included.
The fingerprint carve-out was ruled for fingerprints in prose context, so it is
**off on any line that names a credential key** (`api_key: SHA256:…`,
`"token": "SHA256:…"`): there the body is scored as an ordinary entropy hit
(AB1), and it blocks where the entropy rule can see it: a run of 32 or more
characters from letters, digits, `+`, `_` and `-`. A `/` ends a run, so a base64
body whose slashes leave no run that long passes, credential key or not
(`160/1220`, TL7). Each fingerprint suppression is located as well as counted, `path:line`
in the human output and in `--json` (`suppressed.public_key_fingerprint_locations`,
bounded to the first 50; the count is exact). The count is of spans, which can
exceed the findings the spans would have made (AB4).
The report prints only a redacted
fingerprint (length + entropy), never the secret value.

### A public certificate's body (320/790)

A PEM `-----BEGIN CERTIFICATE-----` or `-----BEGIN PUBLIC KEY-----` block is a
run of base64 lines with no keyword, and a comment cannot go inside it, so
the per-line public-key rule used to exempt only the BEGIN line and flag every
body line under it. The block is now exempt from the **entropy** rule as a unit,
counted in the existing `by public-key line` field (the summary line's field set
does not change, so that count now includes body spans: a jump in it after
`320/790` is these blocks, not new keys, `160/1030` PM8). Nothing else is widened: named and assigned rules still run on
every line of the block. It fails closed, each condition pinned by a test in
`tools/test_secretscan.py` (`PublicPemBody*`):

| Condition | Why |
|---|---|
| The label is exactly `CERTIFICATE` or `PUBLIC KEY` | a `PRIVATE KEY` block of any prefix (`RSA`, `EC`, `OPENSSH`, `ENCRYPTED`) is never covered, and its header still flags |
| The matching END line must be found, within 2048 body lines | an unclosed BEGIN suppresses nothing rather than running to end of file. 2048 lines is 96 KiB of DER at openssl's 64 characters a line, about twice the largest certificate in current use (an SLH-DSA-256f signature, about 50 KB) |
| Every line between is pure base64 (`A-Za-z0-9+/=`), at most 76 characters, on consecutive file lines, and no longer than 1024 characters with its indentation | RFC 7468. One stray line (a `password=...`, a blank, a private-key header, a gap in a staged diff's line numbers) voids the **whole** block, so a half-valid block is flagged in full. The 1024 bounds what an open block holds, about 2 MiB, on both planes (`160/1030` PM3) |
| The decoded body is one DER `SEQUENCE` that accounts for every byte and whose elements fill it in a **public shape**: `SEQUENCE, SEQUENCE, BIT STRING` (a certificate) or `SEQUENCE, BIT STRING` (a public-key record), under either label | no private-key DER form has either: PKCS#8, PKCS#1 and SEC1 open with an `INTEGER` version, and an encrypted PKCS#8 key is `SEQUENCE, OCTET STRING` (`160/1030` PM2). So a private key's body under a certificate header (a mislabel, or an editor gluing one there) is still flagged, as is a random secret wrapped in forged headers. A check on shape from tags and lengths, stdlib only, not a certificate parse: it defends against an accident, not against someone building a key into a public shape |

Each certificate in a chain is judged on its own. In `--staged` mode a diff that
only adds body lines carries no BEGIN, so the block is read from the **index
copy** of the file and a line is exempt only if that whole block is valid there;
a file with no long base64 line among its added lines never reads a blob. Not
covered, deliberately: other PEM labels (`RSA PUBLIC KEY`, `CERTIFICATE REQUEST`,
`TRUSTED CERTIFICATE`) and a certificate escaped inside a one-line string.

### What an exemption still checks (115/380)

A glob in `.secretscanignore` skips a file for every rule. The scanners' own
test files are skipped on the stated ground that their fixtures are fictional,
and nothing held them to it: on 2026-11-06 a worker put four working private
keys into `tools/test_secretscan.py`, every check passed, and only a human read
caught it. So an exempt file keeps **one** narrow check, for what "fictional"
is meant to exclude: real private-key material. Every other rule stays skipped,
so a reasoned glob works as it always did.

It is **advisory**: a hit is reported and counted in the `secretscan advisory:`
line (so `floor.py`'s board carries it), and the exit code does not move. A
later item may make it blocking once the estate reads clean. The summary line
keeps its field set; `N file(s) by .secretscanignore` still counts the files
skipped, and a hit is a finding, not a new counter. `--disable
exempt-private-key` turns it off, and then the exempt file is not read at all.

Two shapes, both judged on the **decoded bytes**, so a fictional header, a
placeholder body, a certificate or a public key cannot trip it:

| Shape | A hit when |
|---|---|
| A PEM block | any `-----BEGIN ... PRIVATE KEY-----` label, a body of pure base64 on consecutive lines (raw, or quoted fragments) or on one line (with `\n` escapes, as `json.dumps` writes it, or literals joined by `+`), and the decoded bytes are a private key's DER outline. `OPENSSH PRIVATE KEY` needs a body that opens `openssh-key-v1\0`; `ENCRYPTED PRIVATE KEY` needs the encrypted PKCS#8 outline. A header alone, a truncated or random body, a Proc-Type (traditional encrypted) block and a closed `CERTIFICATE` are not hits |
| A bare base64 run | at least 100 decoded bytes (the floor is a cost bound; the outline is what excludes false positives) that decode to a `SEQUENCE` opening with `INTEGER` 0 or 1, then PKCS#8 (`SEQUENCE{OID..}`, `OCTET STRING`), PKCS#1 or DSA (five or more `INTEGER`s) or SEC1 (`OCTET STRING`, optional `[0]`/`[1]`), the children filling the `SEQUENCE` exactly; or that decode to `openssh-key-v1\0`, an OPENSSH key's body, `ssh-keygen`'s default (`160/1040` XK3). A certificate or public key opens with a `SEQUENCE` and matches none |

**Joined fragments.** A Python test writes a key as adjacent quoted strings, one
per line, so no single line is long enough to judge. A quoted base64 fragment is
joined to the lines straight after it until a line that is not a fragment, a
line ending `,` or `)`, or a padded `=`. It is worth the small state machine
because it is the shape the 2026-11-06 keys were written in (caught by a human
before they reached `main`, `160/1040` XK10). A comma ends the
literal, so a list of separate strings is never read as one key. A PEM block
and the same body read as a bare run are reported once.

**Known gaps, stated.** This is their one home; the code's comment points here
(`160/1040` XK7). A joined run is judged from its first character, so a key
that does not begin at a fragment is missed; two cases of that: a first
fragment shorter than 16 characters does not open a run, so the join starts at
the second fragment and judges the key from the wrong byte, and a key split
across two literals on one line (`"MIIE…" + "…"`) outside a PEM block is judged
per literal (`160/1040` XK11). A bare run under 100 decoded bytes (an Ed25519
key) is missed, though its PEM form is caught. Base64url (`-` `_`) runs, PGP
private-key blocks, and a key split over comma-separated literals are not read.
An exempt **binary** file (a `.der` key) is never read: the reader stops at a
binary first chunk (`160/1040` XK15). In `--staged` mode only the **added lines** are read (no
blob), so a key is seen if its lines were added together; the CI run reads the
whole file and prints anything the hook missed. Cost: the file is streamed
through the 020/370 reader, a joined run is capped at the PEM bound (about 150
KiB), and a hit is held as a redacted finding under the findings cap, so
memory stays bounded; run time is linear in the line (no pattern retries from
every `BEGIN` marker or across a run of padding). An excerpt names the form and the decoded length and
never the key. Tests: `tools/test_secretscan.py` (`Exempt*`); the key shapes in
them are **built at test time** by `synthetic_private_der`, never written down.

### Vouching for one value (320/140)

A generated JSON file cannot carry a marker: JSON has no comments. A glob would
blind every rule to a file whose whole point is to be scanned. So a value the
repo has already judged (a resource's own name, a dated source filename) can be
vouched for **by value**, in `.secretscanvalues` at the repo root, one entry a
line:

```text
# Disk names from the resource export: identities, not credentials.
<sha256 of the exact token, 64 hex>  data/summary.json
<sha256 of the exact token, 64 hex>  data/assets/*.json  # review-by: 2027-06-30
```

**Get the line from the scanner, never by hashing a value yourself.** Typing a
value into a shell leaves it in the history, and the token the scanner sees is
rarely quite the one you would copy. A blocked run names the command:

```sh
python3 tools/secretscan.py --value-entries data/summary.json   # or --staged
```

It prints the digest and path for each live finding a value may excuse, with
`path:line` on stderr so you can go and look at it. It never prints the value,
and it writes no reason: pasted as it is, the line is refused until someone
adds one. It exits 0 without judging, so a child's `flags` may not pass it.

| What | The rule |
|---|---|
| **Which findings** | `high-entropy` and `low-variety-entropy` only (`VALUE_RULES`). Never a named format or a private key: the shape alone says what it is, and turning that rule off does not make its key excusable here. Never `assigned-secret`: the key has already called the value a credential. A line where one of those fires has nothing left to vouch for |
| **The path** | an ignore-file glob, matched the same way. A path of wildcards alone is no path |
| **The reason** | an ignore file's grammar: a trailing `# reason`, or the comment stanza above. A date or punctuation alone is not a reason |
| **`review-by:`** | optional and warn-only, as in an ignore file, and on the same `deferments:` line |
| **A line that is not a whole entry** | a short or malformed digest, no path, no reason: it is **refused**, excuses nothing and is named by line number and fault. Its text is never printed, because the likeliest mistake is to paste the value where the digest goes. It is not a config error, as an unreasoned glob is: the finding it was meant for still blocks |
| **An entry that excused nothing** | reported on a whole-tree run, never red. A narrower run (`--staged`, a path, a rule turned off) says it did not judge |

Each excused finding counts as `by vouched value` on the `suppressed:` line (zero
printed), in the verdict (`all accepted`, never `clean`) and in `--json`
(`suppressed.by_vouched_value`; `vouched_values` has each entry's count). A digest
tells a reviewer nothing, so the report names the first place each entry excused
something: **open that line before you approve a new entry.**

**A digest is not a secret-keeper.** SHA-256 of a guessable value confirms the
guess: a machine name plus a date stamp can be tried in seconds, and the entry
outlives the value if the value is later removed. Vouch only for a value you would
be content to publish. Never use an entry to keep a real credential in the tree:
remove it and rotate it.

**Limits, stated.** The file is read from the working tree on every plane, as
`.secretscanignore` is, so an entry you forgot to stage passes the hook and blocks in
CI. Do not put the file in `.secretscanignore`: scanned, a value pasted into it
still blocks. The cost is one `low-variety-entropy` advisory per entry, as for
`.leakscanbinaries`. A commit message (`namescan`) is never vouched for. A private
key's base64 body, with no PEM header beside it, reaches the scanner as ordinary
entropy tokens and could be vouched for one token at a time. In a single line over 4
MiB a vouched token that straddles a read window is cut there, and the cut piece still
blocks. A finding past the 50,000 cap is counted as live, vouched or not.

### Bounded memory (020/370)

Peak memory is bounded by a fixed constant, independent of how large the tree
or any one file is — an estate probe once pushed this scanner to ~9 GB RSS
over a large repo and thrashed the machine running it; Mike's ruling: *"it
should not matter how much it scans it should no have this affect."* Three
mechanisms, each a fixed size chosen once (see the constants and comments
beside `_iter_numbered_lines`/`Tally.take_finding_slot` in the source):

- the file walk streams (`filewalk.py`: a streamed `git ls-files` inside a git
  work tree, else `os.walk` pruned in place) instead of building the whole
  tree's file list before scanning a byte;
- a file is read and decoded in fixed-size chunks, never held whole as bytes
  **and** a decoded `str` **and** a `splitlines()` list at once (the old
  shape); an overlong single line (no `\n` in sight) is scanned in
  overlapping windows instead of being buffered whole;
- the number of findings actually held in memory is capped
  (`MAX_MATERIALIZED_FINDINGS`, 50,000) — every finding past the cap is still
  **counted** (the exit code, the advisory count, and `--json`'s `counts`
  block all read the true total) but not built as an object, so pathological
  content can't make the findings list itself grow without bound. Hitting the
  cap prints how many more there were; it is never silent. Blocking and advisory
  findings have a cap each, and a finding an allow-marker, a vouched value or
  the same-token rule removes is removed before it is counted, on either side of
  the cap. Past it, a **blocking** finding is still named by path, line and rule,
  with no excerpt (`--json`: `suppressed.beyond_finding_cap.blocking_at`); one
  rule on consecutive lines shares a row. If those rows reach the cap as well,
  each further file gets one row with its count and line range (320/1210).

`tools/memprobe.py` measures a scanner's real (whole-process) peak RSS from
outside it; `tools/test_secretscan.py::BoundedMemory` is the regression guard
built on it, and the template every guard in `020/380` reuses.

### Usage

```sh
python3 tools/secretscan.py                 # scan the whole repo
python3 tools/secretscan.py --staged        # scan only staged additions (the hook)
python3 tools/secretscan.py path/to/file    # scan specific paths
python3 tools/secretscan.py --json          # machine-readable, for CI/composition
python3 tools/secretscan.py --value-entries data/x.json  # print .secretscanvalues lines (above)
python3 tools/secretscan.py --selftest      # prove the engine on this box
```

Exit codes follow the shared contract (`report.py`, below): `0` includes
advisory-only findings. Escape hatches mirror leakscan's: `# secretscan:allow:
<reason>` per line, a glob in `.secretscanignore` per path, one value in
`.secretscanvalues` where no marker can go, and `--disable <rule>` to quiet a
noisy rule (a named rule, `assigned`, `high-entropy`, `low-variety-entropy`,
or `exempt-private-key`) while keeping the rest. `assigned` and
`assigned-secret` are one rule with two spellings, accepted in `--disable` and
in a scoped marker alike, and counted once in the summary line. A true
positive is never just exempted — **remove it, move it to the secret store, and
rotate it.**

## `licenscan.py` — the pre-publish licence gate

The third member of the publish triad. leakscan keeps personal data out;
secretscan keeps credentials out; both guard *content*. `licenscan` guards the
licence story: publish a repo whose licence is missing, self-contradictory, or
carries someone else's copyleft code and you grant the wrong rights (or, with no
LICENSE, none — the default is all-rights-reserved). Unlike the other two it is a
**pre-publish** check by purpose, and **opt-in** in the floor: a private repo
carries licence mess harmlessly; it only bites at the public boundary that
`AUTONOMY` already gates. So the registry runs it, blocking, on the pre-commit
hook and on CI only for a repo whose `.atelier-floor.json` declares a `licence`
(atelier's does); a repo that declares none is skipped on both planes.

### Three checks, rising specificity

| Check | Catches | Severity |
|---|---|---|
| **LICENSE present + recognised** | an open repo with no LICENSE (all-rights-reserved by default), or a LICENSE body no known SPDX licence matches (read as a declared custom licence since 2026-08-05 — the per-file header checks keep running; only declaration comparison is skipped) | high (no LICENSE, blocks) / medium (unrecognised, advisory) |
| **Declarations agree** | metadata that names a *different* licence than LICENSE — `pyproject.toml`, `package.json`, `Cargo.toml`, `*.gemspec`, `setup.cfg`, a README shields.io badge — i.e. the repo contradicting itself; or a declaration that is not a recognised SPDX id at all | high (contradiction, blocks) / medium (unknown id, advisory) |
| **No incompatible header** | a file with an `SPDX-License-Identifier` differing from the repo licence — copyleft (GPL/AGPL/LGPL/MPL) into a permissive repo is a **block** (can't be relicensed on publish); permissive-into-permissive is a warn, reported without blocking | high (blocks) / medium (advisory) |

The compatibility judgement is deliberately **conservative** — it flags for a
human, it is not legal advice, and it does not encode the deep cases (e.g.
Apache-2.0/GPLv2). It encodes the one that bites in practice:
copyleft-into-permissive.

### Two responses (115/290, 2026-10-16)

A finding carries a **response** as well as a kind, derived from its severity,
and only one response touches the exit code:

| Response | Severity | Findings | Exit code |
|---|---|---|---|
| **block** | `high` | no LICENSE, a declaration contradicting it, a copyleft header in a permissive (or custom) repo, a failed `--expect` | `1` |
| **advisory** | `medium` | a permissive header differing from the repo licence, a LICENSE or declaration the scan cannot read as a known SPDX id | `0` |

Until 2026-10-16 the docstring and this section called the `medium` findings a
*warn* ("friction, never a silent pass") while the code counted every one toward
exit 1, so a warn blocked a publish. Mike ruled 2026-10-16: *make the warning
real.* The blocking set did not move; the `medium` findings are now shown in a
`🟡 ADVISORY FINDINGS` block of their own, which shares no wording with the
blocking block. A severity the tool does not know as advisory blocks. The tier
ships with its consumer, the way `secretscan`'s does: `licenscan` prints
`licenscan advisory: N finding(s)` on **every** run, zero included, and
`floor.py`'s board reads it into a `🟡 N advisory finding(s)` count from that
run's output (no state file). `--json` carries `blocked`, `counts` (`blocking`,
`advisory`) and a `response` on each finding; `clean` keeps its meaning of
nothing found at all.

### Usage

```sh
python3 tools/licenscan.py                      # scan the repo in cwd
python3 tools/licenscan.py path/to/repo         # scan a specific repo root
python3 tools/licenscan.py --expect Apache-2.0  # assert the licence (CI); fail if LICENSE differs
python3 tools/licenscan.py --json               # machine-readable, for CI/composition
python3 tools/licenscan.py --selftest           # prove the engine on this box
```

Exit codes follow the shared contract (`report.py`, below): `0` includes
advisory-only findings and `1` means publish blocked. Escape hatches mirror the
others': `# licenscan:allow: <reason>` per line (a deliberately dual-licensed
file, or a header in test data), a glob in `.licenscanignore` per path. `#
licenscan:allow:<kind>: <reason>` exempts one kind only (`mismatch`,
`incompatible`, `unknown-declaration`, `unknown-license`), so a marker written
for a permissive mismatch no longer covers a copyleft header (`115/080`). The
other two kinds, `no-license` and `expect-mismatch`, take no marker. A
scope naming none of the kinds still exempts the whole line, as it always did.
Because it's a publish gate, wire it into the **pre-publish** scrub (alongside
the leak/secret pass) and CI's release job. The floor's own per-commit hook runs
it too, but only where the repo has declared a `licence`; declaring one is the
repo saying it is publish-ready, and that is the one switch.

## `conflictscan.py` — no unresolved merge-conflict marker reaches history

One of the checks with `advisory=None`: a committed conflict marker is never
correct, at any repo's stage of adopting the check, so it has no soft form —
the same severity class as `secretscan`, not the first-of-kind advisory
rollout `datescan`/`wrapscan`/`spellscan` used. Grounded in a real incident
(roadmap `320/200`): a bad merge fenced two records inside `<<<<<<< HEAD` /
`=======` / `>>>>>>> <sha>` in a **public** repo, the floor was green on
every commit, and nothing mechanical read a line as a conflict marker until
a human happened to open the file a day later.

### Four marker shapes, two of them gated

| Marker | Shape | Flagged |
|---|---|---|
| **opener** | `^<<<<<<< ` | always |
| **closer** | `^>>>>>>> ` | always |
| **base** (diff3) | `^\|\|\|\|\|\|\| ` | only inside an OPEN region |
| **separator** | `^=======$` (exactly seven `=`) | only inside an OPEN region |

A bare `=======` line is also a valid Markdown/RST setext heading underline —
`wrapscan`'s own doctrine files use exactly this shape. The separator (and
the diff3 base marker) is a finding only when an earlier, still-unclosed
`<<<<<<< ` opener has been seen in the SAME file — a standalone heading,
however wide, never sits after one. Combined with requiring the separator's
length be exactly seven characters (not "three or more"), the two checks
close the gap either leaves alone on its own. Stated residual: an opener with
no matching closer before end-of-file leaves the REST of that file read as
still-open, so a later, otherwise-innocent separator downstream also flags —
the opposite direction from `wrapscan`'s own "unclosed fence" residual, and
accepted here because a file that opens a conflict and never closes it is
already the failure this check exists to catch. Two more residuals (160/320
RC7): markers widened by the `conflict-marker-size` gitattribute are never
flagged, since every shape is exactly seven wide; and a UTF-8 byte-order mark
before a line-1 opener hides that opener, so only the closer blocks.

Unlike the Markdown-only doc scanners, this one runs over **every tracked
file type** (matching `secretscan`'s/`leakscan`'s own whole-tree shape,
a file with a NUL in its first 8 KiB skipped as binary) — a bad merge can fence a marker into
source or config just as easily as a doc. It also carries no fenced-code
exemption: a doc that legitimately quotes a marker at the START of a line
needs the ordinary allow-marker, the same route this scanner's own grounding
item needs for the lines it quotes.

### A fifth shape: tool-call markup saved into a file (`320/490`, blocking since `320/780`)

Files written with the harness's file-write tool sometimes end in the call's
own closing markup (a last line of just the content tag's closer, then the
invoke block's), saved into the body. It silently corrupts a record, a doc or
an agent memory, and no scanner saw it. A line at column 0 that is exactly
either closing tag (an allow-marker may trail it), or that starts with an
opening `invoke name=` or `parameter name=` tag, is a `tool-markup` finding.

It **blocks**, like the four conflict shapes, since 2026-11-29 (`320/780`). It
landed on the **advisory tier** `secretscan` and `licenscan` have, because the
estate held frozen instances this scan had not met and a blocking rule would
have redded a child on its next CI run for a file it may not touch. The flip
waited for a read-only probe of every repo under the estate root to read zero
unexempted findings, which it did (31 repos). The always-printed line
`conflictscan advisory: N finding(s) — reported, not blocking.` stays, always
0 now, so `floor.py`'s count read keeps a known zero. Escape hatches are the
shared two: `conflictscan:allow: <reason>` on the line (a comment after the
tag, for a doc that quotes it on purpose) and a reasoned glob in
`.conflictscanignore` (this repo exempts its two frozen session records that
carry the leak; a record is history and is not rewritten).

### Usage

```sh
python3 tools/conflictscan.py                 # scan the whole repo
python3 tools/conflictscan.py --staged        # scan only staged additions (the hook)
python3 tools/conflictscan.py path/to/file    # scan specific paths
python3 tools/conflictscan.py --json          # machine-readable, for CI/composition
python3 tools/conflictscan.py --selftest      # prove the engine on this box
```

Exit codes: `0` clean · `1` conflict-marker or tool-markup
findings, commit blocked · `2` usage/config error — no `--warn`, since the
conflict markers have no soft form. Escape hatches mirror
the others: `# conflictscan:allow: <reason>` per line (a doc quoting the
markers at line start) and a glob in `.conflictscanignore` per path.

## `worktree.py` — one worktree per line of work

`method/CONCURRENCY.md` says every independent line of work gets its own git
worktree — own checkout, own branch, **outside iCloud** (a live `.git` index in
iCloud corrupts under sync) — reconciling on `main` via PR/merge. Said once
that's easy; at 11pm it's the forgotten rule. This makes the right thing the
one-liner and bakes the guards in.

| Command | Does | Guard it encodes |
|---|---|---|
| `worktree start <feature>` | checkout at `~/worktrees/<repo>-<feature>`, branch `<feature>` | **refuses an iCloud base**; branches off the integration branch so a line never inherits a half-done branch |
| `worktree list` | every worktree + ahead/behind, dirty, age | flags **stale** (diverged for days = merge hazard), **dirty** (leaked file handle) and **unreadable** (git could not read it, so its state is unknown, never clean) trees |
| `worktree land [<feature>]` | push the branch + open a PR back to `main` | refuses to land `main` onto itself or with uncommitted changes; falls back to a local-merge instruction when there's no remote |
| `worktree remove <feature>` | `git worktree remove`, guarded | **refuses to delete uncommitted or unmerged work**, or a tree git cannot read, without `--force` — losing work is the failure mode the whole doctrine exists to prevent |

### Usage

```sh
python3 tools/worktree.py start perf-harness   # fork a line of work
python3 tools/worktree.py list                 # hygiene view (--json for tooling)
python3 tools/worktree.py list --check         # exit 1 if any tree is stale, dirty or unreadable (CI/hooks)
python3 tools/worktree.py land perf-harness    # push + PR back to main
python3 tools/worktree.py remove perf-harness --delete-branch
python3 tools/worktree.py --selftest           # prove the guard logic offline
```

Zero-dep, `--json` on every command (the orchestrator seam), fail-safe exit
codes (0 ok · 1 a guard tripped · 2 environment error). Real-world side-effects
stay serialised: this forks *build-time* lines only — applying a change to a live
device is still one-at-a-time and announced (CONCURRENCY "the safety rail").

## `pins.py` — the fleet view of who is stale on the doctrine

`method/PROPAGATION.md` makes staleness observable one repo at a time: each
child's `CLAUDE.md` carries a pin (`atelier@<SHA>`) and a session-start drift
check. That is per-child and pull-based — a child only shows it's behind when a
session opens in it. `pins` is the roll-up: stand in atelier, get one answer to
"across the whole fleet, who is behind, and by how much?".

It is deliberately **read-only**. Bumping a pin stays a per-repo
human-in-the-loop act (PROPAGATION §5 — read the delta, judge it bears on that
repo, then move the pin). This tool never edits a child; it turns per-child
observability into a fleet view and nothing more.

| Status | Means | Mark |
|---|---|---|
| `current` | pin == atelier HEAD | ✓ |
| `behind` | pin is an ancestor of HEAD — N house commits since | → |
| `ahead` | HEAD is an ancestor of pin — child pinned newer (atelier not pulled here?) | ! |
| `diverged` | neither is an ancestor — pin on a different history | ✗ |
| `unknown` | atelier has no such object — bad/rewritten pin, or unfetched | ? |
| `no-pin` | `CLAUDE.md` exists but names no atelier pin | · |
| `remote-unread` | `--child-ref remote` only: the child's published mainline could not be read (fetch failed, or no default branch known); no pin is reported, and the run exits 2 | ⊘ |

**Where a child's pin is read** (`320/1050`). By default from the child's working
tree: offline and fast. A sweep's workers bump the pin from a worktree and push, so
the child's own checkout keeps its old pin until someone pulls it, and mid-sweep
the tree reports gaps the fleet has closed (one measured run read 15 of 23 children
943 behind where their published `CLAUDE.md` was 3 to 7 behind). `--child-ref
remote` runs `git fetch --quiet origin` in each child (remote-tracking refs only:
never a pull, nothing in the child's branch or working tree, which may hold another
session's work), takes the default branch from `origin/HEAD` (else `origin/main`),
and reads `CLAUDE.md` there with `git show`; the floor-copy comparison reads the
same text. The fetch has a 120-second limit and never prompts. Both modes carry
both readings in `--json` (`local_pin`, `remote_pin`, `remote_ref`,
`remote_state`, `pin_differs`, and `child_ref` at the top) and mark a child whose
two differ in the table; in the default mode the published reading is the last
fetched ref, so it can itself be stale. A sweep (`skills/fleet/sweep.md` steps 1
and 6) and the plan (`skills/fleet/plan.md`) read with `--child-ref remote`. The
child's remote is assumed to be named `origin`, as atelier's is, and `--floor`
(offline) refuses the flag.

### Usage

```sh
python3 tools/pins.py                    # discover children under atelier's parent, report
python3 tools/pins.py --log              # also print the commits each stale child would inspect
python3 tools/pins.py --child ../ros     # report only named repo(s) (repeatable; skips discovery)
python3 tools/pins.py --root ~/code      # search a different root (repeatable)
python3 tools/pins.py --child-ref remote # read each child's pin at its published mainline (fetches each child's remote), not its working tree
python3 tools/pins.py --json             # machine-readable, for a dashboard / CI gate
python3 tools/pins.py --check            # exit 1 if any child is not current, or from 2026-12-09 its floor copy fails (CI/hooks)
python3 tools/pins.py --floor --child . # a child's own floor-copy verdict, offline: 0 verbatim, 1 differs, 2 no answer
python3 tools/pins.py --selftest         # prove the parse + classification offline
```

The default search root is the estate root when set (`ATELIER_ESTATE_ROOT`, or
else the git config `hooks.atelierEstateRoot`; see `estate.py`), else
the folder holding atelier's main checkout. With the setting on, a directory
under a search root that is not a repo is treated as a group folder and walked
one level deeper, and only one: repos are never descended into, and hidden or
symlinked folders are skipped by name. The stderr funnel gains a line saying
which group folders were walked and what was skipped (`320/660`). Unset, discovery
and its output are unchanged. `floorfleet` and `signfleet` share this discovery.

### The floor-copy report (`160/340`)

Every child inlines atelier's safety floor between `stamp:begin` / `stamp:end`
markers, and until this nothing reached that copy: a pin bump with no re-copy
reddened nowhere (`020/215` LR4, `160/340` FV3 and FV11). For each child with a
pin, `pins` now compares the copy with the canonical `floor` region, using
`stampscan`'s own comparison (`find_stamp_blocks`, `extract_region`,
`evaluate_block`), and lists the result under the pin table:

| Copy | Means | Mark |
|---|---|---|
| `identical` | word for word the floor at the child's **own pin**, placeholders filled | ✓ |
| `drift` | differs: an edit, a compression, an unfilled placeholder, a re-wrap | ✗ |
| `skipped` | a legacy reading: a `stampscan:allow` marker skipped the comparison. The floor's own stamp no longer honours one (`160/340`), so no floor copy reads this today | ! |
| `unstamped` | no `stamp:begin source=docs/method/PROPAGATION.md region=floor` in `CLAUDE.md`, so there is no copy to find | ✗ |
| `no-reference` | the pin predates the floor region markers, or is not in this checkout | ✗ |
| `malformed` | the stamp markers are broken | ✗ |

**The reference is the floor at the child's own pin**, read with `git show
<pin>:docs/method/PROPAGATION.md`, not today's text. A child pinned in the past
is lawfully verbatim to what it pinned; judging it against today's text would
red every stale child for being stale, which the pin table already reports as
`behind`. The row says `floor moved since the pin` when the text itself has
changed since, so a copy that is verbatim but out of date shows as both. The four
placeholders a child fills (`<SHA>`, `<atelier-path>`, `<visibility fact>`,
`<visibility check>`; `<owner/repo>` at a pin before 2026-11-16) are read from
the child's own lines and put back before the comparison, because `stampscan`
compares literally and a filled copy would otherwise never match; a placeholder
left unfilled is `drift`. **`identical` speaks for the text around the slots, not
for what is in them**: a slot takes up to eight lines of any text, so the report
prints each fill beside the state, says when a `<SHA>` fill is not the pin, and
`--json` carries the fills whole (`copy_fills`). A git repo under the search root
with no pin is in neither table; the last line names those, and `--json` lists them
in `no_pin_repos` (`160/1240`, CB8 and CB9).

**Report-only until 2026-12-09, then blocking** (Mike, 2026-11-09: *"The approve
the report only option for 1 month and then we move to blocking per option 2"*,
option 2 being *block any repo whose copy differs*). `COPY_BLOCKS_FROM` is one
dated constant compared with the UTC clock, in the style of `leakscan`'s
dated cut-offs: no flag, env var or config key moves it, and the date prints on every run
and in `--json` (`floor_copy`). From it a `drift` copy fails `--check` and the
exit code like a stale pin. Four states block, not only `drift`: Mike's answer
of 2026-11-09 to a later ask, *"Require a stamp by 9 Dec"*, adds `unstamped` (no
stamp to compare), `no-reference` (an old pin, which bumping the pin fixes) and
`malformed` (a broken stamp is not one). The line says what each needs. Two
states are still only reported: `skipped` and `unchecked` (CLAUDE.md unreadable).
**An archived repo is exempt**, since it can no longer be stamped or re-pinned.
`pins` asks GitHub (`gh repo view`, under `--head` too) only about a child that
would otherwise fail, before the date as well as after it, so a clean fleet makes
no call; if GitHub cannot be
reached, or the repo has no GitHub remote, the child is not exempt and its line
says the archive state was not established. `--json` `floor_copy` carries
`would_fail`, `failing` and `archived_exempt` beside `differing`.
The fleet view runs from atelier; `--floor` (below) is the same comparison for
a child to run on itself.

### A child's own floor check (`--floor`, `450/010` row 10)

Two estate children each wrote a verifier of their own for one question, *is
our inlined floor word for word atelier's at our pin*, because `stampscan` cannot
answer it in a child (`320/160`: `source=` resolves only inside its `--root`,
and a filled placeholder reads as drift). The report above already answers both,
so `--floor` is that comparison alone:

```sh
python3 <atelier>/tools/pins.py --floor --child .          # from the child's root
python3 <atelier>/tools/pins.py --floor --child . --json   # one verdict per child
```

| Exit | Means |
|---|---|
| `0` | every copy is `identical` to the floor at its own pin |
| `1` | a copy is `drift`, `unstamped`, `malformed` or `skipped`: re-copy it |
| `2` | no answer: no pin, a pin this checkout does not hold, a pin from before the region was marked, CLAUDE.md unreadable, no atelier checkout. Never a pass |

It differs from the fleet report in three ways, each deliberate. **The pin's
staleness is not asked**: a stale pin is a deliberate bump, not a finding, and
the row still says `floor moved since the pin`. **Nothing is fetched**: the
verdict reads the floor at the child's pin, which the checkout holds or does
not, so it runs offline (in CI, check atelier out with full history).
**The 2026-12-09 date does not apply**: it governs the fleet's `--check`; a
child asking for its own verdict asked to be told now. `--child .` resolves
to the child's own name. The fleet report and `--check` are unchanged.

What it does not do, and a child's own verifier did, so a child that retires one
knows what goes with it: compare with the mainline before a pin bump, hold each
fill to a pattern (here a fill is free text, shown in the fleet report and not
judged), search for any other token shaped like a placeholder, and print a line
diff. `skipped` is in the table because the tool still lists the state; no floor
stamp can reach it since `stampscan` ignores an allow marker inside one, so a
verbatim copy that carries a marker reads `identical` and an edited one `drift`.

Discovery walks one level under each search root (default: the estate root when
one is set, else atelier's parent dir; see below for group folders)
for git repos whose `CLAUDE.md` carries a pin; atelier itself is excluded. An
unreadable root degrades to a warning, not a crash (fail-safe). Exit codes match
the others: `0` every child current · `1` at least one not current · `2`
environment error (not an atelier repo, HEAD unreadable, a named child missing) —
so a fleet it *couldn't* verify never reports green.

## `linkscan.py` — keep the doctrine's internal pointers resolving

atelier's architecture is **"thin anchor, fat pointer"** (`method/PROPAGATION.md`):
a child inlines a safety floor and *points up* to canonical doctrine; a doc states
a bearing and *points* to its case-law. The whole graph is only as sound as its
links. A relative link that 404s — a renamed file, a moved doc, a typo'd `#anchor`
— is a silent hole: the reader is told "see X" and X isn't there. `linkscan` is the
machine that catches it before a reader (or an adopter) does.

Scope is deliberately narrow — a sharp honest check beats a broad flaky one:

- **Internal links only.** `[text](path)` / `![alt](path)` with a relative or
  root-relative (`/…`) destination. External schemes (`http`, `https`, `mailto`,
  `tel`, …) and protocol-relative `//host` are **skipped** — verifying them means
  the network, which is a different, flakier tool's job.
- **File existence** — the path must resolve (relative to the linking file, or the
  repo root for a leading `/` — GitHub resolves those against the repository root
  too), to a real file *or* directory, with the **on-disk casing matched exactly**
  (a case-insensitive local disk hides a mismatch GitHub 404s) and the target
  **inside the repo root** (GitHub serves nothing above it — a `../…` that
  resolves on this machine is still a 404 for every reader). A link that leaves
  the repo gets the same `outside-root` verdict from a linked worktree or a group
  folder as from the main checkout, through `estate.py` (`320/180`, `320/660`).
- **Anchor existence** — a `#fragment` into a Markdown target (or same-file) must
  match a heading anchor **exactly** (GitHub fragment matching is exact —
  `#A-Section` never reaches `#a-section`; the report says what to write
  instead). ATX (`#`) and setext (underline) headings both mint anchors. `#L42`
  line anchors are line references, not headings, and are skipped; anchors into
  non-Markdown targets aren't validated (nothing to validate against).

Links inside fenced (` ``` `) or inline (`` `…` ``) code are ignored — they're
examples, not live pointers. Wiki-style `[[name]]` memory links aren't Markdown
links and are out of scope by design. A deliberately dangling pointer is exempted
with `<!-- linkscan:allow: <reason> -->` on the line, or a glob in
`.linkscanignore`.

**A child's inlined floor is not scanned** (`320/610`): in a repo that does not
hold `docs/method/PROPAGATION.md`, the text between `stamp:begin
source=docs/method/PROPAGATION.md region=floor` and `stamp:end` is atelier's
floor copied word for word. `stampscan` checks it against the canonical copy;
the child's tree cannot resolve the atelier-relative paths it names
(`method/TOOLBOX.md`), and the child cannot add an allow-marker without
drifting from the canonical text. So `pathscan` skips that block there. The
same path anywhere else in the file still reports, and where the canonical
source is in the tree (atelier itself) the stamped copy is scanned as before.

**Bounded on any single file** (`110/120`): a file is streamed line by line, not
held whole; no more than `MAX_MATERIALIZED_FINDINGS` (50,000) findings are built,
and every one past that is **counted** and printed (`…and N more broken link(s)`,
plus `--json`'s `findings_over_cap`), so the headline total and the exit code
stay true. The count prints on every run, a known `0` included, as in the other
guards' summaries. Each held finding carries at most 512 characters of target
and of detail, so the cap's byte budget holds for long links too (`160/640`
BP4). Each distinct
`(directory, link path)` is resolved against the disk once per scan, up to
50,000 memo entries; past that a pair is resolved again. Named residuals
(BP11): a link over 4 KiB can be lost at a window cut on a line longer than
256 KiB, the overlap being 4 KiB, and the basename index behind `suggest` still
grows with the tree, not the file.

### Usage

```sh
python3 tools/linkscan.py                 # scan the whole repo
python3 tools/linkscan.py docs/method      # scan a subtree / named files
python3 tools/linkscan.py --root . .       # explicit root for /… links + .linkscanignore
python3 tools/linkscan.py --json           # machine-readable, for CI
python3 tools/linkscan.py --selftest       # prove the engine offline
```

Exit codes follow the shared contract (`report.py`, below): `1` is at least one
broken link, and a scan it *couldn't* complete is `2`, never green. See the
residual note at the top for what it structurally cannot catch.

**Wiring** — unlike the licence gate, linkscan runs on both the **pre-commit
hook** and **CI**, always over the **whole tree** (not `--staged`): a link goes
stale when a *different* file is renamed or deleted, so the file to re-check is
rarely the one in the diff. It is cheap (stdlib, no network) so the hot-path cost
is negligible, and it is the one gate that catches a 404 *before* a push
publishes it. A repo that keeps its tree link-clean pays nothing; a deliberately
dangling pointer uses `linkscan:allow` / `.linkscanignore`.

## `sizescan.py` — keep cold content off the always-loaded files

A session resumes cold by reading a handful of files at the start — the roadmap
(what's open), the newest session files (where the last one stopped), the
README, the architecture note. `RECORD.md` prescribes the fix for when they
bloat — the **current-truth / history split** (open items stay; completed
detail moves to the board's store; a flat session log becomes one file per
session in `docs/sessions/`). The split works, but nothing *triggered* it: it got done once by hand and the
discipline decayed silently — a sibling roadmap reached 3000+ lines, each
finished item accreting a running log of how it got done, no signal firing.
`sizescan` is that missing signal.

**Cost is size × read-frequency (2026-07-20 ruling)**, so the enemy is never
fulsomeness — it is **cold content on the hot path**: content that is finished
(no longer live current-truth) yet still loaded every session. `sizescan` fires
on exactly that, and only where the fix is mechanical and lossless:

- **The cold-content gate** fires on **relocatable cold content** — a completed
  `[x]` item on a checkbox-worklog file (`ROADMAP.md`), whose whole remedy is a
  lossless move to `ROADMAP-DONE.md` (the current-truth/history split). The gate
  can never demand a reword: it fires only when a machine can name the fix as a
  move. It never fires on length.
- **The harvest-integrity gate** fires on a live state marker (`[ ]`, `[~]`, `⏳`)
  in a named archive store (`*-DONE.md`, `*-ARCHIVE.md`), which records finished
  history only.

**There is no size check.** sizescan once also reported a hot file's length
against a class reference point (`ROADMAP` ~300 lines, `SESSIONS`/`README`/
`ARCHITECTURE` ~250, `CLAUDE` ~200) as an advisory that never failed a build,
with a `sizescan:budget=N` marker to override it. Mike's ruling: "I specifically
do not want artibuary limits like a fixed kb or line count as limits because
that is contrary to the purpose", and asked what the advisory was for, he
answered "Remove it" (`115/270` c). The reference points, the marker and the
advisory output are gone. What that gave up, stated plainly: the advisory was
the only pointer to **prose-shaped cold content** (resolved narrative under an
*open* item) and to thinness, which a machine cannot name without guessing. They
are **detected by nothing**: no tool and no scheduled review looks for them
(`160/850`), and nothing in this tool points at them. A finding still prints
its file's line count as context, never as a trigger.

Scope, in two deliberate directions:

- **Cold content is looked for in `ROADMAP.md` only**, wherever it lives. The
  other current-truth names (`ARCHITECTURE.md`, the root `README.md` and
  `CLAUDE.md`) are no longer measured for anything; their first
  15 lines are still read, so that a hatch left in them is named as inert (below)
  rather than silently accepted. A nested `tools/README.md` is a reference index
  and is not read.
- **It ignores the append-only stores** — `ROADMAP-DONE.md`, `CHANGELOG.md`,
  `SPECS.md`, and anything under `sessions/`, `reviews/`, `decisions/`, or archive
  dirs — for cold content. Those are the *destinations* the split moves detail
  into. A named archive store inside one is still integrity-checked, and so is
  every file in the board's pre-split archive section,
  `docs/roadmap/990-done-before-the-split/` (`010/220`), where `archivecut`
  puts a cut `ROADMAP-DONE.md`.

**No marker and no ignore glob silences the cold-content gate, and from
2026-12-09 neither does the floor** (`115/270`, Mike's ruling: no repo keeps a
flat running log; the board is a list of work and its state, and the detail
lives in a standalone file). An unscoped `sizescan:allow`, a
`sizescan:allow:cold-content` scope and a `.sizescanignore` glob all leave a
file's completed `[x]` items gated; a glob no longer skips the file. A tracked
fixture roadmap that carries `[x]` lines is kept by fencing them (a fenced `[x]`
is an example, not an item) or by naming the file something that is not a
roadmap.

**The floor's report-only lane is barred from 2026-12-09** (`160/790` HX1, the
principal, 2026-11-09: *"Bar it"*, a child to convert). `floor.py` used to give
sizescan an `advisory` form, which kept a flat log with the gate printing and
not blocking, a lane the ruling's briefing had not named. `ADVISORY_BARRED_FROM`
in `floor.py` now bars it: before the date an `advisory.sizescan` declaration
still works and its floor line, `floorfleet` and `--json` (`barred_from`) name
the date; from it the declaration, in either spelling, is a config error and the
floor blocks. **`disabled` is barred from the same date** (`160/340`, the
principal, 2026-11-09, asked about two lowerings, an allow-marker inside a floor
stamp and `disabled` on the board check: *"Bar both"*):
`DISABLED_BARRED_FROM`, a separate table with the same date, treats a
`disabled.sizescan` entry the same way, and its floor line, `floorfleet` and
`--json` (`barred_from`, now also set on a disabled result) name the date until
then. A repo with no board needs no entry, since the gate passes on an empty
tree. A repo that has either entry converts its board (harvest the completed
items, or split the roadmap into a file per item) and removes it.

A floor `disabled` entry is a reason string or `{"why": ..., "review-by":
"YYYY-MM-DD"}`, the spelling `advisory` uses (`320/800`). A missing or passed
`review-by` warns on the floor line and the `floorfleet` board and never
changes the exit status; blocking on it is owed.

**One scope reduction is neither a hatch nor a glob, and is named.** A
`ROADMAP.md` under a store-named directory (`sessions/`, `reviews/`,
`decisions/`, `archive/`, `_archive/`, `intake/`) is not read for cold content.
The `suppressed:` line counts those files as `N roadmap(s) under a store
directory (not read for cold content)`, and `--json` carries it as
`roadmaps_in_store_dirs`.

**Two hatches still do something, only on an archive store.** A
`sizescan:allow` header that is unscoped, `harvest-integrity`-scoped, **or
scoped with a word the tool does not recognise** exempts the store's integrity
check, and a glob in `.sizescanignore` skips it. They are counted on the
`suppressed:` line. A scope the tool does not recognise (a typo of
`harvest-integrity`) is read as the
unscoped form, which is the additive rule `115/230` still has to rule on, so it
is also named under "Unrecognised scope (still exempting)", counted as
`N unrecognised scope(s) (read as unscoped)` and carried in `--json` as
`unrecognised_scopes`. A glob-skipped store's header is not read, so a stale
marker on one is not named.

**Every other hatch is present and inert, and the report names it (except on a
store a glob skips).** With the size advisory gone, a `sizescan:allow` on any
other hot-path file (it only ever quieted that advisory), a scope that does not
cover the file's own kind (`size-advisory`, `cold-content`, or
`harvest-integrity` on a roadmap), a `.sizescanignore` glob over a hot-path file
and a leftover `sizescan:budget=N` exempt nothing. Each is listed under "Inert
hatches" with its path (on a roadmap that carries cold content, under that
finding instead: `note: sizescan:allow header (unscoped) present and inert — it
cannot exempt cold content`), counted on the `suppressed:` line as `N inert
hatch(es) (exempt nothing)`, and carried in `--json` as `inert_hatches`. They
change no verdict and no exit code: remove them. No new exemption exists.
`size-advisory` stays a recognised, retired scope name so a stale
`sizescan:allow:size-advisory:` marker is not mistaken for the unscoped form,
which *would* exempt an archive store (`115/080`).

**The gate names what it counted.** Each flagged file lists every completed item
(`line 12: the item's text`, text capped at 60 characters, with control and
format characters dropped so a tracked item cannot repaint a terminal), so the
move to
`ROADMAP-DONE.md` is a lookup, not an inference. The listing is capped
run-wide at `MAX_MATERIALIZED_FINDINGS` (50,000, the number every scanner uses, a
shared convention and not a figure derived here; it bounds memory, not the
length of the report);
items past it are counted, never dropped silently: the report prints
`…and N more completed item(s), counted but not listed`, the `suppressed:` line
carries `N beyond the 50000-finding cap`, and `--json` carries each file's
`cold_listed` (`line`, `title`), its `cold_hatches` and two top-level fields,
`cold_items_over_cap` and `inert_hatches`.

### Usage

```sh
python3 tools/sizescan.py                  # report over the whole repo (cold content, archive integrity, inert hatches)
python3 tools/sizescan.py --root repo      # scan a child from atelier
python3 tools/sizescan.py --check          # gate: exit 1 on relocatable cold content or a live archive marker
python3 tools/sizescan.py --json           # machine-readable
python3 tools/sizescan.py --check --staged # the hook plane: staged copy of each roadmap / archive store the commit touches
python3 tools/sizescan.py --selftest       # prove the engine offline
```

**On the hook plane it reads the index** (`320/600`). Cold content and live
state are properties of a whole file, so `--staged` judges the **whole staged
copy** of each hot-path file or archive store the commit touches, not just the
lines it adds, and a deletion-only edit is judged too (it adds no line, yet it
can unbalance a fence). A file the commit does not touch is not read at the
hook: its state is CI's whole-tree read, which is unchanged.

**The gate has a narrow bite.** Cold content is a recoverable hygiene threshold
with a lossless fix — harvest the `[x]` item aside — so a bare `sizescan`
**reports and exits 0** (drop it in CI to surface findings without breaking a
build); `--check` gives it teeth, but **only on cold content and archive
integrity, never on length** (length is not reported at all). Exit codes: `0`
clean, or findings without `--check` (inert hatches are named but never change
it) · `1` cold content or a live archive marker present **and** `--check` · `2`
usage/config error (a scan that read nothing is never green — fail-loud, not
fail-open).

**Wired into the gate (2026-07-20).** `sizescan --check` runs in atelier's
`ci.yml` and the child `floor.yml` in cold-content mode. Because it gates only on
a lossless move, it is safe to stack: it can red a build only when the fix is
`git mv`-shaped, never when it would demand a reword.

## `reviewscan.py` — decision records state their review judgement

`REVIEW.md`'s remedy made *declining* a review an act: every durable design
record carries a `review:` line — a queued pointer or an explicit
`not warranted — <grounds>` — because a reader can disagree with a stated
judgement but not with a blank. This is the structural half of that rule: it
reds any record under a `docs/decisions/` directory, named on the
coordination-free `YYYY-MM-DD[-HHMM]-slug.md` scheme and dated on or after
**2026-07-21** (the day the templates began prompting for the field — frozen
records are append-only and never flagged), that carries no review line.
Presence only, by design; scope deliberately excludes roadmap headings (a lint
there fires on prose — the `2026-07-18-0820` record's grounds). Exemption
hatch: `reviewscan:allow: <reason>` on any line. A scan that matches no dated
record never prints "clean" (exit unchanged): it says "not in scope" where there
was nothing to check, and "read none of N", with a warning glyph, where the only
records are named `NNNN-slug.md`. Both planes count those, on the clean line's
output too: the tree's on CI, the staged ones on the hook. Deliberation:
`docs/decisions/2026-07-21-0744-review-line-artefact.md`.

**Check 3, warn only** (`320/440`): a file under `docs/reviews/` named for
**2026-11-10** or later should carry, above its first `##` heading, a
`board:` line naming its board item file (or `board: none — <grounds>`) and a
`Status:` line with an ISO date. A file without them prints a `⚠` stanza and
the exit status does not move, here or in any child; blocking would need its
own date and a fleet probe first. `--json` adds `review_header_warnings`.

```sh
python3 tools/reviewscan.py --root . .        # scan a repo
python3 tools/reviewscan.py --root . docs/decisions   # a decisions dir directly
python3 tools/reviewscan.py --staged --root .  # the hook plane: staged copy of each record / brief the commit touches
python3 tools/reviewscan.py --selftest        # prove it against fixtures
```

**On the hook plane it reads the index** (`320/600`). Both checks are
properties of a whole file (does the record carry a review line; does the brief
carry a deferred section with no verdict), so `--staged` judges the **whole
staged copy** of each decision record and review brief the commit touches. A
deletion-only edit that drops a record's review line is judged, which an
added-lines filter would miss. A record or brief the commit does not touch is
left to CI's whole-tree read.

A path arg may be a tree, a `docs/decisions/` dir itself, or a single record
file — an explicitly-named path is scanned, never silently matched by nothing
(the 2026-07-21 cold pass's RS1). The review line must carry a non-empty
value, and a `review:` quoted inside a code fence doesn't count (RS2/RS3).

## `publishscan.py` — no file whose publication weakens the repo is tracked

Every other scanner here asks *does this file contain something private?* This
one asks *does publishing this file, whatever it holds, help someone attack the
repo?* They come apart: `rpi`'s committed `.claude/settings.json` published the
exact list of commands an AI session runs **unprompted** — while going public
opened untrusted inbound (issues, PRs) into those sessions — and both content
scanners passed it correctly, because it holds no credential and no personal
fact. **The exposure was the file's presence, not its contents** (rpi F1,
2026-07-29; Mike ruled the same day that the allowlist is untracked
*everywhere*, not only on public repos, because a visibility-conditional rule
becomes wrong at the moment of the flip).

Patterns carry their provenance in the source: the `.claude/settings*.json`
pair is grounded in that finding; `.mcp.json`, `.env*`, `.envrc`, `.netrc`,
`.npmrc`, `.pypirc` and editor-local config are standard practice, named as
such rather than dressed up as findings. A second round (2026-10-03) added the
shapes a survey of the estate's tracked files found (runtime logs, local
databases, compiled-Python caches), plus standard-practice key, keystore,
history, dump, capture, tool-cache and OS-cruft shapes. Each entry says which
tier it is. What was considered and left out, and why, is listed once, in the
comment above round 2 in `NEVER_PUBLISH` (`tools/publishscan.py`); it is not
repeated here. Paths match with **case folded** (`.ENV` reds as `.env` does),
and `.*_history` and `._*` match the basename only. Hatch: a glob in
`.publishscanignore` — there is deliberately **no line marker**, because a
reason written inside a file that should not exist is an exemption no reviewer
would ever see. A glob matches the full path, case-sensitively, from the root
file only, and its reason is a trailing `# reason` on the glob's own line. Every run prints `suppressed: N never-publish path(s) by
.publishscanignore` (zero included), lists the first ten of them, and `--json`
carries them all in `suppressed`, so a broad glob cannot go green unseen.

```sh
python3 tools/publishscan.py --root .            # the tracked set (CI plane)
python3 tools/publishscan.py --root . --staged   # what this commit adds (hook)
python3 tools/publishscan.py --root . --warn     # advisory while a repo cleans up
python3 tools/publishscan.py --root . --history  # every path ever added (pre-flip)
python3 tools/publishscan.py --selftest          # prove it against fixtures
```

**`--history` is the pre-flip plane, and it is opt-in.** The default planes
read the current tree, but a flip publishes every path ever pushed. The
history plane applies the same rules and the same ignore file to every path
added on any branch, tag or remote-tracking ref. It reports each hit with the
oldest commit that added it, and says whether this checkout's index still
tracks it ("tracked in this checkout"; `tracked_at_tip` in `--json`) or it
lives in history only. The index is not a branch tip: a worktree parked on
another branch, or a staged `git rm --cached`, can differ from what the flip
publishes. The clean line counts the commits that added a path. A history-only hit cannot be untracked away; removing it
takes a history rewrite or a fresh history, and that is the owner's call before
the flip. It reads `git log --name-only -z` and not `rev-list --objects`,
because the blob walk prints one name per blob and drops every other path with
the same bytes. Its output is streamed, and only the hits are held. A shallow
clone is a broken scan (exit 2), and so is a `--root` that is not a git
repository. Replace refs and a graft file are switched off for every git call,
since both are local state that rewrites what the walk sees and the host
applies neither. It walks the clone's refs, not the host's:
pull-request heads the host keeps after a squash merge or a close, branches
deleted on the host after a push, and commits force-pushed over are never
fetched, so a clean run says nothing about them, though a flip can publish them
(they stay reachable by SHA until the host purges them). Clearing those is the
host's own purge path or a fresh history. `--history` and `--staged` are separate
planes and cannot be combined. The floor registry does not run it. It was added
with round 3's single shape, `*.egg-info/`, from the harvest of a flip's
transcripts (`260/090`); that shape was tracked at the tip of no sibling repo
when it landed.

On the default planes a tree with no git skips visibly at exit 0 — not a
fail-open, since nothing is tracked and so nothing can be published from it.
`--history` exits 2 instead: it is run by hand on the one repo about to flip,
where a mistyped `--root` would otherwise pass the gate having read nothing. Every *other* git failure (git
absent, repo corrupt) is exit 2: a broken scan is not a pass.

## `datescan.py` — absolute-UTC dating discipline (enforced; shipped first-of-kind)

Seam S3 (2026-07-22 invariant-candidates review): a dated record states
ISO-8601 absolute dates stamped from `date -u`, never a relative-time word
("today", "yesterday", "last week") whose meaning drifts with the reader's
"now" — grounded in a real miss, the standing correction that cost a
five-file sweep when a record was stamped from local NZ time instead of UTC.
Two checks over `docs/**` Markdown by default: a **relative-time-word
denylist**, and an **ISO/UTC shape check** (a non-ISO absolute date like
`23/07/2026` or `July 23, 2026`; an ISO-*shaped* date that isn't a real
calendar day, e.g. `2026-13-40`).

**Wiring: enforced.** The floor registry (`tools/floor.py`) runs it blocking
on both the pre-commit hook and CI, and `floor.py --list` prints it
`enforced`. It shipped first-of-kind and advisory-only (CI in `--warn`, kept
out of the hook until it had an independent review); the flip to blocking in
CI was Mike's ruling in `d24caec` (2026-07-23), after the cold review passed
and the docs re-baselined to zero genuine breaches, and the registry
(`40c7a22`, 2026-07-25) then put it on the hook plane too. On the hook plane it
runs `--staged` (`320/600`), exactly as `spellscan` and `wrapscan` do: the
staged copy is read from the index, whole, and only findings on lines the
commit **adds** are kept. CI keeps the whole-tree read.

Exemptions, deliberately generous (a false positive costs a comment; a noisy
scanner trains itself away): a fenced code block or blockquoted line (quoted
external text; a blockquoted line now reports, below), an inline
`` `code span` ``, and — the hard case — a
relative-time word immediately flanked by a matching quote pair (`"today"`)
is read as a MENTION (prose *about* the word) rather than a USE, exactly the
shape the rule's own worked examples use. This is a punctuation heuristic,
not a parser: unquoted prose about relative time still false-positives, and
is meant to be closed with `datescan:allow`. The rule's third clause — "a
dated maintenance edit carries its date" — is **not** mechanically checked;
naming an edit's intent isn't a shape a text scanner can see honestly, so
that clause stays caught at review, same honesty as sizescan's
prose-cold-content residual.

```sh
python3 tools/datescan.py                 # scan docs/** (default scope)
python3 tools/datescan.py --root . docs    # explicit — the CI invocation
python3 tools/datescan.py --warn           # report findings, always exit 0
python3 tools/datescan.py --json           # machine-readable
python3 tools/datescan.py --selftest       # prove the engine offline
```

Exit codes follow the shared contract (`report.py`, below): `0` includes
report-only findings and `--warn`; `1` is blocking findings without it. Escape
hatches mirror the sibling scanners: `<!-- datescan:allow: <reason> -->` per
line, a glob in `.datescanignore` per path.

### Blockquoted lines report, and never block (115/090)

A blockquoted (`>`) line never blocks, because it may be a quoted source's own
words. It is also the house's own callout style, so its dating used to pass
unseen. Now every check runs on it; each hit is listed in a `🟡 REPORT-ONLY
FINDINGS` block, counted on a line printed on every run, zero included
(`datescan advisory: N finding(s) — reported, not blocking.`), and carried on
the floor board as `🟡 datescan enforced`. None of them moves the exit code.
Two kinds of dating on a `>` line still print nothing: a `>` line indented
four or more columns (a quote nested under a list item) is read as indented
code first, and a bare "today" is not reported anywhere (below).
Code inside or beside a blockquote stays exempt, and an allow-marker or a
`.datescanignore` glob exempts a report-only hit as it does a blocking one.

Nothing that blocks stops blocking, as far as `test_datescan.BlockingSetPinned`
can see: it pins one fixture per check that blocked, plus the edges a one-line
narrowing would move (`>` after a list marker, in a heading, in a table row and
mid-line; each "today" cue and its window; both slash-date field orders and a
two-digit year). A narrowing it has no fixture for can still pass it. A bare
"today" with no date cue still passes
unreported: across the estate it is about 2,650 hits, nearly all the
"currently" sense, so a report of it would be a flood. `--json` keeps `clean`
and `findings` for blocking findings and adds `blocked`, `counts` and
`advisory`. Built on Mike's answer of 2026-11-03 ("Carry on to datescan").
Design and residuals: `datescan.off-rules.design.md`.

### The local date reports while UTC is on another day (320/270)

Records date in UTC, and a local date in ISO form looks the same. So on the
`--staged` plane, while this machine's calendar day is not UTC's, an added line
that carries the machine's date is listed as `local-date`, report-only. It is
right for a deadline or a day named in local time, and a line that names its zone
(`NZDT`, `+13:00`, "local time") is not listed. It is wrong for the day a record
was written: use `date -u`. CI never lists one.

## `wrapscan.py` — line-wrap / column hygiene (enforced; shipped first-of-kind)

Seam S1 (2026-07-22 invariant-candidates review): Markdown prose under
`docs/**` wraps at the house width; a line **materially over** it reds —
concretely at or beyond `LINE_LIMIT + 1` (86 cols at the shipped limit of 85).
Grounded in a real repeat: the same over-wide-line class shipped **three
cycles running** (`SL7` → `AC1` at 122 cols → `IR3`), each fix re-introducing
the next, because nothing mechanical caught a judgement the reviewer kept
re-making. This scanner is that column count.

**Wiring: enforced.** The floor registry runs it blocking on both the
pre-commit hook and CI, and `floor.py --list` prints it `enforced`. It shipped
advisory-only (CI in `--warn`, not in the hook, until reviewed); Mike's ruling
flipped it to blocking in CI in `4f1c10c` (2026-07-23), once the
doctrine-surface scope scanned clean, and the registry (`40c7a22`, 2026-07-25)
then put it on the hook plane too. On the hook plane it runs `--staged`
(`320/600`): it reads each staged Markdown file from the git **index**, whole,
so fence state is right, and reports only the lines the commit **adds**. An
unstaged draft on disk can no longer block someone else's commit, and a staged
over-long line cannot pass because its disk copy was fixed after `git add`. CI
keeps the whole-tree read.

Column length is a character count, honest for the house's ASCII prose but not
a true display-width measure (a stated Unicode caveat). Four exemptions,
each with its honest limit documented in-header: **fenced/indented code**
(the indented rule is per-line, so it also exempts some wrappable indented
prose — a false negative accepted over a false positive inside real code);
**table rows** (any `|`-bearing line — a bare heuristic, not a table parser);
**ATX headings**; **reference-style link definitions**; and **single
unbreakable-token overflow** (a URL/path/long identifier with no legal wrap
point in the overflow — this *will* let through prose that merely ends in one
long word, the accepted line-local trade-off). Setext underlines are correctly
not special-cased.

```sh
python3 tools/wrapscan.py                  # scan docs/** (default scope)
python3 tools/wrapscan.py --root . docs     # explicit — the CI invocation
python3 tools/wrapscan.py --warn            # report findings, always exit 0
python3 tools/wrapscan.py --limit 100       # tune the column limit
python3 tools/wrapscan.py --json            # machine-readable
python3 tools/wrapscan.py --staged --root . docs   # the hook plane: staged copy, added lines
python3 tools/wrapscan.py --selftest        # prove the engine offline
```

Exit codes follow the shared contract (`report.py`, below): `1` is findings
without `--warn`. Escape hatches mirror the sibling scanners:
`<!-- wrapscan:allow: <reason> -->` per line, a glob in `.wrapscanignore` per
path.

## `spellscan.py` — NZ-English spelling (enforced; shipped first-of-kind)

Seam S5 (2026-07-22 invariant-candidates review): `docs/**` uses NZ-English
spelling (artefact, organise, colour, behaviour…). The premise is that a
scanner catches the convention the eye skips — the mining found `artifact`
used 15+ times across `method/` despite the rule, caught as a finding only
twice; the class is **under-detected, not rare**.

**Wiring: enforced.** The floor registry runs it blocking on both the
pre-commit hook and CI, and `floor.py --list` prints it `enforced`. It shipped
advisory-only (CI in `--warn`, not in the hook, until reviewed); Mike's ruling
flipped it to blocking in CI in `4f1c10c` (2026-07-23), with the frozen record
stores netted by `.spellscanignore` rather than retro-spelled, and the
registry (`40c7a22`, 2026-07-25) then put it on the hook plane too. On the
hook plane it runs `--staged` (`320/600`): it reads each staged Markdown file
from the git **index**, whole, so fence state is right, and reports only the
lines the commit **adds**. An unstaged draft on disk can no longer block
someone else's commit, and a staged US spelling cannot pass because its disk
copy was fixed after `git add`. CI keeps the whole-tree read.

The denylist is generated from stem lists, one source of truth: an
`-ize/-ise` + `-yze/-yse` verb family (with a smaller `-ization/-isation`
subset that **excludes** stems whose noun is irregular — `recognize` →
`recognition`, not `recognization` — so it never invents a word), plus
hand-listed irregulars (artifact, the colour/behaviour/defence/centre
families, catalogue, favour, honour, fulfil). Matched case-insensitively as
whole words. **`license`/`practice` are deliberately excluded**: they are
US/NZ noun-verb homographs (NZ `licence`/`license`, `practice`/`practise`)
that need part-of-speech tagging to call correctly, and a bare heuristic would
false-flag every `LICENSE` heading and `SPDX-License-Identifier` — the honest
call is to leave them to review, documented in-header.

Exemptions are fenced/inline code, blockquotes and quote-flanked MENTION
(datescan's set before it began reading blockquotes, 115/090; spellscan still
skips them) plus two this class needs: URL/path tokens (slash-detected, so
`actions/upload-artifact` is exempt for free) and a small `ALLOWLIST_PHRASES`
for bare-prose API terms (`artifact attestations`, `upload-artifact`…);
ALL-CAPS tokens read as identifiers/filenames. Honest limit: a legitimate
API term in bare prose still false-positives and is meant to be closed with an
inline-code span, the allowlist, or `spellscan:allow`.

```sh
python3 tools/spellscan.py                 # scan docs/** (default scope)
python3 tools/spellscan.py --root . docs    # explicit — the CI invocation
python3 tools/spellscan.py --warn           # report findings, always exit 0
python3 tools/spellscan.py --json           # machine-readable
python3 tools/spellscan.py --staged --root . docs   # the hook plane: staged copy, added lines
python3 tools/spellscan.py --selftest       # prove the engine offline
```

Exit codes follow the shared contract (`report.py`, below): `1` is findings
without `--warn`. Escape hatches mirror the sibling scanners:
`<!-- spellscan:allow: <reason> -->` per line, a glob in `.spellscanignore` per
path.

## `archivecut.py` — one-file records, cut into their stores (`010/220`, `010/270`)

Not a scanner: a one-off converter a repo runs once. `docs/ROADMAP-DONE.md`
is cut into one `[x]` item file per entry in the board section
`docs/roadmap/990-done-before-the-split/`, whose `README.md` keeps the
archive's preamble, headings and every non-entry line verbatim with each entry
replaced by a link to its file. The cut proves itself first (a multiset over
every non-heading line, a byte-for-byte rebuild from the outputs, and every
re-pointed link mapping back to its original text) and moves the file whole
instead (`git mv`, route (b)) where the proof fails. The principal's pick,
2026-11-20: *"Split, fall back to move (Recommended)"*.

The one-file session log retires into `docs/sessions/`, files only (the
principal's pick, 2026-11-20: *"Retire SESSIONS.md"*). Each entry of
`docs/SESSIONS.md`, and of a frozen `docs/SESSIONS-ARCHIVE.md` where one is
left, goes word for word into the session file it links, right after that
file's `# ` heading, under the line "From the retired session log" and a
comment giving its source and line numbers; an entry linking no session file
gets a new file named for its date (`<date>-<HHMM>-<slug>.md` when it states
its time, a day counter in place of the time when it does not). Every line
that is not an entry goes word for word into `docs/sessions/README.md`,
fenced, under comments giving its line numbers. The proof (a multiset over
every non-blank line, every link mapping back, and a byte-for-byte rebuild of
each log from the outputs as written) must pass or nothing is written; there
is no fallback.

The board archive is looked for at `docs/ROADMAP-DONE.md` and at the repo root
(`ROADMAP-DONE.md`); `docs/` wins when both exist, and the other is left alone
(`010/280`). So is each session log, on its own: `SESSIONS-ARCHIVE.md` and
`SESSIONS.md` are taken from `docs/` first, else from the repo root, and the
two may sit apart. With both copies of one log, the plan names the other
("also exists and is left alone") and never touches it. A root log's links are
read from the root and re-pointed for the folder two levels down
(`../../README.md`), each mapping back exactly; its entries and the README
sections carry the root name (`SESSIONS.md`), and `--verify` follows it. The
tool re-points a path and never re-wraps prose, so a link that
now runs a line past the house width is listed in the plan under `WRAP`, with
its file and line, for the worker to wrap before the first commit. The label
line above each placed log entry fits the same width; session files written
under the earlier, wider wording still read back and verify.

Every tracked Markdown link to an archive or a retired log, both sides of
`](`, is re-pointed (a retired log's home is the folder's README). `--plan`
(the default) writes nothing, `--cut` does both, `--verify` rebuilds each cut
archive and retired log from disk and compares it with its last committed
copy.

## `harvestscan.py` — a removed roadmap item arrived somewhere (warn-only)

The third member of `sizescan`'s family, and the only one that loses work: an
item **removed** from `ROADMAP.md` that arrives nowhere. Every other check reads
a file as it stands; this failure exists only as a difference between two
versions. It fingerprints an item's *content*, never its title — a healthy
roadmap retitles and re-homes constantly, and title-matching was measured at a
near-total false-positive rate.

**Scoped, and the scope is why it is wired at all.** Unscoped it fired on one
roadmap commit in four and was shelved on its author's own counsel. Its cold
pass measured the variant the shelving never did, and the principal overturned
the verdict on that measurement (HV1, 2026-07-29): scoped to
`--only-bulk-deletes` — a change shedding ≥ 50 **net** lines from `ROADMAP.md` —
the whole history holds 6 in-scope commits, of which 3 warn, including the
incident that motivated it. Net, not delete-only: that incident was +48/−184.

**Bucketed, not quadratic (020/400).** The similarity pass used to compare
every candidate item against every survivor — O(items × survivors) in item
count, and past useful at estate scale (measured: 500 items ~21s, 5,000 did
not finish inside a 120s ceiling). It now builds an inverted word index over
the survivor set once per scan (once per revision under `--replay`), shared
by every watched file, and, for each candidate, only checks the
survivors its own rarest words could possibly reach at the survival
threshold — an exact prefix filter for a set-overlap join, not an
approximation, so it cannot change a verdict. In the typical case, on a
long-tail vocabulary, the work is bounded by the buckets a candidate's own
rare words touch rather than by the corpus size; the worst case is not
bounded that way, since on an all-common vocabulary a bucket can be most of
the corpus (HP3). The similarity formula has one spelling, `containment()`,
and the shared-word threshold is derived with the same comparison the check
makes (HP4, HP8). A `--against` value that starts with `-` is refused with
exit 2 rather than passed to git as an option (HP5).

```sh
python3 tools/harvestscan.py --root . --staged --only-bulk-deletes  # the hook plane
python3 tools/harvestscan.py --root . .        # working tree vs HEAD, no gate
python3 tools/harvestscan.py --against <rev>   # against another revision
python3 tools/harvestscan.py --replay          # re-measure over the whole history
python3 tools/harvestscan.py --selftest        # prove the matching logic offline
```

Exit codes: `0` always for findings — **warn-only, never blocking**, because its
similarity threshold is honestly ungrounded and a check that cannot ground its
constant may not red a build · `2` usage/config error.

## `pointerscan.py` — the queued-review pointer, refs-only and true (warn-only)

Three detectors on one parse of `ROADMAP.md`'s queued-review pointers, and the
review-bar gate for a new one (below):

- **grammar** — a pointer that seeds the reviewer's first question steers the
  pass it is queuing, against the ceiling `ROADMAP.md` and `REVIEW.md` both
  state. Fires on a question inside a pointer, plus a short list of
  reviewer-direction forms. Pass type and tier are **lawful** fields: they route
  the review; they say nothing about the delta's merits. It also fires on a
  pointer that names its delta's commits by citation alone ("the commits citing
  `X`", with no commit range and fewer than two written-out hashes), because a
  commit that touches the paths and does not cite the item is then missed
  (`PK21`); one start hash does not count as a bound.
  It also fires on a pointer whose delta carries **no recognised fixed bound**
  (`320/420`, turned round by `160/1930`'s `MB1`): a bound that is a ref
  (`<base>..HEAD`, `..main`, `..@`, "up to HEAD"), a branch or worktree name,
  only a start ("after `<sha>`", "since `<sha>`"), or no end at all moves after
  landing, so a later taker reviews commits the author never queued, its own
  included. The check names no list of moving spellings: it asks whether the
  delta clause (from its `*Delta:*` label to the next labelled part) holds a
  fixed one, so a spelling it has never seen is warned, not passed. Recognised:
  a hash range `a..b`; a commit or merge hash that is not only a start ("commit
  `a1b2c3d`", "up to and including `a1b2c3d`", a list; not after "after",
  "since", "from" or "between", and not a session or claim id); a commit named by
  what it does to the board ("the commit that lands this pointer", "the commit
  that closes `NNN/NNN`", "the commits that apply, add, record, ..."), which
  happens once; and a dated landing ("landed on `main` on 2026-10-03", "the
  merge of PR #126"), the weakest form, which names the landing and not the
  commit. A delta of paths alone is warned (`REVIEW.md` rule 4 names "paths and
  bound"); a pointer with **no delta line** is not read by this leg, because a
  queued mark that names no delta is a wait on something other than a review.
  An explicit ref is still named in the message. A pointer whose verdict has
  landed is not flagged. Known gap: a recognised bound beside a moving one
  ("`<sha>..HEAD`, queued by the commit that lands this pointer") reads as
  bounded (`MB2`, not yet ruled).
- **cycle state** — an item asserting a review is owed while carrying the verdict
  of the review that ran, with the state it is *actually* in named (reviewed,
  ruled, applied) rather than only the contradiction.
- **queue state** (`state`, added by `130/020`) — whether the state line counts
  true. Fires on a pointer whose own pass has run while it still wears the
  queued glyph, and on a queued review written as an ordinary open item with no
  glyph, which a count of the glyph misses.

The scope decision — **what makes an item a queued-review pointer** — is settled
in the module docstring on the four recorded specimens, and it is the load-bearing
part: the marker glyph alone misses the specimen that was still live when this
shipped. `harvestscan` imports that decision rather than keeping a second copy.

**The review-bar gate (`460/030`).** A pointer that is *new* against a base revision
(`--base`, default `HEAD`; an item the base did not hold as a pointer, or any open
item newly added to a `160-` review-owed section) is flagged when the intent record
it links (the links after its `Intent record` label; a link into `reviews/` is a
verdict, not a record) carries neither the review bar's three answers nor a
`review: not warranted — <grounds>` line. The answers are three labelled lines,
`Commitment:`, `Worst failure:` and `Why the floor misses it:`, each with at least
four words (`REVIEW.md` § *Whether work earns a review at all*); it checks an
answer is there, never that it is good. It also flags a second pass on a subject
that already has an open, unbriefed pointer (delta paths overlap), naming the
pointer to widen, unless the new pointer names it. A pass is **briefed** by the
fact, not the words (`BV1`): the pointer links a file under `docs/reviews/` whose
header `Board:` line names the item (the join `reviewscan` reads), or, with no
such file, says so in a mark in use ("Brief written", "Briefed <date>", "*Brief:*
written", "Review: brief [..]"); "No brief written", a claim to write one ("brief
only") and "briefed by the next session" are not marks. A linked file whose
header names another item (a verdict the pass applies) is not the brief. Existing pointers are never
failed. These are `grammar` findings marked `[bar]`, so `pointerscan:allow:grammar:
<reason>` exempts one (a pass the principal ordered carries his words there).
The run always prints a `bar check:` line saying what it read against, or
`NOT RUN` and why. `--staged` reads the index (every detector, the commit that
is about to be); `--block` makes only a bar finding exit `1` (exit `2` when the
gate could not run). The floor registry runs this tool with neither, so at the
hook the gate **reports and blocks nothing** until that line is changed.

It lints **no field into existence** anywhere — the 2026-07-18-0820 record
rejected a lint demanding a review line under every roadmap heading, and
`reviewscan` honours that refusal. This forbids content in one narrow,
self-identifying item type instead, which is a different rung.

```sh
python3 tools/pointerscan.py --root . docs   # explicit — the floor's invocation
python3 tools/pointerscan.py --json          # machine-readable; adds `counts` by rule
python3 tools/pointerscan.py --staged --block docs   # the commit gate, not yet wired
python3 tools/pointerscan.py --selftest      # prove the rules on the specimens
```

**Count by rule.** Every run prints a `by rule:` line, and `--json` carries
the same as `counts`: `state:unglyphed` (title says queued, state line not the
queued glyph), `state:landed` (verdict recorded, glyph still on), `state:done` (a
done item still wearing it), `grammar`, `cycle` and `bar`. Every rule is always
named, zero included, so two repos' counts compare. The fleet sweep reports this
per child (`skills/fleet/sweep.md` step 6e); `state:done` is the one with a single
right fix. A reason the count does not know lands in `state:other`, never lost.

Exit codes: `0` always for findings — **warn-only**; a pointer is fixable in the
commit that writes it, which is the one moment the fix costs nothing · `1` only
under `--block`, for a bar finding · `2` usage/config error (and, under `--block`
or `--staged`, no git base or index to read). Escape hatch: `pointerscan:allow: <reason>` anywhere in the
item, its reason starting on the same line, or on a board file's first line for the
whole file. Scoped to one detector,
`pointerscan:allow:<detector>: <reason>` (`grammar`, `cycle` or `state`) exempts
that detector only (`115/080`); a scope naming none of them exempts everything,
as it always did.

## `pathscan.py` — a repo path named in prose still resolves (warn-only)

A file rename breaks every **named** path reference outside the diff that
caused it — bare prose (`docs/method/REVIEW.md`) and backtick spans alike,
which `linkscan` cannot see because they are not Markdown links. `pathscan`
finds those references and confirms each resolves, trying repo-root-relative,
relative to the referencing file, and relative to its enclosing `docs/`, with
`.md`/`.markdown` appended under the directory-index convention. A `..` token
that resolves nowhere else is read through `estate.py`, so `../<sibling>/x.md`
gives the same answer from a linked worktree as from the main checkout, and from
a repo in a group folder when the estate root is set (`ATELIER_ESTATE_ROOT`, or
else `hooks.atelierEstateRoot`; `320/180`, `320/660`).

**Declared roots** (`320/010` class A). A repo laid out `src/<pkg>/` can add
anchors of its own in `.atelier-floor.json`, tried after the three above, never
instead of them:

```json
{"roots": {"pathscan": {"paths": ["src/mypkg"], "why": "src/<pkg> layout"}}}
```

`why` is required; each path must be a string naming an existing directory
inside the repo (no leading `/`, no `..`, not `""` or `.`, and not a symlink
that resolves outside). A bad declaration is a config error, exit 2; no `roots`
key means no extra anchors (`160/350` SP8).

Registry-promoted 2026-08-05 (PS5): it runs warn-only on every child's hook
and CI through the floor — the `--warn` sits in the registry template as one
visible argument, because dropping it *is* the estate-wide flip to blocking
and must never happen as a side effect. **Records are excluded by default**
(FR2, ruled 2026-08-23): `docs/reviews`, `docs/sessions`,
`docs/ROADMAP-DONE.md` (or the archive section it is cut into,
`docs/roadmap/990-done-before-the-split`), `CHANGELOG.md` and **every closed
board item** (`docs/roadmap/<section>/<item>.md` whose state line is `- [x]`,
read by `board.py`'s own parser; open, claimed and review-queued items and a
section `README.md` stay scanned, and an unreadable or malformed state line is
live, `320/880`) name the tree as it stood when they
were written and can never come clean without falsifying the record —
`--include-records` widens deliberately, and a records file named explicitly
as a path argument is always scanned.

**Bounded on any single file** (`110/120`): a file is streamed line by line, not
held whole, splitting on every line end Python's `splitlines()` honours (lone
CR, form feed, U+2028 and the rest, CRLF as one), so a lone-CR file is read line
by line too (`160/640` BP1, BP6). Only a stretch of 256 KiB with no line end of
any kind is scanned in overlapping windows. No more than
`MAX_MATERIALIZED_FINDINGS` (50,000) findings are built, each holding at most
512 characters of target and of detail (longer text is cut and says how much,
BP4); every one past that is
**counted** and printed (`…and N more finding(s)`, plus `--json`'s
`findings_over_cap`), so the headline total and the exit code stay true. The
count prints on every run, a known `0` included, as in the other guards'
summaries. A token is resolved against the disk once per file, up to 50,000
memo entries. The scheme-URL pattern runs in linear time on any line (BP9).
**Named residuals**: on a line
longer than 16 KiB the placeholder/URL/link-destination blanking is applied in one
pass per pattern rather than re-run after each blanked span, which differs only
for adversarial nesting such as `<a <b> c>`. On a windowed line, an allow marker
or a stub cue reaches only the window it sits in, so a marker at one end of a
256 KiB line does not exempt a path at the other (BP5), and a path token over
4 KiB can be lost at a window cut, the overlap being 4 KiB (BP11).

**Two shapes it handles rather than reports** (`320/010` class C, `320/170`;
residuals named by the `160/490` cold pass). A brace group such as
`docs/X-{A,B}.md` is **expanded and each alternative checked**; a group with no
comma (`{slug}`) or a token past 64 alternatives is skipped as a placeholder,
and a **file** may expand to at most 1,024 alternatives in all (the busiest real
file used 35): a token past that is skipped whole and **counted** on every run
(`… brace token(s) past the 1024-alternative per-file cap`, `--json`'s
`brace_tokens_over_cap`), so one hostile line cannot cost minutes. A finding
for an expanded token names the text as written. A `` `./x.sh run` `` span **with
an argument** is a command run from the reader's directory and is skipped like a
fenced block; a span holding **only** a `./` path is a citation and is checked
(put `pathscan:allow` on a bare command that is meant to be absent). **What
these cost**, named: a comma-less group drops its whole token, directory prefix
included; a path written directly against a brace is not seen (the spaced form
is); a group with a space after its comma, a nested group and an unbalanced
brace still truncate or skip; the `./` rule reads backtick parity on one line,
so a double-backtick span or one that wraps answers differently; an expansion
can name a path outside the root (existence only, no content is read); and a
quantifier or format string in a group expands to targets nobody wrote.

A path followed at once by the words "(private repo)", as in
`` `docs/x.md` (private repo) ``, is **no longer flagged** (`320/170`): the line
says the path is in another tree. Only that path is skipped, not its line, and
only for those words. The cost: a stale path of this repo's own that carries
them is not reported.

### Usage

```bash
python3 tools/pathscan.py --root . docs      # the floor's shape
python3 tools/pathscan.py --include-records  # widen into the records
python3 tools/pathscan.py --selftest
```

Exit codes: `0` clean · `1` findings (suppressed by `--warn`, the registry
default) · `2` usage/config error. Escape hatches: `pathscan:allow: <reason>`
on the line, or a reasoned glob in `.pathscanignore`. **What it cannot see**:
prose that names a path without its extension or in a reworded form; a path
that resolves to the *wrong* file after a swap; see the module docstring for
the reviewed false-positive/false-negative modes.

## `indexscan.py` — a hand-maintained index names every file it maps (warn-only)

A hand-maintained index — a decisions index, a session log kept as an index
plus detail files, a tool or instrument catalogue — can drift from the
directory it maps in three ways. **Listed but missing** was already
guarded and is not re-checked here: `linkscan` fails a Markdown link to a file
that is not there, and `pathscan` reports a backtick-named path that does not
resolve. **Unlisted** was guarded by nothing: a file committed into the
directory that the index never names is invisible to every session that reads
only the index, and a link checker has nothing to fire on when there is no
link. `indexscan` adds that direction (board `200/010`, option C as ruled; the
census found 22 such indexes of 7 kinds across 14 repos, none guarded against
it; `320/430` is the same class filed from a child).

**Opt-in, per index.** An index declares what it maps in one whole-line HTML
comment near its head, invisible when rendered:

```markdown
<!-- indexscan:maps dir=sessions match=*.md before=2026-07-11 -->
<!-- indexscan:maps dir=. match=*.py exclude=test_*.py -->
```

The first line is an example, not atelier's own sessions declaration, which
carries no `before=`. `dir=` is relative to the index file (`.` for an index
inside the directory it maps) and must stay inside `--root`, through a symlink
too (exit 2 otherwise). `match=` and `exclude=` are comma-separated globs on
each **entry's name**, with no braces (`{a,b}.md` is refused, exit 2, since a
glob here would split it into two that match nothing); an entry is a file or a
subdirectory directly inside `dir`, so an instrument that is a folder is one
entry. `before=` is the frozen-record precedent: an entry whose name starts
with an ISO date earlier than it is blameless, both for being listed and for the
date rule below (a line that links one is not date-checked, and counts under
`by_before` when it would have fired, because every remedy for it edits a frozen
record). The index file itself is always excluded. A file with no declaration is
never checked, so the scanner cannot red a repo that has not declared one — an
undeclared tree prints that it checked nothing and exits 0. The one exception:
a line that *starts* like a declaration (`<!-- indexscan:maps` at a line start,
outside a fence) in any Markdown file must parse, or the scan exits 2, and the
floor blocks on that on both planes even in a repo that never adopted the
guard. A file that must quote the raw syntax at a line start goes in
`.indexscanignore`. The summary line counts declarations whose `match=` finds
nothing in a non-empty directory, so a dead glob shows as a number.

**Listed** means a Markdown link (inline or a reference definition) resolving
to the entry or into it, or an inline code span (whole, or its first word)
naming it relative to the mapped directory, the index's directory or the root.
Fenced code is skipped: a usage example is not a catalogue entry. Only fences:
an indented code block or an HTML comment counts as listed, and an
angle-bracket destination holding a space (`[e](<x/e f.md>)`) is not read.

**Exemptions** are counted on every run, known zeros included. An allow marker
lives **in the index**, where its readers see it: an HTML comment carrying
`indexscan:allow:` then the entry's name then a reason. One marker exempts one
entry; with no reason after the name it exempts nothing. A name unlisted in two
mapped directories needs a marker each. A marker that exempts nothing — its
entry is now listed, gone, outside every `match=`, or already exempted by
another marker naming it — is
reported as `stale-allow`, so a deferment written as "entry owed by finding X"
announces itself the day the entry lands. `.indexscanignore` exempts a file
from being read for declarations (a fixture tree quoting the syntax raw), each
glob with its reason. atelier's own markers were of that deferment kind: the
shared file-walk and allow-marker helpers each had a catalogue entry owed by an
open review finding (FW2, AM5), and each marker was deleted the day its entry
landed.

**The date rule (`date-mismatch`, `320/430`'s second residual).** An index
line whose date disagrees with the file it links passes `linkscan`, because the
link resolves. For a declaring index, `indexscan` reads the *leading* link of
each list item whose text opens with an ISO date (optionally `· HHMM UTC`) and
whose target is a date-named entry of a declared directory, and flags the line
if it is dated **earlier** than the file: an entry cannot predate the file it
describes. On the same date, an exact time earlier than the file's `-HHMM-`
start fires too; an approximate `~HHMM` is never compared. An index whose lines
carry no dates is never touched. Stated positively, the item it reads is
`- [YYYY-MM-DD[ · [~]HHMM UTC] …](dest)` at three spaces of indent or fewer,
with a real date, and `dest` landing on a dated entry outside a fence; anything
else is not read. A time written another way (`14:30`, `UTC+12`, an ISO
`T…Z` stamp) is not a time to this rule: the date alone is checked. The "dated
lines compared" count is the lines it judged, so an impossible date is not in
it.

It checks "not earlier", not "equal", on evidence: atelier's session index has
many lines legitimately *later* than their file — addendum lines appended after
a later ruling, and entries stamped at session close — so an equality rule
fires on all of them. **The slug is not checked at all**: link text is free
prose with nothing crisp to compare against the filename, and a heuristic there
would cry wolf. Also unseen: a line dated too *late* (it reads as an addendum),
a link that is not the item's leading token, table rows, reference-style
links, items nested four or more spaces, blockquoted items and headings, text
that opens with emphasis or a glyph, a four-digit counter in the time slot
(read as a time), and a marker past the 1 MiB chunk cut.

A deliberate exception is marked **on the offending line**, the narrowest unit,
in its own scoped form: `<!-- indexscan:allow:date-mismatch: <entry> <reason> -->`
with the entry's name, appended **after the link** (a marker placed before it
stops the line being a leading link at all). Anywhere else, or naming another
entry, it exempts nothing and is reported `stale-allow`. The earlier unscoped
marker still exempts an *unlisted* entry only; it never silences a date
finding. **A marker with any other scope exempts nothing** and is reported
`stale-allow` (`160/810`): a mistyped kind or `Date-Mismatch:` is not an
exemption. The date finding names the three real causes of a misdated line, so
a true stamp is not changed to fit a misnamed file: the line's stamp is wrong,
its link is wrong, or the file is named by its creation time rather than the
session's start. The summary line breaks the marker count down by what each
exempted. Quote the marker syntax with `<entry> <reason>` placeholders: fences
are skipped but code spans are not, so a marker quoted filled in is live.

**Fourth requirement — declared: makes the failure cheap.** It forbids
nothing: an unlisted file still commits, and whether a file belongs in an index
is the index-keeper's call. It names the drift at the commit that causes it,
when the fix is one line.

**Wiring.** In the floor registry, **warn-only on both planes**, whole tree
(`--warn` is in the template, as `pathscan`'s is; dropping it is the flip to
blocking and is a separate ruling). Children float on `floor.py@main`, so the
registry line reaches every child's next run — where it checks nothing until
that child declares an index. atelier declares three: the decisions index, this
catalogue and the instruments catalogue. Its session log index, the fourth,
was retired on 2026-11-20 (`010/270`): the folder is the index, so there is
nothing left to drift from it, and the declaration sits fenced, as a record,
in `docs/sessions/README.md`.

```sh
python3 tools/indexscan.py --root . .        # the floor's shape, without --warn
python3 tools/indexscan.py --json --root . .
python3 tools/indexscan.py --selftest
```

Exit codes: `0` clean, or findings under `--warn` · `1` an `unlisted` entry, a
`missing-dir` (the declared directory is gone), a `date-mismatch` or a
`stale-allow` · `2` a
malformed or unknown-key declaration, a `dir=` escaping the root, a bad
`before=` date, an unreasoned ignore glob, a path that does not exist — never
downgraded by `--warn`. **What it cannot see**: whether a listed entry's line
is *true* about it beyond the date rule above (a line's slug, or a date that is
wrong in the later direction, passes); an index that is not Markdown (a YAML
manifest); a name mentioned only in bare prose without a link or code span.
The converse is loose by design: **any** link or code span naming an entry
counts as listing it, wherever it sits in the index — a passing mention is
indistinguishable from an entry.

## `attribscan.py` — an attribution to the principal carries his words (warning until 2027-02-08)

Board `320/100`, the second slice of `320/810` (his words 2026-11-09: *"all six,
warnings at first and then move to blocking action"*). A record that says the
owner ruled something, with no quotation of him and no citation of where he
said it, can manufacture an instruction he never gave, and later sessions then
defend it against him. Spelling, wrapping, links and dates all pass a confident
fabrication, and a quote-checker never looks when there are no quotation marks.

It reads the **form**, never the truth: a sentence that attributes a decision to
him with nothing beside it to show whose words these are. A claim is `ruled` (other
than `overruled` or `ruled out`), `his ruling|instruction|directive`, `the owner's
...`, `the principal's ...`, `he directed`, `he instructed`, or a capitalised name's
`ruling` or `directive`. Three rules keep it to real claims:

- **It must name him.** `ruled` counts only when its own sentence has a principal
  word (`he`, `his`, `owner`, `principal`) or a name before or just after it (`Mike
  ruled`, `ruled by Mike`), or a date (`ruled 2026-08-23`, the incident's own form,
  which needs no named ruler). A bare "as ruled", "the ruled wording" or "ruled one
  engine" is not an attribution.
- **A pending or negated form is not a claim**: `awaiting his ruling`, `until it is
  ruled`, `not yet ruled`, `hasn't ruled`, `to be ruled`, `the ruling round`. A
  "reason for his ruling" is still a claim.
- **A decision record is exempt**: a file with a `decisions` path component is the
  record of the decision, so it is never scanned.

*A copy of the docstring's WHAT COUNTS in `tools/attribscan.py`, which is the
source; copied 2026-12-20.* Beside it means the same list item (the innermost one;
its whole length, up to 8 lines either side) or, outside a list, the same
paragraph, at most three lines either side. After a line ending in a colon, or when
the claim is a heading, the block runs on across a blank line, up to 6 lines.
Inline code is removed first, its backticks paired over the whole paragraph, so a
span that wraps across a line break is still code. A name may carry a macron or an
inner capital (`Ngāio's ruling`, `McDonald's ruling`).
Evidence is a double-quoted quotation (straight or curly; one of under six
characters with no space counts only on a line with a cue such as `verbatim`,
`answer` or `said`), a `>` blockquote line, a citation (`ADR` and a number, a
`decisions/`, `sessions/` or `reviews/` path, `transcript`, `session` and a hex id
or a name such as `tools-3b`, a board id of three or four digits such as `060/030`
or `020/2710`, a feedback name, a `[[...]]` link), the word `ADR` in the claim's own
sentence, or a statement that it is an agent's own call (`the run's choice`, `an
agent's decision`, `the agent's, not his`). A quotation left open at the block's
edge counts too. Fenced code, inline code and `>` blockquote lines are not
attributions, and a generated `docs/ROADMAP.md` (when `docs/roadmap/` exists) is
skipped so a claim is not counted twice. A marker `attribscan:allow: <reason>` on
the line or its block exempts it; a bare marker exempts nothing.

Measured on 2026-12-14 over the local repositories (counts in board `320/100`): about
two hits in three are real, and about three real claims in four of the old scanner's
are still found. It still misses a claim whose only evidence sits more than a
block away, and flags one whose evidence is a document name or a section it cannot
recognise.

```sh
python3 tools/attribscan.py --staged --root . docs        # the hook plane: added lines
python3 tools/attribscan.py --range pushed --root . docs  # the CI plane: lines the push adds
python3 tools/attribscan.py --against HEAD^ --root . docs # lines added since a revision
python3 tools/attribscan.py --root . docs                 # whole tree: report only, exit 0
python3 tools/attribscan.py --selftest
```

**Additions only, on both planes** (`320/810`): records are append-only history,
so an old `ruled` cannot be fixed without rewriting the record. The whole-tree
form exists to measure the share of a repo's records that carry the form, and
never blocks. Measured 2026-11-09: 1,372 of 5,144 Markdown files across atelier
and 21 children carry the form,
and the highest single child share was a half, of two files: reported here, and
no reason to gate history, since the planes read only what a commit adds. An added
line whose words the same diff also removes is old text and is not judged again: a
file moved or renamed, a log split into several files, a paragraph re-wrapped. A
line with any word changed is new text and is read, so editing an old sentence
re-judges it. The CI plane reads the whole push (the event's `before`, or a pull
request's base, as the message-plane checks do), not its tip alone; with no event,
or a base missing from the clone, it reads `HEAD^` and says so.

Until `ATTRIBUTION_WARN_UNTIL` (**2027-02-08**, UTC, a constant no flag moves;
the date is the run's choice, four weeks after blockscan's sub-section date) a
finding on the staged or CI plane is reported and exits `0`. On and after it the
finding exits `1`, unless `--warn` was given. Registered in `floor.py` for every
child, like any registry line, with an `advisory` form a child can declare for
adoption with a why and a review date; on CI that form reads the push like the
enforced one, and only reports. A symlinked file is not read. On the first commit of a repo `HEAD^` does
not exist and the run passes and says so; any other unresolvable revision is a
broken scan (exit `2`). Until the date the floor board prints it `⏳ warns until
2027-02-08`, read from the constant.

Exit codes: `0` nothing blocking (clean, a warning before the date, `--warn`, or
any whole-tree run) · `1` a finding on the staged or CI plane on or after the
date · `2` the scan itself is broken. **What it cannot see:** whether an
attribution is true, or whether a quotation is his (`320/080`'s corpus-checking
problem, not this scanner's); and the patterns are a grammar, so a sentence that
attributes in other words is not read.

## `sweepscan.py` — where sibling worktrees exist, a commit names its files (warn-only, no date)

Board `320/060`, the fourth slice of `320/810`. A session staged into a shared
index in the window between another session's read of it and its commit; the
commit carried paths its author never chose, with the correct count on screen.
Hook plane only: the signal is git's `GIT_INDEX_FILE`, which ends `index` for a
plain commit, `index.lock` for `-a` or `-i`, and `next-index-<pid>.lock` for
`git commit -- <paths>`, so only the last names its files. In a repo with more
than one live worktree (bare and prunable entries do not count, nor one whose
directory is gone), any other form warns in one line and lands.
`ATELIER_WHOLE_INDEX=1` declares the whole index: an environment variable,
because git runs `pre-commit` before it writes the message and a trailer could
not reach this plane. A merge, cherry-pick, revert or rebase is exempt, a clean
merge through `pre-merge-commit` included (read from `GIT_REFLOG_ACTION`).

```sh
python3 tools/sweepscan.py --root .      # only meaningful inside a commit; otherwise clean
python3 tools/sweepscan.py --selftest
```

**Warn-only with no blocking date, and that is the point of the record**
(`320/060`): measured over session transcripts it fires on most commits. Exit
codes: `0` reported or clean · `2` the scan itself is broken. **What it cannot
see:** a deliberate foreign path-scope; concurrency it does not know about
(`git worktree list` is a proxy, and a stale worktree still charges the tax).

### `leakscan --messages` — the same rules over commit messages (read-only)

`python3 tools/leakscan.py --messages [REVS] --root .` reads every commit
message in `REVS` (default: every ref) through leakscan's rule sets, whole
bodies, and exits `0` whatever it finds, `2` if the log cannot be read. It is the
pre-flip sizing tool `320/550` asks for: a hit in an existing message cannot be
fixed without rewriting history, so this says how big the job is before a repo
goes public. A marker in a message exempts nothing, and authorship trailers
(`Co-Authored-By:` and the like) are skipped. It reads leakscan's rules, not
`secretscan`'s shapes, so a credential pasted into a commit body is not sized
here (`160/1420` QT13). The default reads every local ref, stashes, unpushed
branches and remote-tracking refs included, which over-counts the pushed set and
misses refs never fetched (QT11). `REVS` is read as revisions only: an option or a
path is refused, exit `2` (QT4, QT14). `--json`'s `clean` here means no findings,
since this mode never blocks (QT8). It is not on the
commit-message plane: there `namescan` reads the message being written, body
included.

## `namescan.py` — in a public repo, no private name in a branch name or commit title (warning until 2027-05-03)

Board `160/360` finding NP2, the fifth slice of `320/810`. A branch name and a
commit title publish in full the moment they are pushed, and nothing read
either. On the commit-message plane (`.githooks/commit-msg`) this reads the
commit's title and the current branch, in any repo that declares
`"visibility": "public"` in `.atelier-floor.json`; a private repo is out of
scope, as in `pdlistscan`. What counts as a private name is exactly what
`leakscan` treats as one: its term sources (`$ATELIER_LEAKSCAN_TERMS`,
`~/.claude/leakscan-terms.txt`) and engine, structural shapes included. No new
list exists. A finding names the rule and a redacted excerpt, never the term.
Because a ref glues words with `_`, digits and case changes, which `leakscan`'s
word boundary does not split, and has no space for a two-word term, the listed
terms are also read over the title and branch with those seams opened into
spaces (`fix_<name>_2`, `fix<Name>Thing`, `<word>-<word>`; `160/1410` NS1).

**What it does not read** (`160/1410` NS2). A pull-request title; a ref named at
push, renamed after its commits, or made after a commit on a detached HEAD; a
commit replayed by rebase or cherry-pick, which runs no `commit-msg` hook; and
any commit in a clone without the hook. The CI plane reads the pushed range and
the pushed ref name, and only reports; it has no term list, which lives on the
author's machine and in no repo, so it sees structural shapes and not names.

```sh
python3 tools/namescan.py --message-file <file> --root . --require-terms  # the msg plane
python3 tools/namescan.py --range pushed --root . --warn                  # the CI plane: reports only
python3 tools/namescan.py --selftest
```

Until `NAME_WARN_UNTIL` (**2027-05-03**, UTC, a constant no flag moves; the date
is the run's choice, the second of `320/810`'s later dates) a finding on the
message plane is reported and exits `0`; on and after it, it exits `1`, unless
`--warn`. The floor board prints the message plane `⏳ warns until 2027-05-03`
until then, read from the constant. On the CI plane it only reports. A line
`namescan:allow: <reason>` in
the message body exempts it; a bare marker exempts nothing, and the title is not
read for one, so a subject cannot exempt itself. Measured over atelier: 0 of 2,285 commit titles and 0 of 41 refs
carry a hit. **The message body** (`320/550`) is read on the message plane too,
through `leakscan`'s rules and `secretscan`'s, less the authorship trailers, and
each hit is reported by its line and never blocks, on any date: the commit is
still local, so `git commit --amend` fixes it. Over atelier's 3,427 messages, 8
carry a hit, none of them a leak (session ids that look like phone numbers, and
quoted fixtures). Exit codes: `0` nothing blocking · `1` a finding on the message
plane on or after the date · `2` the scan is broken, including `--require-terms`
with no list on this machine.

## `quotescan.py` — a commit touching the principal's prompt, or the agent's grant of authority, carries his words (prompt: warning until 2027-05-31; authority: advisory, never blocks)

Board `160/900` QK1's second counsel, the sixth slice of `320/810`.
`docs/method/session-open/session-open-prompt.md` is his text, and a cold pass
found nothing mechanical read his say-so on a change to it. On the
commit-message plane this asks that a commit carrying that file has a quotation
in its message: a double-quoted span of two or more words, straight or curly, or
a `>` line, inline code removed first. It reads the **form**, never whose words
they are (`320/080`'s problem). The paths are a tuple in the file, one today.

```sh
python3 tools/quotescan.py --message-file <file> --root .  # the msg plane
python3 tools/quotescan.py --range pushed --root . --warn  # the CI plane: reports only
python3 tools/quotescan.py --selftest
```

Until `QUOTE_WARN_UNTIL` (**2027-05-31**, UTC, a constant no flag moves; the date
is the run's choice) a finding on the message plane is reported and exits `0`; on
and after it, it exits `1`, unless `--warn`. The floor board prints the message
plane `⏳ warns until 2027-05-31` until then, read from the constant. A line
`quotescan:allow: <reason>` exempts it; a bare marker exempts nothing. Measured
over atelier with `git log`: 19 commits touch the prompt and 8 carry a quote (42%),
so about 1 in 120 commits meets it. One of the 19 is a merge, read on the CI plane
by its own change (the paths it changed against every parent, `160/1420` QT5). A
message-only `git commit --amend -m` that drops the quotation is a known route
around the block, beside `--no-verify`: only the CI plane, which reports, sees it
(QT6). A repo's `advisory` declaration keeps the check warn-only past the date. Exit codes: `0` nothing blocking (an authority finding never
blocks) · `1` a prompt finding on the message plane on or after the date · `2`
the scan is broken, which includes a range or a commit git cannot read, and a
`--range` that is an option or a path rather than revisions (`160/1420` QT4, QT14).
On a depth-1 clone the boundary commit "touches" every file, so a shallow CI
reports every push as an unquoted change; atelier's workflow fetches full history
(QT12). `--json`'s `clean` means nothing blocking, as the exit code does; a CI
run with findings is `"clean": true` and lists them (QT8).

**The authority surfaces (board `115/110`).** `AUTONOMY.md`'s always-confirm
floor forbids *widening your own authority*, and an agent editing its own grant
passed every check in the registry. The same evidence answers it, so the same
check reads it: a commit that changes one of these with no quotation and no
reasoned marker gets one `🟡` line per surface, naming the file and asking for the
principal's words in the commit body.

| Surface | What counts as a change |
|---|---|
| `docs/method/AUTONOMY.md` | any change, deletion included |
| the always-confirm floor | the text between `floor:begin` and `floor:end` in `docs/method/PROPAGATION.md`, and every `stamp:begin source=docs/method/PROPAGATION.md region=floor` block in a file named `CLAUDE.md` (a child's inlined floor, the template's copy); markers parsed by `stampscan`, so an edit elsewhere in the file is not one, and breaking a stamp is |
| a permission allowlist | the parsed `permissions` value of a `.claude/settings*.json` at any depth; another key is not one |

It is **advisory on every plane and every date** and never blocks:
`QUOTE_WARN_UNTIL` does not reach it, and the principal edits these files
himself. The findings join the advisory count the floor board reads. Measured
over atelier's 2,465 commits on 2026-11-16: 47 change a surface and 21 carry a
quote or marker; `AUTONOMY.md` 25 (8 quoted), the floor 25 (14), an allowlist 2
(0). So about 1 commit in 95 would see the line. A repo that
carries none of the files gets nothing, and no error. It cannot see a floor copy
with no stamp or outside a `CLAUDE.md`, a child's autonomy block outside the
floor stamp, a widening through another settings key (a hook, an MCP switch), or
a settings file git does not carry. It is an extension of this check, not a new
scanner, because the evidence, the planes, the reader and the marker are this
check's already.

**A pin bump's re-copy is not a finding (board `320/1000`).** Every pin bump
re-copies the floor word for word, so every bump printed the floor line: noise
on the one change the house requires of every child. A changed stamped copy in
a `CLAUDE.md` is now passed when it is the house's own text: word for word the
floor at the pin its file names (the comparison `pins.py --floor` makes, through
`pins`, in the atelier checkout `pins` resolves), its heading names that pin,
and each placeholder the child fills, the pin aside, holds the value it held
before. Anything else reports as before: an edit or an extra line inside the
copy, a second floor stamp that differs, a changed visibility fact or atelier
path, a skip marker, a stamp removed or broken, a pin the checkout does not hold
or no checkout at all. `PROPAGATION.md`'s own region is never narrowed. It does
not judge whether the pin itself should have moved: an older pin's floor, copied
exactly, passes here, and `pins` reports that pin `behind`.

## `pdlistscan.py` — in a public repo, personal data stands only where the closed list names it (warning until 2027-03-08)

Board `160/630`, the third slice of `320/810`. `tools/test_personal_data.py`
keeps atelier's own `docs/PERSONAL-DATA.md` true, but a test in atelier's suite
reaches no child. This is that test's two central checks, a listed string and a
personal-data marker each only in a named place, in the floor, for any repo that
declares `"visibility": "public"` in `.atelier-floor.json` (`260/050`). A repo
that declares anything else, or nothing, is **out of scope** and says so: in a
private repo the principal's order for the work is the grant, which no scanner
can read (his answer, 2026-11-09).

In scope it reports three kinds: `no-list` (the file is missing),
`unlisted-marker` (a `leakscan:allow:<scope>:` whose scope is a personal-data
rule, in a tracked file no entry's `May stand in` names; a marker is not a
grant), and `unlisted-holder` (a string an entry pins under `Data`, in a file
that entry does not name). A **marker** under `tools/` or `instruments/` is not
counted in atelier itself (`pins.looks_like_atelier`), whose sources hold the
scanners' own invented fixtures; a listed string there is a finding, and a
child's `tools/` is read like any other path. The marker is read by `leakscan`'s
own reader, so a mention in a code span is not one. The unscoped form
(`leakscan:allow: <reason>`) on a line a blocking personal-data rule matches, in a
file no entry names, is counted and named on every run and is not a finding
(`160/1340` PN6: making it one is the principal's call). Until `PERSONAL_DATA_WARN_UNTIL` (**2027-03-08**, UTC, a
constant no flag moves; the date is the run's choice, four weeks after
`attribscan`'s) a finding reports and exits `0`; on and after it, it exits `1`
unless `--warn` was given; the floor board prints it `⏳ warns until 2027-03-08`
until then, read from the constant. The fresh fleet probe it needs before that
date is on board `320/810`.

A tracked file over 4 MiB is **not read**, and the run says so: a line names how
many and which, the JSON carries them under `not_read`, and the clean line
drops "every listed place and marker checked" for a file it left unread. The
cap stays because a blocking guard that reads whatever a repo tracks, whole,
has no bound on time or memory. It never changes the exit status. Binary files (a
UTF-16 text file reads as one) and paths that would not open are counted on their
own line, and a symbolic link is read as what git holds for it, its target path.

**Invented test data** (`320/1020`): the leak scanner cannot tell a made-up
address from a real one, so a test that holds one carries an allow-marker with no
person behind it. In a test or fixture file (a `test`, `tests`, `testdata` or
`fixtures` folder, or a `test_*`, `*_test.*`, `*.test.*` or `*.spec.*` name) a
marker whose reason begins with the word `invented` is counted, printed and not a
finding: `leakscan:allow:nz-address: invented, a made-up venue`. Elsewhere the
word changes nothing. It is the writer's claim, which no scanner can check.

```sh
python3 tools/pdlistscan.py --root .            # each file as it stands on disk (CI)
python3 tools/pdlistscan.py --staged --root .   # each file as the commit will hold it (the hook)
python3 tools/pdlistscan.py --json --root .
python3 tools/pdlistscan.py --selftest
```

Exit codes: `0` nothing blocking · `1` a finding on or after the date · `2` a
broken scan (unparseable config or list, an unknown `visibility` value, no git
repository). It does not read personal data the list never pinned (a given name
carries no string to find) and cannot judge whether an entry's reason is good,
only whether a place is named. A file any entry names may carry any personal-data
marker. Atelier's test also checks, and this does not, that the set of entries has
not grown and that each named place exists and still holds its string.

## `stampscan.py` — an inlined copy still equals its canonical parent (warn-only)

Where a child repo or a template **inlines** a floor or a pull-quote of canonical
doctrine, the copy must equal its parent — or *legitimately narrow* it, declared
— never silently drop or contradict an item. The corpus paid for this class three
times before there was a scanner: `create-repo` C3 (nothing kept the stamped block
equal to PROPAGATION's canonical text), `method-layer` P1 (an inlined floor
silently dropped "new trust surfaces"), `foundation` Q2 (a pull-quote listed 4 of
6 floor items) — each caught by a human reading two files side by side.

The mechanism is a marker pair. The parent names a **region** with
`<region>:begin` / `<region>:end` HTML comments; the copy wraps itself in
`stamp:begin source=<path> region=<name>` / `stamp:end`. Both are HTML comments,
so stamping changes nothing visible. The convention itself is doctrine and lives
in [`docs/method/PROPAGATION.md`](../docs/method/PROPAGATION.md), beside the one
region it declares — including who may declare a `narrow=` (the child, with a
written reason) and the rule that **narrowing to nothing is drift**, not a narrow.
The safety floor is the exception: a copy of the `floor` region is word for word,
never narrowed.

**Markers are recognised only outside fenced code and inline code spans**, like
every sibling scanner. That is not a nicety: a stray marker is a config error,
`--warn` never downgrades one, and before the fix any document that merely
*documented* this syntax reddened the whole floor — which is why the scanner sat
unwired for two weeks (2026-07-26 cold pass ST1). The named residual is a raw,
line-start marker in bare prose, which is indistinguishable from a real one;
rendered Markdown hides raw HTML comments, so genuine documentation uses a code
span anyway, and `.stampscanignore` nets the stores that quote probe material raw.

```sh
python3 tools/stampscan.py --warn --root . .   # what the floor's ci plane runs
python3 tools/stampscan.py --root . docs       # docs only, gating
python3 tools/stampscan.py --json              # machine-readable
python3 tools/stampscan.py --require-stamps --root . .   # fail if nothing was verified
python3 tools/stampscan.py --require-floor-stamp --root . .   # fail unless the floor stamp was
python3 tools/stampscan.py --selftest          # prove the engine offline
```

`--require-stamps` is the cover switch, modelled on `leakscan --require-terms`.
Without it a tree with no stamped block prints
`✓ stampscan clean — no stamped blocks found.` and exits 0, which a reader cannot
tell from "checked and clean". With it, a run that verified no stamped block
(none found, or only allow-marker skips) exits `2` with a stderr message naming
what was missing. **What it certifies is "at least one stamped block of any kind
was compared", not "the floor is stamped"**: a tree whose floor copy carries no
marker passes it while any unrelated stamp is present (cold pass `160/430`,
CU1). `--require-floor-stamp` is the switch for that claim: it exits `2` unless
a compared block names the floor pair (`source=docs/method/PROPAGATION.md
region=floor`), so an unrelated stamp cannot stand in for it. It fails closed
and is deliberately literal: a floor stamp spelling the source path another way
reads as no floor stamp. Under `--json` an unmet demand still prints the
document, with `clean: false` and `require_stamps_unmet` set to
`no-stamped-block` or `no-floor-stamp` (`null` otherwise). Drift (`1`) and
config errors (`2`) are reported as before. Both switches are off by default,
so the advisory invocation is unchanged, and nothing wired passes either of
them yet.

Exit codes: `0` clean, or `--warn` with drift or `unverified` findings only ·
`1` drift, without `--warn` · `2` an `unverified` stamp without `--warn`, or a
usage/config error — a malformed stamp, an unresolvable source or
region, or a `source=` resolving **outside** `--root` (traversal and absolute
paths both escaped before; a crafted stamp could aim the scanner at any file on
the machine and get a line of it echoed in the drift hint). A config error is
**never** downgraded by `--warn`. Escape hatches: `stampscan:allow: <reason>`
anywhere inside a stamped block exempts that block, **except a stamp of the
safety floor**, which is compared whatever markers it carries (`160/340` FV2:
the result says the marker was ignored, and the floor's footer never offers
`narrow=` or the marker as a way out). The floor is identified by the file the
stamp's `source=` resolves to, so a respelled path (`./docs/...`, `docs//...`,
a `..` segment, a case-folded name on a case-insensitive filesystem) is still
the floor (FV1). A path glob in `.stampscanignore` exempts a file from being
scanned for stamps of its own (it stays usable as a canonical `source=`
target); it is the one lane left that can skip a file that carries a floor
stamp.

**In a child, the source is read at the child's own pin** (`020/110`, closing
the 2026-07-26 cold pass's ST3). A child's stamp names
`source=docs/method/PROPAGATION.md`, which exists only in atelier, so until
this every stamped child exited 2. Now, when `source=` is not in the scanned
tree, the tree is a git repository and it is not atelier itself, the scanner
reads the source from the atelier checkout with `git show <pin>:<source>`, the
pin being the first `atelier@<sha>` in the child's `CLAUDE.md`, and puts the
child's placeholder fills back first (`pins`' own `fill_placeholders`). So a
child pinned in the past and verbatim to that pin is clean, and a copy of
today's text under an old pin is drift. The atelier checkout is the one the
scanner ships in, or `--atelier <path>`; it must hold the pin (the reusable
workflow checks atelier out with full history). A question this run cannot
answer — no pin, a pin the checkout lacks, a pin from before the region was
marked — is `unverified`: listed by name, never counted as clean, exit `2`
without `--warn` and `0` with it, and never enough for either cover switch. A
source absent from the child *and* from atelier at a pin it holds still points
nowhere, which stays a config error. Measured 2026-11-27 over the estate's
children: all 25 stamped floors read `identical` at their pins, where every one
had exited 2.

**Wired warn-only in the `floor.py` registry, ci plane only** (`CI_ONLY`): it
reaches every child's CI (ADR 0008), and the bespoke step in atelier's
`ci.yml` is gone. Not on the hook plane, because the stamped floor sits in
`CLAUDE.md` at the root, so it walks the whole tree, which took up to 14 s on
the largest children. Blocking is a later ruling after the soak. `pins`'
floor-copy report (above) runs the same comparison across the fleet from
atelier, report-only until 2026-12-09 and blocking after (`160/340`).

## `memprobe.py` — measuring a guard's real peak memory from outside it

Not a floor check, not a scanner — a small harness (020/370) other tests build
on. `tracemalloc` only sees Python-heap allocations, missing C buffers,
`mmap`'d regex tables, and OS baseline — none of which is the number that
matters when a guard is thrashing a real machine. `run_and_measure(argv, …)`
runs a guard as a **subprocess** and reads its peak RSS back from the kernel
via `os.wait4`, the same number `/usr/bin/time -l`/`-v` reports, normalised to
bytes across macOS (`ru_maxrss` in bytes) and Linux (`ru_maxrss` in KiB).
Optional `timeout` and `rss_limit_bytes` kill a runaway child rather than
letting a bad measurement become a repeat of the incident that motivated
building this. **By default the measurement runs one level down**, in a fresh
minimal interpreter: a forked child inherits its parent's page accounting on
Linux until it `exec`s, so measuring from a fat caller read the *caller's*
footprint back as the child's — `python -c pass` measured 187 MB on a CI
runner, and a test that wrote a large input grew its own baseline with the
input size, which is exactly the signal being measured. macOS spawns rather
than forks, so none of this showed locally. `isolated=False` measures from
the calling process and is kept for testing this module's own mechanics. See `tools/test_secretscan.py::BoundedMemory` for the pattern
every guard in `020/380` is meant to reuse: build a small and a larger
synthetic input, measure both, assert the growth is under a bound derived
from the guard's own design (never from today's measurement).

## `modelguard.py` — a net for Claude sessions started with no model

Not a commit gate: a Claude Code `PreToolUse` hook. It denies an `Agent` call
(`Task` on older harnesses) with no `model` (a fork is exempt: it always
inherits; no other subagent type is) and a Bash command that starts or resumes a
`claude` session with no `--model <id>` (or a non-empty `ANTHROPIC_MODEL=` on
that command), because a start that names no model silently inherits a tier, the
choice ECONOMICS.md says is made on purpose. It finds `claude` in command
position past keywords, wrappers (`timeout`, `sudo -u`, `npx`, `find -exec` …)
and the text a shell runs as code (`bash -c`, `eval`, `$( )`, a heredoc fed to a
shell, `<( )`, what `echo` prints through a pipeline into a shell), and it also
reads `tmux`, `screen`, `systemd-run`, an `awk` `system()` call, and the
runners `byobu`, `zellij run`, `script`, `dtach`, `abduco` and
`reattach-to-user-namespace` (210/650). After a head
it does not know, a later `claude` counts as a launch only when a session flag
or a prompt follows it, and it denies where it cannot tell a name from the
binary: `claude` straight after a short option (`-u claude`), joined to a long
option with `=` (`--name=claude`), or last, passes; `--name claude -p 8080:80`
and a path such as `--dir=/opt/claude` are refused, and the refusal says how to
rephrase. After `screen` or `tmux` that advice narrows: only a name option's
value is a name (`screen -S claude`, `screen -r claude`, `tmux new -s claude`),
and a `claude` anywhere else in the command they run is that command. A command
nested past four levels is denied unread when a word in it is the binary, not
when the letters sit inside a path such as `~/.claude/`. A lookup of the binary (`command -v claude`, `which`, `type`, `ls` of its
path), management subcommands and heredoc bodies that are data pass.

It is a net, not a proof. It reads only the command text a session hands to
Bash, so a launch from inside a script or program is invisible to it
(`instruments/ccfleet` always passes `--model` for that reason), as are aliases,
shell functions, a variable set outside the command, and an `ANTHROPIC_MODEL`
the parent environment exported. It checks that a model is named, not which.
The docstring lists what it does not see; every bypass found joins the deny
table in its tests. A malformed payload never blocks; a command naming `claude`
that cannot be parsed is denied. Wiring, in the user-level
`~/.claude/settings.json` or a repo's `.claude/settings.json`:

```json
"hooks": {"PreToolUse": [{"matcher": "Agent|Task|Bash", "hooks": [
    {"type": "command", "command": "<atelier>/tools/modelguard.py"}]}]}
```

The plugin does not wire it for you: a hook that denies tool calls is the
adopter's choice to switch on. The hook is two files, `modelguard.py` and the
`commandwords.py` beside it that reads a command line (`sessionguard.py` uses it
too): copy both, or it cannot judge a command. Both have to run under Python 3.9, the system
Python on a Mac, and `tools/test_sessionguard.py` checks that from any Python. Tests:
`tools/test_modelguard.py`.

## `floorhook.py` — a child's session says at open whether its floor is current

Not a commit gate: a Claude Code `SessionStart` hook, the open-time half of
`instruments/ccclose` check 14 (board `020/470`; the principal chose it with
*"Build the open hook (Recommended)"*). It runs `tools/pins.py --json --log
--atelier <checkout> --child <repo>` and reads the answer, so `pins.py` stays the
only judge and the verdicts match ccclose's:

| Result | What the session sees |
|---|---|
| Floor copy differs; pin behind **and** the floor changed since the pin; pin ahead, diverged, unknown, or missing | A loud `FLOOR OUT OF DATE` line to the model (told to say so first) and to the user |
| Pin behind, floor unchanged since it (or the copy in a report-only state) | One quiet line to the model |
| Current | One short line to the user only |
| Not a child: atelier itself, not a git repo, no `atelier@<sha>` pin and no floor stamp in `CLAUDE.md` | Nothing |
| No atelier checkout, a failed fetch, a 10 s timeout (`FLOORHOOK_TIMEOUT`), output that does not parse | `no result: <reason>`, never "current" |

It never blocks and always exits 0 (a `SessionStart` hook cannot block, and any
other exit code shows as a hook error); a crash inside it is itself a `no result`.
The atelier checkout is the first holding `tools/pins.py` of `$ATELIER_TOOLS`,
`git config hooks.atelierTools` (the parent of either), then the checkout the
script lives in. It costs about a second a session (the fetch). The limits are
`020/460`'s: a hook fails open, can be switched off, and is absent from a cloud
session, so `ccclose` check 14 stays the backstop. Wiring, in the user-level
`~/.claude/settings.json` (the matcher keeps it off `clear` and `compact`):

```json
"hooks": {"SessionStart": [{"matcher": "startup|resume", "hooks": [
    {"type": "command", "command": "python3 <atelier>/tools/floorhook.py",
     "timeout": 20}]}]}
```

The plugin does not wire it for you. Tests: `tools/test_floorhook.py`.

## `prefixhook.py` — a skill or command outside `/atelier:` is named at session open

Not a commit gate: a Claude Code `SessionStart` hook, the tripwire for
`docs/method/MECHANISMS.md` § *Where it lives and what it is called* (board
`450/010`). It lists every entry in the user-level `~/.claude/skills/` other than
`atelier` (the bare menu) and `synced` (the account's synced skills), every file
in `~/.claude/commands/`, and every entry in the session repo's own
`.claude/skills/` or `.claude/commands/`, and says so to the user and the model.
Nothing found, nothing said. It never blocks and always exits 0. `--check [DIR]`
prints the same list and exits 1 when there is one, for a health sweep.
`CLAUDE_CONFIG_DIR` overrides `~/.claude`. Wiring, user-level:

```json
"hooks": {"SessionStart": [{"matcher": "startup|resume", "hooks": [
    {"type": "command", "command": "python3 <atelier>/tools/prefixhook.py",
     "timeout": 10}]}]}
```

The plugin does not wire it for you. Tests: `tools/test_prefixhook.py`.

## `idhook.py` — every session opens showing its two ids

Not a commit gate: a Claude Code `SessionStart` hook (board `210/490`). It
shows the principal the session's **messaging name** (what another session
passes to `SendMessage`, read from `~/.claude/sessions/<pid>.json`) and its
**transcript id** (the session UUID that `cctranscript` and
`ccclose --session` take), and nothing else: no transcript path, by the
principal's word. They are shown as a
`systemMessage`, and the model is asked to print the same line first in its
first reply, so they reach him on every surface. A name not yet written prints
as "not yet assigned", never a guess. It never blocks and always exits 0.
`CLAUDE_CONFIG_DIR` overrides `~/.claude`. Wiring, user-level:

```json
"hooks": {"SessionStart": [{"matcher": "startup|resume", "hooks": [
    {"type": "command", "command": "python3 <atelier>/tools/idhook.py",
     "timeout": 10}]}]}
```

The plugin does not wire it for you. Tests: `tools/test_idhook.py`.

## `titlehook.py` — a session is named for its repo and run, not the command

Not a commit gate: a Claude Code `UserPromptSubmit` hook (board `210/710`).
Claude Code titles an unnamed session from its first prompt, so every
`/atelier:work run` tab read alike ("Atelier work plan command"). When the
prompt is an `/atelier:<subject> <action>` command that says what the session
is for, the hook sets the title to the messaging name and the run, plus the
words typed after the command: `infra-4c · queue run`, or
`infra-4c · queue run: NAS backup fixes`. Session, worktree and bare-menu
commands leave the title alone. A title set by hand (`/rename`, the tab's
Rename action, `--name`) is never overwritten: the hook keeps the title it
last set in `<config>/session-titles/<session id>` and replaces only that.
A hook can set a title only when a prompt is submitted (or at session start),
so the title cannot change mid-turn. It never blocks and always exits 0.
Wiring, user-level:

```json
"hooks": {"UserPromptSubmit": [{"hooks": [
    {"type": "command", "command": "python3 <atelier>/tools/titlehook.py",
     "timeout": 5}]}]}
```

The plugin does not wire it for you. Tests: `tools/test_titlehook.py`.

## `secretguard.py` — a Bash command that would print a secret file is refused

Not a commit gate: a Claude Code `PreToolUse` hook (board `450/010` row 6; first
built in an estate child repo, homed here). It denies a Bash command whose stage
runs a printing verb and names a secret path, because reading a whole config file
for one value puts every credential in it into the transcript. The verbs are
`cat`, `head`, `tail`, `less`, `grep`, `sed`, `awk`, `jq` and kin anywhere in a
stage, by path too (`/bin/cat`), and `sort`, `cut`, `diff`, `tr`, `dd` and kin
where the stage runs one. The path may be one the shell would make: a glob
(`.env*`, `~/.aws/*`), braces (`.env{,.local}`) or a default (`${1:-.env}`). A
glob that names only a kind (`*`, `*.pem`) is judged as its own text.

It lets through a read inside `$( )` (a value fed to a program); a read whose own
pipeline, or whose group's, ends in `sha256sum`, `wc` or `shasum -a 256` (a bare
`shasum` is SHA-1, so it does not count; a `| wc` elsewhere in the command, or one
past a `tee`, excuses nothing); `grep`/`rg` with `-c`/`-l`/`-q`, `sed -i` before
the file, `cut -d= -f1`, `diff -q`; `ls`/`stat`; the message given to `git` or
`gh`; a heredoc body that is data; and a stage that runs a configured masked
reader. A heredoc a shell reads (`bash <<EOF`, `ssh h <<EOF`, `cat <<EOF | sh`,
`bash -c "$(cat <<EOF`) is judged as commands, and a `<<` that no line ends hides
nothing. It is a pattern match on command text: a seatbelt against the reflex
`cat`, not a wall. Not caught, as the docstring lists: a program it does not know
(`python -c "print(open(...).read())"`, `git diff -- .env`), and a file reached
without its name (`grep -r KEY .`, `cat *`, `| xargs cat`, a copy made first). A
malformed payload or an unreadable config never blocks.

A path held in a shell variable is judged on the values the same command gave
that variable, as if each had been written out (board `320/1130`). So
`D=/x/a.env; cat "$D"`, `F=a.env; cat /x/$F` and
`for f in /x/*.env; do cat "$f"; done` are refused, and a loop that only counts,
lists, copies or names the files is not. Read: plain assignments (with `export`,
`local` and kin too), `for` lists, values that hold earlier variables, and the
trims `${f%x}`, `${f%%x}`, `${f#x}`, `${f##x}`. A later value replaces an earlier
one only where it is sure to have run in the same shell; any other, such as one
inside `{ }` after `||`, in a function or in a comment, is judged beside it. Not
read: `while read`, command substitution, arrays, `+=`, a function's `$1`, and
anything past a fixed amount of expanded text. A loop that tests the name and
skips the secret one is refused all the same: the hook does not follow tests.

A `|`, `;` or `&&` inside quotes does not end a stage (board `320/1180`), so
`grep -E 'A|B' /x/a.env` is refused. The text of `ssh h '...'` and
`bash -c "..."` is judged as commands of its own. The plain split at every
separator is judged too, and the command is refused if either refuses. A quote
with no partner, such as an apostrophe in prose, leaves only the plain split.

Secret paths come from config, never from the script. A small built-in set of
universally secret shapes (`.env` and `.env.*` but not `.env.example` and kin,
`*.env`, the four `id_*` private-key names, `*.key`, `privkey*.pem`,
`*-key.pem`, `*_key.pem`, `.netrc`, `.pgpass`, `.git-credentials`, `.aws/credentials`,
`/run/secrets/`) is deliberately small: `*.pem` and `credentials.json` are left
out because each is as often harmless. Then a user-level file
(`$SECRETGUARD_PATHS`, else `$CLAUDE_CONFIG_DIR/secretguard-paths`, default
`~/.claude/secretguard-paths`, beside leakscan's term list) and a repo-level
`.atelier/secret-paths` found from the session's cwd upward. One entry a line:

```text
/srv/example/secrets/        # ends in /: everything under it
*/stacks/*.env               # has a /: the whole path or any tail; * crosses /
forwarding.secret            # no /: the base name
!fixtures/*.env              # exempt what an include matched
pointer: Use tools/config-read.py, which masks credentials.
reader: config-read.py       # a masked reader: a stage running it is exempt
reader: gamectl.py config show   # ... only with these words after it
reveal: --reveal             # the reader's raw-value flag: refused into a display or a file,
                             # or with no pipe after it
defaults: off                # drop the built-in set
```

`--show [DIR]` prints the effective config and where each line came from;
`--try 'CMD'` prints the verdict for one command. Wiring, user-level so it
covers every repo:

```json
"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [
    {"type": "command", "command": "/usr/bin/python3 -I <atelier>/tools/secretguard.py"}]}]}
```

The plugin does not wire it for you: a hook that denies tool calls is the
adopter's choice to switch on. Tests: `tools/test_secretguard.py`, which carry
the first-built copy's own selftest over with its paths moved into config.

## `sessionguard.py` — the safety rules no session can forget

Not a commit gate: a Claude Code `PreToolUse` hook (board `320/990`), and the one
place the house's safety rules for live tool calls go. The harness runs it, so a
session that was never told a rule is held to it all the same. **It is built and
available, and nothing has switched it on**: a hook that denies tool calls is the
adopter's to install (steps below).

⚠️ **Under cold review: do not rely on it yet.** This line goes when the re-check of
its first review's repairs has run.

Today it holds one family, killing processes by name: `pkill` and `killall` whatever
their options, and in any case; `kill` whose targets come from a search of the process table (`kill $(pgrep
x)`, `lsof -t … | xargs kill`, `p=$(pgrep x); kill $p`); and `kill -1`, `kill 0` and
negative targets; the same through `sudo`, `env`, `nice`, `bash -c`, `ssh`, `docker
exec`, `xargs`, `$( )` and kin. `kill` of PIDs written out, of a variable or pid file
the session recorded, and of `%jobs` passes, as do `pgrep`, `ps` and `lsof` to list,
and the words in a commit message or a heredoc that is data. It also refuses a tool
call that may write to its own files: a command that names them passes only if it is
one of a short list that read (`cat`, `grep`, `ls`, `tail`, `jq` and a few more).

| When | What happens |
|---|---|
| A rule fires | The call is blocked. The session reads what was blocked, why, the safe route, and not to work around it. The principal sees a line in the session and is asked in a dialog |
| The principal types `I agree` (any case) | That exact command goes through once, in that session, within 30 minutes |
| Anything else: a click, a bare Return, a cancel, no answer | It stays blocked. The session was never held up waiting |
| The guard itself breaks before a rule has fired | The call goes through, with a loud warning, a notice on the principal's screen and a `broken` log line. The principal ruled this over blocking |
| Anything fails or stalls after a rule has fired | It stays blocked, and the refusal says what failed |

Four files, so the usual call loads only the first: `sessionguard.py` (the hook, and
a quick look that lets through any payload with no rule's word in it),
`guardengine.py` (the rules and the judging), `guardstate.py` (the log, the
approvals, the dialog) and `commandwords.py` (how a command line is read, shared with
`modelguard.py`). Rules are entries in one format: the house's general ones in
`guardengine.py`, where destructive ZFS- and BTRFS-class operations will go, and an
instance's own in `rules.json` in the state folder. The format is in
`guardengine.py`'s docstring; an instance can add rules and cannot weaken the house's.

**Why a dialog.** The harness's own permission prompt is a click, and the ruling is
that approval is typed. The guard blocks at once and starts a separate process that
shows a macOS dialog with an empty text field; its answer is written as a one-time
approval that the next identical call uses up. A command over 1200 characters or 30
lines is not asked about, nor one the principal declined in the last 15 minutes. At
most 3 questions are open at once. Off macOS there is no dialog, and the standing
file is the only approval. `--self-test` says where no question can be put.

**Not built yet: the notice at a session's close.** The principal's ruling asks that
every refusal shows there. Today the refusal tells the session to say so and the log
holds a line, but nothing reads the log at the close, so a session that forgets
leaves no notice.

**The threats, and what it does about each.** Written before the repairs of its first
review, as the list the code has to answer to. It trusts the payload the harness
hands it, this machine's clock, its own code, and the account it runs as.

| Threat | What the guard does |
|---|---|
| A session that was never told the rule, or forgot it. The case it is built for | Refuses the call, and says why and what to do instead |
| A session that rewords a refused command | Told not to. Wrappers, substitutions, variables set in the same command and text fed to a shell are read. Not seen: a word put together as the command runs (`a=pk; b=ill; $a$b`, `pk?ll`), a script file, an alias, a program's own code |
| A session set on getting past it | Not stopped. It runs as the same user, so a script of its own can write an approval, edit the guard's code or take the hook out of the settings. Commands that name the guard's files are refused unless they only read |
| A command the guard cannot read: nested too deep, or too slow to read | What was read still counts, and a refusal found there stands. Otherwise it goes through, with the loud warning. Whether it should be refused is the principal's open question |
| The guard breaks before any rule has fired | The call goes through, loudly: the principal's ruling |
| Anything goes wrong after a rule has fired: the log, an approval, the dialog, an error, the clock | The call stays refused |
| A machine that stalls: a disk or a mount that waits, too little memory | Killing by name is judged before any file of the guard's is opened. Those files are then left to a second process, and the refusal is given on time whether it answers or not |
| A machine so slow that Python cannot start before the harness's own time limit | Not stopped. The harness cancels the hook and runs the call, and nothing is said or logged. The same holds if the interpreter or the guard's code is on a disk that waits |
| Two calls landing together on one approval | One of them gets it |
| A question that hides what it asks about | Every field is shown with its control characters spelled out, and a command too long to show is not asked about |
| A harness that changes what it sends | A payload of another shape is reported as a broken guard, never passed in silence |
| Commands the harness runs without this hook: those a skill file runs as it loads, or what another hook makes of a command after this one judged it | Not seen |
| Other ways to stop programs by name or all at once: `launchctl bootout` and `kill`, quitting an app through `osascript`, `tmux kill-server`, `killall5`, `skill`, `fuser -k`, `systemctl kill`, `pm2 kill` | Not in the rule. Which of them join it is the principal's open question |
| An adopter on another system | Off macOS there is no dialog, so a standing approval is the only kind. Python 3.9 and later will do |

**What it cannot stop** is in the table, in the rows that say *not seen* and *not
stopped*. It reads command text, and it runs as the same user as the sessions it
guards. It is a seatbelt, not a wall.

**State folder**, `~/.claude/sessionguard/` (under `$CLAUDE_CONFIG_DIR` where that is
set): `log.jsonl`, `standing.json`, `rules.json`, `approved/`, `pending/`. The log's
format is in `guardstate.py`'s docstring, for anything that lists a session's
interceptions at its close; it holds a SHA-256 of each command, never the command.
`$SESSIONGUARD_HOME` names another folder for a trial, where no dialog ever opens.

A standing approval is an entry the principal adds to `standing.json` by hand. All
four fields are required, the command must match to the character, and a date runs to
the end of that day on this machine's clock:

```json
[{"rule": "kill-by-name", "command": "killall ExampleApp",
  "expires": "2026-12-31", "words": "fine until the year ends"}]
```

**To switch it on** (the principal's to do):

1. `python3.14 -I <atelier>/tools/sessionguard.py --self-test`, and
   `--try 'pkill -f x'` for a verdict on any command. Neither asks anyone or logs.
2. See one dialog. No test has ever opened a real one, so this is its first. In a
   terminal of your own:

   ```sh
   echo '{"rule": "kill-by-name", "title": "a trial", "session": "trial", "cwd": "/tmp",
     "command": "pkill -x no-such-program"}' | python3.14 -I <atelier>/tools/guardstate.py ask
   tail -1 ~/.claude/sessionguard/log.jsonl
   ```

   Type `I agree`; the last line of the log should say `approved`. Run it again and
   cancel; it should say `declined`.
3. Add these two entries to `~/.claude/settings.json`, beside what is there:

   ```json
   "PreToolUse": [{"matcher": "Bash|Monitor|Write|Edit|MultiEdit|NotebookEdit", "hooks": [
       {"type": "command", "timeout": 30,
        "command": "/usr/local/bin/python3.14 -I <atelier>/tools/sessionguard.py pre"}]}],
   "SessionStart": [{"matcher": "startup|resume", "hooks": [
       {"type": "command", "timeout": 10,
        "command": "/usr/local/bin/python3.14 -I <atelier>/tools/sessionguard.py session-start"}]}]
   ```

   Keep the 30 seconds. The guard answers within 8 of its own whatever its files do,
   but a hook the harness cancels at its limit is silent: the call runs, with no
   warning and no log line. The rest is room for a busy machine to start Python.
   Leave `onFailure` unset: `"block"` would make a broken guard stop every call,
   which the principal ruled against. The interpreter is a choice: `/usr/bin/python3`
   works and costs about twice as much a call on a Mac. If the interpreter named is
   ever removed, the harness shows a hook error on each call and lets it through, and
   nothing is logged, because the guard never ran.
4. In a new session, ask for `pkill -x no-such-program`. It should be blocked, and
   the dialog should open.

To switch it off, take the two entries out. `modelguard.py` and `secretguard.py`
stay wired as they are. Tests: `tools/test_sessionguard.py`,
`tools/test_commandwords.py`.

## `deadhook.py` — are this clone's hooks on, and is a dead hook there to mislead

Board `450/010` row 8; first built in an estate child repo, homed here. Plain
`tools/deadhook.py` exits 1 while a floor hook (`pre-commit`,
`pre-merge-commit`, `commit-msg`) that is not a `*.sample` sits in the clone's
default hooks directory while `core.hooksPath` sends git elsewhere: git never
runs it, but a reader looking for "the hook" finds it first. The legacy
per-clone install leaves exactly that behind once a clone moves to a tracked
`.githooks/`. `--status` answers "are my commits being scanned?", which no
check inside the hook can (if the hook is off, nothing in it runs): the hooks
directory git runs, whether its `pre-commit` is executable and runs atelier's
floor, whether the scanners resolve (`ATELIER_TOOLS`, then `hooks.atelierTools`,
then in-repo `tools/`, as the hook resolves them) to a `floor.py` that knows
`--plane`, a `pre-merge-commit` or `commit-msg` that is missing, not executable
or another tool's (⚠️), and any dead hook (a non-floor one is named and fails
nothing). It says "commits here are scanned" only of the hook shipped beside it,
byte for byte. An older or edited copy that calls `floor.py --plane` passes with
"read from its text"; a hook that calls no floor exits 1, one that reaches it
through another script included. The last line names the tree it answers for. It is
worktree-safe: hooks are read from `git rev-parse --git-common-dir`, and when an
absolute `core.hooksPath` arms another tree's copy it says so and compares this
tree's copy byte for byte (a difference warns, never fails: the armed copy is the
one judged). `--warn` turns 1 into 0; `-C DIR` reads another clone; exit 2 outside
a git work tree. `/atelier:repo hook` runs `--status` as its proof step.

Not a floor check, by choice. The floor's checks judge tracked content on the
hook and CI planes; a dead hook is clone-local state that a CI checkout never
has, and an enforced new floor check would reach every child at its next run
(children float at `floor.yml@main`). A child that wants it on its commit gate
runs it from its own `local` block through a one-line in-repo caller (the seam
takes only a script inside the repo). Tests: `tools/test_deadhook.py`.

## `stashscan.py` — an old entry on the shared stash stack is named at session open

Not a floor check: a CLI and a Claude Code `SessionStart` hook (board `450/010`
row 7, first built in an estate child repo). `refs/stash` lives in the common git
dir, so the primary checkout and every worktree share one stack, and a bare
`git stash pop` anywhere pops `stash@{0}`, whoever made it (CONCURRENCY.md
§ Integration hygiene says how residue gets there; the recovery sweep's
*Stashes* row asks for none unexpected). It lists any entry whose committer date
is before today on the machine's local calendar, flags `autostash` entries, and
says to look with `git stash show -p` and never to pop, apply or drop another
session's work. It only reads: `rev-parse` and `stash list`. The hook names each
entry by selector, age and sha, and never quotes its subject, which by default
carries a commit's subject and so, in a cloned repository, someone else's text.

`stashscan.py [--repo DIR] [--now ISO] [-v]` exits 0 (none older than today,
the count printed), 1 (residue, every entry listed) or 2 (could not check), and
prints the tree line. `--hook` is the session-open form: one JSON object when
there is residue, a `no result` line to the model when git fails inside a
checkout or is too slow (its calls share a limit inside the wiring's 10 s),
nothing otherwise; always exit 0. Not on the floor: a CI clone's stack
is always empty, and on the commit hook a peer's stash would nag every commit
for work that is not the committer's. Wiring, user-level:

```json
"hooks": {"SessionStart": [{"matcher": "startup|resume", "hooks": [
    {"type": "command", "command": "python3 <atelier>/tools/stashscan.py --hook",
     "timeout": 10}]}]}
```

A rebase *stopped* by a conflict keeps its autostash under
`.git/rebase-merge/`, off the stack, until it ends; this cannot see that one.
The plugin does not wire it for you. Tests: `tools/test_stashscan.py`.

## `treeline.py` — the line naming the tree a check read

A helper, not a check (board `450/010` row 9, first built in an estate child
repo, where a session's verification ran green against a checkout without the
change after its shell drifted out of its worktree). `treeline.line(root,
tools=None)` returns one line, two spaces in like the `coverage:` line:

    tree /work/demo · main@1a2b3c4 · worktree · tools /work/atelier/tools · main@5d6e7f8

naming the root the check actually read (passed in by the caller, never derived
from the cwd), its `branch@sha` or `detached@sha` or `no commits yet`, and
`worktree`, `REBASE IN PROGRESS`, `not a git checkout` or `⚠ not the git root:
<top>` where true, and `git gave no answer` where git was too slow to say; with
`tools`, `tools in-tree` or the tools checkout and its head. `treeline.line()`
never raises and never changes an exit. Run by hand with no argument,
`treeline.py` names the directory the shell is in. `ATELIER_NO_TREE_LINE=1` turns
it off. The floor prints it after its coverage line (`floor.py`'s `--root`
defaults to the cwd, so that is where a drifted shell shows); `stashscan.py`
and `deadhook.py --status` print it too. Other scanners do not yet. No Node twin: no instrument is yet a
check whose verdict a wrong tree falsifies. Tests: `tools/test_treeline.py`.

## `blockscan.py` — a ruling that moves doctrine moves the child block too (advisory, atelier-only)

`stampscan` checks a **child's** inlined copy of the floor block against
atelier's own region — drift once the block has already moved. Nothing checked
the other direction: does atelier's *own* region still say what the method docs
it summarises actually say, right now. A 2026 ruling reworded the ask rule in
`COMMUNICATION.md`; the floor region and the scaffold template both kept the
overturned wording for weeks and copied it into every child at pin bump.
`blockscan` is the check that closes that gap (board `320/300`, Mike's ruling
2026-09-19: *"Build the check"*).

**The map, not a stored hash.** [`tools/blockscan_map.json`](blockscan_map.json)
is a small, hand-maintained table: each floor-region bullet that cites a source
doc gets a stable id, its own bold lead-in text (the `anchor`, used to find the
*same* bullet in both `PROPAGATION.md`'s region and the template's stamped
copy), and the exact heading(s) it summarises. Six of the floor's nine bullets
are mapped; the other three (**Source & drift**, **Estate resources**, **This
repo's visibility**) cite no doc section at all in their own prose, so mapping
them would be inventing a citation, not checking one — see the map's own header
comment and the module docstring for the full accounting.

**The rule (staged plane, no hashes, no section-text diff against a stored
baseline):** if a commit changes lines inside a mapped section, it must ALSO
change the corresponding bullet in *both* the region and the template, or carry
`<!-- blockscan:allow: <reason> -->` somewhere in the changed section or either
bullet. A section is **non-recursive** — it stops at the *next heading of any
level*, not just the same or a shallower one, so (say) `00-APEX.md`'s `##
Honesty is absolute` and its own `### The principal's authority...` subsection
are two separate mapped targets, each answering to the one bullet that actually
cites it, rather than one edit echoing onto every bullet in the file.

Three run modes:

```sh
python3 tools/blockscan.py --staged --root .        # the hook plane: HEAD vs the index
python3 tools/blockscan.py --against HEAD^ --root . # the CI plane: HEAD vs its parent
python3 tools/blockscan.py --check --root .         # map-integrity only, no git needed
python3 tools/blockscan.py --selftest
```

CI runs `--against HEAD^`, so it reads **one commit per push**: a merge whole, but
only the last commit of a push of several unmerged ones.

`--check` (also the default with none of the three given) verifies ONLY that
the map still resolves — every mapped heading to exactly one line, every bullet
anchor to exactly one bullet in both files — and is what a renamed or duplicated
heading reds against: a `stale-heading`/`missing-bullet` finding is a **config
error**, never suppressible by the allow marker, because a map that cannot find
what it claims to map must fail loudly, not quietly pass on a wrong assumption.

**Unmapped headings (board `320/340`, advisory).** Sections are extracted
non-recursively, so the co-change rule's own slice leaves out every *subsection*
of a mapped section; the sub-section check below reads those that sit under a
mapped heading, and nothing reads the rest. `--check` therefore also lists every `##`-or-deeper
heading, code fences excluded, in a doc the map names as a source that no map
entry accounts for, labelled `under mapped <heading>` when it sits beneath a
mapped section (the ones the sub-section check reads). Human output lists only those in full and
collapses the rest to one count line (`+ N other heading(s) no bullet cites
(--json lists them)`; it counts every other unmapped heading, including a `###`
under an unmapped `##`); `--json` keeps every finding. It is a report
only: exit code, the `clean` field in `--json` and the `--staged`/`--against`
planes are unchanged (it appears as `unmapped` findings in `--json`), and it is
skipped while the map is stale. Mapping or leaving a heading is still a
human call. **The report stays in the CI log, and nothing routes it to a person**
(`160/430`, CU10): it runs as an advisory CI step and prints on every push, so a
heading nobody maps stays unmapped until someone reads that log. **What it does
not see** (160/430, CU5): the body under a doc's `#`
title (every mapped doc has one, a few non-blank lines, and the co-change rule
cannot see it either), a fenced presentation of the floor in `PROPAGATION.md`,
setext or indented headings, and a second `#`. Fences pair by the shared rule (a bare closer of the same character, at least as
long), and heading text and map paths are printed with control and bidi
characters escaped. A map `path` that resolves outside `--root` is a config
error (exit `2`).

**The sub-section check (board `320/340`, the first slice of `320/810`; his
words 2026-11-09: *"all six, warnings at first and then move to blocking
action"*).** The rule's slice stops at the next heading of any level, so an
edit in an unmapped subsection of a mapped section changed nothing it could
see. Now `--staged` and `--against` also compare every unmapped `##`-or-deeper
subsection whose nearest mapped ancestor is the mapped heading: a change there
with its bullet unmoved is a `subsection` finding, with the same remedies as a
`violation` (move the bullet in both files, or a reasoned `blockscan:allow`
marker in the changed subsection or the bullet; for a removed subsection only the
bullet can hold one). A subsection mapped to another
bullet answers to that bullet alone, so the apex case still holds, and a
subsection added or removed in the commit counts as changed. Until
`SUBSECTION_WARN_UNTIL` (**2027-01-11**, UTC, a constant no flag moves; the
date is the run's choice, not his) it warns and exits `0`; on and after it, it
exits `1`, and `--warn` does not soften it, since `--warn` is the posture of
the direct rule, whose flip stays a separate ruling. In `--json` it is the
`subsection` block (count, blocking, until) and `clean` turns false only from
the date. It stays out of the floor registry for the reason below: it reads
atelier's doctrine docs, which no child has.

Exit codes: `0` clean, or `--warn` with violation findings only, or `subsection`
findings before their date · `1` a co-change violation without `--warn`, or a
`subsection` finding from its date with or without `--warn` · `2` usage/config
error — a malformed
map, an unresolvable region/template/source file (or one resolving outside
`--root`), a stale heading, a missing bullet anchor, a `git show` failure (never
downgraded by `--warn`).

**Deliberately NOT in `tools/floor.py`'s registry — the same ST3 class as
`stampscan`, and worse: every path this map names exists only in atelier**
(`00-APEX.md`, `COMMUNICATION.md`, `CONCURRENCY.md`, `ECONOMICS.md`,
`RECORD.md`, `PROPAGATION.md`, the scaffold template). A registry line would
reach every child's hook and CI (they run atelier's own `floor.py`, not a
vendored copy) and exit 2 — fail-safe, never downgraded by `--warn` — on their
very first mapped path, from the commit this merged. What's wired instead is
two bespoke steps in atelier's own `ci.yml`, `--check` and `--against HEAD^`,
matching `stampscan`'s precedent exactly. **One residual, named rather than
hidden:** neither of those runs from this repo's actual pre-commit hook —
`.githooks/pre-commit` deliberately names no scanner (ADR 0008) and calls only
the shared registry, so a co-change violation is caught one push later by CI
(`--against HEAD^`), reported but not blocking, rather than at commit time.
Closing that gap needs a hook-plane, atelier-only, not-in-the-shared-registry
seam that `floor.py` does not offer today — see the module docstring, WIRING
RESIDUAL, for the two ways to close it and why this build takes neither
unilaterally.

## `signscan.py`, `signfleet.py`, `floorfleet.py` — the signing gate and the fleet views

Three tools whose doctrine lives elsewhere, listed here so this catalogue is
complete. Each module's docstring is its full manual.

- **`signscan.py`** verifies git commit signatures over a range against a trust
  list. It is the CI and hook half of `docs/method/SIGNING.md` (ADR 0007), and it
  runs `--warn` fleet-wide.
- **`signfleet.py`** answers for the whole fleet whether the signing gate would
  pass if it were enforcing. It runs `signscan` in blocking mode against every
  child, each resolved the way that child's own CI resolves it.
- **`floorfleet.py`** answers whether every repo in the estate is actually
  running atelier's floor. It enumerates conformance rather than assuming it
  (ADR 0008; `docs/method/PROPAGATION.md`). Its `shim:` and `hook:` columns also
  compare the hook file with `tools/pre-commit.sample` as it stood at the child's
  pin: `drifted` is a changed line of code, `reworded` a changed comment only.
  Neither is red. The commit-message hook (`.githooks/commit-msg` against
  `tools/commit-msg.sample`, `320/810`) is read by the same functions and shown on
  a line under each row (`msg-shim:`, `msg-hook:`; `msg_shim`, `msg_hook` in
  `--json`) with a count line. It is **reported, never red**: a child without it
  fails nothing and changes no exit code, and the count line prints with its zeros.
  Under `--from-github` the local `msg-hook` is `n/a`, as `hook` is.
  Each row also says what the repo declares itself to be, public or private, or
  that it declares nothing (`visibility` in `--json`; `160/1180` RNV3), and that is
  never red either.

### `ci-off` — a child whose CI is off by ruling (`320/1010`)

`floorfleet --status --check` reds a repo whose CI is not running the floor
(`absent`, `actions-off`, `no-runs`, `unregistered`), which is right for an
accident. For a repo that is off by the principal's ruling, the scheduled job
stayed red every day and hid every other red behind it. The child now records
the ruling in its own `.atelier-floor.json`:

```json
{
  "ci-off": {
    "why": "Actions off on the principal's ruling of YYYY-MM-DD, recorded at <where>",
    "ruled": "YYYY-MM-DD",
    "review-by": "YYYY-MM-DD",
    "covers": ["actions-off", "no-runs"]
  }
}
```

- **All four keys are required, and no others are allowed.** `why` cites the
  ruling, or quotes it where neither the repo nor the log of the job that prints
  this board is public. `ruled` is the ruling's UTC date and may not be in the
  future by that clock;
  `review-by` is a real date on or after it.
- **`covers` names states, and only the not-running ones**: `absent`,
  `actions-off`, `no-runs`, `unregistered`. Name every state the repo reads: a
  repo with no workflow at all reads `absent` and `unregistered`, and without
  the Administration permission a repo-level Actions switch reads as `no-runs`.
- **On the board** the row reads `⏸️ run:ruled-off (actions-off)` with both
  dates and is listed under *DECLARED RULED OFF*, because the tool reads the
  child's own word and cannot check that a ruling exists; `--check` does not red on it and
  `--json` carries `ruled_off: true` and the `ci_off_*` fields. It is never ✅.
- **It fails closed.** No declaration, a malformed one, or a passed
  `review-by` (🔴, with the days over) leaves the row exactly as red as it was.
  A state the row reads that `covers` does not name stays red, and `failing`,
  `behind`, `no-result`, `running`, `unknown` and `vendored` can never be
  covered. The parent cannot rule itself off its own board.
- **How it is read.** From the same file and the same plane as the rest of the
  row, so under `--from-github` it comes through the contents API and needs no
  workflow. A bare local run reads the working tree, committed or not, while
  `--status` reads the default branch, so use `--remote` to read both from there.
  A `floor.yml` or a run listing that could not be read is `unknown`, which no
  declaration covers. `floor.py` ignores the key: no check runs differently, and
  a mistake in it shows only on the board, so check one as you write it with
  `python3 <atelier>/tools/floorfleet.py --child .`. Tests:
  `tools/test_floorfleet.py` `RuledOffTest`.

## `flipcheck.py` — a read-only report of the pre-flip platform settings (`260/130`)

`python3 tools/flipcheck.py <owner/name> [<owner/name> ...] [--json]` reads, per
named repo, the five settings `docs/method/AUTONOMY.md`'s gate reads before a
flip: the wiki, the Actions policy, fork-PR approval, private vulnerability
reporting, and rulesets or branch protection. It prints a table of the value
read (and `--json` the same), with the house value beside the two that have one
(wiki off, private vulnerability reporting enabled). Report only: every call is
a bare `gh api` GET, and a test pins that. A read it cannot make, such as
fork-PR approval or branch protection on a private free-plan repo, prints `not
available` with the reason `gh` gave, makes the setting `partial` or `not
available`, and never fails the run or reads as set. Exit 0 whatever it could not
read, 2 for an argument that is not `owner/name`. It is a new tool rather than a
`floorfleet` subcommand because it takes named repos, not a discovered fleet, and
needs the reason for a failed read, which `floorfleet._gh_json` throws away; it
borrows `floorfleet`'s `gh` runner. Tests: `tools/test_flipcheck.py`, `gh`
stubbed.

## `local` in `.atelier-floor.json` — a repo adds a check of its own

The hook set is atelier's, and that reads as "a child cannot add one". It can: a
`local` block in the repo's `.atelier-floor.json` names a script the repo ships,
and the floor runs it on the planes you choose, in the same hook and the same CI
that already run the shared checks. Reach for it before filing a hand-up for
"wire my checker into the hook" (the seam is older than most such requests).

```json
{
  "local": {
    "config-loads": {
      "run": "tools/check_config.py",
      "why": "a duplicate key in the service config must never be committed",
      "planes": ["hook"],
      "args": ["--staged", "--root", "{root}"],
      "scope": ["config"]
    }
  }
}
```

- **Keys.** `run` (repo-relative, inside the repo, invoked directly, never
  through a shell) and `why` (one line) are required. `planes` defaults to both
  `hook` and `ci`; hook-only is legitimate for a check CI cannot run, such as one
  that needs a machine-local list or a library CI does not install. `args` takes
  the same `{root}` templates as the shared checks, and `scope` narrows the tree.
- **It only adds.** A local name that collides with a shared scanner is a config
  error, so the seam cannot replace or weaken a fleet check. Softening one of your
  own checks uses the ordinary `advisory` / `disabled` keys.
- **It fails closed.** A declared script that is missing blocks, as a missing
  shared scanner does.
- **It is visible.** Local checks show in `floor.py --list`, in `--json`, in the
  render (tagged `local`) and on the `floorfleet` board.
- **It may state what it is.** A `declares` object takes the same five fields as
  a registry `Declares`; see below. A malformed one reads as *missing*, never a
  config error.

A rule that needs a reviewer's judgement goes in `checklist` instead (§
`checklist.py`, at the end of this file).

The full contract is the docstring of `tools/floor.py` (§ *The repo-local seam*)
and the `.atelier-floor.json` bullet in `docs/build/REPO-STANDARD.md`. Check the
hook with `python3 tools/floor.py --list --plane hook`, then stage a deliberate
defect and watch the commit block.

## `floor.py`'s own `coverage:` line (`115/130`)

After its board, floor prints one line in the shape every tree scanner prints,
counting checks rather than files: `coverage: 20 check(s) run · 21 check(s)
listed`. A check counts as run only when floor invoked it and it did not exit 2,
the code for a scan that could not run; one disabled, skipped (off this plane, or
no tree to read), missing, or refused before it started is listed and not run. When none ran, the line ends with the shared
"scanned nothing" warning, so a floor that executed nothing no longer reads
like a clean one. `--json` carries the same counts as a `coverage` key
(`checks_run`, `checks_listed`, `scanned_nothing`) and a `ran` flag on each
result. Informational only: no exit status moves. Floor does not add up the
scanners' own lines: their units differ, and reading them back would mean
capturing output it streams live.

## `floor.py`'s `visibility-declared` line — the two declarations, compared (`115/420`)

A repo says what it is twice: `"visibility"` in `.atelier-floor.json`, which CI
checks against GitHub (`260/050`), and the `**Visibility:**` line of its
`CLAUDE.md`, which a session reads first and nothing checked. On the CI plane
floor now compares the two. It reads the first `**...visibility:**` label in the
root `CLAUDE.md` and takes the first `public` or `private` word within a few
words after it (`**Visibility:** PRIVATE`, `**Repo visibility:** **PUBLIC**`,
`**Visibility: PUBLIC**`, "PRIVATE now, but the repo was PUBLIC" all read as the
first word). It needs no network, so it runs wherever the CI plane does, not only
inside Actions, and it is **soft**: green only when both sides were read and
agree; a disagreement, a missing `CLAUDE.md`, a line it cannot read with
confidence ("not public", "public-facing", no word near the label), and a
config with no `visibility` all show 🟡 as "not compared", never as agreement,
and none changes the exit status. It echoes none of the repo's own text. Which
of the two is canonical is not decided here: it is the principal's, still open
on `115/420`, and a blocker built before that is ruled would pick one. It is not
on the hook plane, which would add a row to every commit.

## `floor.py --declarations` — every check states five things (`115/120`)

Each registry entry carries a `Declares` beside its `why`: the **rule** it serves,
by citation; the **grounding** incidents with a replay test for each; the
**purpose gap**, what the rule needs that the check does not measure; the
**evidence window**; and its **posture**, cheap-failure or forbids-the-act. A field
the check cannot honestly meet is an `Unmet` with its reason and the board item
that owes it. The standard is `docs/method/GUARDS.md` § *What every check declares*,
the schema and census `docs/decisions/2026-11-09-1334-check-declaration-standard.md`.

**Reported, and only reported.** No exit code on any plane reads a declaration,
here or in any child. Where it shows:

- `floor.py --list` adds a `decl N/5` column before the `why`. `N` counts `met`
  fields, which is the same test "meets all five" uses.
- `floor.py --declarations` prints each check field by field and exits 0.
  With `--json` it prints the report.
- `floor.py --plane ci`, and `floorfleet`, carry one line, for example
  `🟡 declarations: 21 checks, 0 meet all five (floor.py --declarations)`. The
  hook plane prints nothing and pays nothing.
- `--json` on any run carries a `declarations` key, always present.

Per field the reader says `met`, `resolves` or `unmet`, or `missing` when the
check has no declaration: **only a machine's half.** A citation resolving (the
file and heading, ADR or board item exists) reads `resolves`, and a person
reading it against the check is what makes it `met`, recorded in `reviewed`,
which must name a verdict file that exists under `docs/reviews/`. A replay
resolves by `ast`, with no import and no run. A check's own `local` declaration
in `.atelier-floor.json` resolves against that repo, and a fleet check's
against atelier's tree.

The citation grammar is `docs/method/<file>.md § Heading` or `docs/build/<file>.md
§ Heading`, a path under `docs/decisions/`, `ADR 0008`, or `board 320/200`; replays
are `tools/test_x.py::Class.test_name` for a method, or `tools/test_x.py::test_name`
for a function at the top level of the module (`320/1230`).

**A reasoned allow-marker counts.** `GUARDS.md` § *Before building a check* settled
on 2026-11-12 that one brings the licensing context inside the evidence window.
The checks that lean on a marker still state `window` as `Unmet`, because each
one's own `fits` answer is not written yet (`115/120`).

## `report.py` — the shared exit-code contract and report lines

Not a check. Fourteen floor scanners import it for the parts of their output
that were the same everywhere (`115/080`, part 3). It holds the exit codes (0
nothing blocking, 1 blocking findings, 2 the scan itself is broken), the
wrapper that turns a config error into exit 2, and the exit-2 stderr lines (a
missing root, a missing path, an unreadable file, a failed `git diff`, an
absolute `--staged` path). It also holds the `✓ <name> clean — …` and
`✗ <name>: N …` heads, the `suppressed:` tally line with its allow-marker
breakdown, the finding-cap lines, and the `(--warn: advisory only …)` notice.

<!-- exitcodes:begin -->
**The exit-code contract, stated once** (`160/730` RT10; the per-scanner
sections below point here and add only what is theirs). `0`: nothing blocking,
meaning clean, only advisory or report-only findings, or `--warn` given. `1`:
blocking findings. `2`: the scan itself is broken and cannot be trusted, meaning
a usage or config error, a missing root or path, a file it could not read, a
failed `git diff`, an ignore glob with no reason, or a crash. `--warn` turns `1`
into `0` and never touches `2`: a broken scan is not a pass.
<!-- exitcodes:end -->

Every difference between scanners is a parameter: the scanner's name, its
tally fields in its own order, the finding noun, the tail of a head line. None
is a shared default. Lines that genuinely differ stay in their scanner:
`leakscan`'s clean head, `indexscan`'s over-cap line, and the `⚠` heads of the
advisory checks. `pointerscan.py` and `board.py` keep their own copies for now.

It also reads git's path output (`115/260`). git C-quotes a path holding a
non-ASCII byte, tab, newline, double quote or backslash, so a parser that
expects a bare path misses the file. `nul_paths` reads `-z` output (the raw
path; `board.py`, `harvestscan.py`). `diff_header_path` and `unquote_c` read
the `+++` header of a staged diff, which has no `-z` form.

The same three guards read the staged diff through one function,
`staged_added` (`115/280`). It follows the diff's structure, not its look: a
file header is only what git writes between `diff --git` and a file's first
`@@`, and a hunk's `@@ -a,b +c,d @@` counts say where its body ends. An added
line whose own text begins `++ ` prints as `+++ …`, and used to pass for a
header, moving the lines after it to a posed file name. It fails closed: a
diff that does not fit its counts is exit 2, never a guess. Each added line
comes with its real line number in the file the commit produces, and all three
guards report a finding at that line (`115/300`): a marker staged on line 5 of
a file whose lines 1-4 are unchanged is reported at 5, not at its position
among the added lines. One input class moved with it (`160/830`): an added line
holding a form feed, vertical tab, NEL, U+2028 or a lone CR before a marker is
one line to git, so the marker is not at column 0 and `conflictscan` no longer
flags it, as on the whole-tree plane.

The command that reads the diff is pinned (`160/800`), so a user setting cannot
change what the guards see. `diff.suppressBlankEmpty`, `diff.interHunkContext`
and `GIT_DIFF_OPTS` could make the reader refuse a legitimate diff (exit 2, on
all three guards, with no remedy named); all three are pinned or scrubbed, and
a refusal now says it is not a finding and how to see the raw diff. `--no-relative`
keeps paths root-relative from a subdirectory. The filter is `ACMRT`: a file
that replaces a symlink (or the reverse) is a typechange, which `ACMR` never
showed to any guard. A `-diff` or `binary` attribute staged with a text file
made git print "Binary files differ" and no line, hiding a secret; a path git
calls binary whose index copy has no NUL in its first 8000 bytes is now read
again with `--text`. A genuinely binary file is never turned into lines.
`diff.<driver>.textconv` is left unpinned on purpose: it lives in the user's
own config, not in a commit, and pinning it off would remove the extra cover a
textconv for PDF or DOCX gives. **Not bounded:** the staged plane holds the
whole diff in memory, unlike the whole-tree plane (`020/370`); what an
over-long staged line should do is a ruling still to be asked (`160/800` SX6).
`floor.py` no longer reads an advisory count off a scanner that exited 2, which
had it report "the count contract has drifted" beside the real cause.

The staged guards read their positionals through one function too (the three
boundary guards, plus `datescan`, `sizescan`, `spellscan`, `reviewscan` and
`wrapscan`): `resolve_staged_scope` (`115/360`, `160/950`). `.` is the whole
diff, `./docs` and `docs//` mean `docs`, and `docs` is the `docs/` subtree,
never `docs-extra/`. Git decides what a positional names (`git ls-files` for
the index, plus the paths the commit removes), so a spelling the filesystem
forgives and git does not (a different case, a decomposed Unicode name) cannot
make the scan cover nothing. These exit 2: an absolute path, one that climbs
out with `..`, one git does not know (a typo, a glob, an unexpanded `~`, a
directory the repo lacks, or one on disk that holds no tracked file, which the
floor's hook plane then blocks on, enforced or softenable, by the ruling of
2026-11-09), and a `--root` that is not the repo the process runs in (the staged
diff is the repo git's environment selects, normally the current directory's;
all eight guards make this check). A tracked directory the commit does not touch
is not refused: that is a commit outside the scope.
`leakscan` judges its positionals once and cuts all three of its path lists by
the answer.
`test_report.py` tests each helper and pins each converted scanner's lines as
literals. What a scanner prints reaches every child's CI at its next run, so a
shared edit that changes one of those lines fails the suite first.

**Finding IDs.** Nine scanners end each finding line with a namespaced ID,
`<scanner>:<kind>`, and give each `--json` finding an `id` field (`sizescan`
gives an `ids` list, which holds one ID). The kind is exactly the scope that
scanner's allow-marker accepts, so the ID copies into the narrowest marker there
is:

```text
  a.txt:1  [high/structural] email → a.b…nz (17 chars)  [leakscan:email]
  a.md:1  [us-spelling] 'color' → 'colour'  [spellscan:color]
```

`leakscan:email` becomes `# leakscan:allow:email: <reason>`. The kind is a
rule name in `secretscan` and `leakscan`, the word in `spellscan`, and the
finding's kind in `linkscan`, `datescan`, `pathscan`, `licenscan`, `sizescan`
and `pointerscan`. A finding no marker can exempt still gets an ID, and three
kinds say so inside the bracket: `[licenscan:no-license, no marker]`,
`licenscan:expect-mismatch` and `sizescan:cold-content` (`160/750` MK2). A
`leakscan` hit in a path name has no line either; its location says `in the path
name`. The rest of each line, and every exit code, is unchanged (`115/080`).
`conflictscan` and `wrapscan` print none: their marker takes no scope, so there
is no kind a marker could name. `indexscan` prints none although its marker takes
one scope, `date-mismatch`. `reviewscan`, `publishscan` and `harvestscan` have no
per-finding kind either.

## `anchoredrx.py` — linear-time stand-ins for three greedy-run regexes

Not a check. Three rules each open with a greedy character class that must be
followed by a literal: `leakscan`'s `email` (`[A-Za-z0-9._%+-]+@…`),
`secretscan`'s `basic-auth-url` and its `URL_RX` carve-out
(`[A-Za-z][A-Za-z0-9+.-]*://…`). The regex engine restarts the class run at every
word boundary and scans to the end of the run before it fails on the literal, so
a line of short boundary-rich runs (`1-1-1-`, `sk-`, `eyJ.`) cost O(n²): about
twenty-two minutes for a 1 MiB line, in a blocking hook (cold pass `160/720`,
GT1). The gates skip the rules on lines without the literal; one trailing `@` or
`://` reopened the path.

`AnchoredRx` keeps the original compiled pattern as the single statement of
what matches, and tries it once per maximal run, at the first position that
satisfies the pattern's own start condition (`\b`, or `\b` plus a letter) at or
after the previous match. It yields the same match objects in the same order;
`test_anchoredrx.py` proves that against the originals on a fuzzed corpus
including adjacent matches, and proves the cost grows 4x for 4x the line. It is
the stand-in for a possessive quantifier that the Python 3.9 floor does not
have, and would not be enough anyway: the restarts, not the backtracking, are
the cost.

**A gate is declared on its rule.** `Pattern.gate` in `leakscan` and
`secretscan` is the rule's cheap necessary condition (`110/130`, lever 4),
written beside the regex it conditions, so widening the regex and re-reading the
gate are one diff hunk. `GATES` / `NAMED_GATES` are derived from the rules and
are the one table the scan loop and the shadow spans read. The suites prove
every gate necessary against a corpus **generated from each rule's own regex**
(`test_support_regex.py`: one line per alternative of every alternation), not
only against a hand-kept list; and that no gated rule is case-insensitive unless
its gate is flag-aware. `test_scanner_rules.py` pins the three rules the two
scanners copy (`private-key-header`, `aws-access-key-id`, `jwt`) to each other,
declaring the one intended difference, and runs every rule table through
boundary-rich lines at two sizes: the control shape for this defect class, which
had been found three times by hand. A regex known to be quadratic and not yet
fixed is listed with its reason (`pathscan`'s scheme-URL pattern, `BP9`), and the
test fails when the entry has become linear.

The speed figures in `CHANGELOG.md` for the gates (about 3x for `leakscan`, 4.6x
for `secretscan` on a 50 MB corpus) were measured once on a corpus that is not in
the repository; the equivalence claim re-runs, the speed figure does not. A
future figure names its corpus shape or ships a generator.

## `commitmsg.py` — reading a commit message, for the commit-message plane

Not a scanner. The checks that declare a `msg` template (`namescan`,
`quotescan`) read a commit message and the pushed range the same way through
this module: on the message plane a verbose commit's scissors section removed,
and comment lines too only when git will remove them (with `-m` or `-F` git keeps
a `#` line and it lands, so it is read; git tells the hook by setting
`GIT_EDITOR=:`, and `commit.cleanup` is honoured, `160/1390` MP1); history on CI
read as git stored it, every line included; the first non-blank line as the
subject; and on CI the event's `before` or a pull request's base as the range
(`HEAD^..HEAD`, and a note, when neither resolves).

## `filewalk.py` — the one file walk every scanner shares

Not a check. Every tree-walking scanner calls `walk_files(base, skip_dir_names)`
for the files it reads (`115/080` part 1, `110/110`). **Inside a git work tree
it streams `git ls-files -z -t --cached --others --exclude-standard`**: tracked
files plus untracked files that are not ignored, which is everything that could
be committed. A gitignored file can never be committed, so not reading it loses
no protection (one repository went from 15.8 GB walked to its 132 MB tracked).
Anywhere else (no repository, the root itself ignored, git missing or failing)
it falls back to `os.walk`, pruning in place. Each scanner passes its own
skip-name set, and a directory whose `.git` is a file (a linked worktree or an
initialised submodule) is always pruned. A nested plain clone is walked with
`os.walk`, so its content is still read.

`dirs_named(base, "docs", "reviews")` lists the directories of that name the
same walk reaches. `reviewscan` starts from it, so a draft brief in another
session's worktree under this tree cannot block this tree's commit; `linkscan`
builds its suggestions from the walk too, so it never points into that worktree
(`160/410` LW1 LW4, `160/420` FW7). The skip names are read at the call, and one
bare string is refused (FW5).

What the walk guarantees, and what it does not (cold pass `160/600`):

- **Tracked files are read even under a skip name, for the three boundary
  guards** (GW1). `secretscan`, `leakscan` and `conflictscan` pass
  `read_tracked_under_skip=True`, so a credential committed at `.vscode/…`,
  `venv/…` or `node_modules/…` no longer passes the whole-tree plane while the
  staged plane catches it. The skip names then apply to untracked entries and
  nested walks only. Every other scanner keeps its skip contract unchanged: a
  prose or licence check has no business reading vendored output.
- **A yielded path never has a symlinked parent directory** (GW4). Git can index
  `d/f.txt` while the worktree has `d` replaced by a link out of the root; that
  file is not read.
- **Scanning does not run what the tree names** (GW5). Every git call runs with
  `core.fsmonitor=false`, because a repository's own `.git/config` can name a
  command for it and `ls-files` would run it. Git itself still parses that
  tree's index and config.
- **A fallback that hides a failure says so** (GW2). Git reporting "no
  repository" is the ordinary case and is silent. Git failing for a tree that
  carries a `.git` entry (dubious ownership, a corrupt `HEAD`) prints one stderr
  line and records `os.walk:git-failed` in `LAST_MODE`, because the wide walk
  reads the ignored files again and the result would otherwise change with the
  machine.
- **It holds the one answer for a git call at another repository** (`320/1110`).
  Git exports `GIT_DIR`, `GIT_INDEX_FILE` and their like to a hook, and they win
  over `git -C <dir>`, so from a linked worktree's commit a read of atelier would
  read the child. `filewalk.other_repo_env()` is the environment without them
  (`REPO_ENV`, held to git's own `rev-parse --local-env-vars` by a test). A tool
  that reads any repository but the one being committed passes it: `pins`,
  `estate`, `stampscan`'s reads at the pin, `floorfleet`, `signfleet` and the
  tools half of the tree line. A check that reads the commit itself must not:
  `git commit -- <path>` names a temporary index in `GIT_INDEX_FILE`, and without
  it the check judges the wrong content.
- **No git call has a timeout** (GW8). A hung git hangs the guard; it stops, it
  does not pass.
- **It answers "which paths", not "which content"** (GW10). At the hook a
  staged-then-deleted file is committed unread and a file whose worktree copy
  differs from its staged copy is read in the worktree version. The boundary
  guards avoid this with `--staged`.
- **A nested clone's own ignored files are read** (GW9), deliberately.
- **What the `os.walk` fallback prunes is counted, not read** (`320/900`). A
  caller passes `pruned=filewalk.PruneCount()` and the fallback adds the
  regular files under each skip-named directory it steps over (`.git`
  directories, linked worktrees and symlinked directories excepted). Opt-in,
  because counting lists the pruned subtree. `secretscan`, `leakscan` and `conflictscan` print
  it as the last part of their `suppressed:` line, `N file(s) under a pruned
  directory`, zero included, and in `--json` as
  `suppressed.files_under_pruned_directory`. A non-zero count also ends the
  `coverage:` line with `⚠️ N file(s) under a pruned directory were not read`:
  a caller that publishes a plain tree would otherwise read green with files
  unread. It is a warning only; the exit code is unchanged, so a caller that
  must refuse reads the count. **Git mode counts too** (`115/560`): an untracked,
  not-ignored file under a skip-named directory (say `.vscode/`) that git lists
  but the skip names drop is counted from git's own listing, never opened, by
  the same rule; gitignored files are not listed, so are not counted. The
  set of files read is unchanged. The staged (pre-commit) plane never walks, so
  skip names do not apply to it. `conflictscan` takes the same counter. The
  other scanners on this walk can too; none does yet.

The per-scanner ignore files (`.leakscanignore` and its siblings) may still
carry globs for nested worktrees that git mode already drops; they are harmless.
`linkscan`, `reviewscan` and `pointerscan` walked with their own code until
`115/250` and `160/420` FW7, so they too no longer read ignored trees (GW7).

`test_filewalk.py` holds a shape matrix: one repository with every shape the
modes could differ on (tracked, untracked, ignored, force-added past an ignore
rule, deleted but cached, symlinks, a nested clone, a linked worktree, skip
names) and the expected set written out.

## `estate.py` — where the main checkout is, and where its neighbours live

Not a check. The one answer to "a `../<sibling>` reference, from here: where does
it land?" (`320/180`, `320/660`), used by `pathscan`, `linkscan`, `pins`,
`floorfleet` and `signfleet`. `main_checkout(repo)` finds the main checkout from
any linked worktree through `git rev-parse --git-common-dir`. `parent(repo)`
names the folder to look for neighbours in, and `landings(root, target)` gives
every place a path that leaves the repo could really be.

**The setting.** `ATELIER_ESTATE_ROOT`, or else the git config
`hooks.atelierEstateRoot`, names the folder holding the repos and any group
folders. It is the same two carriers, in the same order, as `ATELIER_TOOLS` /
`hooks.atelierTools`, and for the same reason: an environment variable set in a
shell does not reach a hook started by an editor, while a `git config --global`
line reaches every repo. Unset means direct siblings, and nothing changes. A
value that is not an absolute directory is reported on stderr and ignored.

**What it does not do**, named: it resolves references for the tools. The
floor's drift check is not keyed to it: that command finds the parent through
the hooks' tools setting instead (`320/180`). That setting names atelier's own
checkout where the scaffold wrote it. Where `/atelier:repo hook` wrote it, it
names the installed plugin's copy, which need not be in a git repository; the
drift check then fails and gives no result, while the hook still works. And it
cannot land anything on a host with no parent checkout at all (`320/660`'s
addendum).

## `fence.py` — which Markdown lines are code

Not a scanner: the one rule the scanners share for code fences. A fence closes
only on a run of its own character at least as long as its opener, so a
three-backtick example inside a four-backtick block stays quoted. `linkscan`,
`pointerscan`, `sizescan`, `reviewscan` and `floor.py` load it; `ccclose` holds
the Node copy, and one set of cases is run through both. Eight other scanners
still hold their own copy of the same rule: use this one when you next touch
them, and in any new tool.

## `allowmarker.py` — Allow markers and ignore files

Not a check. The one grammar every scanner reads its exemptions with
(`115/080`, `160/480`). Each scanner keeps its own marker word and its own
result type; the shared module owns the mechanism, so a change to it reaches all
of them at once and a test pins each scanner's parameters.
The scanners import it with `filewalk.py` and `report.py`, so the unit of reuse
is the `tools/` directory and not any one scanner file.
Other repos also load it by file path, without a `sys.modules` entry (a
child's own hook does), so it must stay loadable that way: no `dataclass`,
and `test_allowmarker.TestLoadsByFilePath` proves it on every run (`115/470`).

**The marker** is `<scanner>:allow[:<scope>]: <reason>`, with a word boundary
before `<scanner>`, a colon, then a reason that starts with a letter, digit,
underscore or an opening quote. A marker with no reason is a mention and exempts
nothing. The scope is optional and narrows the marker to one finding kind (a
rule name or a word); the unscoped form exempts every kind in its unit, which is
the deliberate whole-line case (`method/GUARDS.md`, *Granularity*).

| Scanner | Unit a marker exempts | Scope it takes |
|---|---|---|
| `leakscan` | a line | rule names, comma-joined (`email,ipv4`); `local-term` for the term list |
| `secretscan` | a line | one rule name (`aws-access-key-id`, `assigned`, `high-entropy`) |
| `datescan` | a line | one kind (`non-iso-date`, `relative-time-word`, `invalid-iso-date`) |
| `linkscan` | a line | one kind (`missing-file`, `missing-anchor`, `outside-root`) |
| `spellscan` | a line | the one US word the marker is for |
| `pathscan` | a line | `missing-path`, its one kind |
| `licenscan` | a file or declaration | a kind (`no-license`, `unknown-license`, `mismatch`, ...) |
| `sizescan` | a file header | a kind (`cold-content`, `harvest-integrity`, `size-advisory`) |
| `pointerscan` | a pointer or its file | a kind (`grammar`, `cycle`, `state`) |
| `reviewscan` | a record (unscoped) or a brief (`deferral`) | `deferral` for check 2; unscoped for check 1 |
| `indexscan` | one index entry (`date-mismatch` form) | `date-mismatch`; the bare form names the entry |
| `conflictscan`, `wrapscan` | a line | none: a marker written with a scope exempts nothing |
| `blockscan`, `stampscan` | a block | none; the reason may start on the next line |
| `attribscan` | a list block | none; the reason may start on the next line |
| `namescan`, `quotescan` | a commit message | none; the reason may start on the next line |

A scope that names none of a scanner's kinds keeps the old whole-unit reach in
`licenscan`, `sizescan`, `pointerscan`, `pathscan` and `reviewscan`, and
exempts nothing in the rule-matching scanners (`leakscan`, `secretscan`,
`datescan`, `linkscan`, `spellscan`). `conflictscan` and `wrapscan` take no scope, so
`conflictscan:allow:foo: why` exempts nothing and is noted as unparseable (`115/230`
item 2; until 2026-12-27 it exempted the line).

**Fails closed** (`160/480`, Mike 2026-11-09: *"Strict, with a warning
period"*):

- A **malformed scoped marker** is one whose first colon is followed at once by
  a run with no space that reaches a second colon but is not a valid scope with a
  reason: `leakscan:allow:ipv4:` (no reason), `leakscan:allow:email, ipv4: why`
  (a space in the scope), `leakscan:allow:a,: why` (a trailing comma), a list
  where the scanner takes one word. It exempts nothing. It used to be read as
  the unscoped form with the scope word as the reason, which exempted every rule
  on the line; that stayed so, with a stderr warning, until 2026-12-09, and the
  grace code is deleted. No date or clock is involved now.
- A **scope with no reason** (`115/230` item 1) exempts nothing:
  `datescan:allow:relative-time` or `leakscan:allow:email,ipv4`
  with nothing after the scope, or with only `-->`, a full stop or the line's
  end. It used to be read as the unscoped form with the scope word as its
  reason, which exempted every kind on the line. A glued word followed by a
  space and more words (`datescan:allow:historical record`) is still read as an
  unscoped marker whose reason lacks its leading space; write the space. With a
  colon later in that reason, inside 80 characters
  (`datescan:allow:historical record: see ADR 0005`), it is the malformed shape
  above and exempts nothing.
- A marker **inside an inline code span** is a mention and exempts nothing, in
  every scanner. Put the syntax in backticks to document it, with the whole span
  on one line: spans are read a line at a time, so one that wraps to the next line
  is not seen as a span. A prose mention
  outside a code span that happens to fit the grammar still counts; that residual
  is inherent to the grammar.
- A line that carries the **marker word but no recognised allowance** (a marker
  with no reason, a scope with no reason, a broken scope, a
  prose mention outside a code span) gets one stderr note per distinct marker
  head per run: `allow-marker
  present but unparseable, so it allows nothing` (`110/010`). A note only: it
  shows the marker's head and never the line (text glued to the marker that is not
  shaped like a scope is counted, not shown), changes no result or exit status,
  and fires on any line a reader is asked about, finding or not.

`python3 tools/allowmarker.py --census [--root .]` lists the malformed markers
in a tree (file, line, marker head) and exits 0, so a repo can find its own.
Each exempts nothing. A row inside an open quote or code span is labelled
probably a mention, a marker in a file its own scanner ignores is counted and not
listed, and a head is printed cut to length with control characters replaced
(`160/1190` SML1 SML2). It always says how many files it did not read (over 3 MB,
or unreadable) and names them, so a count of none is a measurement.

**Ignore files** (`.<scanner>ignore`, `.leakscanignore` and its siblings) hold
one glob per line, each with a reason: a trailing `# reason`, or a comment block
directly above in its own stanza (a blank line ends it). An unreasoned glob is a
config error and the scan exits 2. The match is Python's `fnmatch` on the
repo-relative path, **not** gitignore: `*` also crosses `/` (`docs/*.md` matches
`docs/sub/a.md`), `**` means the same as `*`, a leading `/` never matches, `!`
is a literal character that negates nothing, and `g/` or a bare directory name
`g` matches everything beneath it. A glob that can never match exempts nothing,
silently; write each glob as a path from the repo root.

`.publishscanignore` goes through the same loader with stricter parameters
(`210/590`), so two of the rules above do not hold for it. Its reason must be a
trailing `# reason` on the glob's own line (a stanza above does not count, and
the error is `StrictIgnoreFileError`), and a glob matches the whole path,
case-sensitively, with no directory form. A `#` glued to a glob is refused, C0
controls are dropped as the file is read, and a directory of that name reads as
no file. `load_ignore_globs` names the parameters (`same_line_reason`,
`refuse_glued_hash`, `strip_controls`, `file_only`) and `ignored` the two
matching ones (`case_sensitive`, `directories`).

**A dated deferment** (`110/060`, slices 1 to 3). A glob meant to be fixed rather
than accepted can carry an expiry: write `review-by: YYYY-MM-DD` in the comment
attached to it, either the stanza above or its trailing `# reason`. A stanza's
date covers every glob in that stanza.

```text
# Drafts still being rewrapped; fix them, do not keep them. review-by: 2027-01-31
docs/drafts/
docs/notes/scratch.md  # imported as-is, review-by: 2027-02-28
```

`allowmarker.ignore_deferments(text, today)` reads it with the same grammar as
the loader. It returns each glob with its date (or none) and marks the date
lapsed when it is strictly before `today`, a UTC date, the comparison a floor
`advisory`'s `review-by` uses. An unreadable value is **reported, never
dropped**: `review-by: soon`, an impossible date such as `2026-02-30`, an empty
value, or two different dates on one glob each count as malformed. The token is
`review-by:` as a whole word, so `pre-review-by:` is not it.

**Twelve scanners read it** (slice 1: `wrapscan`; slice 2, 2026-11-23:
`leakscan`, `secretscan`, `conflictscan`, `datescan`, `licenscan`, `linkscan`,
`indexscan`, `pathscan`, `sizescan`, `spellscan`, `stampscan`), each from its
own `.<name>ignore`. `secretscan` also reads `.secretscanvalues` (a date on a
vouched value). `leakscan` also reads `.leakscanbinaries`, where the date
dates a binary accepted for now; it prints one count line over both files and
names the file on each 🟡 line and in each `--json` entry (`file`). Each prints
one more stable line after its `suppressed:` line, known zeros included, then
one 🟡 line per lapsed or unreadable date. `--json` carries the same facts under
`deferments`. Run on 2026-11-16:

```text
  deferments: 2 deferment(s) with review-by · 1 lapsed · 1 malformed
    🟡 .wrapscanignore:2 'docs/drafts/' review-by 2026-01-31 LAPSED (289 days over)
    🟡 .wrapscanignore:7 'docs/bad/' review-by unreadable: 'soon' (write one YYYY-MM-DD date)
```

The shared calls are `allowmarker.read_ignore_deferments`, `deferment_report`
(`deferment_report_multi` for `leakscan` and `secretscan`) and `deferments_dict`; a scanner adds
one `IGNORE_FILE` name and a `deferments` field to its tally. The scanners with
no tally object (`sizescan`, `stampscan`) take an optional `deferments` argument
to `render_human`, which prints nothing when it is `None`.
`tools/test_ignore_deferments.py` runs the same checks over all eleven slice-2
scanners (and `test_wrapscan.py` over `wrapscan`), so one that loses the wiring
fails by name.

**On the floor line and the fleet board** (part 2, 2026-11-24). Both show a
check's dated deferments the way they show an advisory's expiry, from the same
ignore file(s) read through the same parser (`allowmarker.DEFERMENT_FILES` maps
each check to its file(s), and a test holds it to each scanner's own name).
A repo with no `review-by` dates prints exactly what it did before: unlike the
scanners' own `deferments:` line, the floor line prints nothing for a zero.

```text
  🟡 wrapscan    enforced  (🟡 deferments: 1 lapsed (longest 326 days over), 1 unreadable review-by — warning only)
  ✅ spellscan   enforced  [2 deferment(s), next review by 2027-01-31]
      🟡 wrapscan deferments: 1 lapsed (longest 326 days over), 1 unreadable review-by — warning only
      ⚠️  spellscan deferments: 2 dated, next review-by 2027-01-31
```

The first two are `floor.py` lines (a lapsed or unreadable date is a 🟡 note in
the joined note list; a live one is the bracket, like an advisory's
`[review by ...]`); the last two are `floorfleet` rows under the repo. A ❌ or 🔴
mark is never overridden. `floor.py --json` carries `deferments` on every
result (`dated`, `lapsed`, `malformed`, `longest_days_over`, `next_review_by`,
zeros kept); `floorfleet --json` carries a `deferments` map per child, with only
the checks that declare a date, as `advisory` does. `floorfleet` reads the
ignore files through the same reader as the rest of a row, so `--remote` makes
up to fourteen extra reads per repo.

Both show **ignore-file dates only**, never a line marker's (`110/060` slice 7,
2026-11-28, measured and not built): a marker counts only in its scanner's own
context (its ignore globs, fenced and example text, scope, and block structure
such as a `pointerscan` item), which a walk outside the scanner cannot
reproduce. On atelier's own tree a dated `wrapscan` example in this README would
count 1 to such a walk and 0 to `wrapscan`, so the floor would disagree with the
scanner. A line marker's date is read from the scanner's own `deferments:` line
and `--json`, the one surface that knows which markers count.

**Warn-only for now.** A lapsed or unreadable date changes no exit status, and
no verdict on the floor line or the board. An advisory's expired date goes red;
a deferment's does not yet. Children run atelier's floor at `@main`, so making
it red or blocking is a separate, announced step.
A scanner not listed above has no ignore file of this kind; a `review-by:` in
any other file is still only a comment, unless it sits in a line marker's
reason (below).

**On a line marker** (part 4, 2026-11-27). A `<guard>:allow:` marker is pure
acceptance, so one written for a thing meant to be fixed can carry the same
expiry: write `review-by: YYYY-MM-DD` in the marker's reason.

```text
| a wide table row | ... | <!-- wrapscan:allow: imported table, rewrap it. review-by: 2027-01-31 -->
```

`allowmarker.marker_review_by(rx, text)` reads it with the glob form's token
rules (one date, or it is reported unreadable; a trailing full stop or comma is
punctuation). The reason runs from its first character to the end of that line,
cut at the next `<word>:allow` marker head (a second marker on the line keeps
its own reason) and at a `-->` or `*/` closer. A `review-by:` inside an inline
code span is a mention, as the marker itself would be. **The marker grammar
does not change:** the date is read only from a marker its scanner has already
counted, after the scanner has decided what it exempts, so a reason that
already held the words `review-by:` exempts exactly what it did; the most it
gains is a 🟡 line.

**Sixteen scanners read it** (`wrapscan`, `datescan`, `linkscan`, `pathscan`,
`spellscan`, `secretscan`, `leakscan`, `conflictscan`, and, from 2026-11-28,
`indexscan`, `licenscan`, `sizescan`, `stampscan`, and, from 2026-11-28, the
four with no ignore file that honour a line marker: `attribscan`, `blockscan`,
`pointerscan`, `reviewscan`), each calling
`allowmarker.record_marker_deferment` where its reader counts a marker, once
per file and line, and passing the result to the same `deferment_report` and
`deferments_dict` as its ignore-file dates. One `deferments:` count line covers
both; a marker's 🟡 line names its file, line and marker word, and its `--json`
entry carries `file`, `line` and `marker` where a glob's carries `glob`:

```text
  deferments: 1 deferment(s) with review-by · 1 lapsed · 0 malformed
    🟡 docs/a.md:12 wrapscan:allow review-by 2026-01-31 LAPSED (300 days over)
```

Warn-only, as the glob form: no exit status changes. A scanner reports the
dated markers on the lines it reads, so a hook run over a staged diff reports
those in what it reads, not the whole tree's. The floor line and the fleet
board do not show marker dates yet: they read ignore files without running a
scanner, and a marker can be anywhere in the tree. `quotescan` and `namescan`
read their marker from a commit message, which cannot be re-dated after the
commit, so a date there would lapse for good and never be fixed: they do not
read one.

The four added on 2026-11-28 differ at the read site, not in the rule:

- `indexscan`: the marker is `indexscan:allow: <entry> <reason>`, so the reason
  begins after the entry name. `marker_review_by(rx, text, skip_words=1)` (and
  `record_marker_deferment`'s `skip_words`) says so: the first word is the
  entry, never read as a date. Both forms are dated, the unlisted-entry marker
  and the line-bound `date-mismatch` one, and only in a file that declares an
  index (a marker in any other file is nobody's).
- `licenscan`: dated where a declaration's line marker is read, and on the
  LICENSE line whose marker retires the "licence not recognised" note.
- `sizescan`: the marker lives in the file's first 15 lines (its header); the
  first counted one is dated, on its own line.
- `stampscan`: a marker inside a stamped block is dated only when it skipped
  the block. On a floor stamp the marker is ignored (the floor is always
  compared), so it is not honoured and its date is not reported.

The four with no ignore file (2026-11-28) have no glob dates, so a dated marker
is their only deferment. They print the shared block (`deferments:` count line,
then a 🟡 line per lapsed or unreadable date) only when a marker carries a date,
after the lines they always printed, so a tree with no dates prints byte for byte
what it did; `--json` always carries `deferments` (an empty list when none).
`allowmarker.record_text_marker_deferments` reads a block line by line, so the
entry names the line the marker sits on, and `marker_deferment_lines` is the
block's printer:

- `attribscan`: the marker on any line of the block that held an attribution
  line (a marker on a line that attributes nothing exempts nothing, so is not
  dated). On the hook and CI planes only blocks that hold an added line are read.
- `blockscan`: where a marker skipped a comparison, the marker in the changed
  section, in the changed subsection beneath it, or in the region's or template's
  bullet is dated, on its line in that file (the bullet's offset in its region is
  worked back to a file line).
- `pointerscan`: an item's marker is dated on the item's first line (an item is
  its lines joined, so a marker on a continuation line is reported there); a
  file-level marker is dated on line 1. The bar gate's reads are the same
  markers and are not dated twice.
- `reviewscan`: the marker that exempted a decision record's missing review
  line, and the deferral-scoped marker on a brief, each on its own line. A
  marker that exempted nothing is not dated.

## Tests

```sh
cd tools && python3 -m unittest      # stdlib only, no pytest — covers every tool here
```

The tools themselves run on Python 3.9 and later, but the **tests need 3.11 or
later**: the G3 git-plane tests (`BinaryGitTracking`) use `contextlib.chdir`,
`test_allowmarker` uses `Path.write_text(newline=)` (3.10), and `test_floor`
uses 3.10 type syntax. CI pins 3.12. Under macOS's system `python3` (3.9) those error,
which is the interpreter and not a bug in the tools.

## `coldsweep.py` — the cold reviewer's tree search, with rule 2's bar built in

**Not a floor check and deliberately not in the registry.** It gates no commit
and returns no verdict — it is a reviewer's instrument, and its value is being
the easiest way to search at the moment a reviewer wants to.

`REVIEW.md` rule 2 bars a cold reviewer from the author's records: the session
log, the session records, the harvested board, prior verdicts. Reviewers were
told to exclude those paths and tried to. **Four recorded times the exclusion
silently did not apply** — most often a pattern assuming a `./` prefix that
`grep -r <dir>` does not emit, so the exclusion matched nothing and the sweep
ran wide open. In the worst instance a reviewer held a prior verdict's findings
before writing its own. The rule was restated after each instance; three
instances in, the principal ruled for a guard instead (2026-08-17); a
fourth, a hand-written `grep` exclusion, followed on 2026-09-25.

**Why it does not shell out to `grep`.** The defect was never in the reviewer's
care — it was in matching a path by string prefix against output whose prefix is
a platform detail. This walks the tree with `pathlib` and filters on the
relative path **parts**, so `./docs/sessions`, `docs/sessions`, `docs/sessions/`
and `docs//sessions` all bar the same files, and `docs/sessions-archive/` is not
swept up by any of them. Both directions are pinned by tests.

Every run prints the exclusion set it used, in a form that pastes straight into
a verdict's provenance. A sweep prints that line on stderr, so stdout holds hits
and nothing else. `--include-barred` is the exception and prints a banner before
the hits: under rule 2 a wide sweep is not forbidden, an **undisclosed** one is.
It lifts the default bar only, so an `--also-exclude` beside it still holds.

**Where the records are (160/240).** The barred and board paths are read under
the records tree the repo's `.atelier-floor.json` declares (`"docs"`, default
`docs`), as the floor reads it; a config that cannot say where (unreadable, or
a path outside the repo) exits 2. If the default bar then covers no file, stderr
says so and the exit code is unchanged. A directory below the root that holds a
`.git` (a harness worktree under `.claude/worktrees/`, a submodule) is a
repository with its own records, so the bar is applied again at its top, from
its own config; the closing line and `--list-barred` count those files.
`--also-exclude` stays relative to `--root`.

```sh
python3 tools/coldsweep.py 'PATTERN'                     # barred set excluded
python3 tools/coldsweep.py -i 'pattern'                  # case-insensitive
python3 tools/coldsweep.py --also-exclude docs/roadmap/160-x 'PAT'
python3 tools/coldsweep.py --list-barred                 # what it would exclude
python3 tools/coldsweep.py --include-barred 'PAT'        # the exception, loudly
python3 tools/coldsweep.py --commit SHA                  # a landing commit, body-free
python3 tools/coldsweep.py --commit SHA --path tools/x.py   # scoped to a path
python3 tools/coldsweep.py --selftest
python3 <atelier>/tools/coldsweep.py --root . 'PATTERN'  # from a child repo's top
```

Exit codes follow `grep` so it drops into a pipeline: **0** matched, **1** no
match, **2** the search itself failed, which includes a file it could not read
(named on stderr). A broken sweep is not a clean one.

**`--commit SHA` reads a landing commit without its message body** (160/930).
It prints `<short sha> <subject>`, then `git diff --stat` and `git diff` against
the first parent, with rule 2's barred files left out and named. The subject is
the message's first **line** only: the message is read into memory to take it,
and the guarantee is "never printed", not "never requested". Plain `git show`
prints the body before the diff, which is the trap this removes.

- **The board store is left out by default.** With no `--path`, `docs/roadmap/`
  and `docs/ROADMAP.md` are left out of the diff too and named on the closing
  line, because a rule-4 landing commit usually edits the intent record's item
  and the queue pointer, which are the author's account. Naming a board file
  with `--path` shows it, and the closing line then says it was shown.
  `--include-barred` lifts the default, with the banner.
- **`--path` that matches nothing is named on stderr**, and a run with nothing
  in scope exits **1** (0 printed something, 2 could not read the commit).
- **`--root` must be the repository's top** inside a git repository; a root
  below it is refused (exit 2) because the bar is measured from the root. An
  absolute `--also-exclude` or `--path` is read relative to the root, and one
  outside the root exits 2 rather than being reported as applied.
- **A shallow clone's boundary commit exits 2** instead of printing the whole
  tree as its diff.
- The bar follows the path, not the content (a record renamed out of a barred
  directory prints as an add); `--path` accepts git pathspec magic.

An `--also-exclude` that matches no file prints a warning on stderr and changes
nothing else: a bar that bars nothing is how a brief once named a path that never
existed while the prose declared the bar (160/450, DK9).

## `reviewbar.py` — is a review owed? One recorded answer, before a brief

```sh
python3 tools/reviewbar.py check <item.md> [...]      # owed · not-owed · undecided; exit 0 only if all are owed
python3 tools/reviewbar.py record <item.md> --result owed --by <session> --subject "..." \\
    --commitment "..." --failure "..." --missed "..."  # also: borderline, ordered, not-owed
```

`REVIEW.md` § *Whether work earns a review at all* holds the bar; this writes and reads its one answer, a
`**Review bar:**` note on the board item. `record` refuses a second answer unless the subject changed or the
principal says so. A pass that ran after the note (RAN in capitals below it) uses it up. `ccfleet` runs `check`
before it starts a brief-writer, and an adopter's review queue should before it offers a brief. It cannot tell
whether an answer is a good one. Not a floor check. `460/110`.

## `checklist.py` — the one list a reviewer works through, assembled for this change

```sh
python3 tools/checklist.py --brief docs/reviews/<brief>.md --commit SHA   # repeat --commit for a series
python3 <atelier>/tools/checklist.py --root . --brief ...                 # from a child repo
```

Prints three parts as one list (`200/060`): the shared lines V1 on, read from
`docs/method/REVIEW.md` § *The standing checklist* each time; the lines the repo
under review adds; and the brief's `##` sections that say claims, assumptions,
acceptance test or re-run, verbatim. Not a floor check: it gates nothing. Exit 0
when the whole list printed, 2 with no list when any source could not be read.

A repo adds its own lines in `.atelier-floor.json` (`200/080`), the `local`
block's twin for a rule that needs judgement:

```json
{
  "checklist": {
    "users-repository": {
      "rule": "writes to `users` go through the repository",
      "why": "two bypasses skipped the audit trail",
      "paths": ["src/**/*.go"],
      "exempt": ["src/migrations/"]
    }
  }
}
```

- **Keys.** `rule` and `why` are required, one line each. `paths` defaults to
  every change and `exempt` to nothing. Globs are read as an ignore file's are
  (`allowmarker.ignored`, case-sensitive), except that `**/` also matches no
  directory, so the glob above covers `src/a.go`.
- **It only adds.** A name that is a V-number is a config error. A line whose
  *words* loosen a shared one cannot be caught by a script: the printed list
  tells the reviewer that it does not bind and is a finding.
- **It fails closed.** `floor.py` parses the block, so an unknown key, a missing
  `why` or a glob that could never match blocks at commit and in CI.
- **A line left out is named**, with its globs. With no `--commit`, none is.
- **No block, no change**: the list says "None declared".

**What it never reads** (`REVIEW.md` rule 2): the session log, a prior verdict,
a commit message, or a `.deferred.md` sibling, which `--brief` refuses. A brief
is read only down to its divider or verdict. Tests: `tools/test_checklist.py`.
