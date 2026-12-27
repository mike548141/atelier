"""Tests for docs/build/templates/ — the template↔canonical sync, kept honest.

The 2026-07-10 create-repo review (C3) closed a stated hope with a mechanism:
the CLAUDE.md template carries a *stamped copy* of the standard doctrine block
whose canonical text is docs/method/PROPAGATION.md, and its header said a pin
bump "reviews this wording too" — but nothing mechanical diffed the copy
against the canonical. The MODEL-ECONOMICS template drift (found in the same
rewire) proves this class of second-copy drift happens. These tests are the
diff, run on every suite run.
"""

import datetime
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROPAGATION = ROOT / "docs" / "method" / "PROPAGATION.md"
TEMPLATE = ROOT / "docs" / "build" / "templates" / "CLAUDE.md"

BLOCK_HEADING = "## Doctrine — inherited from atelier (pinned"
PLACEHOLDERS = {"<atelier-path>", "<SHA>", "<visibility fact>", "<visibility check>"}


def canonical_block() -> str:
    """The fenced block PROPAGATION.md declares as the standard child block."""
    m = re.search(r"```markdown\n(.*?)\n```", PROPAGATION.read_text(), re.S)
    if not m:
        raise AssertionError("PROPAGATION.md has no ```markdown fenced block")
    return m.group(1).rstrip()


# stampscan's marker lines bracket the stamped block but are not part of it:
# they are HTML comments, invisible in rendered Markdown, and PROPAGATION's
# canonical region does not carry them. Dropping them here is what let the
# template's `stamp:end` move off the `---` divider onto its own line
# (2026-07-26 cold pass ST7) — that placement compromise existed only to keep
# this slice verbatim, and it was the reason stampscan had to match its end
# marker anywhere on a line instead of anchoring it.
_STAMP_MARKER_LINE = re.compile(r"^\s*<!--\s*stamp:(?:begin|end)\b.*-->\s*$")


def template_block() -> str:
    """The stamped copy: from the block heading to the first --- divider,
    with stampscan's marker lines removed."""
    text = TEMPLATE.read_text()
    start = text.index(BLOCK_HEADING)
    end = text.index("\n---", start)
    body = "\n".join(ln for ln in text[start:end].splitlines()
                     if not _STAMP_MARKER_LINE.match(ln))
    return body.rstrip()


class TemplateBlockSyncTest(unittest.TestCase):
    def test_stamped_block_matches_canonical(self):
        """Character-for-character: a copy that drifts is a second source."""
        self.assertEqual(
            canonical_block(),
            template_block(),
            "templates/CLAUDE.md doctrine block has drifted from "
            "PROPAGATION.md's canonical text — sync them (canonical wins, "
            "or change PROPAGATION deliberately and re-stamp)",
        )

    def test_stamp_markers_sit_on_their_own_lines(self):
        """2026-07-26 cold pass ST7. The end marker used to hide inline on the
        `---` divider (`---<!-- stamp:end -->`) purely to keep the slice above
        verbatim — and that placement forced stampscan to match its end marker
        ANYWHERE on a line, which made an inline-code mention of the marker
        read as a stray end and reddened the floor on ordinary documentation.
        Both markers now sit on their own lines so the scanner stays anchored;
        pin that, or the compromise silently returns."""
        marker_lines = [ln for ln in TEMPLATE.read_text().splitlines()
                        if "stamp:begin" in ln or "stamp:end" in ln]
        self.assertEqual(
            2, len(marker_lines),
            "the template must carry exactly one stamp:begin/stamp:end pair")
        for ln in marker_lines:
            self.assertRegex(
                ln, r"^<!--\s*stamp:(?:begin|end)\b.*-->$",
                "a stamp marker must be alone on its line — sharing one with "
                "other content is what forced stampscan's unanchored end "
                "regex (ST7)")

    def test_block_carries_exactly_the_four_placeholders(self):
        """`/atelier:repo create` fills exactly these; a fifth (or a lost one) means the
        skill's stamp step and the block have drifted apart."""
        found = set(re.findall(r"<[a-z/ A-Z-]+>", canonical_block()))
        self.assertEqual(found, PLACEHOLDERS)

    def test_prose_placeholder_count_matches_block(self):
        """PROPAGATION's prose said 'three' while its own block carried four
        (review C4) — pin the sentence to the block's reality."""
        self.assertRegex(PROPAGATION.read_text(), r"fill the four\s+placeholders")


FLOOR = ROOT / "docs" / "build" / "templates" / "workflows" / "floor.yml"
REUSABLE_FLOOR = ROOT / ".github" / "workflows" / "floor.yml"


