"""commandwords -- how a guard reads a shell command: the one tokeniser for the
hooks that judge commands before they run (`modelguard.py`, `sessionguard.py`).

Two layers:

  - the pieces `modelguard.py` grew over several cold passes, moved here
    unchanged: heredoc bodies out (`strip_heredocs`), comments out and command
    substitutions lifted (`scan`), words (`tokens`), simple commands
    (`segments`), and the wrapper tables that find the program a line runs;
  - `commands()`, which walks a whole command line and yields every simple
    command it can see being run, through `sudo`, `env`, `bash -c`, `ssh`,
    `docker exec`, `xargs`, `$( )` and kin, so a rule is a test of one program
    and its words and never has to parse.

It is a reading of the text, not a shell: an alias, a script file, a variable
set elsewhere, and the code inside `python3 -c` are not seen.

A live hook imports this on every tool call, under Python 3.9 as well as newer
ones: standard library only, nothing at import but tables, and a change to the
first layer changes what `modelguard.py` refuses. Its name sorts before both
hooks on purpose: git writes files in path order, so when an update lands this
file is there before a hook that needs it.

Tests: tools/test_commandwords.py, and tools/test_modelguard.py for the first
layer.
"""
import itertools
import os
import re
import shlex

SEPARATORS = set(";&|()\n")
ASSIGN = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*=")
REDIRECT = re.compile(r"[<>&]+")
VAR_IN = re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_]*)\}|\$([A-Za-z_][A-Za-z0-9_]*)")
SHELL_C = re.compile(r"-[A-Za-z]*c[A-Za-z]*")
HEREDOC = re.compile(r"(?<!<)<<(?!<)-?\s*(['\"]?)([A-Za-z_][A-Za-z0-9_]*)\1")
# The same, with the rarer spellings of a tag.
HEREDOC_WIDE = re.compile(r"(?<!<)<<(?!<)-?\s*\\?(['\"]?)([A-Za-z_][A-Za-z0-9_.-]*)\1")
ARITH = re.compile(r"\$?\(\((?:[^()]|\([^()]*\))*\)\)")
# Programs whose `-c`, `-e` or stdin is program text.
INTERPRETER = re.compile(r"(?:python[\d.]*|node|nodejs|deno|bun|perl|ruby|osascript)")
SHELLS = {"bash", "sh", "zsh", "dash", "ksh", "fish"}
# Words that precede a command and are skipped to reach it.
SKIP_KEYWORDS = {"if", "then", "else", "elif", "do", "while", "until", "!",
                 "{", "}", "coproc"}
# Segments headed by these hold no command of their own (`for x in a b`).
DATA_KEYWORDS = {"for", "case", "select", "done", "fi", "esac",
                 "in", "[[", "]]"}
