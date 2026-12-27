#!/usr/bin/env python3
"""pdlistscan — in a public repo, personal data stands only where the closed list names it.

WHY (board `160/630`, the third slice of `320/810`; the principal, 2026-11-09:
"all six, warnings at first and then move to blocking action"). A cold pass found
atelier claiming every personal-data exception was "declared where it appears"
while the account name stood on 27 lines with no declaration and the leak guard
passed it unmarked. The fix was one closed list, `docs/PERSONAL-DATA.md`, which
`tools/test_personal_data.py` keeps true for atelier alone, and the rule that in
a public repo only the principal grants an exception, in his own words. A test
in atelier's suite reaches no child. This is that test's two central checks
(a listed string, and a personal-data marker, each only in a named place), in the
floor, for any repo that declares itself public (`visibility` in
`.atelier-floor.json`, `260/050`). What the test checks and this does not is
under WHAT IT DOES NOT SEE.

WHICH COPY. The whole tree on both planes, because a marker or a listed string is
a property of what is tracked. With `--staged` (the hook) each file, the list
included, is read as the commit will hold it: a string staged and then taken out
of the working copy is still found, and one that is only in the working copy is
not (`160/1340` PN13). `visibility` itself is read from disk, as the floor reads it.

WHAT IT READS. A repo not declaring `"visibility": "public"` is out of scope and
says so: in a private repo the principal's order for the work is the grant
(his answer, 2026-11-09), which no scanner can read. In scope:

  no-list           `docs/PERSONAL-DATA.md` is missing.
  unlisted-marker   a personal-data allow-marker (`leakscan:allow:<scope>:` where
                    a scope is a personal-data rule) stands in a tracked file no
                    entry's `May stand in` names. A marker is not a grant.
  unlisted-holder   a string an entry pins under `Data` stands in a tracked file
                    no entry's `May stand in` for it names.

The marker is read by leakscan's own reader (`leakscan.parse_allow`), so the two
agree on what a marker is: a mention inside a code span, or a marker with no
reason, is none.

The unscoped form (`leakscan:allow: <reason>`) exempts every structural rule, the
personal-data ones included. Where it stands on a line a blocking personal-data
rule matches, in a file no entry names, it is COUNTED AND NAMED on every run and is
not a finding: whether it should be one is the principal's call (`160/1340` PN6).

A MARKER in `tools/` or `instruments/` is not counted in atelier itself
(`pins.looks_like_atelier`), where those paths hold the scanners' own invented
fixtures: the exemption `tools/test_personal_data.py` makes. A listed STRING there
is a finding like anywhere else, and a child's `tools/` is read like any other path.

INVENTED TEST DATA (board `320/1020`). The leak scanner cannot tell a made-up
shop address from a real one, so a test that needs a realistic one carries an
allow-marker, and no person stands behind it to grant anything. Such a marker is
not a finding when BOTH hold: its reason begins with the word `invented`
(`leakscan:allow:nz-address: invented, a made-up venue`), and the file is a test
or a fixture (a `test`, `tests`, `testdata` or `fixtures` folder, or a `test_*`,
`*_test.*`, `*.test.*` or `*.spec.*` file). Anywhere else the word changes
nothing. The count is printed on every run, because the word is a claim this
cannot check: a real person's data called invented still passes here.

THE DATE. Before `PERSONAL_DATA_WARN_UNTIL` a finding is reported and exits 0.
On and after it the finding exits 1 unless `--warn` was given. The constant is
compared with the UTC clock; no flag, environment variable or config key moves
it, in leakscan's `TYPE_LEVEL_UNTIL` shape, and the date is the run's choice,
not his (`320/810`: four weeks after `attribscan`'s). No child declares itself
public yet with a list, so today this reads only atelier.

WHAT IT DOES NOT SEE. Personal data the list never pinned: the given name and
commit headers (`PD4`, `PD5` in atelier's list) carry no string to find, and a
name nobody listed is the leak scanner's job, not this one's. A list that lies
about why a place holds its data: this checks where, never whether the reason is
good. Which entry licenses a marker: a file ANY entry names may carry any
personal-data marker, as in atelier's test. A binary file (a UTF-16 text file
reads as one), which is counted in the output and not read. And three things
atelier's test checks for atelier alone: that the set of entries has not grown, that
a named place still holds its string, and that a named place exists.

Exit codes: 0 nothing blocking (clean, out of scope, a warning before the date,
or `--warn`) · 1 a finding on or after the date · 2 the scan is broken (an
unparseable config or list, a `visibility` the floor does not know, or no git
repository to list files from).

Stdlib-only, like every sibling.
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import allowmarker  # noqa: E402
import leakscan  # noqa: E402
import pins  # noqa: E402
import report  # noqa: E402

NAME = "pdlistscan"
LIST_PATH = "docs/PERSONAL-DATA.md"

# 320/810 slice 3 (see THE DATE above). A run's choice of date, not the
# principal's: four weeks after `attribscan`'s `ATTRIBUTION_WARN_UNTIL`.
PERSONAL_DATA_WARN_UNTIL = datetime.date(2027, 3, 8)

# The personal-data rules whose allow-marker is an excuse for personal data, as
# opposed to a credential or a network shape; the same set as
# `tools/test_personal_data.py`, which pins it against leakscan's real rules.
PERSONAL_SCOPES = frozenset({
    "local-term", "email", "pii-key-context", "nz-phone", "nz-address",
    "nz-bank-account", "nz-ird", "payment-card", "iban", "coordinates",
    "diagnosis-key",
})
MECHANISM_PREFIXES = ("tools/", "instruments/")
# 320/1020: a marker whose reason begins "invented", in a test or fixture file.
INVENTED_RX = re.compile(r"[\"'“‘]?invented\b", re.IGNORECASE)
FIXTURE_DIRS = frozenset({"test", "tests", "__tests__", "testdata", "fixtures", "__fixtures__"})
FIXTURE_FILE_RX = re.compile(r"(?:test_.*|.*_test\.[^.]+|.*\.(?:test|spec)\.[^.]+|conftest\.py)\Z")
# A tracked file over this is not read: a blocking guard that reads whatever a
# repo tracks, whole, has no bound on time or memory. It is NAMED, never skipped
# in silence (350/020 item 3): the result says how many files it left unread and
# which, and "every listed place and marker checked" is said only when none was.
MAX_FILE_BYTES = 4 * 1024 * 1024
MAX_LISTED = 40


class ConfigError(RuntimeError):
    """A declaration or list this scan depends on is unusable; fail closed."""


def _utc_today() -> datetime.date:
    return datetime.datetime.now(datetime.timezone.utc).date()


def warn_only_today(today: datetime.date | None = None) -> bool:
    """True strictly before `PERSONAL_DATA_WARN_UNTIL` (UTC). Tests patch
    `_utc_today`; nothing a caller can pass at the command line reaches it."""
    return (today or _utc_today()) < PERSONAL_DATA_WARN_UNTIL


@dataclass
class Finding:
    kind: str   # "no-list" | "unlisted-marker" | "unlisted-holder"
    path: str
    line: int
    detail: str


# ------------------------------------------------------------- the list --

def glob_rx(pattern: str) -> re.Pattern:
    """`*` stays inside a path segment, `**` crosses them."""
    out, i = "", 0
    while i < len(pattern):
        if pattern.startswith("**", i):
            out, i = out + ".*", i + 2
        elif pattern[i] == "*":
            out, i = out + "[^/]*", i + 1
        else:
            out, i = out + re.escape(pattern[i]), i + 1
    return re.compile(out + r"\Z")


def ticks(text: str) -> list[str]:
    text = re.sub(r"<!--.*?-->", "", text)
    return re.findall(r"`([^`]+)`", text)


def parse_list(text: str) -> list[dict]:
    """Entries from `## PDn — title` sections and their `- **Field:**` bullets,
    the shape `docs/PERSONAL-DATA.md` keeps."""
    entries: list[dict] = []
    cur: dict | None = None
    field: str | None = None
    for line in text.splitlines():
        m = re.match(r"## (PD\d+) ", line)
        if m:
            cur = {"id": m.group(1), "fields": {}}
            entries.append(cur)
            field = None
            continue
        if cur is None:
            continue
        m = re.match(r"- \*\*([^*:]+):\*\*(.*)", line)
        if m:
            field = m.group(1)
            cur["fields"][field] = m.group(2)
        elif field and line.startswith("  "):
            cur["fields"][field] += " " + line.strip()
        else:
            field = None
    return entries


def pinned(entry: dict) -> list[str]:
    data = entry["fields"].get("Data", "")
    return [] if "not pinned" in data else ticks(data)


def declared_public(root: Path) -> bool:
    cfg = root / ".atelier-floor.json"
    if not cfg.is_file():
        return False
    try:
        raw = json.loads(cfg.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        raise ConfigError(f"cannot read {cfg}: {e}") from e
    visibility = raw.get("visibility")
    if visibility is not None and visibility != "public":
        # The floor refuses a value it does not know; run by hand, so does this,
        # because `"Public"` read as "not public" is a silent pass.
        from floor import VISIBILITIES
        if visibility not in VISIBILITIES:
            raise ConfigError(f"{cfg}: visibility must be one of "
                              f"{', '.join(VISIBILITIES)}, got {visibility!r}")
    return visibility == "public"


def tracked(root: Path) -> list[str]:
    out = subprocess.run(["git", "-C", str(root), "ls-files", "-z"],
                         capture_output=True)
    if out.returncode != 0:
        raise ConfigError(f"git ls-files failed under {root}: "
                          f"{out.stderr.decode('utf-8', 'replace').strip()}")
    return report.nul_paths(out.stdout)


def read(root: Path, rel: str) -> tuple[str | None, str]:
    """(a tracked file's text, ""), or (None, why it was not read): `oversize`,
    `binary` or `unopened`. A symbolic link's text is its target path, which is
    what git holds for it; the file it points at is read under its own name when
    that is tracked, and is not this repo's when it is not."""
    p = root / rel
    try:
        if p.is_symlink():
            return os.readlink(p), ""
        if p.stat().st_size > MAX_FILE_BYTES:
            return None, "oversize"
        data = p.read_bytes()
    except OSError:
        return None, "unopened"
    if b"\0" in data:
        return None, "binary"
    return data.decode("utf-8", "replace"), ""


def read_index(root: Path, rel: str) -> tuple[str | None, str]:
    """As `read`, for the copy the commit will hold. The environment is inherited
    on purpose: `git commit -- <path>` runs its hooks on an index of its own,
    named by `GIT_INDEX_FILE`."""
    def git(*args: str) -> subprocess.CompletedProcess:
        return subprocess.run(["git", "-C", str(root), "cat-file", *args,
                               f":0:./{rel}"], capture_output=True)
    size = git("-s")
    if size.returncode != 0:
        return None, "unopened"
    if int(size.stdout) > MAX_FILE_BYTES:
        return None, "oversize"
    blob = git("blob")
    if blob.returncode != 0:
        return None, "unopened"
    if b"\0" in blob.stdout:
        return None, "binary"
    return blob.stdout.decode("utf-8", "replace"), ""


def unlike_index(root: Path) -> frozenset[str]:
    """The tracked files whose working copy is not what is staged, or may not be."""
    out = subprocess.run(["git", "-C", str(root), "diff-files", "--name-only",
                          "--relative", "-z"], capture_output=True)
    if out.returncode != 0:
        raise ConfigError(f"git diff-files failed under {root}: "
                          f"{out.stderr.decode('utf-8', 'replace').strip()}")
    return frozenset(report.nul_paths(out.stdout))


def personal_marker(line: str) -> str | None:
    """The scopes of the line's allow-marker when it excuses personal data, `""`
    for the unscoped form on a line where a blocking personal-data rule finds
    something, None otherwise. The marker is read as leakscan reads it."""
    if leakscan.ALLOW_MARKER not in line:
        return None
    scopes = leakscan.parse_allow(line)
    if scopes is None:
        return None
    if scopes:
        return ",".join(sorted(scopes)) if scopes & PERSONAL_SCOPES else None
    hits = {f.rule for f in leakscan.scan_lines("", [(1, line)], [], honour_markers=False)
            if f.response == leakscan.RESPONSE_BLOCK} & PERSONAL_SCOPES
    return "" if hits else None


def is_fixture(rel: str) -> bool:
    """True for a path that holds tests or their data, by its name alone."""
    *dirs, name = rel.split("/")
    return any(d in FIXTURE_DIRS for d in dirs) or bool(FIXTURE_FILE_RX.match(name))


# ------------------------------------------------------------- the scan --

def new_coverage() -> dict:
    """What `scan` fills in beside its findings, every count at zero."""
    return {"files": 0, "lines": 0, "invented": 0, "not_read": [],
            "unscoped": [], "binary": 0, "unopened": 0}


def scan(root: Path, cov: dict | None = None, staged: bool = False) -> list[Finding]:
    """The findings for a repo already known to be in scope. With `staged`, every
    file, the list included, is judged as the commit will hold it (160/1340
    PN13): from the index where the working copy differs, from disk where the
    two are the same."""
    from_index = unlike_index(root) if staged else frozenset()

    def text_of(rel: str) -> tuple[str | None, str]:
        return (read_index if rel in from_index else read)(root, rel)

    list_file = root / LIST_PATH
    if not (LIST_PATH in tracked(root) if staged else list_file.is_file()):
        return [Finding("no-list", LIST_PATH, 0,
                        f"this repo declares itself public and has no {LIST_PATH}: "
                        "only the principal grants a personal-data exception, and "
                        "the list is where each grant is written down")]
    if LIST_PATH in from_index:
        text, unread = read_index(root, LIST_PATH)
        if text is None:
            raise ConfigError(f"cannot read the staged {LIST_PATH}: {unread}")
        entries = parse_list(text)
    else:
        try:
            entries = parse_list(list_file.read_text(encoding="utf-8",
                                                     errors="replace"))
        except OSError as e:
            raise ConfigError(f"cannot read {LIST_PATH}: {e}") from e
    named = [glob_rx(g) for e in entries
             for g in ticks(e["fields"].get("May stand in", ""))]
    per_entry = [(e, [glob_rx(g) for g in ticks(e["fields"].get("May stand in", ""))],
                  pinned(e)) for e in entries]
    mechanism_exempt = pins.looks_like_atelier(root)
    findings: list[Finding] = []
    for rel in tracked(root):
        if rel == LIST_PATH:
            continue
        text, unread = text_of(rel)
        if not text:
            if unread == "oversize" and cov is not None:
                cov["not_read"].append(rel)
            elif unread and cov is not None:
                cov[unread] += 1
            continue
        markers_count = not (mechanism_exempt and rel.startswith(MECHANISM_PREFIXES)
                             or any(rx.match(rel) for rx in named))
        if cov is not None:  # 115/130: files opened and lines evaluated
            cov["files"] += 1
            cov["lines"] += len(text.splitlines())
        for i, line in enumerate(text.splitlines(), 1):
            scope = personal_marker(line) if markers_count else None
            if scope is not None:
                reason = allowmarker.reason_of(leakscan.ALLOW_RX, line) or ""
                if INVENTED_RX.match(reason) and is_fixture(rel):
                    if cov is not None:
                        cov["invented"] += 1
                elif not scope:
                    if cov is not None:
                        cov["unscoped"].append(f"{rel}:{i}")
                else:
                    findings.append(Finding(
                        "unlisted-marker", rel, i,
                        "a personal-data allow-marker stands in a file no entry "
                        f"names ({scope}); a marker is not a grant"))
            for entry, rxs, strings in per_entry:
                if not strings or any(rx.match(rel) for rx in rxs):
                    continue
                if any(s in line for s in strings):
                    findings.append(Finding(
                        "unlisted-holder", rel, i,
                        f"{entry['id']}'s listed data stands in a file its entry "
                        "does not name"))
    return findings


def _named(paths: list[str]) -> str:
    """The first `MAX_LISTED` places, and how many more there are."""
    more = f", and {len(paths) - MAX_LISTED} more" if len(paths) > MAX_LISTED else ""
    return ", ".join(report.safe_text(p) for p in paths[:MAX_LISTED]) + more


def not_read_line(not_read: list[str]) -> str:
    """The one line that says which tracked files were left unread, and why."""
    return (f"  {len(not_read)} tracked file(s) over {MAX_FILE_BYTES // (1024 * 1024)} "
            f"MiB were NOT read, so a marker or listed string in them is unchecked: "
            f"{_named(not_read)}.")


def render(findings: list[Finding], *, blocking: bool, scope_note: str,
           not_read: list[str] | None = None) -> str:
    until = PERSONAL_DATA_WARN_UNTIL.isoformat()
    lines: list[str] = []
    if scope_note:
        lines.append(report.clean_head(NAME, scope_note))
    elif not findings and not_read:
        lines.append(report.clean_head(
            NAME, "no finding in the files read, and no more than that: "
                  f"{len(not_read)} file(s) were too large to read (below)."))
    elif not findings:
        lines.append(report.clean_head(NAME, "every listed place and marker checked."))
    elif blocking:
        lines.append(report.findings_head(
            NAME, len(findings), "closed-list finding(s)",
            " — blocked (only the principal grants an exception)."))
    else:
        lines.append(f"⚠ {NAME}: {len(findings)} closed-list finding(s) "
                     f"(warning; blocking from {until}).")
    for f in findings[:MAX_LISTED]:
        where = report.safe_text(f.path) + (f":{f.line}" if f.line else "")
        lines.append(report.with_id(
            f"  {where}  [{f.kind}] {report.safe_text(f.detail)}", NAME, f.kind))
    if len(findings) > MAX_LISTED:
        lines.append(report.over_cap_line(len(findings) - MAX_LISTED, MAX_LISTED))
    if findings:
        lines.append(f"  Remove the data, or ask the principal for a grant and "
                     f"write it to {LIST_PATH}.")
        if any(f.kind == "unlisted-marker" and is_fixture(f.path) for f in findings):
            lines.append("  Made-up test data needs no grant: begin the marker's "
                         "reason with the word `invented`.")
    return "\n".join(lines)


def _main(argv: list[str] | None) -> int:
    ap = argparse.ArgumentParser(
        prog=NAME, description="In a public repo, personal data stands only "
                               "where the closed list names it.")
    ap.add_argument("--root", default=".", help="repo root")
    ap.add_argument("--warn", action="store_true",
                    help="report findings but exit 0 for them")
    ap.add_argument("--staged", action="store_true",
                    help="judge every tracked file as the commit will hold it "
                         "(the hook), not as it stands on disk")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--selftest", action="store_true",
                    help="prove the tool against its own fixtures, then exit")
    args = ap.parse_args(argv)
    if args.selftest:
        return report.quiet_selftest(NAME, _selftest)

    root = Path(args.root).resolve()
    rc = report.refuse_missing_root(NAME, root, args.root)
    if rc is not None:
        return rc

    cov = new_coverage()
    if declared_public(root):
        findings = scan(root, cov, args.staged)
        scope_note = ""
    else:
        findings = []
        scope_note = ("not in scope - this repo does not declare "
                      '"visibility": "public" in .atelier-floor.json.')

    blocks = bool(findings) and not args.warn and not warn_only_today()
    reported_not_blocking = 0 if blocks else len(findings)

    if args.json:
        print(json.dumps({
            "clean": not blocks,
            "in_scope": not scope_note,
            "warn": args.warn,
            "blocking": blocks,
            "until": PERSONAL_DATA_WARN_UNTIL.isoformat(),
            "findings": report.finding_dicts(NAME, findings, lambda f: f.kind),
            "invented_markers": cov["invented"],
            "unscoped_markers": cov["unscoped"],
            "not_read": {"over_bytes": MAX_FILE_BYTES, "files": cov["not_read"]},
            "skipped": {"binary": cov["binary"], "unopened": cov["unopened"]},
            "coverage": report.coverage_dict(cov["files"], cov["lines"],
                                             in_scope=not scope_note),
        }, indent=2))
    else:
        print(render(findings, blocking=blocks, scope_note=scope_note,
                     not_read=cov["not_read"]))
        if cov["not_read"]:
            print(not_read_line(cov["not_read"]))
        if not scope_note:
            print(f"  skipped: {cov['binary']} binary file(s) · {cov['unopened']} "
                  "that could not be opened; a listed string in one is not seen.")
            shown = f": {_named(cov['unscoped'])}" if cov["unscoped"] else ""
            print(f"  {len(cov['unscoped'])} unscoped marker(s) excuse a personal-data "
                  f"shape in a file no entry names: not a finding{shown}.")
        if cov["invented"]:
            print(f"  {cov['invented']} marker(s) in test or fixture files say their "
                  "data is invented: not counted, and not checked.")
        print(report.advisory_count_line(NAME, reported_not_blocking))
        # 115/130: a repo that does not declare itself public is out of scope,
        # said plainly and without the scanned-nothing alarm.
        print(report.coverage_line(
            cov["files"], cov["lines"], noun="tracked file(s) opened",
            not_in_scope=("this repo does not declare public visibility."
                          if scope_note else None)))
        if args.warn and findings:
            print(report.WARN_NOTICE)
    return report.exit_code(blocks)


def main(argv: list[str] | None = None) -> int:
    return report.guarded_main(NAME, _main, argv, (ConfigError,))


def _selftest() -> int:
    fails: list[str] = []

    def check(name: str, got, want) -> None:
        if got != want:
            fails.append(f"{name}: got {got!r}, want {want!r}")

    entries = parse_list("## PD1 - x\n- **Data:** `abc`\n"
                         "- **May stand in:** `docs/*.md`, `README.md`\n")
    check("parsed one entry", len(entries), 1)
    check("pinned", pinned(entries[0]), ["abc"])
    check("glob stays in segment", bool(glob_rx("docs/*.md").match("docs/a/b.md")), False)
    check("glob matches", bool(glob_rx("docs/*.md").match("docs/a.md")), True)
    check("double star crosses", bool(glob_rx("docs/**").match("docs/a/b.md")), True)
    for f in fails:
        print(f"{NAME} selftest FAIL: {f}", file=sys.stderr)
    print(f"{NAME} selftest: {'FAILED' if fails else 'ok'} ({len(fails)} failure(s))")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
