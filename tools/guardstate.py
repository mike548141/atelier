"""guardstate -- what the session guard keeps on disk, and how it asks the
principal: the log, the approvals, and the typed-approval dialog.

Part of `sessionguard.py` (read that first). It is a module of its own because
the dialog runs as a separate process (`guardstate.py ask`, started detached by
the guard) that outlives the tool call it is about.

FILES, all in the state folder (`home()`, mode 0700; files 0600):

  log.jsonl       every interception, approval and breakage (format below)
  standing.json   standing approvals. ONLY the principal edits it, by hand
  approved/       one-time approvals the dialog wrote, each used up by one call,
                  and a `.used` mark for each that was
  pending/        which questions are on screen now, which commands were declined
                  a short while ago, and which notices were shown
  rules.json      an instance's own rules (`guardengine.py` has the format)

LOG FORMAT, for anything that lists a session's interceptions at its close. One
JSON object a line, append-only; a reader skips a line it cannot parse and keys
it does not know. A line never holds a command, its output, or an exception's
message, because any of them may carry a secret.

  at       UTC time, `2026-01-31T09:30:00Z`
  event    blocked           refused; nothing ran
           asked             the dialog was opened for it
           not-asked         no dialog was opened; `detail` says why
           approved          the principal typed the approval
           declined          answered with anything else, or cancelled
           no-answer         the dialog closed itself unanswered
           allowed-once      let through on a one-time approval, now used up
           allowed-standing  let through on a standing approval
           observed          a watch-only rule matched; the call went ahead
           broken            the guard failed; the call was NOT checked, or was
                             checked with less than the full rules (`detail`)
  rule     the rule's id (absent for most `broken` lines)
  shape    which form of the act it was, e.g. `pkill`, `kill-from-pattern`
  tool     the harness's tool name
  session  the harness's session id; `unknown` where the payload gave none
  sha256   SHA-256 of the exact command, so lines about one command join up
  detail   a fixed phrase, or an error's class and where it was raised

If the state folder cannot be written the line goes to
`$TMPDIR/sessionguard-<uid>.jsonl` (else `/tmp/...`), in the same format, so a
reader looks in both.

THE ASK. The harness's own permission prompt is a click, and the ruling is that
approval is typed. So the guard blocks at once and opens, in a detached process,
a macOS dialog with an empty text field: the approval is the words `I agree`
(any case), and a click, a bare Return, a cancel or no answer all leave it
blocked. The session is not held up while it waits. Typing it writes a one-time
approval for that rule, that exact command and that session, good for
APPROVAL_MINUTES, which the next identical call uses up. A command the
principal declined is not asked about again for ASK_MINUTES.

The question is never put where the answer could not be an informed one: a
command too long to show whole (SHOWN_CHARS, SHOWN_LINES) is not asked about, and
in every field characters that do not print are shown as escapes. At most QUESTIONS are open at once, and
one per command, so a burst of blocked calls is a few dialogs and a full log.

A state folder named by `$SESSIONGUARD_HOME` is a trial: it logs and reads
approvals there, and never opens a dialog. Every test runs that way. Set by
accident where sessions run, it would close the asking, so the session-start check
says when it is.

An approval binds the rule, the session and the exact command, and not the working
folder the question shows. That is enough for killing processes; a rule about files
would have to bind the folder too.
"""
from __future__ import annotations

import hashlib
import json
import os
import signal
import sys
import time

OSASCRIPT = "/usr/bin/osascript"
AGREED = "i agree"
ASK_MINUTES = 15
APPROVAL_MINUTES = 30
NOTICE_MINUTES = 60         # one breakage notice of a kind in this long
QUESTIONS = 3
SHOWN_CHARS = 1200
SHOWN_LINES = 30
FIELDS = ("rule", "command", "expires", "words")
STEP = 1                    # the longest one file is waited for, in seconds


# --- files that may not answer ------------------------------------------------

_stalled = set()


def promptly(name, work):
    """work(), or TimeoutError (an OSError) when it takes longer than STEP: a file
    that waits is a file that cannot be used. One that has stalled is not tried
    again, so many lines for one dead log cost one wait."""
    if name in _stalled:
        raise TimeoutError
    if not hasattr(signal, "SIGALRM"):
        return work()

    def late(_signal, _frame):
        _stalled.add(name)
        raise TimeoutError
    began = time.monotonic()
    handler = signal.signal(signal.SIGALRM, late)
    outer = signal.setitimer(signal.ITIMER_REAL, STEP)[0]
    try:
        return work()
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, handler)
        if outer:
            signal.setitimer(signal.ITIMER_REAL, max(0.01, outer - (time.monotonic() - began)))


