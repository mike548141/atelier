"""commitmsg — reading a commit message, for the commit-message plane's checks.

Shared by the scanners that declare a `msg` template in `tools/floor.py`
(`namescan`, `quotescan`, `320/810`), so the message is cleaned one way and the
pushed range is worked out one way. Stdlib-only; not a scanner.

THE TWO SOURCES a check reads, one per plane. On the `msg` plane the file git
handed the `commit-msg` hook, read before git's own cleanup, so a `--verbose`
scissors section may still be there and is removed here; comment lines are
removed only when git will remove them (`git_strips_comments`), because with
`-m` or `-F` git keeps a line that starts with the comment character, and it
lands (`160/1390` MP1). On the `ci` plane, `git log` over the pushed range
(`pushed_range`), read as git stored it: history already went through git's
cleanup, so every line in it is a line that landed, a `#` line included; a
check reports over it and never blocks.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

# One record per commit, the sha on its first line and the message after it,
# records parted by NUL (`-z`): the one byte git refuses in a message, where a
# `\x01` separator cut a message that carried one (160/1420 QT9).
_LOG_FORMAT = "--format=%H%n%B"
SHA_RX = re.compile(r"^[0-9a-f]{40,64}$")


def _git(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(root), *args],
                          capture_output=True, text=True, errors="replace", check=False)


def comment_char(root: Path) -> str:
    """`core.commentChar`, or `#`. An `auto` setting reads as `#`: the file is
    the message as git wrote it, and auto has no one character to name."""
    out = _git(root, "config", "--get", "core.commentChar")
    value = out.stdout.strip() if out.returncode == 0 else ""
    return value[0] if value and value != "auto" else "#"


def clean(text: str, cc: str = "#", strip_comments: bool = True) -> str:
    """Anything from a verbose commit's scissors line down removed, and comment
    lines too when `strip_comments`. Git does this itself after the hook runs;
    the hook runs first."""
    scissors = re.compile(rf"^{re.escape(cc)} -+ >8 -+\s*$")
    kept: list[str] = []
    for line in text.splitlines():
        if scissors.match(line):
            break
        if strip_comments and line.startswith(cc):
            continue
        kept.append(line)
    return "\n".join(kept).rstrip("\n")


def git_strips_comments(root: Path, env: dict | None = None) -> bool:
    """Whether git will drop comment lines from this message after the hook,
    mirroring its cleanup choice (`160/1390` MP1). With no editor (`-m`, `-F`)
    git keeps them, and tells the hook so by setting `GIT_EDITOR=:`; with an
    editor it strips them. `commit.cleanup` overrides: `strip` always strips,
    `whitespace`, `verbatim` and `scissors` never do. A `--cleanup` flag on the
    command line does not reach the hook, so it cannot be read here."""
    env = os.environ if env is None else env
    out = _git(root, "config", "--get", "commit.cleanup")
    mode = out.stdout.strip().lower() if out.returncode == 0 else "default"
    if mode == "strip":
        return True
    if mode in ("whitespace", "verbatim", "scissors"):
        return False
    return env.get("GIT_EDITOR") != ":"


def read_message(path: Path, root: Path, env: dict | None = None) -> str:
    return clean(path.read_text(encoding="utf-8", errors="replace"), comment_char(root),
                 git_strips_comments(root, env))


def subject(message: str) -> str:
    """The first non-blank line, which is the title git and every host show."""
    for line in message.splitlines():
        if line.strip():
            return line.strip()
    return ""


def body(message: str) -> str:
    """The message below its title (`subject`): what an exemption in the body is
    looked for in, so a title cannot carry its own."""
    lines = message.splitlines()
    for i, line in enumerate(lines):
        if line.strip():
            return "\n".join(lines[i + 1:])
    return ""


def branch(root: Path, env: dict | None = None) -> str:
    """The branch being committed to or pushed. An empty string on a detached
    HEAD, which has no name to read."""
    env = os.environ if env is None else env
    for key in ("GITHUB_HEAD_REF", "GITHUB_REF_NAME"):
        if env.get(key):
            return env[key]
    out = _git(root, "symbolic-ref", "-q", "--short", "HEAD")
    return out.stdout.strip() if out.returncode == 0 else ""


def staged_files(root: Path) -> list[str]:
    """What this commit will carry, every status included, read through the
    index git has set for the hook (`GIT_INDEX_FILE` is inherited), so a
    path-scoped commit sees only what it named. A deletion counts."""
    out = _git(root, "diff", "--cached", "--name-only", "--no-renames", "-z")
    if out.returncode != 0:
        raise RuntimeError(f"git diff --cached failed: {out.stderr.strip()}")
    return [p for p in out.stdout.split("\0") if p]


@dataclass
class Commit:
    sha: str
    message: str


def commits(root: Path, spec: str) -> list[Commit]:
    """Every commit in `spec`, newest first. Raises RuntimeError if git cannot
    read the range: a range nobody could read is not a clean range. An empty
    `spec` is `pushed_range` saying there is nothing here to read.

    `spec` is read as revisions only: it follows `--end-of-options` and is
    followed by `--`, so `--output=<file>` cannot make `git log` write a file
    or `--since=` read nothing and report clean (`160/1420` QT4, `160/1410`
    NS7), and a path such as `.` is refused rather than quietly simplifying
    history (`160/1420` QT14). `--all` alone is passed as the option it is:
    leakscan's own default."""
    if not spec:
        return []
    revs = ["--all"] if spec == "--all" else ["--end-of-options", spec]
    out = _git(root, "log", "-z", _LOG_FORMAT, *revs, "--")
    if out.returncode != 0:
        raise RuntimeError(f"git log {spec} failed: {out.stderr.strip()}")
    found: list[Commit] = []
    for record in out.stdout.split("\0"):
        sha, _, message = record.lstrip("\n").partition("\n")
        if SHA_RX.match(sha):
            # As stored: git's cleanup already ran, so a `#` line here landed
            # (`160/1390` MP1, `160/1420` QT2, `160/1410` NS9).
            found.append(Commit(sha, message.rstrip()))
    return found


