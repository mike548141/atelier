"""Stdlib-only tests for pdlistscan (no pytest needed): `python3 -m unittest`.

Board `160/630`, slice 3 of `320/810`. Real throwaway repos, because the scan
reads `.atelier-floor.json`, the list file and `git ls-files`. The date is
patched in process."""

import contextlib
import datetime
import io
import json
import subprocess
import sys
import tempfile
import unittest
import unittest.mock
from pathlib import Path

import pdlistscan as p

LIST = """# Personal data

## PD1 — the handle

- **Data:** `examplehandle`
- **Why held:** attribution.
- **Granted by:** his words.
- **May stand in:** `README.md`, `docs/PERSONAL-DATA.md`,
  and the record store `docs/records/*.md`.
"""

MARKER_LINE = "text <!-- leakscan:allow:email: a fixture address -->\n"


class Fixture(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory(prefix="pdlistscan-test-")
        self.root = Path(self._tmp.name).resolve()
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.email", "test@example.com")  # leakscan:allow: RFC-2606 fixture identity for a throwaway test repo
        self.git("config", "user.name", "Test")

    def tearDown(self):
        self._tmp.cleanup()

    def git(self, *args):
        subprocess.run(["git", "-C", str(self.root), *args], check=True,
                       capture_output=True, text=True)

    def write(self, rel, text):
        path = self.root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)

    def config(self, visibility=None):
        d = {"docs": "docs"}
        if visibility:
            d["visibility"] = visibility
        self.write(".atelier-floor.json", json.dumps(d))

    def commit_all(self):
        self.git("add", "-A")
        self.git("commit", "-q", "-m", "c")

    def run_main(self, *argv, on=None):
        when = on if on is not None else p.PERSONAL_DATA_WARN_UNTIL - datetime.timedelta(days=30)
        out = io.StringIO()
        with unittest.mock.patch.object(p, "_utc_today", return_value=when), \
                contextlib.redirect_stdout(out):
            code = p.main(["--root", str(self.root), *argv])
        return code, out.getvalue()


class ScopeTest(Fixture):
    def test_a_private_repo_is_out_of_scope_and_says_so(self):
        self.config("private")
        self.write("a.md", MARKER_LINE)
        self.commit_all()
        code, out = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 0, out)
        self.assertIn("not in scope", out)

    def test_a_repo_with_no_visibility_key_is_out_of_scope(self):
        self.config()
        self.write("a.md", MARKER_LINE)
        self.commit_all()
        code, out = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 0, out)
        self.assertIn("not in scope", out)

    def test_a_repo_with_no_config_is_out_of_scope(self):
        self.write("a.md", MARKER_LINE)
        self.commit_all()
        code, out = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 0, out)

    def test_an_unknown_visibility_is_a_broken_scan(self):
        # 160/1340 PN9: `"Public"` read as "not public" was a silent pass
        for value in ("Public", "PUBLIC", "internal"):
            self.config(value)
            self.commit_all()
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                code, _ = self.run_main()
            self.assertEqual(code, 2, value)
            self.assertIn("visibility", err.getvalue())

    def test_an_unreadable_config_is_a_broken_scan(self):
        self.write(".atelier-floor.json", "{not json")
        self.write("a.md", "x\n")
        self.commit_all()
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            code, _ = self.run_main()
        self.assertEqual(code, 2)


