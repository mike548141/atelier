#!/usr/bin/env python3
"""sessionguard -- a Claude Code PreToolUse hook: the safety rules no session can
forget, because the harness runs them and not the model (board 320/990).

Why: house doctrine already said never to kill by name, and a session that had
not been told ran `pkill -f 'pytest' -U 501` on a Mac, where the last two words
are read as more patterns; it ended the editor and every session in it. A rule a
session can forget is not a guard.

WHAT IT BLOCKS today, one family (`guardengine.py` holds the rules):

  - `pkill` and `killall`, whatever their options and in any case (`PKILL`);
  - `kill` whose targets come from a search of the process table: `kill $(pgrep
    x)`, `pgrep x | xargs kill`, `lsof -t ... | xargs kill`, and a variable the
    same command filled from one (`p=$(pgrep x); kill $p`, `for p in $(...)`,
    `... | while read p`), or a file it did (`pgrep x > f; kill $(cat f)`);
  - `kill -1`, `kill 0`, and a negative target (a process group);
  - any of these through `sudo`, `env`, `nice`, `timeout`, `bash -c`, `eval`,
    `trap`, `ssh`, `docker exec|run`, `find -exec`, `xargs`, `$( )`, or a heredoc
    or `echo` fed to a shell;
  - a tool call that may write to the guard's own files (its approvals above all):
    a command that names them passes only if it is one of a short list that read.

What passes: `kill` of PIDs written out, of `$variables` the session recorded
(`$!`, a pid file) and of `%jobs`; `kill -0`; `pgrep`, `ps` and `lsof` to list;
and the words in a commit message, a search, a file or a heredoc that is data.

WHAT HAPPENS when a rule fires: the call is blocked, and the session is told
what was blocked, why, the safe route, and not to work around it. The principal
sees a line in the session and is asked in a dialog, where the approval is
typed, never clicked (`guardstate.py` says how, and why). No answer leaves it
blocked while the session carries on. A standing approval is an entry in a file
only the principal edits.

IF THE GUARD ITSELF BREAKS the call goes through, unchecked, and it says so
loudly: a warning in the session, a notice on the principal's screen, and a
`broken` line in the log. NOT BUILT YET: nothing reads that log at a session's
close, so a refusal or a breakage shows there only if the session, which is told
to, says so. Letting a call through when the guard breaks is the
principal's ruling (*"Let through, warn loudly"*). Once a rule HAS fired, though,
nothing that goes wrong afterwards lets the command run: not the log, an approval,
the dialog, an error or the clock. The house's rules are judged before any of the
guard's files is opened, and those files are then left to a second process, so a
disk that stalls cannot hold the refusal back (`guardengine.pre`).

LIMITS, honestly. It reads command text, so it is a seatbelt and not a wall: a
kill inside a script file, a program's own code, an alias, or a word put together
as the command runs is not seen, and a session set on getting past it can. The one
list of what it does and does not stop, threat by threat, is in tools/README.md.
A process group the session itself started is blocked like any other.

COST. It sits in front of every command, so the usual call is a search of the
payload's bytes for a word some rule cares about and nothing more: no JSON, no
rules, no state. Only a call holding one loads `guardengine.py`. The price: a
harness that changed the payload's inner shape is noticed at the first call that
holds such a word, not at the first call. Nothing is
shared between calls but one-line appends to the log, so a burst does not queue.

  sessionguard.py pre               the hook: a payload on stdin
  sessionguard.py session-start     a SessionStart hook: warns if the self-test fails
  sessionguard.py --self-test       the same for a person; exit 1 on a fault
  sessionguard.py --try 'COMMAND'   the verdict on one command; exit 1 if blocked.
                                    Asks nobody, logs nothing, uses no approval

Wiring, state folder, file formats and the install steps: tools/README.md.
Tests: tools/test_sessionguard.py.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# A payload with none of these in it can match no house rule. Lower case.
TRIGGERS = (b"kill", b"guardstate")


def passes(raw):
    """Whether these payload bytes can be let through unread. True only for a
    whole payload of the known shape with no rule's word in it."""
    text = raw.strip()
    if not (text[:1] == b"{" and text[-1:] == b"}" and b'"tool_name"' in text
            and b'"tool_input"' in text):
        return False            # not what the harness sends: the engine says so
    # A letter spelled as an escape (`\u006b`) hides the word from a reader of bytes.
    if any(b"\\u00" + d in text for d in (b"4", b"5", b"6", b"7")):
        return False
    # A line carried on inside the word, then quotes and backslashes, come out, so
    # `p"kil"l` is still the word.
    text = text.replace(b"\\\\\\n", b"").translate(None, b"'\"\\").lower()
    home = os.environ.get("SESSIONGUARD_HOME")
    if not home:
        home = os.path.join(os.environ.get("CLAUDE_CONFIG_DIR")
                            or os.path.expanduser("~/.claude"), "sessionguard")
    if any(t in text for t in TRIGGERS + (os.path.basename(home).lower().encode(),)):
        return False
    rules = os.path.join(home, "rules.json")
    if not os.path.lexists(rules):
        return True
    import json
    import signal

    def late(_signal, _frame):
        raise TimeoutError
    clock = getattr(signal, "setitimer", None)
    try:
        if clock:
            signal.signal(signal.SIGALRM, late)
            clock(signal.ITIMER_REAL, 1)
        with open(rules, "rb") as f:
            return not any(p.lower().encode() in text
                           for r in json.load(f)["rules"] for p in r["programs"])
    except Exception:
        return False            # the engine says what is wrong with it, or that it stalls
    finally:
        if clock:
            clock(signal.ITIMER_REAL, 0)