# Wrappers: run the rest of the words as the command. Value-taking options
# per wrapper, so `sudo -u name claude` reaches `claude`, not `name`.
WRAPPER_OPTS = {
    "env": {"-u", "-C", "-P", "--unset", "--chdir"},
    "nohup": set(), "exec": {"-a"}, "builtin": set(), "time": set(),
    "nice": {"-n"}, "caffeinate": {"-t", "-w"},
    "sudo": {"-u", "-g", "-C", "-D", "-h", "-p", "-r", "-t", "-U", "-T"},
    "doas": {"-u", "-C"},
    "xargs": {"-I", "-L", "-n", "-P", "-s", "-d", "-E", "-a", "-J", "-R", "-S"},
    "timeout": {"-s", "-k", "--signal", "--kill-after"},
    "gtimeout": {"-s", "-k", "--signal", "--kill-after"},
    "stdbuf": {"-i", "-o", "-e"}, "ionice": {"-c", "-n", "-p"},
    "taskset": {"-c"}, "chrt": set(), "setsid": set(), "unbuffer": set(),
    "watch": {"-n", "-d"}, "flock": {"-w", "-E"},
    "npx": {"-p", "--package"}, "bunx": {"-p", "--package"},
    # PK13: a multiplexer's or a service runner's own options, so the word
    # after them is the command it runs (`screen -dm claude -p x`).
    # `-r`, `-x` and `-ls` take a session's name and run nothing (DP9);
    # `-L` turns logging on and takes no value, `-Logfile` does.
    "screen": {"-S", "-t", "-c", "-e", "-p", "-h", "-T", "-s", "-Logfile",
               "-r", "-R", "-x", "-ls", "-list", "-wipe"},
    # 210/650: runners that start the command after their own options and a
    # socket or session name (`dtach -c sock claude`, `abduco -c w claude`);
    # their attach modes take the name and run nothing (`abduco -a claude`).
    "dtach": {"-a", "-A", "-c", "-n", "-N", "-p", "-e", "-r"},
    "abduco": {"-a", "-A", "-c", "-n", "-e"},
    "reattach-to-user-namespace": set(),
    "systemd-run": {"-u", "--unit", "-p", "--property", "-E", "--setenv",
                    "--description", "--slice", "--uid", "--gid", "-M",
                    "--machine", "-H", "--host", "--working-directory",
                    "--service-type", "--on-active", "--on-calendar",
                    "--on-boot", "--on-startup", "--on-unit-active",
                    "--on-unit-inactive", "--timer-property"},
}
# Wrappers whose short options cluster as getopt reads them, so the value of
# `-dmS name` or `-ds name` is the word after the cluster (DP9).
CLUSTERED = {"screen"}
# What a process substitution leaves in its place: a path the shell reads.
PSUB = "/dev/fd/psub"
# What every substitution leaves beside it: a mark naming it, so the text its
# `echo` printed is read only where that substitution is what a shell runs,
# not wherever a later `-c` or `eval` appears (DP9).
SUB_MARK = re.compile(r"\x00(\d+)\x00")
_SUB_IDS = itertools.count()
# Positional words a wrapper takes before the command (`timeout 60 cmd`).
WRAPPER_POSITIONALS = {"timeout": 1, "gtimeout": 1, "taskset": 1, "chrt": 1,
                       "flock": 1}
# ssh's options that take a value: the word after them is data, not the
# destination (210/570). The first other word is the destination; the rest
# is the remote command, read as code.
SSH_OPTS = set("BbcDEeFIiJLlmOoPpQRSWw")
SHELL_FED = re.compile(
    r"(?:^|[;&|(])\s*(?:[A-Za-z_][A-Za-z0-9_]*=\S*\s+)*"
    r"(?:(?:sudo|env|nohup|exec|command|time|nice)\s+(?:-\S+\s+)*)*"
    r"(?:\S*/)?(?:bash|sh|zsh|dash|ksh|at|batch)\b")


def strip_heredocs(cmd, bodies=None):
    """Drop heredoc bodies: their text is data (a commit message, a file),
    not commands, and may mention `claude -p` harmlessly. A body fed to a
    shell (`bash <<EOF`, `cat <<EOF | sh`) is code: it is returned to be read.

    Given a list as `bodies`, every (tag, body) is added to it and the caller
    decides which are code. Tags are then read more widely (`<<\\EOF`,
    `<<'END-1'`), and a `<<` whose terminator never comes is taken for text,
    not a heredoc, so it hides nothing after it."""
    lines, out, code, i = cmd.split("\n"), [], [], 0
    while i < len(lines):
        line = lines[i]
        out.append(line)
        i += 1
        fed = bool(SHELL_FED.search(line))
        for _q, tag in (HEREDOC if bodies is None else HEREDOC_WIDE).findall(line):
            body = []
            if bodies is not None and not any(x.strip() == tag for x in lines[i:]):
                continue
            while i < len(lines) and lines[i].strip() != tag:
                body.append(lines[i])
                i += 1
            i += 1  # the terminator line
            if bodies is not None:
                bodies.append((tag, "\n".join(body)))
            if fed:
                code.append("\n".join(body))
    return "\n".join(out), code