def here(work, _seconds):
    """aside(), in this process and with no limit."""
    said, fault = [None], None
    try:
        work(said.append)
    except Exception as e:
        fault = "failed (%s)" % type(e).__name__
    return said[-1], fault


def aside(work, seconds):
    """Run `work(say)` in a process of its own for at most `seconds`. Returns (the
    last thing it said, None or a phrase for why it did not finish).

    A process and not only a timer: a disk that waits can hold whoever asked it
    until it answers, signals and all. So the process that owes the harness a
    reply in time is never the one that asks."""
    if not hasattr(os, "fork"):
        return here(work, seconds)
    try:
        r, w = os.pipe()
        pid = os.fork()
    except OSError as e:
        return None, "could not be started (%s)" % type(e).__name__
    if not pid:
        try:
            def say(what, kind="said"):
                line = json.dumps([kind, what]).encode() + b"\n"
                while line:
                    line = line[os.write(w, line):]
            os.close(r)
            # The harness waits for everyone who holds the hook's output.
            null = os.open(os.devnull, os.O_RDWR)
            for fd in range(3):
                os.dup2(null, fd)
            # If the parent is gone and cannot end this, it ends itself.
            signal.signal(signal.SIGALRM, signal.SIG_DFL)
            signal.setitimer(signal.ITIMER_REAL, seconds + 1)
            said, fault = here(lambda _say: work(say), seconds)
            say(fault, "end")
        finally:
            os._exit(0)
    import select
    os.close(w)
    data, until, fault = b"", time.monotonic() + seconds, None
    while True:
        left = until - time.monotonic()
        if left <= 0 or not select.select([r], [], [], left)[0]:
            fault = "did not answer in time"
            break
        got = os.read(r, 65536)
        if not got:
            break
        data += got
    os.close(r)
    lines = [json.loads(line) for line in data.split(b"\n")[:-1]]
    if not fault:
        fault = lines.pop()[1] if lines and lines[-1][0] == "end" else "stopped half way"
    try:
        if fault:
            os.kill(pid, signal.SIGKILL)    # by the number fork() gave
        os.waitpid(pid, os.WNOHANG)
    except OSError:
        pass
    return (lines[-1][1] if lines else None), fault


# --- the folder and the log -------------------------------------------------

def home():
    trial = os.environ.get("SESSIONGUARD_HOME")
    if trial:
        return os.path.abspath(trial)
    base = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~/.claude")
    return os.path.join(base, "sessionguard")


def fallback_log():
    uid = os.getuid() if hasattr(os, "getuid") else 0
    return os.path.join(os.environ.get("TMPDIR") or "/tmp", "sessionguard-%d.jsonl" % uid)


def folder(name=""):
    path = os.path.join(home(), name) if name else home()
    os.makedirs(path, mode=0o700, exist_ok=True)
    return path


def sha(text):
    return hashlib.sha256(text.encode("utf-8", "surrogatepass")).hexdigest()


def _append(path, line):
    # One write of one short line on an O_APPEND descriptor, so lines from
    # calls that land together do not mix.
    fd = os.open(path, os.O_WRONLY | os.O_APPEND | os.O_CREAT | getattr(os, "O_NOFOLLOW", 0), 0o600)
    try:
        os.write(fd, line)
    finally:
        os.close(fd)


