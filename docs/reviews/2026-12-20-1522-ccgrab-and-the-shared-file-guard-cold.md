# Cold pass — `ccgrab`, which reads a public recorded webinar, and the file guard it now shares (`210/140`) (`160/2200`)

**Status: QUEUED 2026-12-20 UTC — briefed, not run. Waiting on the principal's approval of the
review tier (Fable); no pass, no review-tier model and no cold read has been started.**
Briefed 2026-12-20 UTC by a headless brief-writer (this brief-writer, transcript id `1ce1efe5`,
Opus 5.5), started by a fleet health sweep.
**Board:** `docs/roadmap/160-doctrine-review-owed/2200-ccgrab-and-the-shared-file-guard.md`

**Pass type:** code cold pass, per `docs/method/REVIEW.md` rule 4, as the pointer asks: a new
instrument that opens addresses a stranger's page supplies and decides whether that page is
gated, and one shared module (`instruments/ccfiles.js`) that `ccmail` and `ccarchive` now load
for the refusal that keeps other people's words out of a git work tree.
**Tier:** Fable, the newest version, checked at selection by whoever takes the pass. A session
that cannot run on it stops (rule 4).
**Finding prefix:** `GB` (no use under `docs/reviews/` or `docs/roadmap/` when this brief was
written); confirm it is still free and say so in the verdict.
**Size of this pass:** medium to large. One commit carries the weight: about 1,000 lines of
`instruments/ccgrab`, 600 of `instruments/ccgrab.test.js`, 290 of `instruments/ccfiles.js`, a
256-line man page, an ADR 0006 addendum of about 60 lines, and the hunks of `instruments/ccmail`
(about 230 lines out) and `instruments/ccarchive` (about 30 lines out) that the shared module
replaced.

**Why it earns a review.** Two things rest on this once it is trusted, and both fail silent:

- **A gate read as open.** A session trusts `ccgrab`'s "not gated", "found", "none" and
  "unknown". On the one named platform a page whose owner asks visitors to register still
  carries every file address in its HTML, so the method walks round the wall unless the gate is
  judged first. If the gate test misses a kind of gate, the run looks like a success and the
  owner's restricted content is taken. The stub pages the tests use share the builder's idea of
  the layout, so a gate the builder did not imagine reds on nothing.
- **The shared guard letting private data into a repo.** `ccmail` (mail and attachments) and
  `ccarchive` (session transcripts) now rest on one copy of the git work-tree refusal and the
  path resolution beneath it. Two copies became one; if the merged copy behaves differently from
  either original in a case no test takes, the refusal quietly stops holding for that tool.

Behind both sits a stranger's server: every address the page names is untrusted, and the tool
dials it.

## Spawn provenance

- **Author of the work under review:** queue run `4817868d` (Opus 5.5 orchestrating an Opus 5.5
  worker). The delta commit carries an Opus 5.5 `Co-Authored-By` trailer (read with `git log -1
  --format='%(trailers:key=Co-Authored-By,valueonly)' f019f76d`, which prints the trailer and no
  other part of the body).
- **Who wrote this brief:** this brief-writer (transcript id `1ce1efe5`, Opus 5.5), a headless
  session a fleet health sweep started in this repo's worktree. It wrote no part of the delta.
  **Off-tier for review, disclosed: the brief-writer forms no finding and writes no severity**,
  ran no review, used no Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** this brief-writer (`1ce1efe5`); queue run
  `4817868d`, its worker and everything it started or instructed; the session that started this
  brief-writer (below).