def scan(cmd, inline=False):
    """One quote-aware pass: drop comments (an unquoted `#` that starts a
    word, as the shell does, not shlex's `#` anywhere), and lift out command
    substitutions (`$( )`, backticks) to be read as commands of their own.
    Single-quoted text is literal and left alone. Each substitution leaves a
    mark in its place; `spans` pairs each mark's number with its text.

    `inline` leaves the mark exactly where the substitution stood, so
    `pid=$(x)` stays one word and `kill $(x) 12` one command."""
    out, spans, i, n, sq, dq = [], [], 0, len(cmd), False, False
    while i < n:
        c = cmd[i]
        if sq:
            out.append(c)
            sq = c != "'"
            i += 1
            continue
        if c == "\\" and i + 1 < n:
            out.append(cmd[i:i + 2])
            i += 2
            continue
        if c == "'" and not dq:
            sq = True
        elif c == '"':
            dq = not dq
        elif c == "#" and not dq and (i == 0 or cmd[i - 1] in " \t\n;&|()"):
            j = cmd.find("\n", i)
            i = n if j < 0 else j
            continue
        elif c == "`":
            j = cmd.find("`", i + 1)
            j = n if j < 0 else j
            k = next(_SUB_IDS)
            spans.append((k, cmd[i + 1:j]))
            mark = "\x00%d\x00" % k
            out.append(mark if inline else " " + mark + " " if dq else " " + mark + " ; ")
            i = j + 1
            continue
        elif (c == "$" or (c in "<>" and not dq)) and cmd.startswith("(", i + 1):
            # `$( )`, and a process substitution `<( )` / `>( )` (PK13d).
            psub = c != "$"
            depth, j = 0, i + 1
            while j < n:
                if cmd[j] == "(":
                    depth += 1
                elif cmd[j] == ")":
                    depth -= 1
                    if depth == 0:
                        break
                j += 1
            k = next(_SUB_IDS)
            spans.append((k, cmd[i + 2:j]))
            mark = "\x00%d\x00" % k
            out.append(" " + PSUB + mark + " " if psub
                       else mark if inline
                       else " " + mark + " " if dq else " " + mark + " ; ")
            i = j + 1
            continue
        out.append(c)
        i += 1
    return "".join(out), spans


def tokens(cmd):
    lex = shlex.shlex(cmd, posix=True, punctuation_chars=";&|()<>\n")
    lex.whitespace = " \t\r"
    lex.whitespace_split = True
    lex.commenters = ""
    return list(lex)


def segments(toks):
    """Yield (words, the separator before them)."""
    seg, sep = [], None
    for t in toks:
        if t and set(t) <= SEPARATORS:
            if seg:
                yield seg, sep
            seg, sep = [], t
        else:
            seg.append(t)
    if seg:
        yield seg, sep


def strip_command_opts(args):
    """`command`'s own leading options; None for a lookup (`-v`, `-V`)."""
    rest = list(args)
    while rest and rest[0].startswith("-") and rest[0] != "-":
        a = rest.pop(0)
        if a == "--":
            break
        if "v" in a[1:] or "V" in a[1:]:
            return None
    return rest


def takes_value(opt, vals, clustered=True):
    """Whether short option word `opt` leaves its value to the next word: it is
    a value-taking option, or (getopt) a cluster such as `-ds` whose first
    value-taking letter is its last, so `-dsw` carries its value itself."""
    if opt in vals:
        return True
    if not clustered or not re.fullmatch(r"-[A-Za-z]{2,}", opt):
        return False
    for k, ch in enumerate(opt[1:], 1):
        if "-" + ch in vals:
            return k == len(opt) - 1
    return False


def past_options(head, args, stop=None, opts=WRAPPER_OPTS):
    """The words a wrapper runs: past its own options and their values, and the
    positional words it takes first. A word `stop` accepts is never skipped as
    one of those (`timeout claude` names the binary, not a duration)."""
    vals = opts.get(head, set())
    npos = WRAPPER_POSITIONALS.get(head, 0)
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--":
            i += 1
            break
        if a.startswith("-") and len(a) > 1:
            i += 2 if takes_value(a, vals, head in CLUSTERED) else 1
            continue
        if npos and not (stop and stop(a)):
            npos -= 1
            i += 1
            continue
        break
    return args[i:]


def printed(args):
    """What `echo`/`printf` prints: its words past its own leading options
    (`-n`, `-e`), a dashed word after them kept (`claude --version`, DP9)."""
    i = 0
    while i < len(args) and args[i].startswith("-") and len(args[i]) > 1:
        i += 1
        if args[i - 1] == "--":
            break
    return " ".join(args[i:]).replace("\\n", "\n")