def broken(error, raw):
    """The reply when the guard could not judge a call: it goes ahead, loudly."""
    import re
    session = re.search(rb'"session_id"\s*:\s*"([\w.-]{1,80})"', raw)
    at = error.__traceback__
    while at is not None and at.tb_next is not None:
        at = at.tb_next
    # Never the message of an unexpected error: it may quote the command.
    ours = any(c.__name__ == "Broken" for c in type(error).__mro__)
    what = str(error) if ours else "%s at %s:%s" % (
        type(error).__name__, os.path.basename(at.tb_frame.f_code.co_filename) if at else "?",
        at.tb_lineno if at else "?")
    text = ("Session guard is BROKEN (%s). This call was NOT checked and went ahead, and no "
            "safety rule holds until it is fixed." % what)

    def record(say):
        say(guardstate.log("broken", detail=what,
                           session=session.group(1).decode() if session else "unknown"))
        guardstate.notice(what, text)
    try:
        import guardstate
        trouble, fault = guardstate.aside(record, 2)
        if trouble or fault:
            text += " Also: %s." % (trouble or "the part that writes the log " + fault)
    except Exception:
        text += " It could not be logged either."
    return {"systemMessage": text, "hookSpecificOutput": {
        "hookEventName": "PreToolUse", "additionalContext":
            text + " Tell the principal in your reply and at your close. Kill only by a PID you "
                   "recorded."}}


def pre():
    raw = b""
    try:
        raw = sys.stdin.buffer.read()
        if passes(raw):
            return 0
        sys.path.insert(0, HERE)        # `-I` leaves it out
        import guardengine
        reply = guardengine.pre(raw)
    except Exception as e:
        reply = broken(e, raw)
    if reply:
        import json
        print(json.dumps(reply))
    return 0


def main(argv):
    if argv == ["pre"]:
        return pre()
    sys.path.insert(0, HERE)
    if argv[:1] == ["--try"] and len(argv) == 2:
        import guardengine
        rules, problems = guardengine.load_rules()
        for p in problems:
            print("problem: " + p, file=sys.stderr)
        hits = guardengine.judge(argv[1], rules)
        for rule, shape in hits:
            print("%s by `%s`: %s. Safe route: %s" % (
                "BLOCKED" if rule["action"] == "deny" else "watched", rule["id"],
                guardengine.SHAPES.get(shape, shape), rule["route"]))
        if not hits:
            print("allowed")
        return 1 if any(r["action"] == "deny" for r, _ in hits) else 0
    if argv in (["--self-test"], ["session-start"]):
        note = None
        try:
            import guardengine
            note = guardengine.unasked()
            faults = guardengine.self_test()
        except Exception as e:
            faults = ["it cannot start (%s)" % type(e).__name__]
        if argv == ["--self-test"]:
            print("\n".join("fault: " + f for f in faults) or "session guard: self-test passed")
            if note:
                print("note: " + note)
            return 1 if faults else 0
        text = ""
        if faults:
            text = "Session guard FAILED its self-test: %s. Until it is fixed it may let " \
                   "through what it should block. " % "; ".join(faults)
        # Off macOS there is never a dialog, which needs no saying at every start.
        if note and sys.platform == "darwin":
            text += "Session guard: %s." % note
        if text:
            import json
            text = text.strip()
            print(json.dumps({"systemMessage": text, "hookSpecificOutput": {
                "hookEventName": "SessionStart", "additionalContext": text}}))
        return 0
    print(__doc__.split("\n\n")[-2], file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
