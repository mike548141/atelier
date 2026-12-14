#!/usr/bin/env python3
"""titlehook -- name a session for its repo and its run, not for the command.

Why (board 210/710): the principal, 2026-11-29, verbatim: "When I run a session
using /atelier:work run they all end up with the same tab name in vscode which
makes the session hard to distibguish. Can we do something so it better
reflects the work done in the session rather than the command to start the
work. In particular I dont want the work Atelier on all of them because it
makes me think of the repo rather than the command / skill name". Claude Code
titles an unnamed session from its first prompt, and every `/atelier:work run`
expands to the same skill text, so every tab read "Atelier work plan command"
or the like.

  titlehook.py   UserPromptSubmit hook: reads the hook JSON on stdin. When the
                 prompt is an `/atelier:<subject> <action>` command with a
                 label below, it prints `hookSpecificOutput.sessionTitle` as
                 "<messaging name> · <label>", plus ": <brief>" when words were
                 typed after the command, e.g. "infra-4c · queue run: NAS
                 backups". The messaging name already carries the repo and a
                 per-session tag, and matches the session's opening id line.
                 Never blocks; always exits 0.

It never overwrites a title someone else set: when the hook input carries a
custom `session_title` that is not the one this hook last set (kept in
`<config>/session-titles/<session id>`), the session was named by hand
(`/rename`, the tab's Rename action, `--name`) and is left alone. A later
command in the same session retitles only a title this hook set.

Limit, measured 2026-11-29 (Claude Code 2.1.332): only SessionStart and
UserPromptSubmit hooks can set a title, so a title changes when the principal
submits a prompt, never mid-turn; a session cannot rename itself.

  CLAUDE_CONFIG_DIR   the user-level dir (default ~/.claude).
"""
import glob
import json
import os
import re
import sys
import time

TAG = "titlehook"
RETRY_S = 1.0
BRIEF_MAX = 48

# (subject, action) -> what the session is for. Actions absent here (session
# onramp/close, worktree, a bare subject's menu) leave the title alone: they
# say nothing about the session's work.
LABELS = {
    ("work", "run"): "queue run",
    ("work", "plan"): "queue plan",
    ("review", "run"): "review drain",
    ("review", "plan"): "review plan",
    ("review", "brief"): "review brief",
    ("fleet", "sweep"): "fleet sweep",
    ("fleet", "pins"): "fleet pins",
    ("repo", "create"): "repo setup",
    ("repo", "scan"): "repo scan",
    ("repo", "hook"): "scan hook install",
}

COMMAND = re.compile(r"\A/atelier:([a-z-]+)(?:[ \t]+([a-z-]+))?(.*)\Z", re.S)


def user_dir():
    return os.environ.get("CLAUDE_CONFIG_DIR") or os.path.join(os.path.expanduser("~"), ".claude")


def find_name(session_id, wait=RETRY_S):
    """The messaging name of the session whose registry record has this id."""
    deadline = time.monotonic() + wait
    pattern = os.path.join(user_dir(), "sessions", "*.json")
    while True:
        for p in glob.glob(pattern):
            try:
                with open(p, encoding="utf-8") as f:
                    rec = json.load(f)
            except (OSError, ValueError):
                continue
            if isinstance(rec, dict) and rec.get("sessionId") == session_id:
                name = rec.get("name")
                if isinstance(name, str) and name:
                    return name
        if time.monotonic() >= deadline:
            return None
        time.sleep(0.2)


def clip(text, limit=BRIEF_MAX):
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) <= limit:
        return text
    cut = text[:limit].rsplit(" ", 1)[0] or text[:limit]
    return cut.rstrip(" ,;:.-") + "…"


def brief_of(rest):
    """The first line typed after the command, or '' (a paste is not a brief)."""
    for line in rest.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("<pasted_content") or line.startswith("[Pasted text"):
            return ""
        return clip(line)
    return ""


def title_for(prompt, name):
    m = COMMAND.match((prompt or "").strip())
    if not m:
        return None
    subject, action, rest = m.group(1), m.group(2), m.group(3)
    label = LABELS.get((subject, action or ""))
    if not label:
        return None
    if rest and not rest[:1].isspace():
        return None                     # "/atelier:work runner": not this command
    brief = brief_of(rest or "")
    return "%s · %s%s" % (name, label, (": " + brief) if brief else "")


def state_path(session_id):
    safe = re.sub(r"[^A-Za-z0-9-]", "", session_id)
    return os.path.join(user_dir(), "session-titles", safe)


def last_set(session_id):
    try:
        with open(state_path(session_id), encoding="utf-8") as f:
            return f.read().strip()
    except OSError:
        return None


def remember(session_id, title):
    p = state_path(session_id)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(title + "\n")


def decide(data):
    """The title to set, or None. Pure apart from the name lookup and state read."""
    sid = data.get("session_id") or os.environ.get("CLAUDE_CODE_SESSION_ID")
    prompt = data.get("prompt")
    if not sid or not isinstance(prompt, str) or not prompt.lstrip().startswith("/atelier:"):
        return sid, None
    current = data.get("session_title")
    if isinstance(current, str) and current.strip() and current.strip() != last_set(sid):
        return sid, None                # named by hand: leave it
    name = find_name(sid)
    if not name:
        cwd = data.get("cwd") or os.getcwd()
        name = os.path.basename(cwd.rstrip("/")) or "session"
    title = title_for(prompt, name)
    if not title or title == current:
        return sid, None
    return sid, title


def main():
    try:
        try:
            data = json.load(sys.stdin)
        except Exception:
            data = {}
        if not isinstance(data, dict):
            data = {}
        sid, title = decide(data)
        if not title:
            return 0
        try:
            remember(sid, title)
        except OSError:
            pass
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "UserPromptSubmit",
                                                 "sessionTitle": title}}, ensure_ascii=False))
    except BaseException:       # a hook error helps no one; say nothing
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
