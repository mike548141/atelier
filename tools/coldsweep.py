#!/usr/bin/env python3
"""coldsweep — the tree search a cold reviewer runs, with rule 2's bar built in.

THE DEFECT THIS EXISTS FOR (the principal's ruling, 2026-08-17, after the third
instance). A rule-4 cold reviewer must not read the author's records — the
session log, the session records, the harvested board, prior verdicts — because
the author's account of the work is exactly what a cold pass is meant to be
formed without (`REVIEW.md` rule 2). Reviewers were told to exclude those paths
and did try. Three times the exclusion silently did not apply, most often
because the pattern assumed a `./` prefix that `grep -r <dir>` does not emit, so
`--exclude-dir=./docs/sessions` matched nothing and the sweep ran wide open. The
reviewer then formed findings while holding the author's framing, and in the
worst case held a prior verdict's findings before writing its own.

The rule was restated after each instance. Three instances in, restatement is
measurably not the fix — so the exclusion becomes the DEFAULT and the wide sweep
becomes the exception you have to ask for by name.

WHY IT DOES NOT SHELL OUT TO GREP. The defect was never in the reviewer's care;
it was in matching a path by string prefix against output whose prefix is a
platform detail. This tool walks the tree with `pathlib` and filters on the
RELATIVE PATH PARTS, which have no prefix to get wrong. `./docs/sessions`,
`docs/sessions`, `docs/sessions/` and an absolute root all resolve to the same
exclusion because none of them is ever compared as text.

WHAT IT IS NOT. Not a floor check, and deliberately not in the registry: it
gates no commit and has no verdict. It is a reviewer's instrument, and its whole
value is being the path of least resistance at the moment a reviewer wants to
search. A guard that makes the safe thing easier is doing the same work as one
that makes the unsafe thing fail — see `GUARDS.md`.

USAGE

    python3 tools/coldsweep.py 'PATTERN'                # the barred set excluded
    python3 tools/coldsweep.py -i 'pattern'             # case-insensitive
    python3 tools/coldsweep.py --also-exclude docs/roadmap/160-x 'PATTERN'
    python3 tools/coldsweep.py --list-barred            # what would be excluded
    python3 tools/coldsweep.py --include-barred 'PAT'   # the exception, loudly
    python3 tools/coldsweep.py --commit SHA             # a landing commit, body-free
    python3 tools/coldsweep.py --commit SHA --path tools/x.py   # scoped diff

Exit codes follow grep so it drops into a pipeline: 0 matched, 1 no match,
2 the search itself failed, which includes any file it could not read (each is
named on stderr). A broken sweep is not a clean one. A sweep prints its hits, and
only its hits, on stdout. `--commit` exits
0 when it printed something in scope, 1 when nothing was in scope (a `--path`
typo is the usual cause) and 2 when it could not (unknown sha, not a repo,
shallow boundary, a root below the repository top).

READING A LANDING COMMIT (`--commit`). A cold brief says to read the landing
commit's "subject, stat and diff only" and bars its message body until phase 2,
because the body is the author's account of the work (rule 2 again). The natural
commands all print the body: `git show <sha> -- <paths>` puts it before the
diff and `git show --stat` prints it above the stat. Four of twenty-one
reviewers in one batch read it that way, each by the obvious command, so the
bar was unfollowable as written. `--commit` prints exactly the allowed view and
nothing else: `<short sha> <subject>`, then `git diff --stat`, then `git diff`,
against the commit's first parent (a root commit is diffed against the empty
tree). The subject is the message's first LINE: the message is read into memory
to take it, and nothing after that line is ever printed (so a message with no
blank line after its subject, or with CRLF line ends, cannot carry more than the
first line out). The guarantee is "never printed", not "never requested".

The rule-2 barred set applies to the diff as it does to the tree search: a
landing commit usually adds a session file under `docs/sessions/`, which IS
the author's account, so those hunks are left out and the run says which files it dropped, by name
only. `--also-exclude` adds to the set; `--include-barred` lifts it with the
same disclosure banner. `--path` scopes the diff to given paths (repeatable).

THE BOARD STORE IS LEFT OUT BY DEFAULT (160/930 BF1, the principal's answer
2026-11-09: fix the reviewer's side). A rule-4 landing commit usually also edits
the intent record's board item and the queue pointer, which are the author's
account too, and a run with no `--path` used to print their hunks under a clean
"message body not read" line. With no `--path`, the board store (`docs/roadmap/`
and `docs/ROADMAP.md`) is left out of the diff as well and named on the closing
line. Naming a board file with `--path` is the deliberate act that shows it, and
it is then named on the closing line as shown. `--include-barred` lifts this
default too.

THINGS WORTH KNOWING ABOUT THE DIFF (160/930 BF11, BF12). The bar follows the
PATH, not the content: a record renamed out of `docs/sessions/` prints as an add
and a file renamed into it prints its old content as a deletion. `--path`
accepts git pathspec magic, including negative-only specs that mean "everything
else"; every exclusion still holds. A `--path` that matches no changed file is
named on stderr, and when nothing at all is in scope the run exits 1.
`--root` must be the repository's top when inside a git repository, because the
bar is measured from the root: a root below the top is refused, not guessed at.

WHERE THE RECORDS LIVE (160/240 SW2). The barred and board paths above are
written under `docs/`, the default. A repo whose `.atelier-floor.json` declares
its records tree elsewhere (`"docs": "notes"`) has them read from there, as the
floor does, so the bar lands on the records it names. If the default bar then
covers no file at all, stderr says so: a bar that matched nothing bars nothing.

NESTED REPOSITORIES (160/240 SW3, 160/410 LW2). A harness worktree nested under
the root (`.claude/worktrees/<name>/`) or any other directory holding a `.git`
is a repository of its own, with its own records. The bar is applied again at
its top, so its copy of a barred file is excluded, never printed as an ordinary
hit. `--also-exclude` stays relative to `--root`.
In a shallow clone the boundary commit has no parent to diff against and the run
exits 2 rather than printing the whole tree as that commit's delta.

DISCLOSURE. Every run prints the exclusion set it used, in a form that can be
pasted into a verdict's provenance: on stderr for a sweep, so it is never
counted as a hit, and on stdout for `--commit`. `--include-barred` prints a
banner, before the hits, saying the reviewer must disclose the exposure, because
under rule 2 a wide sweep is not forbidden — an *undisclosed* one is. It lifts
the default bar only: every `--also-exclude` still holds, and is named.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

# REVIEW.md rule 2's barred set, as paths relative to the repo root. These are
# the author's account of the work — history written for the next session's
# agent, and prior verdicts whose framing is the contamination rule 2 exists to
# prevent. Kept as a tuple of path STRINGS and split into parts at use, never
# matched as text against a search result.
BARRED = (
    # The session log is the folder below. The one-file index it replaced
    # (retired 2026-11-20, `010/270`) left this list on 2026-12-06 (`010/290`),
    # once no repo that runs these tools kept one.
    "docs/sessions",
    "docs/ROADMAP-DONE.md",
    # The same frozen account, cut into item files (`010/220`).
    "docs/roadmap/990-done-before-the-split",
    "docs/reviews",
)

# The board store. A landing commit's board edits (the intent record's item, the
# queue pointer) are the author's account, so a `--commit` read with no `--path`
# leaves them out; naming one with `--path` is the deliberate act that shows it.
# Not part of BARRED: rule 2 does not bar the board in general, and a review's
# own subject can be a board item.
BOARD = (
    "docs/roadmap",
    "docs/ROADMAP.md",
)

# Never worth searching and never worth the noise of excluding by hand.
NOISE = (".git", "node_modules", "__pycache__", ".venv")

BINARY_HINT = b"\x00"


def _parts(rel: str) -> tuple[str, ...]:
    """Path text → comparable parts. The whole point of the tool.

    Accepts `./a/b`, `a/b`, `a/b/`, `a//b` and an absolute path under the root,
    and yields the same parts for all of them, because a prefix that only
    sometimes appears is what broke this three times.
    """
    return tuple(p for p in Path(rel).parts if p not in (".", "/", ""))


def is_barred(rel: Path, barred: tuple[str, ...]) -> str | None:
    """The barred entry that covers `rel`, or None.

    A file is barred if a barred path IS it or is one of its ancestors.
    Compared parts-wise, so no prefix spelling can make the bar miss.
    """
    rel_parts = rel.parts
    for entry in barred:
        ep = _parts(entry)
        if not ep:
            continue
        if rel_parts[: len(ep)] == ep:
            return entry
    return None


FLOOR_CONFIG = ".atelier-floor.json"


class ConfigError(Exception):
    """The repo's floor config cannot say where its records live."""


