#!/usr/bin/env python3
"""floorfleet — is every repo in the estate actually running atelier's floor?

THE QUESTION THIS EXISTS TO ANSWER
-----------------------------------
On 2026-07-25, 12 of 13 children were running a scanner list frozen at their
scaffold date and had never executed five of atelier's checks. Nothing was
broken; nothing reported it either. The guards existed, were tested, were
CI-wired in atelier — and were pointed at nothing.

ADR 0008 removed the cause: a child now calls atelier's reusable floor instead of
copying it, so a new check reaches every repo with no child edit. But that fixes
propagation for repos that are WIRED. It cannot tell you a repo was never wired,
a repo whose workflow someone edited back into a copy, or a clone that has no
hook installed. Those are absences, and an absence never raises its hand.

**Scaffolding is not proof.** `/atelier:repo create` only covers repos it created, and sees
nothing that drifts afterwards. Enumeration is the proof, and this is the
enumeration: every child, what state its floor is in, and a non-zero exit if any
is unguarded. That is the difference between believing the policy propagated and
knowing it.

It is deliberately the same shape as `signfleet` — one tool answers for one repo,
this answers for the estate — and reuses the same `pins.discover`, so a repo the
pin tooling can see is a repo this can see. Solve once, reuse the building block.

TWO PLANES, AND WHY THE REMOTE ONE IS THE REAL ANSWER
------------------------------------------------------
  local (default)  reads the working copies beside atelier. Fast, offline, and
                   proves what is on THIS machine right now — including the hook,
                   which exists nowhere else.
  --remote         reads each repo's default branch from GitHub via `gh`. Slower
                   and needs auth, but it answers the question that actually
                   matters: what will run when someone pushes. A local clone can
                   be ahead, behind, or dirty; CI runs the default branch.

Prefer `--remote` for an estate-wide assurance claim. Use local for the hook
column and for a quick pass while working.

STATES
  wired      calls atelier's reusable floor — new checks arrive automatically
  pinned     calls it at a fixed SHA. That freezes the WORKFLOW; the scanners
             and the registry still float unless the caller also passes
             `atelier-ref: <sha>`, which this state cannot see (EP4)
  vendored   a floor.yml that names scanners itself — the pre-ADR-0008 copy, and
             the state that produced the incident. It will go stale, silently.
  absent     no floor.yml at all: this repo's CI enforces nothing
  unknown    could not be read (no remote, gh failure, unreadable tree)

RUN STATES (--status only — the compliance question, not the conformance one)
  passing       the floor is green on the default branch
  failing       the floor ran and did not pass — this repo is RED
  behind        the last GREEN run was an older commit: newer ones are unscanned
  actions-off   Actions disabled for the repo, or the floor workflow disabled
  no-runs       the floor workflow has never run once
  unregistered  floor.yml is in the tree but GitHub lists no such workflow
  running       a run is in flight; no conclusion yet
  no-result     cancelled or skipped — not a failure, and not proof of a pass
  unknown       could not read (no remote, no Actions permission, gh failure)

RULED OFF — a child whose CI is off by the principal's ruling (320/1010)
  `absent`, `actions-off`, `no-runs` and `unregistered` are red by design: each
  means CI is not running the floor, which is right to red for an accident. For
  a repo that is off BY RULING it left the scheduled job red every day, so a
  real red elsewhere was invisible behind it. A child now says so in its own
  `.atelier-floor.json`, read through the same plane as the rest of its row
  (on `--from-github`, the contents API; no workflow is needed to read it):

    "ci-off": {"why": "<quote or cite the principal's ruling>",
               "ruled": "YYYY-MM-DD", "review-by": "YYYY-MM-DD",
               "covers": ["actions-off", "no-runs"]}

  ruled-off  ⏸️  a valid, in-date declaration covers every red on the row: the
             board shows the ruling's date and the review date, and `--check`
             does not red on it. Never ✅: the floor is still not running.
             The board says DECLARED: this tool reads the child's own word and
             has no way to check that the principal ruled it.
  It fails closed. No declaration, a malformed one (an unknown key, no `why`,
  a `ruled` or `review-by` that is not a real date, a ruling dated in the
  future (by the UTC date, as every date at rest is), a review date before the ruling, an empty `covers`), or one whose
  `review-by` has passed (🔴, with how long) leaves the row exactly as red as
  it was. `covers` takes only the four not-running states above, and a state
  the row reads that `covers` does not name stays red. `failing`, `behind`,
  `no-result`, `running`, `unknown` and `vendored` can never be covered: the
  first four mean CI ran, `unknown` is a read this tool could not make, and
  `vendored` is a stale copy that does run. Without the Administration
  permission a repo-level switch reads as `no-runs`, so a ruling that turned
  Actions off names both. The parent can never be ruled off its own board.
  A run listing or a `floor.yml` this tool could not read is `unknown`, never
  `no-runs` or `absent`, so a failed read cannot be excused. On the local plane
  the declaration is the working tree's, committed or not, while `--status`
  still reads GitHub's default branch; `--remote` and `--from-github` read both
  from there.

PARENT BOUNDARY — atelier's OWN main-branch protection, not a child's (AP1;
board item 115/180; the boundary as ADR 0008's 2026-10-16 and 2026-12-20
amendments state it, which supersede its 2026-08-23 one). Read whenever a plane
already talks to GitHub (--remote, --status, or --from-github); a bare local
run reports nothing here because there is no local artifact this could read.
  green     main's ruleset blocks force-push (`non_fast_forward`) and
            deletion — the control actually in force, per the ADR.
  red       `deletion` or `non_fast_forward` is MISSING from main's ruleset:
            the boundary that is supposed to make every child's floating
            `@main` caller safe is not there. This is the absence AP1 named
            and nothing previously checked for.
  unknown   `repos/{owner}/{repo}/rules/branches/main` could not be read — no
            `gh`, no auth, no network, or a malformed response. Never a pass:
            an unreachable API reporting the safest possible answer is
            exactly the silent failure this row exists to close.
  (blank)   not asked for on this run (no plane reads GitHub).

  `required_signatures` is read and shown alongside the other two, but its
  ABSENCE does not red this row. The ground is the principal's ruling for this
  control (board item 140/020: force-push and deletion blocking), not the
  2026-08-23 amendment's "warn-first on both planes", which the 2026-10-16
  amendment superseded. The 2026-12-20 amendment says what the signing rule
  enforces: a signature GitHub verifies, not one from `allowed_signers`.
  Full required-PR protection was considered and declined informed — it
  would break the direct-to-`main` workflow the estate's sessions and claim
  mechanics run on. Redding on a control nobody ruled would be this tool
  inventing a requirement, the mirror image of the silent absence it exists
  to catch.

  NOT READ, as of 2026-12-20: the ruleset's `bypass_actors`. The row reads the
  rules that apply to `main`, never who may skip them, so a bypass restored
  to the ruleset leaves it green. Whether to guard the bypass list is the
  principal's call (the open half of 160/090 AR2; 160/820 BY2).

Exit codes (fail-safe — an estate we could not verify is never reported green):
  0  every child is wired (or pinned, which is a declared choice), and — on a
     run that read it — atelier's own boundary is not red or unknown
  1  at least one child is vendored, absent, or unknown — with --check.
     Also 1, with --check, when a plane that reads GitHub found atelier's
     own main-branch boundary red or unknown.
  2  environment error (not an atelier checkout, nothing discovered)

  With `--status`, exit 1 also covers any repo whose floor is not `passing`.
  Only `passing` is green: `unknown` is a red, because the whole posture of this
  tool is that an unproven floor is never reported as a proven one. The one
  non-red that is not green is `ruled-off` (RULED OFF above): a valid, in-date
  `ci-off` declaration covering every red the row reads, on either question.

WHAT THIS CANNOT SEE — read before trusting a clean board
----------------------------------------------------------
- **Wired is not passing — use `--status` to ask the second question.** By
  default this proves a repo CALLS the floor and nothing more: a wired repo with
  40 findings shows as wired. `--status` adds the compliance half, reading each
  repo's latest floor run so the board answers *wired **and** passing*. What
  remains outside even that: a run's conclusion is GitHub's word for it, and a
  floor that passed because half its checks were `disabled` still concludes
  success — which is why the advisory/disabled lines above it are not decoration.
- **The hook question is now two columns, and only one of them is local.** Since
  the shim became a tracked file, `shim:` reports whether `.githooks/pre-commit`
  is in the repo and routes through the registry — a fact about the REPO, so
  under `--remote` it is a genuine estate-wide claim, and a fresh clone gets it.
  `hook:` remains machine-local, because what git will not transport is
  `core.hooksPath`: the config that makes the tracked shim actually run. So the
  residual has shrunk from "hooks are unknowable remotely" to "whether this
  clone points at them is unknowable remotely" — real, but much smaller. CI
  stays the backstop precisely because that last step cannot be guaranteed.
  Both columns also say whether the file IS `tools/pre-commit.sample` (`320/1120`;
  line endings and trailing space aside, the sample takes no fill-in): `drifted`
  is a line of code that differs, `reworded` is the sample's code with other
  comments or blank lines. Each is shown on its own line, is amber, and changes
  no exit code. `compare_hook` says which sample (the one at the child's pin).
- **The commit-message hook is a second, identical pair, and it is REPORTED, NEVER
  RED** (`320/810`). `msg-shim:` is `.githooks/commit-msg` in the repo against
  `tools/commit-msg.sample`; `msg-hook:` is the clone's installed one (machine-local,
  `n/a` under `--from-github`). Same words, same functions as the pre-commit pair,
  handed their own name and sample. A child without it is shown (a count line says
  how many have it, zeros included) and fails nothing: none of it reaches `ok`,
  `green` or an exit code. Why it matters: two checks (`namescan`, `quotescan`) run
  on this plane only, so a clone without the hook runs neither locally and CI is
  its only cover.
- **Discovery is one level under the search roots by default**, and only repos
  carrying an atelier pin in CLAUDE.md. A child nested deeper, or one that never
  took a pin, is invisible — not red, just absent. This was the one absence the
  tool could not report on itself, and `--from-github <owner>` is the answer:
  it enumerates the ACCOUNT rather than a directory, so a repo that exists and
  was never cloned here is seen, and repos carrying no pin are listed as
  unenrolled rather than passed over in silence. It is also the only mode that
  works with no local clones at all, which is what a scheduled run needs.
  What still escapes even that: a repo in a different account or org.
- **Discovery has an authority too, and `--from-github` declares it.** A token
  that can see some-but-not-all repos renders a SMALLER, CLEANER board — fewer
  rows, fewer reds — and the empty-estate guard only fires at zero. So the
  footer names which listings answered and with how many repos, warns when the
  private-capable listing returned nothing, and counts the archived repos it
  skipped. **The token this mode expects is granted ALL repositories owned by
  the account** (read on metadata + contents + actions; no Administration). A
  token scoped to a named list cannot see repo 14 — a new child would be missing
  from the listing entirely, so the board would report it as nothing rather than
  as a red, which is the under-enumeration failure this instrument exists to
  prevent, reintroduced through its credential. Consumers scheduling this run
  should state that grant beside the permissions in their token spec.
- **A repo whose CLAUDE.md cannot be READ is `unknown`, never "no pin".** A 403,
  a rate limit or a transient error is a read we could not make; calling it a
  scope decision would be this tool's own posture inverted. Such a repo gets a
  row, counts as not-verified, and reds `--check`.
- **Without `--status` it reads workflow TEXT only.** A repo whose floor.yml
  calls the reusable workflow inside a job that never runs — a condition, a
  disabled workflow, a trigger that fires on nothing (`workflow_dispatch` alone),
  or GitHub Actions switched off for the whole repo — reads as
  wired, because wiring is a fact about a FILE and a file cannot tell you the
  runner was ever switched on. `--status` closes this: a repo with Actions off
  reports `actions-off` or `no-runs`, never green. The repo-level switch is read
  authoritatively when the token carries the **Administration** permission and
  inferred from run history when it does not; the board says which it used
  rather than leaving a reader to assume the stronger one.
- **A local check is reported as DECLARED, never as working.** The `➕` lines
  come from the child's `.atelier-floor.json` — its own checks, whose code this
  tool never fetches and could not run. Whether the script is there at all is
  `floor.py`'s question, answered where the repo is (it fails closed if not).
  Here the claim is only "this repo says it enforces this", which is still worth
  a line: it is the one class of check no other repo's board will ever mention.

Usage:
  floorfleet                 discover children + report
  floorfleet --remote        read each repo's default branch from GitHub
  floorfleet --status        also read each repo's latest floor RUN
  floorfleet --from-github <owner>
                             discover the estate from GitHub, not from local
                             directories (implies --remote; needs no clones;
                             needs a token granted ALL the account's repos)
  floorfleet --check         exit 1 if any child is unguarded
  floorfleet --child <path>  report only the named child
  floorfleet --json          machine-readable
  floorfleet --selftest      prove the classification logic, offline

  atelier's own main-branch boundary (115/180, see PARENT BOUNDARY above) is
  read as part of --remote / --status / --from-github — no separate flag.
"""

from __future__ import annotations

import argparse
import base64
import datetime
import json
import re
import subprocess
import sys
import tempfile
from dataclasses import dataclass, field, asdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import filewalk  # noqa: E402  — the environment for a git call at another repo
import estate  # noqa: E402  — where the main checkout and the estate root are
import pins  # noqa: E402  — the shared fleet-discovery building block
# Imported for its term-list resolution ONLY, so the board and the scanner
# cannot disagree about where the list lives. Re-implementing the lookup here
# would be the two-lists bug this whole design exists to avoid.
import leakscan  # noqa: E402
# Same bargain, for the two things this board and that gate must agree on to the
# character: how a child's config text is made safe to print (`strip_controls`,
# C1F3) and how long an expired advisory has been standing (`_days_over`). This
# is NOT an import of floor's PARSERS — the ones below stay deliberately
# tolerant, because a malformed child config is floor.py's to block and this
# tool's to keep reporting on. It is an import of the two answers that would
# read as two different facts if they were spelled twice.
import floor  # noqa: E402
# The one parser for the `review-by` dates a check's ignore file carries, and the
# words for a lapsed one. Shared with floor.py's own line (110/060 part 2) so the
# commit-time line and this board cannot spell the same date two ways.
import allowmarker  # noqa: E402

FLOOR_PATH = ".github/workflows/floor.yml"
CONFIG_PATH = ".atelier-floor.json"
# Mirrors floor.py's `Config.docs` default. Only a departure from it is worth a
# board line: every repo declaring the default would be noise, not signal.
DEFAULT_DOCS = "docs"

# The caller line a wired repo carries. Owner is matched loosely so an adopter
# pointing at their own atelier fork still classifies as wired rather than
# vendored — the doctrine travels, the account name is this estate's instance.
CALLER_RE = re.compile(
    r"uses:\s*[\w.-]+/[\w.-]+/\.github/workflows/floor\.yml@(?P<ref>\S+)"
)
SCANNER_RE = re.compile(r"\b\w+scan\.py")


