"""guardengine -- the session guard's rules, and the judging of one tool call.

Part of `sessionguard.py` (read that first). Loaded only for a call whose text
holds a word some rule cares about.

A RULE is one entry, the same shape wherever it lives:

  id             its name in refusals, the log and the approval files
  action         "deny", or "observe" (the call goes ahead and is logged)
  programs       the program names it is about, judged in command position
  why, route     what the session is told: the reason, and the safe way instead

and then how it decides, for a program it names:

  (nothing)      any use of the program matches
  allow_verbs    the reads: any OTHER first words match, and so does none given
  deny_verbs     only these first words match
  value_options  options that take the next word as a value, so `--profile x`
                 before the verb is not read as the verb

A verb may be several words (`"subvolume delete"`). Options are skipped in
finding it. The house's general rules are HOUSE_RULES below: destructive
operations on ZFS, BTRFS and file systems of that class belong there as verb
rules when their slice lands, because they are general, not one estate's. A rule
whose test is more than verbs names a function instead (`match`), which only a
house rule can.

An INSTANCE's own rules go in `rules.json` in the state folder (a symlink to a
file kept in a private repo is fine), as verb rules:

  {"rules": [{"id": "example-cloud-delete", "action": "deny",
              "programs": ["examplecloud"], "value_options": ["--profile"],
              "deny_verbs": ["bucket delete", "vm terminate"],
              "why": "...", "route": "..."}]}

It can add rules and cannot weaken the house's: an id the house uses is an
error. Any error in it is said out loud and logged, its sound rules still hold,
and so do all the house's.

Tests: tools/test_sessionguard.py.
"""
from __future__ import annotations

import contextlib
import json
import os
import re
import signal
import time

import commandwords
import guardstate as state

SHELL_TOOLS = ("Bash", "Monitor")
FILE_TOOLS = {"Write": "file_path", "Edit": "file_path", "MultiEdit": "file_path",
              "NotebookEdit": "notebook_path"}
# The harness cancels a hook at its own time limit and then runs the call in
# silence, so all of this has to be over well before the limit in the README's
# wiring. The difference is room for a busy machine to start Python.
SECONDS = 5     # the longest a call is judged for
FILES = 4       # the longest the guard's own files are waited for
TOTAL = 8       # the longest for both


class Broken(Exception):
    """The guard cannot do its job on this call. The text is a fixed phrase:
    it is logged, so it never quotes the payload."""


class Unread(Broken):
    """Part of the command could not be read, and nothing fired in the rest."""


class Late(Broken):
    """The clock ran out."""


def called(c):
    """The name of the program `c` runs, in lower case: macOS runs `PKILL` as
    `pkill`. `$(which pkill)` is read as the program it names."""
    for m in c.made_by(c.words[0]) if c.words else ():
        if m.name in ("which", "command", "type", "whence", "echo", "printf") and m.words[1:]:
            return os.path.basename(m.words[-1]).lower()
    return c.name.lower()


# --- killing processes by name ------------------------------------------------

BY_NAME = {"pkill", "killall"}
# They list or describe, and signal nothing.
ONLY_TELLS = {"--help", "--version", "-l", "-V"}
# Programs that pick processes out of the process table. Their output reaching
# `kill` is a kill by pattern, however many filters stand between.
LISTERS = {"pgrep", "pidof", "ps", "lsof", "fuser", "top", "launchctl", "ss", "netstat"}
GROUP = re.compile(r"-(?:\d|\$|\x00)")
# A variable, or ("@" for them all) a positional one.
NAMES = re.compile(r"\$\{([A-Za-z_]\w*)|\$([A-Za-z_]\w*)|\$\{?([@*0-9])")
# The options of `ps` that say how to show the processes picked, not which.
PS_SHOWS = set("fljwcmrMSyFH")
PS_LONG = {"--pid", "--ppid", "--format", "--sort", "--cols", "--width"}


def names_in(word):
    return {a or b or "@" for a, b, _ in NAMES.findall(word)}