def log(event, **fields):
    """Append one line. Returns None, or what went wrong when the line had to go
    to the fallback file (or nowhere), for the caller to say out loud."""
    record = {"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "event": event}
    record.update((k, v) for k, v in fields.items() if v)
    line = (json.dumps(record) + "\n").encode()
    try:
        promptly("log", lambda: _append(os.path.join(folder(), "log.jsonl"), line))
        return None
    except OSError as e:
        why = "the log folder cannot be written (%s)" % type(e).__name__
    try:
        promptly("fallback log", lambda: _append(fallback_log(), line))
        return why + "; logged to %s" % fallback_log()
    except OSError:
        return why + ", nor can %s: this was NOT logged" % fallback_log()


def read_json(path):
    def read():
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return promptly(path, read)


# --- approvals --------------------------------------------------------------

def key(rule, command, session):
    return sha("\0".join((rule, session, command)))


def _write_new(path, record):
    tmp = "%s.%d" % (path, os.getpid())
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w") as f:
        json.dump(record, f)
    os.replace(tmp, path)


def grant(rule, command, session):
    """Write the one-time approval. Called only by the dialog's process."""
    place = folder("approved")
    for n in os.listdir(place):         # marks of approvals long since used up
        if n.endswith(".used") and not _fresh(os.path.join(place, n), 2 * APPROVAL_MINUTES):
            _drop(os.path.join(place, n))
    _write_new(os.path.join(place, key(rule, command, session)),
               {"rule": rule, "session": session, "sha256": sha(command),
                "until": time.time() + APPROVAL_MINUTES * 60})


def take(rule, command, session):
    return promptly("approvals", lambda: _take(rule, command, session))


def _take(rule, command, session):
    """Use up the one-time approval for this exact call; True if there was one.
    Of two calls landing together one gets it: the one that creates the mark,
    which is named for this very approval and outlives it. Not the one that
    unlinks the file, because macOS tells several at once that they did."""
    path = os.path.join(home(), "approved", key(rule, command, session))
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        return False
    until = float(json.loads(text)["until"])
    try:
        os.close(os.open("%s.%s.used" % (path, sha(text)[:16]),
                         os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600))
    except FileExistsError:
        return False
    _drop(path)
    return time.time() < until


def _ends(text):
    """When an `expires` value ends: a date runs to the end of that day, on this
    machine's clock; a date and time is that moment (local, unless it says)."""
    import datetime
    if len(text) == 10:
        day = datetime.date.fromisoformat(text) + datetime.timedelta(days=1)
        return datetime.datetime(day.year, day.month, day.day).timestamp()
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00")).timestamp()


def standing():
    """(entries in force, problems). An entry that is incomplete, or a file that
    cannot be read, approves nothing and is a problem to be said out loud."""
    path = os.path.join(home(), "standing.json")
    try:
        entries = read_json(path)
    except FileNotFoundError:
        return [], []
    except (OSError, ValueError) as e:
        return [], ["standing.json cannot be read (%s), so no standing approval holds"
                    % type(e).__name__]
    if not isinstance(entries, list):
        return [], ["standing.json is not a list of approvals, so none holds"]
    good, bad = [], []
    for n, e in enumerate(entries, 1):
        try:
            if not all(isinstance(e[k], str) and e[k].strip() for k in FIELDS):
                raise ValueError
            ends = _ends(e["expires"].strip())
        except (KeyError, TypeError, ValueError):
            bad.append("standing.json entry %d needs rule, command, expires (a date) and "
                       "words, so it approves nothing" % n)
            continue
        if time.time() < ends:
            good.append(e)
    return good, bad


# --- the ask ----------------------------------------------------------------

def closed():
    """Why no dialog can be opened here, or None where one can."""
    if os.environ.get("SESSIONGUARD_HOME"):
        return "a trial state folder never opens a dialog"
    if sys.platform != "darwin" or not os.path.exists(OSASCRIPT):
        return "no dialog on this system"
    return None


def _fresh(path, minutes):
    try:
        return time.time() - os.stat(path).st_mtime < minutes * 60
    except OSError:
        return False


def _mark(name, minutes):
    return promptly("pending", lambda: _claim(name, minutes))


def _claim(name, minutes):
    """Claim pending/<name>; False if it is already claimed and still fresh."""
    path = os.path.join(folder("pending"), name)
    if os.path.exists(path) and not _fresh(path, minutes):
        _drop(path)
    try:
        os.close(os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600))
        return True
    except FileExistsError:
        return False


def _drop(path):
    try:
        os.unlink(path)
    except OSError:
        pass


def _detach(mode, request):
    """Start this file in a process of its own. The request goes down a pipe:
    a command on an argument list could be read by any `ps`."""
    import subprocess
    p = subprocess.Popen([sys.executable, "-I", os.path.abspath(__file__), mode],
                         stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL, start_new_session=True)
    p.stdin.write(json.dumps(request).encode())
    p.stdin.close()


