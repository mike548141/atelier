#!/usr/bin/env python3
"""checklist — the one list a reviewer works through, assembled for this change.

Three sources, each read from its own home and none copied here (200/060):

  shared   V1-V7, from `REVIEW.md` § *The standing checklist* in the atelier
           checkout this script sits in. Always printed, whole.
  local    the lines the repo under review adds in `.atelier-floor.json`
           `checklist` (200/080; the block's contract is in `floor.py`). A line
           whose globs match none of the changed paths is named as left out,
           with its globs, so a wrong glob shows instead of passing silently.
  brief    this change's own criteria: the brief's `##` sections whose heading
           says claims, assumptions, acceptance test or re-run, verbatim.

    python3 <atelier>/tools/checklist.py --brief docs/reviews/<brief>.md \\
        --commit SHA [--commit SHA ...]

`--commit` takes one landing commit, read against its first parent; repeat it
for a series. With none (a design, a decision) no local line is left out.

WHAT IT NEVER READS (REVIEW.md rule 2): a session log, a prior verdict, a commit
message or a `.deferred.md` sibling. A brief is read down to its divider or its
verdict, whichever comes first, and a commit only for the paths it changed. The
shared lines are printed without the past findings that ground them.

WHAT IT CANNOT SEE: a local line whose WORDS loosen a shared one. It refuses a
V-number as a name; the reviewer judges the wording, and the printed list says so.

Not a floor check: it gates nothing. Exit 0 when the whole list printed, 2 when
any source could not be read, and then nothing is printed as a list.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

import allowmarker
import coldsweep
import filewalk
import floor
from fence import Fence

REVIEW = Path(__file__).resolve().parent.parent / "docs" / "method" / "REVIEW.md"
SECTION = "## The standing checklist"
_SHARED = re.compile(r"- (\*\*V(\d+) — .+)")
# The grounding each shared line ends with: one italic run of past finding ids.
_GROUNDING = re.compile(r"\s(?<!\*)\*(?!\*)[^*]+\*$")
_CRITERIA = re.compile(r"## .*\b(claims|assumptions|acceptance test|re-run)\b", re.IGNORECASE)
_CLAIMS = re.compile(r"## .*\b(claims|assumptions)\b", re.IGNORECASE)
_VERDICT = re.compile(r"#{1,3} verdict\b", re.IGNORECASE)


class ChecklistError(RuntimeError):
    """A source is missing or does not read as expected. Never a shorter list."""


def shared_lines(text: str) -> list[str]:
    """V1..Vn out of REVIEW.md's section. Any bullet there that is not the next
    V-line is an error: a line that stopped parsing must not just go missing."""
    start = text.find("\n" + SECTION)
    if start < 0:
        raise ChecklistError(f"REVIEW.md has no `{SECTION}` section")
    bullets: list[str] = []
    in_bullet = False
    for line in text[start + 1:].splitlines()[1:]:
        if line.startswith("## "):
            break
        if re.match(r"[-*+] ", line):
            bullets.append(line.strip())
            in_bullet = True
        elif in_bullet and line.startswith("  "):
            bullets[-1] += " " + line.strip()
        else:
            in_bullet = False
    out = []
    for n, bullet in enumerate(bullets, 1):
        m = _SHARED.match(bullet)
        if not m or int(m.group(2)) != n:
            raise ChecklistError(f"REVIEW.md's checklist: expected V{n}, read {bullet[:60]!r}")
        out.append(_GROUNDING.sub("", m.group(1)))
    if not out:
        raise ChecklistError("REVIEW.md's checklist section holds no V-line")
    return out


def brief_sections(text: str) -> list[str]:
    """The brief's own criteria, verbatim, never past its divider or verdict."""
    fence, out, taking = Fence(), [], False
    for line in text.splitlines():
        if fence.is_text(line):
            if line.rstrip() == "---" or _VERDICT.match(line):
                break
            if line.startswith("## "):
                taking = bool(_CRITERIA.match(line))
                if taking:
                    out.append([])
        if taking:
            out[-1].append(line)
    if not any(_CLAIMS.match(s[0]) for s in out):
        raise ChecklistError(
            "the brief has no `##` section naming its claims or assumptions, so "
            "this change has no criteria of its own. Writing it: add `## "
            "Load-bearing assumptions to attack`. Reviewing it: run without "
            "--brief, and take them from the brief by hand")
    return ["\n".join(s).rstrip() for s in out]