class Searched:
    """What one command line has taken from a search of the process table, and
    where it put it: in which variables and which files."""

    def __init__(self):
        self.names, self.files, self.marks = set(), set(), {"{}"}

    def word(self, c, word):
        """Whether `word`, standing in command `c`, holds the result of a search."""
        return bool(names_in(word) & self.names) or self.output(c.made_by(word))

    def output(self, cmds):
        """Whether what these commands print comes from a search."""
        return any((called(c) in LISTERS and not self.known(c))
                   or (c.name in ("echo", "printf") and any(self.word(c, w) for w in c.words[1:]))
                   or any(c.expand(w) in self.files for w in c.words[1:])
                   or self.redirected(c) for c in cmds)

    def redirected(self, c):
        return any(op.startswith("<") and (self.word(c, t) or c.expand(t) in self.files)
                   for op, t in c.redirs)

    def fed(self, c):
        """Whether what `c` reads on its stdin comes from a search."""
        return self.output(c.feeds) or self.redirected(c)

    def known(self, c):
        """Two questions about a process already known are not a search: `ps -p PID`,
        and `pgrep -P PID` with no pattern, which lists that process's children."""
        args = c.words[1:]
        if called(c) == "pgrep":
            return len(args) == 2 and args[0] == "-P" and self.own(c, args[1])
        picked, i = False, 0
        while called(c) == "ps" and i < len(args):
            a, i = args[i], i + 1
            if a.startswith("--"):
                name, joined, value = a.partition("=")
                if name not in PS_LONG:
                    return False
                if not joined:
                    value, i = "".join(args[i:i + 1]), i + 1
                if name == "--ppid" and not self.own(c, value):
                    return False
                picked = picked or name in ("--pid", "--ppid")
            elif a.startswith("-"):
                for k, letter in enumerate(a[1:], 2):
                    if letter in "poO":
                        picked = picked or letter == "p"
                        i += not a[k:]          # its value is the next word
                        break
                    if letter not in PS_SHOWS:
                        return False            # -A, -e, -a, -x, -u: a list of many
            elif a[:1].isdigit() or a[:1] in "$\x00":
                picked = True                   # `ps 4242`
            else:
                return False                    # `ps aux -p 1`
        return picked

    def own(self, c, parents):
        """Whether a parent named to `pgrep -P` can be one the session started. PID
        1 and this shell's own parent are parents of everyone's work."""
        return all(int(p) > 1 if p.isdigit() else "PPID" not in names_in(p)
                   and not self.word(c, p) for p in c.expand(parents).split(","))

    def take_in(self, c, later):
        """Note what `c` puts where. `later` are the commands after it."""
        for name, value in c.sets:
            self.put(name, self.word(c, value))
        args = c.words[1:]
        if c.name == "for" and args[1:2] == ["in"]:
            if any(self.word(c, w) for w in args[2:]):
                self.names.add(args[0])
        elif c.name in ("read", "mapfile", "readarray"):
            # `while read p; do kill $p; done < <(pgrep x)`: the loop's source comes last.
            if self.fed(c) or any(d.name == "done" and self.redirected(d) for d in later):
                self.names.update(w for w in args if not w.startswith("-"))
        elif c.name == "set" and args:
            self.put("@", any(self.word(c, w) for w in args))
        elif c.name in ("xargs", "parallel"):
            for i, a in enumerate(args):
                if a[:2] in ("-I", "-J"):
                    self.marks.add(a[2:] or "".join(args[i + 1:i + 2]) or "{}")
            # `pgrep x | xargs sh -c 'kill "$@"'`
            if self.fed(c) and any(os.path.basename(a) in commandwords.SHELLS for a in args):
                self.names.add("@")

    def put(self, name, searched):
        (self.names.add if searched else self.names.discard)(name)