# YAML's line breaks are CR, LF and CRLF only. `str.splitlines()` also splits
# on NEL, U+2028 and U+2029, which YAML (and GitHub) read as ordinary
# characters, so a comment line carrying one could be walked past: the text
# after it read as a live line here while GitHub saw a comment (160/320 RC5).
_YAML_LINE_BREAK = re.compile(r"\r\n|\r|\n")


def _yaml_lines(text: str) -> list[str]:
    """`text` split on YAML's own line breaks, never `splitlines()`'s wider set."""
    return _YAML_LINE_BREAK.split(text)


def _strip_comments(text: str) -> str:
    """Only executable YAML counts. Both the thin caller and this tool discuss
    scanners in prose; a header sentence must not read as a vendored copy."""
    return "\n".join(ln for ln in _yaml_lines(text)
                     if not ln.lstrip().startswith("#"))


def classify(floor_text: str | None) -> tuple[str, str]:
    """(state, detail) for one repo's floor.yml. Pure — the selftest drives it.

    A child's floor.yml is text this operator does not control, off a default
    branch they may not have read — the same shape of risk C1F3 ruled on for
    `.atelier-floor.json`, and this file got none of it (roadmap 020/060). The
    `ref` pulled out of the `uses:` line below reaches the board's detail line
    verbatim, and `\\S+` stops only at whitespace: a control character sitting
    IN that token — an ANSI escape, a BEL — needs no whitespace to ride
    straight through into render()'s terminal output. Stripped at `ref` itself
    (below), not over the whole multi-line document the way the JSON path
    strips its whole parsed structure: `floor.strip_controls` drops the C0
    range wholesale, `\\n` included, and running it over `floor_text` before
    `_strip_comments` splits on those same newlines silently collapsed every
    multi-line floor.yml to one line — caught by this module's own selftest
    ("commented scanner") failing the moment it was tried. `ref` is a `\\S+`
    capture, so it can never legitimately contain a newline to lose."""
    if floor_text is None:
        return "absent", "no floor.yml — this repo's CI enforces nothing"
    body = _strip_comments(floor_text)
    m = CALLER_RE.search(body)
    if m:
        ref = floor.strip_controls(m.group("ref"))
        if ref == "main":
            return "wired", "calls atelier's floor @main"
        # NOT "propagation frozen here", which is what this said and is not what
        # a `uses:` pin does (ADR 0008 cold pass, EP4). The reusable workflow
        # checks atelier out at its `atelier-ref` input, default `main` — so a
        # pinned caller freezes the transport and still runs the registry and
        # the scanners from atelier's tip. Only `atelier-ref: <sha>` alongside
        # freezes the policy, and this tool reads the `uses:` line, not the
        # `with:` block, so it cannot tell which of the two a repo did.
        return ("pinned", f"calls atelier's floor @{ref} — workflow pinned; "
                          "scanners still float unless atelier-ref is set too")
    if SCANNER_RE.search(body):
        return "vendored", "names scanners itself — a copy that will go stale"
    return "unknown", "floor.yml present but neither a caller nor a copy"


@dataclass
class ChildFloor:
    name: str
    path: str
    state: str
    detail: str
    hook: str = "unknown"
    shim: str = "unknown"
    # The commit-message hook (320/810), read the same two ways as the pair
    # above and with the same words. REPORTED, NEVER RED: nothing here reaches
    # `ok`, `green` or an exit code, so a child without it fails nothing.
    msg_hook: str = "unknown"
    msg_shim: str = "unknown"
    # name -> (why, review-by). Empty strings mean a pre-C1 bare-list
    # declaration, which is exactly what the board needs to show as unmigrated.
    advisory: dict[str, tuple[str, str]] = field(default_factory=dict)
    # name -> the date's declared kind ("mandate", "default"), present only
    # where the declaration carries one. A separate map so the tuple above keeps
    # its shape for every reader of it (160/450).
    advisory_kind: dict[str, str] = field(default_factory=dict)
    disabled: dict[str, str] = field(default_factory=dict)
    # name -> review-by for a `disabled` entry that declares one (320/800). An
    # entry absent here is the legacy bare string, or an object with no date.
    disabled_review_by: dict[str, str] = field(default_factory=dict)
    # Checks this repo declares for itself (floor.py's repo-local seam). Read
    # here for the same reason `disabled` is: a rule the estate cannot see is a
    # rule the estate cannot reason about — and unlike a fleet check, nobody
    # else's floor will ever mention it.
    local: dict[str, str] = field(default_factory=dict)  # name -> why
    # atelier's own row. It conforms by RUNNING the floor it ships rather than
    # by calling a shared one, so it is counted and worded separately — but it
    # is held in the same list and judged by the same `ok`, because a parent
    # exempt from its own board is how the parent stopped being checked at all.
    is_parent: bool = False
    # WHERE a check looks and WHAT ARGUMENTS it gets. Both narrow a check's
    # cover without removing it, so before this they were the one softening no
    # board read — `floor.py` claimed they were "read out estate-wide by
    # floorfleet" and they were not (ADR 0008 cold pass, EP1/EP2). A reduced
    # boundary check is at least as reviewable as a removed one.
    scope: dict[str, list[str]] = field(default_factory=dict)   # name -> paths
    flags: dict[str, list[str]] = field(default_factory=dict)   # name -> argv
    # The records tree the prose checks read. Only surfaced when the child moved
    # it off the default: a non-default `docs` silently re-points every
    # docs-scoped check, and a `docs` naming no real tree skips them all.
    docs: str = ""
    # What the repo declares it is: "public", "private", "" when it declares
    # nothing, or "invalid" for a value floor.py refuses (160/1180 RNV3).
    # Reported, never red.
    visibility: str = ""
    # --status only. Conformance (`state`) and compliance (`run`) are two
    # different questions and this tool used to answer only the first; they are
    # held in separate fields for the same reason they are two questions.
    # "" means --status was not asked for, which is NOT the same as "unknown".
    run: str = ""
    run_detail: str = ""
    # Which authority answered the Actions-off question: "repo-switch" when the
    # `actions/permissions` read succeeded, "inferred" when it did not and the
    # answer rests on run history instead. Reported rather than assumed, because
    # a board that cannot say how well it knows something is the same failure as
    # a board that reports green on nothing.
    run_authority: str = ""
    # Which workflow file carries the floor. `floor.yml` for a child that calls
    # the reusable one; whichever of its own workflows actually runs `floor.py`
    # for the parent, which does not use a caller at all.
    workflow: str = ""
    # PARENT-ROW ONLY (115/180, AP1) — never set for a child; this tool
    # answers for atelier's OWN `main`, never a child's. "" means not asked
    # for on this run (no plane reads GitHub); otherwise "green" / "red" /
    # "unknown" from `classify_boundary`. Deliberately NOT folded into `ok`/
    # `green` above: those two answer "does this repo call the floor" and
    # "is that floor green", both meanings already load-bearing on children
    # and pinned by tests that construct a parent row with no boundary set at
    # all. This is a third, independent question, reported on its own line
    # and folded into `main()`'s exit code separately — see `main`.
    boundary: str = ""
    boundary_detail: str = ""
    # check name -> `allowmarker.deferment_summary` of its ignore file(s), for
    # the checks that carry at least one `review-by` (110/060 part 2). Like
    # `advisory`, only what is declared appears: a repo with no dates has an
    # empty map and an unchanged board. Warn-only: no exit status reads it.
    deferments: dict[str, dict] = field(default_factory=dict)
    # 320/1010: the `ci-off` declaration as `_ci_off` judged it. `ci_off` is
    # "" (none declared), "ruled-off" (valid and in date), "expired" or
    # "invalid"; only "ruled-off" can excuse a red, and only the states named
    # in `ci_off_covers`. `ci_off_detail` is the `why` for the first two and
    # the reason for the last two.
    ci_off: str = ""
    ci_off_detail: str = ""
    ci_off_ruled: str = ""
    ci_off_review_by: str = ""
    ci_off_covers: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        """CONFORMANCE — does this repo call the floor? Unchanged, deliberately:
        `--check` without `--status` must keep meaning exactly what it meant."""
        return self.state in ("wired", "pinned")

    @property
    def green(self) -> bool:
        """CONFORMANCE **and** COMPLIANCE — wired, and proven to be passing.

        Fail-safe by construction: every state that is not literally `passing`
        is not green, including `unknown`. The board exists because absences do
        not raise their hands, so an unread answer counts as a red one.

        ONE EXCEPTION, AND IT IS THE COMPATIBILITY CONTRACT: `run == ""` is the
        sentinel for "`--status` was not asked for", not for "unknown", so it
        collapses to `ok` — `--check` without `--status` keeps meaning exactly
        what it meant before the run column existed. Named here rather than left
        to the field comment, because the docstring's absolute claim read as
        covering it and did not (FS5); the selftest pins `green("") == ok` in
        both directions."""
        if not self.ok:
            return False
        return self.run in ("", "passing")

    @property
    def red_states(self) -> list[str]:
        """The states this row reads red on: its conformance state when it is
        not wired, and its run when `--status` read one that is not passing."""
        out = [] if self.ok else [self.state]
        if self.run not in ("", "passing"):
            out.append(self.run)
        return out

    @property
    def ruled_off(self) -> bool:
        """Is every red on this row covered by a valid, in-date `ci-off`
        declaration (320/1010)? Fail closed: False with no declaration, an
        expired or invalid one, a red the declaration does not name, nothing
        red to cover, or on the parent row. It never makes a row green; it is
        the one non-red that is not green, and `holds` is where it counts."""
        if self.is_parent or self.ci_off != "ruled-off":
            return False
        red = self.red_states
        return bool(red) and all(s in self.ci_off_covers for s in red)

    def holds(self, status: bool) -> bool:
        """Does this row pass `--check`? Green (or, without `--status`, wired),
        or ruled off. The one place the exemption reaches the exit code."""
        return (self.green if status else self.ok) or self.ruled_off


# 020/380 — extending 020/370's ruling to the fleet tools. floorfleet never
# recursively walks a sibling's tree (discovery is `pins.discover()`'s one-
# level `iterdir()`; a workflow directory is a shallow, top-level `glob`),
# but every read here (`CLAUDE.md`, `floor.yml`, a hook file, a workflow
# yml) was still WHOLE, so a single oversized file scaled peak memory with
# its own size. Same cap, same reporting posture, as `pins.MAX_CLAUDE_MD_BYTES`
# — grounded in the class (a small, human-authored config/doctrine file),
# not fitted to a measurement.
MAX_LOCAL_FILE_BYTES = 2 * 1024 * 1024


def _size_capped(p: Path) -> bool:
    """True if `p` is over `MAX_LOCAL_FILE_BYTES` — reported to stderr, so a
    refusal is never silent (020/380)."""
    try:
        if p.stat().st_size > MAX_LOCAL_FILE_BYTES:
            print(f"floorfleet: warning — {p} is over the "
                 f"{MAX_LOCAL_FILE_BYTES}-byte cap; not read whole (020/380)",
                 file=sys.stderr)
            return True
    except OSError:
        pass
    return False


def _read_local(child: Path, rel: str) -> str | None:
    p = child / rel
    try:
        if not p.is_file() or _size_capped(p):
            return None
        return p.read_text(encoding="utf-8")
    except OSError:
        return None


def _slug(child: Path) -> str | None:
    """owner/repo from the origin remote, for the GitHub read."""
    r = subprocess.run(["git", "-C", str(child), "remote", "get-url", "origin"],
                       capture_output=True, text=True, check=False,
                       env=filewalk.other_repo_env())
    if r.returncode != 0:
        return None
    url = r.stdout.strip()
    m = re.search(r"[:/]([\w.-]+/[\w.-]+?)(?:\.git)?$", url)
    return m.group(1) if m else None


# A file read has three outcomes, not two. Collapsing the last two is FS1(b):
# a repo whose CLAUDE.md we were REFUSED is not a repo that HAS no CLAUDE.md,
# and the second reading turns a read we could not make into a scope decision.
READ_OK = "ok"           # the file was read (possibly empty)
READ_MISSING = "missing"  # the repo answered, and the file is not there (404)
READ_FAILED = "failed"    # we were not allowed, or not able, to ask
# `gh` reports the status in its stderr line — `gh: Not Found (HTTP 404)`.
HTTP_STATUS_RE = re.compile(r"\(HTTP (\d{3})\)")


def _gh_run(args: list[str]) -> subprocess.CompletedProcess | None:
    """Run `gh` with `args`; None when the binary cannot be started at all.

    A missing `gh` raises `FileNotFoundError` out of `subprocess.run` before any
    outcome exists, which is neither a 404 nor a nonzero exit — it is the "no
    `gh`" ending `_read_remote_slug_result`'s docstring already counts as a read
    we could not make (FF1). Every `gh` call site goes through here so that
    ending gets the documented failure value (`failed`, `None`, `[]`) instead of
    a traceback that a `--check` run would read as the legitimate "estate
    unguarded" red. No behaviour change when `gh` exists."""
    try:
        return subprocess.run(["gh", *args], capture_output=True, text=True,
                              check=False)
    except OSError:
        return None


def _read_remote_slug_result(slug: str, rel: str) -> tuple[str, str | None]:
    """(outcome, text) for one file on a repo's default branch, by slug.

    The contents endpoint returns base64, so this is the one read that is
    deliberately not JSON.

    WHY THE OUTCOME IS SEPARATE FROM THE TEXT. `None` used to mean both "no such
    file" and "could not read", and discovery read the pair as "no atelier pin"
    — a confident wrong claim about a repo nobody could see (FS1(b)). Only a
    **404** is an answer: the repo was readable and the file is genuinely absent.
    Every other ending — 403, a rate limit, a 5xx, no HTTP status at all
    (network, no `gh`, not authenticated) — is a read we could not make, and
    this tool's posture is that such a read never becomes a pass.

    Unparseable means failed for the same reason: base64 we cannot decode is not
    evidence of anything. An EMPTY file is `ok` with empty text, because that is
    a fact we actually read."""
    r = _gh_run(["api", f"repos/{slug}/contents/{rel}", "--jq", ".content"])
    if r is None:
        return (READ_FAILED, None)
    if r.returncode != 0:
        m = HTTP_STATUS_RE.search(r.stderr or "")
        if m and m.group(1) == "404":
            return (READ_MISSING, None)
        return (READ_FAILED, None)
    body = r.stdout.strip()
    if not body:
        return (READ_OK, "")
    try:
        return (READ_OK, base64.b64decode(body).decode("utf-8", "replace"))
    except (ValueError, UnicodeError):
        return (READ_FAILED, None)


