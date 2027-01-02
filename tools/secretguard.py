#!/usr/bin/env python3
"""secretguard -- a Claude Code PreToolUse hook: a Bash command that would
PRINT a secret file is refused, with a pointer to the safe way to get the value.

Why (board 450/010 row 6; first built in an estate child repo, homed here):
the exposures this answers came from an agent reading a whole config file to
get one value, which put every credential in it into the session transcript.
A masked reader existed, but it was optional, and a rule that relies on memory
had already failed twice. A hook does not rely on memory.

What it blocks: a stage that runs a printing verb and names a secret path.

  - cat, head, tail, less, more, most, strings, xxd, od, hexdump, awk, gawk, sed,
    grep, egrep, fgrep, rg, tac, nl, bat, base32, base64, jq and yq, anywhere in
    the stage's text, so `ssh h 'sudo cat x'` and `bash -c "cat x"` are judged
    too; by path (`/bin/cat`) and as `\\cat` as well;
  - sort, uniq, cut, paste, column, fold, rev, tr, diff, comm, fmt, pr, expand,
    zcat, tee and dd only where the stage runs one, through `sudo`, `ssh h`,
    `docker exec` or `sh -c`, since their names are also everyday words and `git`
    subcommands. Not where it prints no contents: `cut -d= -f1`, `sort -o f`,
    `diff -q`, a file `tee` or `dd of=` writes;
  - a name the shell would make from a glob or braces outside quotes: `.env*`,
    `/x/*.env*`, `~/.aws/*`, `.env{,.local}`. A glob that names only a kind (`*`,
    `*.pem`) is judged as its own text, or every `grep x *` would be refused;
  - the word in `${1:-/x/a.env}`, `:=`, `-` and `=`.

A path held in a shell variable is judged on the values the SAME command gave
that variable, as if each had been written out (board 320/1130):

  - `D=/x/a.env; cat "$D"`, with or without `export`, `local` and kin, quoted
    or not, and `cat "$D/b"` or `cat /x/$F` built from parts;
  - `for f in /x/*.env; do cat "$f"; done`, a glob being read as its own text
    and as above;
  - `${D}`, and `${f%x}` `${f%%x}` `${f#x}` `${f##x}` with the trim applied; any
    other `${D...}` form is judged on the variable's whole value;
  - a value that holds an earlier variable, resolved in order.

It is read from the verb on, or where `<` feeds it in. A later assignment replaces
the value only where it is sure to have run in this shell: a stage of its own, or
a `for` list, outside `if`, `case`, a loop, a function, `( )`, a pipe, quotes and a
comment, and not after `&&` or `||`. Any other value is judged beside the earlier
ones. A test that steers round the secret (`[ "$f" = .env ] && continue`) is not
followed, so such a loop is refused. EXPAND_CHARS bounds the text the variables
may make and the text their trims may read; past it a variable is not judged. A
variable the command never set is not judged.

A separator inside quotes, an escaped `|` or `&`, or a line ending in a backslash
does not end a stage (board 320/1180), so `grep -E 'A|B' /x/a.env` is one read. A
command is judged on two splits and refused if either refuses: the plain one, at
every separator, and one that knows quotes (`unquoted_split`), where a quoted
script or pattern is an argument and the text of `ssh h '...'` or `bash -c "..."`
is commands of its own. Where a quote has no partner, only the plain split is used.

What it lets through, deliberately:
  - a read inside command substitution, `$(cat /run/secrets/x)`, which feeds a
    value to a program and does not print it;
  - a read whose OWN pipeline ends in a digest or a count (sha256sum, sha512sum,
    wc, or shasum with `-a 224` or higher), which is how a secret is compared
    without being shown, or a read in a group, loop or quoted command that is piped
    into one. A `| wc` elsewhere in the command excuses nothing, and neither does
    one past a `tee` or a stdout redirect, which show or store the value first. A
    bare `shasum` computes SHA-1, which the house does not use
    (`docs/method/PRINCIPLES.md` §5), so it is not one of them;
  - `grep`/`rg` with -c, -l or -q (or the long forms), and `sed -i`, which print
    no contents. The flag is read as one, not found in a pattern or a value;
  - the message a `git` or `gh` command is given (`-m`, `--body`, `--title`),
    which is prose, unless it holds a substitution;
  - `ls`, `stat` and the like, which show names and modes, never contents;
  - heredoc bodies that are data (a commit message, a file, the input of a named
    script: `bash a.sh <<EOF`). One a shell reads (`bash <<EOF`, `cat <<EOF | sh`,
    `ssh h <<EOF`, `sudo -i <<EOF`, `bash -c "$(cat <<EOF`) is commands, and is
    judged;
  - a stage that RUNS a configured masked reader (`reader:` below), judged on
    the stage's own program after `sudo`, `env`, `nice`, `VAR=x` and a Python
    interpreter, never on the reader's name appearing somewhere in the text.

What it blocks on a masked reader itself: a configured raw-value flag
(`reveal:` below; `--reveal=key` counts) whose next stage displays or stores the
value (`| cat`, `| tee`, `| less`, ... REVEAL_SINKS), whose stdout is redirected
(`>`, `>&2`, `>(...)`), or which no pipe follows, since its stdout is then the
transcript. The reader can see only that its stdout is a pipe, which here it
always is; this hook can see what the pipe feeds. A consumer that is not on the
list is trusted, `| python3 -c '...'` included.

It is a pattern match on command text: a seatbelt, not a wall. Not caught:

  - a program that is not listed: `python -c "print(open(...).read())"`, `perl`,
    `git diff -- .env`, `source .env; env`, `vim`;
  - a file reached without its name: `grep -r KEY .`, `cat *`, `ls *.env | xargs
    cat`, `while read f`, a copy made first (`cp .env x; cat x`);
  - a variable filled by anything but a plain assignment or a `for` list: command
    substitution (`F=$(ls *.env)`), `read`, an array, `+=`, a function's `$1`; or
    used by another road: `${!D}`, `${D%$E}`, a verb in a variable (`$CAT .env`),
    a name spelt with escapes (`$'.e\\x6ev'`).

The point is to stop the reflex `cat`, which is what caused the exposures.

CONFIG. Secret paths come from config, never from paths typed into this file.
Three sources, merged: a small built-in set of universally secret shapes
(DEFAULTS), a user-level file, and a repo-level file.

  user   $SECRETGUARD_PATHS if set, else $CLAUDE_CONFIG_DIR/secretguard-paths
         (default ~/.claude/secretguard-paths), beside leakscan's term list.
  repo   .atelier/secret-paths in the hook's cwd or the nearest parent holding
         one (the payload's `cwd`, else the process's). Safe to commit: it names
         where secrets live, never what they are.

One entry per line; `#` starts a comment:

  /run/secrets/              ends in `/`: everything under that directory
  */stacks/*.env             has a `/`: matched against the whole path, or any
                             tail of it; `*` crosses `/` (fnmatch)
  forwarding.secret          no `/`: matched against the base name
  !.env.example              a leading `!` exempts what any include matched
  pointer: <text>            what the refusal tells the session to use instead
                             (the repo's beats the user's beats the default)
  reader: config-read.py     a masked reader: a stage running it is exempt
  reader: tool.py config show  ... exempt only with these words, in order
  reveal: --reveal           a reader flag that emits the raw value
  defaults: off              drop the built-in set (in either file)

Exit 0 with no output allows. A deny is the documented PreToolUse JSON
(`permissionDecision: deny`), which Claude Code honours in every permission
mode, bypass included. Never blocks on a malformed payload or a config it cannot
read. `--show [DIR]` prints the effective config for a directory; `--try CMD`
prints the verdict for one command (both for an adopter tuning a config).

Wiring (user-level `~/.claude/settings.json`, or a repo's `.claude/settings.json`):

    "hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [
        {"type": "command", "command": "/usr/bin/python3 -I <atelier>/tools/secretguard.py"}]}]}

Tests: tools/test_secretguard.py.
"""
from __future__ import annotations