class ChildFloorWorkflowTest(unittest.TestCase):
    """docs/build/templates/workflows/floor.yml — what a CHILD repo holds.

    Until 2026-07-25 this was a 247-line copy naming every scanner, and that
    copy was the defect: 12 of 13 children were still running their
    scaffold-time list and had never executed five of atelier's checks (ADR
    0008). The template is now a thin caller, and the invariants worth pinning
    inverted with it — the sharpest one being that this file names NO scanner
    at all. The scanner-level invariants moved to ReusableFloorWorkflowTest
    (transport) and test_floor.py (policy).
    """

    def setUp(self):
        self.text = FLOOR.read_text()
        self.body = "\n".join(ln for ln in self.text.splitlines()
                              if not ln.lstrip().startswith("#"))

    def test_names_no_scanner(self):
        """THE invariant. A scanner named here is a scanner this repo has to
        remember to update — which is the whole failure this design removed.
        The header prose may discuss scanners; the executable body may not."""
        self.assertNotRegex(
            self.body, r"\w+scan\.py",
            "the child floor must name no scanner — add it to atelier's "
            "registry (tools/floor.py) so every repo gets it, not just this one",
        )

    def test_calls_ateliers_reusable_floor(self):
        """One source, and not a copy of it."""
        self.assertRegex(
            self.body,
            r"uses:\s*mike548141/atelier/\.github/workflows/floor\.yml@",
            "the child floor must call atelier's reusable workflow",
        )

    def test_calls_main_not_a_pinned_sha(self):
        """Newest scanner = safest for a security floor, and a pinned caller
        would re-introduce exactly the staleness ADR 0008 removed. A child may
        pin deliberately; the shipped default must not."""
        self.assertIn("floor.yml@main", self.body)

    def test_push_trigger_covers_every_branch(self):
        """2026-07-11 review N4: a push to ANY branch is publication (the
        commit is on the remote whether or not it's ever PR'd); restricting
        push to main left a never-PR'd feature branch scanned by nothing."""
        on_block = self.text[self.text.find("\non:"):self.text.find("permissions:")]
        self.assertNotIn("branches:", on_block)

    def test_least_privilege(self):
        """The floor only reads trees."""
        self.assertIn("contents: read", self.text)

    def test_points_at_the_declaration_file_for_opt_outs(self):
        """A child WILL need to opt out of something. It must be told where
        that is declared — because the old answer ('delete the scanner line')
        is now both impossible and invisible, and an undirected maintainer
        will otherwise reach for --no-verify."""
        self.assertIn(".atelier-floor.json", self.text)

    def test_a_deliberate_pin_is_documented_as_two_edits(self):
        """ADR 0008 cold pass, EP4. The ADR's own escape hatch from the accepted
        estate-wide blast radius is "children may pin deliberately" — and pinning
        the `uses:` ref does not do that. The reusable workflow checks atelier out
        at `atelier-ref`, default `main`, so a `uses:`-only pin freezes the
        transport and still runs the registry and the scanners from atelier's
        tip. The reader who acts on the mitigation is exactly the reader this
        must not mislead, so the pairing is documented where the pin is made."""
        self.assertIn("atelier-ref", self.text)
        self.assertRegex(self.text, r"(?i)two edits")

    def test_false_positive_hatches_documented(self):
        """2026-07-11 review N6: a child whose own tree legitimately trips a
        scanner (its own fake-secret fixtures, a committed build-output dir)
        must find the hatch here, not in atelier's internals. Still true when
        the file is thin — arguably more so, since there is now no scanner line
        nearby to hint at it."""
        for hatch in (".secretscanignore", ".leakscanignore", ".linkscanignore"):
            self.assertIn(hatch, self.text)


class ReusableFloorWorkflowTest(unittest.TestCase):
    """.github/workflows/floor.yml — atelier's hosted floor, called by everyone.

    This is the transport half of ADR 0008. Because every repo in the estate
    calls THIS file, a mistake here is a mistake everywhere at once — so the
    invariants that used to be pinned per-child are pinned once, here.
    """

    def setUp(self):
        self.text = REUSABLE_FLOOR.read_text()
        self.runs = [ln for ln in self.text.splitlines()
                     if "run:" in ln or "python3" in ln]

    def test_is_callable_by_children(self):
        self.assertIn("workflow_call:", self.text)

    def test_fetches_atelier_one_source(self):
        self.assertIn("repository: mike548141/atelier", self.text)

    def test_floor_scoped_to_the_calling_repo_not_the_workspace(self):
        """A whole-workspace scan would read atelier's own tree, which carries
        deliberate fake-secret fixtures. `--root repo` is load-bearing."""
        # `--selftest` and `--list` read no tree, so they need no scoping.
        floor_runs = [ln for ln in self.runs
                      if "floor.py" in ln
                      and "--selftest" not in ln and "--list" not in ln]
        self.assertTrue(floor_runs, "no floor.py run line found")
        for ln in floor_runs:
            self.assertIn("--root repo", ln)
            self.assertNotRegex(ln, r"--root\s+\.\s")

    def test_the_floor_step_has_the_token_and_no_new_permission(self):
        """160/1180 RNV1: floor.py reads GITHUB_TOKEN for its live visibility
        read, and Actions does not export it by itself. The job's permissions
        stay the one read scope they were."""
        m = re.search(r"(?ms)^      - name: scanner floor\n(.*?)(?=^      (?:-|#) )", self.text)
        self.assertIsNotNone(m)
        self.assertIn("          GITHUB_TOKEN: ${{ github.token }}\n", m.group(1))
        self.assertEqual(["permissions:\n  contents: read\n"],
                         re.findall(r"(?m)^ *permissions:\n(?: +\S.*\n)+", self.text))

    def test_selftests_run_before_the_floor(self):
        """2026-07-11 review N5: prove the fetched instruments before trusting
        their pass. A scanner that cannot detect its own fixtures goes red
        here, not green below."""
        self.assertIn("--selftest", self.text)
        self.assertLess(self.text.find("--selftest"),
                        self.text.find("--plane ci"),
                        "selftests must run before the floor they vouch for")

    def test_selftests_are_driven_by_the_registry(self):
        """A hard-coded selftest list would be a second copy of the scanner
        list living one directory from the first — the same bug, smaller."""
        self.assertIn("floor.py --list", self.text)

    def test_the_selftest_loop_enumerates_the_calling_repo(self):
        """ADR 0008 cold pass, EP5. The loop resolved `.` — the runner's
        workspace, which holds repo/ and atelier/ as siblings and no config at
        all — so the `disabled` filter one column over was inert and the child's
        own declarations were never read. A filter that cannot see the thing it
        filters reads as covered and is not."""
        list_lines = [ln for ln in self.runs if "--list" in ln]
        self.assertTrue(list_lines, "no floor.py --list line found")
        for ln in list_lines:
            self.assertIn("--root repo", ln)

    def test_the_selftest_loop_skips_the_childs_own_checks(self):
        """EP5's second half, decided rather than left ambiguous: the child's
        own CI owns proving the child's own check. atelier neither ships nor
        reviewed that code and cannot say what `--selftest` should mean for it,
        so demanding one here would impose a new contract on every repo using
        the local seam. The loop skips them and the comment says whose job it
        is — the state before this was neither, which read as covered."""
        list_lines = [ln for ln in self.runs if "--list" in ln]
        for ln in list_lines:
            self.assertIn('$3!="local"', ln)
        self.assertTrue("owns proving its own check" in self.text,
                        "the skip must say WHOSE job the proving is — an "
                        "unexplained filter reads as an oversight")

    def test_least_privilege(self):
        self.assertIn("contents: read", self.text)

    def test_signature_verification_kept_out_of_the_registry(self):
        """signscan needs a trust list resolved from the CALLER's pin, never
        floating main (2026-07-12 review G7). It is not a tree scanner, so it
        stays here as explicit steps rather than being forced into floor.py."""
        self.assertIn("signscan.py", self.text)
        self.assertIn("allowed_signers", self.text)

    def test_the_history_is_verified_once_per_run(self):
        """320/1190: the GitHub-server step ran the whole signature scan a second
        time only to list the commits it defers. It reads the first one's report."""
        for wf in (REUSABLE_FLOOR, REUSABLE_FLOOR.parent / "ci.yml"):
            text = wf.read_text(encoding="utf-8")
            scans = [ln for ln in text.splitlines() if "tools/signscan.py \\" in ln]
            self.assertEqual(len(scans), 1, wf.name)
            self.assertEqual(text.count('--json-out "$RUNNER_TEMP/signscan.json"'), 1, wf.name)
            self.assertEqual(text.count('"$RUNNER_TEMP/signscan.json")'), 1, wf.name)