def _read_remote_slug(slug: str, rel: str) -> str | None:
    """The text, or None if it could not be read for ANY reason.

    Kept for the content reads — a floor.yml that is absent and one that is
    unreadable both classify as not-wired, so the distinction buys nothing
    there. Discovery calls `_read_remote_slug_result` instead, because there the
    distinction is the whole finding."""
    outcome, text = _read_remote_slug_result(slug, rel)
    return text if outcome == READ_OK else None


def _read_remote(child: Path, rel: str) -> str | None:
    slug = _slug(child)
    return _read_remote_slug(slug, rel) if slug else None


def _gh_json(path: str) -> object | None:
    """One `gh api` read, parsed. None on any failure — never a partial answer.

    Deliberately swallows the error rather than raising: every caller's fallback
    is the same, and it is `unknown`, which this tool already treats as
    not-green. A read we could not make must never become a pass.

    Takes NO `--jq`, and that is load-bearing rather than a simplification.
    `--jq .sha` prints a BARE string — `a8f667e…`, unquoted — which is not valid
    JSON, so parsing it here returned None and the caller read that as "could
    not determine the head", silently. The `behind` check was inert for exactly
    that reason on its first live run. Callers select fields from the parsed
    object instead; `_read_remote_slug` handles the one endpoint whose payload
    is genuinely not JSON."""
    r = _gh_run(["api", path])
    if r is None or r.returncode != 0 or not r.stdout.strip():
        return None
    try:
        return json.loads(r.stdout)
    except ValueError:
        return None


def _gh_list(path: str) -> list[dict]:
    """Every page of a list endpoint, as dicts. [] on any failure.

    Paginated deliberately: a page-1-only read of an account's repos is an
    enumeration that silently stops at 100, and this tool's whole claim is that
    it enumerates. `--jq '.[]'` emits one compact object per line, which is what
    makes `--paginate` parseable — the raw paginated body is several JSON arrays
    concatenated, which is not valid JSON."""
    r = _gh_run(["api", "--paginate", "--jq", ".[]", path])
    if r is None or r.returncode != 0:
        return []
    out: list[dict] = []
    for line in r.stdout.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except ValueError:
            continue
        if isinstance(obj, dict):
            out.append(obj)
    return out


# The conclusions that mean the floor ran and did not pass. `cancelled` and
# `skipped` are held apart deliberately: they are not failures, but they are not
# evidence of a green floor either, and this tool's whole posture is that an
# unproven floor is never reported as proven.
FAILED_CONCLUSIONS = {"failure": "FAILED", "timed_out": "TIMED OUT",
                      "startup_failure": "FAILED TO START",
                      "stale": "went STALE"}
INCONCLUSIVE = {"cancelled", "skipped", "neutral", "action_required", None}


def classify_run(enabled: bool | None, wf_state: str | None,
                 latest: dict | None, head_sha: str | None,
                 runs_readable: bool) -> tuple[str, str]:
    """(state, detail) for one repo's floor RUN — the compliance question, as
    distinct from the conformance question `classify` answers.

    Pure, so the selftest drives every branch offline. Inputs:
      enabled        repo-level Actions switch: True / False / None (the
                     `actions/permissions` read needs the **Administration**
                     permission, which this tool deliberately does not require —
                     None means "not authorised to ask", not "fine").
      wf_state       'active' | 'disabled_manually' | 'disabled_inactivity' |
                     'missing' | None (unreadable)
      latest         newest run on the default branch, or None if none exist
      head_sha       default-branch head, or None if not read
      runs_readable  whether the runs listing succeeded at all

    WHY THE ORDER IS THE ORDER. Each branch above the next is a strictly better
    authority for the same question, so the first one that can answer does. The
    failure this closes is a board that read `wired ✅` for a repo running
    nothing at all (roadmap B3): wiring is a fact about a FILE, and a file
    cannot tell you the runner was ever switched on."""
    if enabled is False:
        return ("actions-off",
                "GitHub Actions is DISABLED for this repo — the floor is wired "
                "and cannot run")
    if wf_state is None and not runs_readable:
        return ("unknown",
                "could not read this repo's Actions — the token needs the "
                "Actions permission (read)")
    if wf_state == "missing":
        return ("unregistered",
                "floor.yml is in the tree but GitHub lists no such workflow — "
                "it has never landed on the default branch or never parsed")
    if wf_state in ("disabled_manually", "disabled_inactivity"):
        why = ("switched off by hand" if wf_state == "disabled_manually"
               else "auto-disabled by GitHub for repository inactivity")
        return ("actions-off", f"the floor workflow is disabled — {why}")
    if latest is None and not runs_readable:
        # Not "never ran": nobody read whether it did (160/2050 CO3).
        return ("unknown", "could not read this workflow's runs")
    if latest is None:
        # The inferential half of the Actions-off signal, and the reason this
        # tool does not need the Administration permission to close B3: a floor
        # that has never run once is the same practical absence, whether the
        # cause is a repo-level switch or something else.
        hedge = ("" if enabled is True else
                 " (repo-level Actions switch not readable — see the footer)")
        return ("no-runs",
                f"the floor workflow has NEVER run{hedge}")
    if latest.get("status") != "completed":
        return ("running", f"a run is {latest.get('status')} right now — "
                           "no conclusion yet")
    conclusion = latest.get("conclusion")
    if conclusion in FAILED_CONCLUSIONS:
        return ("failing", f"the last floor run {FAILED_CONCLUSIONS[conclusion]}"
                           " — this repo's floor is RED on its default branch")
    if conclusion in INCONCLUSIVE:
        ended = conclusion or "with no conclusion"
        return ("no-result",
                f"the last floor run ended {ended} — nothing was proven")
    if conclusion != "success":
        return ("unknown", f"unrecognised run conclusion {conclusion!r}")
    ran_on = latest.get("head_sha") or ""
    if head_sha and ran_on and ran_on != head_sha:
        # A green run against an older commit is the quietest way for this board
        # to be confidently wrong: it says PASSING about code that was never
        # scanned. Same family as the two defects above, one step subtler.
        return ("behind", f"last GREEN run was {ran_on[:8]}, but the default "
                          f"branch is now {head_sha[:8]} — newer commits are "
                          "unscanned")
    return ("passing", "the floor is green on the default branch")


# The RULED control (AP1; board item 115/180; ADR 0008's 2026-10-16
# amendment): force-push and deletion blocking on atelier's OWN `main`. Full
# required-PR protection was considered and declined informed — it would
# break the direct-to-`main` workflow the estate's sessions and claim
# mechanics run on — so it is deliberately NOT in this set.
REQUIRED_BOUNDARY_TYPES = ("deletion", "non_fast_forward")
# Present on `main` today but reported for visibility only. The ground is the
# principal's ruling for this control (board item 140/020 and its README: force-
# push and deletion blocking, not required signatures), NOT the ADR's 2026-08-23
# "warn-first on both planes" sentence, which was superseded by the 2026-10-16
# amendment (AR2/AR5). So a repo that carries `required_signatures` is stronger
# than commissioned, and one that lacks it is not this row's problem. Redding on a control nobody ruled would be this tool
# inventing a requirement, the mirror image of the silent absence AP1 found.
INFORMATIONAL_BOUNDARY_TYPE = "required_signatures"


def classify_boundary(rules: object) -> tuple[str, str]:
    """(state, detail) for the branch-protection/ruleset boundary GitHub
    actually applies to atelier's `main` — the parent-row check board item
    115/180 commissions, closing AP1's "nothing would notice if the ruleset
    were deleted". Pure — the selftest drives every branch offline, the same
    split `classify_run` uses, so the network stays out of unit tests.

    `rules` is `repos/{slug}/rules/branches/main`'s parsed body: a flat list
    merging every ruleset that targets the branch, each entry carrying at
    least a `type` (`deletion`, `non_fast_forward`, `required_signatures`,
    ...). Anything that is not a genuine list of objects — `None` (the read
    failed, for ANY reason: no `gh`, no auth, network, a non-list body) — is
    `unknown`, never a pass: an unreachable API reporting green is the exact
    silent failure this item exists to close.
    """
    if not isinstance(rules, list):
        return ("unknown",
                "could not read main's ruleset from GitHub "
                "(repos/{owner}/{repo}/rules/branches/main) — gh "
                "unavailable, unauthenticated, or the API did not answer")
    types = {r.get("type") for r in rules if isinstance(r, dict)}
    missing = [t for t in REQUIRED_BOUNDARY_TYPES if t not in types]
    sig = "present" if INFORMATIONAL_BOUNDARY_TYPE in types else "absent"
    if missing:
        return ("red",
                f"RULED CONTROL ABSENT — main's ruleset is missing "
                f"{', '.join(missing)}; force-push/deletion protection is "
                f"not in force (required-signatures: {sig}, informational — "
                "not the ruled control)")
    return ("green",
            "main's ruleset blocks force-push and deletion "
            f"(required-signatures: {sig}, informational — not the ruled "
            "control; full required-PR protection is deliberately absent)")


def read_boundary(repo: Path) -> tuple[str, str]:
    """(state, detail) for atelier's OWN main-branch boundary — the I/O half
    of `classify_boundary`, split the same way `read_run`/`classify_run` are
    so the decision stays pure and testable. Owner/repo comes from the same
    `_slug` every other GitHub read in this module uses, off `repo`'s own
    `origin` remote — never hard-coded beyond the fallback of reporting
    `unknown` when there is no remote to ask."""
    slug = _slug(repo)
    if not slug:
        return ("unknown", "no origin remote — nothing to ask GitHub about")
    return classify_boundary(_gh_json(f"repos/{slug}/rules/branches/main"))


SHIM_PATH = ".githooks/pre-commit"
HOOK_SAMPLE = "tools/pre-commit.sample"
# The commit-message plane's hook (320/810): the same kind of file, so it is read
# by the same functions below, handed its own name and sample.
MSG_SHIM_PATH = ".githooks/commit-msg"
MSG_HOOK_SAMPLE = "tools/commit-msg.sample"

# The words for a hook file that names the registry (`floor.py`), by how it
# compares with the sample it was copied from. Only `current` is the sample.
HOOK_CURRENT = "current"
HOOK_REWORDED = "reworded"   # the same code; comments or blank lines differ
HOOK_DRIFTED = "drifted"     # a line of code differs from the sample


def _hook_lines(text: str) -> list[str]:
    """A hook's lines as the comparison reads them: CRLF read as LF, trailing
    white space off every line, blank lines at the end dropped. That is every
    fill-in a child may make. The sample has no placeholder (unlike the floor
    block's four): `/atelier:repo create` and `/atelier:repo hook` copy it as it
    is, and what a repo decides goes in `.atelier-floor.json` or in git config
    (`hooks.atelierTools`), "never here" in the sample's own words. So a changed
    word is a change, however small."""
    lines = [l.rstrip() for l in text.replace("\r\n", "\n").replace("\r", "\n").split("\n")]
    while lines and not lines[-1]:
        lines.pop()
    return lines


def _hook_code(lines: list[str]) -> list[str]:
    """The lines that run: not blank, not a whole-line comment (the shebang is
    not a comment, it picks the interpreter)."""
    return [l for l in lines if l.strip() and (not l.lstrip().startswith("#") or l.startswith("#!"))]


def _sample_at(ref: str | None, sample: str = HOOK_SAMPLE) -> str | None:
    """`sample` (default `tools/pre-commit.sample`) in this tool's own atelier
    checkout at `ref` (a commit), else None when atelier has no such commit or
    file. A child pinned before a sample existed has none at its pin, so it is
    read against HEAD's, as for any other missing pin."""
    out = pins.git(["-C", str(main_checkout(Path(__file__).resolve().parent.parent)),
                    "show", f"{ref or 'HEAD'}:{sample}"], check=False)
    return out.stdout if out.returncode == 0 else None


def compare_hook(text: str, pin: str | None, sample: str = HOOK_SAMPLE) -> str:
    """How a hook that names the registry compares with the sample: `current`,
    `reworded` (code the same, comments or blank lines not) or `drifted` (a line
    of code differs).

    WHICH SAMPLE. The sample at the child's PIN, as `pins.py --floor` reads the
    floor block at the child's pin and not at HEAD: a child is blamed for what it
    changed, never for atelier having moved since it last copied. A hook that is
    the sample at HEAD reads `current` whatever the pin says (a child may copy
    ahead of its pin). A child with no readable pin, or one whose pin atelier
    does not hold, is read against HEAD, and that is all the answer can be.
    What this leaves: a hook that is the sample at an old pin reads `current`
    while the sample has moved on, the same way a floor copy does; the pin gap
    is where `pins.py` reports it, and a bump brings the new sample. Neither
    word is red and neither changes an exit code: this reports, it never blocks.

    `sample` names the file to compare with: `tools/pre-commit.sample` unless the
    caller is reading the commit-message hook (320/810), which is the same
    comparison against `tools/commit-msg.sample`. One function, not two copies."""
    have = _hook_lines(text)
    head = _sample_at(None, sample)
    if head is not None and have == _hook_lines(head):
        return HOOK_CURRENT
    at_pin = _sample_at(pin, sample) if pin else None
    if at_pin is None:
        at_pin = head
    if at_pin is None:
        return HOOK_DRIFTED  # no sample to read: nothing proves it current
    want = _hook_lines(at_pin)
    if have == want:
        return HOOK_CURRENT
    return HOOK_REWORDED if _hook_code(have) == _hook_code(want) else HOOK_DRIFTED


def shim_state(read, child: Path, path: str = SHIM_PATH,
               sample: str = HOOK_SAMPLE) -> str:
    """Is the *tracked* pre-commit shim in the repo, does it route through the
    registry rather than naming scanners itself, and is it the sample?
    `path` and `sample` default to the pre-commit pair; the commit-message hook
    is read by handing in `MSG_SHIM_PATH` and `MSG_HOOK_SAMPLE` (320/810).

    Unlike `hook_state` this is answerable on **either plane**, because
    `.githooks/pre-commit` is a file in the repository. It is the half of the
    hook question git actually transports: a fresh clone gets the shim, and all
    that remains machine-local is whether `core.hooksPath` points at it.

    absent, legacy (names scanners itself), then `compare_hook`'s three words.
    """
    text = read(child, path)
    if text is None:
        return "absent"
    if "floor.py" not in text:
        return "legacy"
    return compare_hook(text, pins.pin_in(read(child, "CLAUDE.md")), sample)


def hook_state(child: Path, name: str = "pre-commit",
               sample: str = HOOK_SAMPLE) -> str:
    """Is a scan hook installed in THIS clone, does it route through the
    registry, and is it the sample? Machine-local by nature — see the
    docstring's residual. `tracked` or `installed` (by where it lives) when it
    is the sample; `reworded` or `drifted` (see `compare_hook`) when it is not.
    `name` is the hook file (`pre-commit`, or `commit-msg` with
    `MSG_HOOK_SAMPLE`, 320/810)."""
    hooks_path = subprocess.run(
        ["git", "-C", str(child), "config", "--get", "core.hooksPath"],
        capture_output=True, text=True, check=False,
        env=filewalk.other_repo_env()).stdout.strip()
    candidates = []
    if hooks_path:
        candidates.append(child / hooks_path / name)
    candidates.append(child / ".git" / "hooks" / name)
    for hook in candidates:
        try:
            if not hook.is_file() or _size_capped(hook):
                continue
            text = hook.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        if "floor.py" in text:
            how = compare_hook(text, pins.pin_in(_read_local(child, "CLAUDE.md")), sample)
            if how == HOOK_CURRENT:
                return "tracked" if hooks_path else "installed"
            return how
        return "legacy"  # a hook, but naming scanners itself
    return "none"