def docs_dir(root: Path) -> str:
    """The records tree `root` declares (`.atelier-floor.json` `docs`, as the
    floor reads it), or `docs`. Raises `ConfigError` when the file is there but
    unreadable or the value is not a relative path inside the root: guessing
    `docs` then could bar the wrong tree and print a clean line (SW2)."""
    path = root / FLOOR_CONFIG
    if not path.is_file():
        return "docs"
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise ConfigError(f"{FLOOR_CONFIG} is unreadable: {e}") from e
    docs = raw.get("docs", "docs") if isinstance(raw, dict) else None
    if not isinstance(docs, str) or not _parts(docs) \
            or Path(docs).is_absolute() or ".." in Path(docs).parts:
        raise ConfigError(f"{FLOOR_CONFIG}: `docs` must be a relative path "
                          f"inside the repo, got {docs!r}")
    return docs


def under_docs(entries: tuple[str, ...], docs: str) -> tuple[str, ...]:
    """`entries` written under `docs/`, moved to the declared records tree."""
    if _parts(docs) == ("docs",):
        return entries
    out = []
    for entry in entries:
        parts = _parts(entry)
        if parts and parts[0] == "docs":
            parts = _parts(docs) + parts[1:]
        out.append("/".join(parts))
    return tuple(out)