class TrustListPinResolutionTest(unittest.TestCase):
    """350/020 item 2. The step that reads the signature trust list at the
    caller's atelier pin runs here for real, as bash, against a scratch atelier.
    The pin may be 7 characters; a tag named like it must not win over the
    commit, an ambiguous prefix must be refused, and a full-length pin behaves
    as it always did."""

    STEP = "Resolve the trust list at this repo's atelier pin"

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        self.at = self.tmp / "atelier"
        self.at.mkdir()
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.email", "t@example.invalid")  # leakscan:allow:email: invented, a reserved .invalid test identity
        self.git("config", "user.name", "t")
        self.git("config", "commit.gpgsign", "false")
        self.git("config", "tag.gpgsign", "false")
        (self.at / "a.txt").write_text("1")
        self.git("add", "a.txt")
        self.git("commit", "-q", "-m", "before signing")
        self.old = self.git("rev-parse", "HEAD")
        (self.at / "allowed_signers").write_text("signer@example.invalid ssh-ed25519 AAAA\n")  # leakscan:allow:email: invented, a reserved .invalid test identity
        self.git("add", "allowed_signers")
        self.git("commit", "-q", "-m", "signing")
        self.new = self.git("rev-parse", "HEAD")
        (self.tmp / "repo").mkdir()
        self.temp = self.tmp / "runner"
        self.temp.mkdir()
        self.env_file = self.tmp / "github_env"
        self.env_file.write_text("")

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.at), *args], check=True,
                              capture_output=True, text=True).stdout.strip()

    def script(self):
        text = REUSABLE_FLOOR.read_text()
        i = text.index(f"- name: {self.STEP}")
        j = text.index("run: |\n", i) + len("run: |\n")
        k = text.index("\n      - name:", j)
        body = text[j:k]
        return "\n".join(ln[10:] if ln.startswith(" " * 10) else ln
                         for ln in body.splitlines()) + "\n"

    def run_step(self, pin, path_prefix=None):
        # The runner's default `run:` shell is `bash -e {0}`.
        (self.tmp / "repo" / "CLAUDE.md").write_text(
            f"inherited from atelier@{pin} here\n" if pin else "no pin\n")
        import os
        env = dict(os.environ, RUNNER_TEMP=str(self.temp), GITHUB_ENV=str(self.env_file))
        if path_prefix:
            env["PATH"] = f"{path_prefix}:{env['PATH']}"
        r = subprocess.run(["bash", "--noprofile", "--norc", "-e", "-c",
                            self.script()], cwd=self.tmp, env=env,
                           capture_output=True, text=True)
        return r, self.env_file.read_text()

    def test_the_step_text_is_found(self):
        self.assertIn("rev-parse --disambiguate", self.script())

    def test_a_short_pin_resolves_and_reads_the_list_at_that_commit(self):
        r, env = self.run_step(self.new[:7])
        self.assertEqual(0, r.returncode, r.stderr)
        self.assertIn(f"TRUST={self.temp}/allowed_signers", env)
        self.assertIn("signer@example.invalid", (self.temp / "allowed_signers").read_text())  # leakscan:allow:email: invented, a reserved .invalid test identity

    def test_every_pin_length_that_worked_still_works(self):
        for n in (7, 8, 12, 40):
            with self.subTest(n):
                self.env_file.write_text("")
                r, env = self.run_step(self.new[:n])
                self.assertEqual(0, r.returncode, r.stderr)
                self.assertIn("TRUST=", env)

    def test_a_full_length_pin_behaves_as_before(self):
        r, env = self.run_step(self.new)
        self.assertEqual((0, True), (r.returncode, "TRUST=" in env))
        self.assertNotIn("::error::", r.stdout)

    def test_a_pin_that_predates_signing_warns_and_skips(self):
        r, env = self.run_step(self.old[:7])
        self.assertEqual(0, r.returncode, r.stderr)
        self.assertIn("pin predates signing", r.stdout)
        self.assertEqual("", env)

    def test_an_unknown_pin_warns_and_skips(self):
        r, env = self.run_step("0123456")
        self.assertEqual(0, r.returncode, r.stderr)
        self.assertIn("not a commit in atelier", r.stdout)
        self.assertEqual("", env)

    def test_no_pin_warns_and_skips(self):
        r, env = self.run_step(None)
        self.assertEqual(0, r.returncode, r.stderr)
        self.assertIn("no atelier pin", r.stdout)
        self.assertEqual("", env)

    def test_a_tag_named_like_the_pin_is_refused_not_obeyed(self):
        # The tag points at the commit BEFORE signing. Read by name, the step
        # used it and said the pin predates signing: the wrong trust list.
        short = self.new[:7]
        self.git("tag", short, self.old)
        r, env = self.run_step(short)
        self.assertEqual(1, r.returncode)
        self.assertIn("::error::", r.stdout)
        self.assertIn(f"refs/tags/{short}", r.stdout)
        self.assertEqual("", env)

    def test_a_branch_named_like_the_pin_is_refused(self):
        short = self.new[:7]
        self.git("branch", short, self.old)
        r, env = self.run_step(short)
        self.assertEqual(1, r.returncode)
        self.assertIn(f"refs/heads/{short}", r.stdout)

    def test_a_tag_of_another_name_does_not_get_in_the_way(self):
        self.git("tag", "v1.0", self.old)
        r, env = self.run_step(self.new[:7])
        self.assertEqual((0, True), (r.returncode, "TRUST=" in env))

    def test_an_ambiguous_prefix_is_refused(self):
        # Two commits cannot share seven characters by chance, so a `git` that
        # reports two for the prefix stands in; everything else is real git.
        shim = self.tmp / "shim"
        shim.mkdir()
        real = subprocess.run(["which", "git"], capture_output=True, text=True).stdout.strip()
        (shim / "git").write_text(
            "#!/bin/bash\n"
            'case "$*" in *--disambiguate=*) echo %s; echo %s; exit 0;; esac\n'
            'exec %s "$@"\n' % (self.new, self.old, real))
        (shim / "git").chmod(0o755)
        r, env = self.run_step(self.new[:7], path_prefix=str(shim))
        self.assertEqual(1, r.returncode)
        self.assertIn("::error::", r.stdout)
        self.assertIn("ambiguous", r.stdout)
        self.assertEqual("", env)