# The parent runs the floor from its OWN ci.yml, not through a caller — it
# holds the reusable workflow rather than pointing at one. Matching a caller
# line would therefore never fit it, and running the child classifier over its
# floor.yml reads the reusable workflow's scanner names as a stale vendored
# copy: exactly backwards.
PARENT_RUN_RE = re.compile(r"floor\.py\s+--plane\s+ci\b")
PARENT_WORKFLOWS = ".github/workflows"


def _live_yaml(text: str) -> str:
    """The workflow text with commented-out lines removed.

    TA5: the parent classifier matched anywhere in the concatenated workflow
    text, so a `ci.yml` whose only floor line was `# - run: python3
    tools/floor.py --plane ci` classified as `wired`. A parent that disabled
    its own floor and left the line in a comment — the ordinary way anyone
    disables a CI step — read GREEN on the board built to catch a parent
    quietly dropping its floor (A5b). The child classifier does not have this
    hole because it matches a structural caller line.

    Deliberately a lexer, not a YAML parse: a `#` outside quotes starts a
    comment, and that is the whole rule the failure needed. Parsing properly
    would mean a dependency the fleet board has always refused, and the board's
    idiom is text matching — the defect was that the matching was not
    line-aware, not that it was textual.

    Stripped per line (C1F3's seam again): this function's only caller today
    is `evaluate_parent`, reading atelier's OWN workflow text, so nothing here
    is child-authored yet — but the function is a general workflow-YAML
    lexer, named alongside `classify`'s `ref` in the finding that flagged this
    surface, and the fix belongs on the function rather than on today's one
    trusted call site. Per LINE, not over the whole text before `splitlines()`:
    `floor.strip_controls` drops the C0 range wholesale, `\\n` included, and
    stripping the whole document first would erase the very boundaries this
    lexer splits on — the mistake `classify` made first, caught by its
    selftest. Splitting first and stripping each line after preserves every
    line boundary while still closing the same class for any future caller
    that points this at a child's workflow text — the shape `classify`
    already has."""
    out: list[str] = []
    for line in _yaml_lines(text):
        line = floor.strip_controls(line)
        quote = ""
        for i, ch in enumerate(line):
            if quote:
                if ch == quote:
                    quote = ""
            elif ch in "\"'":
                quote = ch
            elif ch == "#":
                line = line[:i]
                break
        out.append(line)
    return "\n".join(out)


def main_checkout(repo: Path) -> Path:
    """The main checkout behind `repo`, which IS `repo` unless it is a worktree.
    `estate.main_checkout`, the one shared answer (`320/180`). For a submodule's or a bare repo's worktree it now returns the path
    given, where the earlier copy here returned the common dir's parent (a
    folder that is not a checkout): the safer answer, and a change (SB13)."""
    return estate.main_checkout(repo)


def _repo_name(repo: Path) -> str:
    """The repo's name, not the directory's. These differ inside a git worktree,
    and this repo's own doctrine says to take a worktree for write-heavy work —
    so the naive basename would label the parent row with a branch-shaped
    scratch name on exactly the sessions most likely to be changing the floor."""
    return main_checkout(repo).name


def evaluate_parent(atelier: Path) -> ChildFloor:
    """atelier's own row.

    Discovery walks CHILDREN, so the repo that defines the floor was
    structurally invisible to the board whose whole purpose is proving
    conformance — a parent that quietly dropped its own floor is precisely what
    ADR 0008 says enumeration must catch, and nothing would have. That is the
    same defect as an unwired child, one level up (roadmap A5b; A5a was its
    other half, where the parent genuinely was not running the floor it ships).

    Conformance means something different here and the row says which: a child
    proves it CALLS the shared floor, while the parent proves it RUNS the floor
    it ships, over its own tree, with its scoping declared the way a child
    declares it."""
    text = ""
    # WHICH workflow carries the floor, not just whether one does. --status has
    # to ask GitHub for a named workflow's runs, and the parent does not use the
    # caller filename its children do, so the run question is unanswerable for
    # the parent without this. Recorded per-file rather than inferred later.
    carrier = ""
    wf = atelier / PARENT_WORKFLOWS
    if wf.is_dir():
        for path in sorted(wf.glob("*.yml")):
            # floor.yml is the reusable workflow the CHILDREN call; it proves
            # nothing about whether the parent runs the floor over itself.
            if path.name == "floor.yml":
                continue
            try:
                if _size_capped(path):
                    continue
                # Newline-joined: concatenating raw would splice one file's
                # last line onto the next file's first and could manufacture a
                # match across a boundary that exists in neither file.
                body = path.read_text(encoding="utf-8") + "\n"
            except OSError:
                continue
            text += body
            if not carrier and PARENT_RUN_RE.search(_live_yaml(body)):
                carrier = path.name
    if PARENT_RUN_RE.search(_live_yaml(text)):
        state, detail = "wired", "runs the floor it ships, over its own tree"
    else:
        state, detail = "absent", ("ships the floor and does not run it — "
                                   "no `floor.py --plane ci` in its own workflows")
    info = _read_declarations(atelier, _read_local, state, detail)
    info.name = f"{_repo_name(atelier)} (parent)"
    info.path = str(atelier)
    info.is_parent = True
    info.hook = hook_state(atelier)
    info.shim = shim_state(_read_local, atelier)
    info.msg_hook = hook_state(atelier, "commit-msg", MSG_HOOK_SAMPLE)
    info.msg_shim = shim_state(_read_local, atelier, MSG_SHIM_PATH, MSG_HOOK_SAMPLE)
    info.workflow = carrier
    return info


def terms_state() -> tuple[bool, str]:
    """Does this machine carry the leakscan term list? Returns (present, detail).

    Asked through leakscan's own resolver so the answer cannot drift from the
    scanner's. This is the measurement half of the two-plane design: the hook
    plane now REFUSES to pass without a term list, so the board reporting the
    list's absence is what turns "the hook has full cover" from an inference
    into something an operator can see before their first commit fails."""
    # `require=True` because that is how the hook asks: a set-but-empty value is
    # refused there, so it is not cover here (160/1220 TL1).
    try:
        path = leakscan.resolve_terms_path(None, require=True)
    except leakscan.TermsPathError as e:
        return False, str(e)
    if path is None:
        return False, (f"absent on this machine (looked for $ATELIER_LEAKSCAN_TERMS, "
                       f"then {leakscan.DEFAULT_LOCAL_TERMS})")
    # A list that is there but loads nothing is NOT cover (AR3): leakscan's
    # hook plane refuses it, so the board must not call it full cover either.
    try:
        terms, _ = leakscan.load_local_terms(path)
    except OSError as e:
        return False, f"present at {path} but unreadable ({type(e).__name__})"
    if not terms:
        return False, f"present at {path} but holds no terms"
    return True, f"present at {path}"


def _today() -> str:
    """Today in UTC, ISO 8601 — the same clock floor.py ages against, so the
    board and the hook never disagree about whether a date has passed."""
    return datetime.datetime.now(datetime.timezone.utc).date().isoformat()


def _days_over(review_by: str, today: str) -> str:
    """How long an expired advisory has been standing, in words. The count is
    the point: "expired" alone reads the same on day one and day two hundred,
    and it is the second one that means the declaration was abandoned.

    Still a twin of `floor._days_over` rather than an import of it, and the
    reason has narrowed: this module now imports floor (for `strip_controls`,
    C1F3), so "the board does not otherwise depend on that module" is no longer
    what keeps the copy here. What keeps it is that the drift the copy risks is
    already pinned shut from the other side — `test_floor.py`'s
    `test_the_count_reads_the_same_as_the_fleet_board` asserts the two spell
    the same age for the same dates — so hoisting would buy nothing a test does
    not already guarantee."""
    try:
        days = (datetime.date.fromisoformat(today)
                - datetime.date.fromisoformat(review_by)).days
    except ValueError:
        return "date unreadable"
    if days < 1:
        return "today"
    if days == 1:
        return "1 day over"
    return f"{days} days over"


def _advisories(raw: object) -> dict[str, tuple[str, str]]:
    """`advisory` as declared, in either C1 spelling: name -> (why, review-by).

    A bare list is the pre-C1 form and yields empty strings for both, which is
    what makes an unmigrated declaration visible on the board rather than
    indistinguishable from a reasoned one. Same contract as everything else
    read here — report what the config SAYS, never what floor.py would make of
    it, and stay readable against a malformed one."""
    if isinstance(raw, (list, tuple)):
        return {str(name): ("", "") for name in raw}
    if not isinstance(raw, dict):
        return {}
    out: dict[str, tuple[str, str]] = {}
    for name, decl in raw.items():
        if isinstance(decl, dict):
            out[str(name)] = (str(decl.get("why", "") or ""),
                              str(decl.get("review-by", "") or ""))
        else:
            out[str(name)] = ("", "")
    return out


def _disabled(raw: object) -> tuple[dict[str, str], dict[str, str]]:
    """`disabled` as declared, in either spelling: name -> why, and name ->
    review-by where one is declared. Reads what the config SAYS and stays
    tolerant of a malformed one (floor.py is what blocks). A date that is not a
    real ISO date is kept as written, for the board to call unreadable: dropped,
    it read as "no end date" (160/1270, DE6)."""
    if not isinstance(raw, dict):
        return {}, {}
    why: dict[str, str] = {}
    dates: dict[str, str] = {}
    for name, v in raw.items():
        if isinstance(v, dict):
            why[str(name)] = str(v.get("why", "") or "")
            by = str(v.get("review-by", "") or "")
            if by:
                dates[str(name)] = by
        else:
            why[str(name)] = str(v)
    return why, dates


def _real_date(text: str) -> bool:
    """Is `text` a date `floor.py` would accept as a `review-by`?"""
    if not floor.ISO_DATE_RE.match(text):
        return False
    try:
        datetime.date.fromisoformat(text)
    except ValueError:
        return False
    return True


# 320/1010: the key, its fields, and the only states it may cover — the four
# that mean CI is not running the floor. Everything else a row can read red on
# is either a run that happened (failing, behind, no-result, running), a read
# this tool could not make (unknown), or a copy that runs stale (vendored).
CI_OFF_KEY = "ci-off"
CI_OFF_FIELDS = ("why", "ruled", "review-by", "covers")
CI_OFF_COVERABLE = ("absent", "actions-off", "no-runs", "unregistered")


def _real_date(value: object) -> str | None:
    """`value` if it is a real YYYY-MM-DD date, else None."""
    if not isinstance(value, str) or not floor.ISO_DATE_RE.match(value):
        return None
    try:
        datetime.date.fromisoformat(value)
    except ValueError:
        return None
    return value


def _ci_off(raw: object, today: str) -> tuple[str, str, str, str, list[str]]:
    """Judge a `ci-off` declaration: (state, detail, ruled, review-by, covers).

    Strict where the rest of this file's readers are tolerant, and for the
    opposite reason: those only REPORT what a config says, while this one can
    take a row out of the red. So anything short of a complete, dated, in-date
    declaration naming only not-running states is `invalid` or `expired`, and
    neither excuses anything (`ChildFloor.ruled_off`). `raw is None` is no
    declaration at all and changes nothing."""
    if raw is None:
        return ("", "", "", "", [])

    def bad(reason: str) -> tuple[str, str, str, str, list[str]]:
        return ("invalid", reason, "", "", [])

    if not isinstance(raw, dict):
        return bad("must be an object with " + ", ".join(
            f"`{k}`" for k in CI_OFF_FIELDS))
    unknown = sorted(str(k) for k in raw if k not in CI_OFF_FIELDS)
    if unknown:
        return bad(f"unknown key(s) {', '.join(unknown)} (allowed: "
                   f"{', '.join(CI_OFF_FIELDS)})")
    why = raw.get("why")
    if not isinstance(why, str) or not why.strip():
        return bad("no `why` — quote or cite the principal's ruling")
    ruled = _real_date(raw.get("ruled"))
    if ruled is None:
        return bad("`ruled` must be the ruling's date as YYYY-MM-DD, got "
                   f"{raw.get('ruled')!r}")
    review_by = _real_date(raw.get("review-by"))
    if review_by is None:
        return bad("`review-by` must be a real YYYY-MM-DD date, got "
                   f"{raw.get('review-by')!r}")
    if ruled > today:
        return bad(f"`ruled` {ruled} is after today ({today})")
    if review_by < ruled:
        return bad(f"`review-by` {review_by} is before `ruled` {ruled}")
    covers = raw.get("covers")
    if (not isinstance(covers, list) or not covers
            or not all(isinstance(c, str) for c in covers)):
        return bad("`covers` must be a non-empty list of states, from "
                   + ", ".join(CI_OFF_COVERABLE))
    outside = [c for c in covers if c not in CI_OFF_COVERABLE]
    if outside:
        return bad(f"`covers` names {', '.join(outside)}, which no declaration "
                   "can cover (only " + ", ".join(CI_OFF_COVERABLE)
                   + ": the states where CI is not running)")
    covers = sorted(set(covers), key=CI_OFF_COVERABLE.index)
    state = "expired" if review_by < today else "ruled-off"
    return (state, why.strip(), ruled, review_by, covers)


def _advisory_kinds(raw: object) -> dict[str, str]:
    """name -> kind for each advisory that declares a valid one. Read as the
    config SAYS it, like `_advisories`: a value that is not one of floor.py's
    two kinds is dropped here (floor.py is what refuses it, where the repo
    is), so the board never prints a label the rules do not know."""
    if not isinstance(raw, dict):
        return {}
    return {str(name): decl["kind"] for name, decl in raw.items()
            if isinstance(decl, dict) and decl.get("kind") in floor.DATE_KINDS}


def _scope_paths(raw: object) -> dict[str, list[str]]:
    """`scope` as declared, in either C1 spelling: name -> list of paths. The
    A1(b) object form carries a `why` too, which the board does not print — the
    🔎 line's job is to say where a check looks, and a repo that narrowed a
    boundary check is already the thing being pointed at."""
    if not isinstance(raw, dict):
        return {}
    out: dict[str, list[str]] = {}
    for name, value in raw.items():
        if isinstance(value, str):
            out[str(name)] = [value]
        elif isinstance(value, list):
            out[str(name)] = [str(v) for v in value]
        elif isinstance(value, dict):
            paths = value.get("paths")
            if isinstance(paths, str):
                out[str(name)] = [paths]
            elif isinstance(paths, list):
                out[str(name)] = [str(p) for p in paths]
    return out