class PublicRepoTest(Fixture):
    def setUp(self):
        super().setUp()
        self.config("public")
        self.write("docs/PERSONAL-DATA.md", LIST)
        self.write("README.md", "hello\n")

    def test_clean_when_nothing_strays(self):
        self.commit_all()
        code, out = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 0, out)
        self.assertIn("clean", out)

    def test_a_missing_list_is_a_finding(self):
        (self.root / "docs/PERSONAL-DATA.md").unlink()
        self.commit_all()
        code, out = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 1, out)
        self.assertIn("no-list", out)

    def test_a_missing_list_is_a_finding_outside_a_repository_too(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / ".atelier-floor.json").write_text('{"visibility": "public"}')
            self.assertEqual(["no-list"], [f.kind for f in p.scan(root)])

    def test_a_marker_in_a_named_place_is_fine(self):
        self.write("docs/records/a.md", MARKER_LINE)
        self.commit_all()
        code, out = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 0, out)

    def test_a_marker_in_an_unnamed_place_is_a_finding(self):
        self.write("docs/other.md", MARKER_LINE)
        self.commit_all()
        code, out = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 1, out)
        self.assertIn("unlisted-marker", out)
        self.assertIn("docs/other.md:1", out)

    def test_a_network_only_marker_is_not_a_finding(self):
        self.write("docs/other.md", "x <!-- leakscan:allow:ipv4: a doc range -->\n")
        self.commit_all()
        code, _ = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 0)

    def test_a_listed_string_in_an_unnamed_place_is_a_finding(self):
        self.write("docs/other.md", "written by examplehandle today\n")
        self.commit_all()
        code, out = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 1, out)
        self.assertIn("unlisted-holder", out)
        self.assertIn("PD1", out)

    def test_a_listed_string_in_a_named_place_is_fine(self):
        self.write("docs/records/b.md", "by examplehandle\n")
        self.commit_all()
        code, _ = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 0)

    def test_the_list_itself_is_not_read_for_its_own_strings(self):
        self.commit_all()
        code, out = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 0, out)

    def test_an_unpinned_entry_contributes_no_strings(self):
        self.write("docs/PERSONAL-DATA.md", LIST.replace(
            "`examplehandle`", "`Given` (not pinned to files by the test)"))
        self.write("docs/other.md", "Given goes here\n")
        self.commit_all()
        code, _ = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 0)

    def test_tools_are_exempt_only_with_the_mechanism_present(self):
        self.write("tools/x.py", MARKER_LINE)
        self.write("tools/leakscan.py", "# a stub by the scanner's name\n")
        self.commit_all()
        code, _ = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 1, "a child's tools/ is read (160/1340 PN3)")
        self.as_atelier()
        code, _ = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 0, "atelier's own fixtures are not counted")

    def as_atelier(self):
        self.write("tools/leakscan.py", "# the scanner\n")
        self.write("tools/pins.py", "# the pins tool\n")
        self.write("docs/method/PROPAGATION.md", "# Propagation\n")
        self.commit_all()

    def test_a_listed_string_in_atelier_tools_is_a_finding(self):
        # 160/1340 PN3: the exemption is for markers, as the suite's test has it
        self.write("tools/x.py", "OWNER = 'examplehandle'\n")
        self.as_atelier()
        code, out = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 1, out)
        self.assertIn("tools/x.py:1", out)

    def test_a_marker_named_in_a_code_span_is_a_mention(self):
        # 160/1340 PN6: read as leakscan reads it
        self.write("docs/other.md", "Write `leakscan:allow:email: why` on the line.\n")
        self.commit_all()
        code, out = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 0, out)

    def test_an_unscoped_marker_over_personal_data_is_named_and_not_a_finding(self):
        # 160/1340 PN6: both scanners used to pass this without a word
        self.write("docs/other.md", "ask jo@shop-example.nz "  # leakscan:allow: an invented address
                                    "<!-- leakscan:allow: the owner -->\n"
                                    "at 10.1.2.3 <!-- leakscan:allow: a lab host -->\n")  # leakscan:allow: an invented address
        self.commit_all()
        code, out = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 0, out)
        self.assertIn("1 unscoped marker(s) excuse a personal-data shape", out)
        self.assertIn("docs/other.md:1.", out)
        self.assertEqual(json.loads(self.run_main("--json")[1])["unscoped_markers"],
                         ["docs/other.md:1"])

    def test_a_binary_file_is_counted_and_not_claimed(self):
        # 160/1340 PN7
        (self.root / "blob.bin").write_bytes(b"\0examplehandle")
        self.write("wide.txt", "")
        (self.root / "wide.txt").write_bytes("examplehandle".encode("utf-16"))
        self.commit_all()
        code, out = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 0, out)
        self.assertIn("skipped: 2 binary file(s) · 0 that could not be opened", out)
        self.assertEqual(json.loads(self.run_main("--json")[1])["skipped"],
                         {"binary": 2, "unopened": 0})

    def test_a_symlink_is_read_as_what_git_holds(self):
        # 160/1340 PN10: the file outside the tree is not this repo's content
        with tempfile.TemporaryDirectory(prefix="pdlistscan-out-") as td:
            outside = Path(td) / "outside.txt"
            outside.write_text("examplehandle\n")
            (self.root / "link.txt").symlink_to(outside)
            self.commit_all()
            code, out = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 0, out)
        (self.root / "link2.txt").symlink_to("examplehandle/x")
        self.commit_all()
        self.assertIn("link2.txt:1", self.run_main()[1])

    def test_a_control_character_in_a_path_is_not_printed_raw(self):
        # 160/1340 PN10
        self.write("docs/a\u202eb.md", MARKER_LINE)
        self.commit_all()
        _, out = self.run_main()
        self.assertIn("[unlisted-marker]", out)
        self.assertNotIn("\u202e", out)

    def test_a_finding_carries_its_namespaced_id(self):
        # 160/1340 PN11
        self.write("docs/other.md", MARKER_LINE)
        self.commit_all()
        self.assertIn("[pdlistscan:unlisted-marker]", self.run_main()[1])
        self.assertEqual(json.loads(self.run_main("--json")[1])["findings"][0]["id"],
                         "pdlistscan:unlisted-marker")

    INVENTED = "x = 'y'  # leakscan:allow:nz-address: invented, a made-up venue\n"

    def test_an_invented_marker_in_a_fixture_is_counted_and_not_a_finding(self):
        for rel in ("tests/data.py", "pkg/test_venues.py", "web/venue.test.js", "a/fixtures/v.json"):
            self.write(rel, self.INVENTED)
        self.commit_all()
        code, out = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 0, out)
        self.assertNotIn("unlisted-marker", out)
        self.assertIn("4 marker(s) in test or fixture files say their data is invented", out)

    def test_the_word_changes_nothing_outside_a_fixture(self):
        self.write("docs/other.md", self.INVENTED)
        self.write("src/contest.py", self.INVENTED)
        self.commit_all()
        _, out = self.run_main()
        self.assertEqual(out.count("[unlisted-marker]"), 2)

    def test_a_fixture_marker_that_does_not_say_invented_is_a_finding_and_is_told(self):
        self.write("tests/data.py", "x  # leakscan:allow:nz-phone: not invented, his number\n")
        self.commit_all()
        _, out = self.run_main()
        self.assertIn("[unlisted-marker]", out)
        self.assertIn("begin the marker's reason with the word `invented`", out)

    def test_a_listed_string_in_a_fixture_is_still_a_finding(self):
        self.write("tests/data.py", "examplehandle " + self.INVENTED)
        self.commit_all()
        self.assertIn("[unlisted-holder]", self.run_main()[1])

    def test_staged_reads_what_the_commit_will_hold(self):
        """PN13 (160/1340): the hook read the working copy, so a string staged and
        then reverted on disk was committed unseen, and one never staged was
        reported against a commit that does not carry it."""
        self.config("public")
        self.write("docs/PERSONAL-DATA.md", LIST)
        self.write("a.md", "clean\n")
        self.write("b.md", "clean\n")
        self.commit_all()
        self.write("a.md", "examplehandle\n")
        self.git("add", "a.md")
        self.write("a.md", "clean\n")
        self.write("b.md", "examplehandle\n")
        _, staged = self.run_main("--staged")
        self.assertIn("a.md:1", staged)
        self.assertNotIn("b.md:1", staged)
        _, disk = self.run_main()
        self.assertNotIn("a.md:1", disk)
        self.assertIn("b.md:1", disk)
        (self.root / "a.md").unlink()       # staged, then deleted from disk
        self.assertIn("a.md:1", self.run_main("--staged")[1])

    def test_staged_reads_the_staged_list(self):
        self.config("public")
        self.write("docs/PERSONAL-DATA.md", LIST)
        self.write("a.md", "examplehandle\n")
        self.commit_all()
        self.write("docs/PERSONAL-DATA.md", LIST.replace("`README.md`", "`a.md`"))
        self.assertNotIn("a.md:1", self.run_main()[1])
        self.assertIn("a.md:1", self.run_main("--staged")[1])
        self.git("add", ".")
        self.assertNotIn("a.md:1", self.run_main("--staged")[1])
        self.git("rm", "-q", "--cached", "docs/PERSONAL-DATA.md")
        self.assertIn("no-list", self.run_main("--staged")[1])

    def test_staged_reads_the_index_a_partial_commit_uses(self):
        self.config("public")
        self.write("docs/PERSONAL-DATA.md", LIST)
        self.write("a.md", "clean\n")
        self.commit_all()
        self.write("a.md", "examplehandle\n")
        self.git("add", "a.md")             # staged for some other commit
        other = str(self.root / ".git" / "partial-index")
        with unittest.mock.patch.dict("os.environ", {"GIT_INDEX_FILE": other}):
            self.git("read-tree", "HEAD")
            self.assertNotIn("a.md:1", self.run_main("--staged")[1])
        self.assertIn("a.md:1", self.run_main("--staged")[1])

    def test_an_untracked_file_is_not_read(self):
        self.commit_all()
        self.write("docs/untracked.md", MARKER_LINE)
        code, _ = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 0)

    def test_it_warns_before_the_date_and_blocks_from_it(self):
        self.write("docs/other.md", MARKER_LINE)
        self.commit_all()
        before = p.PERSONAL_DATA_WARN_UNTIL - datetime.timedelta(days=1)
        code, out = self.run_main(on=before)
        self.assertEqual(code, 0, out)
        self.assertIn("blocking from", out)
        self.assertIn("pdlistscan advisory: 1 finding(s)", out)
        code, out = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 1, out)
        self.assertIn("pdlistscan advisory: 0 finding(s)", out)

    def test_warn_passes_on_the_date(self):
        self.write("docs/other.md", MARKER_LINE)
        self.commit_all()
        code, out = self.run_main("--warn", on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 0, out)
        self.assertIn("pdlistscan advisory: 1 finding(s)", out)

    def test_json_shape(self):
        self.write("docs/other.md", MARKER_LINE)
        self.commit_all()
        code, out = self.run_main("--json", on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 1)
        d = json.loads(out)
        self.assertTrue(d["in_scope"])
        self.assertTrue(d["blocking"])
        self.assertEqual(d["findings"][0]["kind"], "unlisted-marker")


