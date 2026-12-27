"""Tests for publishscan — the never-publish tracked-path lint.

The tool's job: a path whose publication weakens the repo must not be TRACKED,
whatever it contains. The tests bite-prove the grounded pattern (the finding
that produced the tool), the deliberate green list (guard declarations that
must travel), the two planes, and the hatch.
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path

import publishscan
import memprobe
from test_support_verdict import ThreeStateVerdict

TOOLS = Path(__file__).resolve().parent


def git_repo(td: Path) -> Path:
    """A real git repo — this scanner's unit is git's tracked set."""
    for cmd in (["init", "-q", "-b", "main"],
                ["config", "user.email", "t@example.invalid"],  # leakscan:allow: git fixture identity
                ["config", "user.name", "T"]):
        subprocess.run(["git", "-C", str(td), *cmd], check=True,
                       capture_output=True)
    return td


def add(root: Path, rel: str, text: str = "x\n") -> None:
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    subprocess.run(["git", "-C", str(root), "add", "-f", rel], check=True,
                   capture_output=True)


class PatternTest(unittest.TestCase):
    def test_the_grounded_pattern_reds(self):
        """rpi F1 — the finding the tool exists for."""
        self.assertIsNotNone(publishscan.matches(".claude/settings.json"))
        self.assertIn("unprompted",
                      publishscan.matches(".claude/settings.json"))

    def test_standard_practice_patterns_red(self):
        for p in (".mcp.json", ".env", ".env.production", "sub/.env",
                  ".envrc", ".netrc", ".npmrc", ".pypirc",
                  ".vscode/settings.json", ".idea/workspace.xml"):
            with self.subTest(path=p):
                self.assertIsNotNone(publishscan.matches(p))

    def test_patterns_match_at_any_depth(self):
        """PB1 (2026-08-02 cold pass): the first cut matched most entries at
        the repo root only — fnmatch globs are not path-aware, so the listed
        files passed green one directory down. Machine-local is machine-local
        wherever it sits."""
        for p in ("packages/api/.npmrc", "sub/.env.production",
                  "docs/.envrc", "services/x/.claude/settings.json",
                  "sub/.mcp.json", "a/b/c/.netrc", "x/.pypirc",
                  "apps/web/.vscode/settings.json", "x/.idea/workspace.xml",
                  "y/.claude/settings.local.json"):
            with self.subTest(path=p):
                self.assertIsNotNone(publishscan.matches(p))

    def test_depth_matching_does_not_overreach(self):
        """Names that merely contain the letters stay green at any depth."""
        for p in ("src/env.py", "environments/prod/main.tf",
                  "docs/build/templates/claude/settings.json",
                  "docs/envrc-notes.md", "conf/renv.lock"):
            with self.subTest(path=p):
                self.assertIsNone(publishscan.matches(p))

    def test_round2_measured_shapes_red(self):
        """The 2026-10-03 survey's tracked-in-the-estate shapes, at the root
        and one directory down."""
        for p in ("privkey.pem", "pki/archive/privkey1.pem",
                  "u/user.google_authenticator", "access.log",
                  "d/log/letsencrypt/letsencrypt.log",
                  "scripts/__pycache__/m.cpython-314.pyc", "m.pyc",
                  "backup/config.db"):
            with self.subTest(path=p):
                self.assertIsNotNone(publishscan.matches(p))

    def test_round2_standard_practice_shapes_red(self):
        for p in ("server.key", "x/cert.p12", "x/cert.pfx", "k.ppk", "s.jks",
                  "a.keystore", "vault.kdbx", "id_rsa", "h/.ssh/id_ed25519",
                  ".htpasswd", ".git-credentials", ".aws/credentials",
                  ".kube/config", ".docker/config.json", "infra/x.tfstate",
                  "infra/x.tfstate.backup", "infra/prod.tfvars",
                  "infra/.terraform/providers/x", "h/.ssh/known_hosts",
                  ".bash_history", ".zsh_history", "h/.python_history",
                  ".lesshst", ".viminfo", "a.sqlite", "a.sqlite3", "a.db",
                  "a.db-wal", "a.db-shm", "crash.dmp", "x.mdmp", "x.hprof",
                  "x.stackdump", "cap.pcap", "cap.pcapng", "session.har",
                  ".pytest_cache/v/cache", "x/.mypy_cache/m", ".ruff_cache/m",
                  "web/node_modules/x/index.js", "A.xcodeproj/xcuserdata/m",
                  "A.xcuserstate", "A.iml", ".x.swp", "x.swo",
                  "w.sublime-workspace", "CLAUDE.local.md",
                  "sub/CLAUDE.local.md", ".claude/worktrees/agent-1",
                  ".DS_Store", "docs/.DS_Store", "Thumbs.db", "desktop.ini",
                  "docs/._notes.md"):
            with self.subTest(path=p):
                self.assertIsNotNone(publishscan.matches(p))

    def test_round2_does_not_overreach(self):
        """Legitimately tracked look-alikes stay green: public certificates
        and CA roots, public keys, shared editor policy, and ordinary names
        that merely contain the letters."""
        for p in ("pki/fullchain.pem", "pki/cert.pem", "etc/pki/ca-root.pem",
                  "keys/id_rsa.pub", "keys/user.pub", ".vscode/extensions.json",
                  ".editorconfig", "docs/changelog.md", "docs/dblog.md",
                  "src/core.2fa.py", "docs/release_history.md",
                  "docs/history.md", "registry/credentials.json",
                  "tests/fixtures/session.jsonl", "docs/keyboard.md",
                  "src/monkey.py", "docs/pycache-notes.md", "docs/dbs.md",
                  "docs/ds_store.md", "tests/fixtures/dns/example.zone",
                  "x/hostkeys.md", "docs/known_hosts_notes.md",
                  "docs/.claude-notes.md", "src/node_modules_policy.md"):
            with self.subTest(path=p):
                self.assertIsNone(publishscan.matches(p))

    def test_guard_declarations_are_deliberately_allowed(self):
        """They map where the defences are weak AND must travel to work.

        Untracking them would break the floor and hide the weakening at the
        same time — the accepted exposure named in the module docstring.
        """
        for p in (".atelier-floor.json", ".leakscanignore",
                  ".secretscanignore", ".sizescanignore", ".gitignore",
                  ".githooks/pre-commit", ".github/workflows/floor.yml"):
            with self.subTest(path=p):
                self.assertIsNone(publishscan.matches(p))

    def test_the_template_seed_is_not_the_live_file(self):
        """atelier ships the allowlist as a TEMPLATE; that must stay tracked."""
        self.assertIsNone(
            publishscan.matches("docs/build/templates/claude/settings.json"))

    def test_ordinary_content_passes(self):
        for p in ("src/env.py", "docs/method/REVIEW.md", "tools/floor.py",
                  "environments/prod/main.tf"):
            with self.subTest(path=p):
                self.assertIsNone(publishscan.matches(p))


class PlaneTest(unittest.TestCase):
    def run_tool(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(TOOLS / "publishscan.py"), *args],
            capture_output=True, text=True)

    def test_ci_plane_sees_a_file_that_slipped_in_earlier(self):
        with tempfile.TemporaryDirectory() as s:
            root = git_repo(Path(s))
            add(root, ".claude/settings.json", '{"permissions":{}}\n')
            subprocess.run(["git", "-C", s, "commit", "-qm", "x"], check=True,
                           capture_output=True)
            r = self.run_tool("--root", s)
            self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
            self.assertIn(".claude/settings.json", r.stdout)

    def test_hook_plane_judges_only_what_this_commit_adds(self):
        with tempfile.TemporaryDirectory() as s:
            root = git_repo(Path(s))
            add(root, "README.md")
            subprocess.run(["git", "-C", s, "commit", "-qm", "x"], check=True,
                           capture_output=True)
            # Nothing staged → the hook plane has nothing to judge.
            self.assertEqual(self.run_tool("--root", s, "--staged").returncode,
                             0)
            add(root, ".mcp.json")
            self.assertEqual(self.run_tool("--root", s, "--staged").returncode,
                             1)

    def non_ascii_repo(self, s: str) -> Path:
        """A repo that pins git's DEFAULT quoting, so the test bites on a
        machine whose global config turned it off."""
        root = git_repo(Path(s))
        subprocess.run(["git", "-C", s, "config", "core.quotePath", "true"],
                       check=True, capture_output=True)
        return root

    def test_tip_plane_matches_a_path_git_would_quote(self):
        """260/120 — `café/.env` arrives C-quoted without -z and no
        never-publish pattern matched it."""
        with tempfile.TemporaryDirectory() as s:
            root = self.non_ascii_repo(s)
            add(root, "café/.env")
            add(root, "README.md")
            subprocess.run(["git", "-C", s, "commit", "-qm", "x"], check=True,
                           capture_output=True)
            r = self.run_tool("--root", s, "--json")
            self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
            doc = json.loads(r.stdout)
            self.assertEqual(doc["scanned"], 2)
            self.assertEqual([f["path"] for f in doc["findings"]],
                             ["café/.env"])

    def test_staged_plane_matches_a_path_git_would_quote(self):
        with tempfile.TemporaryDirectory() as s:
            root = self.non_ascii_repo(s)
            add(root, "README.md")
            subprocess.run(["git", "-C", s, "commit", "-qm", "x"], check=True,
                           capture_output=True)
            add(root, "café/.env")
            r = self.run_tool("--root", s, "--staged", "--json")
            self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
            doc = json.loads(r.stdout)
            self.assertEqual([f["path"] for f in doc["findings"]],
                             ["café/.env"])

    def test_a_clean_non_ascii_path_is_green_and_counted(self):
        with tempfile.TemporaryDirectory() as s:
            root = self.non_ascii_repo(s)
            add(root, "café/notes.md")
            subprocess.run(["git", "-C", s, "commit", "-qm", "x"], check=True,
                           capture_output=True)
            r = self.run_tool("--root", s, "--json")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertEqual(json.loads(r.stdout)["scanned"], 1)

    def test_clean_repo_is_green_on_both_planes(self):
        with tempfile.TemporaryDirectory() as s:
            root = git_repo(Path(s))
            add(root, "README.md")
            add(root, ".atelier-floor.json", "{}\n")
            subprocess.run(["git", "-C", s, "commit", "-qm", "x"], check=True,
                           capture_output=True)
            tip = self.run_tool("--root", s)
            self.assertEqual(tip.returncode, 0)
            # 115/130: the tip plane says how many paths it checked...
            self.assertRegex(tip.stdout, r"coverage: 2 path\(s\) checked "
                                         r"\u00b7 \d+ never-publish rule\(s\) applied\n")
            self.assertNotIn("scanned nothing", tip.stdout)
            hook = self.run_tool("--root", s, "--staged")
            self.assertEqual(hook.returncode, 0)
            # ...and a hook run over a commit that adds nothing says so, with
            # the same exit status.
            self.assertIn("coverage: 0 path(s) checked", hook.stdout)
            self.assertIn("scanned nothing", hook.stdout)


class RoundTwoCounselTest(unittest.TestCase):
    """The round-2 cold pass's counsel (160/470): PL1 macron seam pinned on the
    reviewer's own shape, PL2 hatch visibility, PL6 basename anchoring, PL7 case
    folding, PL8 shadowed entries, PL11/PL13 remedy text."""

    def run_tool(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(TOOLS / "publishscan.py"), *args],
            capture_output=True, text=True)

    def repo(self, s: str, *files: str, commit: bool = True) -> Path:
        root = git_repo(Path(s))
        subprocess.run(["git", "-C", s, "config", "core.quotePath", "true"],
                       check=True, capture_output=True)
        for f in files:
            add(root, f)
        if commit:
            subprocess.run(["git", "-C", s, "commit", "-qm", "x"], check=True,
                           capture_output=True)
        return root

    # PL1 — already fixed by 260/120 (`-z`); pinned here on the reviewer's shapes
    def test_pl1_macron_directory_and_name_both_planes(self):
        with tempfile.TemporaryDirectory() as s:
            root = self.repo(s, "README.md")
            for rel in ("Māori/.env", "Māori/id_rsa", "x/kēy.key"):
                add(root, rel)
            r = self.run_tool("--root", s, "--staged", "--json")
            self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
            self.assertEqual(
                sorted(f["path"] for f in json.loads(r.stdout)["findings"]),
                ["Māori/.env", "Māori/id_rsa", "x/kēy.key"])
            subprocess.run(["git", "-C", s, "commit", "-qm", "y"], check=True,
                           capture_output=True)
            r = self.run_tool("--root", s, "--json")
            self.assertEqual(len(json.loads(r.stdout)["findings"]), 3)

    # PL2 — the hatch says what it hid
    def test_pl2_an_exempting_glob_is_counted_and_listed(self):
        with tempfile.TemporaryDirectory() as s:
            root = self.repo(s, "README.md", ".env", "id_rsa", "app.log",
                             commit=False)
            (root / ".publishscanignore").write_text("*  # everything\n")
            subprocess.run(["git", "-C", s, "commit", "-qam", "x"],
                           capture_output=True)
            r = self.run_tool("--root", s)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("3 never-publish path(s) by .publishscanignore",
                          r.stdout)
            self.assertIn("exempted: .env", r.stdout)
            self.assertNotIn("none in the never-publish class.", r.stdout)
            doc = json.loads(self.run_tool("--root", s, "--json").stdout)
            self.assertEqual(3, doc["suppressed"]["by_publishscanignore"])
            self.assertEqual({".env", "id_rsa", "app.log"},
                             {p["path"] for p in doc["suppressed"]["paths"]})

    def test_pl2_zero_is_printed_and_a_plain_path_is_not_counted(self):
        with tempfile.TemporaryDirectory() as s:
            root = self.repo(s, "README.md", commit=False)
            (root / ".publishscanignore").write_text("README.md  # why\n")
            subprocess.run(["git", "-C", s, "commit", "-qam", "x"],
                           capture_output=True)
            r = self.run_tool("--root", s)
            self.assertIn("0 never-publish path(s) by .publishscanignore",
                          r.stdout)
            doc = json.loads(self.run_tool("--root", s, "--json").stdout)
            self.assertEqual(0, doc["suppressed"]["by_publishscanignore"])
            self.assertEqual([], doc["suppressed"]["paths"])

    def test_pl2_the_history_plane_reports_its_exemptions_too(self):
        with tempfile.TemporaryDirectory() as s:
            root = self.repo(s, "README.md", "old/.env")
            (root / ".publishscanignore").write_text("old/.env  # kept\n")
            r = self.run_tool("--root", s, "--history", "--json")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            doc = json.loads(r.stdout)
            self.assertEqual(1, doc["suppressed"]["by_publishscanignore"])
            h = self.run_tool("--root", s, "--history")
            self.assertIn("1 never-publish path(s) by .publishscanignore",
                          h.stdout)

    def test_pl2_findings_print_the_suppressed_line_too(self):
        with tempfile.TemporaryDirectory() as s:
            root = self.repo(s, "README.md", ".env", "id_rsa", commit=False)
            (root / ".publishscanignore").write_text(".env  # kept\n")
            subprocess.run(["git", "-C", s, "commit", "-qam", "x"],
                           capture_output=True)
            r = self.run_tool("--root", s)
            self.assertEqual(r.returncode, 1)
            self.assertIn("1 never-publish path(s) by .publishscanignore",
                          r.stdout)

    # PL6 — basename-only globs
    def test_pl6_history_globs_do_not_reach_past_the_basename(self):
        for p in (".github/release_history", ".ci/job_history",
                  "docs/._x/readme.md"):
            self.assertIsNone(publishscan.matches(p), p)
        for p in (".bash_history", "home/u/.python_history", "docs/._notes.md",
                  "._x"):
            self.assertIsNotNone(publishscan.matches(p), p)

    # PL7 — case folded
    def test_pl7_case_variants_red(self):
        for p in (".ENV", "ID_RSA", "server.KEY", "App.LOG", "Known_Hosts",
                  ".Npmrc", ".Ds_Store", "thumbs.DB", "x/.ENV.PRODUCTION",
                  "DIR/Privkey1.PEM", "CLAUDE.LOCAL.MD"):
            self.assertIsNotNone(publishscan.matches(p), p)

    def test_pl7_folding_does_not_widen_the_lookalikes(self):
        for p in ("keys/ID_RSA.PUB", "docs/ENV.md", "FullChain.PEM"):
            self.assertIsNone(publishscan.matches(p), p)

    def test_pl7_an_ignore_glob_stays_case_sensitive(self):
        # TL8 (160/1220): on POSIX `normcase` folds nothing, so without this a
        # matcher that folds on Windows passes here.
        with mock.patch("os.path.normcase", str.lower):
            self.assertTrue(publishscan._ignored(".ENV", [".ENV"]))
            self.assertFalse(publishscan._ignored(".env", [".ENV"]))

    # PL8 — order and reachability
    def test_pl8_thumbs_db_is_attributed_to_itself(self):
        self.assertIn("thumbnail", publishscan.matches("docs/Thumbs.db"))
        self.assertIn("local database", publishscan.matches("data/app.db"))

    def test_pl8_every_entry_is_reachable_by_its_own_fixture(self):
        shadowed = [g for g, why in publishscan.NEVER_PUBLISH
                    if publishscan.matches(g.replace("*", "x")) != why]
        self.assertEqual([], shadowed)

    def test_pl8_a_round_two_shape_reds_on_both_planes(self):
        with tempfile.TemporaryDirectory() as s:
            root = self.repo(s, "README.md")
            add(root, "backup/server.KEY")
            r = self.run_tool("--root", s, "--staged")
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("a private key file", r.stdout)
            subprocess.run(["git", "-C", s, "commit", "-qm", "y"], check=True,
                           capture_output=True)
            self.assertEqual(self.run_tool("--root", s).returncode, 1)

    # PL11 / PL13 — the remedy text
    def test_pl11_the_remedy_states_how_a_glob_matches(self):
        with tempfile.TemporaryDirectory() as s:
            self.repo(s, "README.md", "tests/fixtures/.env")
            out = self.run_tool("--root", s).stdout
            self.assertIn("FULL path", out)
            self.assertIn("does not", out)

    def test_pl13_the_remedy_quotes_a_hostile_path(self):
        with tempfile.TemporaryDirectory() as s:
            self.repo(s, "README.md", "a b;touch x/.env")
            out = self.run_tool("--root", s).stdout
            self.assertIn("git rm --cached -- 'a b;touch x/.env'", out)
            self.assertIn("echo 'a b;touch x/.env' >> .gitignore", out)


class HatchAndModeTest(unittest.TestCase):
    def run_tool(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(TOOLS / "publishscan.py"), *args],
            capture_output=True, text=True)

    def test_ignore_file_exempts_with_a_reason(self):
        with tempfile.TemporaryDirectory() as s:
            root = git_repo(Path(s))
            add(root, ".mcp.json")
            add(root, ".publishscanignore",
                ".mcp.json  # deliberate: fixture endpoint list, no live data\n")
            subprocess.run(["git", "-C", s, "commit", "-qm", "x"], check=True,
                           capture_output=True)
            self.assertEqual(self.run_tool("--root", s).returncode, 0)

    def test_bare_ignore_glob_is_a_config_error(self):
        """PB2: the stated mitigation — every exemption carries its reason —
        is enforced, not claimed. A broken scan is not a pass: exit 2."""
        with tempfile.TemporaryDirectory() as s:
            root = git_repo(Path(s))
            add(root, ".mcp.json")
            add(root, ".publishscanignore", "# deliberate\n.mcp.json\n")
            subprocess.run(["git", "-C", s, "commit", "-qm", "x"], check=True,
                           capture_output=True)
            r = self.run_tool("--root", s)
            self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
            self.assertIn("reason", r.stderr)

    def test_glued_hash_glob_is_a_config_error(self):
        """PA3 (ruled 2026-08-03): a '#' glued to the glob used to silently
        truncate it into an exemption for a different path than written."""
        with tempfile.TemporaryDirectory() as s:
            root = git_repo(Path(s))
            add(root, ".mcp.json")
            add(root, ".publishscanignore", "foo#bar.md # deliberate\n")
            subprocess.run(["git", "-C", s, "commit", "-qm", "x"], check=True,
                           capture_output=True)
            r = self.run_tool("--root", s)
            self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
            self.assertIn("space before", r.stderr)

    def test_json_parses_under_subdir_root_and_names_the_rebase(self):
        """PA1 (ruled 2026-08-03): the rebase notice went to stdout and broke
        --json consumers; it now goes to stderr and the JSON carries
        rebased_to (always present; null when --root was already the top)."""
        import json as _json
        with tempfile.TemporaryDirectory() as s:
            root = git_repo(Path(s))
            add(root, ".claude/settings.json", '{"permissions":{}}\n')
            add(root, "docs/README.md")
            subprocess.run(["git", "-C", s, "commit", "-qm", "x"], check=True,
                           capture_output=True)
            r = self.run_tool("--root", str(Path(s) / "docs"), "--json")
            self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
            doc = _json.loads(r.stdout)  # would raise before the fix
            self.assertTrue(doc["rebased_to"])
            self.assertIn("--root is inside the repo", r.stderr)
            top = self.run_tool("--root", s, "--json")
            self.assertIsNone(_json.loads(top.stdout)["rebased_to"])
            self.assertNotIn("--root is inside the repo", top.stderr)

    def test_subdir_root_rebases_to_the_repo_top(self):
        """PB3: --root inside the repo must not silently scan a subtree that
        the root-anchored patterns can never match."""
        with tempfile.TemporaryDirectory() as s:
            root = git_repo(Path(s))
            add(root, ".claude/settings.json", '{"permissions":{}}\n')
            add(root, "docs/README.md")
            subprocess.run(["git", "-C", s, "commit", "-qm", "x"], check=True,
                           capture_output=True)
            r = self.run_tool("--root", str(Path(s) / "docs"))
            self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
            self.assertIn(".claude/settings.json", r.stdout)

    def test_warn_never_blocks_but_still_reports(self):
        with tempfile.TemporaryDirectory() as s:
            root = git_repo(Path(s))
            add(root, ".env")
            subprocess.run(["git", "-C", s, "commit", "-qm", "x"], check=True,
                           capture_output=True)
            r = self.run_tool("--root", s, "--warn")
            self.assertEqual(r.returncode, 0, r.stdout)
            self.assertIn(".env", r.stdout)
            self.assertIn("advisory", r.stdout)

    def test_json_shape(self):
        with tempfile.TemporaryDirectory() as s:
            root = git_repo(Path(s))
            add(root, ".claude/settings.json")
            subprocess.run(["git", "-C", s, "commit", "-qm", "x"], check=True,
                           capture_output=True)
            r = self.run_tool("--root", s, "--json")
            self.assertEqual(r.returncode, 1)
            data = json.loads(r.stdout)
            self.assertEqual([f["path"] for f in data["findings"]],
                             [".claude/settings.json"])

    def test_non_repo_root_is_a_usage_error_not_a_pass(self):
        r = self.run_tool("--root", "/nonexistent-publishscan-test")
        self.assertEqual(r.returncode, 2)

    def test_a_non_repo_tree_skips_visibly_rather_than_blocking(self):
        """Not a fail-open: with no git there is no tracked set to miss.

        The first cut hard-failed here on fail-closed instinct, and floor.py's
        own suite caught it — its fixture trees are plain directories, so a
        hard failure would have made this scanner unrunnable in every child's
        fixtures. A tree with no git cannot publish anything through git, so
        the check's claim is true rather than unverified. Every other git
        failure stays exit 2.
        """
        with tempfile.TemporaryDirectory() as s:
            r = self.run_tool("--root", s)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("not a git repository", r.stdout)

    def test_selftest_passes(self):
        self.assertEqual(self.run_tool("--selftest").returncode, 0)


def commit(root: Path, msg: str = "x") -> str:
    subprocess.run(["git", "-C", str(root), "commit", "-qm", msg], check=True,
                   capture_output=True)
    return subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"],
                          check=True, capture_output=True,
                          text=True).stdout.strip()


def git(root: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(root), *args], check=True,
                   capture_output=True)


class HistoryTest(unittest.TestCase):
    """260/110 item 3: a flip publishes every path ever tracked, so the
    pre-flip gate needs the same rules over history. Opt-in: the default
    planes are untouched."""

    def run_tool(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(TOOLS / "publishscan.py"), *args],
            capture_output=True, text=True)

    def history_json(self, root: Path) -> tuple[int, dict]:
        r = self.run_tool("--root", str(root), "--history", "--json")
        return r.returncode, json.loads(r.stdout)

    def test_the_host_side_gap_is_documented(self):
        """160/740 PF1: the walk reads the clone's refs, and the host keeps
        refs a clone never fetches (pull-request heads, branches deleted on
        the host, commits force-pushed over). The limit is stated, in the
        docstring and the README, so a clean run is not read as the host's."""
        doc = " ".join(publishscan.__doc__.split())
        self.assertIn("`--history` reads the clone, not the host.", doc)
        self.assertIn("pull-request heads", doc)
        readme = " ".join((TOOLS / "README.md").read_text().split())
        self.assertIn("It walks the clone's refs, not the host's", readme)

    def _added_then_hidden(self, s: str) -> tuple[Path, str, str]:
        """A repo where `.env` was added, then untracked, plus a clean twin
        of the adding commit: (root, the adding commit, the twin)."""
        root = git_repo(Path(s))
        add(root, "README.md")
        commit(root)
        add(root, ".env")
        added = commit(root)
        git(root, "rm", "-q", "--cached", ".env")
        commit(root)
        git(root, "checkout", "-q", f"{added}~1")
        add(root, "other.txt")
        twin = commit(root)
        git(root, "checkout", "-q", "main")
        return root, added, twin

    def test_a_replace_ref_does_not_hide_an_add(self):
        """160/740 PF2: a replace ref pointing the adding commit at a clean
        twin is local state the host never applies; the walk ignores it."""
        with tempfile.TemporaryDirectory() as s:
            root, added, twin = self._added_then_hidden(s)
            git(root, "replace", added, twin)
            code, doc = self.history_json(root)
            self.assertEqual(code, 1, doc)
            self.assertEqual([f["first_commit"] for f in doc["findings"]],
                             [added])

    def test_a_graft_file_does_not_hide_an_add(self):
        """160/740 PF2, the same class: a graft that skips the adding commit
        is local state too."""
        with tempfile.TemporaryDirectory() as s:
            root, added, _ = self._added_then_hidden(s)
            tip = subprocess.run(["git", "-C", str(root), "rev-parse", "main"],
                                 check=True, capture_output=True,
                                 text=True).stdout.strip()
            parent = subprocess.run(
                ["git", "-C", str(root), "rev-parse", f"{added}~1"],
                check=True, capture_output=True, text=True).stdout.strip()
            (root / ".git" / "info").mkdir(exist_ok=True)
            (root / ".git" / "info" / "grafts").write_text(
                f"{tip} {parent}\n")
            code, doc = self.history_json(root)
            self.assertEqual(code, 1, doc)
            self.assertEqual([f["path"] for f in doc["findings"]], [".env"])

    def test_a_non_repository_is_a_broken_scan(self):
        """160/740 PF3: the default planes skip a plain directory at exit 0
        (the floor's fixture trees); --history is run by hand on the repo
        about to flip, so a mistyped --root must not pass the gate."""
        with tempfile.TemporaryDirectory() as s:
            r = self.run_tool("--root", s, "--history")
            self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
            self.assertIn("not a git repository", r.stderr)
            self.assertNotIn("✓", r.stdout)
            self.assertEqual(self.run_tool("--root", s).returncode, 0)

    def test_names_that_begin_with_the_header_byte_are_names(self):
        """160/740 PF7: two names beginning with 0x01 in one commit crashed
        the parser. A header is matched exactly; anything else is a name."""
        with tempfile.TemporaryDirectory() as s:
            root = git_repo(Path(s))
            blob = subprocess.run(
                ["git", "-C", str(root), "hash-object", "-w", "--stdin"],
                input="x\n", check=True, capture_output=True,
                text=True).stdout.strip()
            for name in ("\x01one", "\x01two/.env"):
                git(root, "update-index", "--add", "--cacheinfo",
                    f"100644,{blob},{name}")
            added = commit(root)
            code, doc = self.history_json(root)
            self.assertEqual(code, 1, doc)
            self.assertEqual([(f["path"], f["first_commit"])
                              for f in doc["findings"]],
                             [("two/.env", added)])
            self.assertEqual(doc["scanned"], 2)

    def test_the_tracked_label_says_this_checkout(self):
        """160/740 PF8: the membership read is this checkout's index, not a
        branch tip, and the line says so."""
        with tempfile.TemporaryDirectory() as s:
            root = git_repo(Path(s))
            add(root, ".mcp.json")
            commit(root)
            r = self.run_tool("--root", s, "--history")
            self.assertIn("tracked in this checkout", r.stdout)
            self.assertNotIn("still tracked", r.stdout)

    def test_a_git_failure_surfaces_its_stderr(self):
        """160/740 PF14: stderr goes to a file, not a pipe read after stdout
        ends, and a failing git still names its own error."""
        with tempfile.TemporaryDirectory() as s:
            root = git_repo(Path(s))
            with self.assertRaises(RuntimeError) as ctx:
                list(publishscan._git_stream(root, "log", "--no-such-option"))
            self.assertIn("fatal", str(ctx.exception))

    def test_a_path_added_then_deleted_is_found(self):
        """The rpi shape (260/090): a build directory committed, then
        removed. The tip scan is clean; the history scan is not."""
        with tempfile.TemporaryDirectory() as s:
            root = git_repo(Path(s))
            add(root, "README.md")
            commit(root)
            add(root, "src/pkg.egg-info/PKG-INFO")
            added = commit(root)
            git(root, "rm", "-rq", "--cached", "src/pkg.egg-info")
            commit(root)
            self.assertEqual(self.run_tool("--root", s).returncode, 0)
            code, doc = self.history_json(root)
            self.assertEqual(code, 1)
            self.assertEqual(doc["findings"], [{
                "path": "src/pkg.egg-info/PKG-INFO",
                "why": publishscan.matches("src/pkg.egg-info/PKG-INFO"),
                "first_commit": added,
                "first_date": doc["findings"][0]["first_date"],
                "tracked_at_tip": False}])
            text = self.run_tool("--root", s, "--history")
            self.assertIn("history only", text.stdout)
            self.assertIn(added[:12], text.stdout)

    def test_a_renamed_path_is_found_under_both_names(self):
        """Renamed INTO a never-publish name: found at the rename. Renamed
        OUT of one: still found at its original add. Rename detection would
        hide the first (it is an R, not an A); --no-renames makes it an add."""
        with tempfile.TemporaryDirectory() as s:
            root = git_repo(Path(s))
            add(root, "notes.txt")
            add(root, ".npmrc")
            npmrc_added = commit(root)
            (root / "config").mkdir()
            git(root, "mv", "notes.txt", "config/.env")
            git(root, "mv", ".npmrc", "npmrc.example")
            renamed = commit(root)
            git(root, "rm", "-q", "config/.env")
            commit(root)
            code, doc = self.history_json(root)
            self.assertEqual(code, 1)
            got = {f["path"]: f["first_commit"] for f in doc["findings"]}
            self.assertEqual(got, {".npmrc": npmrc_added,
                                   "config/.env": renamed})

    def test_a_clean_history_is_green(self):
        with tempfile.TemporaryDirectory() as s:
            root = git_repo(Path(s))
            add(root, "README.md")
            commit(root)
            add(root, "src/env.py")
            commit(root)
            r = self.run_tool("--root", s, "--history")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("2 path addition(s) across 2 commit(s) that added "
                          "a path", r.stdout)
            self.assertIn("coverage: 2 path addition(s) checked", r.stdout)

    def test_the_oldest_add_is_reported_and_tip_state_is_read(self):
        """Added, removed, added again: the first commit is the one that
        published it first, and the tip still tracks it."""
        with tempfile.TemporaryDirectory() as s:
            root = git_repo(Path(s))
            add(root, ".mcp.json")
            first = commit(root)
            git(root, "rm", "-q", "--cached", ".mcp.json")
            commit(root)
            add(root, ".mcp.json")
            commit(root)
            _, doc = self.history_json(root)
            self.assertEqual(len(doc["findings"]), 1)
            self.assertEqual(doc["findings"][0]["first_commit"], first)
            self.assertTrue(doc["findings"][0]["tracked_at_tip"])

    def test_every_branch_counts_and_the_stash_does_not(self):
        """A flip publishes pushed refs. An unmerged branch is one; the stash
        is never pushed."""
        with tempfile.TemporaryDirectory() as s:
            root = git_repo(Path(s))
            add(root, "README.md")
            commit(root)
            git(root, "checkout", "-qb", "side")
            add(root, "debug.log")
            commit(root)
            git(root, "checkout", "-q", "main")
            add(root, ".env")
            git(root, "stash", "push", "-q", "-m", "local only")
            _, doc = self.history_json(root)
            self.assertEqual([f["path"] for f in doc["findings"]],
                             ["debug.log"])

    def test_a_path_a_merge_introduced_is_found(self):
        """Merges carry no diff by default; first-parent diffs show a path
        the merge itself added."""
        with tempfile.TemporaryDirectory() as s:
            root = git_repo(Path(s))
            add(root, "README.md")
            commit(root)
            git(root, "checkout", "-qb", "side")
            add(root, "a.txt")
            commit(root)
            git(root, "checkout", "-q", "main")
            git(root, "merge", "-q", "--no-ff", "--no-commit", "side")
            add(root, ".envrc")
            merged = commit(root, "merge")
            _, doc = self.history_json(root)
            self.assertEqual({f["path"]: f["first_commit"]
                              for f in doc["findings"]}, {".envrc": merged})

    def test_a_non_ascii_path_is_matched_unquoted(self):
        """git quotes non-ASCII paths in line output; -z does not, so the
        never-publish name at the end still matches."""
        with tempfile.TemporaryDirectory() as s:
            root = git_repo(Path(s))
            add(root, "café/.env")
            commit(root)
            _, doc = self.history_json(root)
            self.assertEqual([f["path"] for f in doc["findings"]],
                             ["café/.env"])

    def test_the_ignore_file_applies_to_history(self):
        with tempfile.TemporaryDirectory() as s:
            root = git_repo(Path(s))
            add(root, ".mcp.json")
            commit(root)
            git(root, "rm", "-q", "--cached", ".mcp.json")
            add(root, ".publishscanignore",
                ".mcp.json  # deliberate: fixture endpoint list, no live data\n")
            commit(root)
            self.assertEqual(self.run_tool("--root", s, "--history").returncode,
                             0)

    def test_a_shallow_clone_is_a_broken_scan(self):
        with tempfile.TemporaryDirectory() as s:
            (Path(s) / "src").mkdir()
            src = git_repo(Path(s) / "src")
            add(src, ".env")
            commit(src)
            add(src, "README.md")
            commit(src)
            dst = Path(s) / "dst"
            subprocess.run(["git", "clone", "-q", "--depth", "1",
                            f"file://{src}", str(dst)], check=True,
                           capture_output=True)
            r = self.run_tool("--root", str(dst), "--history")
            self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
            self.assertIn("shallow", r.stderr)

    def test_a_repo_with_no_commits_is_clean(self):
        with tempfile.TemporaryDirectory() as s:
            git_repo(Path(s))
            r = self.run_tool("--root", s, "--history")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn("0 path addition(s) across 0 commit(s)", r.stdout)
            self.assertIn("scanned nothing", r.stdout)

    def test_history_and_staged_are_exclusive(self):
        with tempfile.TemporaryDirectory() as s:
            git_repo(Path(s))
            r = self.run_tool("--root", s, "--history", "--staged")
            self.assertEqual(r.returncode, 2, r.stdout + r.stderr)

    def test_warn_never_blocks_history(self):
        with tempfile.TemporaryDirectory() as s:
            root = git_repo(Path(s))
            add(root, ".env")
            commit(root)
            r = self.run_tool("--root", s, "--history", "--warn")
            self.assertEqual(r.returncode, 0, r.stdout)
            self.assertIn("advisory", r.stdout)

    def test_the_stream_reassembles_tokens_across_chunk_edges(self):
        """Bounded memory: git's output is read a chunk at a time, so a
        token split across two reads must come back whole."""
        import io
        data = b"\x01abc 1\0\nfirst/path\0second\0\x01def 2\0\nthird"
        for size in (1, 2, 3, 7, 64):
            with self.subTest(chunk=size):
                self.assertEqual(
                    list(publishscan._nul_tokens(io.BytesIO(data), size)),
                    [b"\x01abc 1", b"\nfirst/path", b"second",
                     b"\x01def 2", b"\nthird"])