def _flag_args(raw: object) -> dict[str, list[str]]:
    """`flags` as declared, in either spelling: name -> list of arguments. Same
    contract as `local` below — report what the config SAYS, never what floor.py
    would make of it, and stay readable against a malformed one. A bare string is
    accepted for the same reason floor.py accepts it.

    The object form carries a `why` too, which the board does not print, exactly
    as `_scope_paths` does not print `scope`'s: the 🔧 line's job is to say the
    check runs modified, and a repo that tuned a boundary check is already the
    thing being pointed at. Reading BOTH spellings is the load-bearing half —
    the reasoned form is the one EP1(b) pushes children towards, and a board
    that only understood the old one would go quiet exactly as the estate
    adopted the new one."""
    if not isinstance(raw, dict):
        return {}
    out: dict[str, list[str]] = {}
    for name, value in raw.items():
        if isinstance(value, str):
            out[str(name)] = [value]
        elif isinstance(value, list):
            out[str(name)] = [str(v) for v in value]
        elif isinstance(value, dict):
            args = value.get("args")
            if isinstance(args, str):
                out[str(name)] = [args]
            elif isinstance(args, list):
                out[str(name)] = [str(a) for a in args]
    return out


def _read_deferments(repo: Path, read) -> dict[str, dict]:
    """check name -> deferment summary, for each check whose ignore file(s) carry
    a `review-by` (or an unreadable one). Read through the same `read` as the
    rest of the row, so it is the working copy or the default branch exactly as
    the other facts are; an unreadable file reads as none, because this board
    reports and the scanner is what names its own unreadable file."""
    today = _today()
    out: dict[str, dict] = {}
    for name in sorted(allowmarker.DEFERMENT_FILES):
        summary = allowmarker.deferment_summary_for(
            name, lambda fn: read(repo, fn), today)
        if summary["dated"] or summary["malformed"]:
            out[name] = summary
    return out


def _read_declarations(repo: Path, read, state: str, detail: str) -> ChildFloor:
    """The `.atelier-floor.json` half of a row, shared by the child path and the
    parent path. Only how a repo's floor is WIRED differs between them; what it
    declares is the same file in the same format, and reading it twice in two
    places is how the two rows would come to disagree."""
    # A DICT, not a list — the C1 form. It was initialised as a bare list here
    # while every reader (`ChildFloor.advisory`, `render`) expects the mapping
    # `_advisories` produces, so a repo carrying NO `.atelier-floor.json` took
    # the board down with an AttributeError instead of rendering a row. Found
    # while applying FS1: every child on this estate happens to carry the file,
    # so the crash path was never walked.
    advisory: dict[str, tuple[str, str]] = {}
    advisory_kind: dict[str, str] = {}
    disabled: dict[str, str] = {}
    disabled_review_by: dict[str, str] = {}
    local: dict[str, str] = {}
    scope: dict[str, list[str]] = {}
    flags: dict[str, list[str]] = {}
    docs = ""
    visibility = ""
    ci_off: tuple[str, str, str, str, list[str]] = ("", "", "", "", [])
    raw = read(repo, CONFIG_PATH)
    if raw:
        try:
            # ONE seam for the whole document, and the SAME one floor.py uses
            # (C1F3 residue, found at the 2026-08-03 application). The strip
            # landed at the two ruled parse seams — floor.py's config ingest and
            # publishscan's — and this third one was missed: everything below
            # reads child-authored text off a repo this operator does not
            # control, and prints it straight to their terminal. An advisory
            # `why`, a disabled reason, a local check's description carrying
            # `\x1b[` can repaint, clear or spoof the rows around it, and this
            # board's whole job is to be believed about which repos are
            # guarded. The finding's own text said the class reaches "both
            # floor and board"; this is the board half.
            #
            # Applied to the PARSED document rather than the raw text so it
            # cannot corrupt JSON's own escapes, and BEFORE the readers below
            # so every one of them — including any added later — is covered
            # without remembering to be.
            cfg = floor.strip_controls(json.loads(raw))
            if not isinstance(cfg, dict):
                # A non-object config is malformed, and this tool reports
                # rather than blocks — floor.py is what refuses to scan on one,
                # where the repo is. Same landing as unparseable JSON.
                raise ValueError("not a JSON object")
            advisory = _advisories(cfg.get("advisory"))
            advisory_kind = _advisory_kinds(cfg.get("advisory"))
            scope = _scope_paths(cfg.get("scope"))
            flags = _flag_args(cfg.get("flags"))
            raw_docs = cfg.get("docs")
            docs = str(raw_docs) if isinstance(raw_docs, str) else ""
            seen = cfg.get("visibility")
            if seen is not None:
                visibility = seen if seen in floor.VISIBILITIES else "invalid"
            disabled, disabled_review_by = _disabled(cfg.get("disabled", {}) or {})
            # 320/1010. Read here, from the file every plane already fetches,
            # so a child with no workflow at all can still be read.
            ci_off = _ci_off(cfg.get(CI_OFF_KEY), _today())
            loc = cfg.get("local", {}) or {}
            if isinstance(loc, dict):
                # Report what the declaration SAYS, not what floor.py would make
                # of it. This tool reads text off a default branch and must stay
                # readable against a malformed config — floor.py is the thing
                # that blocks on one, and it runs where the repo is.
                local = {k: str((v or {}).get("why", "") if isinstance(v, dict) else "")
                         for k, v in loc.items()}
        except ValueError:
            detail += " (unreadable .atelier-floor.json)"

    deferments = _read_deferments(repo, read)
    return ChildFloor(name=repo.name, path=str(repo), state=state, detail=detail,
                      deferments=deferments,
                      hook=hook_state(repo), shim=shim_state(read, repo),
                      msg_hook=hook_state(repo, "commit-msg", MSG_HOOK_SAMPLE),
                      msg_shim=shim_state(read, repo, MSG_SHIM_PATH, MSG_HOOK_SAMPLE),
                      advisory=advisory, advisory_kind=advisory_kind,
                      disabled=disabled,
                      disabled_review_by=disabled_review_by, local=local,
                      scope=scope, flags=flags, docs=docs,
                      visibility=visibility,
                      ci_off=ci_off[0], ci_off_detail=ci_off[1],
                      ci_off_ruled=ci_off[2], ci_off_review_by=ci_off[3],
                      ci_off_covers=ci_off[4])


def read_run(child: Path, workflow: str) -> tuple[str, str, str]:
    """Gather the Actions facts for one repo and hand them to `classify_run`.

    Returns (state, detail, authority) — three, on every path. The annotation
    said two while every `return` handed back three (FS4); the callers were
    right and the type was wrong.

    All the I/O lives here so the decision stays pure and testable — the same
    split `classify` already uses. Three reads, and the tool is designed to work
    with only two of them authorised:

      actions/permissions  the repo-level Actions switch. Needs the
                           **Administration** permission, which is the
                           repo-SETTINGS permission — a large step up from
                           read-only content for one boolean. Treated as
                           optional on purpose: when it 403s we fall through to
                           the inferential signal (a floor that has never run)
                           rather than requiring a wider token estate-wide.
      actions/workflows    per-workflow state. Needs **Actions** (read).
      .../runs             the newest run on the default branch. Same.

    The default-branch head comes from the repo read, so a green run against an
    older commit reports as `behind` rather than as a pass."""
    slug = _slug(child)
    if not slug:
        return ("unknown", "no origin remote — nothing to ask GitHub about", "")

    perms = _gh_json(f"repos/{slug}/actions/permissions")
    enabled = perms.get("enabled") if isinstance(perms, dict) else None
    authority = "repo-switch" if isinstance(enabled, bool) else "inferred"

    repo = _gh_json(f"repos/{slug}")
    branch = repo.get("default_branch") if isinstance(repo, dict) else None
    head_sha = None
    if branch:
        commit = _gh_json(f"repos/{slug}/commits/{branch}")
        if isinstance(commit, dict) and isinstance(commit.get("sha"), str):
            head_sha = commit["sha"]

    listing = _gh_json(f"repos/{slug}/actions/workflows")
    wf_state = None
    if isinstance(listing, dict):
        want = f".github/workflows/{workflow}"
        wf_state = "missing"
        for w in listing.get("workflows", []):
            if w.get("path") == want:
                wf_state = w.get("state")
                break

    runs_readable = False
    latest = None
    q = f"repos/{slug}/actions/workflows/{workflow}/runs?per_page=1"
    if branch:
        q += f"&branch={branch}"
    got = _gh_json(q)
    if isinstance(got, dict) and "workflow_runs" in got:
        runs_readable = True
        runs = got.get("workflow_runs") or []
        latest = runs[0] if runs else None

    state, detail = classify_run(enabled, wf_state, latest, head_sha,
                                 runs_readable)
    return (state, detail, authority)


@dataclass
class Listing:
    """One account listing, and what it actually returned.

    Counted per listing rather than only after the union, because the union is
    where a partial answer stops being visible: a token that can see four public
    repos and no private ones produces a smaller, tidier board and, before FS1,
    said nothing at all about it."""
    endpoint: str
    sees: str
    count: int
    private_capable: bool


@dataclass
class Discovery:
    """The result of enumerating an account, WITH the authority behind it.

    `children`/`outsiders` are the answer; `listings`, `archived` and
    `unreadable` are how well the answer is known. The board declares run
    authority already (`repo-switch` vs `inferred`); this is the same
    declaration one level up, for discovery — the level at which a quiet
    partial answer is worst, because a repo nobody enumerated is reported as
    nothing at all rather than as a red."""
    children: list[tuple[str, str]] = field(default_factory=list)
    outsiders: list[str] = field(default_factory=list)
    # Repos whose CLAUDE.md read FAILED. Not outsiders — see FS1(b).
    unreadable: list[str] = field(default_factory=list)
    listings: list[Listing] = field(default_factory=list)
    archived: int = 0

    @property
    def private_blind(self) -> bool:
        """Did every private-capable listing come back empty? That is either a
        genuinely all-public account or a token that cannot see the estate, and
        the board cannot tell which — so it says so rather than rendering the
        smaller answer clean."""
        capable = [x for x in self.listings if x.private_capable]
        return bool(capable) and not any(x.count for x in capable)


# The two account listings, held as data so the footer can report which one
# answered and with what count. `users/{owner}/repos` sees PUBLIC repos only;
# `user/repos` is the one that can see private repos, and only for the
# authenticated account — so an empty answer from it is the signal that the
# token is looking at less than the estate.
ACCOUNT_LISTINGS = (
    ("users/{owner}/repos", "?per_page=100&type=owner",
     "public repos only", False),
    ("user/repos", "?per_page=100&affiliation=owner",
     "public + private, authenticated account", True),
)


def account_repos(owner: str) -> tuple[Discovery, dict[str, dict]]:
    """Every repo of `owner` the credential can see, by `full_name`, and the
    listings that answered (a `Discovery` with only `listings` filled). The one
    enumeration `discover_github` and `forge_unlisted` share: BOTH account
    endpoints, unioned, each counted, so a partial answer shows."""
    # BOTH endpoints, unioned. `users/{owner}/repos` returns PUBLIC repos only —
    # on this estate that is 4 of 20 — while `user/repos` sees private ones but
    # only for the authenticated account. Taking either alone silently
    # under-enumerates, and under-enumeration is this tool's cardinal failure:
    # the repos it cannot see are reported as nothing at all, not as a red.
    found = Discovery()
    seen: dict[str, dict] = {}
    for path, query, sees, private_capable in ACCOUNT_LISTINGS:
        endpoint = path.format(owner=owner)
        mine = [r for r in _gh_list(endpoint + query)
                if str(r.get("full_name", "")).split("/")[0].lower()
                == owner.lower()]
        found.listings.append(Listing(endpoint=endpoint, sees=sees,
                                      count=len(mine),
                                      private_capable=private_capable))
        for repo in mine:
            seen[repo["full_name"]] = repo
    return found, seen


def discover_github(owner: str) -> Discovery:
    """Enumerate the estate from GITHUB rather than from a directory listing.

    WHY THIS EXISTS. `--remote` reads each repo's CONTENT from GitHub, but
    discovery was still a walk of the directories beside this checkout — so the
    estate this tool could see was the estate that happened to be cloned on one
    laptop. Two consequences, and the second is why B1 needed it:

      - The tool's own documented blind spot: a repo that exists and was never
        cloned here is not reported as a red, it is not reported AT ALL. An
        absence that cannot raise its hand is the exact failure this board was
        built to end, and it had one of its own.
      - A scheduled run on a GitHub runner has NO local children, so the
        conformance check specified in roadmap B1 would have discovered nothing
        and exited 2. Fail-safe, but not a check.

    Returns a `Discovery`: children are (slug, CLAUDE.md text) for every repo
    carrying an atelier pin; outsiders are the account's other repo slugs,
    reported so a repo that never adopted the floor is visible as a choice
    rather than as silence; and `listings`/`archived`/`unreadable` carry the
    AUTHORITY behind all of it, so a partial answer cannot pass for a clean
    estate.

    THE TOKEN THIS EXPECTS. A credential granted **all repositories owned by the
    account** (read on metadata + contents + actions). A token scoped to a named
    list of repos cannot see repo 14: a new child would be missing from the
    account listing entirely, so the board would report it as nothing rather
    than as a red — the under-enumeration failure this instrument exists to
    prevent, reintroduced through its credential. The footer declares what the
    listings actually returned so a narrowed token shows up as a caveat instead
    of as a tidier board."""
    found, seen = account_repos(owner)
    if not seen:
        return found

    for repo in seen.values():
        if repo.get("archived"):
            # Counted, not just skipped: a decommissioned-but-still-pinned child
            # otherwise leaves the board with no line at all, on the board whose
            # doctrine is that absences raise their hands (FS3).
            found.archived += 1
            continue
        slug = repo.get("full_name")
        if not slug or slug.split("/")[-1] == "atelier":
            continue
        outcome, text = _read_remote_slug_result(slug, "CLAUDE.md")
        if outcome == READ_FAILED:
            # We do not know whether this repo is enrolled. Saying "no atelier
            # pin" here would be the tool's own posture inverted — a read we
            # could not make becoming a decision about scope (FS1(b)).
            found.unreadable.append(slug)
        elif pins.PIN_RE.search(text or ""):
            found.children.append((slug, text or ""))
        else:
            found.outsiders.append(slug)
    return found