def default_barred(root: Path) -> tuple[str, ...]:
    return under_docs(BARRED, docs_dir(root))


def walk_counted(root: Path, barred: tuple[str, ...], nested: bool = True
                 ) -> tuple[list[Path], list[Path], int]:
    """(searchable files, barred files, nested repositories), the files as
    paths relative to root.

    With `nested`, a directory below the root that holds a `.git` entry (a
    harness worktree, a submodule, a clone) is a repository with records of
    its own, so the default bar is applied again at its top, read from its own
    floor config (SW3, LW2). Without it, the bar was measured from the root
    only, and a nested worktree's copy of a barred verdict printed as a hit."""
    kept: list[Path] = []
    skipped: list[Path] = []
    paths = sorted(root.rglob("*"))
    tops: dict[tuple[str, ...], tuple[str, ...]] = {}
    if nested:
        for p in paths:
            if p.name == ".git" and p.parent != root:
                top = p.parent.relative_to(root)
                if any(part in NOISE for part in top.parts):
                    continue
                tops[top.parts] = default_barred(p.parent)
    for p in paths:
        if not p.is_file() or p.is_symlink():
            continue
        rel = p.relative_to(root)
        if any(part in NOISE for part in rel.parts):
            continue
        bar = is_barred(rel, barred)
        if not bar and tops:
            parts = rel.parts
            for k in range(len(parts) - 1, 0, -1):
                inner = tops.get(parts[:k])
                if inner is not None:
                    bar = is_barred(Path(*parts[k:]), inner)
                    break
        (skipped if bar else kept).append(rel)
    return kept, skipped, len(tops)