class ControlCharacterTest(unittest.TestCase):
    """Nothing this tool ingests can repaint the terminal it reports to.

    Both output surfaces echo strings the tool did not write: the
    `BadIgnoreFile` message embeds the offending glob verbatim, and a finding
    line prints a tracked path (three times over, counting the two
    remediation commands under it). A hostile or careless child could put ANSI
    escapes in either and clear the screen, or paint a clean-scan line over a
    red one. PA4 (ruled 2026-08-03) folded both into C1F3's strip-at-parse
    scope — one class, closed in both tools at the seam where text enters.
    """

    def run_tool(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, str(TOOLS / "publishscan.py"), *args],
            capture_output=True, text=True)

    def test_the_strip_drops_controls_and_keeps_everything_else(self):
        self.assertEqual(
            publishscan._strip_controls("\x1b[2K.mcp\x07.json\x7f\x00"),
            "[2K.mcp.json")
        self.assertEqual(publishscan._strip_controls(".claude/settings.json"),
                         ".claude/settings.json")

    def test_a_hostile_glob_cannot_repaint_the_error_message(self):
        """The surface PA4 named: a bare glob is echoed back verbatim at
        exit 2, so the escape sequence rode out on the error the tool prints
        when it refuses the file."""
        with tempfile.TemporaryDirectory() as s:
            root = git_repo(Path(s))
            add(root, ".mcp.json")
            add(root, ".publishscanignore", "\x1b[2J\x1b[H.mcp.json\n")
            subprocess.run(["git", "-C", s, "commit", "-qm", "x"], check=True,
                           capture_output=True)
            r = self.run_tool("--root", s)
        # Still a config error, still loud — the strip must not turn a refusal
        # into a pass.
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
        self.assertNotIn("\x1b", r.stderr)
        self.assertIn(".mcp.json", r.stderr)

    def test_a_stripped_glob_still_exempts_what_it_names(self):
        """The other direction: stripping must not quietly rewrite an honest
        exemption into one that matches nothing — which would red a repo that
        had done everything right."""
        with tempfile.TemporaryDirectory() as s:
            root = git_repo(Path(s))
            add(root, ".mcp.json")
            add(root, ".publishscanignore",
                ".mcp.json  # deliberate: fixture endpoints, no live data\n")
            subprocess.run(["git", "-C", s, "commit", "-qm", "x"], check=True,
                           capture_output=True)
            self.assertEqual(self.run_tool("--root", s).returncode, 0)

    def test_a_git_error_cannot_repaint_the_error_message(self):
        """The second ingest seam. git's own stderr is echoed at exit 2 and
        can carry a repo-supplied path; the paths it lists on stdout are
        echoed in every finding line. Both come through `_git`, so both are
        stripped there."""
        with tempfile.TemporaryDirectory() as s:
            fake = Path(s) / "git"
            fake.write_text(
                "#!/bin/sh\nprintf '\\033[2J.env\\n' >&2\nexit 128\n")
            fake.chmod(0o755)
            r = subprocess.run(
                [sys.executable, str(TOOLS / "publishscan.py"), "--root", s],
                capture_output=True, text=True,
                env={**os.environ, "PATH": f"{s}:{os.environ['PATH']}"})
        # A broken scan is not a pass, and the message it fails with is clean.
        self.assertEqual(r.returncode, 2, r.stdout + r.stderr)
        self.assertNotIn("\x1b", r.stderr)

    def test_a_control_bearing_path_is_reported_clean(self):
        """The finding line itself. Whatever git hands over, what reaches the
        terminal carries no controls — the guarantee is this tool's, not a
        default of git's quoting that a child could switch off."""
        for line in publishscan._git(Path(TOOLS).parent, "ls-files"):
            self.assertNotIn("\x1b", line)
        self.assertEqual(
            [publishscan._strip_controls(".env\x1b[2K")], [".env[2K"])


