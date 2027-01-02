#!/usr/bin/env python3
"""reviewbar — one recorded answer to "is a review owed?", made before a brief.

`REVIEW.md` § *Whether work earns a review at all* holds the bar. This holds the
ANSWER: one note on the board item, written once, which every later step reads.

Why it exists (460/110). The bar was judged again by each session that met an
item: the author, the plan, the brief-writer and the drain. None wrote its
answer down unless it was "no", so one item got different answers on different
days, and a brief was paid for before anyone asked. The principal, 2027-01-02:
"everytime I run briefs and reviews I get mixed answers on if it meets the bar
for a review".

    python3 tools/reviewbar.py record ITEM.md --result owed --by SESSION \\
        --subject "what the review covers" --commitment "..." \\
        --failure "..." --missed "why the tests, the floor and use miss it"
    python3 tools/reviewbar.py check ITEM.md [ITEM.md ...]

THE FOUR RESULTS
  owed         all three answers, each of four words or more
  borderline   the same, and --unclear names the answer that could not be
               settled; it counts as owed (the principal, 2026-11-30)
  ordered      --words holds the principal's own words; the bar is not applied
  not-owed     --caught names what catches the failure, or which line of the
               never-a-pass-of-its-own list the change is on

ONCE. `record` refuses an item that already holds a live answer. Two things
reopen it, and `--reopen` names which, with the detail: `changed: <commits>`
(the subject moved since the answer) or `principal: <his words>`. A second
reading of the same facts is not one of them.

WHAT `check` SAYS. `owed`, `not-owed` or `undecided`. The LAST answer on the item
counts, and a pass that ran after it uses it up: a line below it with RAN in
capitals (the boards' own mark) makes the item undecided again, so a re-check
of the fixes needs an answer of its own. An item with a `Not owed, for the
principal` line and no later answer reads not-owed. Doubt reads undecided, never owed.

WHAT IT CANNOT SEE: whether an answer is a good one, and whether RAN is about
another review. Both fail towards a question, not towards a review.

Exit: `check` 0 every item owed, 1 any item not, 2 unreadable. `record` 0
written, 1 refused, 2 usage.
"""

from __future__ import annotations

import argparse
import datetime
import re
import subprocess
import sys
import textwrap
from pathlib import Path

from fence import Fence

RESULTS = ("owed", "borderline", "ordered", "not-owed")
_HEAD = re.compile(r"^\s*[-*]\s+\*\*Review bar:\*\*\s+(owed|borderline|ordered|not-owed)\b(.*)$")
_LEGACY = re.compile(r"Not owed, for the principal")
_RAN = re.compile(r"\bRAN\b")
_REOPEN = re.compile(r"^(changed|principal):\s*(\S.*)$", re.S)
MIN_WORDS = 4


def read(text: str) -> dict:
    """The item's live answer: {state, result, line, head}. state is owed,
    not-owed or undecided."""
    found: dict | None = None
    fence = Fence()
    for n, line in enumerate(text.splitlines(), 1):
        if not fence.is_text(line):
            continue
        m = _HEAD.match(line)
        if m:
            result = m.group(1)
            found = {"state": "not-owed" if result == "not-owed" else "owed",
                     "result": result, "line": n, "head": line.strip()}
        elif _LEGACY.search(line):
            found = {"state": "not-owed", "result": "not-owed", "line": n, "head": line.strip()}
        elif found and found["state"] == "owed" and _RAN.search(line):
            found = {"state": "undecided", "result": "", "line": n,
                     "head": "a pass ran after the last answer"}
    return found or {"state": "undecided", "result": "", "line": 0, "head": "no answer recorded"}


def problems(a: argparse.Namespace) -> list[str]:
    """What is missing for this result; empty when the answer may be written."""
    need = {"owed": ("commitment", "failure", "missed"),
            "borderline": ("commitment", "failure", "missed", "unclear"),
            "ordered": ("words",), "not-owed": ("caught",)}[a.result]
    out = [f"--{k} needs at least {MIN_WORDS} words for a result of {a.result}"
           for k in need if k != "words" and len((getattr(a, k) or "").split()) < MIN_WORDS]
    if "words" in need and not (a.words or "").strip():
        out.append("--words needs the principal's own words for a result of ordered")
    if a.reopen and not _REOPEN.match(a.reopen):
        out.append("--reopen is `changed: <commits>` or `principal: <his words>`")
    return out


def note(a: argparse.Namespace, day: str, indent: str) -> str:
    def wrap(s: str, first: str, rest: str) -> str:
        return textwrap.fill(" ".join(s.split()), 92, initial_indent=first, subsequent_indent=rest,
                             break_long_words=False, break_on_hyphens=False)
    head = f"**Review bar:** {a.result} · {day} · by {a.by}" + (f" · at {a.at}" if a.at else "")
    out = [indent + "- " + head]
    rows = [("Covers", a.subject), ("Commitment", a.commitment), ("Worst failure", a.failure),
            ("Why the floor misses it", a.missed), ("Unclear, so it runs", a.unclear),
            ("Ordered by the principal", f'*"{a.words}"*' if a.words else ""),
            ("Caught by", a.caught), ("Reopened", a.reopen)]
    out += [wrap(f"{k}: {v}", indent + "  - ", indent + "    ") for k, v in rows if v]
    return "\n".join(out)


def note_indent(text: str) -> str:
    """The indent of the item's own notes: its first indented bullet's."""
    m = re.search(r"(?m)^( +)[-*] ", text)
    return m.group(1) if m else "  "


def head_sha(path: Path) -> str:
    r = subprocess.run(["git", "-C", str(path.parent), "rev-parse", "--short", "HEAD"],
                       capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""


def record(path: Path, a: argparse.Namespace, day: str) -> tuple[bool, str]:
    text = path.read_text(encoding="utf-8")
    bad = problems(a)
    live = read(text)
    if live["state"] != "undecided" and not a.reopen:
        bad.append(f"line {live['line']} already answers it ({live['result']}); a second reading of the "
                   "same facts is not allowed. --reopen `changed: <commits>` or `principal: <his words>`")
    if bad:
        return False, "; ".join(bad)
    a.at = a.at or head_sha(path)
    path.write_text(text.rstrip("\n") + "\n" + note(a, day, note_indent(text)) + "\n", encoding="utf-8")
    return True, f"{path.name}: {a.result}"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="reviewbar", description=(__doc__ or "").split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    ck = sub.add_parser("check", help="print each item's live answer; exit 0 only if all are owed")
    ck.add_argument("items", nargs="+", type=Path)
    rc = sub.add_parser("record", help="write one answer on one board item")
    rc.add_argument("item", type=Path)
    rc.add_argument("--result", required=True, choices=RESULTS)
    rc.add_argument("--by", required=True, help="the session answering")
    rc.add_argument("--subject", required=True, help="what the review covers")
    for k in ("commitment", "failure", "missed", "unclear", "words", "caught", "reopen", "at"):
        rc.add_argument(f"--{k}", default="")
    a = ap.parse_args(argv)
    try:
        if a.cmd == "record":
            ok, said = record(a.item, a, datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d"))
            print(("recorded: " if ok else "REFUSED: ") + said, file=sys.stdout if ok else sys.stderr)
            return 0 if ok else 1
        worst = 0
        for p in a.items:
            r = read(p.read_text(encoding="utf-8"))
            print(f"{r['state']:<9} {p.name}" + (f":{r['line']}" if r["line"] else "") + f"  {r['head']}")
            worst = max(worst, 0 if r["state"] == "owed" else 1)
        return worst
    except (OSError, UnicodeDecodeError) as e:
        print(f"reviewbar: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