- Started by: 5ec7b52c
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its launch
  prompt (the item number, the method, landing steps, where the held sibling goes, and the
  pointer's first line, quoted as the words that make the review owed). It carried no framing of
  the delta beyond that. No author session contacted it.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (path placeholders in this public repo).
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch prompt; `CLAUDE.md`; the review skill's `brief.md`; `REVIEW.md` § *Whether work earns a
  review at all* and rule 4; **the pointer `160/2200` whole; the intent item `210/140` whole,
  including the builder's 2026-12-14 notes (what the build found, what was measured live and
  how, what is left, and the bar answers); the message body of `f019f76d`**; the whole of
  `instruments/ccgrab`, `instruments/ccfiles.js` and the list of tests in
  `instruments/ccgrab.test.js`; the `f019f76d` hunks of `ccarchive`, `ccmail`, `ccmail.test.js`,
  `tools/test_one_module.py` and the ADR 0006 addendum; `ccmail`'s guard as it stood before the
  delta; the `ccarchive` lines that call the shared module at HEAD; `cclive` output and three
  session-log lines naming `4817868d` (to confirm the author's id); and, for house form, the
  `160/2190` fleet brief. Its harness also loaded user-level instruction files holding private
  context this brief does not carry. Everything evaluative it formed is in the held sibling.

## The acceptance test

Judge the work against what it was asked to do, not against the builder's account.

- **The ask (`210/140`, as it stood before the build; quoted because the item is barred
  below).** The membership test: *"a recording is opaque to a session, and this makes it
  legible … the transcript, chapters, slides and sampled frames are the **primary output**; the
  video file is a by-product for the human. Built the other way round — video first, text
  incidental — it is estate/infra by ADR 0006's own boundary and should be moved out."* The
  reach: *"a small set of named handlers plus a generic manifest grep that reports what it found
  *and what it could not identify*, never a confident guess … "unknown" must be reachable
  output."* The posture: *"Public, ungated content only: no credential use, no login replay, no
  DRM circumvention, no bypassing a registration wall … Output paths stay outside any git work
  tree, the same guard `ccarchive` and `ccmail` carry."* Dependencies: the legibility core is
  zero-dependency; `ffmpeg` and `yt-dlp` are *"optional edges that degrade loudly, not
  preconditions."*
- **The principal's answer that set the build going** (an answer to an option put to him, not a
  ruling): *"Build it, one site first (Recommended)"*; the option text read *"A future run
  builds the no-dependency core: find the page's video listing, then fetch the transcript and
  slides. It reports anything it can't identify rather than guessing. Starts with one proven
  site."*
- **The house frame:** `docs/method/00-APEX.md` (no claim stronger than its evidence; honest
  about done versus stubbed); `docs/method/EVIDENCE.md`'s honest-instrument doctrine; ADR 0006
  (`docs/decisions/0006-instruments-in-atelier.md`) and its earlier addenda, for the layer's
  purpose test and the threat-list practice the 2026-11-09 addendum asks of an instrument that
  opens bytes a stranger supplies.

## What the work is

The pointer names its delta as the paths `instruments/ccgrab`, `instruments/ccfiles.js`,
`instruments/ccgrab.test.js`, and "the lines of `instruments/ccarchive` that moved into
`ccfiles.js`", over "the commit that builds `210/140`, up to and including the commit that lands
this pointer". Resolved by the brief-writer:

- **`f019f76d`** — `instruments: add ccgrab, which makes a public recorded webinar readable`.
  Every delta path. The same commit also changes `instruments/ccmail` (its own copy of the
  guard, the private write, the safe printing and the Office reader replaced by the shared
  module), `instruments/ccmail.test.js` (its zip writer moved to
  `instruments/fixtures/makezip.js`), `instruments/man/ccgrab.1`, `instruments/README.md`,
  `instruments/install.test.js`, `tools/test_one_module.py` (two entries homing the guard and
  the Office reader in `ccfiles.js`), `docs/decisions/0006-instruments-in-atelier.md` (the
  2026-12-14 addendum, with its threat table), `docs/method/TOOLBOX.md`, `CHANGELOG.md` and the
  intent item. **The `ccmail` hunk is in scope** although the pointer's path list names only
  `ccarchive`: it is the other half of "the file guard it now shares", and the pointer's own
  worst failure names it. The man page, the README section and the ADR addendum state the
  claims the code serves and are in scope too.
- **`7b1aedc7`** — the commit that lands the pointer; board and two doctrine files for other
  items. Nothing in it is this delta.