REVIEWS_TEMPLATE = ROOT / "docs" / "build" / "templates" / "docs" / "reviews" / "README.md"
REVIEW_SKILL = ROOT / "skills" / "review" / "brief.md"


class WorkflowLeastPrivilegeTest(unittest.TestCase):
    """Every workflow a child copies, and every one atelier runs, declares a
    TOP-LEVEL `permissions: contents: read`. The floor tests above only look
    for the substring; this one pins the block itself, across the whole set,
    so a template added later without it fails here (board 115/530, item 1:
    ci-python.yml and ci-static.yml shipped with none, so a child seeded from
    them ran on the repository's default token)."""

    BLOCK = re.compile(r"^permissions:\n  contents: read\s*$", re.M)

    def test_every_workflow_template_declares_it(self):
        files = sorted((ROOT / "docs" / "build" / "templates" / "workflows").glob("*.yml"))
        self.assertGreaterEqual(len(files), 3, "workflow templates not found")
        for f in files:
            with self.subTest(template=f.name):
                self.assertRegex(f.read_text(), self.BLOCK)

    def test_every_atelier_workflow_declares_it(self):
        files = sorted((ROOT / ".github" / "workflows").glob("*.yml"))
        self.assertTrue(files, "atelier workflows not found")
        for f in files:
            with self.subTest(workflow=f.name):
                self.assertRegex(f.read_text(), self.BLOCK)


class ParentSelftestLoopTest(unittest.TestCase):
    """.github/workflows/ci.yml — atelier's own copy of the same loop.

    The cold pass named this as EP5's latent inverse: atelier's loop already
    passed the right root, so the day atelier declares a `local` check its own
    CI would run `tools/<name>.py --selftest` and go red unless that script
    happened to answer it. The parent is not special (ADR 0008, decision 5), so
    it takes the same skip and the same reason.
    """

    def setUp(self):
        self.text = (ROOT / ".github" / "workflows" / "ci.yml").read_text()

    def test_the_selftest_loop_skips_local_checks_like_every_child(self):
        list_lines = [ln for ln in self.text.splitlines() if "--list" in ln]
        self.assertTrue(list_lines, "no floor.py --list line found in ci.yml")
        for ln in list_lines:
            self.assertIn('$3!="local"', ln)


class ContributingTemplateTest(unittest.TestCase):
    """docs/build/templates/CONTRIBUTING.md — the onboarding half of the floor.

    A repo's hook is only as good as the one `git config` line nobody can
    transport, so what this file tells a fresh clone to run IS the control.
    """

    def setUp(self):
        self.text = (ROOT / "docs" / "build" / "templates"
                     / "CONTRIBUTING.md").read_text()

    def test_the_prove_it_command_proves_git_will_invoke_the_hook(self):
        """ADR 0008 cold pass, EP10. `floor.py --list` proves the tools path
        resolves and the config parses — two things — and NOT the third: that
        git will ever run the hook. With `core.hooksPath` unset or mistyped that
        command prints a clean registry while every commit goes unscanned, which
        is the exact residual the surrounding prose already named."""
        self.assertIn("git config --get core.hooksPath", self.text)
        self.assertIn("floor.py\" --list --plane hook", self.text)

    def test_cover_reductions_on_an_unsoftenable_check_state_a_reason(self):
        """EP1(b). A child meets `scope`/`flags` here before it meets floor.py's
        error message, so this is where the reasoned spelling has to be legible
        — the block is a forcing function, not a teaching one."""
        self.assertIn('"scope"', self.text)
        self.assertIn('"flags"', self.text)
        self.assertIn('"args"', self.text)