import bisect
import fnmatch
import functools
import itertools
import json
import os
import re
import shlex
import sys
from collections.abc import Iterator

# Universally secret shapes. Kept small on purpose: a guard that blocks normal
# work gets switched off. Left out, and why:
#   *.pem             as often a public certificate as a private key
#   credentials.json  as often an index of where credentials live as the
#                     credentials themselves
#   *.p12, *.pfx      binary; printing them shows nothing usable
DEFAULTS = [
    ".env", ".env.*", "*.env",
    "!.env.example", "!.env.sample", "!.env.template", "!.env.dist", "!.env.defaults",
    "id_rsa", "id_dsa", "id_ecdsa", "id_ed25519",
    "*.key", "privkey*.pem", "*-key.pem", "*_key.pem",
    ".netrc", ".pgpass", ".git-credentials", ".aws/credentials",
    "/run/secrets/",
]
DEFAULT_POINTER = ("Read only the value you need, through a tool that masks "
                   "credentials, or pipe the value into sha256sum to compare it.")
REPO_FILE = os.path.join(".atelier", "secret-paths")

# A printing verb anywhere in a stage, bare, `\cat`, or by the path of a `bin/`. A
# word that only starts like one (`head-notes.md`, `cat-file`) is not it.
PRINT_VERB = re.compile(
    r"(?:^|[\s;&|('\"`])\\?(?:[^\s;&|()<>='\"`]*bin/)?"
    r"(cat|head|tail|less|more|strings|xxd|od|hexdump|awk|sed|"
    r"grep|egrep|rg|tac|nl|bat|base64|jq|yq|fgrep|gawk|most|base32)(?![\w.:=/-])([^;&|]*)")
# Programs that print the file they are given too, but whose names are everyday
# words or `git` subcommands: judged only where the stage runs one.
DISPLAY = re.compile(r"(?<![\w.-])(sort|uniq|cut|paste|column|fold|rev|tr|diff|comm|fmt|pr|expand|zcat|tee|dd)"
                     r"(?![\w.:=/-])")
# A stage that turns what it is fed into a digest or a count. `shasum` computes
# SHA-1 unless `-a` names a SHA-2 size.
SINK = re.compile(r"\s*(?:(?:sha256sum|sha512sum|wc)\b|shasum(?=\s)(?=.*\s"
                  r"(?:-[a-zA-Z]*a|--algorithm)[\s=]*(?:224|256|384|512(?:224|256)?)\b))")
SUBST = re.compile(r"\$\([^()]*\)")
# Splits a command into pipeline stages and command-list members. `|&` and a
# newline count; `||` is one separator, not two pipes. OPEN and CLOSE stand where
# the quotes of a quoted command stood (`ssh h '...'`).
OPEN, CLOSE = "\x03", "\x04"
SEGMENT = re.compile(r"\|\||\|&?|&&|;|\n|[\x03\x04]")
PIPE = ("|", "|&")
# Characters that end a path inside a stage's text.
PATH_SPLIT = re.compile(r"[\s'\"`;|&()<>=,:\x03\x04]+")
HEREDOC = re.compile(r"(?<!<)<<(?!<)-?\s*\\?(['\"]?)([A-Za-z_][A-Za-z0-9_.-]*)\1")
# The line that ends one. A quote or a bracket may close on it: `EOF'`, `EOF)`.
TERMINATOR = re.compile(r"\s*([A-Za-z_][A-Za-z0-9_.-]*)(?=\s*$|['\")])")
# A heredoc handed on as a script's text: `bash -c "$(cat <<EOF`, `eval "$(cat <<EOF`,
# `bash < <(cat <<EOF`.
AS_SCRIPT = re.compile(r"(?:\beval|(?<![\w.-])(?:ba|z|da|k)?sh(?:\s+-\S+)*?\s+-[a-zA-Z]*c)\s+[\"']?\$\(\s*cat\s*$"
                       r"|(?<![\w.-])(?:ba|z|da|k)?sh(?:\s+-\S+)*\s*<\s*<\(\s*cat\s*$")

# --- variables the command itself sets ---
_QUOTED = r"""'[^']*'|"(?:[^"\\]|\\[\s\S])*"|\\[\s\S]"""
_NAME = r"[A-Za-z_][A-Za-z0-9_]*"
# `D=value` at the start of a word, or `for v in LIST` up to `;` or a newline.
SETS = re.compile(
    r"(?<![^\s;&|(){}'\"`])(?:for\s+(?P<var>" + _NAME + r")\s+in[ \t]+(?P<list>(?:" + _QUOTED
    + r"|[^;\n'\"\\])*)|(?P<name>" + _NAME + r")=(?P<value>(?:" + _QUOTED
    + r"|[^\s;&|()<>'\"`\\])*))")
WORD = re.compile(r"(?:" + _QUOTED + r"|[^\s'\"\\])+")
# `$D`, `${D}`, `${D%x}`; a leading backslash is how a remote command defers it.
REF = re.compile(r"\\?\$(?:(" + _NAME + r")|\{(" + _NAME + r")(?:(%%?|##?)([^{}$'\"]*)|[^{}A-Za-z0-9_][^{}]*)?\})")
PIECE = re.compile(r"""'([^']*)'|"((?:[^"\\]|\\[\s\S])*)"|\\([\s\S])""")
# A stage that only sets variables. Anything else holding a `D=x` (an argument, one
# command's own environment) leaves the shell's value as it was.
ONLY_SETS = re.compile(r"\s*(?:(?:export|local|declare|readonly|typeset)\s+(?:-\S+\s+)*)?(?:" + _NAME + r"=(?:"
                       + _QUOTED + r"|[^\s;&|()<>'\"`\\])*(?:\s+|$))+$")