- **Later commits on the subject, at HEAD `61521073`:** none on `instruments/ccgrab`,
  `instruments/ccgrab.test.js`, `instruments/ccfiles.js`, `instruments/man/ccgrab.1` or
  `instruments/ccmail`. `3ceef0da` adds an unrelated entry to `tools/test_one_module.py`.
  `ccarchive` has moved since (`85eec443`, `95f56c86`, `deaa348a`: encryption at rest and its
  rollback record); the brief-writer found no change to its `insideGitWorkTree` wrapper or its
  `realpathNearest` import, but `ccarchive` now calls `realpathNearest` at more sites than it
  did at `f019f76d` (an archive's identity, an encryption key's path). Judge the shared module
  as every caller uses it at your HEAD; the encryption work itself is not this pass's subject.
  Re-run `git log --oneline 7b1aedc7..HEAD -- instruments/ccgrab instruments/ccgrab.test.js
  instruments/ccfiles.js instruments/man/ccgrab.1 instruments/ccmail instruments/ccarchive
  tools/test_one_module.py` and say in your scope line what you met.

First confirm your tree holds the delta, then read it body-free:

```
for c in f019f76d 7b1aedc7; do git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
python3 tools/coldsweep.py --root . --commit f019f76d --path instruments/ccgrab \
  --path instruments/ccgrab.test.js --path instruments/ccfiles.js \
  --path instruments/man/ccgrab.1 --path instruments/ccmail --path instruments/ccmail.test.js \
  --path instruments/ccarchive --path instruments/fixtures/makezip.js \
  --path instruments/README.md --path instruments/install.test.js \
  --path tools/test_one_module.py --path docs/decisions/0006-instruments-in-atelier.md \
  --path docs/method/TOOLBOX.md
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). Always pass `--path`: `f019f76d` also edits the intent item and the changelog.

## The claims the delta makes

Extracted from the delta's own text (code comments, `--help`, the man page, the README section,
the ADR addendum, the test names), not evaluated here. They are the author's claims to test,
not settled scope. Name your own load-bearing assumptions first (lens 1).

1. The video is a by-product: it is fetched only with `--video`, and a test pins that no run
   asks for it otherwise.
2. The gate is judged before anything is looked for. A gated page, or one whose gate cannot be
   told, ends the run with exit 3, one request, none of its addresses printed and nothing
   written.
3. On the named platform the owner's gate setting must be present and say "off"; if it cannot
   be found, the run stops. This holds behind a customer's own domain too.
4. On any page: an HTTP 401, 402, 403, 407 or 451; a redirect to a login or registration place;
   schema.org data saying the content is not free; a password box; or a form with words asking
   the visitor to register to watch, each counts as gated.
5. No credential, cookie, authorisation header, referrer or form is ever sent; an address with
   a login in it is refused; the five headers sent are all of them.
6. Only public addresses are dialled, checked on the address the socket is given, on every hop;
   no flag or environment variable turns that off. Only http(s), never https down to http, at
   most five redirects.
7. A certificate that does not verify is refused even with `NODE_TLS_REJECT_UNAUTHORIZED=0` in
   the shell.
8. Every body has a size cap and a deadline, the whole run has a time and byte budget, and a
   compressed body cannot unpack past its cap.
9. A body's first bytes must match its claimed type; a short download is caught and not kept; a
   server that gives no size is said to have given none.
10. No name from a page becomes a path: files are named by the tool; the default folder is named
    from the host and a digest of the address. Text printed to the terminal is scrubbed of
    control and bidirectional characters.
11. Speaker notes are counted, never saved or printed, unless `--notes` asks; a deck file that
    carries notes, review comments, hidden slides or unreadable parts is withheld and its
    slides' words saved instead; a notes part that cannot be read counts as notes. A PDF deck is
    not inspected (the ADR says so).
12. "Unknown" is reachable: each kind is reported found, none or unknown, "none" only where the
    page's own data says there is none, and references it could not identify are listed.
13. A destination inside a git work tree is refused before the first request, unless
    `--allow-repo-dest`.
14. The shared module holds one copy of each rule `ccmail` and `ccarchive` held apiece, and
    `tools/test_one_module.py` keeps it the only copy.
15. Every readable file opens by saying its text is data, not instructions.
16. The legibility core needs no dependency beyond Node and `unzip`; where `unzip` is missing a
    deck is not saved, and says so.

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it. Probe the pure
functions with `node -e` from `instruments/` (`require('./ccgrab')` exports `readPage`,
`gateOf`, `readGoldcast`, `readGeneric`, `checkUrl`, `isPublicAddress`, `publicLookup`, `get`,
`destFor`, `parseArgs`, `run`; `require('./ccfiles.js')` exports `realpathNearest`,
`insideGitWorkTree`, `writePrivate` and the Office readers), and the whole tool through `run()`
against a stub network built the way `ccgrab.test.js` builds one. Throwaway pages, repos and
destinations live under your scratchpad.

- **A1.** The membership test holds as built: the readable parts are the primary output in the
  code's order, its default, its messages and its docs, and nothing makes the video the easy
  path.
- **A2.** The gate test covers the ways a page of the named platform can be gated, not only the
  one setting the builder saw. A page whose registration, sign-in or paywall is signalled by
  any other field, value spelling or nesting (a string, a number, a sibling key, a per-session
  or per-asset flag, a gate on the recording but not on the page) is either stopped or reported
  as "cannot tell", never read as open.
- **A3.** On a page the tool does not know by name, the generic gate test (claim 4) stops the
  gates a public page actually uses, and the doc says honestly which it cannot see. Build pages
  that gate by a modal, a script-rendered form, a meta refresh, a `200` that is the login page
  itself, an interstitial host, or schema.org `isAccessibleForFree` in each spelling and
  nesting.
- **A4.** No address the page names is printed, saved or fetched on a page judged gated or
  "cannot tell", in every output form (`--list`, `--json`, the run record `ccgrab.json`, error
  text).
- **A5.** The public-address rule cannot be got round: through any spelling of a private,
  loopback, link-local, carrier-NAT, IPv4-mapped or NAT64 address; a DNS answer that differs
  between the check and the dial; a redirect hop; a proxy taken from the environment
  (`HTTP_PROXY`, `HTTPS_PROXY`, `NODE_USE_ENV_PROXY` and whatever this Node version honours);
  or any other environment variable Node reads.
- **A6.** The caps bound what a hostile server can make the process hold or write, together
  and apart: compressed bodies, a body with no size, a trickle, many small files, a deck with
  many parts, a slide list naming many pictures, and the video with `--video`.
- **A7.** The notes rule holds end to end: no speaker note, review comment or hidden slide
  reaches disk, stdout, `--json` or `ccgrab.json` without `--notes`, whatever the deck's shape
  (odd part names, a notes part that will not open, a slide-list `speaker_notes` field, a PDF
  deck, an old `.ppt`, a Word transcript).
- **A8.** The merged `realpathNearest` and `insideGitWorkTree` refuse every destination each
  original refused, for every caller, and allow every one each allowed: symlinks on the way in
  (in the existing part and the not-yet-existing part), an ancestor that cannot be read, a link
  loop, a `.git` file (a worktree or submodule) as well as a `.git` directory, and a dest that
  does not exist yet. Read `ccarchive`'s copy and `ccmail`'s as they stood at `f019f76d^`
  (`git show f019f76d^:instruments/ccarchive`, and the same for `ccmail`), compare them with the
  merged one line by line, and show which behaviour each caller now has.
- **A9.** `ccmail` and `ccarchive` behave as they did before the merge everywhere else the
  shared module reaches them: the private write (never follows a planted link, never
  overwrites, reuses an identical file), the safe printing, the Office reader. The change in
  `insideGitWorkTree`'s return value (a root or null, where `ccarchive`'s copy returned a
  boolean) is handled at every call site.
- **A10.** `tools/test_one_module.py` would red on a fourth copy of the guard or the Office
  reader written in a form a session would plausibly write, not only the form its pattern
  matches.
- **A11.** The tests reach what runs: each claim above is red-lit by a test that fails without
  it, and the stub pages do not merely mirror the parser they test (lens 2).
- **A12.** The "unknown" and "none" reports are honest: no page makes the tool say "none" where
  the page's data does not say so, or "found" for a file that is not what it is called.

## Scope

The widest the work admits: the ask and the house frame, the design (one named platform plus a
generic read; the gate judged first; withholding a deck to keep its notes out; one shared module
for three tools), the code, the tests, the man page, the README section, the ADR addendum's
threat table, and the tool's real behaviour on this machine. The lenses organise it; they do not
bound it. Anything not named a non-goal is in scope, and a non-goal that fences off the risk is
a finding.

**Non-goals:** still frames, a `yt-dlp` fallback, stream assembly, a second named platform and
cache clean-up, which are stated as not built (judge only whether that is said honestly and
whether each degrades loudly as the ask requires); `ccarchive`'s encryption work after the
delta, beyond how it calls the shared module; the rest of `ccmail` and `ccarchive` outside what
the shared module replaced; `instruments/install` not yet run.

## The four lenses

1. **Approach & assumptions.** Is reading the raw page the right method, given that it defeats
   a gate by accident? Is judging the gate from the page (a setting, a status, some words) a
   control that can hold, or does "not gated" need evidence of being open rather than absence
   of a sign of being closed? Is a generic read that dials addresses from any page the right
   reach for "one site first", or should the generic path stop at `--list`? Is one shared
   module the right shape for three tools whose guards carried different review histories?
2. **Correctness & quality.** Work claims 1–16 against the code and the tests. Build your own
   corpus of gated and open pages (A2, A3), of addresses and DNS answers (A5), of hostile bodies
   (A6), of decks (A7) and of destinations (A8), and drive each through `run()` and through the
   installed-path form (`node instruments/ccgrab …`). Check every exit status against `--help`
   and the man page.
3. **Completeness / harvest.** What the ask named against what landed (*"report what it could
   not identify"*, *"degrade loudly"*, *"Output paths stay outside any git work tree"*); whether
   other instruments still hold a copy of anything `ccfiles.js` now owns (V4). Start from this
   sweep and widen it:

   ```
   python3 tools/coldsweep.py --root . --also-exclude docs/roadmap/160-doctrine-review-owed \
     --also-exclude docs/roadmap/210-instruments-open-features/140-ccgrab-web-media-capture-instrument.md \
     --also-exclude CHANGELOG.md \
     "existsSync\(path\.join\([a-z]+, '\.git'\)\)|realpath(Nearest|Loose)|word/document\.xml|'wx'"
   ```
4. **Security & privacy**, mandatory. Design altitude: a stranger's server choosing what this
   process dials, reads and writes; a page owner's wall; what the audience never saw (OWASP Top
   10 A04:2021 *Insecure Design* and A10:2021 *Server-Side Request Forgery*; ASVS V5
   validation, V12 files and V13 API, read off the catalogues, not recalled). Code altitude:
   the SSRF rule (A5), path handling (`--dest`, `CCGRAB_DEST`, `XDG_CACHE_HOME`, symlinks in the
   destination, the folder mode when it already exists), the temporary deck folder, regular
   expression cost on a hostile page, terminal injection through every printed field, and what a
   transcript's text can do to the session that reads it (the ADR says it is not prevented:
   judge whether that is said where a session will see it). Run `/security-review` over the
   delta's JavaScript if the harness has it and it can reach the files, as the floor under the
   lens and never its discharge; a pass over the markdown hunks is empty by its own exclusions.
   Privacy of the text: the tests and docs name no real person, company, page or host beyond
   the platform's public domain and `docs/PERSONAL-DATA.md`'s closed list.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The delta's recorded proofs are its tests and a small live measurement
against public pages of the named platform. The brief-writer ran each line below once, on
2026-12-20 UTC, at HEAD `61521073` (the checklist line after this brief was written), from the
worktree root, with Node v24.18.0, Python 3.14.6 and a machine load near 17 on 12 cores; its
results are in the held sibling. Read exit codes explicitly.

```
for c in f019f76d 7b1aedc7; do git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
nice -n 10 node --test instruments/ccgrab.test.js; echo "exit=$?"
nice -n 10 node --test --test-concurrency=1 instruments/ccmail.test.js instruments/ccarchive.test.js; echo "exit=$?"
(cd tools && nice -n 10 python3 -m unittest test_one_module); echo "exit=$?"
nice -n 10 python3 tools/checklist.py --root . \
  --brief docs/reviews/2026-12-20-1522-ccgrab-and-the-shared-file-guard-cold.md \
  --commit f019f76d; echo "exit=$?"