def walk(root: Path, barred: tuple[str, ...], nested: bool = True
         ) -> tuple[list[Path], list[Path]]:
    """(searchable files, barred files) — both as paths relative to root."""
    kept, skipped, _ = walk_counted(root, barred, nested)
    return kept, skipped


def search(root: Path, pattern: str, files: list[Path], ignore_case: bool,
           unread: list[Path] | None = None) -> list[tuple[Path, int, str]]:
    """Every hit in `files`. A file that cannot be read is added to `unread`,
    for the caller to report: skipped in silence it counts as swept (SW6)."""
    flags = re.IGNORECASE if ignore_case else 0
    rx = re.compile(pattern, flags)
    hits: list[tuple[Path, int, str]] = []
    for rel in files:
        try:
            raw = (root / rel).read_bytes()
        except OSError:
            if unread is not None:
                unread.append(rel)
            continue
        if BINARY_HINT in raw[:8192]:
            continue
        text = raw.decode("utf-8", errors="replace")
        for n, line in enumerate(text.splitlines(), 1):
            if rx.search(line):
                hits.append((rel, n, line.rstrip()))
    return hits


def _git(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True,
        encoding="utf-8", errors="replace")


def _exclusions(barred: tuple[str, ...]) -> list[str]:
    """git pathspec exclusions, each anchored at the repo top so no spelling of a
    barred path can fail to match (the same defect `is_barred` exists for, kept
    out of git's own matching too). Without `top`, an exclusion is measured from
    git's working directory and a run from below the repo top would bar nothing."""
    out = []
    for entry in barred:
        parts = _parts(entry)
        if parts:
            out.append(":(top,exclude)" + "/".join(parts))
    return out


def _pathspec(paths: list[str], barred: tuple[str, ...]) -> list[str]:
    """`-- <positive> <exclusions>` for git."""
    positive = list(paths) if paths else [":/"]
    return ["--", *positive, *_exclusions(barred)]


def repo_top(root: Path) -> Path | None:
    """The git repository's top directory, or None outside a repository."""
    res = _git(root, "rev-parse", "--show-toplevel")
    if res.returncode != 0 or not res.stdout.strip():
        return None
    return Path(res.stdout.strip()).resolve()


def anchor(entry: str, root: Path) -> str | None:
    """`entry` as a path relative to `root`, or None if it lies outside it.

    A relative entry stays as spelled (unless it climbs out with `..`); an
    absolute one is made relative to the resolved root. `_parts` keeps the
    leading directories of an absolute path, so without this an absolute
    `--also-exclude` was never applied and yet was reported as excluded
    (160/930 BF4).
    """
    p = Path(entry)
    if p.is_absolute():
        try:
            return str(p.resolve().relative_to(root))
        except ValueError:
            return None
    if ".." in p.parts:
        return None
    return entry


def _warn_empty_bars(also: "list[str] | tuple[str, ...]", files: list[Path]) -> None:
    """A bar that matches nothing is a bar that bars nothing (160/450, DK9): a
    brief once named a directory that never existed and the sweep enforced
    nothing while the prose declared it. Said on stderr, every run, and never a
    change to the exit code: the read still ran, the reader just learns the
    extra bar was empty."""
    for entry in also:
        if not any(is_barred(rel, (entry,)) for rel in files):
            print(f"coldsweep: warning: --also-exclude {entry} matches no "
                  "file, so it excludes nothing (a typo, or a path that "
                  "does not exist in this tree)", file=sys.stderr)