def ask(rule, title, command, session, cwd):
    """Open the dialog for one blocked command, without waiting for it.
    Returns None if the principal is being asked, else why not."""
    why = closed()
    if why:
        return why
    if len(command) > SHOWN_CHARS or len(command.splitlines()) > SHOWN_LINES:
        return "the command is too long to show whole"
    name = key(rule, command, session)

    def open_now():
        pending = folder("pending")
        return [n for n in os.listdir(pending) if not n.startswith("notice-")
                and _fresh(os.path.join(pending, n), ASK_MINUTES)]
    waiting = promptly("pending", open_now)
    if "declined-" + name in waiting:
        return "the principal declined this very command less than %d minutes ago" % ASK_MINUTES
    waiting = [n for n in waiting if not n.startswith("declined-")]
    if name in waiting:
        return None             # this very question is on screen
    if len(waiting) >= QUESTIONS:
        return "%d questions are already waiting" % len(waiting)
    if _mark(name, ASK_MINUTES):
        _detach("ask", {"rule": rule, "title": title, "command": command,
                        "session": session, "cwd": cwd})
    return None


def notice(kind, text):
    """Tell the principal, on the same surface, that the guard itself is broken.
    Never raises: it is called while something is already wrong."""
    try:
        if not closed() and _mark("notice-" + sha(kind)[:16], NOTICE_MINUTES):
            _detach("notice", {"text": text})
    except Exception:
        pass


def visible(text, keep="\n\t"):
    return "".join(c if c.isprintable() or c in keep else "\\x%02x" % ord(c) for c in text)


def _literal(text):
    """`text` as an AppleScript string: nothing in a command can end it."""
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def question(request):
    return ("A Claude session tried to run a command the session guard blocks. It has NOT run.\n\n"
            "Rule: %s (%s)\nSession: %s, in %s\n\nCommand:\n%s\n\n"
            "To let this exact command run once, within %d minutes, type: I agree\n"
            "Anything else, or no answer, leaves it blocked." % (
                visible(request["rule"], ""), visible(request["title"], ""),
                visible(request["session"][:8], ""),
                visible(os.path.basename(request["cwd"].rstrip("/")) or "/", ""),
                visible(request["command"]), APPROVAL_MINUTES))


def question_script(request):
    return ("set r to display dialog %s default answer \"\" with title \"Session guard\" "
            "buttons {\"Leave blocked\", \"Submit\"} default button \"Submit\" "
            "cancel button \"Leave blocked\" with icon caution giving up after %d\n"
            "if gave up of r then return \"gave up\"\n"
            "return \"typed:\" & (text returned of r)\n"
            % (_literal(question(request)), ASK_MINUTES * 60))


def notice_script(text):
    return ("display dialog %s with title \"Session guard is broken\" buttons {\"OK\"} "
            "default button \"OK\" with icon stop giving up after %d\n"
            % (_literal(visible(text)), NOTICE_MINUTES * 60))


def run_dialog(script):
    """(exit code, stdout, stderr) of the real dialog. The only place it is
    reached, and it refuses in a trial: tests replace it."""
    why = closed()
    if why:
        raise RuntimeError(why)
    import subprocess
    r = subprocess.run([OSASCRIPT, "-"], input=script.encode("utf-8"), capture_output=True,
                       timeout=(NOTICE_MINUTES + 1) * 60)
    return r.returncode, r.stdout.decode("utf-8", "replace"), r.stderr.decode("utf-8", "replace")


def answer(request, dialog=None):
    """Put one question and act on the reply. Returns the event logged."""
    rule, command, session = request["rule"], request["command"], request["session"]
    said = {"rule": rule, "session": session, "sha256": sha(command)}
    try:
        code, out, err = (dialog or run_dialog)(question_script(request))
        reply = out.strip()
        if code == 0 and reply.startswith("typed:"):
            if reply[6:].strip().lower() == AGREED:
                grant(rule, command, session)
                event = "approved"
            else:
                event = "declined"
        elif code == 0 and reply == "gave up":
            event = "no-answer"
        elif code and "-128" in err:        # AppleScript's "user cancelled"
            event = "declined"
        else:
            event, said["detail"] = "broken", "the approval dialog failed to open"
    except Exception as e:
        event, said["detail"] = "broken", "the approval dialog failed (%s)" % type(e).__name__
    log(event, **said)
    name = key(rule, command, session)
    _drop(os.path.join(home(), "pending", name))
    if event == "declined":
        _mark("declined-" + name, ASK_MINUTES)
    return event


def main(argv):
    if argv not in (["ask"], ["notice"]):
        print("guardstate.py is run by sessionguard.py; see its docstring.", file=sys.stderr)
        return 2
    request = json.load(sys.stdin)
    if argv == ["ask"]:
        answer(request)
    else:
        run_dialog(notice_script(request["text"]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