```

The last line is the reviewer's checklist: work through what it prints.

Owed by the reviewer, not run by the brief-writer: every other test that loads
`instruments/ccfiles.js` (`grep -l ccfiles instruments/*.test.js`), and the CI line
`node --test instruments/*.test.js`, so a caller the brief-writer did not name is covered.

**Live reads, read-only and optional.** The builder's live measurement (four requests to two
public pages of the named platform) names no page in the repo and its gated page was judged from
a saved copy that is not in the repo, so it cannot be re-run as recorded; say so rather than
treat it as proven. A reviewer may find public pages of the platform for itself and run
`ccgrab --list <page>` (one request, writes nothing), and a full fetch only of a page it has
confirmed public and ungated, to a `--dest` under its scratchpad, deleted when it finishes.
Keep to a handful of requests. Never pass `--notes`, never fetch from a page `ccgrab` or the
reviewer judges gated, and never work round a gate to test the gate. Name no page, company or
presenter in the verdict: this repo is public.

**Not run, and not to be run:** any write to a live system; any login, cookie or credential; any
change to this repo's or another repo's `.git`, hooks or CI to test the guard (build throwaway
repos instead).

## House rules for this run

- **Live systems:** only the optional public reads above. Everything else is local files and
  git, read-only outside your worktree and scratchpad.
- **Never print a secret** or any personal data. Probes (pages, repos, destinations, decks)
  live under your scratchpad, deleted when you finish.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file.
  Other sessions may be live on this machine: touch nothing outside your worktree and
  scratchpad.
- One heavy process at a time, foreground, niced.
- This pass is pending while you run it: anything you write to the session log, the pointer or
  a commit subject before phase 2 names the sibling by file only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo
  is PUBLIC: quote no secret, email address, private repo name or path, and name no child.
- The pass applies nothing. Who applies each finding follows `REVIEW.md` rules 3 and 4 after
  the verdict; say in the verdict which findings, if any, touch something you judge doctrine by
  function (the shared guard is a refusal two other tools rest on).
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order; the log is
on rule 2's barred list.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's phase-1 findings are committed -->

Rule 2 bars until phase 2: `docs/sessions/`, `docs/roadmap/990-done-before-the-split/`, every
prior verdict in `docs/reviews/` (including the verdicts of `ccmail`'s and `ccarchive`'s earlier
passes, whose finding ids the shared module's comments cite), the delta commit's message body,
every item under `docs/roadmap/160-doctrine-review-owed/` beyond its title (this pass's pointer
included), `CHANGELOG.md`'s entry for this delta, and this item whole, since it carries the
builder's account (what the build found, what was measured live, what is left, and the bar
answers):

- `docs/roadmap/210-instruments-open-features/140-ccgrab-web-media-capture-instrument.md`

The parts of the ask this brief needs are quoted above. The held sibling,
`atelier--2026-12-20-1522-ccgrab-and-the-shared-file-guard-cold.deferred.md`, is kept outside
the tree and released to you once your findings are committed. The delta's own text, including
the code, comments, tests, man page, README section and the ADR addendum, is the delta, and
reading it is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/210-instruments-open-features/140-ccgrab-web-media-capture-instrument.md \
  --also-exclude CHANGELOG.md \
  "ccgrab|ccfiles|insideGitWorkTree|realpathNearest|writePrivate"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the delta is in your tree (`merge-base`, above), pin your HEAD, run the re-run lines.
2. Phase 1: name your load-bearing assumptions, work the four lenses and V1–V7, run the owed
   re-runs, and write your findings, numbered `GB1`…, each with its evidence and a counselled
   fix, below a divider in this file. Commit them. That commit is the point after which
   deferred material may be read.
3. Phase 2: open the barred item, then the released sibling. Reconcile: say for each seeded
   question whether your findings already answer it, and add any finding the reconcile surfaces
   as formed at reconcile. Fold the sibling below the verdict, verbatim.
4. Close with **Sound**, **Sound with findings** or **Not ready to use** (`REVIEW.md`
   § *The lifecycle* step 3). Record your method beside the findings: what you examined, in
   what order, for which check, each with its exact command or file and line and its result,
   and what you left out and why. Findings on ordinary code may be applied by the author after
   the verdict; any you judge doctrine by function are the principal's to decide, after the
   plain-language account the apex requires.