def forge_unlisted(owner: str, known: set[str]) -> dict:
    """What the forge says about the repos a sweep's config leaves out
    (`320/1060`): the account's listing read once, each repo not in `known`
    (lower-case `owner/repo` slugs the caller already holds: the listed repos,
    and every checkout on disk) read for a pin or a stamped floor.

    Returns `state` (`checked`, or `unknown` with `why`: no listing came back, so
    nothing is claimed either way), `repos` (`slug` and `marks` of an unarchived
    non-fork repo that carries one), `unread` (slugs whose CLAUDE.md could not be
    read: neither in nor out), `flags` (`archived` and `fork` by lower-case slug
    for every repo listed, which lets a caller exempt an archived or forked
    checkout it found on disk), and `blind` (a private-capable listing came back
    empty, so private repos may be missing). Only a repo that is on the forge, not
    in `known`, unarchived and not a fork costs a read. Read-only."""
    found, seen = account_repos(owner)
    out: dict = {"owner": owner, "state": "checked", "why": "", "repos": [], "unread": [], "flags": {},
                 "blind": found.private_blind}
    if not seen:
        out["state"] = "unknown"
        out["why"] = (f"the forge listing for {owner} came back empty (no `gh`, not signed in, no network, "
                      "or no access)")
        return out
    for slug, repo in sorted(seen.items(), key=lambda kv: kv[0].lower()):
        out["flags"][slug.lower()] = {"archived": bool(repo.get("archived")), "fork": bool(repo.get("fork"))}
        if repo.get("archived") or repo.get("fork") or slug.lower() in known or slug.split("/")[-1] == "atelier":
            continue
        outcome, text = _read_remote_slug_result(slug, "CLAUDE.md")
        if outcome == READ_FAILED:
            out["unread"].append(slug)
            continue
        marks = pins.adoption_marks(text) if outcome == READ_OK else []
        if marks:
            out["repos"].append({"slug": slug, "marks": marks})
    return out


def stub_checkout(root: Path, slug: str, claude_md: str) -> Path:
    """A minimal local repo standing in for a remotely-discovered child.

    Everything downstream of discovery is path-shaped — it asks a directory for
    its origin remote and then reads the ANSWERS from GitHub. Rather than thread
    a second repo representation through all of it, a discovered child is
    materialised as a stub carrying exactly two facts that came from GitHub: its
    origin URL and its CLAUDE.md. No content claim is ever read from the stub;
    `--from-github` forces the remote plane, so every reported fact still comes
    from the default branch. The one column that genuinely cannot survive this
    is the local hook, and it is reported as unavailable rather than as absent —
    a stub has no hook, and calling that a finding would be a false red on every
    row."""
    d = root / slug.split("/")[-1]
    d.mkdir(parents=True, exist_ok=True)
    quiet = {"capture_output": True, "check": False,
             "env": filewalk.other_repo_env()}
    subprocess.run(["git", "-C", str(d), "init", "-q"], **quiet)
    subprocess.run(["git", "-C", str(d), "remote", "add", "origin",
                    f"https://github.com/{slug}.git"], **quiet)
    (d / "CLAUDE.md").write_text(claude_md, encoding="utf-8")
    return d


def unreadable_row(slug: str, status: bool = False) -> ChildFloor:
    """A repo whose CLAUDE.md we could not read, as a board row (FS1(b)).

    `unknown` on both questions, deliberately. We do not know whether it is an
    atelier child, so we cannot say it is unenrolled; we cannot read its floor,
    so we certainly cannot say it is green. `ok` is False, which means `--check`
    exits 1 on it — an estate we could not verify is never reported green, and
    the alternative is the confident wrong claim this finding is about."""
    row = ChildFloor(
        name=slug, path="", state="unknown",
        detail="could not read this repo's CLAUDE.md (403, rate limit or "
               "transient error) — enrolment UNKNOWN, not absent",
        hook="n/a", shim="unknown", msg_hook="n/a", msg_shim="unknown")
    if status:
        row.run = "unknown"
        row.run_detail = ("not read — discovery could not reach this repo, so "
                          "nothing was asked of its Actions")
    return row


def _floor_unread(child: Path) -> bool:
    """Did the default branch's `floor.yml` fail to read, rather than not exist?"""
    slug = _slug(child)
    return slug is None or _read_remote_slug_result(slug, FLOOR_PATH)[0] == READ_FAILED


def evaluate(child: Path, remote: bool, status: bool = False) -> ChildFloor:
    read = _read_remote if remote else _read_local
    state, detail = classify(read(child, FLOOR_PATH))
    info = _read_declarations(child, read, state, detail)
    info.workflow = "floor.yml"
    if remote and state == "absent" and info.ci_off == "ruled-off" and _floor_unread(child):
        # The one row where "absent" can be excused, so a read that failed must
        # not pass for it (160/2050 CO3). Every other row is red either way.
        info.state, info.detail = "unknown", "could not read this repo's floor.yml"
    if status:
        info.run, info.run_detail, info.run_authority = \
            read_run(child, info.workflow)
    return info


ICON = {"wired": "✅", "pinned": "📌", "vendored": "🛑", "absent": "🛑",
        "unknown": "⚠️"}
HOOK_ICON = {"tracked": "✅", "installed": "✅", "legacy": "⚠️", "none": "❌",
             "unknown": "⚠️", HOOK_REWORDED: "📝", HOOK_DRIFTED: "⚠️",
             # --from-github: there is no working copy to ask, and saying so is
             # not the same as saying the hook is missing.
             "n/a": "—"}
# The tracked shim, unlike the installed hook, is a fact about the REPO — so on
# --remote these icons carry an estate-wide claim, not a machine-local one.
SHIM_ICON = {"current": "✅", "legacy": "⚠️", "absent": "❌", "unknown": "⚠️",
             HOOK_REWORDED: "📝", HOOK_DRIFTED: "⚠️"}
# The commit-message hook (320/810) is reported and never red, so the icons that
# mean "missing" are amber here: a ❌ beside a row that fails nothing would read
# as a verdict this tool does not give.
MSG_SHIM_ICON = {**SHIM_ICON, "absent": "⚠️"}
MSG_HOOK_ICON = {**HOOK_ICON, "none": "⚠️"}
# Only `passing` is green. `behind` and `no-result` are amber because something
# ran; everything else is a red, including `unknown` — see ChildFloor.green.
RUN_ICON = {"passing": "✅", "failing": "🛑", "actions-off": "🛑",
            "no-runs": "🛑", "unregistered": "🛑", "behind": "⚠️",
            "no-result": "⚠️", "running": "⏳", "unknown": "⚠️"}
# The parent-row boundary check (115/180). `unknown` is amber, not red, in
# THIS icon only because it sits beside `red`'s own 🛑 on the same line and
# the two must stay visually distinct — `main()`'s exit code still treats
# unknown as a failure under --check, same as everywhere else in this tool.
BOUNDARY_ICON = {"green": "✅", "red": "🛑", "unknown": "⚠️"}
# 320/1010: a row a valid `ci-off` declaration covers. Not ✅ — the floor is
# still not running — and not 🛑, because the principal ruled it so.
RULED_OFF_ICON = "⏸️"


def _cut(text: str, limit: int = 300) -> str:
    """Child-written text for one board line, cut with its length named."""
    return text if len(text) <= limit else f"{text[:limit]}… ({len(text)} characters)"


def _ci_off_line(i: ChildFloor, today: str) -> str:
    """The board line for a row's `ci-off` declaration (320/1010), or "" when
    it declares none. Says, every time, whether the declaration is covering
    anything, so a declaration that has stopped counting is never quiet."""
    if not i.ci_off:
        return ""
    dates = f"ruled {i.ci_off_ruled}, review by {i.ci_off_review_by}"
    if i.is_parent:
        return ("🟡 ci-off on the parent is ignored — the repo that ships the "
                "floor is never ruled off its own board")
    # A declaration that counts for nothing is red only where the row is, so the
    # mark and the exit status agree (160/2050 CO4).
    mark = "🔴" if i.red_states else "🟡"
    why = _cut(i.ci_off_detail)
    if i.ci_off == "invalid":
        return (f"{mark} ci-off declaration INVALID — {why}; it "
                "covers nothing, so this row reads as it would without one")
    if i.ci_off == "expired":
        then = ("red again until it is re-ruled" if i.red_states else
                "nothing on this row is red, so remove it or have it re-ruled")
        return (f"{mark} ci-off EXPIRED {i.ci_off_review_by} "
                f"({_days_over(i.ci_off_review_by, today)}) — the ruling of "
                f"{i.ci_off_ruled} is due for review; {then} — {why}")
    covers = ", ".join(i.ci_off_covers)
    uncovered = [s for s in i.red_states if s not in i.ci_off_covers]
    if uncovered:
        then = ("a declaration covers only " + ", ".join(CI_OFF_COVERABLE)
                if any(s not in CI_OFF_COVERABLE for s in uncovered) else
                "add it to `covers` only if the ruling says so")
        return (f"🔴 ci-off ({dates}) covers {covers}, not "
                f"{', '.join(uncovered)} — {then}")
    if i.ruled_off:
        return (f"{RULED_OFF_ICON} ci-off: DECLARED RULED OFF ({dates}), covers "
                f"{covers} — it cites: {why}")
    if i.run == "passing":
        return (f"🟡 ci-off declared ({dates}) but the floor ran and passed — "
                "nothing is off; remove the declaration")
    return f"{RULED_OFF_ICON} ci-off declared ({dates}), covers {covers}"


def _msg_count_line(infos: list[ChildFloor]) -> str:
    """One line counting the commit-message hook across the rows, every run, so
    a zero is printed rather than implied. `present` is a file that routes
    through the registry (`current`, `reworded` or `drifted`); `local` is the
    per-clone hook, counted only where it was read (`n/a` rows are left out and
    said so, as they are not a finding)."""
    n = len(infos)
    present = sum(i.msg_shim in (HOOK_CURRENT, HOOK_REWORDED, HOOK_DRIFTED) for i in infos)
    current = sum(i.msg_shim == HOOK_CURRENT for i in infos)
    read = [i for i in infos if i.msg_hook != "n/a"]
    local = sum(i.msg_hook in ("tracked", "installed", HOOK_REWORDED, HOOK_DRIFTED)
                for i in read)
    return (f"  Commit-message hook (reported, never red): tracked file present "
            f"{present} of {n} ({current} the sample); local hook installed "
            f"{local} of {len(read)} read ({n - len(read)} not read)")