def show_commit(root: Path, rev: str, paths: list[str],
                barred: tuple[str, ...],
                board: tuple[str, ...] = BOARD,
                include_barred: bool = False,
                also: tuple[str, ...] = ()) -> int:
    """Print a commit's subject, stat and diff — never its message body.

    With `include_barred`, `barred` holds the `--also-exclude` paths alone.
    `also` is those paths again, so one that names nothing can be said (RNV6)."""
    top = _git(root, "rev-parse", "--show-toplevel")
    if top.returncode != 0:
        print(f"coldsweep: --root is not inside a git repository: {root}",
              file=sys.stderr)
        return 2
    # `--end-of-options` is the injection guard: a rev spelled like an option is
    # a rev, never a flag to git.
    res = _git(root, "rev-parse", "--verify", "--quiet", "--end-of-options",
               rev + "^{commit}")
    sha = res.stdout.strip()
    if res.returncode != 0 or not sha:
        print(f"coldsweep: not a commit in this repository: {rev}",
              file=sys.stderr)
        return 2

    parent = _git(root, "rev-parse", "--verify", "--quiet", sha + "^1")
    if parent.returncode == 0:
        base = parent.stdout.strip()
        basis = "first parent"
    else:
        shallow = _git(root, "rev-parse", "--is-shallow-repository")
        if shallow.stdout.strip() == "true":
            print(f"coldsweep: {sha[:12]} has no parent in this shallow clone, "
                  "so its diff would be the whole tree. Deepen the clone "
                  "(git fetch --unshallow) and run again.", file=sys.stderr)
            return 2
        base = _git(root, "hash-object", "-t", "tree", "/dev/null").stdout.strip()
        basis = "empty tree (root commit)"

    # No `--path`: the board store is left out as well (BF1). With one, the
    # reviewer has chosen what to read and the board is shown only if named.
    board_default = not include_barred and not paths
    cut = barred + (board if board_default else ())

    # The message is read to take its first line and no more. `%s` would print
    # the whole first PARAGRAPH, which for a message with no blank line after
    # the subject is the body (BF2). `--no-notes` keeps a notes ref out of it.
    msg = _git(root, "log", "-1", "--no-notes", "--format=%B", sha)
    abbrev = _git(root, "log", "-1", "--no-notes", "--format=%h", sha)
    subject = msg.stdout.split("\n", 1)[0].rstrip("\r")
    spec = _pathspec(paths, cut)
    flags = ["--no-ext-diff", "--no-textconv", "--no-color"]
    stat = _git(root, "diff", "--stat", *flags, base, sha, *spec)
    diff = _git(root, "diff", *flags, base, sha, *spec)
    names = _git(root, "diff", "--name-only", base, sha, "--", ":/")
    kept = _git(root, "diff", "--name-only", base, sha, *spec)
    for r in (msg, abbrev, stat, diff, names, kept):
        if r.returncode != 0:
            print(f"coldsweep: git failed: {r.stderr.strip()}", file=sys.stderr)
            return 2

    if also:
        # Both sides of the commit: a path it adds is in one, a path it
        # deletes only in the other.
        files: list[Path] = []
        for tree in (base, sha):
            ls = _git(root, "ls-tree", "-r", "-z", "--name-only", tree)
            if ls.returncode != 0:
                print(f"coldsweep: git failed: {ls.stderr.strip()}",
                      file=sys.stderr)
                return 2
            files += [Path(n) for n in ls.stdout.split("\0") if n]
        _warn_empty_bars(also, files)

    # A --path that selects no changed file is a typo, a file the commit did not
    # touch, or a barred file: name each (BF3), never a silent clean read.
    unmatched = []
    for pth in paths:
        hit = _git(root, "diff", "--name-only", base, sha, "--", pth,
                   *_exclusions(cut))
        if hit.returncode == 0 and not hit.stdout.strip():
            unmatched.append(pth)

    print(f"{abbrev.stdout.strip()} {subject}")
    print()
    print(stat.stdout.rstrip("\n") or "(no changes in scope)")
    print()
    print(diff.stdout.rstrip("\n"))

    shown = set(kept.stdout.splitlines())
    dropped = [n for n in names.stdout.splitlines()
               if n not in shown and is_barred(Path(n), barred)]
    board_dropped = [n for n in names.stdout.splitlines()
                     if n not in shown and is_barred(Path(n), board)
                     and not is_barred(Path(n), barred)]
    board_shown = [n for n in sorted(shown) if is_barred(Path(n), board)]
    print()
    if include_barred:
        print("⚠️  coldsweep: --include-barred — the rule-2 barred paths were "
              "NOT left out of this diff, nor the board store.")
        if barred:
            print(f"    Still left out by --also-exclude: {', '.join(barred)}.")
        print("    Disclose this exposure in your verdict.")
    else:
        print(f"✓ coldsweep: commit {sha[:12]} read against its {basis}; "
              f"subject, stat and diff of {len(shown)} file(s) printed; "
              "message body not printed.")
        if board_dropped:
            print(f"  {len(board_dropped)} board-store file(s) left out by "
                  f"default ({', '.join(board)}; name one with --path to read "
                  f"it): {', '.join(board_dropped)}.")
        if board_shown:
            print(f"  {len(board_shown)} board-store file(s) SHOWN because "
                  f"--path covered them (author-written; disclose if read): "
                  f"{', '.join(board_shown)}.")
        if not (board_dropped or board_shown):
            print("  0 board-store file(s) left out or shown: none touched.")
        print(f"  {len(dropped)} file(s) left out as rule-2 barred "
              f"({', '.join(barred)}): "
              f"{', '.join(dropped) if dropped else 'none touched'}.")
    for pth in unmatched:
        print(f"coldsweep: --path {pth} matched no changed file in this commit "
              "(a typo, a file it did not touch, or a barred file)",
              file=sys.stderr)
    if not shown:
        print("coldsweep: nothing in scope — no file of this commit is "
              "readable under these paths and bars.", file=sys.stderr)
        return 1
    return 0


