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


# --- killing processes by name ------------------------------------------------

BY_NAME = {"pkill", "killall"}
# They list or describe, and signal nothing.
ONLY_TELLS = {"--help", "--version", "-l", "-V"}
# Programs that pick processes out of the process table. Their output reaching
# `kill` is a kill by pattern, however many filters stand between.
LISTERS = {"pgrep", "pidof", "ps", "lsof", "fuser", "top", "launchctl", "ss", "netstat"}
GROUP = re.compile(r"-(?:\d|\$|\x00)")


def lists_by_pattern(cmds):
    """Whether these commands pick processes by what they look like. Two ask about
    a process already known, so do not: `ps -p PID`, and `pgrep -P PID` with no
    pattern after it, which lists that process's children."""
    def known(c):
        args = c.words[1:]
        if c.name == "pgrep":
            return len(args) == 2 and args[0] == "-P"
        return c.name == "ps" and any(
            a in ("--pid", "--ppid") or re.match(r"-[a-z]*p(?:\d|\$|$)", a) for a in args)
    return any(c.name in LISTERS and not known(c) for c in cmds)


def kill_shape(c, from_pattern):
    """What is wrong with one `kill`, or None. `from_pattern` holds the names of
    the variables this command line filled from the process table."""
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
    if c.stdin and lists_by_pattern(c.feeds):
        return "kill-from-pattern"
    for t in targets:
        if re.fullmatch(r"0+", t) or GROUP.match(t):
            return "kill-group"
        if lists_by_pattern(c.made_by(t)):
            return "kill-from-pattern"
        if any((a or b) in from_pattern for a, b in NAMES.findall(t)):
            return "kill-from-pattern"
    return None


NAMES = re.compile(r"\$\{([A-Za-z_]\w*)|\$([A-Za-z_]\w*)")


def kill_by_name(cmds):
    """The first act in `cmds` that picks its victims by name, pattern or group."""
    from_pattern = set()
    # `while read p; do kill $p; done < <(pgrep x)`: the loop's source comes last.
    if any(c.name == "done" and lists_by_pattern(c.made_by(t)) for c in cmds for _, t in c.redirs):
        from_pattern.update(v for c in cmds if c.name == "read" for v in c.words[1:])
    for c in cmds:
        for name, value in c.sets:
            held = {a or b for a, b in NAMES.findall(value)}
            if lists_by_pattern(c.made_by(value)) or held & from_pattern:
                from_pattern.add(name)
            else:
                from_pattern.discard(name)
        if c.name == "for" and c.words[2:3] == ["in"]:
            if any(lists_by_pattern(c.made_by(w)) or
                   {a or b for a, b in NAMES.findall(w)} & from_pattern for w in c.words[3:]):
                from_pattern.add(c.words[1])
        elif c.name in ("read", "mapfile", "readarray"):
            fed = c.feeds + [x for _, t in c.redirs for x in c.made_by(t)]
            if lists_by_pattern(fed):
                from_pattern.update(w for w in c.words[1:] if not w.startswith("-"))
        elif c.name in BY_NAME and not (len(c.words) == 2 and c.words[1] in ONLY_TELLS):
            return c.name
        elif c.name == "kill":
            shape = kill_shape(c, from_pattern)
            if shape:
                return shape
    return None


SHAPES = {
    "pkill": "pkill, which picks processes by name",
    "killall": "killall, which picks processes by name",
    "kill-from-pattern": "a kill whose targets come from a search of the process table",
    "kill-group": "a kill of a whole process group, or of everything",
    "guard-files": "a change to the session guard's own files",
}

# --- the guard's own files ----------------------------------------------------

WRITERS = {"mv", "ln", "tee", "touch", "rm", "rmdir", "mkdir", "install", "dd", "truncate",
           "chmod", "chown", "chflags", "cd", "pushd", "ed", "ex", "vi", "vim", "nano", "tar",
           "unzip", "curl", "wget", "sqlite3", "unlink"}
COPIERS = {"cp", "rsync", "ditto", "scp"}       # only the last word is written
CALLS_STATE = re.compile(r"\b(?:import|from)\s+(?:[\w, ]+,\s*)?guardstate\b|import_module\(.guardstate")


def own_files():
    """What names the state folder in a command: its last two path parts, or one
    of its files by the folder's name (after a `cd` to the one above)."""
    parts = [re.escape(p) for p in state.home().split(os.sep)[-2:]]
    return re.compile(r"%s/+%s(?![\w.-])|(?:^|[/=\"'(])%s/+(?:approved|pending|standing\.json|"
                      r"rules\.json|log\.jsonl)" % (parts[0], parts[1], parts[1]), re.I)


def writes_own_files(cmds, walk):
    pattern = own_files()
    for c in cmds:
        def named(words):
            return any(pattern.search(c.expand(w)) for w in words)
        if any(op.startswith((">", "&>")) and named([t]) for op, t in c.redirs):
            return "guard-files"
        if c.opened:
            continue
        args = c.words[1:]
        if commandwords.INTERPRETER.fullmatch(c.name):
            script = next((a for a in args if not a.startswith("-")), "")
            if os.path.basename(script) == "sessionguard.py":
                continue        # `--try` and the self-test only read
            bodies = walk.heredocs(c)
            # The dialog's own module would write an approval for whoever calls it.
            if named(args + bodies) or os.path.basename(script) == "guardstate.py" or any(
                    CALLS_STATE.search(w) for w in args + bodies):
                return "guard-files"
        elif c.name in COPIERS:
            if named(args[-1:]):
                return "guard-files"
        elif c.name in WRITERS or (c.name == "sed" and any(
                a.startswith(("-i", "--in-place")) for a in args)) or (
                c.name == "find" and "-delete" in args):
            if named(args):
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
    "route": "to look at them use `cat` or `grep`. If an approval is needed, tell the principal "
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
        if c.name not in rule["programs"]:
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


def judge(command, rules, hits=None):
    """[(rule, shape)] for every rule this shell command matches. Each is put in
    `hits` as it is found, so that a caller whose clock runs out, or who meets an
    error in a later rule, still holds the refusals made before that."""
    hits = [] if hits is None else hits
    plain = command.translate({ord(c): None for c in "'\"\\"})
    wanted = [r for r in rules if any(p in plain for p in r["programs"])]
    own = GUARD_FILES in rules and (
        os.path.basename(state.home()).lower() in plain.lower() or "guardstate" in plain)
    if not wanted and not own:
        return hits
    cmds, walk, trouble = read(command)
    tests = [(r, lambda r=r: r["match"](cmds) if "match" in r else verb_match(r, cmds))
             for r in wanted]
    if own:
        tests.insert(0, (GUARD_FILES, lambda: writes_own_files(cmds, walk)))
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
            judge(self.text, HOUSE_RULES, hits)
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
    if trouble and "permissionDecision" not in reply.get("hookSpecificOutput", {}):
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
