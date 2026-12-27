# instruments/ — tools for working with Claude as a teammate

<!-- indexscan:maps dir=. match=* exclude=*.test.js,*.design.md,test_*.py,fixtures,man -->

Where `tools/` **enforces** the doctrine (checks that gate a commit),
`instruments/` serve the collaboration itself — they **observe** it (what it
costs, what happened when) or **extend its reach** (what the teammate can do).
They have no purpose outside the human+Claude working relationship; that's what
earns them a place in atelier rather than in a personal infra repo (see
`docs/decisions/0006-instruments-in-atelier.md`, incl. the 2026-07-12 addendum
that widened the layer to capability tools).

Most are small zero-dependency **Node** CLIs that read the local Claude Code logs
under `~/.claude/projects/` (or `$CLAUDE_CONFIG_DIR/projects/`) **read-only**.
`ccstore.js` is not a tool: it holds the one copy of where those logs and their
archive are, how a project's folder is named, and what is read from inside a log (its
records and their text, a first working directory, a session's subagent logs, one message
written on several lines, a pruned session found in the archive), and the CLIs load it.
`ccstore.py` is the small Python half (the config folder, a session's logs, a record read
tolerantly, a log's last record), held to the same fixtures in `fixtures/store/`: `ccfleet`
and `cclimitwatch` load it. `claudecall.py` is
its Python counterpart for starting a headless Claude session: `ccfleet` and `cclimitwatch`
load it, and a tool that needs one calls it.
`ccfiles.js` is not a tool either: it holds the one copy of how a file someone else made is
put on this disk safely (never inside a git work tree, never through a planted link, never over
another file, with no character that can lie to a terminal) and how an Office file's words are
read. `ccmail`, `ccgrab` and `ccarchive` load it.
`ccage.js` is not a tool either: it holds the one copy of how the archive's encrypted files are
opened, with no `age` program, and how that program is called to make them. `ccarchive` loads it,
and `ccstore.js` does for every other reader. The capability tools are the honest
exception — they act on the world and may carry pinned dependencies (browser-fetch
drives Chrome via Playwright) or another runtime (`ccpdf` is Swift, `ccapple` is
standard-library Python); each documents its own runtime.

| Instrument      | Verb      | What it does                                                         |
|-----------------|-----------|---------------------------------------------------------------------|
| `ccrepo`        | observe   | Claude Code token & cost totals, grouped/filtered any way (`-g repo,model`, `--branch`, message-grain cost reconciled against ccusage), plus how large sessions' context windows got. Reads the live logs, or ccarchive's mirror (`--from-archive`). |
| `cctranscript`  | observe   | Timestamped transcript of a session — the timestamps the chat UI hides, plus how big its context grew and how many subagents it started vs finished. `--search <term>` asks the other question: which turns, across every session in scope, match a term or a `--regex`. Reads the live logs, or ccarchive's mirror (`--from-archive`). Its output is private transcript content: a shared record reports counts and shapes, never an excerpt, a session id or a path (`man cctranscript`, PRIVACY). |
| `ccclose`       | observe   | The close-out checker. From a fresh read of the repo, GitHub and the session's own transcript, says whether a close left anything owing (worktrees, branches, pushes, PRs, the session record, the board, live claims, the floor at the pushed head, review pointers, workaround-shaped commands, subagents and anything else the session launched still running) and lists every ask, the questions put to the principal, the other repos touched and the other live sessions for the session to answer. Read-only. |
| `cclive`        | observe   | One view of live work across every repo on the machine, for a session to read at open: each repo's `[~]` claims at its newest integration ref, its worktrees and last-commit ages, Claude Code's own registry of running sessions (a session waiting on its person shows as quiet, with how long), the sessions and agents whose transcripts were written recently, keyed to the repo by their own working directory, and the load average. If the registry cannot be read it says so and uses transcript times alone. Says which roots it scanned and what it skipped, and prints its limits every run. `--search <text>` lists instead the board items, in every repo, that hold a text, and says how much it searched and what it could not. Read-only; no network. |
| `ccopen`        | observe   | The session-open twin of `ccclose`, run by the session-open prompt and never by a hook. From a fresh read of the repo, GitHub and `cclive`, says what a session is opening onto and whether anything is owing: the kind of session (atelier, a child with its pin, or a repo without doctrine), sync (dirty files, ahead/behind, after one `git fetch`), live work, an interrupted predecessor's leavings (claims, worktrees, branches, stashes no live session explains), open hand-up PRs, whether the default branch's last finished CI was green, pin currency, the newest session files and the machine (load, memory, swap, heat and disk, read by `ccfleet status --machine`, falling back to its own load reading and saying why if that cannot answer). Ends with one verdict: ready to start, look first, or recover first. Read-only apart from the fetch (`--no-fetch` skips it). |
| `ccarchive`     | preserve  | Durably mirror every raw `.jsonl` transcript into a compressed, append-only archive that outlives Claude Code's cleanup. |
| `ccmail`        | extend    | Open the Gmail attachments the mailbox connector can only *name* — it lists filenames and attachment ids but has no call that returns bytes. Fetches them to disk with its own read-only grant so the ordinary Read tool can open them. `--headers` writes a message's transport headers alone (no body, no subject), to measure a mail route without reading the mail. |
| `ccgrab`        | extend    | Make a public recorded webinar readable. A session cannot watch a video, so it reads the page that plays one, says what it found and what it could not identify, and saves the transcript, chapters and slides. The video only with `--video`. One platform by name (Goldcast on-demand), a generic read for the rest. Public, ungated pages only: a gated page ends the run. |
| `ccpdf`         | extend    | A PDF page renderer built on macOS's own PDFKit, installed as `pdftoppm` — the binary Claude Code's file reader shells out to. Without it, a PDF on disk is still unreadable. |
| `ccapple`       | extend    | Read-only search of the Apple apps' local stores on a Mac — Contacts, Messages, Calendar, Reminders, Notes, Photos and the Home layout, and the WhatsApp desktop app's messages (`ccapple whatsapp`, chat first, with the store's newest message time because the app syncs only while it runs) — which a session otherwise cannot reach, because the apps are GUI-only. Opens each SQLite store read-only and immutable, refuses to run without a filter or with a blank one, caps every search (the cap is the caller's to raise) and says when it cut one, shows where a photo was taken only when asked, strips control characters from what it prints, reports a pending write-ahead log on every store it opens (`--wal` reads it, from a temporary copy that goes when the search ends), never decrypts a locked note and never selects a credential or key column. Standard-library Python. |
| `ccstatusline`  | observe   | A Claude Code status line that shows a bright badge whenever the session is not on the build model (red when it is on the review model), then hands the same payload to ccusage's own status line. Build and review model are set by `ATELIER_BUILD_MODEL` / `ATELIER_REVIEW_MODEL` (default `opus` / `fable`). Wire it as `statusLine.command` in `settings.json`. POSIX shell and `jq`. |
| `atelier-menu`  | extend    | The bare `/atelier` command: a user-level skill that prints every `/atelier:` command the plugin ships, read from the plugin's own front matter at run time so it never goes stale. A plugin's skills are always `/atelier:<name>`, so this one has to live outside the plugin; the installer links it into `~/.claude/skills/atelier`. Standard-library Python. |
| `ccfleet`       | extend    | Runs headless Claude Code sessions across a fleet of repos, each one started inside a worktree whose basename is its repo, so per-repo cost tools bill the repo it was for (an Agent subagent bills its parent's). A load-, memory- and disk-gated driver starts jobs one at a time (`drive`, optionally one per repo at a time), or keeps review passes running from the adopter's own queue (`drain`, which starts nothing until the queue's `ranked` command says the whole queue is ranked and routed; `resume`), with a live ceiling (`<kit_dir>/max`) that a governor moves by itself, between 1 and that maximum (down by one when the machine is strained, up by one when it is calm and the ceiling is what holds a start back, at most once every five minutes; it only withholds starts; `"governor": false` turns it off), a gate that also holds a start while the CPU speed limit is under `min_cpu_speed_pct` (default 70), a stop file that counts only when newer than the driver, one driver per `kit_dir`, and passes detached from the driver's terminal. A drain can also be held to a spend limit: a share of the weekly budget, a reading of the weekly meter, or dollars (`--limit weekly=20%`, `weekly-to=85%`, `usd=50`), kept within or met and then finished (`--at-limit`), never by stopping a running pass, and optionally tapered to a time (`--finish-by`, which works out how many passes must run at once for the meter to reach the limit then); `meter` prints the weekly budget used, from the CLI's own `/usage`. A jobs file's labels must not repeat. Every session is given its id up front, runs with the background-subagent wait ceiling off and under a time limit; an end is clean only on exit 0 with no error flag, a verdict missing from the last turn is read from the session's transcript only on a clean end, a worktree is removed only after a clean verdict and never while it holds unlanded work, and a clean verdict that leaves unlanded work reads as `UNLANDED`, keeping its claim for a resume. The config is the whole grant: no user-level settings load, and a session gets the user-level settings less their allow rules, default mode, extra directories and approving hooks (guards, deny rules and plugins kept), with the user-level `CLAUDE.md` appended to its system prompt. Exit codes: 0 ran, 1 setup failed or not ranked, 2 claim or release refused, 3 reset reached, 4 queue empty, 5 private name or unfilled placeholder, 6 no room under a spend limit, 64 usage. Every estate value (repo list, notes, tiers, the principal's words, reset time) comes from a private JSON config; `ccfleet.example.json` is a fictional one. `plan` reads the review queue and the cost history and starts nothing. `status` is one short reading of a long run for any session, with a config or without: the run, the weekly meter, the computer (CPU speed limit first, with its last hour; GPU use as a figure only) and, where the governor holds the ceiling under the maximum, why and any live process that has gone quiet; a session `ccfleet` did not start passes its own run file. `status --machine` reads only the computer, with the one reading the start gate also takes; `ccopen` takes its machine line from it. `PARTIAL` and `BLOCKED` ends are settled: no claim is released and the next `drive` does not run them again. The user-level `CLAUDE.md` a launch appends is read by the same private-name guard as the prompt (`instructions_guard`, refuse by default); a public repo's session gets the shared part only, with its import lines withheld and the imported files denied for reading. Refuses a public repo's prompt that names a configured private name, even joined by `-` or `_`; `check` names unset placeholders, any permission mode set, and each user-level grant left out and hook kept (`man ccfleet`, THREATS). `/atelier:fleet sweep` and `/atelier:review run` drive it. `--help` is a one-screen digest; `man ccfleet` is the full reference. Standard-library Python. |
| `ccci`          | observe   | Waits for every CI run at a commit and says how they ended, so no session hand-rolls the loop. `ccci wait [REV]` resolves the revision to the FULL SHA itself (`gh run list --commit` matches only a full one and returns `[]` for a short one, which reads as "not started"), polls until each run has completed, and ends on its own clock (macOS has no `timeout`). Exit: 0 all runs passed (success, skipped, neutral), 1 a run failed or was cancelled (a cancelled run is not a pass), 2 no run exists for the commit, 3 usage, git or gh error, 124 the timeout passed with runs still going. Plain Python, `gh` through `$CCCI_GH` for tests. |
| `cclimitwatch` | extend    | Wakes the sessions a usage limit stopped, once the budget is back. A session whose transcript ends on the `rate_limit` API error cannot notice the reset itself, so this is plain Python, not a Claude session: one foreground process that checks, then sleeps (`watch --every <minutes>`), started and stopped by hand (Ctrl-C or `cclimitwatch stop`), and it installs no launchd, login, background, cron or systemd item. No stop found: nothing is called. Otherwise one tool-less `claude -p` probe; refused means wait. Budget back: one headless relay whose only tools are `ListAgents`, `SendMessage` and `ToolSearch` messages each stopped session still live, once per stop (a state file); a session that has exited is reported, never messaged, since resuming a headless pass is `ccfleet resume`'s. The wake message is configurable (`--message`, or `message.txt` in its state dir). `once` and `status` for one check or a look. Standard-library Python. |
| `browser-fetch` | extend    | A browser (fresh headless, or the operator's own Chrome) when `WebFetch`/curl are blocked. MCP server; see its own README. |

The Node CLIs are converging on a concise `-h`/`--help` digest plus a fuller
`man <tool>` page — the two-register convention in
[`build/REPO-STANDARD.md`](../docs/build/REPO-STANDARD.md) (`--help` = one-screen
reminder; `man` = plain-language reference with `FILES`/`EXAMPLES`/`NOTES`).
`ccarchive` is the worked example (`man/ccarchive.1`); every other command has its page
in `man/` too, except `ccstatusline` and the `pdftoppm` that `ccpdf` installs. `browser-fetch` is an MCP server
with its own `instruments/browser-fetch/README.md`.

## Flag vocabulary across the cc-tools

A flag that means the same thing in more than one tool uses the **same word**,
judged from a user who moves between them. Verified 2026-07-23 by reading all
three `--help` texts, man pages and argument parsers end to end — the tools
were already consistent; this table is the standing reference so they stay
that way. Re-verified 2026-08-09, when `cctranscript --search` landed and moved
three of the rows below. `ccclose` took a column on 2026-10-16. It shares only
`--json` and `-h`; each dash in its column says why the operation is absent. `ccapple` took a column on 2026-11-01: it shares
`--since`/`--until` (and takes the compact `YYYYMMDD` spelling so the word means one
thing), `--json` and `-h`; its result cap is `--limit`, as in `ccmail --search`.
`cclive` took a column on 2026-11-09. It shares only `--json` and `-h`; its `--root` is a
repeatable search root, the word `tools/pins.py` uses for it. Its `--search <text>` (2026-12-27)
is the word `cctranscript` and `ccmail` use, over every repo's board.
`ccopen` took a column on 2026-11-22. It shares `--json` and `-h`, and takes `--root <dir>` as
`ccclose` does; `--no-fetch` is its own, naming the one write it makes.
`ccci` (2026-12-06) shares only `--json`, `-h` and `-R`/`-C` (`-R` is `gh`'s own word for the
repo, `-C` is `git`'s for the directory), so it takes no column; its wait is bounded by
`--timeout <seconds>`, which no other tool has.
`cclimitwatch` (2026-12-01) shares only `--json` and `-h`, so it takes no column; its window is
`--since-days <n>`, a span back from now, not a `--since` date, so it does not borrow that word.
`ccgrab` (2026-12-14) takes no column: it shares `--json` and `-h`, and `--dest` and
`--allow-repo-dest` with the meaning `ccmail` gives them (where the files land).

| Flag | Meaning | `ccarchive` | `cctranscript` | `ccrepo` | `ccclose` | `ccapple` | `cclive` | `ccopen` |
|------|---------|:-----------:|:---------------:|:--------:|:---------:|:---------:|:--------:|:--------:|
| `--dest <dir>` | Where the archive lives (default iCloud Drive, or `$CCARCHIVE_DEST`) | write target | read target (implies `--from-archive`) | read target (implies `--from-archive`) | — | — (it reads the Apple apps' fixed store locations; `--db <path>` overrides one store) | — (it reads the live store only) | — (it reads the live repo and store) |
| `--from-archive` | Read `ccarchive`'s mirror instead of the live logs | — (it *is* the archive) | ✅ | ✅ | — (a session being closed is live) | — (it reads the live Apple stores; there is no mirror) | — (a live view reads the live store) | — (a session being opened is live) |
| `--materialise` | Also read an iCloud-evicted (dataless) file, faulting its bytes back | ✅ (`--verify`/`--audit`/`--encrypt-archive`/`--decrypt-archive`) | ✅ (`--search`) | ✅ | — | — (it opens databases only, never an evicted file's bytes) | — (it reads a bounded tail of fresh files; an evicted file is never fresh) | — |
| `--since` / `--until` | Bound to a local date range (`YYYYMMDD`), judged on each message's own timestamp | — | ✅ (`--search`) | ✅ | — (its window is the session's own) | ✅ (local days, `--until` inclusive; `YYYY-MM-DD` or `YYYYMMDD`) | — (`--fresh <minutes>` sets the live bound) | — (it reads now, not a range) |
| `--top <n>` | Keep only the first n rows per level, after ordering | — | ✅ (`--search`) | ✅ | — (lists are capped at 25, the cut counted) | — (`--limit <n>` caps a filtered search's results, the word `ccmail --search` uses) | — (lists cap at five per repo, the cut counted; `--all` lifts it) | — (lists cap at five per kind, the cut counted) |
| `--json` | Machine-readable output; never styled | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| `--repo` | The repo dimension | — | `--repo <name>` selects one repo to read | `--repo <list>` filters/groups (comma = OR, `!` excludes, `*` globs) | — (`--root <dir>` names the checkout to check, as the `tools/` scanners spell it) | — (no repo dimension) | — (`--root <dir>` is a repeatable search root, as `tools/pins.py` spells it) | — (`--root <dir>` names the checkout, as `ccclose` spells it) |
| `-h`, `--help` | One-screen usage summary | ✅ | ✅ | ✅ | ✅ | ✅ (per subcommand) | ✅ | ✅ |

**Note — `--materialise` is the worked example, and it now has a second act.**
Until 2026-08-09 this note explained why `cctranscript` carried **no**
`--materialise`, and the reason was the operation, not the vocabulary:
`ccarchive` and `ccrepo` both read *every* file in the archive on an ordinary
run (a full verify/audit; a full cost total), so an evicted mirror is a
bulk-download risk worth a skip-by-default/opt-in-override pair, whereas
`cctranscript` read no file in bulk. `--list` only peeks each candidate for its
first prompt and skips an evicted one outright (nothing to materialise for a
listing), and rendering one chosen session already faults an evicted mirror back
deliberately, with no skip step to override.

Then `--search` arrived, and a search **is** the bulk read: it sweeps every
candidate log the scoping flags admit. So the operation appeared and the word
followed it — `cctranscript --search` skips an evicted mirror by default, counts
the skip in its summary, and `--materialise` reads it, with exactly the meaning
the two siblings give the flag. `--since`/`--until` and `--top` joined the table
in the same change and for the same reason: narrowing a *set* before sweeping it,
and truncating a ranked list, are `ccrepo`'s operations, and until there was a
set to narrow neither word had anything to mean here.

The example is more useful for having moved than it was as a fixed asymmetry.
The rule was never "these three tools happen to differ"; it was "the flag
follows the operation", which predicts both the absence *and* its end.

**Standing rule (flags-follow-operation — ratified by Mike 2026-07-23):**
vocabulary is uniform *whenever the operation is shared* — same word, same
meaning, no exceptions. But a flag is added to a tool only when that tool
actually performs the operation it names; it is never added to a tool for
symmetry's sake alone. `--materialise` above is the worked example in both
directions: bolting the flag onto `cctranscript` while it had no bulk read would
have implied a control that didn't exist, which is worse than an honest gap —
and withholding it once `--search` shipped would have been the same failure
mirrored, a real operation left unnamed. The alternative — force every
shared-sounding flag onto every tool regardless of whether the operation exists
— was considered and rejected: it optimises for a surface-level checklist over
telling the truth about what each tool does, and this codebase's own convention
(e.g. `ccarchive` itself carries no `--from-archive`, since it *is* the archive)
already leans this way.

## Install (and on a new machine)

These aren't run from this folder directly — instead each is symlinked into
`~/.local/bin` (which is on `PATH`). The installer is idempotent; re-run it
after adding an instrument or on a fresh laptop:

```sh
./instruments/install
```

It symlinks each CLI into `~/.local/bin` and each `man/*.1` page into
`~/.local/share/man/man1` (auto-found by `man` because `~/.local/bin` is on
`PATH`), so `man ccarchive` works after install. It also links `atelier-menu/`
into `~/.claude/skills/atelier`, which gives the bare `/atelier` menu command.

With names it links only those (`./instruments/install ccrepo cctranscript`), each
with its man page; `atelier-menu` is a name too. `./instruments/install --remove`
takes out every link that points into this clone, or only the ones named, and
leaves everything else. It never replaces a real file, or a working link to
somewhere else: it says `skip` and why. If `~/.local/bin` isn't on your `PATH`, it
prints the one line to add to your shell's start-up file.

### What each one needs

*Core* is what a session uses to open and close; the rest are picked one by one
([`ADOPT.md`](../ADOPT.md) step 5). `node` means a current version (CI runs 20);
`python3` means 3.9 or later. On 2026-12-14 every linked command was started on a
Mac, in a home folder holding nothing but a clone, and none needed a name, path or
account of the author's. Not tried that way: the `ccpdf` and `browser-fetch` setups,
`ccmail`'s sign-in, and anything that starts a paid session. *Linux* means the tool's
tests pass there in CI, not that someone works with it there.

| Instrument | Tier | Needs | Where | Know before you choose it |
|---|---|---|---|---|
| `ccopen` | core | `node`, `git`; `python3` for pins and the machine line; `gh` for pull requests and CI | macOS, Linux | Without `gh` it says those lines could not be read. |
| `ccclose` | core | as `ccopen` | macOS, Linux | |
| `cclive` | core | `node`, `git` | macOS, Linux | It looks at the repos in the folder the clone sits in, or the folders in `CCLIVE_ROOTS`. The clone itself is one of them, so the author's own claimed work is listed under `atelier`: ignore those lines. |
| `atelier-menu` | core | `python3` | macOS, Linux | A skill, not a command on `PATH`. |
| `ccrepo` | optional | `node`; `ccusage` (`npx ccusage` or installed) for its cross-check, or `--no-reconcile` | macOS, Linux | Shows New Zealand dollars unless told: `--fx usd`. Any other currency fetches the day's rate from open.er-api.com. |
| `cctranscript` | optional | `node` | macOS, Linux | Its output is private conversation. |
| `ccarchive` | optional | `node` | macOS, Linux | Writes to iCloud Drive unless `--dest` or `CCARCHIVE_DEST` says where. On Linux, always say where: the default is a Mac folder. |
| `ccstatusline` | optional | `jq`; `ccusage` for the part after the badge | macOS, Linux | `ATELIER_BUILD_MODEL` and `ATELIER_REVIEW_MODEL` name your models (`opus` and `fable` unless set). |
| `ccci` | optional | `python3`, `git`, `gh` signed in | macOS, Linux | |
| `ccgrab` | optional | `node` | macOS, Linux | Fetches the web page you name. |
| `ccmail` | optional | `node`, and a Google sign-in of your own | macOS for the sign-in, kept in its keychain | Reads your Gmail, read-only. Needs a Google Cloud client you create. |
| `ccapple` | optional | `python3`, and Full Disk Access for the terminal | macOS only | Reads your Messages, Contacts and the like. |
| `ccpdf` | optional | `swiftc` (Xcode command-line tools) | macOS only | Built by its own `setup`. On Linux, install `poppler-utils` instead. |
| `browser-fetch` | optional | `python3`, and a download of three browsers | macOS; untried on Linux | Built by its own `setup`, then registered by hand as an MCP server in `~/.claude.json`. |
| `ccfleet` | optional | `python3`, `git`, the `claude` command; `gh` when a repo's visibility is not in its config | macOS, Linux | For someone running many repos. Does nothing without a config you write. Starts paid sessions. |
| `cclimitwatch` | optional | `python3`, the `claude` command | macOS, Linux | Runs until you stop it. Starts small paid sessions. |

`browser-fetch` installs differently — it's an MCP server, not a `~/.local/bin`
CLI. Run `instruments/browser-fetch/setup` (builds a venv + Chromium, prints the
`~/.claude.json` registration Claude Code reads at start).

`ccpdf` also has its own `setup`, because it is compiled and because it installs
under a name that is **not its own**: `pdftoppm`. That is not a liberty — Claude
Code's file reader looks up exactly that binary to turn PDF pages into images, so
a renderer answering to any other name closes nothing. `instruments/ccpdf/setup`
builds it with `swiftc` against macOS's own PDFKit (no dependency, no package
manager), **refuses to shadow a real poppler** if one is present, and proves the
binary renders before installing it. `rm ~/.local/bin/pdftoppm` uninstalls. After
that first install, `instruments/install` keeps it current: it rebuilds the renderer
(through `setup`) when `pdfrender.swift` is newer than the installed binary, and only
then, and only if the file under `~/.local/bin` is this renderer and not a link or a
real poppler.

`ccapple` needs no build step but one macOS permission: the terminal (or the editor
hosting it) must hold **Full Disk Access** (System Settings → Privacy & Security),
or macOS will refuse to let it open the Apple apps' stores (and WhatsApp's, which sit in a group container under the same grant). `ccapple status`
reports which stores open and, for any that do not, why. It only ever reads.

`ccarchive` needs no extra step: it is run by hand, and installs no schedule unless
you ask (`ccarchive --install-schedule` sets up a daily calendar schedule: launchd on
macOS, a systemd user timer on Linux; see its man page). After `install` puts it on
`PATH`, a new machine is ready to archive.

`ccmail` may need one, and it is the only instrument whose extra step needs a
*person*: where the delegation route is not configured, `ccmail --auth` mints a
read-only Gmail grant, which takes a terminal and a browser once per machine.
Where it is configured, `--auth` sets up nothing and says what the route needs.
`ccmail --status` reports which routes are live. Until one is,
`ccmail` says so and exits non-zero rather than failing obscurely — see
[ccmail — reading the attachments, not just their names](#ccmail--reading-the-attachments-not-just-their-names)
below.

## What belongs here (and what doesn't)

The boundary is purpose, not runtime: an instrument earns a place here only if
its value is *the Claude teammateship* — costing it, observing it, steering it.
General machine/infra utilities (macOS, TrueNAS, networking) that you or Claude
merely *use* from time to time do **not** belong here — they live with the estate
they serve. `docs/decisions/0006-instruments-in-atelier.md` records that line.

## ccrepo grouping, filters & the cost engine

`ccrepo -h` groups its surface into six named sections — **SELECT** (filters,
including `--since`/`--until`/`--context`), **SHAPE** (`-g`, `--sort`,
`--top`, `--flat`), **OUTPUT** (`--json`, `--csv`, `--fx`, `--rate`),
**SOURCE** (`--from-archive`, `--dest`, `--materialise`, `--no-rollup`),
**PRICING** (`--no-billing`, `--no-reconcile`), and **META** (`-z`, `-h`) —
rather than one flat list, once ROADMAP v3 added enough flags that a flat list
stopped scanning fast. `man ccrepo` stays the long form.

**Grouping** is an ordered dimension list — `-g repo,model` nests model under
repo, `-g model,repo` inverts it, `-g month` totals per month, `-g total` is one
grand total. Dimensions: `repo · session · model · branch · kind · entrypoint ·
cc-version · agent · year · month · week · day · hour`. Default is `-g repo`,
cost-desc. `-g session` keys on the full UUID and *shows* an eight-character
prefix — the same prefix `--session` takes; `--json`/`--csv` keep the whole id,
because a truncated id you can't look up is worse than a wide one you can.
The reader is a tree by default (`Sessions` is a *distinct* count at every level);
`--flat` gives one column per level, `--json`/`--csv` give one tidy record per
leaf (each dimension a named field, a `meta` block up top).

**Filters** mirror that exact vocabulary — `--repo`, `--model`, `--branch`,
`--kind`, `--entrypoint`, `--cc-version`, `--agent`, `--session`, plus
`--since`/`--until`. Comma = OR within a dimension, leading `!` excludes, `*`
globs; sessions match by UUID prefix.

**`--sort` overrides the per-dimension defaults** (time chronological, else
cost-desc), **one spec per `-g` level**, comma-separated and positional —
`--sort cost,name` means *level 1 by cost, level 2 by name*, not "sort by cost
then name" (decided 2026-07-26; that reading stays off the table). A single
value still broadcasts to every level. **Within one level**, chain keys with
`+` to break ties: `--sort 'cost+name'` sorts by cost, then alphabetically
among equal costs; `+` was picked because `,` already means "next level" and
`:` already means "direction" — the one separator left. `--top <n>` then caps
each level to its first `n` rows *after* sorting, applied recursively (under
`-g repo,model --top 5` each level, not just the leaves, keeps 5) — a group's
own subtotal still covers everything in it regardless, and the grand `TOTAL`
row always reflects the full, untruncated data; only the *listed* child rows
shrink. Exists because `-g session` alone can emit several hundred rows.

**`--context <range>` is the one filter whose grain isn't the message.**
Context (§ below) is a per-*session* peak, so `--context 100k-500k` selects
**sessions** whose peak landed in that band and admits *every* message of a
matching session — never a per-message test, which would be near-meaningless
(a session ramps through every band below its peak, so a message-grain filter
would match almost every session at almost every band). `k`/`m` suffixes;
open either end (`--context 400k-`, `--context -100k`). Pairs with `-g
session`: `-g session --context 500k-` is "which sessions blew past 500k", a
question that otherwise needs an ad-hoc script. A malformed range (no dash, no
bound on either side, or min > max) is a hard error, never a silent
match-everything.

**Cost is computed here, per message**, from a local list-price table across five
token classes — input, output, cache read, and the 5m/1h cache-*write* split
(they price differently). branch/kind/version/hour vary *within* a session, so
this message grain is what lets ccrepo group by them; the price table lives at
the top of the script, overridable at `~/.claude/ccrepo-pricing.json`.

A price is **effective from a date to a date**. An entry is either a bare number
(that price, always) or a list of `{from, to, base}` intervals — ISO dates, UTC,
both ends inclusive, either end omitted for open-ended. Each message is priced at
the rate in force when it was *sent*, so a rate change no longer rewrites
history. A timestamp inside no interval is **unpriced** — $0 and flagged, exactly
as an unknown model is, never snapped to the nearest interval; the footnote names
which of the two gaps it is, because one needs a price added and the other needs
an interval widened.

**Reconciliation** keeps that honest: every run cross-checks ccrepo's own total
against `ccusage session` and prints the drift (`Δ` in $ and %, largest
per-model). A small drift is expected (token-counting edge cases); a large one
means the price table has gone stale — the guard says so instead of lying
quietly. `--no-reconcile` skips the ccusage call.

**Context med/max** answers the question the token columns don't: not how much a
group *consumed* but how *large its windows got*. Context at one request is
everything sent — input + cache create + cache read, the cached prefix included,
output excluded — the same definition `cctranscript` reports per session. It is
the one metric here that's **never summed**: every message carries the session's
whole cached prefix, so a "total context" would be that window counted over and
over. Each session contributes its *peak*, and the column shows the **median**
(what a typical session weighs) beside the **max** (the worst one). Both, because
either alone misreads — a repo sitting at 110k that once hit 578k reads dangerous
on max, calm on median; the pair says *usually fine, once wasn't*. There's no
percentage-of-window: the logs name the model but not its window size, and the
200k and 1M variants log identically, so a share figure would be a guess.

**The machine-readable forms are wider than the table, on purpose** — a terminal
column is width-bound and a data file isn't, so everything computed ships in
`--json`/`--csv` even where no column fits it: the full context distribution
(`contextMin/P25/Median/P75/P90/Max/Mean`, where the table shows two of the
seven — `contextP90` is what separates a lone outlier from a fat tail), and,
under a billing config, the `coveredTokens`/`uncoveredCost` split that `Actual`
is derived from, so the apportionment can be re-derived rather than trusted. The
grand total rides in `meta.total`, not as a row: leaf records stay subtotal-free,
and peaks genuinely can't be re-aggregated from leaves once a session is split
across groups.

## ccrepo billing model — Actual vs Est

ccrepo's Cost column is an **API-equivalent estimate** (list prices, reconciled
against ccusage) — "a gauge, not your bill". A subscription-plan user's *actual*
spend diverges
sharply, and the general shape is **hybrid**: a flat plan covering some models
plus per-token billing for the rest or for overage. When a billing config is
present, ccrepo shows both numbers side by side — **Est (API)** and
**Actual** — and `--json` carries `actual` on every repo/model/day plus a
top-level `billing` block. `--no-billing` forces estimate-only for a run.

- **Home:** `~/.claude/ccrepo-billing.json` — machine-local like leakscan's term
  list, **never in a repo** (a person's plan and spend are personal data).
  Absent file ⇒ ccrepo behaves exactly as before (estimate only); no new
  requirement on anyone else's machine. A malformed file is ignored with a
  warning, never fatal.
- **Shape** (all fields optional beyond `plan.monthlyCost`):

  ```json
  {
    "currency": "USD",
    "plan": {
      "name": "Max 20x",
      "monthlyCost": 200,
      "covers": ["opus", "sonnet", "haiku", "fable"]
    },
    "perTokenModels": ["some-uncovered-model"],
    "spend": {
      "mode": "usage",
      "periods": { "2026-06": 200.00, "2026-07": 214.50 }
    },
    "notes": "covers[] matches model-family prefixes after claude- is stripped"
  }
  ```

- **Semantics:** `covers[]` entries match a model family by prefix after
  `claude-` is stripped (`opus` matches `opus-4-8`); `perTokenModels` carves a
  specific model back out of an otherwise-covered family. Tokens on covered
  models cost **$0 marginal** — the flat plan fee is a sunk monthly cost,
  apportioned across repos by each repo's share of covered tokens (if nothing in
  range ran on a covered model, it falls back to total-token share so a fee you
  really paid is still reflected). Tokens on uncovered models keep the API-rate
  estimate as their actual. **Actual = apportioned plan share + uncovered
  per-token spend.**
- **Actual is worked out month by month (210/770).** Each calendar month in
  range (local time) has an outlay: the figure in `spend.periods` for that month
  where there is one, else that month's plan fee, which is an **assumed**
  figure. Each month's outlay is split by that month's usage in scope (covered-
  token share, or total-token share in a month with no covered usage) and the
  months are summed, so the TOTAL Actual row is `Σ month outlays + all uncovered
  spend`, not one month's fee. Under the table, always: `Actual basis, by month:
  N invoiced, M assumed at the plan fee, K pro rata; API-credit per-token …`. A
  figure that rests on an assumed month carries a `*`, and the months are named
  on the next line with their share of the total.
- **A plan change inside the range**: `plan.feeHistory`, a list of
  `{ "from": "2026-04", "to": "2026-09", "monthlyCost": 100 }` entries (`YYYY-MM`,
  both inclusive, either optional). A month takes the matching entry that starts
  latest; a month none names takes `plan.monthlyCost`. Without it every month is
  assumed at `plan.monthlyCost`, as before. A prorated upgrade credit is an
  invoice: put the month's real figure in `spend.periods`.
- **A month `--since`/`--until` cuts** is counted pro rata by calendar day
  (invoice or fee: 16 of 31 days is 16/31) and listed under the table. A month
  that is short only because the logs start or stop inside it counts whole: the
  fee covered the whole month, and ccrepo cannot see that the logs are short.
  Billing cycles that are not calendar months are not modelled.
- **Spend outside the plan** (`apiCredit`; API credit, the Agent SDK lane, batch
  passes) is named in the config; nothing is moved off the plan unless named:

  ```json
  "apiCredit": {
    "credentials": ["<value of a log's api-request-route credential>"],
    "sessions":    ["0a1b2c3d"],
    "periods": [{ "from": "2026-11-16", "to": "2026-11-20",
                  "models": ["fable"], "entrypoints": ["sdk-py"] }]
  }
  ```

  A named session stops being plan-covered and its tokens are priced at list
  price as spend (`apiCreditCost`, inside `uncoveredCost`). *What the logs say:*
  since about Claude Code 2.1.34x a log carries an `api-request-route` record
  `{ provider, credential }` and a `session-owner` record (`via`). Only `login`
  (and `unrecorded`, which is no answer) has been seen; the value an API-key
  session writes is not, so ccrepo reads the record but moves nothing on it
  unless `credentials` names the value. Older sessions and the Agent SDK lane
  record nothing. `meta.actualBasis.routesSeen` counts what is recorded. Still
  missing, and for the lane's owner to write: a per-session ledger of sessions
  billed to credit (id, start, end) that `apiCredit.sessions` or `periods` can be
  fed from. Credit's own draw (console purchases, extra usage) is not in any log.
- **Basis for splitting the fee** is unchanged: covered tokens, or all tokens.
  Whether a plan meters raw tokens or API-equivalent cost is unverified; the
  logs hold hourly `usageReport` meter readings (whole percentages, since
  2026-12-06) but no per-message meter, too coarse to tell the two apart. The
  evidence wanted is in 210/770.
### Actual spend vs the estimate

The `Actual` column reprices usage under the plan, but on its own it doesn't
answer the money question Mike actually asks: over the range, is **what I
genuinely pay** more or less than the API list price would have been? An optional
`spend` block supplies the genuine outlay and ccrepo reconciles it against its own
estimate — the **money-side analog of the ccusage cross-check** — in a footnote
that's a peer of the ccusage one:

```
  Actual spend vs estimate: $200.00 billed (Max 5x, $100.00/mo × 2 mo) vs $50.00 API-list-price estimate — Δ +$150.00 (+300.00%) over 2 month(s).
```

- **`spend.mode`** (default `plan`):
  - `plan` — billed = Σ the months' outlays (invoice where `spend.periods` has
    one, else that month's fee, pro rata for a cut month) **+ uncovered per-token
    spend**. With no invoices and one fee this is `months × fee`, as before.
    Works with any existing config — no new keys needed.
  - `usage` — billed = Σ of an invoiced/metered figure you record per month in
    `spend.periods` (`{ "YYYY-MM": amount }`, in `currency`). This is exact for a
    metered bill or a tier change mid-range. A month with **no** recorded figure
    is a stated gap (`⚠ … partial`), never smeared into the delta (the Actual
    column prices it at the assumed fee and marks it `*`).
- **Scope:** like the ccusage cross-check, the comparison runs over the whole
  **date-comparable** scope, not a dimension-filtered slice — the subscription fee
  is global, so a per-repo estimate against the whole plan fee would be
  apples-to-oranges. `--json`/`--csv` carry it under `meta.spendReconciliation`
  with the same inputs the footnote shows (observable-by-design).
- **Backwards compatible:** no `spend` block ⇒ plan mode with no periods, so a
  pre-existing billing config gets the plan-mode comparison for free.
- **Degrades honestly, never fabricates:** a range the config can't answer for
  (`usage` mode with no matching invoice, or no usage at all) prints
  `Actual spend vs estimate: unavailable — <reason>`, not a guessed figure.

- **Honest limits, stated up front:** there is no API for "what you actually
  paid" — this is a user-maintained model, only as true as its config. In `plan`
  mode the billed figure assumes the plan was live for every month with usage in
  range; a month you didn't hold the plan needs `usage` mode with the real
  invoices. Plan *limits/overage thresholds* are deliberately out of scope
  (modelling when a plan tips into overage needs rate-limit data the logs don't
  carry) — that gap stays a stated footnote, not silently absorbed.

## cctranscript's header line — and what a missing figure prints as

Under the session title sits one dense summary line, read left to right:
turn counts (your prompts counted apart from mid-turn messages and from
**harness** text — task notifications and other records the harness wrote, which
take an exchange number but are never counted as yours; a task
notification that arrived as an attachment record reads as harness too but
takes no number, so no existing ref moves), then **agents started ·
finished**, then the context peak, then the clock span. It is designed to be read by **comparing two sessions side by side**,
which fixes one rule: the *field set* never varies between runs. Every field
prints even when it is zero, the **mid-turn**, **harness** and **queued not
shown** chips included. The last counts queued-message records that became no
turn, so a change in their shape shows as a number. (Until 2026-11-09 the first
two printed only when the session held at least one; `160/880` HC11 ended the
exception.) The one field that can still be absent is
the context size, because a log with no usage records leaves it *unknown*, and
`0` would misreport that.

**Agents started vs finished** is a deliberate pair. *Started* counts the spawn
tool calls (`Agent`, legacy `Task`) — a ceiling, since a skipped or stopped spawn
still counts. *Finished* counts the per-agent logs in the session's sibling
`<uuid>/subagents/` directory, one per agent that actually ran. The gap is where
a spawn that never became a run shows up. Neither bounds the other: a nested
spawn (an agent spawning its own agent) logs into the same directory while
*started* sees only the principal's calls, so finished can legitimately run
ahead, and the figures are left unclamped rather than hide that. Both figures
survive `--from-archive` — ccarchive captures every `.jsonl` at any depth and
mirrors it at the same relative path, so the per-agent logs are in the archive
too. The count keys on those **logs**, not on the directory's contents: a log is
the evidence that a run happened, and the `.meta.json` sidecar beside it records
what the agent *was*, never whether it ran. (Since 2026-08-09 ccarchive captures
those sidecars too, under its own `subagent-meta` class — which changes what the
archive holds, not what the count may be read off.)

**Where the two rules meet.** A zero the log *proves* is a fact worth printing;
a figure the log never recorded is *unknown*, and printing that as zero would be
a claim the evidence doesn't support. Against that sits the stable-field-set
rule above. They are reconciled by splitting set from value: both agent chips
print on **every** run, and where no per-agent store is reachable the second one
reads `finished unknown` rather than dropping out — the chip holds its position
and the *value* carries the honesty. `--json` gives `agents.finished: null` with
`agents.finishedKnown: false`, so unknown is distinguishable from a zero and the
key is never simply absent. A zero still prints wherever it is proved: no spawn
call in the log means no agent can have run. The context figure is the case with
*no* fixed pair to keep aligned, so it simply omits itself when a log carries no
usage records — the opposite treatment, for the opposite reason.

## ccclose — the close-out, read fresh

`RECORD.md`'s close declaration says a session declares the close only when the
tidy-up is done, and that "nothing is owed" must carry its evidence. `ccclose`
is that evidence, read from the repo, from GitHub through `gh`, and from the
session's own transcript, never from the session's memory. It prints the
session id, transcript and window, sixteen checks in a fixed order (✅ pass ·
❌ fail · ⚠️ partial or unknown · ➖ not applicable, with the reason), the
four listings (every prompt the principal gave under *Asked in this session —
answer each*, the questions put to him, the other repos the session touched with
the same checks run there, and the other live sessions), a verdict line and the
identifiers block. It exits 0 only when no check fails, here or in another repo.

Two things it says on every run, because they bound what it can prove.
**Attribution is a heuristic:** "this session's" work is what is dated inside
the transcript's window on this repo, so sessions that overlapped can be
credited with each other's work. **The asks are a keyword match:** it lists, it
does not judge. Repo conventions (session log, board, review paths) are
detected, so it runs in any repo and a check whose input is absent says "not
applicable" rather than pass. It is read-only: no commit, no clean-up, and no fetch in
the repo it checks (its pin check fetches in the atelier checkout).
Its launched-work check (15, `210/460`) fails closed on what it can read: a live process carrying the
session's id, a background command no notification ended, a detached launch
(`nohup`, `&`, `setsid`, `tmux`, `launchctl`, ...) nothing shows finished, and
harness-started work (`Workflow`, `Monitor`, `RemoteTrigger`) are blockers, and a
schedule only warns. It reads the process table (`$CCCLOSE_PS` is the test seam); a
table it cannot read is a warning that says so, and the close can still exit 0.
Its startup-item check (17, `210/670`) names each login, startup, background or cron
item the session or its subagents installed (`launchctl`, a plist in `LaunchAgents`,
`crontab`, `systemctl enable`, `at`, a login item) and did not remove: that fails until
the principal has answered a question about it, then warns with his answer quoted. A
changed shell start-up file warns. It reads commands, not the machine, so a script
whose body does the installing is missed, and it says so.
Both it and `ccopen` read open PRs to the end of the list, or say it was cut at 1000,
and a board file too large to read is named rather than skipped (`350/020`).
`gh` is optional (those checks read unknown without it, and say whether it is
missing, signed out or too slow to answer), and `python3 -B` runs the board's own
`--check`, the repo's copy first, so checking a repo runs its code. Its identifiers block (`--identifiers`, and the tail of a
plain run) credits a commit as fact only when a `git commit` command of the
session or its subagents made it: the command's subject, repo, result (not an
error) and time must all fit the commit, one command to one commit, and a
commit command only quoted in a heredoc or an echo runs nothing (a message read
with `-F path` counts when the session wrote that file itself, by Write or
heredoc, at a path that resolves), or it is the squash merge of a PR the session
merged. The rest of the window is printed as *unconfirmed*; squash merges the
session ran no numbered merge for are *left out*, a heuristic the block says is
one; a worker dispatched as its own session has its own transcript, which is not
read, so its commits print as unconfirmed. A `⏳` review item is read from an
item's state line only. The design of record is `ccclose.design.md`; the full
reference is `man ccclose`.

## ccopen — the session-open reads, run as code

`ccopen` is `ccclose`'s twin for the other end of a session. `CLAUDE.md`'s read
order, the session-open prompt's anchor and its live-session and interruption
lines, and `CONCURRENCY.md`'s recovery sweep are prose, and a session that
narrates them from habit can skip one without anyone seeing. `ccopen` runs them
from a fresh read of the repo, `gh` and `cclive`, and prints eleven reads in a
fixed order (✅ ready · ⚠️ look · ❌ recover first · ➖ not applicable, with the
reason) then one verdict line: *ready to start*, *look first*, or *recover
first*. It exits 1 only on a recover-first.

**It is a command the session-open prompt runs, never a hook.** The principal
uses the prompt only when he thinks it useful, and some sessions purposely leave
some of its commands out, so a session opened without the prompt never runs it.

The reads: the kind of session (atelier itself, a child with its pin, a repo
without doctrine and the queue file it names, or no repo); sync (dirty files,
ahead/behind after a `git fetch`: a dirty tree says to take a worktree and never
autostash); live work (`cclive`'s read of this repo, the calling session left
out); an interrupted predecessor (dated claims, worktrees, branches and stash
entries no live session explains, which is the sweep run on every open); open
hand-up PRs (❌ in atelier itself, where landing them is the first act); published
CI (the default branch's last finished run of each workflow, a cancelled run looked
past, ❌ and dated when red); pin
currency (`ccclose` check 14's own read); the newest three session files by
name; machine load and memory (read by `ccfleet status --machine`, with its own load reading if that cannot answer); the asks waiting on the principal; and how far the checkout this repo's hook runs its scanners from is behind its own `origin/main`, with the command to update it (a warning that never enters the verdict). What it cannot read prints unknown, never a pass, and "no live session
matched" is never proof of none, which the line and the man page say. Read-only
apart from the fetch it announces (`--no-fetch` skips it, and the pin is then
measured offline); the test seams are `ccclose`'s (`$CCCLOSE_GH`,
`$CCCLOSE_ATELIER`). A cold reviewer does not run it: the session log is barred
(`REVIEW.md` rule 2). The design of record is `ccopen.design.md`; the full
reference is `man ccopen`.

## ccarchive — keeping transcripts past Claude Code's cleanup

Claude Code deletes session logs older than `cleanupPeriodDays` (default 30). The
raw `.jsonl` under `~/.claude/projects/` *is* the complete word-for-word record —
every timestamp, model, token count, tool call and thinking block — so losing it
loses history the chat UI can't reconstruct. `ccarchive` mirrors every `.jsonl`
(sessions **and** nested subagent logs) into a compressed archive that outlives
that cleanup:

- **Incremental gzip mirror**, not one monolithic tarball: each
  `<rel>/<name>.jsonl` becomes `<dest>/<rel>/<name>.jsonl.gz`. Each session stays
  individually readable (gunzip, then `cctranscript <path>`; or `zgrep`), and only
  sessions changed since the last run are recompressed — cheap to run often and
  light on a synced dest (only new/updated files upload). ~2.8× smaller than raw.
- **Append-only by contract:** it never deletes from the archive. When Claude
  Code's cleanup removes a source log, the archived copy stays — that is the point.
  It doesn't parse the `.jsonl`, it preserves the bytes, so it's immune to schema
  drift (unlike the observers below). Append-only is not overwrite-proof, so what
  counts as a legitimate change is decided by **two kinds of data** (the mapping
  is in one place in the code and in the man page's CAPTURE section):
  **append-only records** — transcripts and subagent logs, the prompt history,
  tool-result sidecars — only ever grow at the end, and a live file that does
  anything else (shrinks, or is rewritten in place) is an **anomaly**: the archived
  mirror is *never* overwritten, the changed live version is kept aside under
  `<dest>/_anomalies/`, signed, and the run says so and exits 1 (`--force` is the
  deliberate resolution: the live version becomes current and the previous mirror
  is kept as a dated version). **Living documents** — memory notes and subagent
  `.meta.json` sidecars — are edited over time, so a change that is not a pure
  addition keeps the previous mirror as a dated version under `<dest>/_versions/`
  (a rename, never a read, so an offloaded mirror works), the new one becomes
  current, and the run exits 0 and counts the versions kept. "Pure append" is
  tested without reading the mirror: the live file is at least the recorded length
  and the sha256 of its first recorded-length bytes equals the signed entry's.
  `--restore` restores the current version only. A second guard catches a source
  yielding **zero transcripts** against a non-empty
  manifest: it exits non-zero instead of logging success while the archive quietly
  stops growing (the live dir moved). A dest inside a git work tree is
  also refused (`--allow-repo-dest` overrides): transcripts are personal data,
  and a repo dest is one commit away from publication.
- **Counts a person recognises.** The summary and `--json` keep the file total
  and add **sessions** (only a top-level `<project>/<uuid>.jsonl` is a session),
  **subagent transcripts** (any `.jsonl` nested below one) and a per-kind
  breakdown, plus what the archive holds including sources since pruned. The field
  set is the same on every run that writes, known zeros included; a `--dry-run`
  leaves out `manifestEntries`, `signed` and `keyId`, since it writes no manifest.
- **Integrity — sha256 manifest + `--verify`.** gzip's CRC-32 catches a corrupted
  `.gz` on decompression, but it's weak and only proves the file is
  self-consistent. So ccarchive records a **sha256 of each transcript's raw bytes**
  in `<dest>/manifest.json` when it archives; `ccarchive --verify` re-hashes every
  archived `.gz` and compares, reporting any **mismatch** (mutation/bit-rot/sync
  glitch) or **missing** file and exiting non-zero if the archive doesn't verify.
  The manifest tracks the *archive* (append-only), not live sources — a pruned
  session keeps its recorded hash because its `.gz` is kept. An archived file
  *absent* from the manifest fails the verify (injected, or lost history — both
  need a human eye), and legacy entries an earlier version backfilled from the
  `.gz` after their source was pruned are counted distinctly (`fromArchive`: the
  archive attesting itself, a weaker anchor than raw bytes). The sha256 manifest defends against *accidental*
  corruption; the **signature** below raises it to *tamper-evident*. Run `--verify`
  any time, and after any restore.
- **Tamper-evidence — a signed manifest.** The hash manifest alone isn't
  tamper-proof: a tamperer with write access to the archive volume (iCloud) could
  rewrite a `.gz` **and** recompute the manifest hash, and a hash-only `--verify`
  would pass. So ccarchive **signs** the manifest — an **HMAC-SHA256** over its
  exact bytes, with a secret key kept *off* the archive volume — writing a detached
  `manifest.json.sig` beside it; `--verify` recomputes the MAC and a forged manifest
  no longer matches. HMAC not asymmetric (design call): signer and verifier are the
  same machine/user, so a local symmetric key is the KISS fit — a public key shipped
  *inside* the archive would just be swapped by the same tamperer. The key lives at
  `~/.claude/ccarchive-signing.key` (mode `0600`, off-archive; `CCARCHIVE_KEYFILE`
  overrides — the cron/launchd and test seam), a **file** rather than the Keychain
  because a background/scheduled run can read a file without a Keychain prompt and
  the key guards tamper-*evidence*, not confidentiality. It's minted at first use
  (32 bytes of entropy) and **re-mintable**: `ccarchive --rekey` rolls it and
  re-signs the current manifest (the signature only ever attests the current
  manifest, so a roll loses nothing) — after verifying it under the old key first,
  and refusing one that does not verify unless `--accept-unverified` says
  otherwise (it then names the state it cleared). Roll on suspected exposure or on
  a cadence, but keep an **out-of-band backup** of the key, because a *new machine* needs it to
  verify (SECRETS.md's redundancy obligation, applied). Every manifest write
  re-signs — but only after the run has **authenticated** the manifest it loaded:
  a run (or `--restore`) refuses an index whose signature is anything but
  verified, exit 2, and `--rekey --accept-unverified` is the deliberate clear,
  so a run never launders a forged index into a signed one. A **rolled-back**
  index (an older manifest and signature put back, which would otherwise verify)
  is caught by a save number in the signature, checked against a small local
  record of the last save this machine made; a sync fault looks the same, so the
  message says what to check. `--accept-rollback` is the clear for that one state:
  it keeps the key, so your other archives keep their own check. `--verify` fails
  **safe and honest**, never green on doubt: it separates a `MISMATCH` (tamper) from
  a `different-key` signature, an `unsigned` manifest (migrate), and an
  `unverifiable` one (no key here). What it does **not** stop: a tamperer who also
  **steals the key** can forge a valid signature (hence the key's confidentiality
  and cheap rotation), and it's evidence at *verify* time, not prevention of the
  write.
- **Encryption at rest, once you set it up.** Plain gzip is readable by anyone who can
  read the folder or the cloud account it syncs to. `ccarchive --encrypt-setup
  --break-glass <file>` makes two keys, proves on this machine that a file encrypted to
  them opens with each, and from then on writes every file as `<name>.gz.age`, in the
  standard [age](https://age-encryption.org) format. A run needs only the public halves, so
  a schedule holds no secret; runs, `--verify` and `--audit` still need no key, and
  `--verify --deep` opens each file too. Files already there stay as they are until
  `--encrypt-archive --apply`, which removes a plain copy only after its encrypted one has
  opened to the same bytes. **Lose both keys and the archive is gone.** Until it is set
  up, nothing changes but one reminder line a run. Full detail: `man ccarchive`,
  ENCRYPTION; the reasons: [`ccarchive.encryption.design.md`](ccarchive.encryption.design.md).
- **Live-store audit — `--audit`.** `--verify` asks whether the *archive* is
  intact; `--audit` asks the other question — has the *live* store drifted from
  what was preserved? It hashes every live `.jsonl` and buckets it: **synced**
  (matches the recorded sha256), **grown** (the archived bytes are a strict
  prefix — a plain append the next run will capture), **mutated** (rewritten or
  truncated — the archive no longer equals the session's history), **renamed**
  (content matched under an archived path now gone from the live store), **new**
  (unarchived, matches nothing) and **pruned** (archived, no live counterpart —
  the expected steady state after cleanup). Only **mutated** and **renamed** are
  drift: they're listed by name and exit non-zero; growth, new and pruning are
  normal and only counted. Read-only over both trees.
- **Restore — `--restore` (full) and `--restore --delta`.** The inverse of the
  audit: gunzip archived transcripts back into the live store. Plain `--restore`
  targets the whole manifest (rebuild a wiped store or seed a new machine);
  `--restore --delta` targets only what `--audit` flags — the **mutated**,
  **pruned** and **renamed** buckets — repairing in place. Safety is
  **content-first**: it never overwrites an identical file, and never a live file
  the archive is a strict prefix of (the **grown** bucket — an in-flight append;
  clobbering it would drop the live tail, so grown is *not* a restore target). A
  file that diverged *another* way but is **newer** than the archived copy is
  **refused** (possible in-flight rewrite) unless `--force` — a loud, deliberate
  override. The **renamed** bucket restores the *old* archived path and leaves the
  live renamed copy untouched (byte-identical content, so a copy under the old
  name, never a move). Writes only under the source tree — a manifest key that
  would escape it is refused — and `--dry-run` previews the plan without writing.
- **iCloud dataless-file awareness.** The default dest is iCloud Drive, whose
  "Optimise Mac Storage" can *evict* an archived `.gz`'s local bytes — leaving a
  **dataless** placeholder that faults back on read. Reading one re-downloads it,
  so a whole-archive `--verify` would drag the entire history back onto disk and
  defeat the eviction. `ccarchive` detects it (the `SF_DATALESS` bit in `st_flags`,
  read via `stat` — Node exposes no `st_flags` of its own) and by default
  `--verify` **skips** evicted files, reporting them `evicted` (distinct from
  `missing`/`mismatch`, and *not* a failure — the bytes are intact in the cloud);
  `--audit` likewise leaves a changed file whose archive copy is evicted
  *undetermined* rather than faulting it back. `--verify --materialise` /
  `--audit --materialise` reads them anyway (re-downloading). `--restore` reads
  evicted files deliberately — restoring *is* getting the content back. Detection
  is metadata-only (`stat` and the mtime check don't fault), so ordinary archiving
  never triggers a bulk re-download; off macOS or on a non-iCloud volume it cleanly
  no-ops. (The real `SF_DATALESS` read was verified read-only against a genuinely
  evicted file; fixtures can't be truly evicted, so the tests drive it through a
  simulation seam.)
- **Default dest is the operator's iCloud Drive** (`--dest` / `CCARCHIVE_DEST` to
  override) — derived at runtime from `$HOME`, so no personal path lives in this
  code. It's the first *writing* instrument (see ADR 0006 addendum); `--dry-run`
  previews, and it reads the source read-only.
- **Run by hand unless you ask for a schedule.** A plain `ccarchive` run
  installs no launchd agent, cron line or login item. `--install-schedule
  [--at HH:MM]` sets up one calendar run a day (a launchd calendar agent on
  macOS, a systemd user timer on Linux), `--schedule-status` reads it and
  `--uninstall-schedule` removes it, and no schedule ever runs at login
  (`210/230`; the principal's own machine stays manual by his choice). Whatever
  runs it, run it more often than Claude Code's `cleanupPeriodDays`.
- **Retention pairing.** A run that comes round inside Claude Code's
  `cleanupPeriodDays` captures every session, so the archive alone is the durable
  copy — a large `cleanupPeriodDays` is optional (a longer *live* working window
  for the other instruments, and a buffer if the runs are ever spaced out), never
  required for survival. Idempotent, exits 0 with nothing to do.
- **Trust model.** The signed manifest is the index of what ccarchive itself
  wrote, and a run trusts a mirror from the index plus a `stat` (each entry
  records the mirror's size and time), reading bytes only when they disagree.
  Entries from before those fields existed are checked once each by a bounded
  catch-up on an ordinary run (a time slice per run, never an offloaded mirror),
  reported as "N checked, M remain". The manifest and its signature are replaced
  so that a kill between the two cannot leave a pair that reads as tampered, and
  `--audit` checks the signature too and never reports an unverified index clean. A
  private, signed **intent journal** beside the key records each mirror a run is
  about to write, so the next run repairs the index for exactly what a dead run
  wrote. Any other archive file the index does not vouch for is adopted only if
  it is byte-identical to the live copy; otherwise it is moved to
  `<dest>/_untrusted/` (never deleted, never adopted) and the run exits 1. One
  run at a time per archive, by a **lock** with `--lock-status` to see whether
  it is stuck and `--clear-lock` to clear a stuck one. Unknown options are
  refused, so a typo never runs an archive. Full detail: `man ccarchive`, TRUST
  and LOCK.
- **One bad file never aborts a run.** An unreadable source or an undecompressable
  mirror is named in the report and skipped, the run completes, and it exits 1 at
  the end; a fatal error is one clean line and exit 2. Every archive write is a
  temp file renamed into place, so a kill or an iCloud-evicted mirror cannot leave
  a torn or unopenable copy.

**The durable substrate for the *other* instruments too.** `ccrepo.design.md` §8
deferred a *retention ledger* — persisting cost/usage rollups so ccrepo's
month/quarter views survive the prune. ccarchive **subsumes that idea's survival
purpose**: it keeps the full raw logs losslessly (~1.2 GB/yr), in a tree that
mirrors `~/.claude/projects/` exactly, so *any* historical view — ccrepo's time
grouping included — can be recomputed at full fidelity from the archive. The
sourcing seam is **closed on the observe side** (2026-07-23): both observers take
`--from-archive` and read the mirror directly, sharing `--dest`/`$CCARCHIVE_DEST`
resolution with ccarchive and one transparent-gunzip read path, so a pruned
session is still fully readable. `cctranscript --from-archive` renders it word for
word (eviction-aware listing — a `--list` never faults iCloud-evicted bytes back);
`ccrepo --from-archive` prices the whole preserved history past the prune horizon.
Because ccrepo must read *every* file to sum spend, it skips an evicted (dataless)
mirror by default and counts it as a stated gap — `--materialise` opts into reading
(re-downloading) them — and it turns the ccusage cross-check off in archive mode,
since ccusage reads the live store the pruned sessions have already left.

With survival settled by the archive, the ledger the design deferred is now built
as **exactly what remains — a pure precompute/speed layer**, never a data one
(2026-07-23). A wide `--from-archive` run re-gunzips the whole ~1 GB/yr mirror
every time; the rollup ledger (`~/.claude/ccrepo-rollup.json`, machine-local, the
same class as the pricing/billing configs) caches each source file's parsed,
priced messages under a cheap `(mtime,size)` fingerprint. The archive is
append-only, so an existing file is always a hit and only genuinely new sessions
are re-read — a warm whole-history run drops from ~12 s to ~4 s on the live
machine at unchanged numbers. It is keyed **per file, not per calendar period**:
a month can't be fingerprinted without first reading files to learn each message's
timestamp, and a boundary-straddling session would be misfiled by any date proxy,
so file-grain keying is the simpler thing that keeps *rollup == full recompute*
(month/quarter grouping is computed downstream from true timestamps, identical to
an uncached run). Baked cost/covered depend on the price table + covers-list, both
folded into a recipe signature that rebuilds the ledger when either moves. Used
transparently when present; `--no-rollup` bypasses it for a from-scratch re-walk.
`man ccrepo` § ROLLUP LEDGER has the full contract.

## ccmail — reading the attachments, not just their names

The Gmail connector Claude Code speaks to can search a mailbox, read a message
body, and **list** what is attached — filename, MIME type, and an opaque
attachment id. It has no call that returns the attachment's **bytes**. The
practical shape of that gap is a session reporting, accurately and uselessly,
that a message carries `Valuation.pdf` and that it cannot open it — leaving
every question the message was actually about unanswered. `ccmail` is the
capability tool that closes it, and it is the clearest case yet of the ADR 0006
addendum's *extend* verb: it exists only because the teammate hit a wall the
operator never hits, since the operator just opens their own mail.

- **It prints paths, never content.** Attachments are written to disk and the
  path is what comes back, because the ordinary Read tool opens a PDF or an
  image from a path perfectly well. Returning a multi-megabyte PDF as base64
  into a context window would be a worse outcome than the gap it closes, so
  that is not offered even as an option — the same instinct behind ccrepo's
  refusal to fabricate a figure it cannot source.
- **Two routes, tried in order, and the preferred one adds no secret of
  `ccmail`'s own.** The
  connector's own authorisation is not reachable from a shell, so `ccmail`
  brings its own — both read-only (`gmail.readonly`), neither able to send,
  label or delete.
  **(1) Delegation.** Where an estate already holds a *keyless* Workspace
  identity registered for `gmail.readonly`, `ccmail` reaches it by
  impersonation: the operator's own cloud login signs a JWT as that identity,
  exchanged for a token that lives in memory for one run. `ccmail` stores
  **nothing** for it, which is why it is first — but that is a fact about the
  tool, not the route (see *How far each route reaches*, below). Configured by
  machine-local `~/.claude/ccmail.json`, holding identifiers only, never a
  secret.
  **(2) The operator's own grant.** `ccmail --auth`, once per machine. It exists
  because route 1 depends on a cloud login that lapses, and a tool promising
  "any session, any repo" cannot go dark for a day when that happens. Where
  route 1 is configured, plain `--auth` sets up nothing: it says that route is
  live, or what would repair it. Setting up both is a deliberate act,
  `ccmail --auth --fallback`.
  When both fail, **both** reasons are reported — "not set up" and "your cloud
  login lapsed" need different hands. `--status` shows every route, live or not,
  so a preferred route that quietly stopped answering is visible before it
  becomes a surprise.
- **The one secret is stored like one, and there is no weaker fallback.** Route
  1 has no secret of `ccmail`'s own. Route 2's refresh token goes to the macOS
  Keychain and *nowhere else* — the item created with `-T /usr/bin/security` so the same
  binary reads it back without an allow-access dialog, which is load-bearing
  since an agent session cannot click one. An earlier draft carried a 0600-file
  fallback; it was **removed** rather than deprioritised, because a fallback
  that lowers the bar is reached exactly when something has already gone wrong.
  Off macOS `ccmail` refuses to store and names the estate's real stores
  instead. This is the **first instrument to hold a credential to a third-party
  account**; ADR 0006's 2026-09-09 addendum records what that adds to the layer,
  and its 2026-11-09 addendum the threats considered and the reach below.
- **How far each route reaches — read this before relying on either.** What
  anyone able to run a command as the operator could read with it:
  **route 1 reaches every mailbox in the domain**, not one. `ccmail` reads only
  the configured mailbox, but that is a property of the tool: the same session
  can ask the cloud CLI to sign for any other mailbox the identity delegates
  over. It also **depends on a stored login file**: the cloud CLI's own login,
  a plain file under the home directory that `ccmail` did not write and cannot
  protect. "Keyless" means no downloadable private key, not no credential on the
  machine. **Route 2 reaches one mailbox**, but its refresh token and client
  secret come out of the Keychain with one `security` command and no dialog, and
  stay valid off the machine until revoked. Both are read-only; neither limits
  *reading*.
- **It refuses to write inside a git work tree.** A mail attachment is by
  definition someone else's data, and a repo is one commit from publication —
  the same guard, and the same reasoning, that `ccarchive` puts on its archive
  dest. Downloads default to `~/.cache/ccmail/<message-id>/`; `--dest` moves
  them, `--allow-repo-dest` is the deliberate override. Filenames are sanitised
  so a hostile or careless attachment name cannot escape the directory, and a
  repeated name is suffixed (`image-2.png`), never overwritten or written
  through a planted symlink.
- **The cache is private and expires, and only the cache ccmail made itself.**
  Attachments are other people's mail at rest: directories are created 0700 and
  files 0600, and on every run `ccmail` tightens anything looser and deletes
  message folders with nothing written or re-fetched for 30 days (a re-fetch
  that reuses an identical file renews the folder; reading a file does not),
  printing one line on stderr when it did something. The clean-up runs **only
  in the built-in cache** (`~/.cache/ccmail`, or `$XDG_CACHE_HOME/ccmail` when
  absolute) **and only where it finds the `.ccmail-cache` marker** the creating
  run wrote; an older cache without one is adopted only if it holds nothing but
  message folders. A directory `CCMAIL_DEST` or `--dest` names is never swept,
  marked or re-permissioned, even one that holds message-id-like names. Inside
  its own cache it deletes only real directories named by a sixteen-character
  message id, never follows a symlink, and refuses a root that is a symlink,
  the home directory, `/` or inside a git work tree; tests pin each limit, and
  where it is unsure it does nothing. Clear it by hand with `rm -rf
  ~/.cache/ccmail`.
- **It never changes the mailbox.** The only scope asked for is
  `gmail.readonly`, and the only Gmail calls are reads (the profile, a message
  list, one message, one attachment). The one thing `ccmail` deletes is its own
  cache of downloaded files; tests pin the scope, the method and the endpoints.
- **`--text` extracts, and says that it extracted.** A PDF or image is readable
  the moment it lands; an Open XML file (`.docx`/`.xlsx`/`.pptx`) is a zip of
  XML and is not, so `--text` writes a plain-text sidecar beside it — words, and
  for a spreadsheet the cell values sheet by sheet. The sidecar's own first line
  states that it is an extraction and not the document, so a reader who opens
  only the extract still knows what they are holding, and a failed extraction
  reports its reason while the original file is still written.
- **`--search` is the honest fallback, not a second-best duplicate.** It takes
  Gmail's own query syntax and returns message ids, so a session with no mailbox
  connector is still self-sufficient. Where the connector *is* available its
  search is the richer surface and `ccmail --search` is not the one to reach for
  — the README says so rather than implying parity.

## ccgrab — reading a webinar a session cannot watch

A recording is opaque to a session. The page that plays it usually is not: its HTML
often names the transcript, the chapter list and the slide deck. The step a session
skips is reading that raw page before reaching for a screen recorder, and `ccgrab` is
that step.

```sh
ccgrab <url> --list      # one request: found, none or unknown for each kind
ccgrab <url>             # save the transcript, chapters and slides; print the paths
```

- **The video is a by-product.** It comes only with `--video`. That order is what makes
  this an instrument and not a downloader (ADR 0006, 2026-12-14 addendum).
- **The gate is judged first.** A Goldcast page whose owner asks people to register
  still carries every file address in its HTML, so reading the addresses would walk
  round the wall. `ccgrab` reads the owner's gate setting before anything else, stops
  with exit 3 if it is on or cannot be found, and prints none of the addresses. It
  holds no credential, sends no cookie and fills in no form.
- **"Unknown" is an answer.** Any other page gets a generic read that reports each kind
  as found, none or unknown and lists the references it could not place. It does not run
  the page's scripts, and says so.
- **Speaker notes are held back.** A deck carries asides and staff addresses its audience
  never saw. They are counted, not saved, and a deck file that holds them is not saved
  either: its slides' words and pictures are. `--notes` saves them.
- **A page is untrusted.** File names are `ccgrab`'s own; only http(s) to a public address,
  checked on the address dialled and again after every redirect; size and time caps; a
  download shorter than the server promised is not kept.

Left for later: still frames (`ffmpeg`), a fallback for pages that only stream (`yt-dlp`),
and any second named platform.

## ccpdf — why a PDF on disk was still unreadable

`ccmail` fetching a PDF turned out not to be enough. Claude Code's file reader
renders PDF pages to images by shelling out to poppler's `pdftoppm`, and this
machine has no package manager and so no poppler: every PDF read failed with an
install instruction. Fetching the attachment and still not being able to open it
is the *same* gap `ccmail` was built to close, one step further along — which is
why the fix belongs here rather than being left as a note.

- **macOS already has the renderer.** PDFKit ships with the OS, so `ccpdf` is
  one small Swift file and adds no dependency at all. `swiftc` is needed to build
  it, never to run it.
- **It installs as `pdftoppm`, deliberately.** The reader looks up that exact
  name. `setup` **refuses to shadow a real poppler** where one exists — that is
  the better tool and silently overriding it would be an unnoticed downgrade —
  and prints the one-line uninstall.
- **It ignores flags it does not implement, but never guesses about values.**
  poppler has a long tail of options; dying on an unimplemented one would turn a
  cosmetic gap into a failed read. But flags that *consume* an argument are an
  explicit list, because an unlisted one leaves its value loose to be read as the
  input filename — `-aa yes` did exactly that, and the renderer reported "could
  not open yes as a PDF". Its own selftest caught it.
- **The selftest asserts on the filename, not on "some output appeared".** The
  first build emitted PNG for every format flag, so it wrote `page-1.png` while
  the reader looked for `page-1.jpg`, found nothing, and reported the document as
  invalid. Everything about that failure pointed at the PDF instead of the tool.
  The call shape it tests — `-jpeg -r 100 -f 1 -l 1 in.pdf <prefix>` — was
  **observed** from the reader, not guessed.
- **A page over a pixel budget is refused, not rendered.** A page's size is the
  sender's choice (the file's MediaBox) and mail is the input: a one-page PDF
  with a 100,000-point page once ran 104 seconds at 4.4 GB. The default budget
  is 64 million pixels (about 256 MB a page; an A0 sheet at 150 dpi fits), the
  refusal is named and happens before anything is allocated, and
  `CCPDF_MAX_PIXELS` adjusts it. The selftest asserts the refusal. A compiled
  binary does not follow a `git pull`, so `instruments/install` rebuilds an
  installed renderer (through `ccpdf/setup`) when `pdfrender.swift` is newer than
  it; it never makes a first install, and `ccpdf/setup` still does that.

## Schema caveat

Seven tools read what is inside Claude Code's session `.jsonl` logs (`ccrepo`,
`cctranscript`, `ccclose`, `cclive`, `ccopen`, `ccfleet`, `cclimitwatch`). The format is
internal to Claude Code and can shift between releases, so a clean run today can need a
small nudge after an update. What they share of the reading is in `ccstore.js` and
`ccstore.py`, so look there first. `ccarchive` is exempt — it copies bytes, it doesn't parse.