class ReviewsTemplateTest(unittest.TestCase):
    """docs/build/templates/docs/reviews/README.md — the stamped pointer.

    2026-07-19 cold-pass F7: this file drifted once as an unmarked fork (it
    carried a diff-shaped trigger its parent had retired), and after the
    fork→pointer conversion nothing mechanical pinned the conversion's
    load-bearing lines. Pin the invariants, not the prose — the file may be
    edited deliberately, but it must stay a marked, narrowing-free pointer
    keyed on the commitment trigger.
    """

    def setUp(self):
        self.text = REVIEWS_TEMPLATE.read_text()
        # Wrap- and emphasis-insensitive view: assertions pin wording, not
        # where a line happens to break.
        self.flat = " ".join(self.text.replace("*", "").split())

    def test_carries_the_stamped_pointer_header(self):
        """An unmarked local copy is how it drifted; the marker is the fix."""
        self.assertIn("STAMPED POINTER, NOT A SECOND SOURCE", self.text)
        self.assertIn("docs/method/REVIEW.md", self.text)
        self.assertIn("Narrowing-free", self.text)

    def test_trigger_is_commitment_not_artefact(self):
        """The one trigger question, stated in the parent's grammar."""
        self.assertIn("The trigger is commitment, not artefact", self.flat)
        self.assertIn("what will come to rest on it once it is trusted",
                      self.flat)

    def test_prose_is_not_exempted(self):
        """The old fork affirmatively exempted "a doc line"; the conversion
        replaced that with its opposite — keep the opposite."""
        self.assertIn("not routine by virtue of being prose", self.flat)

    def test_leads_on_independence_not_on_a_more_capable_model(self):
        """160/590 TT1: `REVIEW.md` § Why review makes capability the
        multiplier, never the precondition; a one-model adopter must still read
        the practice as theirs."""
        self.assertNotIn("more capable model", self.flat)
        self.assertIn("independent session", self.flat)
        self.assertIn("capability is the multiplier on top, not the precondition",
                      self.flat)

    def test_names_one_applier_and_keeps_the_doctrine_carve_out(self):
        """160/590 TT2/TT4: one applier, stated once, with the doctrine
        exception and the spawn test, and the closing paragraph points at it
        rather than naming a narrower party."""
        self.assertEqual(1, self.flat.count("One applier:"))
        self.assertIn("applied by a hand that wrote neither the doctrine nor the "
                      "verdict", self.flat)
        self.assertIn("reviewed from a session its author neither started nor "
                      "instructed", self.flat)
        self.assertNotIn("apply fixes back on the workhorse seat", self.flat)

    def test_uses_the_child_economics_seat_names(self):
        """160/590 TT3: this file and the child ECONOMICS.md template name the
        seats alike (capable / workhorse), and the model-per-seat naming has a
        stated home."""
        econ = (REVIEWS_TEMPLATE.parent.parent / "ECONOMICS.md").read_text()
        self.assertIn("Workhorse seat", econ)
        self.assertIn("Capable seat", econ)
        self.assertIn("capable seat", self.flat)
        self.assertIn("workhorse seat", self.flat)
        self.assertNotIn("principal-named review tier", self.flat)
        self.assertIn("held in this repo's ECONOMICS.md", self.flat)

    def test_placeholder_is_exactly_atelier_path(self):
        """`/atelier:repo create`'s stamp step fills <atelier-path> here (its prove-the-
        stamp grep covers the whole tree since cold-pass F1); of the stamp
        vocabulary, exactly that one may appear. (The Format section's
        <YYYY-MM-DD>-style filename patterns are not stamp placeholders.)"""
        found = set(re.findall(r"<[a-z/ A-Z-]+>", self.text)) & PLACEHOLDERS
        self.assertEqual(found, {"<atelier-path>"})
        self.assertIn("<atelier-path>", self.text)


TEMPLATES_DIR = ROOT / "docs" / "build" / "templates"

# The whole-set inventory: stamp placeholders may appear in the template set
# ONLY where `/atelier:repo create`'s stamp step fills them. Adding a token to a new
# file means updating the skill's fill step AND this inventory, together.
STAMP_INVENTORY = {
    ("CLAUDE.md", "<atelier-path>"),
    ("CLAUDE.md", "<SHA>"),
    ("CLAUDE.md", "<visibility fact>"),
    ("CLAUDE.md", "<visibility check>"),
    ("CONTRIBUTING.md", "<atelier-path>"),
    ("docs/reviews/README.md", "<atelier-path>"),
}


class SeededDocsNameNoPathAChildLacksTest(unittest.TestCase):
    """260/030 (f): a scaffold's first commit printed a `pathscan` red, because
    the seeded docs named `docs/method/...` and a child has no such folder. A
    template names atelier's file by its name alone, or in full from
    `<atelier-path>`. Not read: guidance comments (a line that opens with one),
    which `/atelier:repo create` deletes, and the stamped floor, which is
    `PROPAGATION.md`'s text and changes there."""

    def test_no_seeded_doc_names_the_method_folder_as_its_own(self):
        hits = []
        for path in sorted(TEMPLATES_DIR.rglob("*.md")):
            text = path.read_text(encoding="utf-8")
            text = re.sub(r"(?s)<!-- stamp:begin.*?<!-- stamp:end -->", "", text)
            text = re.sub(r"(?ms)^ *<!--.*?-->", "", text)
            for m in re.finditer(r"(?<![\w/>-])(?:docs/)?method/\w[\w.-]*", text):
                hits.append(f"{path.relative_to(TEMPLATES_DIR)}: {m.group()}")
        self.assertEqual([], hits)


class TemplateSetNamesNoModelTest(unittest.TestCase):
    """160/590 TT6 — C8 removed the model names from the child-facing templates
    by hand, and nothing pinned it, so the next one would be found at a cold
    pass instead of at commit. No file in the template set may name a model
    tier; `Claude` itself (the product, the CLAUDE.md file) is not one."""

    MODEL_RX = re.compile(
        r"\b(fable|opus|sonnet|haiku)\b|\bclaude-(?:[a-z]+-)?\d", re.IGNORECASE)

    def test_no_template_names_a_model_tier(self):
        hits = []
        for path in sorted(TEMPLATES_DIR.rglob("*")):
            if not path.is_file():
                continue
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            for n, line in enumerate(text.splitlines(), 1):
                # A co-author trailer legitimately names the model that wrote
                # the commit.
                if line.lstrip().lower().startswith("co-authored-by:"):
                    continue
                if self.MODEL_RX.search(line):
                    hits.append(f"{path.relative_to(TEMPLATES_DIR)}:{n}")
        self.assertEqual([], hits, "a template names a model; use a seat name")