def render(infos: list[ChildFloor], remote: bool, status: bool = False,
           discovery: Discovery | None = None) -> str:
    plane = "GitHub default branches" if remote else "local working copies"
    heading = "estate conformance" + (" + compliance" if status else "")
    lines = [f"atelier floor — {heading}  ({plane})", ""]
    width = max((len(i.name) for i in infos), default=10)
    # Parent first, then failures, then the rest — the two rows a reader needs
    # before the ones that are fine.
    # With --status the sort leads on `green`, not `ok`: a wired repo whose
    # floor is red is now one of the rows a reader needs first, and sorting it
    # among the healthy ones would re-hide exactly what --status exists to show.
    for i in sorted(infos, key=lambda x: (not x.is_parent,
                                          x.green if status else x.ok,
                                          x.name.lower())):
        icon = (RULED_OFF_ICON if not i.ok and i.ruled_off
                else ICON.get(i.state, '?'))
        lines.append(f"  {icon} {i.name:<{width}}  "
                     f"{i.state:<9} {SHIM_ICON.get(i.shim, '?')} shim:{i.shim:<8} "
                     f"{HOOK_ICON.get(i.hook, '?')} hook:{i.hook:<9} "
                     f"{i.detail}")
        if status:
            # Its own line, not another column: the run detail is a sentence
            # (which commit, which conclusion) and the row is already at width.
            if i.ruled_off and i.run in i.ci_off_covers:
                # The raw state stays on the line in brackets: the board says
                # what GitHub reports and why it is not red, never one alone.
                lines.append(f"      {RULED_OFF_ICON} run:{'ruled-off':<12} "
                             f"({i.run}) {i.run_detail}")
            else:
                lines.append(f"      {RUN_ICON.get(i.run, '?')} "
                             f"run:{i.run:<12} {i.run_detail}")
        # The commit-message hook (320/810), on its own line so the row above
        # keeps its columns. Printed for every row, "n/a" and "unknown" included:
        # a field that only appears when it is bad cannot be compared run to run.
        lines.append(f"      {MSG_SHIM_ICON.get(i.msg_shim, '?')} "
                     f"msg-shim:{i.msg_shim:<8} "
                     f"{MSG_HOOK_ICON.get(i.msg_hook, '?')} "
                     f"msg-hook:{i.msg_hook}")
        # The parent's own branch-boundary check (115/180, AP1) — never set
        # for a child, and blank ("") whenever no plane this run asked for
        # reads GitHub. Its own line for the same reason `run:` is: the
        # detail is a sentence and the row is already at width.
        if i.is_parent and i.boundary:
            lines.append(f"      {BOUNDARY_ICON.get(i.boundary, '?')} "
                         f"boundary:{i.boundary:<8} {i.boundary_detail}")
        # The C1 line. An advisory is tracked debt, so the board shows the debt:
        # why it was taken on and when it was due. A passed date goes 🔴 and
        # says how long it has been standing — the board is the whole forcing
        # function here, deliberately, because nothing blocks on a review date
        # (ruled 2026-07-28). An unmigrated bare-list declaration is 🟡: it
        # cannot state a reason at all, which is the thing being fixed.
        today = _today()
        ci_off_line = _ci_off_line(i, today)
        if ci_off_line:
            lines.append(f"      {ci_off_line}")
        for name, (why, review_by) in sorted(i.advisory.items()):
            if not review_by:
                lines.append(
                    f"      🟡 {name} advisory — no reason or review date "
                    "(pre-C1 declaration, migrate it)")
            elif review_by < today:
                lines.append(
                    f"      🔴 {name} advisory EXPIRED {review_by} "
                    f"({_days_over(review_by, today)}) — {why}")
            else:
                lines.append(
                    f"      ⚠️  {name} advisory until {review_by} — {why}")
            # An advisory on a check the floor is closing the report-only form
            # of (160/790 HX1): the date it stops working, so the board says
            # what will turn red and when, before the day.
            barred = floor.ADVISORY_BARRED_FROM.get(name)
            if barred is not None:
                lines.append(
                    f"         🔴 {name} advisory barred from "
                    f"{barred.isoformat()} — the floor blocks this repo "
                    "from then unless the declaration is removed")
            # The date's kind, beside the date (160/450). Unlabelled is said
            # aloud rather than left blank, because blank reads as "no one
            # asked" and the rule is that it reads as a mandate until asked.
            if review_by:
                kind = i.advisory_kind.get(name)
                lines.append(
                    f"         {kind} date" if kind else
                    "         date kind not recorded — reads as a mandate "
                    "until the principal says")
        for name, why in i.disabled.items():
            # 320/800: a disabled check carries an end date like an advisory,
            # shown in the same style. Warn-first: the board reports, nothing
            # blocks on it (the floor's exit status is untouched).
            by = i.disabled_review_by.get(name, "")
            why = why or "no reason stated"
            if by and not _real_date(by):
                lines.append(
                    f"      🔴 {name} disabled, review-by unreadable: {by!r} "
                    f"(the floor refuses this config) — {why}")
            elif not by:
                lines.append(
                    f"      🟡 {name} disabled — no end date (a disabled "
                    f"check carries a review-by date, 020/170) — {why}")
            elif by < today:
                lines.append(
                    f"      🔴 {name} disabled EXPIRED {by} "
                    f"({_days_over(by, today)}) — {why}")
            else:
                lines.append(f"      ⏭  {name} disabled until {by} — {why}")
            # The full-off lane of the same bar (160/340): same date, same
            # line, so the board says what will turn red before the day.
            barred = floor.DISABLED_BARRED_FROM.get(name)
            if barred is not None:
                lines.append(
                    f"         🔴 {name} disabled barred from "
                    f"{barred.isoformat()} — the floor blocks this repo "
                    "from then unless the entry is removed")
        # 110/060 part 2: the dated deferments in a check's ignore file(s), shown
        # as an advisory's date is. A lapsed or unreadable one is 🟡 and says
        # how long the oldest has stood; a live one is ⚠️ with the soonest date.
        # Warn-only: red is a later slice's, and nothing here moves an exit.
        for name, d in sorted(i.deferments.items()):
            problem = allowmarker.deferment_problem(d, name)
            if problem:
                lines.append(f"      {problem}")
            else:
                lines.append(
                    f"      ⚠️  {name} deferments: {d['dated']} dated, "
                    f"next review-by {d['next_review_by']}")
        for name, why in i.local.items():
            lines.append(f"      ➕ {name} local — {why or 'no reason declared'}")
        # Cover reductions, printed beside the removals. `scope` is what a check
        # READS and `flags` is how it RUNS; either can shrink a boundary check
        # to a subtree, or to nothing, without ever appearing as `disabled`.
        for name, paths in i.scope.items():
            lines.append(f"      🔎 {name} scoped to {', '.join(paths)} — "
                         "reads nothing outside this")
        for name, argv in i.flags.items():
            lines.append(f"      🔧 {name} flags {' '.join(argv)} — "
                         "check runs modified")
        lines.append(
            f"      🏷️  declares itself {i.visibility}"
            if i.visibility in floor.VISIBILITIES else
            "      🟡 visibility not declared — its CI cannot compare it with "
            "GitHub" if not i.visibility else
            "      🟡 visibility declared as something other than "
            + " or ".join(floor.VISIBILITIES))
        if i.docs and i.docs != DEFAULT_DOCS:
            lines.append(f"      📁 records tree is {i.docs}, not "
                         f"{DEFAULT_DOCS} — every docs-scoped check follows it")

    bad = [i for i in infos if not i.ok and not i.ruled_off]
    # 320/1010: not wired, by the principal's dated ruling. Kept out of `bad`
    # so they do not red the summary, and named below so they are not hidden.
    ruled_unwired = [i for i in infos if not i.ok and i.ruled_off]
    lines.append("")
    if bad:
        lines.append(f"  {len(bad)} of {len(infos)} repo(s) are NOT running "
                     "atelier's floor:")
        for i in bad:
            lines.append(f"    - {i.name}: {i.detail}")
        lines.append("")
        lines.append("  Wire one with the thin caller in "
                     "docs/build/templates/workflows/floor.yml")
        if any(i.is_parent for i in bad):
            # Worth its own line: the parent's remedy is not a caller, so the
            # advice above does not fit it, and a parent that ships a floor it
            # does not run is the failure with the widest reach.
            lines.append("  The PARENT's remedy is different: it runs the floor "
                         "it ships, so its own")
            lines.append("  workflow needs `python3 tools/floor.py --plane ci "
                         "--root .`")
    elif ruled_unwired:
        kids = sum(1 for i in infos if not i.is_parent)
        lines.append(f"  {kids - len(ruled_unwired)} of {kids} children call "
                     f"atelier's floor ✓  (and the parent runs it); "
                     f"{len(ruled_unwired)} ruled off, listed below")
    else:
        kids = sum(1 for i in infos if not i.is_parent)
        lines.append(f"  all {kids} children call atelier's floor ✓  "
                     "(and the parent runs it)")

    if status:
        # Reported SEPARATELY from conformance, never folded into it. They are
        # two questions — "does this repo call the floor" and "is that floor
        # green" — and the roadmap item exists because one board answered only
        # the first while reading like it answered both.
        # Filtered on WIRED-ness, not on every row (FS2). `unproven` used to run
        # over all of them, so a repo with no floor at all — run `unregistered`
        # — was counted under "are wired but NOT PROVEN GREEN". The sentence
        # built to be read first misdescribed exactly the worst rows; those rows
        # are named in the conformance block above, which is where they belong.
        wired = [i for i in infos if i.ok]
        unproven = [i for i in wired if i.run != "passing" and not i.ruled_off]
        ruled_runs = [i for i in wired if i.run != "passing" and i.ruled_off]
        lines.append("")
        if unproven:
            lines.append(f"  {len(unproven)} of {len(wired)} WIRED repo(s) are "
                         "NOT PROVEN GREEN:")
            for i in unproven:
                lines.append(f"    - {i.name}: {i.run} — {i.run_detail}")
        elif ruled_runs:
            lines.append(f"  {len(wired) - len(ruled_runs)} of {len(wired)} "
                         "wired floor(s) are GREEN on their default branches ✓; "
                         f"{len(ruled_runs)} ruled off, listed below")
        elif wired:
            lines.append(f"  all {len(wired)} wired floor(s) are GREEN on their "
                         "default branches ✓")
        if bad:
            # So the wired-only denominator can never read as the whole estate.
            lines.append(f"  ({len(bad)} repo(s) are not wired at all — no floor "
                         "to prove either way; listed above.)")

    # 320/1010: every row a ruling takes out of the red, in one place, with
    # both dates. Non-red is not the same as fine, so they are never folded
    # into a ✓ line without being named.
    ruled = [i for i in infos if i.ruled_off]
    if ruled:
        lines.append("")
        lines.append(f"  {RULED_OFF_ICON}  {len(ruled)} repo(s) DECLARED RULED OFF — "
                     "CI is not running, and each repo's own file says the")
        lines.append("     principal ruled it (not checked here); not red until "
                     "the review date, then red again:")
        for i in ruled:
            lines.append(f"    - {i.name}: {', '.join(i.red_states)} — ruled "
                         f"{i.ci_off_ruled}, review by {i.ci_off_review_by}")

    if status:
        # The honesty line. Without it, "no repo has Actions disabled" reads as
        # a checked fact when it may be an unasked question.
        inferred = [i.name for i in infos if i.run_authority == "inferred"]
        if inferred:
            lines.append("")
            lines.append(f"  ⚠️  Actions-off was INFERRED (not read) for "
                         f"{len(inferred)} repo(s): the token cannot read the "
                         "repo-level")
            lines.append("     Actions switch, which needs the Administration "
                         "permission. A floor that has never")
            lines.append("     run still shows as a red here, so the blind spot "
                         "is covered — but by inference.")

    # WHERE THIS BOARD'S ESTATE LIST CAME FROM, and how well it is known. The
    # run column has declared its authority since B3; discovery did not, and
    # that is the same defect one level up (FS1(a)): a token that sees
    # some-but-not-all repos renders a SMALLER, CLEANER board — fewer rows,
    # fewer reds — with nothing saying so. The empty-estate guard only fires
    # when zero children are found, which is the one case that already stops.
    if discovery is not None:
        lines.append("")
        lines.append("  Discovery authority — which listings answered, and with "
                     "how many repos:")
        for entry in discovery.listings:
            lines.append(f"    · {entry.endpoint} ({entry.sees}): "
                         f"{entry.count} repo(s)")
        # Both counts print even at ZERO. They are known zeros, not unknowns,
        # and a fixed field set is what makes two runs comparable — a line that
        # appears only when it is non-zero has to be NOTICED to be read.
        # FS3: skipping archived repos is a decision, and a decision gets a
        # line; a decommissioned-but-still-pinned child otherwise just vanishes.
        lines.append(f"    · {discovery.archived} archived repo(s) skipped — "
                     "not asked for a floor")
        lines.append(f"    · {len(discovery.unreadable)} repo(s) unreadable — "
                     "a failed read is an unknown row, never an outsider")
        if discovery.private_blind:
            lines.append("  ⚠️  the PRIVATE-CAPABLE listing returned NOTHING. "
                         "Either this account is")
            lines.append("     all-public, or this token cannot see the estate "
                         "— and this board cannot")
            lines.append("     tell which. A partial estate renders as a "
                         "smaller, cleaner board, which is")
            lines.append("     the failure this tool exists to prevent. The "
                         "token must be granted ALL")
            lines.append("     repositories owned by the account, not a named "
                         "list: a list cannot see repo 14.")

    # The personal-data half of leakscan, reported as what it actually is: a
    # fact about THIS MACHINE, not about any repo. A per-child column would have
    # been the wrong shape — the term list lives in ~/.claude/, outside every
    # repo, so it is identical for all of them and belongs on the board once.
    # Under --remote the child rows describe GitHub's default branches while
    # this line still describes the machine you are standing on; the wording
    # says so rather than leaving a reader to infer it.
    present, terms_detail = terms_state()
    lines.append("")
    if present:
        lines.append(f"  ✅ personal-data term list: {terms_detail}")
        lines.append("     hook-plane leakscan has full cover on this machine.")
    else:
        lines.append(f"  ❌ personal-data term list: {terms_detail}")
        lines.append("     Every repo's hook-plane leakscan BLOCKS until one "
                     "exists — leakscan refuses to")
        lines.append("     report a structural-only scan as a pass. Copy "
                     "tools/leakscan-terms.example.txt")
        lines.append(f"     to {leakscan.DEFAULT_LOCAL_TERMS} and fill it in.")

    shimless = [i.name for i in infos if i.shim in ("absent", "legacy")]
    if shimless:
        lines.append("")
        lines.append(f"  Tracked shim missing or stale ({plane} — travels with a "
                     "clone): " + ", ".join(shimless))

    # Drift from the sample: shown, never red. Code drift and comments-only
    # drift are different facts, so they are different lines.
    for word, what in ((HOOK_DRIFTED, "a line of code differs from tools/pre-commit.sample"),
                       (HOOK_REWORDED, "the code is the sample's, comments or blank lines differ")):
        shimmed = [i.name for i in infos if i.shim == word]
        if shimmed:
            lines.append("")
            lines.append(f"  Tracked shim {word} ({what}; compared as at its pin): "
                         + ", ".join(shimmed))
        hooked = [i.name for i in infos if i.hook == word]
        if hooked:
            lines.append("")
            lines.append(f"  Local hook {word} ({what}; this machine only): "
                         + ", ".join(hooked))

    hookless = [i.name for i in infos if i.hook in ("none", "legacy")]
    if hookless:
        lines.append("")
        lines.append("  Local hook gaps (this machine only — core.hooksPath never "
                     "travels): " + ", ".join(hookless))

    # The commit-message hook (320/810): drift lines, gap lines and one count
    # line, none of them red. The count line prints every run, zeros included.
    for word, what in ((HOOK_DRIFTED, "a line of code differs from tools/commit-msg.sample"),
                       (HOOK_REWORDED, "the code is the sample's, comments or blank lines differ")):
        shimmed = [i.name for i in infos if i.msg_shim == word]
        if shimmed:
            lines.append("")
            lines.append(f"  Commit-message shim {word} ({what}; compared as at its pin): "
                         + ", ".join(shimmed))
        hooked = [i.name for i in infos if i.msg_hook == word]
        if hooked:
            lines.append("")
            lines.append(f"  Commit-message local hook {word} ({what}; this machine only): "
                         + ", ".join(hooked))
    msg_shimless = [i.name for i in infos if i.msg_shim in ("absent", "legacy")]
    if msg_shimless:
        lines.append("")
        lines.append(f"  Commit-message shim missing or stale ({plane}; reported, "
                     "never red): " + ", ".join(msg_shimless))
    msg_hookless = [i.name for i in infos if i.msg_hook in ("none", "legacy")]
    if msg_hookless:
        lines.append("")
        lines.append("  Commit-message local hook gaps (this machine only; reported, "
                     "never red): " + ", ".join(msg_hookless))
    lines.append("")
    lines.append(_msg_count_line(infos))

    # 115/120: one line, for the registry every repo floats on. Reported, and
    # read from this checkout's floor.py, so it carries no per-repo cost.
    lines.append("")
    tools = Path(floor.__file__).resolve().parent
    lines.append("  " + floor.declarations_line(
        floor.declarations_report(floor.Config(), tools, tools.parent)))
    return "\n".join(lines)