def _main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="coldsweep",
        description="tree search with REVIEW.md rule 2's barred paths excluded")
    ap.add_argument("pattern", nargs="?", help="Python regex to search for")
    ap.add_argument("--root", default=".")
    ap.add_argument("-i", "--ignore-case", action="store_true")
    ap.add_argument("--also-exclude", action="append", default=[], metavar="PATH",
                    help="bar this path too — the board item under review, "
                         "a sibling brief; repeatable")
    ap.add_argument("--include-barred", action="store_true",
                    help="THE EXCEPTION: search the barred paths as well. "
                         "Prints a disclosure banner; the verdict must say so. "
                         "--also-exclude still holds")
    ap.add_argument("--list-barred", action="store_true",
                    help="print the exclusion set and the files it covers, "
                         "then exit")
    ap.add_argument("--commit", metavar="SHA",
                    help="print a landing commit's subject, stat and diff "
                         "and NEVER its message body (plain `git show` and "
                         "`git show --stat` print the body, which the cold "
                         "brief bars). Barred paths are left out of the diff")
    ap.add_argument("--path", action="append", default=[], metavar="PATH",
                    help="with --commit: scope the diff to this path; "
                         "repeatable. Naming a board-store file here is what "
                         "shows it (it is left out by default)")
    ap.add_argument("--selftest", action="store_true")
    args = ap.parse_args(argv)

    if args.selftest:
        return selftest()

    root = Path(args.root).resolve()
    if not root.is_dir():
        print(f"coldsweep: --root is not a directory: {root}", file=sys.stderr)
        return 2

    top = repo_top(root)
    if top is not None and top != root:
        print(f"coldsweep: --root must be the repository's top ({top}); the "
              "bar is measured from the root, so a root below it would bar the "
              "wrong paths", file=sys.stderr)
        return 2

    also: list[str] = []
    for entry in args.also_exclude:
        rel = anchor(entry, root)
        if rel is None:
            print(f"coldsweep: --also-exclude {entry} lies outside --root "
                  f"({root}), so it could exclude nothing", file=sys.stderr)
            return 2
        also.append(rel)
    args.also_exclude = also
    scoped: list[str] = []
    for entry in args.path:
        rel = anchor(entry, root)
        if rel is None:
            print(f"coldsweep: --path {entry} lies outside --root ({root})",
                  file=sys.stderr)
            return 2
        scoped.append(rel)
    args.path = scoped

    try:
        docs = docs_dir(root)
    except ConfigError as e:
        print(f"coldsweep: {e}; the records tree is unknown, so the bar "
              "cannot be placed", file=sys.stderr)
        return 2
    default = under_docs(BARRED, docs)
    # --include-barred lifts the default bar only (SW11).
    barred = (() if args.include_barred else default) + tuple(args.also_exclude)

    if args.commit is not None:
        if args.pattern or args.list_barred:
            print("coldsweep: --commit takes no PATTERN and no --list-barred",
                  file=sys.stderr)
            return 2
        return show_commit(root, args.commit, args.path, barred,
                           under_docs(BOARD, docs), args.include_barred,
                           tuple(args.also_exclude))
    if args.path:
        print("coldsweep: --path only applies with --commit", file=sys.stderr)
        return 2

    try:
        kept, skipped, nested = walk_counted(root, barred,
                                             nested=not args.include_barred)
    except ConfigError as e:
        print(f"coldsweep: a nested repository's {e}; its records tree is "
              "unknown, so the bar cannot be placed there", file=sys.stderr)
        return 2

    # The default bar matching no file is the geometry SW2 found: a root that
    # is not where the records are, so the run bars nothing and looks normal.
    # Said on stderr, the exit code unchanged (a repo may simply have no
    # records yet).
    if not args.include_barred and not any(
            is_barred(rel, default) for rel in skipped):
        print(f"coldsweep: warning: the rule-2 bar ({', '.join(default)}) "
              "matches no file under --root, so it excludes nothing (is "
              "--root the repository's top, and are its records under "
              f"{docs}/?)", file=sys.stderr)

    _warn_empty_bars(args.also_exclude, skipped)

    if args.list_barred:
        if args.include_barred and not barred:
            print("coldsweep: --include-barred — nothing is excluded.")
            return 0
        print(f"coldsweep: {len(barred)} barred path(s), "
              f"{len(skipped)} file(s) excluded:")
        top_level = 0
        for entry in barred:
            n = sum(1 for rel in skipped if is_barred(rel, (entry,)) == entry)
            top_level += n
            print(f"  {entry}  ({n} file(s))")
        if nested:
            print(f"  the same rule-2 paths inside {nested} nested "
                  f"repositor(ies)  ({len(skipped) - top_level} file(s))")
        return 0

    if not args.pattern:
        print("coldsweep: a PATTERN is required (or --list-barred)",
              file=sys.stderr)
        return 2

    try:
        unread: list[Path] = []
        hits = search(root, args.pattern, kept, args.ignore_case, unread)
    except re.error as e:
        print(f"coldsweep: bad pattern: {e}", file=sys.stderr)
        return 2

    # Everything but the hits goes to stderr, so `| wc -l` and `| head` see hits
    # alone, and the banner comes before them, where it cannot be lost (SW5).
    if args.include_barred:
        print("⚠️  coldsweep: --include-barred — the rule-2 barred paths WERE "
              "searched.", file=sys.stderr)
        if barred:
            print(f"    Still excluded by --also-exclude: {', '.join(barred)}.",
                  file=sys.stderr)
        print("    Disclose this exposure in your verdict. Under rule 2 a wide "
              "sweep is not\n    forbidden; an undisclosed one is.",
              file=sys.stderr)

    for rel, n, line in hits:
        print(f"{rel}:{n}:{line}")

    # The provenance line, printed on every run so it can be pasted into a
    # verdict without the reviewer reconstructing what it actually excluded.
    if not args.include_barred:
        inside = (f", and the same inside {nested} nested repositor(ies)"
                  if nested else "")
        print(f"✓ coldsweep: {len(hits)} hit(s) over "
              f"{len(kept) - len(unread)} file(s); "
              f"{len(skipped)} file(s) excluded as rule-2 barred "
              f"({', '.join(barred)}{inside}).", file=sys.stderr)
    if unread:
        for rel in unread:
            print(f"coldsweep: could not read {rel}, so it was NOT searched",
                  file=sys.stderr)
        return 2
    return 0 if hits else 1


