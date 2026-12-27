#!/usr/bin/env python3
"""namescan — in a public repo, no private name in a branch name or a commit
title, and a warning for one, or a credential, in the message body.

WHY (board `160/360` finding NP2, the fifth slice of `320/810`; the principal,
2026-11-09: "all six, warnings at first and then move to blocking action").
A branch name and a commit title publish in full the moment they are pushed,
and no check read either: the failure had happened in head refs, more than
once, and the doctrine could only say so in prose.

WHAT COUNTS AS A PRIVATE NAME: exactly what leakscan already treats as one, read
through leakscan's own term sources and engine (`$ATELIER_LEAKSCAN_TERMS`, then
`~/.claude/leakscan-terms.txt`), plus its structural shapes, because a hostname
or address in a title leaks the same way. No new list exists or is made. A
finding names the rule and a redacted excerpt, never the term. A ref glues
words with `_`, digits and case changes, which leakscan's word boundary does not
split, so the listed terms are also read over the title and branch with those
seams opened into spaces (`seam_forms`, board `160/1410` NS1).

WHAT IT DOES NOT READ (board `160/1410` NS2). A pull-request title; a ref named
at push, renamed after its commits, or made after a commit on a detached HEAD;
a commit replayed by rebase or cherry-pick, which runs no `commit-msg` hook;
and any commit in a clone without that hook. A clean line covers this commit's
title and the branch checked out, no more.

WHERE THE NAMES ARE READ (board `160/1410` NS3). The term list is on the author's
machine and in no repo, so only the message plane matches names. The CI plane has
no list by design: it reads structural shapes only (a hostname, an address), and a
private name in a pushed title passes it.

SCOPE. A repo that declares `"visibility": "public"` in `.atelier-floor.json`
(`260/050`). A private repo may name itself and its clients in its own titles,
and they are out of scope here, as in `pdlistscan`.

THE PLANES. `--message-file` is the `msg` plane: this commit's title and the
current branch. `--range` is the `ci` plane, over a pushed range: titles
already pushed cannot be fixed without rewriting history, so it only reports,
and the floor's CI template carries `--warn` to say so on the board. A branch
exists only on the `msg` plane and as the pushed ref name in CI.

THE BODY (`320/550` part (b)). It publishes with the title, and it is where a
why-dense message puts the narrative, so it is where a name is likeliest to land.
The message plane reads it whole, through leakscan's rules and secretscan's,
less the authorship trailers, and REPORTS ONLY, with no date: the order above was
for titles and branches, and whether a body should block is not decided. The
commit is still local when the line prints, so `git commit --amend` is the fix.
The CI plane does not read bodies: `leakscan --messages` is the sweep for what is
already pushed.

THE DATE. Before `NAME_WARN_UNTIL` a finding on the message plane is reported
and exits 0; on and after it, it exits 1, unless `--warn`. The constant is
compared with the UTC clock and no flag, environment variable or config key
moves it. The date is the run's choice, not his (`320/810`).

EXEMPTION. A line `namescan:allow: <reason>` in the message body, the reason on
the marker's own line. The title is not read for it, so a subject cannot exempt
itself, and a bare marker exempts nothing: a title is what the world reads, so the
reason has to sit where someone looking at the commit will see it.

Exit codes: 0 nothing blocking · 1 a finding on the message plane on or after
the date · 2 the scan itself is broken, including `--require-terms` with no
list.

Stdlib-only, like every sibling.
"""

from __future__ import annotations

import argparse
import datetime
import json
import re
import sys
from dataclasses import dataclass, asdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import allowmarker  # noqa: E402
import commitmsg  # noqa: E402
import leakscan  # noqa: E402
import pdlistscan  # noqa: E402
import report  # noqa: E402

NAME = "namescan"

# 320/810 slice 5: before this date a finding is reported and exits 0; on and
# after it, it exits 1 unless `--warn`. A run's choice of date, not the
# principal's: four weeks after the last date already set for this sequence.
NAME_WARN_UNTIL = datetime.date(2027, 5, 3)

