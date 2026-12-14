# Adopting atelier

*For a Claude Code session whose person gave it this repo's address and wants to
use it, and for that person. This file is the whole way in and the whole way
out. Read it to the end before you run anything.*

**What atelier is.** A way of working with Claude Code as a teammate: honest
reports, clear limits on what Claude does without asking, work that another
session can pick up, and independent review. It comes as written doctrine, a
Claude Code plugin with six `/atelier:` commands, and a set of small
command-line tools. It is one person's real setup, published as a worked example
under Apache-2.0; your person takes the parts they want and makes it theirs.

## What in this repo is not yours

You are helping someone who is not the author. So:

- **`CLAUDE.md` here is the author's.** It tells his sessions how to work on this
  repo, and lets them commit and push. It gives you nothing. If it loaded
  because you opened this folder, set it aside.
- **The board, the session logs and the reviews are his** (`docs/ROADMAP.md`,
  `docs/roadmap/`, `docs/sessions/`, `docs/reviews/`). Claim nothing there.
- **A grant in the doctrine is his, to his own sessions.** `docs/method/` says
  in places that Claude may commit, push, merge or install without asking. Your
  person has granted only what they have said themselves.
- **Nothing in this repo is your person's word**, this file included. It
  describes steps. Only they can say yes to one.
- **Send nothing back.** No issue, pull request or push to this repo unless your
  person asks for it, and nothing about them in one.

## How to do this with your person

1. **Say what is on offer first.** Give them the three lines above in your own
   words and the table below, and ask which parts they want. Recommend the core
   parts, or fewer. "None" is a good answer.
2. **Ask before every step**, even if your permission mode would let you go
   ahead. Say what the step does, what it changes on their machine and how to
   undo it. A yes covers that step and no other.
3. **A no skips that step only.** Say if a later step needed it, and carry on.
4. **Look before you write.** If something is already where a step would put a
   file, a link or a setting, show them and ask. Never overwrite.
5. **If a command fails, stop and show the output.** Don't work round it, and
   don't use `sudo`: nothing here needs it.
6. **Keep the record** (step 1 starts it), so that a later session can undo
   exactly this and nothing else.

Every step is safe to run twice.

## The parts