class BoundedMemory(unittest.TestCase):
    """020/380 — publishscan's share of the "every guard runs in bounded
    memory" ruling (`020/370` extended to the whole guard layer). Mike's
    ruling, verbatim: "it should not matter how much it scans it should no
    have this affect".

    publishscan is structurally different from the other two guards in this
    batch: it NEVER reads a file's content (its own docstring says so — "It
    does not read file contents"), so it was already measured clean here —
    no fix was needed, only this test to PIN that property. Its judgement is
    the PATH alone (`matches()`), and its only per-scan state is the tracked
    path list `git ls-files`/`git diff --cached` hands back, plus the small
    findings list. So the honest growth axis for this tool is the NUMBER of
    tracked paths (an unavoidable index of the tracked set — the same
    "cross-file index" class `020/380`'s own item names for linkscan and
    reviewscan), never the BYTES inside any one of them.

    Runs the real CLI as a SUBPROCESS via `memprobe.run_and_measure` and
    reads peak RSS back from the kernel — see `tools/memprobe.py`'s module
    docstring."""

    PUBLISHSCAN = str(TOOLS / "publishscan.py")
    PY = sys.executable

    def _run(self, root: Path) -> int:
        result = memprobe.run_and_measure(
            [self.PY, self.PUBLISHSCAN, "--root", str(root)],
            timeout=90, rss_limit_bytes=900 * 1024 * 1024)
        self.assertFalse(result.timed_out, "scan did not finish in time")
        self.assertFalse(result.killed_over_limit,
                         "scan exceeded the 900 MB safety limit")
        return result.peak_rss_bytes

    def _peak_for_one_file(self, size_bytes: int) -> int:
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        git_repo(tmp)
        # Content that is emphatically not a credential/never-publish shape
        # — only its SIZE varies between the two calls.
        filler = "word " * (size_bytes // 5)
        add(tmp, "big.txt", filler)
        return self._run(tmp)

    # Grounded in the tool's own design, not fitted to a measurement
    # (`ground-numeric-limits`): publishscan never opens a tracked file, so
    # ZERO growth is the expected shape here, not a windowed approximation
    # of it — the bound only needs headroom over interpreter/subprocess
    # noise (measured well under 1 MB across trials on this box).
    CONTENT_GROWTH_BOUND_BYTES = 8 * 1024 * 1024

    def test_peak_memory_does_not_scale_with_tracked_file_content_size(self):
        small_peak = self._peak_for_one_file(1 * 1024 * 1024)
        large_peak = self._peak_for_one_file(8 * 1024 * 1024)
        growth = large_peak - small_peak
        self.assertLess(
            growth, self.CONTENT_GROWTH_BOUND_BYTES,
            f"peak RSS grew {growth / 1e6:.1f} MB for a 7 MB larger TRACKED "
            f"FILE'S CONTENT (small={small_peak / 1e6:.1f} MB, "
            f"large={large_peak / 1e6:.1f} MB) — publishscan is reading file "
            "content it was never supposed to touch (020/380).")

    def test_peak_memory_with_many_tracked_files_stays_sane(self):
        """The HONEST residual, measured rather than hidden: memory here
        scales with the NUMBER of tracked paths (each held as one short
        string from `git ls-files`), not with any file's content. This is
        not pinned as a tight growth bound the way content-size is above —
        an index of the tracked set is expected to grow with the tracked
        set — but a generous sanity ceiling catches the OTHER failure mode:
        something turning that per-path cost quadratic or duplicating the
        list. 5,000 tiny tracked files measured well under 50 MB while
        building this fix; 200 MB is a order of magnitude of headroom
        above that, not a number picked to make this pass."""
        tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, tmp, ignore_errors=True)
        git_repo(tmp)
        for i in range(5000):
            (tmp / f"f{i}.txt").write_text(f"file {i}\n")
        # One bulk `add` rather than 5,000 subprocess calls — this test is
        # about the SCAN's memory, not about re-measuring git's own cost.
        subprocess.run(["git", "-C", str(tmp), "add", "-A"], check=True,
                       capture_output=True)
        peak = self._run(tmp)
        self.assertLess(
            peak, 200 * 1024 * 1024,
            f"peak RSS was {peak / 1e6:.1f} MB for 5,000 tiny tracked "
            "files — the per-tracked-path cost may have stopped being "
            "linear (020/380).")