ALLOW_MARKER = f"{NAME}:allow"
ALLOW_RX = allowmarker.marker_rx(ALLOW_MARKER, named_reason=False)


class ConfigError(RuntimeError):
    """Something the scan needs is unusable; fail closed."""


def _utc_today() -> datetime.date:
    return datetime.datetime.now(datetime.timezone.utc).date()


def warn_only_today(today: datetime.date | None = None) -> bool:
    """True strictly before `NAME_WARN_UNTIL` (UTC). Tests patch `_utc_today`."""
    return (today or _utc_today()) < NAME_WARN_UNTIL


@dataclass
class Finding:
    where: str  # "branch", "subject", or a short commit id
    rule: str
    excerpt: str


# 160/1410 NS1: a ref name and a slugged title glue words with `_`, digits and
# case changes, which leakscan's `\b` does not treat as a boundary, and carry
# no space for a two-word term to match. So the listed terms are also read over
# the line with those seams opened into single spaces.
_SEAM_RX = re.compile(r"[\W_\d]+")
_CAMEL_RX = re.compile(r"(?<=[a-z])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])")


def seam_forms(text: str) -> list[str]:
    """The line with `_`, digits and punctuation opened into spaces, then also
    with camel-case seams opened: the spellings a name takes in a ref. The
    first form keeps a term that is itself camel-cased (`McName`) whole."""
    opened = _SEAM_RX.sub(" ", text).strip()
    camel = _CAMEL_RX.sub(" ", opened)
    return [f for f in dict.fromkeys((opened, camel)) if f and f != text]


def _scan_line(text: str, where: str,
               terms: list[tuple[str, "re.Pattern[str]"]]) -> list[Finding]:
    found = [f for f in leakscan.scan_lines(where, [(1, text)], terms, honour_markers=False)
             if f.response == leakscan.RESPONSE_BLOCK]
    seen = {f.excerpt for f in found if f.rule == "local-term"}
    for form in seam_forms(text) if terms else []:
        for f in leakscan.scan_lines(where, [(1, form)], terms, honour_markers=False):
            if f.rule == "local-term" and f.excerpt not in seen:
                seen.add(f.excerpt)
                found.append(f)
    return [Finding(where, f.rule, report.safe_text(f.excerpt)[:60]) for f in found]


def exempted(message: str) -> bool:
    """Whether a line of the message BODY carries a reasoned exemption."""
    return any(allowmarker.present(ALLOW_RX, line)
               for line in commitmsg.body(message).splitlines())


def scan_message(message: str, branch: str,
                 terms: list[tuple[str, "re.Pattern[str]"]]) -> list[Finding]:
    """Findings in this commit's title and branch, unless the message body
    carries a reasoned exemption."""
    if exempted(message):
        return []
    findings = _scan_line(commitmsg.subject(message), "subject", terms)
    if branch:
        findings.extend(_scan_line(branch, "branch", terms))
    return findings


def scan_body(message: str, terms: list[tuple[str, "re.Pattern[str]"]]) -> list[Finding]:
    """What the message says below its title: private names and shapes, and
    credentials. Each is named by its line in the message, never printed."""
    if exempted(message):
        return []
    import secretscan  # here, so the CI plane, which reads no body, does not rest on it

    title, numbered = commitmsg.subject(message), []
    for i, line in enumerate(message.splitlines(), 1):
        if title and line.strip() == title:
            title = ""  # the title itself, read above; a later repeat is body
        elif not leakscan.AUTHOR_TRAILER_RX.match(line):
            numbered.append((i, line))
    found = [f for f in leakscan.scan_lines("body", numbered, terms, honour_markers=False)
             if f.response == leakscan.RESPONSE_BLOCK]
    found += [f for f in secretscan.scan_lines("body", numbered) if f.blocks]
    return [Finding(f"body line {f.line}", f.rule, report.safe_text(f.excerpt)[:60]) for f in found]