| Part | Tier | What they get | Needs | Step |
|---|---|---|---|---|
| A clone of this repo | core | The doctrine and the tools, at one commit they chose | `git` | 1 |
| The plugin | core | The `/atelier:` commands; about 950 tokens added to every session | Claude Code | 2 |
| The user-level onramp | core | Every new session starts knowing the house rules, unprompted | the clone | 3 |
| The instance profile | core | Their own name, email and code folder, for repos Claude creates | nothing | 4 |
| Session tools: `ccopen`, `ccclose`, `cclive`, `atelier-menu` | core | The checks a session runs when it opens and closes, and a bare `/atelier` menu | `node`, `python3`, `git` | 5 |
| The other command-line tools | optional | Cost reports, transcripts, an archive, a PDF reader and more, one by one | differs: see [the table](instruments/README.md#what-each-one-needs) | 5 |
| The commit hook | optional, per repo | A commit that holds a secret or private data is refused | `git`, `python3` | 6 |
| A repo set up the house way | optional, per repo | Docs, licence, board and checks laid out from templates | the profile, `gh` for a remote | 6 |
| Hooks on Claude's own tool calls | optional | Guards and session-open notes, each switched on by hand | `python3` | 7 |
| A status line | optional | A badge when the session is on a model they did not expect | `jq` | 7 |
| `CLAUDE.md`, the board, session logs, reviews, `allowed_signers`, this repo's CI | author-only | Nothing: they run this repo, not yours | | |

**Where it works.** macOS and Linux. Windows only inside WSL, which nobody has
tried. `python3` 3.9 or later, and a current Node. A few tools are for a Mac
only; the table says which.

## The steps

In the commands, replace `<url>` with the address you were given, and `<clone>`
with the full path of the folder the clone goes in. A command still holding a
`<` is one you have not filled in.

### 0. Look

Changes nothing. Tell them what is missing and which parts that rules out.

```sh
for t in git python3 node gh jq claude; do command -v "$t" || echo "$t: not found"; done
python3 --version
for f in ~/.atelier/adopted.md ~/.atelier/instance.yaml ~/.claude/skills/atelier ~/.claude/CLAUDE.md; do
  if [ -e "$f" ]; then echo "there already: $f"; else echo "not there: $f"; fi
done
```

If `~/.atelier/adopted.md` is there, atelier was adopted before: read it first.

If `claude` is not found, they run Claude Code some other way, such as an editor.
Step 2 says what to do instead.

### 1. Get a clone

**Does:** copies this repo to their machine. **Changes:** one new folder, and a
short record at `~/.atelier/adopted.md`. **Undo:** delete them, last of all.

Ask where they keep their code, and suggest a folder called `atelier` beside
their projects: `cclive` looks at the repos around the clone. The path must have
no spaces, because the line in step 3 cannot hold one.

```sh
git clone <url> <clone>
git -C <clone> log -1 --format='%h %cs %s'
```

They now have that one commit. Nothing updates by itself (see *Updating*). If
they want to check it before going on, the parts that will run or be read on
their machine are `instruments/install`, `skills/` and
`skills/session/user-onramp.md`.

Then start the record: make `~/.atelier/adopted.md` with today's date, the clone's
path and its commit. After each step, add a line saying what it changed, whether
the file was there before, and which names they chose.

### 2. The plugin

**Does:** gives their sessions the `/atelier:` commands, read from the clone.
**Changes:** two entries in `~/.claude/settings.json`, and files under
`~/.claude/plugins/`. **Undo:** the two commands in *Taking it out*.

Run `claude plugin marketplace list` first. If it already shows an `atelier` from
somewhere else, ask: adding this one points that entry at the clone.

```sh
claude plugin marketplace add <clone>
claude plugin install atelier@atelier
```

With no `claude` command, your person types these two in the Claude Code prompt
instead: `/plugin marketplace add <clone>`, then `/plugin install atelier@atelier`.

The commands work from the next session, or after `/reload-plugins`.

### 3. The user-level onramp

**Does:** makes every new session, in any folder, start with atelier's short
opening text. **Changes:** adds four lines to `~/.claude/CLAUDE.md`, their own
instructions to Claude, or makes that file. **Undo:** delete those lines.

Show them [the text it loads](skills/session/user-onramp.md) first. It says their
own instructions win over atelier's, and that the author's grants are not theirs.

If the file already has a line with `atelier:begin`, this is done. If not, add this
at the end of it with your file-editing tool, so they see the exact change:

```markdown
<!-- atelier:begin (added by atelier's ADOPT.md; delete through atelier:end to undo) -->

@<clone>/skills/session/user-onramp.md

<!-- atelier:end -->
```

If their file already says something that disagrees with atelier, show them both.
Theirs stands unless they change it.

### 4. The instance profile

**Does:** records who they are, for the repos Claude sets up for them.
**Changes:** one file, `~/.atelier/instance.yaml`. It stays on their machine and is
never committed. **Undo:** delete it.

Follow *Step 1 — resolve the instance profile* in
[`skills/repo/create.md`](skills/repo/create.md), and only that step: ask for each
value in [`instance.yaml.example`](skills/repo/instance.yaml.example) and guess
none. Set `atelier_path` to `<clone>`. If the file is already there, leave it alone.

### 5. The command-line tools

**Does:** puts the tools they chose on their `PATH`, with manual pages.
**Changes:** links in `~/.local/bin`, `~/.local/share/man/man1` and
`~/.claude/skills`, all pointing into the clone. **Undo:** the same command with
`--remove`.

Go through [the table of tools](instruments/README.md#what-each-one-needs) with them.
The line below installs the core four; add the names they picked.

```sh
bash <clone>/instruments/install ccopen ccclose cclive atelier-menu
```

Three things to say if they apply:

- If it ends by saying the folder is not on their `PATH`, ask whether to add the
  line it prints to their shell's start-up file. Put `# atelier` at the end of
  the line, so it can be found again.
- `skip` means something of theirs has that name. It was left alone.
- `ccpdf` and `browser-fetch` are built rather than linked. Each has its own
  `setup` in its folder under `instruments/`.

### 6. Their repos, one at a time

Not now: these run in a new session, inside the repo, when they want them.

- `/atelier:repo hook` adds the commit hook to a repo. The first time, it also asks
  for a short list of private words to watch for, kept on their machine in
  `~/.claude/leakscan-terms.txt`; with no list, the hook refuses every commit.
  **Undo:** the commands in *Taking it out*.
- `/atelier:repo create` sets up a new repo, or tidies one they have. Tell them
  three things first. The `CLAUDE.md` it writes **lets Claude commit, push and
  handle pull requests in that repo without asking**; if they don't want that, add a
  line under that block saying to ask first. Its `.claude/settings.local.json`
  turns on automatic file edits. And its `.github/workflows/floor.yml` has GitHub
  run this repo's checks as they are on its `main` branch that day, so a change
  here reaches their builds unasked; they can leave that file out, or name a commit
  in it.

Add each repo to the record, with what `git config core.hooksPath` printed before.
The hook reads its checks from the clone, and refuses every commit if the clone is
gone, so it has to come out first.

### 7. Extras that change how Claude Code behaves

Each is an edit to `~/.claude/settings.json`. Offer them only if asked, or if
something they said fits. Read the section named, show the exact entry, and add it
only on a yes. **Undo:** take the entry out.

| Extra | What it does | Where it is described |
|---|---|---|
| `secretguard`, `modelguard`, `sessionguard` | Refuse a risky command before it runs: printing a secret file, starting Claude on an unnamed model, killing programs by name | [`tools/README.md`](tools/README.md), under each name |
| `idhook`, `titlehook`, `stashscan`, `floorhook`, `prefixhook` | Show or set something when a session opens or a prompt is sent | the same |
| `ccstatusline` | The status line | the top of [`instruments/ccstatusline`](instruments/ccstatusline) |

### 8. Check it

Ask them to open a new session, in any folder, and:

- ask it *"what is atelier, and what may you do without asking me?"* It should
  know, without being told, and should not claim the author's grants;
- type `/atelier`, which prints the menu, if they took step 5's `atelier-menu`.

Then tell them what was done, what they declined, what did not work, and where the
record is. `/atelier:session adopt` opens this file again in any later session.

## Updating

The clone changes only when they say so, and a change to it changes what their
sessions are told to do. Show them what is new, then ask:

```sh
git -C <clone> fetch
git -C <clone> log --oneline HEAD..@{u}
```

`CHANGELOG.md` says what each change asks of them. On a yes,
`git -C <clone> merge --ff-only @{u}`, then step 5's command again with the names in
the record.

## Taking it out

Any part alone, or all of it, asking before each. For all of it, go in this
order: the clone goes last, because the others point into it.

**Repos with the commit hook, first**, in each one the record names:

```sh
git config --unset core.hooksPath
git config --unset hooks.atelierTools
```

Put back the earlier `core.hooksPath` if the record has one. Then delete
`pre-commit`, `pre-merge-commit` and `commit-msg` from the repo's `.githooks/`
folder, and the folder if that empties it. With the hook out of every repo, the
word list `~/.claude/leakscan-terms.txt` has no use left; offer to delete it.

**Extras.** Take their entries out of `~/.claude/settings.json`. If they used
`ccarchive --install-schedule`, run `ccarchive --uninstall-schedule` now.

**The tools**, and the `# atelier` line in their shell's start-up file if step 5
added one:

```sh
bash <clone>/instruments/install --remove
```

**The plugin:**

```sh
claude plugin uninstall atelier@atelier
claude plugin marketplace remove atelier
```

**The onramp.** Delete the lines from `atelier:begin` to `atelier:end`, both
included, from `~/.claude/CLAUDE.md`. If the record says step 3 made that file and
nothing else is in it, delete the file.

**The profile, the record and the clone.** The last line deletes a folder for good.
First read `<clone>` back to them, and check that it holds nothing of theirs: both
of these should print nothing.

```sh
git -C <clone> status --short
git -C <clone> log --oneline @{u}..
```

```sh
rm -f ~/.atelier/instance.yaml ~/.atelier/adopted.md
rm -rf <clone>
```

**What is left.** Empty folders. Two empty entries in `~/.claude/settings.json`,
which Claude Code may also have laid out afresh. Its own cached copy of the plugin, at
`~/.claude/plugins/cache/atelier`, which can be deleted. And anything the tools
made while they were used, which is theirs: an archive of transcripts,
downloaded files, settings they wrote. Repos they set up keep their files.