def selftest() -> int:
    """The regression corpus is the three real instances, reduced to shapes."""
    import contextlib
    import io
    import shutil
    import tempfile

    ok = True

    def check(name: str, cond: bool) -> None:
        nonlocal ok
        if not cond:
            print(f"FAIL: {name}")
            ok = False

    tmp = Path(tempfile.mkdtemp())
    try:
        (tmp / "docs" / "sessions").mkdir(parents=True)
        (tmp / "docs" / "reviews").mkdir(parents=True)
        (tmp / "docs" / "method").mkdir(parents=True)
        (tmp / "docs" / "ROADMAP-DONE.md").write_text("harvested TOKEN\n")
        (tmp / "docs" / "sessions" / "rec.md").write_text("session record TOKEN\n")
        (tmp / "docs" / "reviews" / "prior.md").write_text("prior verdict TOKEN\n")
        (tmp / "docs" / "method" / "DOC.md").write_text("doctrine TOKEN\nother\n")

        hits = search(tmp, "TOKEN", walk(tmp, BARRED)[0], False)
        check("barred files are not searched by default",
              [str(r) for r, _, _ in hits] == ["docs/method/DOC.md"])

        # THE DEFECT ITSELF: every spelling of the same path must bar the same
        # files. This is the assertion the three real instances would have failed.
        for spelling in ("./docs/sessions", "docs/sessions", "docs/sessions/",
                         "docs//sessions"):
            check(f"spelling {spelling!r} bars the same file",
                  is_barred(Path("docs/sessions/rec.md"), (spelling,)) is not None)

        check("a sibling directory is NOT barred by a prefix accident",
              is_barred(Path("docs/sessions-notes/x.md"), ("docs/sessions",))
              is None)
        check("a file whose name starts with a barred name is not barred",
              is_barred(Path("docs/ROADMAP-DONE.md.bak"), ("docs/ROADMAP-DONE.md",))
              is None)
        check("the barred file itself is barred",
              is_barred(Path("docs/ROADMAP-DONE.md"), BARRED)
              == "docs/ROADMAP-DONE.md")
        check("the retired one-file session index is no longer barred",
              is_barred(Path("docs/SESSIONS.md"), BARRED) is None)

        _, skipped = walk(tmp, BARRED)
        check("all three barred surfaces are covered", len(skipped) == 3)

        check("--include-barred reaches them",
              len(search(tmp, "TOKEN", walk(tmp, ())[0], False)) == 4)

        check("--also-exclude bars an extra path",
              is_barred(Path("docs/method/DOC.md"), BARRED + ("docs/method",))
              is not None)

        # The sub-runs' own output is held back: a passing selftest that prints
        # error lines reads as a failing one (SW7).
        def run(*argv: str) -> int:
            with contextlib.redirect_stdout(io.StringIO()), \
                    contextlib.redirect_stderr(io.StringIO()):
                return _main(["--root", str(tmp), *argv])

        check("exit 1 when nothing matched", run("NO-SUCH-TOKEN") == 1)
        check("exit 0 when something matched", run("TOKEN") == 0)
        check("exit 2 on a bad pattern", run("(") == 2)
        check("exit 2 with no pattern and no --list-barred", run() == 2)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    print("selftest OK" if ok else "selftest FAILED")
    return 0 if ok else 1


def main(argv: list[str] | None = None) -> int:
    try:
        return _main(argv)
    except OSError as e:
        print(f"coldsweep: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