def kill_shape(c, searched, fed):
    """What is wrong with one `kill`, or None. `fed`: the `xargs` that runs it
    reads the result of a search."""
    args = [a for a in c.words[1:] if a]
    if args[:1] in (["-l"], ["-L"], ["--list"], ["--table"], ["--help"]):
        return None
    signal, i = "", 0
    if not args:
        pass                    # `xargs kill`: all its targets come from stdin
    elif args[0] in ("-s", "-n", "--signal"):
        signal, i = "".join(args[1:2]), 2
    elif args[0].startswith("--signal="):
        signal, i = args[0][9:], 1
    elif args[0].startswith("-") and args[0] != "--":
        signal, i = args[0][1:], 1
    targets = [a for a in args[i:] if a != "--"]
    if signal == "0":
        return None             # asks whether a process is there; sends nothing
    if not targets and not c.stdin:
        # `kill -1`, `kill -1234`, `kill -$PID`: no target left, so the dash
        # word was meant as one. `kill -9` alone is an error and reaches nothing.
        return "kill-group" if signal == "1" or re.match(r"\$|\x00|\d{3,}$", signal) else None
    if c.stdin and (fed or searched.output(c.feeds)):
        return "kill-from-pattern"
    for t in targets:
        if re.fullmatch(r"0+", t) or GROUP.match(t):
            return "kill-group"
        # `pgrep x | xargs -I{} sh -c 'kill {}'`: the mark is filled in before the shell runs.
        if searched.word(c, t) or (any(m in t for m in searched.marks)
                                   and searched.output(c.feeds)):
            return "kill-from-pattern"
    return None


def kill_by_name(cmds):
    """The first act in `cmds` that picks its victims by name, pattern or group."""
    searched, fed, into = Searched(), False, []
    for i, c in enumerate(cmds):
        name = called(c)
        if name in BY_NAME and not (len(c.words) == 2 and c.words[1] in ONLY_TELLS):
            return name
        if name == "kill":
            shape = kill_shape(c, searched, fed)
            if shape:
                return shape
        searched.take_in(c, cmds[i + 1:] if c.name == "read" else ())
        # `xargs kill < <(pgrep x)`: the `<` is the wrapper's, and the kill comes after it.
        if c.name in ("xargs", "parallel"):
            fed = searched.fed(c) or searched.output([c])
        elif not c.stdin:
            fed = False
        # `pgrep x > f; kill $(cat f)`, and `sudo pgrep x > f`.
        into += [c.expand(t) for op, t in c.redirs if op in (">", ">>", "&>")]
        if c.name == "tee":
            into += [c.expand(w) for w in c.words[1:] if not w.startswith("-")]
        if not c.opened:
            if into and searched.output([c] + c.feeds):
                searched.files.update(into)
            into = []
    return None


SHAPES = {
    "pkill": "pkill, which picks processes by name",
    "killall": "killall, which picks processes by name",
    "kill-from-pattern": "a kill whose targets come from a search of the process table",
    "kill-group": "a kill of a whole process group, or of everything",
    "guard-files": "a command that names the session guard's own files and may write to them",
}

# --- the guard's own files ----------------------------------------------------

# The rule is this way round because there is always one more program that writes:
# a command that names the folder is refused unless it is one of these. Nobody can
# approve it, so a reader missing here costs one reworded read.
READERS = {"cat", "bat", "grep", "egrep", "fgrep", "zgrep", "rg", "ls", "tail", "head", "wc", "jq",
           "stat", "less", "more", "diff", "cmp", "file", "echo", "printf", "test", "[", "[[",
           "basename", "dirname", "realpath", "readlink", "shasum", "sha256sum", "md5", "cksum",
           "du", "tree", "cut", "tr", "nl", "od", "sort", "find", "sed",
           # These only move, or only name; what follows them is judged with it.
           "cd", "pushd", "popd", "for", "export", "local", "declare", "typeset", "readonly"}
FIND_ACTS = ("-delete", "-exec", "-ok", "-fprint", "-fls")
COPIERS = {"cp", "rsync", "ditto", "scp"}
# Their words are also prose: a commit message, a pull request, a prompt.
TALKERS = {"git", "gh", "claude"}
# Beside the interpreters, programs whose stdin or arguments are instructions.
TAKES_CODE = re.compile(r"php|[gmn]?awk|lua|tclsh|patch|ed|ex|sqlite3")
PRINTS_PATHS = {"ls", "find", "echo", "printf", "realpath", "readlink"}
MODULE = re.compile(r"(?<!\w)guardstate(?!\w)")