# `${1:-/x/a.env}`: the word used when the name has no value.
DEFAULT = re.compile(r"\$\{(?:\w+|[@*]):?[-=]((?:[^{}]|\$\{[^{}]*\})*)\}")
BRACES = re.compile(r"(?<!\$)\{([^{}\s]*,[^{}\s]*)\}")
GLOB = re.compile(r"[*?\[]")
# A `>` target is written, not read: `cat > "$F"`.
WRITE_TARGET = re.compile(_QUOTED + r"|(>>?\s*(?:" + _QUOTED + r"|[^\s;&|()<>'\"\\])+)")
SUBST_TOKEN = re.compile(_QUOTED + r"|[()]")
INPUT = re.compile(r"(?<!<)<(?![<(&])\s*((?:" + _QUOTED + r"|[^\s;&|()<>'\"\\])+)")
# Stands in for a command substitution's unknown output inside a value.
UNKNOWN = "\x01"
# Stands for the text a pattern's `*` covers, in a name no one typed.
ANY = "\x05"
# The most text the variables of one command may expand to, and their trims may
# read. A list of some hundreds of paths fits; a value that doubles itself, or a
# loop of trims that leave nothing, does not run away.
EXPAND_CHARS = 50_000

# --- separators inside quotes ---
# An escape, a comment, a quoted span, a quote with no partner, or a separator.
TOKEN = re.compile(r"\\[\s\S]|(?<![^\s;&|()])#[^\n]*|\$'(?:[^'\\]|\\[\s\S])*'|'[^']*'"
                   r"|\"(?:[^\"\\]|\\[\s\S])*\"|['\"]|[;&|\n]")
SEPARATOR = re.compile(r"[;&|\n]")
# Holds the place of quoted text, so offsets still fit the text it came from. Before
# a stage is read each run of it becomes one character, still a word of its own
# (`-e 'a|b' -c`), and HOLE, which stands for a dropped backslash, goes (`readable`).
FILL = "\x02"
HOLE = "\x06"
# A flag whose quoted value is a command: `--command="..."`.
COMMAND_FLAG = re.compile(r"(?:^|\s)--[\w-]*(?:command|cmd|exec)=$")
# A flag of `git` or `gh` whose quoted value is prose.
PROSE_FLAG = re.compile(r"(?:^|\s)(?:-[a-zA-Z]*m|--message|-b|--body|-t|--title|-n|--notes|--subject)(?:\s+|=)?$")
# How deep a quoted command inside a quoted command is opened.
DEEPEST = 3

# --- where a stage's output goes ---
SPAN = re.compile(_QUOTED)
# What may stand before a stage's command: a keyword, a bracket, `f()`.
LEAD = re.compile(r"\s*(?:(?:do|then|else|elif|!|time)(?=\s|$)|(\{|if|while|until|for|select|case)(?=\s|$)"
                  r"|(\()|((?:function\s+)?[\w.-]+\s*\(\)))")
CLOSER = re.compile(r"\s*(\}|fi|done|esac)(?=\s|$)")
CLOSES = {"}": ("{",), "fi": ("if",), "esac": ("case",), "done": ("while", "until", "for", "select")}
# Output that reaches the screen or a file before any pipe: these anywhere in the
# stage, or an unquoted stdout redirect.
SHOWN = re.compile(r">\s*['\"]?(?:&2|/dev/(?:stderr|tty|fd/2))")
LONE_AMP = re.compile(r"(?<![<>&|])&(?![>&])")

# Redirections and the heredoc mark, which are no words of the command.
NOT_WORDS = re.compile(r"(?:\d|&)?(?:<<<?-?|>>?|<)\s*&?\s*(?:" + _QUOTED + r"|[^\s;&|()<>'\"\\])+|&\s*$")
SHELLS = {"sh", "bash", "zsh", "dash", "ksh", "ash"}
# ssh's options that leave their value to the next word.
SSH_VALUED = set("BbcDEeFIiJLlmOoPpQRSWw")
CONTAINERS = {"docker", "podman", "nerdctl", "kubectl", "docker-compose"}

# Programs that, as the stage after a reveal flag, show or store the raw value.
# A seatbelt list, not a proof: anything not here is a consumer the reader trusts.
REVEAL_SINKS = {"cat", "tee", "less", "more", "most", "head", "tail", "xxd", "od", "hexdump", "strings",
                "awk", "gawk", "sed", "grep", "egrep", "tr", "cut", "rev", "fold", "nl", "base64", "base32",
                "xargs", "echo", "printf", "sh", "bash", "zsh", "dash", "column", "paste", "sort", "uniq",
                "jq", "yq", "diff", "cmp", "dd", "pbcopy", "xclip", "xsel", "logger", "script", "vim", "vi",
                "nano", "view", "bat", "nc", "curl", "wget"}
# A stdout redirect inside the reveal stage: `>`, `>>`, `1>`, `&>`, `>&2`, `>(...)`.
# (`2>` and `2>&1` move stderr only.)
STDOUT_REDIRECT = re.compile(r"(?:^|[^0-9])>|1>")
# Wrappers before the real program: `sudo -n`, `env A=b`, `nice -n 19`, `time`, ...
_WRAPPERS = {"sudo", "env", "nice", "time", "command", "exec", "nohup", "timeout", "ionice", "stdbuf"}
# The wrapper flags that take a separate argument (`sudo -n` does not; `sudo -u x` does).
_TAKES_ARG = {"sudo": {"-u", "-g", "-C", "-p", "-r", "-t", "-U", "-D", "-h"}, "nice": {"-n"},
              "ionice": {"-c", "-n", "-p"}, "timeout": {"-s", "-k"}, "env": {"-u", "-C"}}


class Config:
    def __init__(self):
        self.include: list[tuple[str, str]] = []   # (pattern, source)
        self.exclude: list[tuple[str, str]] = []
        self.readers: list[tuple[str, list[str]]] = []
        self.reveal: set[str] = set()
        self.pointer = DEFAULT_POINTER
        self.sources: list[str] = []


def _parse(path: str) -> dict | None:
    try:
        # One byte that is not UTF-8 spoils its own line, not the whole file.
        with open(path, encoding="utf-8", errors="replace") as f:
            text = f.read()
    except OSError:
        return None
    out = {"include": [], "exclude": [], "readers": [], "reveal": [], "pointer": None,
           "defaults": True}
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        key, sep, val = line.partition(":")
        key, val = key.strip().lower(), val.strip()
        if sep and key in ("pointer", "reader", "reveal", "defaults"):
            if key == "pointer" and val:
                out["pointer"] = val
            elif key == "reader" and val:
                words = val.split()
                out["readers"].append((words[0], words[1:]))
            elif key == "reveal" and val:
                out["reveal"].extend(val.split())
            elif key == "defaults":
                out["defaults"] = val.lower() not in ("off", "no", "false", "0")
            continue
        line = line.split(" #", 1)[0].strip()
        if line.startswith("!"):
            out["exclude"].append(line[1:].strip())
        else:
            out["include"].append(line)
    return out


def user_file() -> str:
    explicit = os.environ.get("SECRETGUARD_PATHS")
    if explicit:
        return os.path.expanduser(explicit)
    base = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~/.claude")
    return os.path.join(base, "secretguard-paths")


def repo_file(start: str) -> str | None:
    d = os.path.abspath(start)
    while True:
        p = os.path.join(d, REPO_FILE)
        if os.path.isfile(p):
            return p
        parent = os.path.dirname(d)
        if parent == d:
            return None
        d = parent