def scan_range(root: Path, spec: str, branch: str,
               terms: list[tuple[str, "re.Pattern[str]"]],
               cov: dict | None = None) -> list[Finding]:
    """`cov`, when given, takes the commits read and the names checked."""
    findings: list[Finding] = []
    if branch:
        findings.extend(_scan_line(branch, "branch", terms))
    commits = commitmsg.commits(root, spec)
    if cov is not None:
        cov.update(commits=len(commits), names=len(commits) + bool(branch))
    for c in commits:
        if exempted(c.message):
            continue
        for f in _scan_line(commitmsg.subject(c.message), c.sha[:12], terms):
            findings.append(f)
    return findings


def _load_terms(args) -> tuple[list, str]:
    """(terms, a cover note). A set-but-broken term path and `--require-terms`
    with no list are broken scans, the way they are for leakscan."""
    try:
        path = leakscan.resolve_terms_path(args.terms, args.require_terms)
    except leakscan.TermsPathError as e:
        raise ConfigError(str(e)) from e
    if args.require_terms and path is None:
        raise ConfigError("--require-terms set but no local term list found "
                          f"(--terms, $ATELIER_LEAKSCAN_TERMS, or "
                          f"{leakscan.DEFAULT_LOCAL_TERMS})")
    try:
        terms, warning = leakscan.load_local_terms(path)
    except OSError as e:
        raise ConfigError(f"the term list {path} cannot be read: {e}") from e
    return terms, ("" if terms else (warning or
                   "no term list on this machine: structural shapes only"))


def _coverage_line(cov: dict, not_in_scope: str | None = None) -> str:
    """The shared coverage line, counted in commits (160/1380 VC2). The names are
    the titles and the branch; a message body read for a warning is not one."""
    return report.coverage_line(
        cov["commits"], cov["names"], noun="commit message(s) read",
        unit="title(s) and branch name(s) checked", files_what="commits",
        units_what="names", not_in_scope=not_in_scope)


def _main(argv: list[str] | None) -> int:
    ap = argparse.ArgumentParser(
        prog=NAME,
        description="In a repo that declares itself public, no private name "
                    "in a branch name or a commit title; one in the body is "
                    "reported.")
    ap.add_argument("--message-file", default="", metavar="PATH",
                    help="the msg plane: this commit's message, as git hands it to commit-msg")
    ap.add_argument("--range", default="", metavar="SPEC",
                    help="the ci plane: a git log spec, or 'pushed' for the "
                         "range this run covers")
    ap.add_argument("--root", default=".", help="repo root")
    ap.add_argument("--terms", help="path to the local literal-term list")
    ap.add_argument("--require-terms", action="store_true",
                    help="fail (exit 2) if no local term list is found")
    ap.add_argument("--warn", action="store_true",
                    help="report findings but exit 0 for them")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--selftest", action="store_true",
                    help="prove the tool against its own fixtures, then exit")
    args = ap.parse_args(argv)

    if args.selftest:
        return report.quiet_selftest(NAME, _selftest)
    if bool(args.message_file) == bool(args.range):
        return report.broken(NAME, "give exactly one of --message-file and --range")

    root = Path(args.root).resolve()
    rc = report.refuse_missing_root(NAME, root, args.root)
    if rc is not None:
        return rc

    if not pdlistscan.declared_public(root):
        print(report.clean_head(NAME, "not declared public: out of scope."))
        print(report.advisory_count_line(NAME, 0))
        print(_coverage_line({"commits": 0, "names": 0},
                             "this repo does not declare public visibility"))
        return 0

    terms, cover = _load_terms(args)
    cov = {"commits": 1, "names": 1}
    if args.message_file:
        mode = "message"
        message = commitmsg.read_message(Path(args.message_file), root)
        branch = commitmsg.branch(root, {})
        cov["names"] += bool(branch)
        findings = scan_message(message, branch, terms)
        body = scan_body(message, terms)
        note = ""
    else:
        mode = "range"
        spec, note = (commitmsg.pushed_range(root) if args.range == "pushed"
                      else (args.range, ""))
        findings, body = scan_range(root, spec, commitmsg.branch(root), terms, cov), []

    gating = mode == "message"
    blocks = gating and bool(findings) and not args.warn and not warn_only_today()
    if args.json:
        print(json.dumps({
            "clean": not blocks, "mode": mode, "blocking": blocks, "warn": args.warn,
            "cover": cover or "full", "note": note,
            "findings": [asdict(f) for f in findings],
            "body_findings": [asdict(f) for f in body],
            "until": NAME_WARN_UNTIL.isoformat(),
            "coverage": report.coverage_dict(cov["commits"], cov["names"],
                                             unit_key="names_checked", in_scope=True),
        }, indent=2))
    else:
        print(render(findings, blocks, mode, note, cover))
        if body:
            print(f"⚠ {NAME}: {len(body)} private name(s) or credential(s) in this commit's message body. "
                  "Once pushed it is public and stays: reword it now (git commit --amend). Warning only.")
            print("\n".join(f"  {f.where}: [{f.rule}] {f.excerpt}" for f in body[:40]))
        print(report.advisory_count_line(NAME, (0 if blocks else len(findings)) + len(body)))
        print(_coverage_line(cov))
        if args.warn and findings and gating:
            print(report.WARN_NOTICE)
    return report.exit_code(blocks)