def own_files():
    """What names the state folder in a command: its last two path parts, or one
    of its files by the folder's name (after a `cd` to the one above)."""
    parts = [re.escape(p) for p in state.home().split(os.sep)[-2:]]
    return re.compile(r"%s/+%s(?![\w.-])|(?:^|[/=\"'(])%s/+(?:approved|pending|standing\.json|"
                      r"rules\.json|log\.jsonl)" % (parts[0], parts[1], parts[1]), re.I)


def only_reads(name, args, named):
    """Whether this use of a program that names the folder leaves it as it was."""
    def option(pattern):
        return any(re.match(pattern, a) for a in args)
    if name == "sort":
        return not option(r"-[A-Za-z]*o|--output")
    if name == "find":
        return not any(a.startswith(FIND_ACTS) for a in args)
    if name == "sed":           # its script can write too, and stands before the file
        return not option(r"-[A-Za-z]*i|--in-place") and not named(args[:-1])
    if name in COPIERS:         # out of the folder, in the one plain form
        words = [a for a in args if not a.startswith("-")]
        return len(words) == 2 and not named(words[1:]) and not option(
            r"-[A-Za-z]*t|--target|--remove")
    return name in READERS


def runs_guardstate(c, args, code):
    """Whether an interpreter is given the dialog's own module, which would write
    an approval for whoever calls it. As a file some other script is to read it is
    only a name."""
    script = next((a for a in args if not a.startswith("-")), "")
    return os.path.basename(script) == "guardstate.py" or any(
        MODULE.search(a) for before, a in zip(args, args[1:])
        if re.fullmatch(r"-[A-Za-z]*[mce]|--eval|--print", before)) or any(
        MODULE.search(text) for text in code)


def writes_own_files(cmds, walk, cwd=""):
    """Follows `cd`, so that a bare file name counts once the command is in the
    folder, and the variables a loop or a substitution fills with its files."""
    pattern, at, holds = own_files(), cwd, set()
    for c in cmds:
        name, args = called(c), c.words[1:]

        def prints_it(made):
            return any(m.name in PRINTS_PATHS and named(m.words[1:]) for m in made)

        def named(words):
            for w in words:
                full = c.expand(w)
                if pattern.search(full) or names_in(full) & holds or prints_it(c.made_by(w)):
                    return True
                if at and full and full[0] not in "/~$-" and pattern.search(
                        os.path.normpath(os.path.join(at, full))):
                    return True
            return False
        for var, value in c.sets:
            (holds.add if prints_it(c.made_by(value)) else holds.discard)(var)
        # `>|` reaches here as a word.
        if named([t for op, t in c.redirs if ">" in op] + [
                after for op, after in zip(c.words, args)
                if ">" in op and re.fullmatch(r"[<>&|]*>[<>&|]*", op)]):
            return "guard-files"
        if c.opened and name != "find":
            continue                    # a wrapper; the command it runs comes next
        if name in ("cd", "pushd") and args:
            to = c.expand(args[-1])
            if to[:1] not in ("-", "$", "\x00"):
                at = to if to[:1] in ("/", "~") else os.path.normpath(os.path.join(at, to))
        elif name == "for" and named(args[2:]):
            holds.add(args[0])
        elif name == "read" and prints_it(c.feeds):
            holds.update(args)
        code = []
        if commandwords.INTERPRETER.fullmatch(name) or TAKES_CODE.fullmatch(name):
            script = next((a for a in args if not a.startswith("-")), "")
            if os.path.basename(script) == "sessionguard.py":
                continue                # `--try` and the self-test only read
            code = walk.heredocs(c) + [t for op, t in c.redirs if op == "<<<"] + [
                " ".join(f.words[1:]) for f in c.feeds if f.name in ("echo", "printf")] + [
                walk.files.get(c.expand(script), "")]
            if runs_guardstate(c, args, code):
                return "guard-files"
        if name == "guardstate.py":
            return "guard-files"
        if name == "sessionguard.py":
            continue
        words = [a for a in args if not (name in TALKERS and re.search(r"\s", a))]
        if (named(words) or any(pattern.search(text) for text in code)
                or (c.stdin and prints_it(c.feeds))) and not only_reads(name, args, named):
            return "guard-files"
    return None