def changed_paths(root: Path, revs: list[str]) -> set[str]:
    """Every path the commits touched, a rename's old name included."""
    def git(*args: str) -> str:
        r = subprocess.run(["git", "-C", str(root), *args], capture_output=True,
                           env=filewalk.other_repo_env(), check=False)
        if r.returncode:
            raise ChecklistError(f"git could not read a commit named by --commit: "
                                 f"{r.stderr.decode('utf-8', 'replace').strip() or args[-1]}")
        return r.stdout.decode("utf-8", "surrogateescape")
    out: set[str] = set()
    for rev in revs:
        # One commit, resolved first: `log -1` on a range would read only its tip.
        sha = git("rev-parse", "--verify", "--end-of-options", rev + "^{commit}").strip()
        names = git("log", "-1", "--first-parent", "-m", "--root", "--no-renames",
                    "--name-only", "--format=", "-z", sha)
        out |= {n.strip("\n") for n in names.split("\0") if n.strip("\n")}
    return out


def _matches(path: str, globs: tuple[str, ...]) -> bool:
    # The shared matcher is fnmatch, where `src/**/*.go` misses `src/a.go`. Here
    # a miss drops a check, so `**/` also matches no directory at all.
    both = [*globs, *(g.replace("**/", "") for g in globs if "**/" in g)]
    return allowmarker.ignored(path, [g for g in both if g], case_sensitive=True)


def applies(line: floor.ReviewLine, changed: set[str]) -> bool:
    """No changed paths known: every line applies."""
    return not changed or any(
        (not line.paths or _matches(p, line.paths)) and not _matches(p, line.exempt)
        for p in changed)


def _where(line: floor.ReviewLine) -> str:
    return (f"paths: {', '.join(line.paths) or 'every change'}"
            + (f"; exempt: {', '.join(line.exempt)}" if line.exempt else ""))


def render(shared: list[str], local: tuple, changed: set[str], brief: list[str] | None) -> str:
    run = [ln for ln in local if applies(ln, changed)]
    left = [ln for ln in local if ln not in run]
    out = [f"# Review checklist: {len(shared)} shared · {len(run)} of {len(local)} local · "
           + ("no brief given" if brief is None else f"{len(brief)} section(s) from the brief"),
           "", "Run every line. One with nothing to bite on is discharged in one line, with",
           "grounds. This list is a floor: name your own assumptions first (REVIEW.md rule 1).",
           "", "## Shared: REVIEW.md, the standing checklist", "", *(f"- {s}" for s in shared),
           "", "## This repo's own: `.atelier-floor.json`, `checklist`", ""]
    if not local:
        out.append("None declared.")
    else:
        out += ["These add to the shared lines or tighten them. One whose words loosen a shared",
                "line does not bind: run the shared line as written, and report the local one.", ""]
        out += [f"- **{ln.name}** — {ln.rule} (why: {ln.why}; {_where(ln)})" for ln in run]
        out += [f"- left out, no changed path matches: {ln.name} ({_where(ln)})" for ln in left]
        out += ["", f"Matched against {len(changed)} changed path(s)." if changed
                else "No commit given, or it changed no file: every local line is listed."]
    if brief is not None:
        out += ["", "## This change's own: the brief", ""]
        out.append("\n\n".join(re.sub(r"^## ", "### ", s, count=1) for s in brief))
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        prog="checklist", description="one review checklist: shared, local and this change's own")
    ap.add_argument("--root", default=".", help="the repo under review (its top)")
    ap.add_argument("--brief", help="the review brief, relative to --root")
    ap.add_argument("--commit", action="append", default=[], metavar="SHA",
                    help="a landing commit, whose changed paths pick the local lines; repeatable")
    args = ap.parse_args(argv)
    root = Path(args.root).resolve()
    try:
        if not root.is_dir():
            raise ChecklistError(f"--root is not a directory: {root}")
        top = coldsweep.repo_top(root)
        if top is not None and top != root:
            raise ChecklistError(f"--root must be the repository's top ({top}): a root below "
                                 "it finds no declaration and would report none")
        brief = None
        if args.brief is not None:
            if args.brief.endswith(".deferred.md"):
                raise ChecklistError("--brief names a deferred sibling, which stays shut until "
                                     "your own findings are written (REVIEW.md rule 1)")
            brief = brief_sections((root / args.brief).read_text(encoding="utf-8"))
        text = render(shared_lines(REVIEW.read_text(encoding="utf-8")),
                      floor.Config.load(root).checklist, changed_paths(root, args.commit), brief)
    except (ChecklistError, floor.ConfigError, OSError, UnicodeDecodeError) as e:
        print(f"checklist: {e}\nchecklist: no list printed. Until this is fixed, run V1 on from "
              "REVIEW.md by hand and report this as a finding.", file=sys.stderr)
        return 2
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