class TemplateSetCarriesNoFutureDateTest(unittest.TestCase):
    """115/530 item 7 — a template is copied into a child once, and nothing
    re-stamps the copy. So a clause that names a date still to come (a bar that
    starts on day X, a grace that ends on it) is true at the copy and false in
    every child from that day, with no owner for the edit. The child floor
    template said sizescan "may not be declared advisory or disabled from
    2026-12-09. Until then it still can". The date belongs in atelier's code
    and doctrine, which update in one place; a template states the rule and
    points there.

    The check is: no ISO date in the template set is later than today (UTC).
    It never turns red on its own as the clock moves, because a date that is
    past today stays past. What it cannot see is a dated clause whose date has
    already arrived; history dates (an ADR's, a review's) are fine and pass."""

    DATE_RX = re.compile(r"\b(\d{4})-(\d{2})-(\d{2})\b")

    def test_no_template_names_a_date_still_to_come(self):
        today = datetime.datetime.now(datetime.timezone.utc).date()
        hits = []
        for path in sorted(TEMPLATES_DIR.rglob("*")):
            if not path.is_file():
                continue
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            for n, line in enumerate(text.splitlines(), 1):
                for m in self.DATE_RX.finditer(line):
                    try:
                        day = datetime.date(*map(int, m.groups()))
                    except ValueError:
                        continue
                    if day > today:
                        hits.append(f"{path.relative_to(TEMPLATES_DIR)}:{n} "
                                    f"{m.group(0)}")
        self.assertEqual(
            [], hits,
            "a template names a date still to come; children's copies go "
            "stale on it. State the rule and point at atelier for the date")


class TemplateSetPlaceholderInventoryTest(unittest.TestCase):
    """2026-07-19 applied-batch cold-pass G2: floor.yml carried a stamp-shaped
    `<SHA>` slot the stamp step never fills, making the whole-tree
    prove-the-stamp grep unsatisfiable on every full scaffold (G1) — and no
    test saw it, because each pin was per-file. This is the set-wide pin: the
    exact (file, token) pairs the stamp step fills, nothing else, anywhere."""

    def test_stamp_tokens_only_where_the_stamp_step_fills_them(self):
        found = set()
        for path in TEMPLATES_DIR.rglob("*"):
            if not path.is_file():
                continue
            text = path.read_text()
            rel = path.relative_to(TEMPLATES_DIR).as_posix()
            for token in PLACEHOLDERS:
                if token in text:
                    found.add((rel, token))
        self.assertEqual(
            found,
            STAMP_INVENTORY,
            "stamp-placeholder inventory drifted: a token appeared in a "
            "template the stamp step doesn't fill (it would make the "
            "prove-the-stamp grep permanently red — G1), or a filled "
            "surface lost its token. Change `/atelier:repo create`'s fill step and "
            "this inventory together.",
        )


class ReviewBriefSkillTest(unittest.TestCase):
    """skills/review/brief.md — the plugin copy of the same doctrine.

    2026-07-19 cold-pass F3: the consolidation sweep missed skills/, leaving
    the old artefact-grammar trigger live on the widest propagation surface.
    Same pin, same reason.
    """

    def setUp(self):
        self.text = REVIEW_SKILL.read_text()

    def test_marked_as_stamped_copy(self):
        self.assertIn("STAMPED COPY, NOT A SECOND SOURCE", self.text)

    def test_trigger_is_commitment_not_artefact(self):
        self.assertIn("The trigger is commitment, not artefact",
                      self.text.replace("*", ""))

    def test_old_artefact_grammar_evicted(self):
        """The exact phrases F3 anchored on must not return."""
        for phrase in ("a change earns a review",
                       "does this change even earn a review",
                       "The build makes the claim"):
            self.assertNotIn(phrase, self.text)

    def test_rule4_criterion_phrase(self):
        """160/580 RB1: rule 4's criterion is quoted, not paraphrased, at
        the point of use. The old "cold spawn, never the author's own
        session" read as met by an author-spawned agent."""
        flat = " ".join(self.text.split())
        self.assertIn("neither started nor instructed", flat)
        self.assertNotIn("never from the author's own session", flat)

    def test_rule3_applies_nothing_phrase(self):
        """160/580 RB9: stampscan does not compare this copy, so rule 3's
        carve-out from "the author applies the finding" is pinned here."""
        flat = " ".join(self.text.split())
        self.assertIn("the author applies nothing on its own", flat)
        self.assertIn("The findings are the principal's to decide", flat)


REVIEW_DOCTRINE = ROOT / "docs" / "method" / "REVIEW.md"


class ChecklistRosterParityTest(unittest.TestCase):
    """160/710 CK5: the skill compresses the standing checklist, and nothing
    watched that copy, so a line added to REVIEW.md could miss it as the
    fourth lens once did (SL1)."""

    def test_skill_names_every_shared_line(self):
        section = REVIEW_DOCTRINE.read_text().split(
            "## The standing checklist", 1)[1].split("\n## ", 1)[0]
        lines = re.findall(r"^- \*\*(V\d+) — ", section, re.M)
        self.assertGreaterEqual(len(lines), 7)
        skill = REVIEW_SKILL.read_text()
        for name in lines:
            with self.subTest(line=name):
                self.assertRegex(skill, rf"\b{name}\b")


def canonical_lenses() -> list:
    """Lens names from REVIEW.md's numbered list — the one source.

    Bounded to the 'What a review actually checks' section so the
    independence rules (1–4) and the lifecycle steps, also numbered+bold
    lists, are never mistaken for lenses."""
    text = REVIEW_DOCTRINE.read_text()
    start = text.index("## What a review actually checks")
    end = text.index("\n## ", start + 1)
    return re.findall(r"^\d+\. \*\*(.+?)\*\*", text[start:end], re.M)