# --- the walker -----------------------------------------------------------

# Wrappers only `commands()` opens: added here, not to WRAPPER_OPTS, because
# that table also decides what modelguard refuses.
WALK_OPTS = dict(WRAPPER_OPTS)
WALK_OPTS.update({
    "nsenter": {"-t", "--target", "-S", "--setuid", "-G", "--setgid"},
    "busybox": set(), "parallel": {"-j", "--jobs", "-a", "--arg-file"},
    "gosu": set(), "chroot": set(), "gnice": {"-n"},
})
# `gosu user cmd`, `chroot dir cmd`.
WALK_POSITIONALS = {"gosu": 1, "chroot": 1}
CONTAINER_HEADS = {"docker", "podman", "nerdctl", "kubectl", "docker-compose"}
# The options of `docker` and kin that leave their value to the next word.
# One missing here costs a miss, never a false block: its value is read as the
# container and the container as the program.
CONTAINER_VALUED = {
    "-H", "--host", "--context", "-l", "--log-level", "-f", "--file", "-p",
    "--publish", "--project-name", "--project-directory", "--profile", "-n",
    "--namespace", "-c", "--container", "-e", "--env", "--env-file", "-u",
    "--user", "-w", "--workdir", "--detach-keys", "-v", "--volume", "--mount",
    "--name", "--network", "--net", "--entrypoint", "--pid", "--ipc",
    "--platform", "--label", "-h", "--hostname", "--add-host", "--cap-add",
    "--cap-drop", "--security-opt", "--device", "--gpus", "--memory", "-m",
    "--cpus", "--restart", "--dns", "--tmpfs", "--ulimit", "--shm-size",
    "--pull", "--log-driver", "--log-opt", "--volumes-from", "--link",
    "--expose", "--group-add", "--cgroupns", "--userns", "--index",
}
# `ssh "${OPTS[@]}" host cmd`: a list of options, not the host.
ARRAY_WORD = re.compile(r"\$\{\w+\[[@*]\]\}")
WALK_DEPTH = 6


class Command:
    """One simple command a command line runs.

    name    the program's base name; "" for a line that only sets variables
    words   the program and its arguments, redirections taken out, as written
            (a variable unexpanded, a substitution as its SUB_MARK)
    sets    [(name, value)] assigned before it, or by it when name is ""
    redirs  [(operator, target)]
    feeds   the earlier commands of its pipeline, nearest last
    stdin   True where its arguments come from stdin (it was run by `xargs`)
    opened  True where it only runs another command, yielded after it
    walk    the Walk it came from: `subs`, `values`, `expand()`
    """
    __slots__ = ("name", "words", "sets", "redirs", "feeds", "stdin", "opened", "walk",
                 "values")

    def __init__(self, walk, name, words, sets, redirs, feeds, stdin):
        self.walk, self.name, self.words, self.sets = walk, name, words, sets
        self.redirs, self.feeds, self.stdin, self.opened = redirs, feeds, stdin, False
        self.values = dict(walk.values)

    def expand(self, word):
        """`word` with the variables this command line had set by here."""
        return VAR_IN.sub(lambda m: self.values.get(m.group(1) or m.group(2), m.group(0)), word)

    def made_by(self, word):
        """The commands inside the substitutions standing in `word`."""
        return [c for k in SUB_MARK.findall(word) for c in self.walk.subs.get(int(k), [])]