def load(cwd: str) -> Config:
    cfg = Config()
    parsed = []
    for label, path in (("user", user_file()), ("repo", repo_file(cwd))):
        got = _parse(path) if path else None
        if got is not None:
            parsed.append((f"{label} {path}", got))
    if all(p["defaults"] for _, p in parsed):
        for pat in DEFAULTS:
            (cfg.exclude if pat.startswith("!") else cfg.include).append(
                (pat.lstrip("!"), "built-in default"))
        cfg.sources.append("built-in defaults")
    for src, p in parsed:          # user first, then repo: the repo's pointer wins
        cfg.include += [(x, src) for x in p["include"]]
        cfg.exclude += [(x, src) for x in p["exclude"]]
        cfg.readers += p["readers"]
        cfg.reveal.update(p["reveal"])
        if p["pointer"]:
            cfg.pointer = p["pointer"]
        cfg.sources.append(src)
    return cfg


def _matches(token: str, pattern: str) -> bool:
    if pattern.endswith("/"):
        pattern += "*"
    if "/" not in pattern:
        base = token.rstrip("/").rsplit("/", 1)[-1]
        return fnmatch.fnmatchcase(base, pattern)
    return (fnmatch.fnmatchcase(token, pattern)
            or fnmatch.fnmatchcase(token, "*/" + pattern.lstrip("/")))


def secret_in(text: str, cfg: Config) -> tuple[str, str, str] | None:
    """(path, pattern, source) for the first secret path named in text, else None."""
    if "${" in text:        # `${1:-/x/a.env}` read with its default in place
        text += " " + DEFAULT.sub(r"\1", text)
    for token in PATH_SPLIT.split(text):
        if not token or token[0] in "-!":   # a flag, or a negated glob (`--glob '!*.env'`)
            continue
        hit = next(((p, s) for p, s in cfg.include if _matches(token, p)), None)
        if hit and not any(_matches(token, p) for p, _ in cfg.exclude):
            return token, hit[0], hit[1]
    return None


def braces(word: str) -> list[str]:
    """`.env{,.local}` as the words the shell makes of it, up to 64."""
    done, todo = [], [word]
    while todo and len(done) + len(todo) < 64:
        w = todo.pop()
        m = BRACES.search(w)
        if m:
            todo += [w[:m.start()] + part + w[m.end():] for part in reversed(m.group(1).split(","))]
        else:
            done.append(w)
    return done + todo


def glob_secret(word: str, cfg: Config) -> tuple[str, str, str, str] | None:
    """(word, pattern, source, path) for the secret a glob the shell expands could
    stand for: `.env*` is `.env`.

    A name is made from each pattern and put to the glob. One that names only a
    kind (`*`, `*.pem`) is judged as its own text and no further, or every
    `grep x *` would be refused; so is `.*key`, which is a regular expression far
    oftener than a glob, and one whose glob is in another part of the path. As in the shell, a leading `*` takes no dot file."""
    have = word.rstrip("/").split("/")
    for pattern, source in cfg.include:
        want = [p for p in pattern.split("/") if p] + ["*"] * pattern.endswith("/")
        want = want[1:] if want[0] == "*" and len(want) > 1 else want
        tail = have[-len(want):]
        text = "/".join(tail)
        literal = re.sub(r"\[[^\]]*\]?|[*?/]", "", text)
        if (len(tail) < len(want) or not GLOB.search(text) or re.fullmatch(r"\*(?:\.\w+)?|\.\*.*", text)
                or len(literal) < 2 or not re.search(r"\w", literal)):
            continue
        for fill in ("", ANY):
            name = [w.replace("*", fill).replace("?", ANY) for w in want]
            if all((n[:1] != "." or not GLOB.match(h)) and _fnmatch(n, h) for n, h in zip(name, tail)):
                path = "/".join(have[:-len(want)] + name)
                if not any(_matches(path, p) for p, _ in cfg.exclude):
                    return word, pattern, source, path.replace(ANY, "*")
    return None


def _fnmatch(name: str, pattern: str) -> bool:
    try:
        return fnmatch.fnmatchcase(name, pattern)
    except re.error:        # `[z-a]`, which Python 3.9 will not compile and the shell takes as text
        return False


def expanded_secret(text: str, cfg: Config) -> tuple[str, str, str] | None:
    """A secret named only once the shell expands the globs and braces in text.
    Neither is expanded inside quotes, so a quoted pattern is left out, one cut
    short by the plain split included."""
    if not GLOB.search(text) and "{" not in text:
        return None
    for w in re.split("['\"]", SPAN.sub(" ", text), maxsplit=1)[0].split():
        for word in braces(w):
            if word[0:1] not in ("-", "!", ""):
                for token in PATH_SPLIT.split(word):
                    hit = glob_secret(token, cfg) if GLOB.search(token) else (
                        secret_in(token, cfg) if word != w else None)
                    if hit:
                        return hit[:3]
    return None


def strip_heredocs(cmd: str) -> str:
    """Drop heredoc bodies: their text is data, not commands. A body a shell
    reads is commands, so it stays, less any data heredocs inside it. A `<<`
    whose last line never comes is text (`echo "use <<EOF"`, `$((1 << n))`) and
    hides nothing after it."""
    lines, ends = cmd.split("\n"), {}
    for n, line in enumerate(lines):
        m = TERMINATOR.match(line)
        if m:
            ends.setdefault(m.group(1), []).append(n)
    out, late = [], []
    todo = [(0, len(lines), out)]       # stretches of lines still to read, the next one last
    while todo:
        i, stop, into = todo.pop()
        while i < stop:
            first = i
            while lines[i].endswith("\\") and i + 1 < stop:
                i += 1      # lines the shell joins: `bash \` and then `<<EOF`
            i += 1
            into += lines[first:i]
            line = " ".join(x[:-1] if x.endswith("\\") else x for x in lines[first:i])
            bodies = []
            for count, m in enumerate(HEREDOC.finditer(line)):
                at = ends.get(m.group(2), [])
                k = bisect.bisect_left(at, i)
                if k == len(at) or at[k] >= stop:
                    continue
                # Past the fiftieth on one line none is looked up: each is judged.
                reader = heredoc_reader(line, m.start()) if count < 50 else "shell"
                if reader:      # a script's text is read where no quote is open round it
                    bodies.append((i, at[k], late if reader == "script" else into))
                i = at[k] + 1
                tail = lines[at[k]].strip()[len(m.group(2)):]
                if tail:
                    into.append(tail)
            if bodies:
                todo.append((i, stop, into))
                todo += reversed(bodies)
                break
    return "\n".join(out + late)


@functools.lru_cache(maxsize=4)
def line_stages(line: str) -> tuple[list[Stage], set[Stage]]:
    stages = layout(unquoted_split(line, DEEPEST))
    return stages, set(excused(stages))