def is_own_file(path, cwd, real=os.path.realpath):
    """`real` follows links, so it touches the disk; os.path.normpath does not."""
    if not path:
        return False
    home = real(state.home()).casefold()
    path = real(os.path.join(cwd, os.path.expanduser(path))).casefold()
    return path == home or path.startswith(home + os.sep)


# --- the rules ------------------------------------------------------------------

GUARD_FILES = {
    "id": "guard-files", "action": "deny", "programs": [], "ask": False,
    "why": "the guard's approvals, rules and log are only worth something if no session can "
           "write them. Standing approvals are the principal's to add, by hand.",
    "route": "to look at them use `cat`, `grep`, `ls`, `head`, `tail`, `wc` or `jq`. If an approval is needed, tell the principal "
             "which command and why, and let them add it.",
}
HOUSE_RULES = [
    GUARD_FILES,
    {"id": "kill-by-name", "action": "deny", "programs": ["kill", "pkill", "killall"],
     "match": kill_by_name,
     "why": "every session and program here shares one process table, so a name, a pattern or a "
            "process group reaches other sessions' work and the principal's own programs. On "
            "macOS an option after pkill's pattern is read as one more pattern, which has ended "
            "every session on a machine at once.",
     "route": "kill the process you started by the number you recorded: `kill <PID>`. If you "
              "lost it, list first (`pgrep -fl <name>`), read the list, check the one you want "
              "is yours (`lsof -a -p <PID> -d cwd`), then `kill <PID>` with that number typed "
              "out."},
]
KEYS = {"id", "action", "programs", "why", "route", "allow_verbs", "deny_verbs", "value_options"}


def rule_fault(rule, taken):
    """Why an instance's rule cannot be used, or None."""
    if not isinstance(rule, dict):
        return "is not an object"
    if set(rule) - KEYS:
        return "has a key this guard does not know"
    if not all(isinstance(rule.get(k), str) and rule[k] for k in ("id", "why", "route")):
        return "needs id, why and route"
    if rule["id"] in taken:
        return "uses an id already taken"
    if rule.get("action") not in ("deny", "observe"):
        return "needs action deny or observe"
    for k in ("programs", "allow_verbs", "deny_verbs", "value_options"):
        if k in rule and not (isinstance(rule[k], list) and rule[k]
                              and all(isinstance(x, str) and x.strip() for x in rule[k])):
            return "has a %s that is not a list of words" % k
    if "programs" not in rule:
        return "names no programs"
    if "allow_verbs" in rule and "deny_verbs" in rule:
        return "has both allow_verbs and deny_verbs"
    return None


def load_rules():
    """(the house's rules and the instance's sound ones, problems)."""
    path = os.path.join(state.home(), "rules.json")
    rules, problems = list(HOUSE_RULES), []
    try:
        data = state.read_json(path)
    except FileNotFoundError:
        if os.path.islink(path):
            return rules, ["rules.json points at a file that is not there, so only the house "
                           "rules hold"]
        return rules, problems
    except (OSError, ValueError) as e:
        return rules, ["rules.json cannot be read (%s), so only the house rules hold"
                       % type(e).__name__]
    entries = data.get("rules") if isinstance(data, dict) else None
    if not isinstance(entries, list):
        return rules, ["rules.json has no list of rules, so only the house rules hold"]
    for n, rule in enumerate(entries, 1):
        fault = rule_fault(rule, {r["id"] for r in rules})
        if fault:
            problems.append("rules.json rule %d %s, so it does not hold" % (n, fault))
        else:
            rules.append(rule)
    return rules, problems


def verb_match(rule, cmds):
    """The verb that matched, as a shape, or None."""
    valued = set(rule.get("value_options", ()))
    for c in cmds:
        if called(c) not in [p.lower() for p in rule["programs"]]:
            continue
        words, args, i = [], c.words[1:], 0
        while i < len(args):
            if args[i].startswith("-") and len(args[i]) > 1:
                i += 2 if args[i] in valued else 1
            else:
                words.append(c.expand(args[i]))
                i += 1

        def starts(verb):
            return words[:len(verb.split())] == verb.split()
        if "allow_verbs" in rule:
            hit = not any(starts(v) for v in rule["allow_verbs"])
        else:
            hit = "deny_verbs" not in rule or any(starts(v) for v in rule["deny_verbs"])
        if hit:
            return c.name
    return None