class Walk:
    def __init__(self):
        self.subs = {}      # a substitution's number: the commands it runs
        self.values = {}    # NAME: the plain value this text last gave it
        self.bodies = []    # (tag, body) of every heredoc
        self.files = {}     # a file this text wrote from a heredoc: its body, until
        #                     it is first run (a script that runs itself ends there)
        self.unread = False  # some text was nested past WALK_DEPTH

    def text(self, cmd, depth=0, feeds=()):
        """Yield every Command in `cmd`, in the order the text gives them."""
        if depth > WALK_DEPTH:
            self.unread = True
            return
        cmd = ARITH.sub("1", cmd.replace("\\\n", " "))
        cmd, _fed = strip_heredocs(cmd, self.bodies)
        cmd, spans = scan(cmd, inline=True)
        for k, body in spans:
            self.subs[k] = list(self.text(body, depth + 1))
            for c in self.subs[k]:
                yield c
        line, array = [], None
        # `ps |` at the end of a line carries its pipeline on to the next.
        for seg, sep in segments(words_of(re.sub(r"\|[ \t]*\n\s*", "| ", cmd))):
            if array is not None and sep and sep.startswith("("):
                # `pids=(1 2)`: the list is the value, not a command.
                array.sets[-1] = (array.sets[-1][0], " ".join(seg))
                self.remember(array.sets[-1:])
                array = None
                continue
            array = None
            if not sep or sep.strip("()\n") not in ("|", "|&"):
                line = []
            stage = []
            for c in self.simple(seg, depth, list(feeds) + line):
                yield c
                stage.append(c)
            line += stage
            if not stage[0].name and stage[0].sets and not stage[0].sets[-1][1]:
                array = stage[0]

    def remember(self, sets):
        for name, value in sets:
            if "$" in value or "\x00" in value:
                self.values.pop(name, None)     # not known from the text
            else:
                self.values[name] = value

    def simple(self, seg, depth, feeds, stdin=False):
        words, redirs = redirections(seg)
        sets = []
        while words:
            if words[0] in SKIP_KEYWORDS:
                words.pop(0)
            elif ASSIGN.match(words[0]):
                name, _, value = words.pop(0).partition("=")
                sets.append((name, value))
            else:
                break
        if words and words[0] == "function":
            words = words[2:]
            if words[:1] == ["{"]:
                words.pop(0)
        self.remember(sets if not words else [])
        raw = words[0] if words else ""
        cmd = Command(self, "", words, sets, redirs, feeds, stdin)
        if "$" in raw:
            full = cmd.expand(raw)
            # `K='kill -9'; $K 12`: an unquoted variable splits into words.
            words = cmd.words = (full.split() or [raw]) + words[1:]
            raw = words[0]
        cmd.name = os.path.basename(raw) if raw not in (".", "..") else raw
        if cmd.name in ("export", "local", "declare", "typeset", "readonly"):
            pairs = [w.partition("=") for w in words[1:] if ASSIGN.match(w)]
            cmd.sets = sets + [(n, v) for n, _, v in pairs]
            self.remember(cmd.sets)
        if cmd.name in ("cat", "tee"):
            into = [t for op, t in redirs if op == ">"] + words[1:] * (cmd.name == "tee")
            for body in self.heredocs(cmd):
                self.files.update((cmd.expand(t), body) for t in into)
        inner = self.inside(cmd, depth)
        cmd.opened = inner is not None
        yield cmd
        for c in inner or ():
            yield c

    def inside(self, cmd, depth):
        """The commands `cmd` itself runs, or None where it runs none we read."""
        name, args = cmd.name, cmd.words[1:]

        def nested(text, feeds=None):
            # Inside double quotes `\$` defers a `$` to the shell that gets it.
            text = text.replace("\\$", "$").replace("\\`", "`")
            return self.text(text, depth + 1, cmd.feeds if feeds is None else feeds)

        def run(words, stdin=cmd.stdin):
            if not words:
                return None
            if len(words) == 1 and re.search(r"\s", words[0]):
                return nested(words[0])         # `watch 'a | b'`
            # Not a level deeper: a wrapper taken off leaves fewer words.
            return self.simple(words, depth, cmd.feeds, stdin)

        if name in SHELLS:
            for i, a in enumerate(args[:-1]):
                if SHELL_C.fullmatch(a):
                    return nested(args[i + 1])
            script = next((a for a in args if a[:1] not in "-+"), None)
            if script is None or "-s" in args:
                return self.piped_script(cmd, depth)
            # `cat > x.sh <<EOF ... EOF` and then `bash x.sh`.
            body = self.files.pop(cmd.expand(script), None)
            return None if body is None else nested(body)
        if name in ("eval", "trap"):
            return nested(" ".join(args) if name == "eval" else args[0]) if args else None
        if name in ("ssh", "autossh"):
            i = 0
            while i < len(args) and args[i] != "--" and (
                    args[i].startswith("-") or ARRAY_WORD.fullmatch(args[i])):
                i += 2 if len(args[i]) == 2 and args[i][1] in SSH_OPTS else 1
            rest = args[i + 1:] if args[i:i + 1] != ["--"] else args[i + 2:]
            if rest:
                # Its heredoc is the remote command's, if that is a shell.
                tags = "".join(" %s %s" % (op, t) for op, t in cmd.redirs if op.startswith("<"))
                return nested(" ".join(rest) + tags)
            return self.piped_script(cmd, depth) if args else None
        if name in CONTAINER_HEADS:
            return run(container_command(args))
        if name == "find":
            runs = [i for i, a in enumerate(args) if a in ("-exec", "-execdir", "-ok", "-okdir")]
            return itertools.chain(*[run(args[i + 1:]) or () for i in runs]) if runs else None
        if name == "command":
            return run(strip_command_opts(args))
        if name == "env":
            for flag in ("-S", "--split-string"):
                if flag in args:
                    return nested(" ".join(args[args.index(flag) + 1:]))
        if name in ("su", "runuser") and "-c" in args[:-1]:
            return nested(args[args.index("-c") + 1])
        if name in WALK_OPTS:
            rest = past_options(name, args, opts=WALK_OPTS)[WALK_POSITIONALS.get(name, 0):]
            return run(rest, cmd.stdin or name in ("xargs", "parallel"))
        return None

    def heredocs(self, cmd):
        """The bodies of the heredocs on `cmd`'s line."""
        return [b for op, t in cmd.redirs if op == "<<"
                for tag, b in self.bodies if tag == t.lstrip("-\\")]

    def piped_script(self, cmd, depth):
        """A shell with no script of its own reads its commands from stdin: a
        heredoc, a here-string or a file this text wrote, or what `echo` pipes
        into it."""
        texts = []
        for c in cmd.feeds + [cmd]:
            if c.name in ("echo", "printf"):
                texts.append(printed(c.words[1:]))
            elif c is not cmd and c.name != "cat":
                continue
            for op, target in c.redirs:
                if op == "<<<":
                    texts.append(target)
                elif op == "<":
                    texts += filter(None, [self.files.pop(c.expand(target), None)])
            texts += self.heredocs(c)
        return itertools.chain(*[self.text(t, depth + 1) for t in texts]) if texts else None