def heredoc_reader(line: str, at: int) -> str | None:
    """"shell" when a shell reads the heredoc at that place in line as its commands,
    "script" when it is handed to one as text, None when it is data, or when all
    that the shell prints goes into a digest or a count.

    `commandwords.py` answers the same question for the hooks that look for a
    program. This is a second reading on purpose: that one follows words, and
    what it does not follow (`ssh h` under `sudo`, `bash -o pipefail`) it leaves
    out, where here a miss prints a secret."""
    before = line[:at]
    if AS_SCRIPT.search(before):
        return "script"
    open_quote = None
    for t in TOKEN.finditer(before):        # `ssh h 'bash -s <<EOF`: inside the quote
        if t.group() in ("'", '"'):
            open_quote = t.end()
            break
    line, at = (line[open_quote:], at - open_quote) if open_quote else (line, at)
    stages, counted = line_stages(line)
    n = next((k for k, st in enumerate(stages) if st.start <= at <= st.end), None)
    if n is None or stages[n] in counted:
        return None
    while True:
        st = stages[n]
        if shell_on_stdin(line[st.start:st.end]):
            return "shell"
        n += 1
        if st.after not in PIPE or n == len(stages):
            return None


@functools.lru_cache(maxsize=4096)
def shell_on_stdin(segment: str) -> bool:
    """Whether a stage is a shell that reads its commands from stdin: one with no
    script and no `-c`, or a login shell on another host or for another user."""
    words = runs(NOT_WORDS.sub(" ", segment))
    base = os.path.basename(words[0]) if words else ""
    if base in ("source", "."):
        return words[1:2] == ["/dev/stdin"]
    if base == "busybox":
        words = words[1:]
        base = words[0] if words else ""
    if base not in SHELLS:
        return False
    i = 1
    while i < len(words) and words[i][:1] in ("-", "+") and words[i] not in ("-", "--"):
        if words[i][0] == "-" and words[i][1:2] != "-" and "s" in words[i]:
            return True
        # `-o pipefail`, `-euo pipefail`, `--rcfile f`: the flag's own word.
        i += 2 if re.fullmatch(r"[-+][a-zA-Z]*[oO]|--(?:rcfile|init-file)", words[i]) else 1
    i += words[i:i + 1] == ["--"]
    return i >= len(words) or words[i] in ("-", "/dev/stdin")


def words_in(segment: str) -> list[str]:
    try:
        return shlex.split(segment, comments=False)
    except ValueError:
        return segment.split()


def past_lead(segment: str) -> str:
    """segment from its command on: past `do`, `then`, `{`, `(` and kin."""
    m = LEAD.match(segment)
    while m:
        segment = segment[m.end():]
        m = LEAD.match(segment)
    return segment