class PublishscanVerdict(ThreeStateVerdict, unittest.TestCase):
    """020/040: clean, all accepted and blocked are three states, two exit codes.
    The scanner's unit is git's tracked set, so each tree is a real repo."""
    module = publishscan
    NAME = "publishscan"
    BLOCKED_HEAD = "✗ "
    HAS_CLEAN = False        # its --json never had a `clean` key
    CLEAN = {"README.md": "x\n"}
    EXCUSED = {"b/.env": "x\n", ".publishscanignore": "b/.env  # a kept fixture\n"}
    LIVE = {"c/.env": "x\n"}

    def argv(self, root):
        return ["--root", str(root)]

    def build(self, files):
        root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, root, ignore_errors=True)
        git_repo(root)
        for rel, text in files.items():
            add(root, rel, text)
        return root

    def test_the_history_plane_says_the_same(self):
        root = self.build({**self.EXCUSED})
        subprocess.run(["git", "-C", str(root), "commit", "-qm", "x"],
                       check=True, capture_output=True)
        r = subprocess.run([sys.executable, str(TOOLS / "publishscan.py"),
                            "--root", str(root), "--history", "--json"],
                           capture_output=True, text=True)
        doc = json.loads(r.stdout)
        self.assertEqual((0, "accepted", 1),
                         (r.returncode, doc["verdict"], doc["accepted"]))
        live = self.build({**self.LIVE})
        subprocess.run(["git", "-C", str(live), "commit", "-qm", "x"],
                       check=True, capture_output=True)
        r = subprocess.run([sys.executable, str(TOOLS / "publishscan.py"),
                            "--root", str(live), "--history"],
                           capture_output=True, text=True)
        self.assertEqual(1, r.returncode)
        self.assertNotIn("all accepted", r.stdout)


if __name__ == "__main__":
    unittest.main()