class UnreadFileTest(Fixture):
    """350/020 item 3: a tracked file over the size cap is named as not read,
    and the clean line stops claiming every place was checked."""

    CAP = 200

    def setUp(self):
        super().setUp()
        self.config("public")
        self.write("docs/PERSONAL-DATA.md", LIST)
        self.write("README.md", "hello\n")
        patch = unittest.mock.patch.object(p, "MAX_FILE_BYTES", self.CAP)
        patch.start()
        self.addCleanup(patch.stop)

    def big(self, rel, size):
        self.write(rel, MARKER_LINE + "x" * (size - len(MARKER_LINE) - 1) + "\n")

    def test_an_oversized_file_is_named_and_the_claim_is_dropped(self):
        self.big("docs/huge.md", self.CAP + 1)
        self.commit_all()
        code, out = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(0, code, out)           # it never blocked, and still does not
        self.assertNotIn("every listed place and marker checked", out)
        self.assertIn("1 tracked file(s) over", out)
        self.assertIn("NOT read", out)
        self.assertIn("docs/huge.md", out)

    def test_the_json_names_the_files_not_read(self):
        self.big("docs/huge.md", self.CAP + 1)
        self.commit_all()
        code, out = self.run_main("--json", on=p.PERSONAL_DATA_WARN_UNTIL)
        d = json.loads(out)
        self.assertEqual({"over_bytes": self.CAP, "files": ["docs/huge.md"]}, d["not_read"])

    def test_a_file_exactly_at_the_cap_is_read_and_its_marker_found(self):
        # the control: the boundary file is still read, so nothing is named
        self.big("docs/edge.md", self.CAP)
        self.commit_all()
        code, out = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(1, code, out)
        self.assertIn("unlisted-marker", out)
        self.assertNotIn("NOT read", out)

    def test_nothing_oversized_keeps_the_original_claim(self):
        self.commit_all()
        code, out = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(0, code, out)
        self.assertIn("every listed place and marker checked", out)
        self.assertNotIn("NOT read", out)
        code, out = self.run_main("--json", on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual([], json.loads(out)["not_read"]["files"])

    def test_findings_in_other_files_are_still_reported_beside_the_unread_note(self):
        self.big("docs/huge.md", self.CAP + 1)
        self.write("docs/other.md", MARKER_LINE)
        self.commit_all()
        code, out = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(1, code, out)
        self.assertIn("unlisted-marker", out)
        self.assertIn("docs/huge.md", out)


class CoverageLineTest(Fixture):
    """115/130: the run says what it opened, on the findings path as on the
    clean one; a repo that is not public says it is out of scope instead."""

    def test_clean_and_findings_runs_both_count_what_they_read(self):
        self.config("public")
        self.write("docs/PERSONAL-DATA.md", LIST)
        self.write("README.md", "hello\n")
        self.commit_all()
        code, out = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 0, out)
        # the floor config and the README; the list itself is never read
        self.assertIn("  coverage: 2 tracked file(s) opened \u00b7 2 line(s) read",
                      out)
        self.assertNotIn("scanned nothing", out)
        self.assertNotIn("not in scope here", out)   # 160/1380 VC7
        self.write("docs/other.md", MARKER_LINE)
        self.commit_all()
        code, out = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 1, out)
        self.assertIn("unlisted-marker", out)
        self.assertIn("coverage: 3 tracked file(s) opened", out)
        self.assertNotIn("not in scope here", out)

    def test_a_private_repo_says_not_in_scope_with_no_alarm(self):
        self.config("private")
        self.write("a.md", MARKER_LINE)
        self.commit_all()
        code, out = self.run_main(on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual(code, 0, out)
        self.assertIn("  coverage: 0 tracked file(s) opened \u00b7 0 line(s) read "
                      "\u2014 not in scope here: this repo does not declare "
                      "public visibility.", out)
        self.assertNotIn("scanned nothing", out)

    def test_json_carries_the_same_coverage(self):
        self.config("public")
        self.write("docs/PERSONAL-DATA.md", LIST)
        self.write("README.md", "hello\n")
        self.commit_all()
        code, out = self.run_main("--json", on=p.PERSONAL_DATA_WARN_UNTIL)
        self.assertEqual({"files_opened": 2, "lines_read": 2,
                          "scanned_nothing": False, "in_scope": True},
                         json.loads(out)["coverage"])


class DateAndSelftest(unittest.TestCase):
    def test_personal_scopes_are_real_leakscan_rules(self):
        import leakscan
        names = {r.name for r in leakscan.STRUCTURAL + leakscan.WITHDRAWN} | {"local-term"}
        self.assertEqual(p.PERSONAL_SCOPES - names, set())

    def test_the_date_is_read_strictly_before(self):
        d = p.PERSONAL_DATA_WARN_UNTIL
        self.assertTrue(p.warn_only_today(d - datetime.timedelta(days=1)))
        self.assertFalse(p.warn_only_today(d))

    def test_selftest_passes(self):
        r = subprocess.run([sys.executable, p.__file__, "--selftest"],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("selftest OK", r.stdout)


if __name__ == "__main__":
    unittest.main()