def past_wrappers(words: list[str]) -> list[str]:
    """words from the real program on: past `VAR=x`, and wrappers with their flags."""
    i, n = 0, len(words)
    while i < n:
        base = os.path.basename(words[i])
        if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*=.*", words[i]):
            i += 1
        elif base in _WRAPPERS:
            i += 1
            while i < n and (words[i].startswith("-") or re.fullmatch(r"\d+(?:\.\d+)?[smhd]?", words[i])
                             or re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*=.*", words[i])):
                i += 2 if words[i] in _TAKES_ARG.get(base, ()) else 1
        else:
            break
    return words[i:]


def program(segment: str) -> str:
    """The base name of the program a stage runs: past a keyword, `VAR=x`, wrappers
    and their flags, and a Python interpreter (`python3 -I tools/x.py` -> `x.py`)."""
    words = past_wrappers(words_in(past_lead(segment)))
    while words and re.fullmatch(r"python[0-9.]*", os.path.basename(words[0])):
        i = 1
        while i < len(words) and words[i].startswith("-"):
            if words[i] in ("-c", "-m"):
                return "python " + words[i]     # inline code or a module: not a file we know
            i += 2 if words[i] in ("-X", "-W") else 1
        words = past_wrappers(words[i:])
    return os.path.basename(words[0]) if words else ""


def runs(segment: str) -> list[str]:
    """The words a stage runs in the end, through wrappers, `ssh h`, `su`,
    `docker exec` and `sh -c`; `["sh"]` for a login shell nothing was given to
    (`ssh h`, `sudo -i`, `su - app`)."""
    words = words_in(past_lead(segment))
    for _ in range(10):
        rest = past_wrappers(words)
        if not rest:
            return ["sh"] if any(re.match(r"-[a-zA-Z]*[is]|--(?:login|shell)", w) for w in words
                                 ) and "sudo" in map(os.path.basename, words) else []
        base, i = os.path.basename(rest[0]), 1
        if base in ("ssh", "autossh"):
            while i < len(rest) and rest[i].startswith("-"):
                i += 2 if len(rest[i]) == 2 and rest[i][1] in SSH_VALUED else 1
            inner = " ".join(rest[i + 1:]).strip()
        elif base == "su" or base in SHELLS:
            at = next((k for k, w in enumerate(rest) if re.fullmatch(r"-[a-zA-Z]*c", w)), None)
            if at is None and base != "su":
                return rest
            inner = rest[at + 1] if at is not None and at + 1 < len(rest) else ""
        elif base in CONTAINERS and "exec" in rest:
            i = rest.index("exec") + 1
            while i < len(rest) and rest[i].startswith("-"):
                i += 2 if re.fullmatch(r"-[a-z]*[uewnc]|--(?:user|env|workdir|namespace|container)", rest[i]) else 1
            words = [w for w in rest[i + 1:] if w != "--"]
            continue
        else:
            return rest
        if not inner:
            return ["sh"]
        # Of several commands the last is the one whose stdin is still to be read.
        words = words_in([c for c in SEGMENT.split(inner) if c.strip()][-1:][0] if inner.strip(";&| \n") else "")
    return []


def masked_reader(segment: str, cfg: Config) -> bool:
    p = program(segment)
    for name, words in cfg.readers:
        if p != name:
            continue
        if not words or re.search(r"\b" + r"\s+".join(map(re.escape, words)) + r"\b", segment):
            return True
    return False


def reveal_refusal(split: str, cfg: Config, quotes_read: bool) -> str | None:
    """A raw-value flag into a display, a file or no pipe at all is printing it. The
    last is judged only where the split has read the quotes: a plain one ends a stage
    inside a quoted argument, where no pipe can follow."""
    stages = layout(split) if cfg.reveal else []
    for i, st in enumerate(stages):
        seg = readable(st.text)
        flags = cfg.reveal.intersection(w.split("=", 1)[0] for w in seg.split())
        if not flags or not masked_reader(seg, cfg):
            continue
        flag = sorted(flags)[0]
        if STDOUT_REDIRECT.search(seg):
            return (f"Refused: `{flag}` with stdout redirected writes or shows the raw value. "
                    "Pipe it into its consumer, or into sha256sum to compare it.")
        last = st       # the stage whose pipe takes the output: its own, or its group's
        while last.after not in PIPE and last.exit is not None:
            last = last.exit
        if last.after in PIPE:
            onward = (x for x in stages[stages.index(last) + 1:] if not x.blank)
            nxt = program(readable(next(onward, last).text))
            if nxt in REVEAL_SINKS:
                return (f"Refused: `{flag} | {nxt}` prints or stores the raw value; the reader "
                        "cannot see where its pipe goes, so this hook does. Pipe it into its "
                        "consumer, or into sha256sum to compare it.")
        elif quotes_read and last.after != OPEN:
            return (f"Refused: `{flag}` with no pipe after it prints the raw value here. "
                    "Pipe it into its consumer, or into sha256sum to compare it.")
    return None


def without_writes(text: str) -> str:
    """text less its `>` targets. A `>` inside quotes (`grep -e '->'`) starts none."""
    return WRITE_TARGET.sub(lambda m: " " if m.group(1) else m.group(), text)


# The short flags that leave their value to the rest of the word or the next one.
VALUED = {"rg": "efgjmtTABCEMr", "grep": "efmABCdD", "sed": "ef"}
LONG_VALUED = {"regexp", "file", "expression"}


def flags_in(args: str, valued: str) -> Iterator[tuple[str, int]]:
    """(flag, how many words that are no flag came before it) for each flag in args,
    a cluster letter by letter. A flag's value is no flag: `-e -c` looks for `-c`."""
    plain, skip = 0, False
    for w in map(unquote, WORD.findall(args)):
        if skip:
            skip = False
        elif w == "--":
            return
        elif w.startswith("--"):
            name, eq, _ = w[2:].partition("=")
            skip = not eq and name in LONG_VALUED
            yield name, plain
        elif w[0:1] == "-" and len(w) > 1:
            for k, letter in enumerate(w[1:], 2):
                yield letter, plain
                if letter in valued:
                    skip = k == len(w)
                    break
        else:
            plain += 1


def names_only(verb: str, args: str) -> bool:
    """Whether these flags make a printing verb print no contents."""
    if verb in ("grep", "egrep", "fgrep", "rg"):
        return any(f in ("c", "l", "q", "count", "files-with-matches", "quiet", "silent")
                   for f, _ in flags_in(args, VALUED["rg" if verb == "rg" else "grep"]))
    if verb == "sed":       # after a file name, BSD sed takes `-i` for another file and prints the first
        script = 1
        for f, plain in flags_in(args, VALUED["sed"]):
            if f in ("i", "in-place"):
                return plain <= script
            script = 0 if f in ("e", "f", "expression", "file") else script
        return False
    words = " ".join(words_in(args))
    if verb == "cut":           # `cut -d= -f1`: the names in a `NAME=value` file
        return re.search(r"(?:^| )-d ?=", words) is not None and re.search(r"(?:^| )-f ?1(?: |$)", words) is not None
    if verb == "sort":          # written to a file
        return re.search(r"(?:^| )(?:-[a-zA-Z]*o|--output)", words) is not None
    if verb == "diff":
        return re.search(r"(?:^| )(?:-[a-zA-Z]*q|--brief)", words) is not None
    return verb == "dd" and re.search(r"(?:^| )of=", words) is not None


def print_stage(segment: str) -> tuple[str, int, str] | None:
    """(verb, where it starts, the text that names what it reads) for the printing
    verb a stage runs, or None where that verb prints no contents."""
    m = PRINT_VERB.search(segment)
    if m:
        verb, args, named = m.group(1), m.group(2), segment
    else:
        m = DISPLAY.search(segment)
        if not m or os.path.basename((runs(segment) or [""])[0]) != m.group(1):
            return None
        verb, args = m.group(1), segment[m.end():]
        named = " ".join(INPUT.findall(segment))        # `tr a b < F`, `tee < F`
        if verb == "dd":
            named += " " + " ".join(re.findall(r"(?:^|\s)if=(\S+)", args))
        elif verb not in ("tr", "tee"):                 # whose words are sets, and files it writes
            named += " " + without_writes(args)
    return None if names_only(verb, args) else (verb, m.start(1), named)


def blank_substitutions(text: str) -> str:
    """Each `$( )` and backtick span as UNKNOWN. Unlike SUBST this one follows
    nesting and quoted brackets: `V=$(grep '(x)' "$(dirname "$F")/a")` feeds a
    value to a program and prints nothing."""
    out, pos, unclosed = [], 0, 0
    while unclosed < 20:
        start = text.find("$(", pos)
        if start < 0:
            break
        depth, end = 0, -1
        for t in SUBST_TOKEN.finditer(text, start + 1):
            depth += {"(": 1, ")": -1}.get(t.group(), 0)
            if depth == 0 and t.group() == ")":
                end = t.end()
                break
        if end < 0:
            unclosed += 1
            out.append(text[pos:start + 2])
            pos = start + 2
        else:
            out += [text[pos:start], UNKNOWN]
            pos = end
    return re.sub(r"`[^`]*`", UNKNOWN, "".join(out) + text[pos:])


def without_prose(text: str) -> str:
    """text with the messages given to `git` and `gh` (`-m`, `--body`) filled in:
    they are never commands. One holding a substitution is left to be judged, and so
    is a text with a quote that has no partner."""
    out, pos, stage = [], 0, 0
    for t in TOKEN.finditer(text):
        token = t.group()
        if token in ("'", '"'):
            return text
        if len(token) == 1:
            stage = t.end()
        elif (token[0] in "'\"" and re.match(r"\s*(?:\w+=\S*\s+)*(?:git|gh)\s", text[stage:stage + 200])
                and PROSE_FLAG.search(text, max(stage, t.start() - 40), t.start())
                and (token[0] == "'" or not re.search(r"`|\$\(", re.sub(r"\\.", "", token)))):
            out += [text[pos:t.start()], FILL * len(token)]
            pos = t.end()
    return "".join(out) + text[pos:]


def unquoted_split(text: str, level: int = 0) -> str:
    """text, length unchanged, with only the separators that end a stage left in.

    A quoted span holding a separator is a value (after `=`) or an argument of
    a printing verb (a pattern, an awk script), never a path: it is filled in.
    Any other is taken for a command, `ssh h '...'`, and opened: its own stages,
    with the quotes inside it treated the same way. A quote with no partner
    leaves the text as it came."""
    out, pos, verb = [], 0, False
    for t in TOKEN.finditer(text):
        token, gap = t.group(), text[pos:t.start()]
        out.append(gap)
        verb = verb or PRINT_VERB.search(gap) is not None
        pos = t.end()
        if token in ("'", '"'):
            return text
        if token[0] == "#":
            token = FILL * len(token)
        elif token[0] == "\\":
            if token[1:] in ("|", "&", "\n"):     # `\;` stays: it ends a `find -exec`
                token = "  " if token[1] == "\n" else FILL * 2
        elif len(token) == 1:
            verb = False
        elif SEPARATOR.search(token):
            if level == DEEPEST or verb or (text[t.start() - 1:t.start()] == "="
                                            and not COMMAND_FLAG.search(text, max(0, t.start() - 40), t.start())):
                token = FILL * len(token)
            else:
                body = token[1:-1]
                if token[0] == '"':
                    # Kept side by side, so that `\\\"` is still `\"` one level down.
                    body = re.sub(r'(?:\\["\\`])+', lambda m: HOLE * (len(m.group()) // 2)
                                  + re.sub(r"\\(.)", r"\1", m.group()), body)
                token, verb = OPEN + unquoted_split(body, level + 1) + CLOSE, False
        out.append(token)
    return "".join(out) + text[pos:]


def readable(text: str) -> str:
    return re.sub(FILL + "+", FILL, text).replace(HOLE, "")


class Stage:
    """One stage of a split text: its text and place, the separators round it
    (`before` is carried over blank stages, so `a |\\n b` is one pipeline)."""
    __slots__ = ("text", "start", "end", "before", "after", "bare", "blank", "exit", "sure")

    def __init__(self, split: str, start: int, end: int, before: str, after: str):
        self.text, self.start, self.end = split[start:end], start, end
        self.before, self.after = before, after
        self.bare = SPAN.sub(" ", self.text)        # quoted spans out
        self.blank = not self.text.strip(" \t\r" + FILL + HOLE)
        self.exit = None    # the last stage of the innermost group it is in
        self.sure = False   # it runs, once, in this shell: no `if`, loop, `&&`, `( )`, function or quotes

    def leaks(self) -> bool:
        """Whether its output is shown or stored before a pipe could take it."""
        return (STDOUT_REDIRECT.search(self.bare) is not None or LONE_AMP.search(self.bare) is not None
                or SHOWN.search(self.text) is not None
                or re.match(r"\s*(?:sudo\s+)?tee(?=\s|$)", self.text) is not None)


def layout(split: str) -> list[Stage]:
    """The stages of a split text, each told which group it belongs to: `{ }`,
    `( )`, `if`, a loop, `case`, or a quoted command."""
    stages, start, before = [], 0, ""
    for sep in itertools.chain(SEGMENT.finditer(split), [None]):
        end, after = (sep.start(), sep.group()) if sep else (len(split), "")
        st = Stage(split, start, end, before, after)
        stages.append(st)
        if sep:
            start = sep.end()
            before = before if st.blank and after == "\n" else after
    groups: list[tuple[str, list[Stage]]] = []       # the open ones: (kind, its stages)

    def close(kinds: tuple, last: Stage) -> None:
        while any(k in kinds for k, _ in groups):
            kind, inside = groups.pop()
            for st in filter(None, inside):
                if st is not last:
                    st.exit = st.exit or last
            if groups:          # what holds the group holds its last stage
                groups[-1][1].append(last)
            if kind in kinds:
                return

    for st in stages:
        if st.before == CLOSE:
            close((OPEN,), st)
        if st.before == OPEN:
            groups.append((OPEN, []))
        m, pos = LEAD.match(st.text), 0
        st.sure = (not groups or groups[-1][1][:1] == [None]) and st.before not in ("&&", "||", *PIPE)
        while m:
            pos = m.end()
            if m.group(1) or m.group(2):
                kind = m.group(1) or m.group(2)
                # None marks a group that is sure to run here: a plain `{ }`. The
                # list of a `for` is read once, whatever its body does.
                groups.append((kind, [None] if kind == "{" and st.sure else []))
                st.sure = st.sure and kind in ("{", "for")
            elif m.group(3):
                st.sure = False     # `f()`: its body is for later
            m = LEAD.match(st.text, pos)
        if groups:
            groups[-1][1].append(st)
        m = CLOSER.match(st.text)
        if m:
            close(CLOSES[m.group(1)], st)
        depth = 0
        for b in re.findall(r"[()]", SPAN.sub(" ", st.text[pos:])):
            depth += 1 if b == "(" else -1
            if depth < 0:       # `a)` in a `case` closes nothing
                depth = 0
                if groups and groups[-1][0] == "(":
                    close(("(",), st)
    return stages


def excused(stages: list[Stage]) -> list[Stage]:
    """The stages whose output all goes into a digest or a count, through their own
    pipe or the pipe of a group they are in."""
    fed, out, following = {}, {}, None      # by id: a stage fed output digests it; its output is digested
    for st in reversed(stages):
        if not (st.blank and st.before in PIPE and st.after == "\n"):      # `a |` carried on to the next line
            if st.after in PIPE:
                out[id(st)] = not st.leaks() and fed.get(id(following), False)
            else:
                out[id(st)] = (st.exit is not None and not st.leaks() and not st.exit.leaks()
                               and out.get(id(st.exit), False))
            fed[id(st)] = SINK.match(st.text) is not None or (
                # `ssh h '...'`: what it is fed, its first quoted stage reads.
                fed.get(id(following), False) and PRINT_VERB.search(st.text) is None
                if st.after == OPEN else out[id(st)])
            following = st
    return [st for st in stages if out.get(id(st))]


def blank_out(text: str, stages: list[Stage]) -> str:
    """text with those stages' places blank. Its length is unchanged."""
    out, pos = [], 0
    for st in stages:
        out += [text[pos:st.start], " " * (st.end - st.start)]
        pos = st.end
    return "".join(out) + text[pos:]


def unquote(word: str) -> str:
    def piece(m: re.Match) -> str:
        single, double, escaped = m.groups()
        if double is not None:
            return re.sub(r'\\([$"`\\])', r"\1", double)
        return single if single is not None else escaped
    return PIECE.sub(piece, word)


def trim(value: str, op: str, pattern: str) -> str:
    """`${v%pattern}` and its three relatives."""
    cuts = range(len(value) + 1)
    if op in ("%", "##"):           # shortest suffix, longest prefix: the cut nearest the end
        cuts = reversed(cuts)
    for i in cuts:
        if _fnmatch(value[i:] if op[0] == "%" else value[:i], pattern):
            return value[:i] if op[0] == "%" else value[i:]
    return value


class Variables:
    """The values one command gives its own variables, as far as its text shows."""

    def __init__(self, cfg: Config):
        self.cfg = cfg
        self.values: dict[str, list[str]] = {}
        self.left = EXPAND_CHARS

    def expand(self, text: str) -> Iterator[str]:
        """Every reading of text with its known variables filled in; what
        EXPAND_CHARS has no room for is left out."""
        refs = [m for m in REF.finditer(text) if (m.group(1) or m.group(2)) in self.values]
        names = sorted({m.group(1) or m.group(2) for m in refs})
        for combo in itertools.product(*(self.values[n] for n in names)):
            now = dict(zip(names, combo))
            parts, pos = [], 0
            for m in refs:
                value = now[m.group(1) or m.group(2)]
                if m.group(3) and len(value) < 1000:
                    self.left -= len(value)     # a trim costs the value it reads, whatever it leaves
                    if self.left < 0:
                        self.left = 0
                        return
                    value = trim(value, m.group(3), m.group(4))
                parts += [text[pos:m.start()], value]
                pos = m.end()
            size = sum(map(len, parts)) + len(refs) + len(text) - pos + 1
            if size > self.left:
                self.left = 0
                return
            self.left -= size
            yield "".join(parts) + text[pos:]

    def set(self, m: re.Match, may_not_run: bool) -> None:
        if m.group("var"):
            name = m.group("var")
            new = []
            for w in WORD.findall(m.group("list")):
                bare = SPAN.sub("", w)      # the shell expands braces and globs outside quotes only
                for part in braces(w) if "{" in bare else [w]:
                    for v in (v for e in self.expand(unquote(part)) for v in e.split()):
                        hit = glob_secret(v, self.cfg) if GLOB.search(bare) else None
                        new += [v, hit[3]] if hit else [v]
        else:
            name, new = m.group("name"), list(self.expand(unquote(m.group("value"))))
        old = self.values.get(name, []) if may_not_run else []
        self.values[name] = list(dict.fromkeys(old + new))


def replacing(text: str, stages: list[Stage]) -> set[int]:
    """Where in text an assignment stands that is sure to replace the value before
    it: a whole stage, or a `for` list, that runs in this shell."""
    sure, k = set(), 0
    for m in SETS.finditer(text):
        while k < len(stages) and stages[k].end < m.start():
            k += 1
        if k < len(stages) and stages[k].sure and stages[k].after not in PIPE and (
                m.group("var") or ONLY_SETS.match(past_lead(stages[k].text).replace(FILL, "_"))):
            sure.add(m.start())
    return sure


def variable_refusal(text: str, split: str, sure: set[int], cfg: Config
                     ) -> tuple[str, str, tuple[str, str, str]] | None:
    """(verb, word, hit) for the first printing stage whose path is secret once the
    variables this command set are filled in, else None. The values are read from
    text; the stages from split, the same text or its unquoted_split. An assignment
    at a place not in sure may not have run, or not here: its value joins the
    earlier ones."""
    if "$" not in split:
        return None
    stages, start = [], 0
    for sep in itertools.chain(SEGMENT.finditer(split), [None]):
        end = sep.start() if sep else len(split)
        segment = readable(split[start:end])
        stages.append((segment, end, print_stage(segment)))
        if sep:
            start = sep.end()
    if not any(m and REF.search(s) for s, _, m in stages):
        return None
    sets, known, seen, i = list(SETS.finditer(text)), Variables(cfg), set(), 0
    for segment, end, m in stages:
        if not known.left:
            return None
        while i < len(sets) and sets[i].start() < end:
            known.set(sets[i], sets[i].start() not in sure)
            i += 1
        if not m or not known.values:
            continue
        # From the verb on, and what is fed in by `<` before it: `case "$f" in a) cat b`
        # reads b, not "$f".
        args = m[2]
        if args is segment:
            args = " ".join(INPUT.findall(segment[:m[1]])) + " " + without_writes(segment[m[1]:])
        for w in args.split():
            if not REF.search(w):
                continue
            for reading in known.expand(w):
                if reading == w or reading in seen:
                    continue
                # `"$D"/b` is one path, so judged with its quotes out as well.
                hit = (secret_in(reading, cfg) or secret_in(re.sub("['\"]", "", reading), cfg)
                       or expanded_secret(reading, cfg))
                if not hit:
                    seen.add(reading)
                elif not masked_reader(next(known.expand(segment), segment), cfg):
                    return m[0], w, hit
    return None


def written_refusal(text: str, cfg: Config) -> str | None:
    """A refusal for a path written out in text, split at every separator in it.
    The stages that feed a digest or a count are already blank (`excused`)."""
    segments = SEGMENT.split(text)
    for segment in segments:
        if masked_reader(segment, cfg):
            continue        # the stage RUNS the masked reader; its arguments are paths, not output
        m = print_stage(segment)
        hit = (secret_in(m[2], cfg) or expanded_secret(segment[m[1]:] if m[2] is segment else m[2], cfg)) if m else None
        if hit:
            return refusal(m[0], hit, "", cfg)
    return None


def verdict(cmd: str, cfg: Config) -> str | None:
    """Return a refusal reason, or None to allow."""
    cmd = without_prose(strip_heredocs(cmd))
    # A read fed to a program inside $( ) does not print; remove those spans
    # before judging what remains.
    plain, text = SUBST.sub(" ", cmd), blank_substitutions(cmd)
    split = unquoted_split(text)
    why = reveal_refusal(plain, cfg, False)
    if cfg.reveal and not why:      # the second: `--key 'a|b' --reveal f | cat`, no quoted text opened
        why = reveal_refusal(split, cfg, True) or reveal_refusal(unquoted_split(text, DEEPEST), cfg, True)
    if why:
        return why
    # A read whose own pipeline ends in a digest or a count is taken out of both
    # splits; which pipeline that is, only the quote-aware one can say.
    why = written_refusal(readable(blank_out(plain, excused(layout(unquoted_split(plain))))), cfg)
    stages = layout(split)
    counted = excused(stages)
    judged = dict.fromkeys(blank_out(t, counted) for t in (text, split))
    if why is None and split != text:
        why = written_refusal(readable(blank_out(split, counted)), cfg)
    if why:
        return why
    sure = replacing(text, stages)
    for s in judged:
        found = variable_refusal(text, s, sure, cfg)
        if found:
            verb, word, hit = found
            return refusal(verb, hit, f", from `{word}`,", cfg)
    return None


def refusal(verb: str, hit: tuple[str, str, str], origin: str, cfg: Config) -> str:
    path, pattern, source = hit
    path = path.replace(UNKNOWN, "$(...)")
    return (f"Refused: `{verb}` would print a secret file ({path}{origin} matches `{pattern}`, "
            f"{source}). {cfg.pointer} A path that is not secret is exempted with a "
            f"`!` line in {REPO_FILE}.")


def _cwd(data: dict) -> str:
    c = data.get("cwd")
    return c if isinstance(c, str) and os.path.isdir(c) else os.getcwd()


def main(argv: list[str]) -> int:
    if argv[:1] == ["--show"]:
        cfg = load(argv[1] if len(argv) > 1 else os.getcwd())
        print("sources: " + ("; ".join(cfg.sources) or "(none)"))
        for p, s in cfg.include:
            print(f"  secret  {p}    ({s})")
        for p, s in cfg.exclude:
            print(f"  exempt  {p}    ({s})")
        for name, words in cfg.readers:
            print(f"  reader  {' '.join([name, *words])}")
        if cfg.reveal:
            print(f"  reveal  {' '.join(sorted(cfg.reveal))}")
        print(f"pointer: {cfg.pointer}")
        return 0
    if argv[:1] == ["--try"]:
        why = verdict(" ".join(argv[1:]), load(os.getcwd()))
        print(why or "allowed")
        return 1 if why else 0
    try:
        data = json.load(sys.stdin)
        if not isinstance(data, dict):
            return 0
        if data.get("tool_name") not in (None, "Bash"):
            return 0
        cmd = (data.get("tool_input") or {}).get("command") or ""
        if not isinstance(cmd, str):
            return 0
        reason = verdict(cmd, load(_cwd(data)))
    except Exception:
        return 0  # never block on a payload or config we cannot read
    if reason:
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason}}))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