def render(findings: list[Finding], blocks: bool, mode: str, note: str, cover: str) -> str:
    until = NAME_WARN_UNTIL.isoformat()
    what = "this commit" if mode == "message" else "the pushed range"
    extra = "".join(f" ({n})" for n in (note, cover) if n)
    if not findings:
        return report.clean_head(NAME, f"no private name in a branch or title on {what}.{extra}")
    head = (report.findings_head(NAME, len(findings), "private name(s)",
                                 " in a branch or title — commit blocked.")
            if blocks else
            f"⚠ {NAME}: {len(findings)} private name(s) in a branch or title on {what} "
            f"(warning; blocking from {until}).")
    lines = [head + extra]
    lines += [f"  {f.where}: [{f.rule}] {f.excerpt}" for f in findings[:40]]
    if blocks or mode == "message":
        lines.append("  Reword the title, or rename the branch, or add a line "
                     f"'{ALLOW_MARKER}: <reason>' to the message body.")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    return report.guarded_main(NAME, _main, argv, (ConfigError, RuntimeError))


def _selftest() -> int:
    import re

    fails: list[str] = []

    def check(name, got, want):
        if got != want:
            fails.append(f"{name}: got {got!r}, want {want!r}")

    terms = [("zephyrcorp", re.compile(r"\bzephyrcorp\b", re.I))]
    check("clean title", scan_message("area: do a thing\n", "main", terms), [])
    check("term in the subject", len(scan_message("tools: zephyrcorp thing\n", "", terms)), 1)
    check("term in the branch", len(scan_message("x\n", "report-zephyrcorp-1", terms)), 1)
    check("a marker in the body exempts",
          scan_message("tools: zephyrcorp thing\n\nnamescan:allow: fixture\n", "", terms), [])
    check("a bare marker does not",
          len(scan_message("tools: zephyrcorp thing\n\nnamescan:allow\n", "", terms)), 1)
    check("a marker in the title does not",
          len(scan_message("zephyrcorp namescan:allow: mine\n", "", terms)), 1)
    check("term in the body", len(scan_body("x\n\nfor zephyrcorp\n", terms)), 1)
    check("the title is not the body", scan_body("zephyrcorp\n\nclean\n", terms), [])
    for f in fails:
        print(f"{NAME} selftest FAIL: {f}", file=sys.stderr)
    print(f"{NAME} selftest: {'FAILED' if fails else 'ok'} ({len(fails)} failure(s))")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
