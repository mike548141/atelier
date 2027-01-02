#!/usr/bin/env python3
"""secretguard -- a Claude Code PreToolUse hook: a Bash command that would
PRINT a secret file is refused, with a pointer to the safe way to get the value.

Why (board 450/010 row 6; first built in an estate child repo, homed here):
the exposures this answers came from an agent reading a whole config file to
get one value, which put every credential in it into the session transcript.
A masked reader existed, but it was optional, and a rule that relies on memory
had already failed twice. A hook does not rely on memory.

What it blocks: a printing verb (cat, head, tail, less, more, strings, xxd, od,
hexdump, awk, sed, grep, egrep, rg, tac, nl, bat, base64, jq, yq) whose stage
names a secret path, anywhere in that stage's text (so `ssh h 'sudo cat x'` and
`bash -c "cat x"` are judged too).

A path held in a shell variable is judged on the values the SAME command gave
that variable, as if each had been written out (board 320/1130):

  - `D=/x/a.env; cat "$D"`, with or without `export`, `local` and kin, quoted
    or not, and `cat "$D/b"` or `cat /x/$F` built from parts;
  - `for f in /x/*.env; do cat "$f"; done`, a glob being read as its own text;
  - `${D}`, and `${f%x}` `${f%%x}` `${f#x}` `${f##x}` with the trim applied; any
    other `${D...}` form is judged on the variable's whole value;
  - a value that holds an earlier variable, resolved in order.

A later plain assignment replaces the value. One inside `if`, `case` or a loop,
or after `&&` or `||`, may not have run, so its value is judged beside the
earlier ones. A test that steers round the secret (`[ "$f" = .env ] && continue`)
is not followed, so such a loop is refused. EXPAND_CHARS bounds the work; past
it a variable is not judged. A variable the command never set is not judged.

A separator inside quotes, an escaped `|` or `&`, or a line ending in a backslash
does not end a stage (board 320/1180), so `grep -E 'A|B' /x/a.env` is one read. A command is judged on two splits and
refused if either refuses: the plain one, at every separator, and one that knows
quotes (`unquoted_split`), where a quoted script or pattern is an argument and
the text of `ssh h '...'` or `bash -c "..."` is commands of its own. Where a
quote has no partner, only the plain split is used.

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
  - `grep`/`rg` with -c, -l or -q, and `sed -i`, which print no contents;
  - `ls`, `stat` and the like, which show names and modes, never contents;
  - heredoc bodies that are data (a commit message, a file). One a shell reads
    (`bash <<EOF`, `cat <<EOF | sh`) is commands, and is judged;
  - a stage that RUNS a configured masked reader (`reader:` below), judged on
    the stage's own program after `sudo`, `env`, `nice`, `VAR=x` and a Python
    interpreter, never on the reader's name appearing somewhere in the text.

What it blocks on a masked reader itself: a configured raw-value flag
(`reveal:` below) whose next stage displays or stores the value (`| cat`,
`| tee`, `| less`, ... REVEAL_SINKS) or whose stdout is redirected (`>`, `>&2`,
`>(...)`). The reader can see only that its stdout is a pipe; this hook can see
what the pipe feeds.

It is a pattern match on command text: a seatbelt, not a wall. A determined
`python -c "print(open(...).read())"` is not caught. Nor is a variable filled by
anything but a plain assignment or a `for` list: `while read f`, command
substitution (`F=$(ls *.env)`), `eval`, an array, `+=`, or a function's `$1`.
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

import fnmatch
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

PRINT_VERB = re.compile(
    r"(?:^|[\s;&|('\"`])(cat|head|tail|less|more|strings|xxd|od|hexdump|awk|sed|"
    r"grep|egrep|rg|tac|nl|bat|base64|jq|yq)\b([^;&|]*)")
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
HEREDOC = re.compile(r"(?<!<)<<(?!<)-?\s*(['\"]?)([A-Za-z_][A-Za-z0-9_]*)\1")
# A heredoc whose reader is a shell: `bash <<EOF`, `ssh h 'bash -s' <<EOF`,
# `cat <<EOF | sh`. Its body is commands. A script named before it
# (`bash a.sh <<EOF`) reads the body as data.
_SHELL = r"(?:ba|z|da|k)?sh"
FED = re.compile(r"(?:^|[\s/'\"(])" + _SHELL + r"(?:\s+-s(?:\s+[^\s|;&<>'\"]+)*|\s+-\S+)*['\"]?\s*(?<!<)<<(?!<)"
                 r"|(?<!<)<<(?!<)[^|]*\|\s*(?:sudo\s+(?:-\S+\s+)*)?(?:[^\s|]*/)?" + _SHELL + r"(?=[\s;&|)]|$)")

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
# The shell keyword a stage starts with, past `do`, `then` and kin.
KEYWORD = re.compile(r"\s*(?:(?:do|then|else|\{|\(|!)\s+)*(if|case|while|until|for|fi|esac|done)\b")
# A `>` target is written, not read: `cat > "$F"`.
WRITE_TARGET = re.compile(r">>?\s*(?:" + _QUOTED + r"|[^\s;&|()<>'\"\\])+")
SUBST_TOKEN = re.compile(_QUOTED + r"|[()]")
# Stands in for a command substitution's unknown output inside a value.
UNKNOWN = "\x01"
# The most text the variables of one command may expand to. A list of some
# hundreds of paths fits; a value that doubles itself does not run away.
EXPAND_CHARS = 50_000

# --- separators inside quotes ---
# An escape, a comment, a quoted span, a quote with no partner, or a separator.
TOKEN = re.compile(r"\\[\s\S]|(?<![^\s;&|()])#[^\n]*|\$'(?:[^'\\]|\\[\s\S])*'|'[^']*'"
                   r"|\"(?:[^\"\\]|\\[\s\S])*\"|['\"]|[;&|\n]")
SEPARATOR = re.compile(r"[;&|\n]")
# Holds the place of quoted text, so offsets still fit the text it came from.
# Taken out again before a stage is read.
FILL = "\x02"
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
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except (OSError, UnicodeDecodeError):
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
    for token in PATH_SPLIT.split(text):
        if not token or token[0] in "-!":   # a flag, or a negated glob (`--glob '!*.env'`)
            continue
        hit = next(((p, s) for p, s in cfg.include if _matches(token, p)), None)
        if hit and not any(_matches(token, p) for p, _ in cfg.exclude):
            return token, hit[0], hit[1]
    return None


def strip_heredocs(cmd: str) -> str:
    """Drop heredoc bodies: their text is data, not commands. A body a shell
    reads (FED) is commands, so it stays, less any data heredocs inside it."""
    lines, out, i = cmd.split("\n"), [], 0
    while i < len(lines):
        line = lines[i]
        out.append(line)
        i += 1
        fed = FED.search(line) is not None
        for _q, tag in HEREDOC.findall(line):
            start = i
            while i < len(lines) and lines[i].strip() != tag:
                i += 1
            if fed:
                out.append(strip_heredocs("\n".join(lines[start:i])))
            i += 1  # the terminator line
    return "\n".join(out)


def program(segment: str) -> str:
    """The base name of the program a stage runs: past `VAR=x`, wrappers and
    their flags, and a Python interpreter (`python3 -I tools/x.py` -> `x.py`)."""
    try:
        words = shlex.split(segment, comments=False)
    except ValueError:
        words = segment.split()
    i, n = 0, len(words)
    while i < n:
        w = words[i]
        base = os.path.basename(w)
        if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*=.*", w):
            i += 1
        elif base in _WRAPPERS:
            i += 1
            while i < n and (words[i].startswith("-") or re.fullmatch(r"\d+(?:\.\d+)?[smhd]?", words[i])
                             or re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*=.*", words[i])):
                i += 2 if words[i] in _TAKES_ARG.get(base, ()) else 1
        elif re.fullmatch(r"python[0-9.]*", base):
            i += 1
            while i < n and words[i].startswith("-"):
                if words[i] in ("-c", "-m"):
                    return "python " + words[i]     # inline code or a module: not a file we know
                i += 2 if words[i] in ("-X", "-W") else 1
        else:
            return base
    return ""


def masked_reader(segment: str, cfg: Config) -> bool:
    p = program(segment)
    for name, words in cfg.readers:
        if p != name:
            continue
        if not words or re.search(r"\b" + r"\s+".join(map(re.escape, words)) + r"\b", segment):
            return True
    return False


def reveal_refusal(segments: list[str], cfg: Config) -> str | None:
    """A raw-value flag into a display or a file is printing it, pipe or no pipe."""
    if not cfg.reveal:
        return None
    for i, seg in enumerate(segments):
        flags = cfg.reveal.intersection(seg.split())
        if not flags or not masked_reader(seg, cfg):
            continue
        flag = sorted(flags)[0]
        if STDOUT_REDIRECT.search(seg):
            return (f"Refused: `{flag}` with stdout redirected writes or shows the raw value. "
                    "Pipe it into its consumer, or into sha256sum to compare it.")
        nxt = program(segments[i + 1].lstrip("&")) if i + 1 < len(segments) else ""
        if nxt in REVEAL_SINKS:
            return (f"Refused: `{flag} | {nxt}` prints or stores the raw value; the reader "
                    "cannot see where its pipe goes, so this hook does. Pipe it into its "
                    "consumer, or into sha256sum to compare it.")
    return None


def print_stage(segment: str) -> re.Match | None:
    """The printing verb a stage runs, or None where that verb prints no contents."""
    m = PRINT_VERB.search(segment)
    if not m:
        return None
    verb, args = m.group(1), m.group(2)
    if verb in ("grep", "egrep", "rg") and re.search(r"\s-[a-zA-Z]*[clq]", " " + args):
        return None
    if verb == "sed" and re.search(r"(?:^|\s)(?:-[a-zA-Z]*i|--in-place)", args):
        return None
    return m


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
            if verb or text[t.start() - 1:t.start()] == "=" or level == DEEPEST:
                token = FILL * len(token)
            else:
                body = token[1:-1]
                if token[0] == '"':
                    body = re.sub(r'\\(["\\`])', FILL + r"\1", body)
                token, verb = OPEN + unquoted_split(body, level + 1) + CLOSE, False
        out.append(token)
    return "".join(out) + text[pos:]


class Stage:
    """One stage of a split text: its text and place, the separators round it
    (`before` is carried over blank stages, so `a |\\n b` is one pipeline)."""
    __slots__ = ("text", "start", "end", "before", "after", "bare", "blank", "exit")

    def __init__(self, split: str, start: int, end: int, before: str, after: str):
        self.text, self.start, self.end = split[start:end], start, end
        self.before, self.after = before, after
        self.bare = SPAN.sub(" ", self.text)        # quoted spans out
        self.blank = not self.text.strip(" \t\r" + FILL)
        self.exit = None    # the last stage of the innermost group it is in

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
            for st in inside:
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
        while m:
            pos = m.end()
            if m.group(1) or m.group(2):
                groups.append((m.group(1) or m.group(2), []))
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
        if fnmatch.fnmatchcase(value[i:] if op[0] == "%" else value[:i], pattern):
            return value[:i] if op[0] == "%" else value[i:]
    return value


class Variables:
    """The values one command gives its own variables, as far as its text shows."""

    def __init__(self):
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
                    value = trim(value, m.group(3), m.group(4))
                parts += [text[pos:m.start()], value]
                pos = m.end()
            size = sum(map(len, parts)) + len(text) - pos + 1
            if size > self.left:
                self.left = 0
                return
            self.left -= size
            yield "".join(parts) + text[pos:]

    def set(self, m: re.Match, may_not_run: bool) -> None:
        if m.group("var"):
            name = m.group("var")
            new = [v for w in WORD.findall(m.group("list")) for e in self.expand(unquote(w))
                   for v in e.split()]
        else:
            name, new = m.group("name"), list(self.expand(unquote(m.group("value"))))
        old = self.values.get(name, []) if may_not_run else []
        self.values[name] = list(dict.fromkeys(old + new))


def variable_refusal(text: str, split: str, cfg: Config) -> tuple[str, str, tuple[str, str, str]] | None:
    """(verb, word, hit) for the first printing stage whose path is secret once the
    variables this command set are filled in, else None. The values are read from
    text; the stages from split, the same text or its unquoted_split."""
    if "$" not in split:
        return None
    stages, start, before = [], 0, ""
    for sep in itertools.chain(SEGMENT.finditer(split), [None]):
        end = sep.start() if sep else len(split)
        segment = split[start:end].replace(FILL, "")
        stages.append((segment, end, before, print_stage(segment)))
        if sep:
            start, before = sep.end(), sep.group()
    if not any(m and REF.search(s, m.start(1)) for s, _, _, m in stages):
        return None
    sets = list(SETS.finditer(text))
    known, depth, seen, i = Variables(), 0, set(), 0
    for segment, end, before, m in stages:
        if not known.left:
            return None
        k = KEYWORD.match(segment)
        word = k.group(1) if k else ""
        if word in ("fi", "esac", "done"):
            depth = max(0, depth - 1)
        elif word and word != "for":
            depth += 1
        while i < len(sets) and sets[i].start() < end:
            known.set(sets[i], depth > 0 or before in ("&&", "||"))
            i += 1
        if word == "for":
            depth += 1          # after its own variable: the list itself always runs
        if not m or not known.values:
            continue
        # From the verb on: `case "$f" in a) cat b` reads b, not "$f".
        args = WRITE_TARGET.sub(" ", segment[m.start(1):])
        for w in args.split():
            if not REF.search(w):
                continue
            for reading in known.expand(w):
                if reading == w or reading in seen:
                    continue
                # `"$D"/b` is one path, so judged with its quotes out as well.
                hit = secret_in(reading, cfg) or secret_in(re.sub("['\"]", "", reading), cfg)
                if not hit:
                    seen.add(reading)
                elif not masked_reader(next(known.expand(segment), segment), cfg):
                    return m.group(1), w, hit
    return None


def written_refusal(text: str, cfg: Config) -> str | None:
    """A refusal for a path written out in text, split at every separator in it.
    The stages that feed a digest or a count are already blank (`excused`)."""
    segments = SEGMENT.split(text)
    if not secret_in(text, cfg):
        return None
    for segment in segments:
        if masked_reader(segment, cfg):
            continue        # the stage RUNS the masked reader; its arguments are paths, not output
        m = print_stage(segment)
        hit = secret_in(segment, cfg) if m else None
        if hit:
            return refusal(m.group(1), hit, "", cfg)
    return None


def verdict(cmd: str, cfg: Config) -> str | None:
    """Return a refusal reason, or None to allow."""
    cmd = strip_heredocs(cmd)
    # A read fed to a program inside $( ) does not print; remove those spans
    # before judging what remains.
    plain, text = SUBST.sub(" ", cmd), blank_substitutions(cmd)
    split = unquoted_split(text)
    why = reveal_refusal(SEGMENT.split(plain), cfg)
    if cfg.reveal and not why and split != text:
        why = (reveal_refusal(SEGMENT.split(split.replace(FILL, "")), cfg)
               # `--key 'a|b' --reveal f | cat`: no quoted text opened
               or reveal_refusal(SEGMENT.split(unquoted_split(text, DEEPEST).replace(FILL, "")), cfg))
    if why:
        return why
    # A read whose own pipeline ends in a digest or a count is taken out of both
    # splits; which pipeline that is, only the quote-aware one can say.
    why = written_refusal(blank_out(plain, excused(layout(unquoted_split(plain)))), cfg)
    counted = excused(layout(split))
    judged = dict.fromkeys(blank_out(t, counted) for t in (text, split))
    if why is None and split != text:
        why = written_refusal(blank_out(split, counted).replace(FILL, ""), cfg)
    if why:
        return why
    for s in judged:
        found = variable_refusal(text, s, cfg)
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