class LensRosterParityTest(unittest.TestCase):
    """2026-07-21 cold-pass SL1: lens 4 landed in REVIEW.md while the
    review brief action still taught three lenses — the second shipping of the
    F3 drift class, this time on the roster itself. The skill may compress
    the parent's prose; the lens ROSTER it may never shrink. Same rule for
    the child reviews template, which compresses the lenses into its
    house-practice sentence."""

    def test_canonical_roster_parses(self):
        lenses = canonical_lenses()
        self.assertGreaterEqual(
            len(lenses), 4,
            "REVIEW.md's lens list no longer parses — the parity tests "
            "below are checking against nothing",
        )

    def test_skill_names_every_canonical_lens(self):
        skill = REVIEW_SKILL.read_text()
        for lens in canonical_lenses():
            self.assertIn(
                lens, skill,
                f"skills/review/brief.md is missing lens {lens!r} — "
                "the skill must name every lens REVIEW.md enumerates "
                "(add one there, add it here, same commit)",
            )

    def test_skill_lens_count_words_match_roster(self):
        """'run all three' outlived lens 4 in prose; pin the count words."""
        n = len(canonical_lenses())
        words = {3: "three", 4: "four", 5: "five", 6: "six"}
        skill_flat = " ".join(REVIEW_SKILL.read_text().split()).lower()
        for count, word in words.items():
            if count != n:
                self.assertNotIn(
                    f"{word} lenses", skill_flat,
                    f"the skill still says '{word} lenses' while REVIEW.md "
                    f"enumerates {n}",
                )

    def test_reviews_template_carries_the_security_lens(self):
        """The child floor compresses the roster; security & privacy is the
        lens whose omission SL1's cycle existed to catch — pin it."""
        flat = " ".join(REVIEWS_TEMPLATE.read_text().split()).lower()
        self.assertIn("security & privacy is a must on every review", flat)


QUEUE_RUN_SKILL = ROOT / "skills" / "work" / "run.md"
QUEUE_RUN_PROMPT = ROOT / "docs" / "method" / "session-open" / "session-open-prompt.md"
CONCURRENCY = ROOT / "docs" / "method" / "CONCURRENCY.md"


def queue_run_section() -> str:
    """CONCURRENCY.md § Orchestrated queue runs — the skill's one source."""
    text = CONCURRENCY.read_text()
    start = text.index("## Orchestrated queue runs")
    end = text.find("\n## ", start + 1)
    return text[start:] if end == -1 else text[start:end]


def canonical_stop_conditions() -> list:
    """The bold stop names from the section's own bullet list, bounded to
    the stop-conditions block so other bold bullets are never mistaken
    for stops."""
    section = queue_run_section()
    start = section.index("A run stops on one")
    end = section.index("It ends with a", start)
    return re.findall(r"^- \*\*(.+?)\*\*", section[start:end], re.M)


class QueueRunSkillTest(unittest.TestCase):
    """skills/work/run.md — third stamped-copy skill, same pin as
    review brief (2026-07-19 F3, 2026-07-21 SL1: this drift class has
    shipped twice; 2026-07-23 QR6 ruled the pin mandatory at birth)."""

    def setUp(self):
        # The command is the skill plus the prompt file it loads (180/090);
        # the safety pins live in the prompt on Mike's ruling (180/100), so
        # they are checked in the two together, as a session receives them.
        self.text = (QUEUE_RUN_SKILL.read_text() + "\n"
                     + QUEUE_RUN_PROMPT.read_text())
        self.flat = " ".join(self.text.split())

    def test_marked_as_stamped_copy(self):
        self.assertIn("STAMPED COPY, NOT A SECOND SOURCE", self.text)

    def test_points_at_both_canonical_homes(self):
        for pointer in ("CONCURRENCY.md` § Orchestrated queue runs",
                        "ECONOMICS.md` § The orchestrated-run tier split"):
            self.assertIn(
                pointer, self.flat,
                f"the skill lost its canonical pointer {pointer!r} — it is "
                "a delivery vehicle, not a second source",
            )

    def test_canonical_stop_roster_parses(self):
        self.assertEqual(
            len(canonical_stop_conditions()), 4,
            "CONCURRENCY.md's stop-condition list no longer parses as four "
            "bold bullets — the parity test below is checking nothing",
        )

    def test_skill_names_every_stop_condition(self):
        for stop in canonical_stop_conditions():
            self.assertIn(
                stop, self.flat,
                f"skills/work/run.md is missing stop condition "
                f"{stop!r} — the skill must name every stop CONCURRENCY.md "
                "enumerates (change one, change both, same commit)",
            )

    def test_rule4_criterion_phrase_in_both(self):
        """The criterion is quoted, not paraphrased, on both surfaces —
        paraphrase is where the authorship-vs-spawn drift (QR1) hid."""
        phrase = "neither started nor instructed"
        self.assertIn(phrase, self.flat)
        self.assertIn(phrase, " ".join(queue_run_section().split()))

    def test_chain_pin_in_both(self):
        """QR1's fix: a run never extends itself. Pin the sentence on both
        surfaces so a future rewording can't quietly drop it."""
        phrase = "starts or instructs its own successor"
        self.assertIn(phrase, self.flat)
        self.assertIn(phrase, " ".join(queue_run_section().split()))

    def test_item_text_never_overrides_in_both(self):
        """QR4's injection guard (QA1): the run's trust boundary is pinned
        on both surfaces, same treatment as the chain pin."""
        phrase = "never overrides"
        self.assertIn(phrase, self.flat)
        self.assertIn(phrase, " ".join(queue_run_section().split()))

    def test_loses_nothing_overclaim_evicted(self):
        """QR7: the honest form is 'at most the item in flight' — held on
        both ruled surfaces (QA2: the README bullet had no pin)."""
        self.assertNotIn("loses nothing", self.flat.lower())
        readme = " ".join((ROOT / "README.md").read_text().split()).lower()
        self.assertNotIn("loses nothing", readme)