def words_of(cmd):
    """tokens(), and for a text with a quote that has no partner, each line on
    its own, the quotes dropped from a line that still cannot be read."""
    try:
        return tokens(cmd)
    except ValueError:
        out = []
        for line in cmd.split("\n"):
            try:
                out += tokens(line)
            except ValueError:
                out += tokens(re.sub(r"['\"\\]", " ", line))
            out.append("\n")
        return out


def redirections(seg):
    """(words, [(operator, target)]): the redirections taken out of `seg`."""
    words, redirs, i = [], [], 0
    while i < len(seg):
        if REDIRECT.fullmatch(seg[i]) and i + 1 < len(seg):
            # The tokeniser parts `2>x` as `2`, `>`, `x`. A 0 is left as a word:
            # `kill 0 >x` is commoner than `0>x`.
            if words and words[-1] in ("1", "2") and len(words) > 1:
                words.pop()
            redirs.append((seg[i], seg[i + 1]))
            i += 2
        else:
            words.append(seg[i])
            i += 1
    return words, redirs


def container_command(args):
    """The command `docker exec|run` (and `compose`, podman, kubectl) is given."""
    def skip(i):
        while i < len(args) and args[i].startswith("-") and args[i] != "--":
            i += 2 if args[i] in CONTAINER_VALUED or (
                re.fullmatch(r"-[a-z]{2,}", args[i]) and "-" + args[i][-1] in ("-e", "-u", "-w")
            ) else 1
        return i

    i = skip(0)
    if args[i:i + 1] in (["compose"], ["container"]):
        i = skip(i + 1)
    if i >= len(args) or args[i] not in ("exec", "run"):
        return None
    i = skip(i + 1) + 1         # past the container, service or image
    if args[i:i + 1] == ["--"]:
        i += 1
    return args[i:]


def commands(cmd):
    """Every simple command `cmd` can be seen to run, and the Walk (its
    `unread` says some of it was nested too deep to read)."""
    walk = Walk()
    return list(walk.text(cmd)), walk
