# Enforcement census — the instruments' page, the ccfleet manual, and a re-sweep

Board item `020/220`, slice 9 of the census, with the re-grades later slices
named and a re-sweep of slices 1 to 3. Run 2026-12-27 (UTC) by a worker of queue
run 7916. This is a measurement record, not doctrine: it changes no rule, and it
builds no guard. It uses slice 1's method, states and row format
(`docs/method/census/2026-11-16-1142-record-review-concurrency.md`) and the fold
conventions of slices 2 to 8. Slice 8
(`docs/method/census/2026-11-23-1836-validators-personal-data-roadmap-summary.md`)
is the one this continues.

## What this asks

For each rule: if it is broken, what sees it? The states are slice 1's.

- **enforced**: a mechanical check reads the breach. The row names the check,
  the plane it runs on and whether it **blocks** or **warns**. *partial* means
  the check covers some of the rule.
- **directive-only**: nothing mechanical sees a breach. Where a tool a session
  runs by choice would report it, the row says *instrument* and the state stays.
- **unenforceable, accepted**: the fact that would condemn the act is outside
  any check's reach, or the house has recorded a decision not to build the
  check.

A directive-only rule also gets the place its breach could be seen: **diff**,
**record** or **invisible**.

Slice 9 grades tools' promises about themselves, as slice 8 did, so its bar is
slice 8's lower one: *enforced* means a test pins what the page says the tool
does. "(blocks, CI test)" is a refusal in the tool that a test pins; "(CI test,
blocks the run)" is behaviour a test pins.

## Method, and what it did not do

1. Read in full: `instruments/README.md` (983 lines) and
   `instruments/man/ccfleet.1` (3,061 lines). The tree is `main` at `9cec4e3f`
   plus this run's own work, which had not landed; that work touches neither
   file nor any instrument.
2. A rule is a sentence that tells a reader or a tool to do or not do something.
   A contract counts: a refusal, a promise about what is never done, a
   guarantee about what is printed. Not counted: usage lines, option lists,
   config shapes, worked figures, the reasons, and each named limit, which
   stands in the row it narrows.
3. The guard column names tests. Every cited test was found by script, inside
   the class named, and its body was read against the whole rule and not its
   title. Where a clause of the rule is pinned by nothing, the row is *partial*.
4. **No suite was run for this slice**: the run's bounds barred heavy work. The
   evidence that the cited tests pass is CI: the floor run of 2026-12-27 15:31
   UTC on `main` at `67adedb3` passed both instrument suites, and the
   instruments there are the ones graded here.
5. The re-grades and the re-sweep have their own method, given with them.
6. Did not read `docs/sessions/`.

### Folds

A rule these two files restate from a censused row is not counted again.

- **`instruments/README.md`**: what belongs in the folder (`DEC7`); no
  dependency, or a pinned one (`DEC8`, `DEC9`); the installer's symlinks and
  what it never overwrites (`DEC10`); no destination inside a git work tree
  (`DEC11`); `ccmail`'s four credential controls, its reach per route, its
  private cache and its message ids (`DEC12`, `DEC13`, `DEC17`, `DEC18`);
  `ccpdf`'s refusal to shadow poppler and its pixel budget (`DEC15`);
  `ccapple`'s read-only, filter and locked-note rules (`DEC16`); the help and
  man page pair (`RST31` to `RST34`); an out-of-band copy of the signing key
  (`SCT2`); a cold reviewer never runs `ccopen` (`REV11`); the menu skill's
  behaviour (`PLG3`); the flag table, which is `INS7`'s reference.
- **`instruments/man/ccfleet.1`**: a session's folder is its billing key, and
  repo work is never an `Agent` subagent (`FSW9`); unique labels (`FSW13`);
  unfilled placeholders (`FSW16`); one driver per `kit_dir` (`FSW17`); what a
  re-run skips (`FSW18`); no forced removal (`FSW19`); the private-name guard on
  a prompt (`FSW26`); the config as the whole grant and the example that
  bypasses nothing (`FSW28`); the reset (`RDR2`); `ranked` as a gate (`RDR7`);
  what a seal refuses, how long it lasts and who may spill (`RDR11`, `RDR12`);
  the live ceiling, the gate's readings, the stop file and three bad ends
  (`RDR16`); the launched list and the empty queue (`RDR17`); a clean end
  (`RDR18`); the wait ceiling and the empty standard input (`RDR19`); the
  transcript fallback (`RDR20`); folds and `UNLANDED` (`RDR23`); resumes
  (`RDR25`); the review log (`RDR28`); the final output's shape (`RDR35`);
  niced, single-process tests (`CON77`).

## instruments/README.md

New rules only, in the page's order. `INS` ids are this file's.