def read(command):
    """(the commands in it, the Walk, why it was not all read or None). What was
    read before the trouble is still judged."""
    walk, cmds, trouble = commandwords.Walk(), [], None
    try:
        for c in walk.text(command):
            cmds.append(c)
    except Late as e:
        trouble = e
    except Exception as e:      # RecursionError: wrappers within wrappers
        trouble = Unread("a command the guard could not read (%s)" % type(e).__name__)
    if walk.unread and not trouble:
        trouble = Unread("a command nested too deep for the guard to read")
    return cmds, walk, trouble


def judge(command, rules, hits=None, cwd=""):
    """[(rule, shape)] for every rule this shell command matches. Each is put in
    `hits` as it is found, so that a caller whose clock runs out, or who meets an
    error in a later rule, still holds the refusals made before that."""
    hits = [] if hits is None else hits
    plain = command.replace("\\\n", "").translate({ord(c): None for c in "'\"\\"}).lower()
    wanted = [r for r in rules if any(p.lower() in plain for p in r["programs"])]
    folder = os.path.basename(state.home()).lower()
    own = GUARD_FILES in rules and (folder in plain or folder in cwd.lower()
                                    or "guardstate" in plain)
    if not wanted and not own:
        return hits
    cmds, walk, trouble = read(command)
    tests = [(r, lambda r=r: r["match"](cmds) if "match" in r else verb_match(r, cmds))
             for r in wanted]
    if own:
        # Last, because it is the slower one and the clock may be running out.
        tests.append((GUARD_FILES, lambda: writes_own_files(cmds, walk, cwd)))
    for rule, test in tests:
        try:
            shape = test()
        except Late:
            raise
        except Exception as e:
            trouble = trouble or e
            continue
        if shape:
            hits.append((rule, shape))
    if trouble and not hits:
        raise trouble
    return hits


# --- one tool call ----------------------------------------------------------------

def told(rule, shape, asked):
    """What the session that gave the command reads."""
    if not rule.get("ask", True):
        asks = "The principal cannot approve this one from here."
    elif asked is None:
        asks = ("The principal is being asked, on their own screen. If they approve, this exact "
                "command goes through once, within %d minutes: try it once more later, unchanged. "
                "No answer means no." % state.APPROVAL_MINUTES)
    else:
        asks = ("The principal could not be asked (%s). It stays blocked; say so in your reply."
                % asked)
    return ("BLOCKED by the session guard, rule `%s`: %s. The command did NOT run.\n"
            "Why: %s\nSafe route: %s\n"
            "Do not work around this guard by rewording, wrapping or scripting the same act: it "
            "protects the principal's machine and every other session on it.\n"
            "%s Do not wait for it: carry on with the work that does not need it, and say at your "
            "close that this was blocked." % (
                rule["id"], SHAPES.get(shape, "`%s`" % shape), rule["why"], rule["route"], asks))


class Call:
    """What a payload asks for. `text` is the command, or the file's path."""

    def __init__(self, raw):
        try:
            payload = json.loads(raw.decode("utf-8", "surrogatepass"))
        except ValueError:
            raise Broken("the payload is not JSON")
        if not isinstance(payload, dict) or not isinstance(payload.get("tool_name"), str):
            raise Broken("the payload is not the shape this guard knows")
        self.tool, given = payload["tool_name"], payload.get("tool_input")
        self.ours = self.tool in SHELL_TOOLS or self.tool in FILE_TOOLS
        if not self.ours:
            return
        if not isinstance(given, dict):
            raise Broken("the tool input is not the shape this guard knows")
        if self.tool == "Monitor" and "command" not in given and "ws" in given:
            self.ours = False       # it opens a socket and runs no command
            return
        field = "command" if self.tool in SHELL_TOOLS else FILE_TOOLS[self.tool]
        self.text = given.get(field)
        if not isinstance(self.text, str):
            raise Broken("the tool input has no %s" % field)
        session, cwd = payload.get("session_id"), payload.get("cwd")
        self.session = session if isinstance(session, str) and session else "unknown"
        self.cwd = cwd if isinstance(cwd, str) and cwd else "/"

    def house(self, hits):
        """Put what the house's rules refuse in `hits`, and open no file to do it."""
        if self.tool in SHELL_TOOLS:
            judge(self.text, HOUSE_RULES, hits, self.cwd)
        elif is_own_file(self.text, self.cwd, os.path.normpath):
            hits.append((GUARD_FILES, "guard-files"))


