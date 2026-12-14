"""Where Claude Code keeps its session logs, and the little the two Python tools read from them (`490/030`).

Not a tool: `ccfleet` and `cclimitwatch` load it, as they load `claudecall.py`. It is the
Python half of `ccstore.js`, which every Node tool loads and which owns the rest: the
price of a turn, the archive, the first working directory, duplicate records. Both read
the same synthetic tree, `fixtures/store/`, and the same expected answers in its
`cases.json`, so a change to the format that one of them misses fails the other's test.

It holds the config folder, a session's transcript by id, the top-level transcripts, a
record read tolerantly, a record's text, and the first and last records of a log by
bytes. A tool that needs more reads it through the Node module (`ccopen` and `cclive`
already do), so the interpreting of a record has one home.

Python 3.8, standard library only.
"""

import glob
import json
import os
import re

TAIL_BYTES = 262144   # a log's last message sits in its tail
KINDS = ("user", "assistant")


def config_dir(env=None):
    """Claude Code's own directory: $CLAUDE_CONFIG_DIR, else ~/.claude, as an absolute path."""
    v = (os.environ if env is None else env).get("CLAUDE_CONFIG_DIR")
    return os.path.abspath(os.path.expanduser(v or "~/.claude"))


def projects_dir(cfg=None):
    return os.path.join(cfg or config_dir(), "projects")


def sessions_dir(cfg=None):
    """Its registry of running sessions, one record per process."""
    return os.path.join(cfg or config_dir(), "sessions")


def session_logs(sid, cfg=None):
    """The transcripts a session id has: projects/*/<sid>.jsonl. A session that moved into a
    worktree still logs under the folder it began in, so every folder is looked in. Never a
    subagent's own log, which sits a level deeper."""
    return sorted(glob.glob(os.path.join(glob.escape(projects_dir(cfg)), "*", glob.escape(sid) + ".jsonl")))


def top_level_logs(cfg=None):
    """Every session's own transcript, sorted: projects/*/*.jsonl, none of a subagent's."""
    return sorted(glob.glob(os.path.join(glob.escape(projects_dir(cfg)), "*", "*.jsonl")))


def registry_files(cfg=None):
    """The registry's records of running sessions: sessions/*.json, sorted."""
    return sorted(glob.glob(os.path.join(glob.escape(sessions_dir(cfg)), "*.json")))


AGENT_LOG = re.compile(r"^agent-(.+)\.jsonl(\.gz)?$")


def subagent_logs(path):
    """The agent logs of the session whose own log is `path`, sorted: <session>/subagents/agent-<id>.jsonl
    beside <session>.jsonl. Other entries (a model-calls folder, a stray file) are not logs. [] when the
    session ran none, or its folder cannot be read."""
    stem = re.sub(r"\.jsonl(\.gz)?$", "", os.path.basename(path))
    d = os.path.join(os.path.dirname(path), stem, "subagents")
    try:
        names = sorted(os.listdir(d))
    except OSError:
        return []
    return [os.path.join(d, n) for n in names if AGENT_LOG.match(n)]


def parse_record(line):
    """A log line as a record, or None: a blank, torn or non-object line is no record."""
    if not line:
        return None
    try:
        o = json.loads(line)
    except ValueError:
        return None
    return o if isinstance(o, dict) else None


def content_text(content):
    """The text of a message.content (a string, or a list of typed blocks): the text blocks,
    joined by newlines. A block without a string `text` adds an empty one."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(b["text"] if isinstance(b.get("text"), str) else ""
                         for b in content if isinstance(b, dict) and b.get("type") == "text")
    return ""


def message_text(msg):
    """The text of a record's `message`."""
    return content_text(msg.get("content")) if isinstance(msg, dict) else ""


def records(path):
    """(line index, record) for each record of a log, oldest first. Lines are split on the
    newline alone: a record may hold other separators."""
    with open(path, encoding="utf-8", errors="replace", newline="\n") as f:
        for n, line in enumerate(f.read().split("\n")):
            o = parse_record(line)
            if o is not None:
                yield n, o


def head_text(path, nbytes):
    """The first `nbytes` of a log, as text (a cut character is dropped, not an error)."""
    with open(path, "rb") as f:
        return f.read(nbytes).decode("utf-8", "ignore")


def tail_lines(path, nbytes=TAIL_BYTES):
    """The whole lines of a log's last `nbytes`, oldest first. The first line of a cut tail is
    torn and is dropped. Raises OSError when the log cannot be read."""
    size = os.path.getsize(path)
    start = max(0, size - nbytes)
    with open(path, "rb") as f:
        f.seek(start)
        lines = f.read().decode("utf-8", "ignore").split("\n")
    return lines[1:] if start > 0 else lines


def last_record(path, kinds=KINDS, nbytes=TAIL_BYTES):
    """The last record of one of these kinds in a log's tail, or None."""
    for line in reversed(tail_lines(path, nbytes)):
        o = parse_record(line)
        if o is not None and o.get("type") in kinds:
            return o
    return None