def _selftest() -> int:
    fails: list[str] = []

    def check(label: str, got: str, want: str) -> None:
        if got != want:
            fails.append(f"{label}: expected {want}, got {got}")

    thin = (
        "name: floor\n"
        "# this header mentions secretscan.py deliberately, in prose\n"
        "jobs:\n  floor:\n"
        "    uses: mike548141/atelier/.github/workflows/floor.yml@main\n"
    )
    check("thin caller", classify(thin)[0], "wired")

    pinned = thin.replace("@main", "@a1b2c3d4")
    check("pinned caller", classify(pinned)[0], "pinned")

    # An adopter pointing at their own fork is still wired — the doctrine
    # travels even when the account does not.
    check("forked owner", classify(thin.replace("mike548141", "someone-else"))[0],
          "wired")

    vendored = (
        "name: floor\njobs:\n  floor:\n    steps:\n"
        "      - run: python3 atelier/tools/secretscan.py --root repo repo\n"
    )
    check("vendored copy", classify(vendored)[0], "vendored")

    # The crux: a comment naming a scanner must NOT read as a vendored copy,
    # or every correctly-wired child reports as broken.
    commented = "# - run: python3 atelier/tools/sizescan.py\n" + thin
    check("commented scanner", classify(commented)[0], "wired")

    check("absent floor", classify(None)[0], "absent")
    check("unrecognised floor", classify("name: floor\njobs:\n  x:\n    steps: []\n")[0],
          "unknown")

    # --status: every branch of the run classifier, offline. The three that
    # matter most are the ones a board would previously have shown as green —
    # Actions switched off, a floor that never ran, and a green run against a
    # commit that is no longer the head.
    def run(enabled=True, wf="active", latest=None, head=None, readable=True):
        return classify_run(enabled, wf, latest, head, readable)

    def completed(conclusion, sha="aaaa1111"):
        return {"status": "completed", "conclusion": conclusion, "head_sha": sha}

    check("actions off (repo)", run(enabled=False)[0], "actions-off")
    check("actions off (workflow)", run(wf="disabled_manually")[0], "actions-off")
    check("auto-disabled", run(wf="disabled_inactivity")[0], "actions-off")
    check("never ran", run(latest=None)[0], "no-runs")
    check("no such workflow", run(wf="missing")[0], "unregistered")
    check("nothing readable", run(enabled=None, wf=None, readable=False)[0],
          "unknown")
    check("green", run(latest=completed("success"), head="aaaa1111")[0],
          "passing")
    check("red", run(latest=completed("failure"))[0], "failing")
    check("timed out", run(latest=completed("timed_out"))[0], "failing")
    check("cancelled", run(latest=completed("cancelled"))[0], "no-result")
    check("in flight", run(latest={"status": "in_progress"})[0], "running")
    # The subtle one: a SUCCESS conclusion that proves nothing about the code
    # sitting on the branch today.
    check("green but behind",
          run(latest=completed("success", "aaaa1111"), head="bbbb2222")[0],
          "behind")
    # ...and its mirror: no head read means no staleness claim, not a false one.
    check("green, head unknown",
          run(latest=completed("success"), head=None)[0], "passing")

    # The fail-safe contract `--check --status` rests on: only `passing` is
    # green, and `unknown` must never slip through as one.
    for state in ("failing", "actions-off", "no-runs", "unregistered",
                  "behind", "no-result", "running", "unknown"):
        info = ChildFloor(name="x", path="/x", state="wired", detail="",
                          run=state)
        check(f"green({state})", str(info.green), "False")
    check("green(passing)",
          str(ChildFloor(name="x", path="/x", state="wired", detail="",
                         run="passing").green), "True")
    # A repo that is not even wired is never green, whatever its runs say.
    check("green(unwired+passing)",
          str(ChildFloor(name="x", path="/x", state="absent", detail="",
                         run="passing").green), "False")
    # The `""` sentinel: --status was not asked for, so the run column cannot
    # speak and `green` collapses to `ok`. That collapse IS the --check
    # compatibility contract, and it was documented at the field and pinned by
    # nothing (FS5) — so both directions are pinned here.
    check("green(no --status, wired)",
          str(ChildFloor(name="x", path="/x", state="wired", detail="",
                         run="").green), "True")
    check("green(no --status, unwired)",
          str(ChildFloor(name="x", path="/x", state="absent", detail="",
                         run="").green), "False")

    # Discovery authority (FS1). A private-capable listing that returned nothing
    # is a caveat, not a clean estate; and a repo we could not read is a red row
    # rather than a scope decision.
    def listing(count, private_capable):
        return Listing(endpoint="e", sees="s", count=count,
                       private_capable=private_capable)

    check("private-blind token",
          str(Discovery(listings=[listing(4, False),
                                  listing(0, True)]).private_blind), "True")
    check("private listing answered",
          str(Discovery(listings=[listing(4, False),
                                  listing(20, True)]).private_blind), "False")
    check("no listings makes no claim",
          str(Discovery().private_blind), "False")
    check("unreadable child is not ok",
          str(unreadable_row("o/r").ok), "False")
    check("unreadable child is not green",
          str(unreadable_row("o/r", status=True).green), "False")

    # The parent-row boundary check (115/180, AP1). Pure, offline, canned
    # JSON in place of a live `gh api` call — the network never enters a unit
    # test or this selftest.
    check("boundary: all present",
          classify_boundary([{"type": "deletion"}, {"type": "non_fast_forward"},
                             {"type": "required_signatures"}])[0], "green")
    check("boundary: deletion missing",
          classify_boundary([{"type": "non_fast_forward"},
                             {"type": "required_signatures"}])[0], "red")
    check("boundary: non_fast_forward missing",
          classify_boundary([{"type": "deletion"},
                             {"type": "required_signatures"}])[0], "red")
    check("boundary: api error",
          classify_boundary(None)[0], "unknown")
    check("boundary: malformed (not a list)",
          classify_boundary({"type": "deletion"})[0], "unknown")
    # required_signatures is informational ONLY — its absence must never red
    # this row on its own; only the ruled control (deletion +
    # non_fast_forward) does. Required-PR protection was declined informed,
    # so it is never checked for at all.
    check("boundary: green without required_signatures",
          classify_boundary([{"type": "deletion"},
                             {"type": "non_fast_forward"}])[0], "green")
    check("boundary: signature presence noted, not required",
          str("present" in classify_boundary(
              [{"type": "deletion"}, {"type": "non_fast_forward"},
               {"type": "required_signatures"}])[1]), "True")

    # Deliberately kept OUT of ok/green (see ChildFloor.boundary) — pinned in
    # both directions so a future change to `ok` cannot silently start
    # reading a field it was never meant to.
    check("boundary red does not move ok",
          str(ChildFloor(name="atelier (parent)", path="/a", state="wired",
                         detail="", is_parent=True, boundary="red",
                         boundary_detail="x").ok), "True")
    check("boundary on a non-parent row is inert",
          str(ChildFloor(name="child", path="/c", state="wired", detail="",
                         boundary="red", boundary_detail="x").ok), "True")

    # A ruled CI-off (320/1010), both ways: a valid, in-date declaration holds
    # a not-running row; nothing else does, and nothing makes a failing run
    # hold.
    decl = {"why": "ruled off", "ruled": "2026-01-01",
            "review-by": "2026-06-01", "covers": ["actions-off"]}

    def ruled_row(raw, run="actions-off", today="2026-03-01"):
        st, det, r, rb, cov = _ci_off(raw, today)
        return ChildFloor(name="x", path="/x", state="wired", detail="",
                          run=run, ci_off=st, ci_off_detail=det,
                          ci_off_ruled=r, ci_off_review_by=rb,
                          ci_off_covers=cov)

    check("ci-off holds", str(ruled_row(decl).holds(True)), "True")
    check("ci-off is never green", str(ruled_row(decl).green), "False")
    check("no ci-off stays red", str(ruled_row(None).holds(True)), "False")
    check("expired ci-off is red",
          str(ruled_row(decl, today="2026-06-02").holds(True)), "False")
    check("ci-off never covers failing",
          str(ruled_row({**decl, "covers": ["actions-off"]},
                        run="failing").holds(True)), "False")
    check("ci-off cannot name failing",
          _ci_off({**decl, "covers": ["failing"]}, "2026-03-01")[0], "invalid")

    for f in fails:
        print(f"floorfleet selftest FAIL: {f}", file=sys.stderr)
    print(f"floorfleet selftest: {'FAILED' if fails else 'ok'} "
          f"({len(fails)} failure(s))")
    return 1 if fails else 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="floorfleet",
                                description=__doc__.split("\n")[0])
    p.add_argument("--atelier", help="path to atelier (default: this checkout)")
    p.add_argument("--root", action="append",
                   help="search root for discovery (repeatable; default: "
                        "ATELIER_ESTATE_ROOT or git config hooks.atelierEstateRoot, "
                        "else atelier's parent dir)")
    p.add_argument("--child", action="append", help="report only this child path")
    p.add_argument("--remote", action="store_true",
                   help="read each repo's default branch from GitHub via gh")
    p.add_argument("--from-github", metavar="OWNER",
                   help="discover the estate from GitHub instead of from the "
                        "directories beside this checkout (implies --remote; "
                        "the only mode that works with no local clones). Needs "
                        "a token granted ALL repositories owned by the account "
                        "— a named-list grant cannot see a repo it was not told "
                        "about, and this board would report it as nothing "
                        "rather than as a red")
    p.add_argument("--status", action="store_true",
                   help="also read each repo's latest floor RUN — wired and "
                        "passing, not just wired (needs gh Actions read)")
    p.add_argument("--check", action="store_true",
                   help="exit 1 if any child is not running the floor "
                        "(with --status, also if any floor is not green); a "
                        "row a valid, in-date `ci-off` declaration covers "
                        "is not red")
    p.add_argument("--json", action="store_true", help="machine-readable")
    p.add_argument("--selftest", action="store_true")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.selftest:
        return _selftest()

    try:
        atelier = pins.resolve_atelier(args.atelier)
    except Exception as e:
        print(f"floorfleet: {e}", file=sys.stderr)
        print("floorfleet: run this from an atelier checkout, or pass --atelier <path>.",
              file=sys.stderr)
        return 2

    # Held open for the whole run: the stubs must outlive discovery, because
    # every downstream read asks a directory for its origin remote.
    scratch: tempfile.TemporaryDirectory | None = None
    outsiders: list[str] = []
    discovery: Discovery | None = None
    if args.from_github:
        args.remote = True  # a stub has no content to read locally
        discovery = discover_github(args.from_github)
        outsiders = discovery.outsiders
        if not discovery.children:
            print(f"floorfleet: no atelier children found in the {args.from_github} "
                  "account on GitHub", file=sys.stderr)
            # The listing counts, on the failure path too: "nothing found" and
            # "nothing visible to this token" look identical without them.
            for entry in discovery.listings:
                print(f"floorfleet:   {entry.endpoint} ({entry.sees}) returned "
                      f"{entry.count} repo(s)", file=sys.stderr)
            print("floorfleet: check `gh auth status` — a token that cannot see "
                  "the private repos sees an empty estate, which must never "
                  "read as a clean one. The token needs read on ALL "
                  "repositories owned by the account.", file=sys.stderr)
            return 2
        scratch = tempfile.TemporaryDirectory(prefix="floorfleet-")
        children = [stub_checkout(Path(scratch.name), slug, text)
                    for slug, text in discovery.children]
    elif args.child:
        children = []
        for c in args.child:
            p = Path(c).expanduser()
            if not p.is_dir():
                print(f"floorfleet: named child not found: {p}", file=sys.stderr)
                return 2
            children.append(p)
    else:
        # Search beside the MAIN checkout, not beside this one (TA7). Run from
        # a worktree the naive `atelier.parent` is `.claude/worktrees/`, which
        # holds no children, so the board reported "no atelier children found"
        # in exactly the mode this repo's doctrine prescribes for write-heavy
        # work — i.e. whenever someone is changing the floor. `_repo_name`
        # already resolved the main checkout to label the parent row; the
        # intent reached the label and not the discovery.
        roots = [Path(r).expanduser() for r in args.root] if args.root \
            else [estate.parent(atelier)]
        children = pins.discover(roots, atelier)

    if not children:
        print("floorfleet: no atelier children found under the search root",
              file=sys.stderr)
        return 2

    infos = [evaluate(c, args.remote, args.status) for c in
             sorted(children, key=lambda p: p.name.lower())]
    if discovery is not None and discovery.unreadable:
        # A repo we could not read is a ROW, not a silence and not an outsider
        # (FS1(b)). It is `unknown` on both questions and therefore red under
        # --check, which is the direction this tool fails in by design.
        infos.extend(unreadable_row(slug, args.status)
                     for slug in sorted(discovery.unreadable))
    if args.from_github:
        # The one column a stub cannot answer. Reported as unavailable, never as
        # absent: `core.hooksPath` is a fact about a working copy, and this mode
        # deliberately has none, so a red here would be a false one on every row.
        for i in infos:
            i.hook = "n/a"
            i.msg_hook = "n/a"
    # The parent goes on its own board. Discovery walks children, so without
    # this the one repo that DEFINES the floor is the one repo never checked
    # against it (roadmap A5b). Read locally even under --remote: --remote
    # answers "what runs on GitHub's default branch" for repos this machine may
    # not hold, whereas the parent is the checkout this tool is running from,
    # and claiming a remote reading of it would be the stronger claim.
    parent = evaluate_parent(atelier)
    # The parent's CONFORMANCE is read locally (above), but its run history only
    # exists on GitHub — so --status asks the same question of it as of any
    # child. A parent exempt from its own board is how the parent stopped being
    # checked at all; that argument does not weaken for the run column.
    if args.status:
        if parent.workflow:
            parent.run, parent.run_detail, parent.run_authority = \
                read_run(main_checkout(atelier), parent.workflow)
        else:
            parent.run, parent.run_detail = (
                "unknown", "no workflow of its own runs the floor — there is "
                           "no run history to read")
    if args.from_github:
        parent.hook = "n/a"
        parent.msg_hook = "n/a"
    # The parent-row boundary check (115/180, AP1): atelier's OWN main-branch
    # ruleset, never a child's. Read whenever a plane this run already talks
    # to GitHub on — --remote, --status or --from-github (which implies
    # --remote) — because there is no local artifact this could read from; a
    # bare local run leaves it "" (not asked for), matching the `run` column's
    # own sentinel contract. `atelier`, not `main_checkout(atelier)`: every
    # other parent-row read (hook, shim) resolves the origin remote off the
    # same variable, and `origin` is shared across a worktree and its main
    # checkout regardless.
    if args.remote or args.status:
        parent.boundary, parent.boundary_detail = read_boundary(atelier)
    infos.insert(0, parent)

    if args.json:
        terms_present, terms_detail = terms_state()
        print(json.dumps({"plane": "remote" if args.remote else "local",
                          "status": bool(args.status),
                          "discovery": args.from_github or "local",
                          # Repos in the account carrying no atelier pin. Not
                          # findings — a scope decision, surfaced so it stays a
                          # decision rather than an absence nobody sees.
                          "unenrolled": outsiders,
                          # HOW WELL the estate list is known, not just what it
                          # contains — the machine-readable half of the footer.
                          # A consumer reading this JSON must be able to tell a
                          # clean board from a board a narrow token made clean.
                          "discovery_authority": None if discovery is None else {
                              "listings": [asdict(e) for e in discovery.listings],
                              "archived": discovery.archived,
                              "unreadable": discovery.unreadable,
                              "private_blind": discovery.private_blind,
                          },
                          # Machine-local, not per-child — see terms_state().
                          "terms": {"present": terms_present,
                                    "detail": terms_detail},
                          # `ruled_off` is computed, so asdict cannot see it;
                          # carried per row so a consumer reads the same
                          # verdict the exit code does (320/1010).
                          "children": [{**asdict(i), "ruled_off": i.ruled_off}
                                       for i in infos]}, indent=2))
    else:
        print(render(infos, args.remote, args.status, discovery))
        if outsiders:
            print()
            print(f"  {len(outsiders)} repo(s) in the {args.from_github} "
                  "account carry no atelier pin, so they are")
            print("  outside this board entirely — not red, not counted, not "
                  "scanned by anything:")
            for slug in sorted(outsiders):
                print(f"    - {slug}")
            print("  Adopting them is a scope decision, not a defect fix. This "
                  "line exists so it")
            print("  stays a decision rather than an absence nobody sees.")
    if scratch is not None:
        scratch.cleanup()

    if not args.check:
        return 0
    # --status widens what `--check` demands, and says so in its help. Without
    # it the exit code answers conformance alone, exactly as before; nothing
    # that relied on the old meaning changes behaviour. `holds` adds the one
    # non-red that is not green: a row a valid, in-date `ci-off` declaration
    # covers (320/1010). With no declaration anywhere it is `green`/`ok`.
    if any(not i.holds(args.status) for i in infos):
        return 1
    # The boundary check's own contribution (115/180, AP1) — kept OUT of
    # `ok`/`green` deliberately (see ChildFloor.boundary), so it is folded in
    # here instead. "" means it was not asked for on this run and must never
    # fail a check that never looked; "red" and "unknown" both must, because
    # an unreadable boundary is this tool's `unknown` everywhere else too.
    if parent.boundary not in ("", "green"):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