def approval(rule, command, session):
    """(the event that lets this command through, or None; problems). A rule has
    already fired, so nothing that goes wrong in here lets the command run."""
    faults = []
    try:
        entries, faults = state.standing()
        if any(e["rule"] == rule and e["command"] == command for e in entries):
            return "allowed-standing", faults
        if state.take(rule, command, session):
            return "allowed-once", faults
    except Exception as e:
        faults = faults + ["an approval could not be read (%s), so it does not hold"
                           % type(e).__name__]
    return None, faults


class Reply:
    """What the hook answers, as it is built up."""

    def __init__(self):
        self.refusals, self.notes, self.problems = [], [], []

    def refuse(self, rule, shape, why):
        self.refusals.append(told(rule, shape, why))
        self.notes.append("Session guard BLOCKED a command: %s (rule `%s`). It did not run."
                          % (SHAPES.get(shape, shape), rule["id"]))

    def problem(self, text):
        if text and text not in self.problems:
            self.problems.append(text)

    def broken(self):
        return "Session guard is PARTLY BROKEN: %s." % "; ".join(self.problems)

    def json(self):
        out, notes = {}, list(self.notes)
        if self.problems:
            notes.append(self.broken())
            out["hookSpecificOutput"] = {
                "hookEventName": "PreToolUse", "additionalContext":
                    self.broken() + " Tell the principal in your reply and at your close."}
        if self.refusals:
            out["hookSpecificOutput"] = {
                "hookEventName": "PreToolUse", "permissionDecision": "deny",
                "permissionDecisionReason": "\n\n".join(self.refusals)}
        if notes:
            out["systemMessage"] = "\n".join(notes)
        return out


def refused(hits, problem=None):
    """The bare refusal of `hits`, made from nothing but what is in hand."""
    reply = Reply()
    for rule, shape in hits:
        if rule["action"] == "deny":
            reply.refuse(rule, shape, "its own files did not answer")
    reply.problem(problem)
    return reply.json()


def settle(call, hits, say):
    """Everything that needs a file: approvals, the log, the question, and the
    instance's own rules. Each answer is said as soon as it is known, and the last
    one said counts, so what stalls or fails later takes nothing back."""
    reply, text = Reply(), call.text
    said = {"tool": call.tool, "session": call.session, "sha256": state.sha(text)}

    def act(rule, shape):
        about = dict(said, rule=rule["id"], shape=shape)
        if rule["action"] == "observe":
            return reply.problem(state.log("observed", **about))
        if rule.get("ask", True):
            event, faults = approval(rule["id"], text, call.session)
            for fault in faults:
                if fault not in reply.problems:
                    state.log("broken", detail=fault, **said)
                    reply.problem(fault)
            if event:
                reply.problem(state.log(event, **about))
                reply.notes.append(
                    "Session guard: let through `%s` on the principal's %s approval."
                    % (rule["id"], "standing" if event == "allowed-standing" else "typed"))
                return None
        reply.problem(state.log("blocked", **about))
        why = None
        if rule.get("ask", True):
            try:
                why = state.ask(rule["id"], SHAPES.get(shape, shape), text, call.session, call.cwd)
            except Exception as e:
                why = "the dialog could not be started: %s" % type(e).__name__
                reply.problem("the approval dialog could not be started (%s)" % type(e).__name__)
            state.log("not-asked" if why else "asked", detail=why, **about)
        return reply.refuse(rule, shape, why)

    for hit in hits:
        act(*hit)
    if hits:
        say(reply.json())
    rules, faults = load_rules()
    for fault in faults:
        state.log("broken", detail=fault, **said)
        reply.problem(fault)
    more = []
    try:
        if call.tool in SHELL_TOOLS:
            judge(text, rules[len(HOUSE_RULES):], more)
        elif not hits and is_own_file(text, call.cwd):
            more.append((GUARD_FILES, "guard-files"))
    except Unread:
        pass                        # the house's rules met the same text and said so
    except Exception as e:
        reply.problem("a rule could not be judged (%s)" % type(e).__name__)
    if any(rule["action"] == "deny" for rule, _ in more):
        say(refused(hits + more))
    for hit in more:
        act(*hit)
    say(reply.json())
    if reply.problems:
        state.notice(";".join(reply.problems), reply.broken())