| Id | Rule (section) | State | Guard, or where a breach shows |
| --- | --- | --- | --- |
| INS1 | The page names every instrument and shared module in the folder (*the opening map comment*) | enforced (warns, hook + CI) | `tools/indexscan.py` reads the page's `indexscan:maps dir=. match=*` line, which leaves out tests, design notes, fixtures and the `man` folder. Run at this commit: clean |
| INS2 | Each shared module holds the one copy of its job, and a tool that needs the job loads or calls it: `ccstore.js`, `ccstore.py`, `claudecall.py`, `ccfiles.js`, `ccage.js` (*the opening*) | enforced, partial (CI test, blocks the run) | `tools/test_one_module.py`, `test_every_need_is_met_in_its_home_or_a_named_exception` and `test_a_planted_copy_is_named_for_each_need`: a second file with a listed shape reds. A copy written in another shape, and a need nobody listed, are unseen (its own docstring) |
| INS3 | The Python and Node halves of the log reader answer alike on the same fixtures (*the opening*) | enforced (CI test, blocks the run) | `ccstore.test.js`, "the same fixtures the Python reader is held to give the same answers here"; `test_ccstore.py`, `FindingLogs`, `LastRecord`, `Records` |
| INS4 | The CLIs read the session logs and never change them (*the opening*) | enforced, partial (CI test, blocks the run) | `cclive.test.js`, "it writes nothing: the repo and the transcript store are unchanged by a run". `ccrepo` and `cctranscript` have no such test. Read for this row: `cctranscript` has no write call and `ccrepo` writes only its own rollup file |
| INS5 | `cctranscript` prints private conversation: a shared record reports counts and shapes, never an excerpt, a session id or a path (*the instrument table*) | directive-only | diff: a pasted turn or path in a record. The tool prints a notice, and a test pins the notice in four places (`cctranscript.test.js`, CS3); nothing reads the record |
| INS6 | *What each one needs* has a row for every instrument, and the *core* tier is the set the adoption page installs | enforced (CI test, blocks the run) | `tools/test_adopt.py`, `ThePage.test_the_needs_table_has_a_row_for_every_instrument` compares the rows with the executables in the folder |
| INS7 | A flag shared by two tools has the same word and the same meaning; a flag is added only to a tool that performs the operation it names (*Flag vocabulary*, the standing rule) | directive-only | diff: a flag added to a tool's `--help`. Broken on the live tree: `--since` and `--fresh` in `ccfleet` (defect 1). No test compares the help texts or the table |
| INS8 | The installer takes names; `--remove` takes out only links into this clone; an unknown name or option changes nothing (*Install*; the never-clobber half folds at `DEC10`) | enforced (blocks, CI test) | `install.test.js`: "install with names links only those, each with its page", "install refuses a name or an option it does not know, and changes nothing", "install --remove takes out every link into this folder and nothing else", "install --remove with names takes only those, a retired one included" |
| INS9 | The installer rebuilds an installed `ccpdf` renderer only when its source is newer and only when the file is that renderer; it never makes a first install (*Install*) | enforced (blocks, CI test) | `install.test.js`: "install rebuilds an installed PDFKit renderer when its source is newer", "install never makes a first install, and says how", "install does not rebuild a link or a pdftoppm that is not the PDFKit renderer" |
| INS10 | `ccpdf` ignores a flag it does not implement and never reads a flag's value as the input file; its check asserts the output's file name, not that some output appeared (*ccpdf*) | enforced, partial (tool's own guard, blocks the install) | `instruments/ccpdf/selftest` cases 1 to 3, run by `ccpdf/setup` before the binary is moved into place. A Mac only: no CI job builds it, so a break shows at the next setup and not at the commit |
| INS11 | `ccrepo` prices a message at the rate in force when it was sent; a date inside no interval is unpriced, $0 and flagged, never snapped to the nearest (*grouping, filters & the cost engine*) | enforced (CI test, blocks the run) | `ccrepo.test.js`: "a time-bounded price resolves at the message timestamp, both sides of the date", "a date inside no interval is unpriced, never snapped to the nearest one", "priceEntry separates "no such model" from "no price on that date"" |
| INS12 | Every run checks its total against `ccusage` and prints the drift; a large one says the price table is stale (*Reconciliation*) | enforced, partial (CI test, blocks the run) | `ccrepo.test.js`: "reconcile compares per-session + per-model cost; null when ccusage absent", "a repo filter labels both cross-checks as whole scope, filters not applied". The drift prints as a figure, with the models more than 1% off beside it (`ccrepo`, the *Largest per-model* line, asserted by nothing); the word "stale" is the reader's to supply |
| INS13 | Context is never summed: a session gives its peak, a group the median and the maximum (*Context med/max*) | enforced (CI test, blocks the run) | `ccrepo.test.js`: "groupTree tracks context as peaks-of-peaks, never a sum", "a session split across groups keeps a real peak in each slice" |
| INS14 | A malformed `--context` range is an error, never a run that matches everything (*--context*) | enforced (blocks, CI test) | `ccrepo.test.js`: "contract: a malformed --context exits 2 with a clear error, not a silent match-everything run" |
| INS15 | `--top` shortens the listed rows only: a group's subtotal and the grand total still cover everything (*--sort*) | enforced, partial (CI test, blocks the run) | `ccrepo.test.js`: "treeRows/leafRows apply --top per level, recursively; a dropped parent's children are never walked" pins the rows. No test asserts a subtotal or the total under `--top` |
| INS16 | The machine forms carry everything computed: the whole context distribution, the whole session id, and the grand total in `meta` and not as a row (*The machine-readable forms*) | enforced, partial (CI test, blocks the run) | `ccrepo.test.js`: "contract: --json/--csv carry the whole context distribution, not just med/max", "contract: -g session groups on the full UUID and machine output keeps it whole". Both read `--json` only: no test reads a `--csv` run, though the first is named for it |
| INS17 | The billing file is machine-local and never in a repo (*billing model*) | directive-only | diff: a tracked `ccrepo-billing.json`. `publishscan`'s list names no such file |
| INS18 | With no billing file nothing changes; a malformed one is ignored with a warning and is never fatal (*billing model*) | enforced, partial (CI test, blocks the run) | `ccrepo.test.js`: "loadBilling: absent ⇒ null; valid normalises; malformed ⇒ null + warning", "loadBilling: spend block normalises mode + periods, drops junk with a warning". A file that is not JSON at all takes a branch of its own that no test reaches |
| INS19 | *Actual* is worked out month by month, an assumed month is marked and named, and a month the dates cut counts pro rata (*billing model*) | enforced (CI test, blocks the run) | `ccrepo.test.js`: "CLI: Actual is the sum of the months, the plan change is dated, assumed months are marked", "CLI: the table marks figures resting on assumed months and says so under the table", "CLI: a month cut by --since is counted pro rata and the table says which" |
| INS20 | Nothing is moved off the plan to API credit unless the config names it (*billing model*) | enforced (CI test, blocks the run) | `ccrepo.test.js`: "applyApiCredit: sessions, periods and recorded credentials leave the plan, priced per token", whose last case names nothing and asserts nothing moved |
| INS21 | A range the billing file cannot answer for prints a stated gap or "unavailable" with the reason, never a guessed figure (*Actual spend vs the estimate*) | enforced (CI test, blocks the run) | `ccrepo.test.js`: "reconcileSpend usage mode: a month with no figure is a stated gap, not smeared", "reconcileSpend: unavailable (never fabricates) when the range has no usage" |
| INS22 | The rollup file is a speed layer only: a cached run equals a full recompute, and a changed file, price table or covers list is re-read (*the durable substrate*) | enforced (CI test, blocks the run) | `ccrepo.test.js`: "FLOOR: rollup == full recompute — identical rows/total with the cache on vs off", "invalidation: a stale file is re-read when its fingerprint changes", "recipe-signature mismatch (e.g. a price table move) rebuilds the whole ledger" |
| INS23 | Reading the archive never drags offloaded files back: an evicted mirror is skipped and counted, `--materialise` opts in, and what `ccarchive` set aside is never priced (*the durable substrate*) | enforced (CI test, blocks the run) | `ccrepo.test.js`: "contract: an evicted mirror is skipped + counted, its spend not priced", "contract: --from-archive never prices what ccarchive set aside or kept under _untrusted/, _anomalies/ or _versions/"; `cctranscript.test.js`: "search: an evicted archive mirror is skipped and counted; --materialise reads it", "contract: --list never reads an evicted mirror; --repo still finds it" |
| INS24 | `cctranscript`'s summary line has one field set on every run; only the context size may be absent (*the header line*) | enforced (CI test, blocks the run) | `cctranscript.test.js`: "agents: the two chips hold their place in every case (stable field set)", "header: the mid-turn and harness chips print at zero, so the field set never varies (160/880 HC11)", "the summary line reports the context peak; a log without usage omits it" |
| INS25 | A zero prints only where the log proves it; a figure the log never recorded reads "unknown" and is `null` in `--json` (*Where the two rules meet*) | enforced (CI test, blocks the run) | `cctranscript.test.js`: "agents: no subagents/ store but spawns recorded → finished is unknown, not zero", "agents: no spawns at all → finished is a known zero, the log proves it" |
| INS26 | `ccclose` prints every check on every run in one order, and a check whose input is absent says "not applicable", never pass (*ccclose*) | enforced (CI test, blocks the run) | `ccclose.test.js`: "the field set is stable: every check prints on every run, in one order", "outside a git repo every repo check is not applicable and nothing crashes", "with no transcript the window is unknown, and attribution checks say so rather than pass" |
| INS27 | `ccclose` exits 0 only when no check fails, in this repo or another the session touched (*ccclose*) | enforced (CI test, blocks the run) | `ccclose.test.js`: "a tidy close passes every check that applies and exits 0", "an untidy close fails on worktrees, branches, pushes, record and claims, and exits 1", "210/480 other repos: a repo the session worked in elsewhere gets the repo checks, and a failure there fails the close" |
| INS28 | `ccclose` is read-only: no fetch, no commit, no clean-up (*ccclose*) | enforced, partial (CI test, blocks the run) | `ccclose.test.js`, "CL18: the read takes no index lock, so a stale index is left as it was". Commit and clean-up are pinned by nothing. "No fetch" is wrong as written: the pin check fetches in the atelier checkout (defect 2) |
| INS29 | `ccclose`'s launched-work check fails closed: a live process, an unended background command, a detached launch or harness-started work blocks the close (*ccclose*) | enforced, partial (CI test, blocks the run) | `ccclose.test.js`, the "check 15" tests, among them "check 15 leg 1: an unreadable process table is unknown, never a pass" and "check 15 leg 3: a command that lets go of work blocks, named by its command, unless shown finished". Not closed on every path: a process table it cannot read only warns, and the close exits 0 (defect 7) |
| INS30 | A start-up, login or cron item the session installed and did not remove fails the close until the principal has answered about it (*ccclose*) | enforced, partial (CI test, blocks the run) | `ccclose.test.js`: "check 17 fails a close over a login item it installed, says when and how to look, and passes once it is undone", "check 17: an item the principal was asked about is a look with his answer quoted, never a pass; an unrelated or unanswered question changes nothing". A script whose body does the installing is missed (stated) |
| INS31 | `ccclose` credits a commit to the session only when the session's own `git commit` command made it; the rest prints as unconfirmed (*ccclose*) | enforced (CI test, blocks the run) | `ccclose.test.js`: "--identifiers commits: a peer's commits in the window are unconfirmed, not credited, and break the range", "IE2: a commit command that failed confirms nothing, even when a peer made a commit with its subject" |
| INS32 | `ccclose` and `ccopen` read open pull requests to the end or say the list was cut, and name a board file too large to read (*ccclose*) | enforced (CI test, blocks the run) | `ccclose.test.js`: "open PRs are read past 100, and a list cut at the bound says so (350/020)", "a board file over 1 MiB is named, and a claim check that did not read it is unknown, not a pass (350/020)"; `ccopen.test.js`: "handups: open PRs are read past 100, and a list cut at the bound is said and is never a pass (350/020)" |
| INS33 | `ccopen` is a command the session-open prompt runs, never a hook (*ccopen*) | directive-only | diff, but only a tracked settings file or plugin hook; a user's own settings are invisible. A test pins the words in `--help`, not the wiring |
| INS34 | `ccopen` prints ten reads in a fixed order and one verdict, and exits 1 only on *recover first* (*ccopen*) | enforced (CI test, blocks the run) | `ccopen.test.js`: "the field set is the same on every run, in the fixed order, zeros printed", "verdict: ready, look first or recover first; recover wins, and each phrase names its read", "a ready repo prints the whole screen: header, ten reads, one verdict line, exit 0" |
| INS35 | What `ccopen` cannot read prints unknown, never a pass (*ccopen*) | enforced (CI test, blocks the run) | `ccopen.test.js`: "handups: gh missing, unauthenticated or failing is unknown (a warn), never a pass; no GitHub remote is not applicable", "ci: every listed run cancelled is unknown, never a pass", "machine (490/120): a memory figure ccfleet could not read is unknown, said with its reason, and asks for a look" |
| INS36 | `ccopen` is read-only apart from the one fetch, which `--no-fetch` skips (*ccopen*) | enforced (CI test, blocks the run) | `ccopen.test.js`: "it is read-only: nothing in the repo changes, no lock is taken, and --no-fetch moves no ref" |
| INS37 | `cclive` names the roots it scanned and what it skipped, prints its limits every run, and says so when the session registry cannot be read (*the instrument table*) | enforced (CI test, blocks the run) | `cclive.test.js`: "the view names its roots and what it skipped, and carries the limits every run", "an unreadable, missing or changed registry falls back to file times and says so" |
| INS38 | `ccarchive` never deletes from the archive and never overwrites a mirror with a changed transcript: a rewrite is kept aside and exits 1; a living document's old copy is kept as a dated version (*ccarchive*) | enforced (blocks, CI test) | `ccarchive.test.js`: "contract: append-only — a source deleted after archival stays kept", "contract: a transcript rewritten IN PLACE at the same size no longer replaces the mirror (S4c retired): kept aside, exit 1", "contract: successive edits keep every version; a kept version is never overwritten, even within one second" |
| INS39 | A source that yields no transcript against a non-empty archive exits non-zero (*ccarchive*) | enforced (blocks, CI test) | `ccarchive.test.js`: "contract: an empty source against a non-empty archive exits 1, not silent success" |
| INS40 | The run report has one field set on every run, known zeros included, and counts sessions, subagent transcripts and kinds apart (*Counts a person recognises*) | enforced, partial (CI test, blocks the run) | `ccarchive.test.js`: "contract: the run report carries sessions, subagent transcripts and a per-kind breakdown beside the file total", and "contract: the report field set is identical on every run — a first run, an idle run and a dry run — and known zeros are printed", which itself excuses three fields a dry run leaves out (defect 8) |
| INS41 | `--verify` is never green on doubt: a mismatch, a missing, unlisted or damaged file, another key, no signature and no key each fail and are told apart (*Integrity*; *Tamper-evidence*) | enforced (blocks, CI test) | `ccarchive.test.js`: "verifySignature: verified / tampered / key-mismatch / unsigned / no-key", "contract: --verify with no key is UNVERIFIABLE, not green — never silently passes (exit 1)", "contract: --verify fails on an unmanifested (injected) archive file and names it" |
| INS42 | A run or a restore refuses an index whose signature is not verified, or that has been rolled back; only `--rekey --accept-unverified` clears it (*Tamper-evidence*) | enforced (blocks, CI test) | `ccarchive.test.js`: "contract: a tampered index stops an ordinary run, --restore and a dry run (exit 2) — nothing re-signed or written (HL3)", "HD1: a rolled-back manifest and signature pair is refused by runs and flagged by --verify and --audit, with what to check", "HD3: --rekey checks the index under the old key first and refuses one that does not verify; nothing is minted or changed" |
| INS43 | Once encryption is set up nothing is written in plain text, a run needs no secret, and a plain copy goes only after its encrypted one has opened to the same bytes (*Encryption at rest*) | enforced (blocks, CI test) | `ccarchive.encryption.test.js`: "1, 2: a whole archive is written with no identity on the machine, and no transcript text reaches the disk", "with age missing or failing, a run stops with exit 2 and writes nothing in plaintext", "a plain copy is never removed unless it is the recorded file and its encrypted copy has been opened" |
| INS44 | `--audit` reports drift only for a rewritten or renamed live log; growth, new files and pruning are counted and pass (*Live-store audit*) | enforced (CI test, blocks the run) | `ccarchive.test.js`: "contract: --audit flags a rewritten live transcript as mutated (exit 1)", "contract: --audit treats a pure append as grown, not drift (exit 0)", "contract: --audit counts a pruned source as expected, not drift (exit 0)" |
| INS45 | `--restore` never overwrites a live log the archive is a prefix of, refuses a newer diverged one unless forced, and writes only under the source tree (*Restore*) | enforced (blocks, CI test) | `ccarchive.test.js`: "contract: the grown bucket is never a restore target — full skips it (ahead), delta ignores it", "contract: a mutated live file NEWER than the archive is refused (exit 1), untouched; --force overwrites", "contract: restore refuses a manifest key that would escape the live root (exit 1, writes nothing outside)" |
| INS46 | An offloaded file is never read back unasked: `--verify` skips and names it, `--audit` leaves it undetermined (*iCloud dataless-file awareness*) | enforced (CI test, blocks the run) | `ccarchive.test.js`: "contract: --verify skips a dataless archive file (evicted, not read → exit 0 despite a tamper)", "contract: --audit leaves a changed file undetermined when its archive copy is dataless (exit 0)". Driven through a simulation seam; the page says a real evicted file was read once by hand |
| INS47 | No schedule is installed unless asked for, and none ever runs at login (*Run by hand unless you ask for a schedule*) | enforced, partial (CI test, blocks the run) | `ccarchive.test.js`: "launchdPlist: a calendar schedule — Hour/Minute present; RunAtLoad, StartInterval, KeepAlive absent", "SAFETY: runScheduler is the only spawn site, and it checks the seam first". True on macOS. On Linux the timer the tool writes catches up a missed slot when the user's manager starts, which is at login (defect 9), and a test pins that setting |
| INS48 | Run it more often than Claude Code's `cleanupPeriodDays` (*Run by hand unless you ask for a schedule*) | directive-only | invisible: when a person runs a tool. A gap shows only as a session missing from both stores |
| INS49 | An archive file the index does not vouch for is adopted only when it is byte-identical to the live copy; otherwise it is set aside, never deleted, and the run exits 1 (*Trust model*) | enforced (blocks, CI test) | `ccarchive.test.js`: "contract: a mirror with no index entry that is identical to the live copy is adopted (exit 0)", and the HL1 and HL6 tests on an injected and a swapped mirror |
| INS50 | One run at a time per archive, and an unknown option is refused before anything is written (*Trust model*) | enforced (blocks, CI test) | `ccarchive.test.js`: "contract: a run refuses while another live run holds the lock; read-only modes and dry runs are not blocked", "contract: an unknown option is refused (exit 2, named) before anything is written — a typo never runs an archive" |
| INS51 | One bad file never ends a run: it is named and skipped, the rest is archived, and the run exits 1; every write is a temporary file renamed into place (*One bad file never aborts a run*) | enforced (CI test, blocks the run) | `ccarchive.test.js`: "contract: an unreadable source file is skipped, named (plain + json), and the run exits 1 at the end", "writeFileAtomic writes via a temp, stamps the mtime, replaces the target and leaves no temp" |
| INS52 | `ccmail` prints paths and never an attachment's content (*ccmail*) | directive-only | diff: a print of file bytes. The code prints paths; no test asserts that content stays out of the output |
| INS53 | When both routes into the mailbox fail, both reasons are reported; `--status` shows every route, live or not (*ccmail*) | directive-only | diff: the one refusal in `ccmail` that joins them ("Both routes were tried"). Tests read the wording for one route's absent key, never the joined refusal |
| INS54 | `--text` says in the extract's own first line that it is an extraction, and a failed extraction reports its reason while the file is still written (*ccmail*) | enforced, partial (CI test, blocks the run) | `ccmail.test.js`: "extractOffice says why rather than returning empty text". The first line is written by the code and asserted by nothing: the sidecar tests read its presence and mode |
| INS55 | `--headers` asks for a message's transport headers alone, never its subject or body (*the instrument table*) | enforced (CI test, blocks the run) | `ccmail.test.js`: "the headers read asks Gmail for metadata only, and never for the subject or body", "transportText keeps every Received hop in order and drops headers it was not asked for" |
| INS56 | `ccgrab` judges the owner's gate before it reads any address; a gated page, or one whose gate cannot be found, ends the run with exit 3 and prints no address (*ccgrab*) | enforced (blocks, CI test) | `ccgrab.test.js`: "a gated page stops the run: one request, no address printed, nothing written", "a platform page whose gate setting is missing is not assumed open" |
| INS57 | It holds no credential, sends no cookie and fills in no form (*ccgrab*) | enforced (CI test, blocks the run) | `ccgrab.test.js`: "no cookie, login or referrer is ever sent" asserts the exact header set of every request |
| INS58 | "Unknown" is an answer: each kind reads found, none or unknown, and what could not be placed is listed (*ccgrab*) | enforced (CI test, blocks the run) | `ccgrab.test.js`: "a page with nothing recognised says unknown for each kind and exits 4", "an event with no transcript says none, not unknown", "the generic read finds files by type and lists what it could not place" |
| INS59 | Speaker notes are counted and not saved, and a deck that holds them is not saved, unless `--notes` asks (*ccgrab*) | enforced (CI test, blocks the run) | `ccgrab.test.js`: "speaker notes stay out of every file and every line, and the run says how to ask", "a deck is saved only when nothing in it was kept from the audience" |
| INS60 | A page is untrusted: file names are the tool's own, only public addresses are dialled and each redirect is checked again, sizes and times are capped, and a short download is not kept (*ccgrab*) | enforced (blocks, CI test) | `ccgrab.test.js`: "a redirect to this machine, down to http, or without end is refused", "a hostile deck name, language and title reach neither a path nor the terminal", "a body over its limit is refused, whether the server admits its size or not", "a short download is caught and not kept" |
| INS61 | The video is fetched only with `--video` (*ccgrab*) | enforced (CI test, blocks the run) | `ccgrab.test.js`: "the readable parts are fetched and the video is not" |
| INS62 | `ccci` widens a revision to its full SHA, ends on its own clock, and never calls a cancelled run or an absent one a pass (*the instrument table*) | enforced (CI test, blocks the run) | `test_ccci.py`: `test_a_short_sha_is_widened_never_passed_through`, `test_a_cancelled_run_is_not_a_pass`, `test_no_run_within_grace_is_exit_2_and_says_so_plainly`, `test_the_overall_timeout_is_124_and_names_what_is_still_going` |
| INS63 | `cclimitwatch` installs nothing, calls nothing when no session is stopped, wakes each stop once, never messages a session that has exited, and gives its relay three tools (*the instrument table*) | enforced (CI test, blocks the run) | `test_cclimitwatch.py`: `test_no_scheduler_daemon_or_pattern_kill_in_the_source`, `test_none_stopped_calls_nothing`, `test_budget_back_relays_once_and_never_again`, `test_an_exited_session_is_reported_not_messaged`, `test_the_probe_and_relay_run_with_the_narrowest_tools` |
| INS64 | `ccstatusline` shows a badge whenever the session is not on the build model, and never guesses when no model is given (*the instrument table*) | enforced (CI test, blocks the run) | `test_ccstatusline.py`: `test_review_model_shouts`, `test_other_model_named`, `test_no_model_no_guess` |
| INS65 | The `/atelier` menu is read from the plugin's front matter at run time, so it lists every action (*the instrument table*) | enforced (CI test, blocks the run) | `test_atelier_menu.py`, `test_lists_every_plugin_command` |
| INS66 | `ccapple` says when it cut a search, and reports a pending write-ahead log on every store it opens (*the instrument table*; the read-only, filter and locked-note rules fold at `DEC16`) | enforced (CI test, blocks the run) | `test_ccapple.py`: `TruncationIsMarked`, `WalIsSurfacedOnEveryStore.test_every_subcommand_reports_a_pending_wal_in_stderr_and_json`, `WalIsReadFromACopy` |

## instruments/man/ccfleet.1

New rules only. `CCF` ids are this file's. Tests with no file named are in
`instruments/test_ccfleet.py`.

| Id | Rule (section) | State | Guard, or where a breach shows |
| --- | --- | --- | --- |
| CCF1 | Every launch names its model, taken from `--model`, then the job, the repo, the config; a pass uses `pass_model` first (*What every launch does*) | enforced, partial (CI test, blocks the run) | `EndToEnd.test_run_bills_the_repo_and_cleans_up` (the repo's), `test_drive_runs_every_job_then_resumes_by_skipping` (the job's and the default), `test_drain_takes_runs_and_releases_until_empty` (the pass's), `test_resume_without_an_item_calls_no_queue_command` (a resume's). No test passes `--model`, so its place at the head of the order is unpinned |
| CCF2 | A new session has its id before it starts, and the START line, the claim and the result carry it even when it dies silent (*What every launch does*) | enforced (CI test, blocks the run) | `EndToEnd.test_a_new_session_has_its_id_before_it_prints`, `RKGrant.test_rk21_a_killed_pass_has_its_session_on_its_claim` |
| CCF3 | A session past its time limit is ended with every process it started (*What every launch does*; the kept worktree folds at `FSW18`) | enforced (blocks, CI test) | `EndToEnd.test_a_session_past_its_time_limit_is_ended`; `test_claudecall.py`, `Call.test_a_time_limit_ends_everything_the_session_started` (the child process is dead after) |
| CCF4 | A session runs at the `nice` value the config sets (*What every launch does*) | enforced, partial (CI test, blocks the run) | `test_claudecall.py`, `LaunchLine.test_the_prompt_is_last_and_nice_goes_first` pins the command built from a value. Every end-to-end test sets `nice` to 0, so the step from the config to the launch is pinned by nothing |
| CCF5 | A user-level settings file that cannot be read refuses the launch, because going without it would drop its guards (*EXIT STATUS*, 1) | enforced (blocks, CI test) | `EndToEnd.test_an_unreadable_user_settings_file_refuses_before_any_start` |
| CCF6 | What still widens a session is said: a WIDENED line before START for a repo's own grants, and from `check` a line for each kept key, permission flag, managed settings, visibility mismatch and a config that grants nothing (*COMMANDS*, `check`; *THREATS*) | enforced, partial (CI test, blocks the run) | `EndToEnd.test_a_repos_own_grants_are_said_at_launch`, `RKGrant.test_rk12_check_names_every_widening_and_a_config_that_grants_nothing`, `Wave2.test_pk11_check_names_the_sandbox_managed_settings_and_unknown_keys`, `test_pk20_check_warns_when_the_forge_disagrees`. A repo skill's own `allowed-tools` is read by no line (the page says so) |
| CCF7 | The user-level instructions reach a private repo's session with their imports inlined; a public or unknown one's gets each import withheld, no path named, and reading the files denied (*The private-name guard*) | enforced, partial (CI test, blocks the run) | `RKImports.test_a_private_repo_gets_the_import_inlined_on_run_and_resume`, `test_a_public_repo_gets_the_import_withheld_and_passes_when_only_the_import_names_one`, `DPSettings.test_dp18_every_import_shape_is_withheld_and_denied_and_check_counts_them`. The deny rule is asserted in the settings file; that Claude Code honours it is not tested (the page says so) |
| CCF8 | A user-level instructions file that names a private name refuses a public or unknown repo's launch, unless `instructions_guard` is `warn` (*The private-name guard*; the prompt half folds at `FSW26`) | enforced, partial (blocks, CI test) | `RKGrant.test_rk10_instructions_naming_a_private_name_refuse_a_public_launch`, `RKImports.test_a_public_repo_is_refused_when_the_shared_part_names_one`. A name nobody listed passes (stated) |
| CCF9 | A public or unknown repo's session runs with auto memory off (*What every launch does*; *THREATS*) | enforced (CI test, blocks the run) | `test_ccfleet_dp.py`, `DPSettings.test_dp4_auto_memory_is_off_for_a_public_or_unknown_repo_only`, by the setting and the variable |
| CCF10 | The copies of settings and instructions are owner-only, denied to every session, and gone when their session ends (*THREATS*; *FILES*) | enforced, partial (CI test, blocks the run) | `Wave2.test_m15_both_session_copies_are_owner_only`, `RKGrant.test_rk11_session_copies_are_removed_when_the_session_ends`, `DPSettings.test_dp3_every_session_denies_reading_the_folder_of_copies_and_records`. A script can still open the file where the grant allows one (stated) |
| CCF11 | Closing the driver or its terminal ends no session it started (*What every launch does*) | enforced (CI test, blocks the run) | `RKLifecycle.test_a_session_runs_in_its_own_process_session`, `test_a_pass_launcher_is_detached_from_its_driver` |
| CCF12 | A SIGTERM or SIGHUP to a launcher leaves its session running and recorded, and a resume or fold into that worktree is refused until it ends (*COMMANDS*, `pass`, `resume`) | enforced, partial (blocks, CI test) | `RKLifecycle.test_a_signalled_launcher_leaves_its_session_recorded_and_resume_waits`, `DPSettings.test_dp5_m9_a_resume_of_another_session_is_refused_beside_a_live_one`. SIGTERM only: no test sends a SIGHUP |
| CCF13 | The gate fails closed: an unreadable memory figure holds a start, and a gate file that is not whole and valid is refused, so a typo never loosens it (*The headroom gate*; the readings and the live ceiling fold at `RDR16`) | enforced (blocks, CI test) | `Gate.test_unreadable_memory_holds_unless_disabled`, `PacingFiles.test_gate_file_is_written_read_live_and_removed`, `RKLifecycle.test_a_running_drive_picks_up_a_gate_changed_in_its_file` |
| CCF14 | A CPU held under `min_cpu_speed_pct` holds a start; a machine that reports no limit is not held by it (*The headroom gate*) | enforced (blocks, CI test) | `Governing.test_a_slow_cpu_holds_a_start_through_read_gate`; `test_ccfleet_status.py`, `Machine.test_the_gate_holds_on_a_slow_cpu_and_not_on_one_that_reports_none` |
| CCF15 | The governor only withholds starts: it moves by one, between 1 and the maximum, at most once in five minutes, and never touches a running session (*The governor*) | enforced (CI test, blocks the run) | `Governing.test_a_strained_reading_lowers_once_and_not_twice_inside_the_settle_time`, `test_calm_raises_only_when_the_working_ceiling_is_what_holds_a_start_back`, `test_a_drain_lowers_its_ceiling_in_heat_and_ends_with_every_pass_started`; the stand-in session fails the test if it is signalled |
| CCF16 | A driver counts the sessions a dead driver left running against its ceiling, and gives up waiting for one that is hung (*STOPPING*; `drain`) | enforced (CI test, blocks the run) | `Children.test_an_earlier_drivers_live_child_holds_a_slot`, `test_a_stopping_driver_gives_up_a_hung_child` |
| CCF17 | No spend limit stops a running session: `within` starts a pass only when it fits, `finish` starts until the limit is reached (*Spend limits*) | enforced (CI test, blocks the run) | `SpendLimits.test_within_never_passes_the_limit`, `test_within_a_weekly_share_starts_only_what_fits`, `test_what_runs_is_held_at_a_whole_pass` |
| CCF18 | An unreadable meter, an unknown cost or an unreadable count never reads as room, and a limit that cannot be kept starts nothing (*Spend limits*) | enforced (blocks, CI test) | `SpendLimits.test_an_unreadable_meter_holds_then_ends_the_drain`, `test_a_session_that_never_said_its_cost_is_counted_at_a_pass`, `test_a_count_that_cannot_be_read_is_not_a_fresh_one`, `test_a_limit_that_cannot_be_kept_starts_nothing` |
| CCF19 | A drain restarted in the same budget week counts on and takes no second share, unless `--limit-fresh` (*Spend limits*) | enforced (CI test, blocks the run) | `SpendLimits.test_a_restarted_drain_counts_on_and_a_fresh_one_does_not` |
| CCF20 | A finish time only lowers the count running at once, is refused when what it needs is missing, and narrows nothing once it has passed (*Spend limits*) | enforced (CI test, blocks the run) | `Governing.test_a_drain_paced_to_a_time_never_runs_more_than_the_pace`, `test_a_finish_time_is_refused_plainly_when_what_it_needs_is_missing`, `test_a_time_already_gone_narrows_a_drain_nothing` |
| CCF21 | `check` prints private names and repo notes: never paste its output anywhere public (*COMMANDS*, `check`) | directive-only | diff where the paste is a commit (`leakscan`'s machine-local names, hook only); a paste into a pull request or an issue is invisible |
| CCF22 | `status` needs no config, and writes nothing under `kit_dir` (*COMMANDS*, `status`) | enforced (CI test, blocks the run) | `test_ccfleet_status.py`: `Run.test_nothing_under_the_kit_is_written`, `NoConfig.test_the_computer_and_the_budgets_are_read_with_no_config` |
| CCF23 | `status` prints a value it cannot read as unknown with the reason, never as zero or as fine, and names a next review only where the queue gives a rank (*COMMANDS*, `status`) | enforced (CI test, blocks the run) | `test_ccfleet_status.py`: `Machine.test_every_unread_value_is_unknown_with_its_reason_never_a_zero`, `test_a_machine_that_prints_no_limit_is_not_reported_never_fine`, `Left.test_a_queue_with_no_rank_never_names_a_next` |
| CCF24 | `plan` reads and never judges: it calls the evidence and owed commands only, writes no claim and starts no session (*COMMANDS*, `plan`) | enforced (CI test, blocks the run) | `EndToEnd.test_plan_never_calls_ranked_take_next_release_or_ended` (each other command leaves a marker file, and the marker is shown to work) |
| CCF25 | `plan` lists the repos the config leaves out, reads the forge only with `--fetch`, and prints unknown for a half it could not read, never a count of none (*COMMANDS*, `plan`) | enforced (CI test, blocks the run) | `PlanUnlisted.test_a_pinned_repo_and_a_stamp_only_repo_the_config_leaves_out_are_listed`, `test_the_forge_is_not_read_without_fetch_and_the_plan_says_so`, `test_an_unreadable_forge_is_unknown_never_none` |
| CCF26 | The cost history counts completed passes only, and a route with no logs reads "no measurement" and is never estimated (*COMMANDS*, `plan`) | enforced (CI test, blocks the run) | `RKGrant.test_rk8_history_counts_finished_passes_and_breaks_the_figure_down`, `Wave2.test_pk12_m9b_history_counts_only_a_pass_its_later_session_finished`, `EndToEnd.test_cost_history_says_no_measurement_with_no_logs_or_no_cost` |
| CCF27 | `close` writes nothing, and a session never passes unread: one it cannot check warns with the reason, and a check that gives no answer fails (*COMMANDS*, `close`) | enforced (CI test, blocks the run) | `FleetClose.test_the_table_the_exit_code_and_the_repos_with_no_record`, `test_a_session_that_cannot_be_checked_is_a_warning_with_its_reason`, `test_a_ccclose_that_gives_no_json_is_a_failure_not_a_pass` |
| CCF28 | A prompt tells its session how to land: rebase and push where there is a remote, rebase and fast-forward the primary checkout and never push where there is none (*COMMANDS*, `run`) | enforced, partial (CI test, blocks the run) | `RKLifecycle.test_with_no_remote_a_resume_and_a_fold_land_the_real_branch`, `test_a_detached_worktree_with_no_remote_is_never_told_none`. The text for a repo with a remote, the common case, is asserted by nothing |
| CCF29 | PARTIAL and BLOCKED are settled: no claim is released and a drive does not start the job again (*RESULTS*) | enforced (CI test, blocks the run) | `RKLifecycle.test_partial_and_blocked_are_settled_and_never_rerun`, `Wave2.test_m21_a_settled_end_never_releases_the_claim` |
| CCF30 | A claim the queue refuses is not a bad end, and that pick is not offered again in the drain (*COMMANDS*, `drain`) | enforced (CI test, blocks the run) | `RKLifecycle.test_a_refused_claim_is_not_a_bad_end_and_is_not_offered_again` |
| CCF31 | A dry drain reads only the contract's refusal code as an unsealed run; any other failure of `next` is a queue error and exits 1 (*COMMANDS*, `drain`) | enforced (CI test, blocks the run) | `DPFixes.test_dp17_a_dry_drain_with_a_broken_queue_is_a_queue_error`, `Wave2.test_pk9_a_dry_drain_says_not_sealed_and_names_its_rehearsed_pick` |
| CCF32 | Each pass of an item on a new brief leaves its own result file, and a resume or fold heads its pass's file with the earlier end kept below (*RESULTS*) | enforced (CI test, blocks the run) | `RKLifecycle.test_a_chained_items_passes_each_leave_their_own_result_file`, `test_a_resume_writes_its_pass_result_file`, `test_two_folds_in_one_repo_keep_their_own_result_files` |
| CCF33 | After the reset a fold runs only for a pass seen to start in that same worktree (*CONFIG*, `reset_utc`; the rest folds at `RDR2`) | enforced (blocks, CI test) | `EndToEnd.test_a_fold_runs_after_the_reset_and_new_work_does_not`, `DPFixes.test_dp13_an_earlier_passs_result_file_does_not_start_a_new_worktree`, `test_m4_a_start_line_or_record_naming_the_worktree_is_a_start` |
| CCF34 | The principal's word to finish started work is given at each call and never kept in the config (*CONFIG*, `reset_utc`) | enforced, partial (CI test, blocks the run) | `Config.test_the_example_keeps_no_standing_finish_word` reads the shipped example. An adopter's config that keeps it loads without a word |
| CCF35 | A standing weekly reset is worked out once at load, and a driver's children keep their driver's reset (*CONFIG*, `reset_utc`) | enforced (CI test, blocks the run) | `WeeklyReset.test_the_next_reset_across_the_boundary`, `test_a_driver_pins_its_reset_for_a_child_that_loads_after_it`, `test_a_bad_form_is_refused_at_load_with_the_forms_named` |
| CCF36 | A jobs line with fewer than three fields, a repo given as a path, or a repeated label is refused before anything starts; a trailing field with no `=` is ignored (*JOBS FILE*; labels fold at `FSW13`) | enforced, partial (blocks, CI test) | The code refuses all three (`ccfleet`, `read_jobs`). Tests reach the repeated label only; the short line and the path are untested here (`test_bad_inputs_are_refused_with_a_reason` reads the path on `run`). The ignored field says nothing (defect 6) |
| CCF37 | A prompt never carries an empty pin, and a missing rules file counts as an unfilled placeholder (*TEMPLATES*; the refusal itself folds at `FSW16`) | enforced (CI test, blocks the run) | `EndToEnd.test_pin_is_resolved_per_repo_or_said_unresolved`, `Config.test_ground_rules_go_in_before_the_blanks_are_read` |
| CCF38 | A queue command that cannot start or runs past ten minutes is a failed call, never a hang (*THE QUEUE INTERFACE*) | directive-only | diff: the limit in `ccfleet`'s `queue_call`, which returns 124 or 127. No test runs a queue command that hangs or is missing; the tests feed the two codes in |
| CCF39 | A config that cannot be read, is not JSON or holds a malformed value is refused with exit 64 and the reason (*EXIT STATUS*) | enforced (blocks, CI test) | `Config.test_unreadable_configs_exit_64`, `Governing.test_governor_config_must_be_true_or_false`, `RKLifecycle.test_a_config_lacking_the_queue_commands_is_refused_before_anything` |
| CCF40 | The defaults are as the page states them (*CONFIG*) | enforced, partial (CI test, blocks the run) | One of the ten is asserted, the CPU speed limit (`Governing.test_a_slow_cpu_holds_a_start_through_read_gate`). All ten were compared with the code for this row, and agree: 480 minutes, nice 5, 4 at once, 90 s, 30 s, twice the cores, 25%, 20 GB, 70%, governor on |
| CCF41 | A seal is held per drain under its own id: a second does not replace the first, `unseal` ends only its caller's, and `unknown` cannot seal (*The seal*) | enforced, partial (CI test, blocks the run) | `RKGrant.test_a_seal_is_held_per_drain_and_unseal_ends_only_its_own`, `Wave2.test_pk10_unknown_cannot_seal_and_a_drain_ends_its_seal`, both against `instruments/fixtures/review_queue_reference.py`. An adopter's own queue is not in this repo and is not read |
| CCF42 | A brief is refused to the session that wrote it or started its writer (*The seal*) | enforced, partial (CI test, blocks the run) | `RKGrant.test_a_brief_is_refused_to_the_session_that_started_its_writer`, `test_the_brief_writer_prompt_records_who_started_it`; `DPQueue.test_dp8_next_and_take_keep_the_route_the_fit_and_the_writer_rule`. On the reference queue, as `CCF41` |
| CCF43 | A drain ends its seal however it ends short of a SIGKILL, and a rehearsal never ends one (*THE QUEUE INTERFACE*, `unseal`) | enforced, partial (CI test, blocks the run) | `DPFixes.test_dp17_a_sigterm_to_the_driver_still_ends_its_seal`, `test_m10_a_dry_drain_never_ends_the_seal`; `Wave2.test_pk10_unknown_cannot_seal_and_a_drain_ends_its_seal` (an ordinary end). No test sends a ^C or a SIGHUP |
| CCF44 | A clean verdict stands only when no other `RESULT:` line names an unclean word; one out of shape reads UNKNOWN and is counted apart from a bad end (*RESULTS*; the shape itself folds at `RDR35`) | enforced (CI test, blocks the run) | `DPReader.test_dp6_a_clean_word_stands_only_when_no_other_result_line_is_unclean`, `test_dp2_every_row_of_the_probe_table`, `DPFixes.test_dp2_out_of_shape_ends_are_counted_apart_and_do_not_stop_the_drain` |
| CCF45 | The END line records the models that ran, the review model asked for, and whether the orchestrator sent its reviewer words about cost, budget or time (*RESULTS*) | enforced (CI test, blocks the run) | `RKLifecycle.test_the_end_line_names_the_models_the_session_ran`, `DPFixes.test_dp15_the_end_line_carries_the_told_review_model`, `ToldOnTheEndLine.test_a_pass_that_told_its_reviewer_is_named_and_nothing_else_changes` |
| CCF46 | The exit codes are the ones the page lists (*EXIT STATUS*) | enforced, partial (CI test, blocks the run) | Each code is asserted where it is raised, code 6 included (`SpendLimits.test_a_meter_ceiling_counts_from_zero_not_from_the_start`). Nothing compares the page, and its list leaves out 6 (defect 3) |
| CCF47 | `--dry-run` makes no worktree, fetches nothing and starts nothing (*OPTIONS*) | enforced, partial (CI test, blocks the run) | `EndToEnd.test_dry_run_launches_nothing`, `test_a_dry_drain_reads_its_passes_as_ended`. They assert that no session started; no worktree and no fetch are asserted by nothing |
| CCF48 | The real config stays outside any public repo: it names repos and can carry the principal's words (*DESCRIPTION*) | directive-only | diff: a tracked fleet config. `leakscan`'s machine-local names would catch a listed name on the hook; no check knows the file's shape |
| CCF49 | Never run a bypass mode against a repo whose instructions, pull requests or CI output someone untrusted can write; give the running user credentials scoped to these repos; read each result before trusting it (*THREATS*, *So:*) | directive-only | invisible: who can write to a repo and what a credential reaches are facts outside the tool. `check` names a bypass and does not refuse it |

## The four re-grades later slices named

Each was checked against the code as it stands. The old rows stay as they were
written; this table is where the new grade is recorded.

| Id | Was | Now | Evidence |
| --- | --- | --- | --- |
| AUT14 | directive-only, diff | enforced, partial (warns, message plane + CI) | `tools/quotescan.py`, `authority_in`: a commit that changes `AUTONOMY.md`, the floor region or a stamped copy, or a settings file's `permissions`, with no quotation, prints a warning. `test_quotescan.py`, `AuthoritySurfaceTest.test_an_autonomy_edit_warns_and_never_blocks` (on any date), `test_the_floor_region_is_a_surface_the_rest_of_the_file_is_not`, `test_the_permissions_key_is_a_surface_other_keys_are_not`. Blind to a floor copy with no stamp, another settings key and a settings file git does not carry. Since 2026-12 a pin bump's word-for-word copy passes |
| AUT15 | directive-only, diff | enforced, partial (warns, message plane + CI) | The half the same check reads: a grant edited in `AUTONOMY.md` with no quotation. A grant written anywhere else, whose words they are, and an agent originating one: unread |
| AUT17 | directive-only, invisible | enforced, partial (blocks, harness hook, person-local) | `tools/secretguard.py` denies a Bash command whose printing stage names a secret path; `test_secretguard.py`, `EstateConfig`, `BuiltInDefaults`, `Variables`. Wired in the user settings of the machine this ran on (read 2026-12-27); no repo carries the wiring. A script that opens the file itself, and use past a value's purpose, are unread |
| PRI8 | directive-only, diff | directive-only, diff: unchanged | The state was right and its measurement was not. Every import in `tools/` and the Python instruments was read with `ast`: all standard library or the repo's own, except `instruments/browser-fetch/server.py`, which imports `mcp` and `playwright`, both pinned in its `requirements.txt`. Every Node instrument requires `node:` modules only. So the zero-dependency case holds for all but one instrument, and nothing guards it |

## The re-sweep of slices 1 to 3

**Method.** For each of the eleven files, the diff from the tree its slice read
(the parent of the commit that added the slice) to the tree above was read
whole, word by word: 94 commits, 138 when each is counted once per file it
touches. A sentence in the diff is a new rule, a change to a censused row, or
neither (grounding, a pointer, a clearer wording).
For enforcement, three passes: every guard the 55 enforced rows cite was looked
up by name in the tree; every tool, hook and check added since was read for the
rows it might reach; and the dates that fell between were compared with
2026-12-27.

**What it cannot claim.** It is a sweep of changes, not a fresh census. A row
whose text did not change, and that no new or renamed guard touches, stands on
its first reading.

| File | Commits | Rules added | Rules removed | Rows whose text moved most |
| --- | --- | --- | --- | --- |
| `RECORD.md` | 13 | 3 | 1 | REC5, REC7, REC8, REC11, REC12, REC16 |
| `REVIEW.md` | 29 | 15 | 0 | REV17, REV34, REV35, REV37 to REV40 |
| `CONCURRENCY.md` | 28 | 6 | 0 | CON2, CON7, CON14, CON31, CON65, CON68, CON76, CON79 |
| `00-APEX.md` | 1 | 0 | 0 | none |
| `AUTONOMY.md` | 7 | 2 | 0 | AUT2 (what a history check does not read) |
| `GUARDS.md` | 14 | 2 | 0 | GRD6, GRD8, GRD13, GRD14, GRD28 |
| `PROPAGATION.md` | 13 | 3 | 0 | PRO3, PRO4, PRO10, PRO23, PRO33, PRO42 |
| `EVIDENCE.md` | 8 | 2 | 0 | EVI22, EVI24 |
| `ECONOMICS.md` | 9 | 0 | 0 | ECO2, ECO18, ECO32 |
| `COMMUNICATION.md` | 14 | 3 | 0 | COM11, COM24 |
| `DATA-PROTECTION.md` | 2 | 0 | 0 | DAT1, DAT3 |
| **All** | **138** | **36** | **1** | |

**Removed: REC6**, the session index's one-line shape. The index was retired on
2026-11-20 and the folder is the log. REC5 survives as "a session never edits or
reorders another session's file"; its rotation half went with the index.

### Rules added since

Ids continue each file's series.

| Id | Rule (section) | State | Guard, or where a breach shows |
| --- | --- | --- | --- |
| REC33 | An ADR ruled in part says *accepted in part* on its status line, and its `review:` line points at the deferred half (*Decisions*) | directive-only | diff: the two header lines of a record. `reviewscan` reads that a review line exists, not where it points |
| REC34 | The pushed run is read with `ccci wait`, and a session never hand-rolls the wait (*The session log*, the pushed floor run) | directive-only | invisible: a loop in a session's shell |
| REC35 | An issue, requirement or correction the principal states in passing goes onto a board, in the repo that owns it, before the turn ends (*What the principal said arrives three ways*) | directive-only | record: his message against the boards |
| REV43 | No tool, config or prompt carries a default that names a review-model version; it takes the newest of the tier, and the verdict names the exact id that ran (rule 4) | enforced, partial (CI test, blocks the run) | `test_ccfleet.py`, `Config.test_the_example_review_model_is_a_review_tier_alias`; `tools/test_templates.py`, `TemplateSetNamesNoModelTest.test_no_template_names_a_model_tier`. An adopter's own config, a new tool and the verdict's id are unread |
| REV44 | In a public repo the quoted spawn, release and resume messages show each absolute path as a named placeholder, and the verdict says so (rule 4) | directive-only | diff: a home path in a review file. `tools/test_subject_skills.py` pins the rule's words in the prompts and here, not a verdict; `leakscan` passes a home path with an unlisted name (probed) |
| REV45 | A pointer's upper bound is written as the commit that lands it, never a symbolic ref or no end at all (rule 4) | enforced (warns, hook + CI) | `tools/pointerscan.py`, the delta-bound leg of `grammar`; `test_pointerscan.py`, `MovingBoundTest.test_each_symbolic_upper_bound_is_flagged`, `UnboundedDeltaTest` |
| REV46 | The reviewer works from the one list `tools/checklist.py` assembles; a repo's own lines may add or tighten and never loosen (*The standing checklist*) | enforced, partial (blocks, hook + CI) | `test_checklist.py`: `test_a_shared_number_is_refused_in_every_spelling`, `test_a_malformed_block_blocks_the_floor`. A line whose words loosen a shared one passes (its docstring), and whether a reviewer used the list is invisible |
| REV47 | A verdict is *Sound*, *Sound with findings* or *Not ready to use*, and a report never calls a finished review failed (*The lifecycle*, step 3) | directive-only | diff: an old word in a new verdict. `pointerscan` reads both vocabularies as a verdict and flags neither |
| REV48 | Each finding is named an issue or a risk beside its tag (*The lifecycle*, step 4) | directive-only | diff: a decided finding with no class |
| REV49 | Before a pass is queued the intent record answers three labelled questions, or says `review: not warranted` with grounds (*Whether work earns a review at all*) | enforced, partial (warns, hook + CI) | `pointerscan`'s bar gate; `test_pointerscan.py`, `BarAnswersTest.test_the_same_pointer_with_the_answers_removed_is_flagged`, `test_a_placeholder_is_not_an_answer`. That an answer exists, never that it is good |
| REV50 | A wording correction, a sync to a reviewed source and a loud fix to a reviewed tool never get a pass of their own (the same section) | directive-only | diff, judgement: the kind of the change |
| REV51 | A narrowing is judged both ways it can be wrong; either way silent, a pass is owed (the same section) | directive-only | invisible, judgement |
| REV52 | One open pass per subject: a later change widens the unbriefed pointer instead of opening a second (the same section) | enforced, partial (warns, hook + CI) | `test_pointerscan.py`, `BarSecondPointerTest.test_a_second_pass_on_the_same_path_is_flagged_naming_the_open_one`. Subject is read as shared paths; one the paths do not show is missed |
| REV53 | A borderline result counts as owed, and a pass the principal orders is owed whatever the answers (the same section) | directive-only | invisible, judgement |
| REV54 | An issue is fixed and proven before the work is next used; a risk becomes a low-priority item naming the evidence that would raise it (*When a finding is fixed before use*) | directive-only | record: a finding's class against the next use |
| REV55 | Five kinds of risk are fixed before use all the same: irreversible, silent, growing with use, a security hole, harm to others (the same section) | directive-only | invisible, judgement |
| REV56 | A re-check of fixes is owed only when the pass returned a MAJOR this section fixes before use; it is one pass, and the chain stops at the first with none (the same section) | directive-only | record: the subject's verdicts in order |
| REV57 | An owed review waits for the next drain, and a session does not ask when it should run (*When to review*) | directive-only | invisible: an ask leaves a trace in the transcript only |
| CON85 | When a pull fails with "Cannot rebase onto multiple branches", leave the remote settings alone, read `FETCH_HEAD` and pull once more (*Integration hygiene*) | directive-only | invisible |
| CON86 | A commit hash is cited only once it is pushed, and re-checked against the remote branch (*Integration hygiene*) | directive-only | diff: a hash in a record that the remote's `main` does not hold. No check resolves one |
| CON87 | A worker never ends its turn while a command or agent it started still runs (*Orchestrated queue runs*) | directive-only | invisible. Instrument: `ccclose`'s launched-work check reads a subagent's own shells |
| CON88 | A wait must be able to end: no `pgrep -f` on its own pattern, no marker the command never prints, always a timeout (*Orchestrated queue runs*) | directive-only | invisible: a shell loop. Instrument: as `CON87` |
| CON89 | A worker that writes a brief runs each re-run line once under `nice` and hands a full-suite line to the orchestrator (*Orchestrated queue runs*) | directive-only | invisible |
| CON90 | A run waits for a quiet machine before it starts, and says so when it starts on a busy one (*Orchestrated queue runs*, the cadence) | directive-only | invisible. Instrument: `ccopen`'s load read names the threshold and the re-check time |
| AUT33 | A refusal that offers its own rewrite is answered by running that rewrite, before asking and before reporting the work undone (*A refused call is an ask*) | directive-only | invisible |
| AUT34 | A prompt that never reached the principal is recorded as unreached and put again, never cited as his answer (the same section) | directive-only | invisible: the harness words both alike |
| GRD30 | A run that excused every finding says "all accepted", never "clean", and `--json` carries the verdict (*Fail noisy*) | enforced, partial (CI test, blocks the run) | `tools/test_support_verdict.py`, `ThreeStateVerdict`, a case of that name in 15 of the 22 registry checks' suites. Seven do not: `board`, `harvestscan`, `attribscan`, `pdlistscan`, `sweepscan`, `namescan`, `quotescan` |
| GRD31 | A repo's CI may be declared off only with the ruling cited, its date and an end date, and reads red again once that passes (*Ruled 2026-11-09*, the table) | enforced (blocks, CI test) | `tools/test_floorfleet.py`, `RuledOffTest.test_check_reds_on_an_expired_declaration`, `test_check_reds_without_a_declaration`, `test_check_reds_on_a_failing_run_whatever_is_declared` |
| PRO51 | The visibility slot of the floor block names a check that can run in that repo, and is re-filled in place when the fact changes (*The inlined block*) | directive-only | diff: the filled line in a child's `CLAUDE.md`. `tools/pins.py` reads the fill out of the copy and does not run it |
| PRO52 | An estate fact learned outside the estate root is written up to it with its source and date, or held locally marked as owed (*the floor block*, estate resources) | directive-only | record: a child's record against the root's |
| PRO53 | Before asking the principal to act at a provider, look in the root for a credential that reaches it; asking instead is an exception, recorded with its reason (the same bullet) | directive-only | invisible: a look that was not made |
| EVI33 | A figure that stands in several places is corrected in all of them or none, and the correction says where it looked (§9) | directive-only | record: the old value left in a second file. A search for it works only when someone knows the value |
| EVI34 | "It does not exist" names where the search looked; a question about the estate is not answered from one repo (§18) | directive-only | invisible |
| COM25 | Parking is the principal's decision: a session writes the parked line only with his words, and never parks on its own reading (*When to ask*) | directive-only | diff: a parked line with no quotation. `ccopen` reads the date on such a line, not the words |
| COM26 | A close puts only its own session's questions (*When to ask*) | directive-only | invisible |
| COM27 | A session that runs past an hour reports every hour: the run, the budgets, the computer (*A long run reports every hour*) | directive-only | invisible. Instrument: `ccfleet status` gives the three readings |

Not counted, because an earlier row holds them: a paused review's four steps
(`RDR25`, `RDR28`, `RDR34`); the macro and micro lists in `REVIEW.md`, which
say they add no requirement; the findings cap (`TRM12`) and the tree a check
names (`TRM45`); the archive cut (`TRM31`); picking a model by effect and then
by whole cost, which `ECONOMICS.md` calls the same rule as `ECO2` and `ECO18`.

### Rows whose enforcement changed

Beside the re-grades above. Five more rows change:

| Id | Was | Now | Evidence |
| --- | --- | --- | --- |
| REC29 | unenforceable, accepted | enforced, partial (warns, hook only) | `tools/datescan.py`, `local_day_off_utc`: while this machine's day is not UTC's, an added line carrying the machine's date is listed. `test_datescan.py`, `test_the_machines_date_on_an_added_line_reports_and_never_blocks`. Any other wrong day, and CI, are out of its reach. Slice 1 called this "partly reachable, unbuilt" by another route |
| REV40 | directive-only, invisible | enforced, partial (warns, a drain's own passes) | `ccfleet` reads what an orchestrator really sent its reviewer and names cost, budget or time words on the END line (`CCF45`). It sees the pressure and not a thinner review, and only in a pass it launched. `REVIEW.md` says the same: of the guards in code, only this one is built |
| PRO4 | directive-only, invisible | enforced, partial (warns, harness hook, person-local) | `tools/floorhook.py` runs the drift check at session open and says "no result" for any failure. `test_floorhook.py`: `test_behind_and_the_floor_moved_is_loud`, `test_a_failed_fetch_is_no_result_with_pins_own_reason`. Wired in the user settings of the machine this ran on; no repo carries the wiring |
| GRD14 | enforced (warns until 2026-12-09) | enforced (blocks, hook + CI) | The date passed and the grace code is gone: a malformed scoped marker exempts nothing, so its finding stands (`tools/allowmarker.py`, `_read`) |
| GRD21 | enforced (warns until 2026-12-09, then blocks) | enforced (blocks, hook + CI) | The date passed: `tools/floor.py`, `advisory_barred` and `disabled_barred`, both dated 2026-12-09 |

Same state, more or less behind it:

- **AUT3**: the floor now compares the visibility a repo's `CLAUDE.md` states
  with the one in its config, softly (`check_visibility_declarations`). The row
  says nothing compares the two.
- **PRO3, PRO7**: a child's own CI reads its stamped copies since 2026-11-27,
  warn-only, and `pins.py --check` fails a differing floor copy since
  2026-12-09. Both rows say children's stamps are not reached.
- **CON78**: the test file it cites was renamed, to
  `tools/test_work_run_single_source.py`. The guard is the same.
- **CON76**: a guard now exists and is not in force. `tools/sessionguard.py`
  denies a kill by name before it runs, and `CONCURRENCY.md` says it is not
  installed until an adopter wires it. The user settings read for this census do
  not. The row stays directive-only.
- **CON68**: `pointerscan` now warns on a pointer bounded by a branch name
  (`REV45`), the commonest shape of the breach; who writes the pointer, and
  whether a cited hash is on `main`, stay unread.
- **CON57, CON81**: `stashscan` and `idhook` put a leftover stash and the session
  id in front of a session at open. Neither sees the sweep skipped or the id
  left out, so both rows stay.

Rows of later slices whose guards were seen to move, **not applied**, since
slices 4 to 8 were not re-swept: `RDR11` and `RDR12` (a reference queue that
keeps the seal's rules is now in `instruments/fixtures/` and tested), `TPL7`
(every workflow template must declare its permissions), `RST34` (9 of the 12
man pages are now held to their `--help`; `cclive`, `ccmail` and `ccopen` are
not).

## Counts

Slice 9:

| Area | Rules | Enforced (partial) | blocks | warns | Directive-only | diff | record | invisible | Accepted |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| instruments/README.md | 66 | 59 (13) | 58 | 1 | 7 | 6 | 0 | 1 | 0 |
| man/ccfleet.1 | 49 | 45 (16) | 45 | 0 | 4 | 3 | 0 | 1 | 0 |
| **Slice 9** | **115** | **104 (29)** | 103 | 1 | 11 | 9 | 0 | 2 | 0 |

The running total. For the first time the re-grades are applied, so this table
does not restate slice 8's:

| | Rules | Enforced (partial) | blocks | warns | Directive-only | diff | record | invisible | Accepted |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Eight slices, as slice 8 left them | 853 | 248 (147) | 201 | 47 | 591 | 203 | 124 | 264 | 14 |
| State changes and REC6 | -1 | +6 (+6) | +3 | +3 | -6 | -3 | 0 | -3 | -1 |
| Rules added to slices 1 to 3 | +36 | +7 (+5) | +4 | +3 | +29 | +8 | +5 | +16 | 0 |
| Slice 9 | +115 | +104 (+29) | +103 | +1 | +11 | +9 | 0 | +2 | 0 |
| **Running total** | **1,003** | **365 (187)** | **311** | **54** | **625** | **217** | **129** | **279** | **13** |

`EVI24` and `CON21` are still one rule counted twice, so 1,002 are distinct.

## The summary, brought up to date

**36.4% of the 1,003 rules have a mechanical check, and 51% of those checks are
partial.** Read it the way slice 8 says to, because the two halves are not
alike:

| Reading | Rules | Enforced | Share | At slice 8 |
| --- | --- | --- | --- | --- |
| Everything counted | 1,003 | 365 | 36.4% | 29.1% |
| Doctrine alone, without tools describing themselves (`FLR`, `CHK`, `TRM`, `INS`, `CCF`) | 794 | 171 | 21.5% | 20.8% |
| Slices 1 to 3, the rules on how an agent behaves | 416 | 68 | 16.3% | 14.4% |

- **The headline rose because slice 9 counted tools, not because doctrine is
  better guarded.** 104 of slice 9's 115 rows are a tool's promise with a test
  behind it. On doctrine alone the share moved by less than one point.
- **Most new doctrine still arrives as words.** Slices 1 to 3 gained 36 rules in
  six weeks and 7 of those have a check, all in `REVIEW.md` and `GUARDS.md`. The
  29 others have none, and 16 of them leave nothing in the tree when broken.
- **The checks that did arrive were mostly small additions to a tool that already
  read that surface**: three legs of `pointerscan` (`REV45`, `REV49`, `REV52`),
  one of `datescan` (`REC29`).
- **Harness hooks are the new plane.** Two of the six state changes are a hook
  that acts before or at the start of the work (`AUT17`, `PRO4`), and a third
  hook is built and unwired (`CON76`). Each binds only where a person has wired
  it, and no commit shows whether they have.

Slice 8's four clusters of unguarded, diff-visible rules stand. The re-sweep
adds to two: records and their shape (`REC33`, `REV47`, `REV48`, `CON86`), and
authority (`COM25`).

## Top five guard candidates

Ranked by what a first run on the live tree would find against what it costs:

1. **A page's exit codes are the tool's** (`CCF46`). `test_ccci.py` has the
   shape, `test_the_man_page_names_every_exit_code`. For `ccfleet`: read the
   `EXIT_` constants and look for each in the page's *EXIT STATUS*. First run: 1
   finding, code 6.
2. **One meaning per flag** (`INS7`). A test that lists the shared words with the
   one meaning each has, and reads every tool's `--help` for them. First run: 2
   findings, `--since` and `--fresh`, plus whatever the principal rules on
   `--dest`.
3. **A test for each promise that has none.** Whole promises: `INS52`, `INS53`,
   `CCF38`. The unpinned half of a partial row: `INS15`, `INS16`, `INS18`,
   `INS54`, `CCF1`, `CCF4`, `CCF28`, `CCF36`, `CCF47`. Each is one assertion in a
   suite that exists. Expected first run: clean. They guard a later edit.
4. **A cited hash is on the remote's `main`** (`CON86`, and `CON68`'s last
   clause). `320/480` holds the measurement and names the command. A staged
   record's hashes, each asked with `git merge-base --is-ancestor`, warn-only.
5. **A parked line carries the principal's words** (`COM25`). `attribscan`'s
   evidence reader already knows what a quotation looks like; the parked line is
   one more shape for it to find.

**Not diff-visible.** `CON76`, `CON87` and `CON88` are acts in a session's shell.
The first has a guard waiting to be wired. The other two are read at the close
by `ccclose`, after the harm.

## Defects found, not fixed here

Filed as one board item, `115/580`. In short:

1. `ccfleet`'s `--since` and `--fresh` have other meanings than the same words in
   the other tools, against the page's standing rule. Part of this is the
   principal's.
2. The page says `ccclose` does no fetch; its pin check fetches in the atelier
   checkout, as its own man page says.
3. `ccfleet.1`'s *EXIT STATUS* leaves out code 6, and the test that holds the
   page to the tool leaves out the `meter` command.
4. The page says `cctranscript`'s and `ccrepo`'s man pages are still to come.
5. The *Schema caveat* names two tools that read the logs, each with its own
   parsing. Seven read them now, through one shared module in two halves.
6. A jobs file field with no `=` is dropped without a word, so a mistyped
   `MODEL` starts a paid session on the default tier.
7. The page says `ccclose`'s launched-work check fails closed; with no process
   table to read it warns and exits 0.
8. The page says `ccarchive`'s report has the same fields on every run; a dry
   run leaves out three.
9. On Linux `ccarchive`'s schedule runs at login after a missed slot. The page,
   the man page and the principal's own words say it never does. The remedy is
   the principal's.
10. Two stale facts: the Python versions `ccfleet.1` names, and `ccpdf`'s size.

Checked and found sound: all ten defaults `ccfleet.1` states match the code; the
gate's, the governor's and the meter's stated figures match their constants; the
sixteen instruments in the page's first table are the sixteen in its second; the
five Python tools it calls standard-library-only are.

## Doubts and unverified points

- **Ten rows drawn at random were re-read against the code, and one was wrong.**
  `INS18` was graded enforced and one of its branches has no test. So every row
  was re-read, all 151 (66 `INS`, 49 `CCF`, 36 added rules), clause by clause.
  Four more were graded too high, and all five are now partial: `INS16`, `INS18`,
  `INS47`, `CCF1`, `CCF43`. No enforced row became directive-only, and none was
  graded too low. The re-reading of `INS47` is what found defect 9.
- **Slice 9's share is not comparable with doctrine's.** It asks whether a
  promise has a test, as slice 8's validator rows did.
- **Grain is a judgement.** The two files run to 4,044 lines and became 115 rows.
  `ccarchive`'s part alone could carry three times its fourteen. A finer count would
  raise the total and the enforced share together.
- **"Rules added" is a reading of a diff.** Another reader could fold `REV53` into
  `REV49`, or split `REV55` in five. The count is good to a few either way.
- **The re-grades rest on one machine's settings.** `AUT17` and `PRO4` are
  enforced where those hooks are wired. On a machine without them both are what
  they were.
- **Defect 9 was read, not run.** It rests on `systemd.timer(5)`'s account of
  `Persistent=` and on the page's own statement that a user timer runs only
  while the user has a session. No Linux login was tried.
- **The help texts were read from the working files**, run with `--help` only.

## Remaining

- **Slices 4 to 8 have not been re-swept.** Since slice 4 was read their files
  have moved a great deal: 87 commits touch `tools/README.md`, 76 touch
  `skills/`, 25 `tools/floor.py`, 18 `docs/build/`, 17
  `docs/method/session-open/`, 13 `docs/decisions/`, and 26 the rest of
  `docs/method/`. `skills/` was reorganised whole, so slice 7's rows need a fresh
  reading and not a diff.
- **Never read by any slice**: the `*.design.md` notes; the scanners' module
  docstrings, with the three that are the tool's only manual (`signscan`,
  `signfleet`, `floorfleet`); the eleven other man pages;
  `instruments/browser-fetch/README.md`.