def commit_files(root: Path, sha: str) -> list[str]:
    """The paths one commit changed, deletions included. Only a full sha is
    passed to git, followed by `--`, so nothing read from a log can reach it
    as an option (160/1390 MP8). For a merge, the paths it changed against
    every parent (`-c`): the merge's own change, which no single-parent
    commit carries (160/1420 QT5). Raises RuntimeError when git cannot read
    the commit: an unread commit is not one that touched nothing."""
    if not SHA_RX.match(sha):
        raise RuntimeError(f"not a commit id: {sha[:60]!r}")
    out = _git(root, "diff-tree", "-c", "--no-commit-id", "--name-only",
               "--no-renames", "-r", "-z", "--root", sha, "--")
    if out.returncode != 0:
        raise RuntimeError(f"git diff-tree {sha[:12]} failed: {out.stderr.strip()}")
    return [p for p in out.stdout.split("\0") if p]


def show(root: Path, rev_path: str) -> str | None:
    """One side of a path, `<rev>:<path>` (or `:<path>`, the index git set for
    the hook), as text; None where the path does not exist there. Read by
    `quotescan`'s authority surfaces, which compare a region before and after."""
    out = _git(root, "cat-file", "blob", rev_path)
    return out.stdout if out.returncode == 0 else None


def pushed_range(root: Path, env: dict | None = None) -> tuple[str, str]:
    """(git log spec, note) for the commits this CI run covers. Inside Actions
    the event's own `before` or a pull request's base; anywhere else, and for a
    new branch or an unreachable base, `HEAD^..HEAD` and a note saying so.
    Falls back rather than failing: this reading is report-only, and a shallow
    clone or a force-push must not red a build over a message nobody can edit."""
    env = os.environ if env is None else env
    base = _event_base(env)
    if base and _resolves(root, f"{base}^{{commit}}"):
        return f"{base}..HEAD", ""
    if not _resolves(root, "HEAD"):
        return "", "no commits to read here"
    note = "no pushed range known: reading HEAD only" if not base \
        else "pushed base not in this clone: reading HEAD only"
    return "HEAD^..HEAD" if _resolves(root, "HEAD^") else "HEAD", note


def _resolves(root: Path, rev: str) -> bool:
    return _git(root, "rev-parse", "--verify", "--quiet", rev).returncode == 0


def _event_base(env: dict) -> str:
    try:
        event = json.loads(Path(env.get("GITHUB_EVENT_PATH", "")).read_text(
            encoding="utf-8"))
    except (OSError, ValueError):
        return ""
    base = (event.get("pull_request") or {}).get("base", {}).get("sha") \
        or event.get("before") or ""
    return base if SHA_RX.match(base or "") and set(base) != {"0"} else ""