@contextlib.contextmanager
def limit(seconds):
    """Raise Late after `seconds`, and once more a second later: the first ends the
    reading, and what had been read by then is still judged."""
    if not hasattr(signal, "SIGALRM"):
        yield
        return
    times = []

    def late(_signal, _frame):
        times.append(1)
        if len(times) > 1:
            signal.setitimer(signal.ITIMER_REAL, 0)
        raise Late("it took longer than %d seconds" % seconds)
    handler = signal.signal(signal.SIGALRM, late)
    signal.setitimer(signal.ITIMER_REAL, seconds, 1)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, handler)


def pre(raw, apart=state.aside):
    """Judge one PreToolUse payload (bytes). Returns the hook's reply, or None to
    let the call through without a word.

    The house's rules come first and open no file. From the moment one has fired
    this process holds the refusal and touches nothing that could stall: the files
    are left to `apart`, and only an approval read there takes the refusal back."""
    began, call, hits, trouble = time.monotonic(), None, [], None
    try:
        with limit(SECONDS):
            call = Call(raw)
            if call.ours:
                call.house(hits)
    except Exception as e:
        if not hits and not isinstance(e, Unread):
            raise
        trouble = e
    if not call.ours:
        return None
    try:
        reply, fault = apart(lambda say: settle(call, hits, say),
                             max(1, min(FILES, TOTAL - (time.monotonic() - began))))
    except Exception as e:
        reply, fault = None, "failed (%s)" % type(e).__name__
    if fault:
        fault = "the part that reads its files %s, so the log and the instance's own rules may " \
                "have missed this" % fault
    if reply is None:
        reply = refused(hits, fault)
    elif fault:
        reply["systemMessage"] = "\n".join(filter(None, [
            reply.get("systemMessage"), "Session guard is PARTLY BROKEN: %s." % fault]))
    # Nothing fired in what could be read. (Where something did and there is no
    # refusal, the principal approved it, and the reply says so.)
    if trouble and not hits and "permissionDecision" not in reply.get("hookSpecificOutput", {}):
        raise trouble
    return reply or None


# --- is it working? -----------------------------------------------------------------

# (blocked, tool, input field's text)
CANNED = [
    (True, "Bash", "pkill -f example"),
    (True, "Bash", "ssh host 'sudo killall example'"),
    (True, "Bash", "pgrep -f example | xargs kill -9"),
    (True, "Bash", "kill -9 -1"),
    (False, "Bash", "kill -9 4242"),
    (False, "Bash", "git commit -m 'never pkill -f example'"),
    (False, "Write", "/example/notes.md"),
]


def unasked():
    """Said beside the self-test where no question can ever reach the principal."""
    why = state.closed()
    return why and ("no question can be put to the principal here (%s), so only a standing "
                    "approval lets a blocked command run" % why)


def self_test():
    """[what is wrong], empty when the guard would do its job."""
    faults = []
    for blocked, tool, text in CANNED:
        field = FILE_TOOLS.get(tool, "command")
        try:
            hits = []
            Call(json.dumps({"tool_name": tool, "tool_input": {field: text}}).encode()).house(hits)
            got = bool(hits)
        except Exception as e:
            got = type(e).__name__
        if got is not blocked:
            faults.append("a canned command that should be %s was not"
                          % ("blocked" if blocked else "let through"))
    faults += load_rules()[1] + state.standing()[1]
    try:
        probe = os.path.join(state.folder(), "probe.%d" % os.getpid())
        os.close(os.open(probe, os.O_CREAT | os.O_WRONLY, 0o600))
        os.unlink(probe)
    except OSError as e:
        faults.append("the state folder cannot be written (%s)" % type(e).__name__)
    return faults