class TemplateBoardTest(unittest.TestCase):
    """010/240: the template scaffolds the per-item board, not the retired
    one-file form. Before this a repo adopted from the template started on a
    board the health sweep then had to convert, and no test saw it because the
    template's text was never read as a board. These tests read it as one: it
    is scaffolded into a temp dir and handed to the real `board.py --check`."""

    DOCS = TEMPLATES_DIR / "docs"
    REBUILD = ('python3 "${ATELIER_TOOLS:-$(git config hooks.atelierTools)}"'
               "/board.py --rebuild")

    def _scaffold(self) -> Path:
        tmp = Path(tempfile.mkdtemp(prefix="tpl-board-"))
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        shutil.copytree(self.DOCS, tmp / "docs",
                        ignore=shutil.ignore_patterns("decisions", "reviews"))
        return tmp

    def _board(self, flag: str, root: Path):
        return subprocess.run(
            [sys.executable, str(ROOT / "tools" / "board.py"), flag,
             "--root", str(root)], capture_output=True, text=True)

    def test_store_form_is_shipped(self):
        """The legend, one starter section with its README, one starter item
        and the generated index: the minimum store."""
        board = self.DOCS / "roadmap"
        self.assertTrue((board / "README.md").is_file())
        sections = [p for p in board.iterdir() if p.is_dir()]
        self.assertEqual(1, len(sections), "one starter section")
        self.assertTrue((sections[0] / "README.md").is_file())
        items = [p for p in sections[0].glob("*.md") if p.name != "README.md"]
        self.assertEqual(1, len(items), "one starter item")
        self.assertRegex(items[0].read_text(), r"^- \[ \] ")
        self.assertTrue((self.DOCS / "ROADMAP.md").is_file())

    def test_legend_names_the_childs_rebuild_command(self):
        legend = " ".join((self.DOCS / "roadmap" / "README.md")
                          .read_text().split())
        self.assertIn(" ".join(self.REBUILD.split()), legend)
        for state in ("`[ ]`", "`[~]`", "`[x]`", "`⏳`"):
            self.assertIn(state, legend)

    def test_no_template_sends_work_to_an_archive_file(self):
        """The one-file board's `ROADMAP-DONE.md` is retired; a done item
        stays in its own file. No template may name it as a place to move
        work to."""
        hits = [p.relative_to(TEMPLATES_DIR).as_posix()
                for p in TEMPLATES_DIR.rglob("*")
                if p.is_file() and "ROADMAP-DONE" in p.read_text()]
        self.assertEqual([], hits)

    def test_scaffolded_board_passes_the_board_check(self):
        """The index shipped in the template is the one `--rebuild` writes for
        the template's own tree, so a repo scaffolded from it starts green."""
        tmp = self._scaffold()
        r = self._board("--check", tmp)
        self.assertEqual(0, r.returncode, r.stdout + r.stderr)

    def test_shipped_index_equals_a_fresh_rebuild(self):
        tmp = self._scaffold()
        r = self._board("--rebuild", tmp)
        self.assertEqual(0, r.returncode, r.stdout + r.stderr)
        self.assertEqual((self.DOCS / "ROADMAP.md").read_text(),
                         (tmp / "docs" / "ROADMAP.md").read_text(),
                         "regenerate: board.py --rebuild --root "
                         "docs/build/templates")

    def test_a_hand_edited_index_fails_the_check(self):
        """The negative control: the pass above is not vacuous."""
        tmp = self._scaffold()
        idx = tmp / "docs" / "ROADMAP.md"
        idx.write_text(idx.read_text() + "\n- [ ] hand-typed\n")
        self.assertNotEqual(0, self._board("--check", tmp).returncode)

    def test_session_log_template_is_the_folder_form(self):
        """RECORD.md's form since `010/270` (2026-11-20): one file per
        session in docs/sessions/, the folder is the index, and no file lists
        it. The template ships the folder's README (the same words
        archivecut writes when it retires a repo's index) and no index."""
        self.assertFalse((self.DOCS / "SESSIONS.md").exists())
        readme = (self.DOCS / "sessions" / "README.md").read_text()
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import archivecut
        self.assertEqual(readme, archivecut.README_HEADER.rstrip("\n") + "\n")
        self.assertIn("The folder is the index.", readme)
        claude = (self.DOCS.parent / "CLAUDE.md").read_text()
        self.assertIn("The newest few files in `docs/sessions/`", claude)
        for name in ("CLAUDE.md", "CONTRIBUTING.md", "README.md",
                     "docs/ARCHITECTURE.md", "docs/ECONOMICS.md"):
            with self.subTest(name=name):
                self.assertNotIn("SESSIONS", (self.DOCS.parent / name).read_text())


DISPATCH_BRIEF = ROOT / "docs" / "method" / "session-open" / "dispatch-brief.md"


class DispatchBriefTest(unittest.TestCase):
    """docs/method/session-open/dispatch-brief.md — the bounds copied into
    every worker prompt. Nothing pinned them, so a line could be deleted or
    inverted with every test green (160/995 DB6). This pins the binding
    lines and the grounding table to each other and to CONCURRENCY.md; an
    edit that keeps these phrases still passes."""

    BINDING = (
        "Work only in <absolute worktree path>",
        "Scratch: <absolute scratch directory",
        'echo "exit=$?"',
        "Waits must be able to end.",
        "run `ccci wait`",
        "never `git add -A`",
        "Never the full suite",
        "Do not push, merge or open pull requests.",
        "Never kill by name pattern",
        "Write no review pointer",
        "End your final reply with the line: WORKER DONE: <branch>@<final sha>",
    )

    def setUp(self):
        text = DISPATCH_BRIEF.read_text()
        start = text.index("```text\n")
        end = text.index("```", start + 8)
        self.block = text[start:end]
        self.rows = re.findall(r"^\| (?!Line |---)(.+?) \| (.+) \|$", text[end:], re.M)

    def test_every_binding_line_is_in_the_block(self):
        flat = " ".join(self.block.split())
        for phrase in self.BINDING:
            self.assertIn(phrase, flat, f"the dispatch block lost {phrase!r}")

    def test_one_grounding_row_per_line(self):
        lines = re.findall(r"^- ", self.block, re.M)
        self.assertEqual(len(lines), len(self.BINDING))
        self.assertEqual(
            len(self.rows), len(lines),
            "each line of the dispatch block points at its grounding in the "
            "table below it — one row per line",
        )

    def test_every_row_grounds_in_a_section_that_exists(self):
        docs = {
            "CONCURRENCY.md": CONCURRENCY.read_text(),
            "RECORD.md": (ROOT / "docs" / "method" / "RECORD.md").read_text(),
        }
        for _, grounding in self.rows:
            home = "RECORD.md" if grounding.startswith("`RECORD.md`") else "CONCURRENCY.md"
            for section in re.findall(r"§ \*([^*]+)\*", grounding):
                self.assertIn(
                    "## " + section, docs[home],
                    f"the dispatch brief grounds a line in {home} § {section}, "
                    "which has no such heading",
                )


if __name__ == "__main__":
    unittest.main()
