"""Impact, the second axis (board `020/140`, E6d): the declaration, what it does to
a `secretscan` finding, and how `floor.py` reads and shows it.

Every value here is built at run time and opens nothing.
"""

import contextlib
import io
import json
import os
import random
import subprocess
import sys
import tempfile
import unittest
import unittest.mock
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import floor  # noqa: E402
import impact  # noqa: E402
import secretscan as ss  # noqa: E402
import test_secretscan as shapes  # noqa: E402

HEX = "0123456789abcdef" * 2           # one case: the low-confidence rule's shape
MIXED = "aB3dE5fG7hJ9kL1m" + "N3pQ5rS7tU9vW1xY"
NAME = "mesh_join_code"

# What each rule did before impact existed, written out by hand and not read from
# the code: the line every case below is held to.
BEFORE = {**{p.name: "block" for p in ss.NAMED},
          "assigned-secret": "block", "high-entropy": "block",
          "low-variety-entropy": "advisory", "exempt-private-key": "advisory"}


def declared(**levels):
    return impact.Impact(levels)


class Repo(unittest.TestCase):
    def setUp(self):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        self.root = Path(td.name).resolve()

    def put(self, rel, text):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    def config(self, doc):
        self.put(impact.CONFIG_NAME, doc if isinstance(doc, str) else json.dumps(doc))

    def declare(self, visibility="private", **levels):
        self.config({"visibility": visibility, "impact": {"secretscan": levels}})

    def scan(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = ss.main(["--root", str(self.root), *argv])
        return rc, out.getvalue(), err.getvalue()

    def scan_json(self, *argv):
        rc, out, _ = self.scan("--json", *argv)
        return rc, json.loads(out)


class TheDeclaration(Repo):
    def refused(self, doc, *says):
        """Both readers refuse it, in the same words, and neither scans."""
        self.config(doc)
        rc, out, err = self.scan()
        self.assertEqual((2, ""), (rc, out), doc)
        with self.assertRaises(floor.ConfigError) as got:
            floor.Config.load(self.root)
        for word in says:
            self.assertIn(word, err)
            self.assertIn(word, str(got.exception))

    def test_no_file_and_no_key_declare_nothing(self):
        self.assertFalse(impact.load(self.root)["secretscan"])
        self.config({"visibility": "private"})
        self.assertFalse(impact.load(self.root)["secretscan"])
        self.assertEqual({}, floor.Config.load(self.root).impact)

    def test_the_three_levels_load_in_both_readers(self):
        self.declare(mesh_join_code="estate", site_pin="repo", demo_seed="local")
        want = {"estate": 1, "repo": 1, "local": 1}
        self.assertEqual(want, impact.load(self.root)["secretscan"].counts())
        self.assertEqual({"secretscan": want}, floor.Config.load(self.root).impact)

    def test_an_unknown_or_misshapen_declaration_is_refused(self):
        block = lambda b: {"visibility": "private", "impact": b}  # noqa: E731
        for doc, word in (
                (block({"secretscan": {NAME: "huge"}}), "'huge'"),
                (block({"secretscan": {NAME: "Estate"}}), "'Estate'"),
                (block({"secretscan": {NAME: None}}), "None"),
                (block({"secretscan": {NAME: ["estate"]}}), "estate"),
                (block({"secretscan": {NAME: {"level": "estate"}}}), "level"),
                (block({"secretscan": {"estate": [NAME]}}), "'estate'"),
                (block({"secretscan": [NAME]}), "must be an object"),
                (block({"secretscan": {}}), "must be an object"),
                (block({}), "must be an object"),
                (block(None), "must be an object"),
                (block("estate"), "must be an object"),
                (block({"leakscan": {NAME: "estate"}}), "leakscan"),
                (block({NAME: "estate"}), NAME),
                (block({"secretscan": {"": "estate"}}), "name"),
                (block({"secretscan": {"ab": "estate"}}), "'ab'"),
                (block({"secretscan": {"a b c": "estate"}}), "'a b c'"),
                (block({"secretscan": {"*_code": "estate"}}), "_code"),
                (block({"secretscan": {"x" * 65: "estate"}}), "3 to 64"),
                (block({"secretscan": {NAME: "estate", "meshJoinCode": "local"}}),
                 "two spellings"),
                ({"Impact": {"secretscan": {NAME: "estate"}}}, "spell it"),
                ({"impacts": {"secretscan": {NAME: "estate"}}}, "spell it")):
            with self.subTest(doc=doc):
                self.refused(doc, word)

    def test_a_key_given_twice_is_refused_not_read_as_the_last(self):
        one = '{"secretscan": {"%s": "estate"}}' % NAME
        for text in (
                '{"visibility": "private", "impact": {"secretscan": '
                '{"%s": "estate", "%s": "local"}}}' % (NAME, NAME),
                '{"visibility": "private", "impact": %s, "impact": %s}'
                % (one, one.replace("estate", "local")),
                '{"visibility": "private", "impact": {"secretscan": {"%s": "estate"},'
                ' "secretscan": {"%s": "local"}}}' % (NAME, NAME),
                '{"visibility": "public", "impact": %s, "visibility": "private"}' % one):
            with self.subTest(text=text):
                self.refused(text, "twice")

    def test_an_unreadable_file_is_never_read_as_none(self):
        for text in ("{", "", "[1]", "\ufeff{}"):
            with self.subTest(text=text):
                self.refused(text, impact.CONFIG_NAME)
        (self.root / impact.CONFIG_NAME).write_bytes(b'{"docs": "\xff"}')
        self.assertEqual(2, self.scan()[0])
        os.remove(self.root / impact.CONFIG_NAME)
        os.symlink("nowhere", self.root / impact.CONFIG_NAME)
        self.assertEqual(2, self.scan()[0])

    def test_a_repo_that_is_not_private_may_write_class_words_only(self):
        for visibility in ("public", None):
            top = {"visibility": visibility} if visibility else {}
            with self.subTest(visibility=visibility):
                self.config({**top, "impact": {"secretscan": {
                    NAME: "estate", "fleetRootToken": "estate"}}})
                self.assertEqual(0, self.scan()[0])
                for name in ("examplehost_token", "nas02_token", "jo-token",
                             "token.example.org", "examplecorp_api_key", "host1_key"):
                    self.refused({**top, "impact": {"secretscan": {name: "estate"}}},
                                 "class words")
        # The same names stand in a private repo, which publishes nothing.
        self.declare(examplehost_token="estate", nas02_token="estate")
        self.assertEqual(0, self.scan()[0])

    def test_there_is_nowhere_to_write_free_text(self):
        self.refused({"visibility": "public", "impact": {"secretscan": {
            NAME: "estate", "why": "it opens examplehost"}}}, "why")


class TheNameOnALine(unittest.TestCase):
    def test_every_spelling_of_the_name_is_the_name(self):
        got = declared(mesh_join_code="estate")
        for line in (f"mesh_join_code: {HEX}", f"MESH_JOIN_CODE={HEX}",
                     f'"mesh-join-code": "{HEX}"', f"meshJoinCode = '{HEX}'",
                     f"MeshJoinCode({HEX})", f"PROD_MESH_JOIN_CODE={HEX}",
                     f"prodMeshJoinCode={HEX}", f"mesh_join_code_old: {HEX}",
                     f"mesh_join_code2: {HEX}", f"cfg['mesh_join_code'] = '{HEX}'",
                     f"--mesh-join-code {HEX}", f"| mesh.join.code | {HEX} |",
                     f"the mesh join code is {HEX}", f"{HEX}  # mesh_join_code",
                     f"meshjoincode: {HEX}"):
            with self.subTest(line=line):
                self.assertEqual("estate", got.of(line))

    def test_another_word_that_holds_it_is_not(self):
        got = declared(pin="estate")
        for line in (f"pinned: {HEX}", f"spin {HEX}", f"SPINNER={HEX}", f"mapping {HEX}"):
            with self.subTest(line=line):
                self.assertEqual("repo", got.of(line))
        self.assertEqual("estate", got.of(f"device_pin={HEX}"))

    def test_the_higher_of_two_names_stands(self):
        got = declared(demo_seed="local", mesh_join_code="estate")
        self.assertEqual("estate", got.of("demo_seed mesh_join_code"))
        self.assertEqual("estate", got.of("mesh_join_code demo_seed"))
        self.assertEqual("local", got.of("demo_seed"))


class TheComputation(unittest.TestCase):
    def test_the_whole_table(self):
        for confidence, levels in {
                "high": ("high", "high", "high"), "medium": ("high", "high", "high"),
                "low": ("high", "low", "low"),
                # a grade nobody defined is not `low`, so it blocks
                "": ("high", "high", "high"), "LOW": ("high", "high", "high")}.items():
            with self.subTest(confidence=confidence):
                self.assertEqual(levels, tuple(
                    ss.severity_of(confidence, x) for x in ("estate", "repo", "local")))

    def test_severity_and_response_cannot_be_passed_in_or_changed(self):
        with self.assertRaises(TypeError):
            ss.Finding("t", 1, "r", "named", "high", "x", severity="low")
        with self.assertRaises(TypeError):
            ss.Finding("t", 1, "r", "named", "high", "x", response="advisory")
        with self.assertRaises(AttributeError):
            ss.Finding("t", 1, "r", "named", "high", "x").response = "advisory"

    def test_only_the_advisory_tiers_own_rule_is_graded_low(self):
        self.assertEqual({"high", "medium"}, {p.confidence for p in ss.NAMED})
        self.assertEqual(["low"], [f.confidence for f in ss.scan_text("t", f"id {HEX}")])
        self.assertEqual(["medium"], [f.confidence for f in ss.scan_text("t", f"id {MIXED}")])


class NothingGoesBelowToday(Repo):
    """The ruling's floor, over the whole rule set."""

    LEVELS = (None, "local", "repo", "estate")

    def lines(self):
        """The corpus that reaches every rule of the ordinary path, each line with
        the declared name on it (after the text, so it changes no match)."""
        return [f"{line}  {NAME}" for line in (
            *shapes.GatesAreNecessary.POSITIVES, *(ln for _, ln in shapes.CANARIES),
            f"id {HEX}", f"id {MIXED}")]

    def test_every_rule_at_every_level(self):
        reached = set()
        numbered = list(enumerate(self.lines(), 1))
        bare = ss.scan_lines("t", numbered)
        for level in self.LEVELS:
            got = ss.scan_lines("t", numbered, impacts=(
                declared(mesh_join_code=level) if level else impact.NONE))
            with self.subTest(level=level):
                self.assertEqual([(f.line, f.rule, f.excerpt) for f in bare],
                                 [(f.line, f.rule, f.excerpt) for f in got],
                                 "a declaration adds and removes no finding")
                for f in got:
                    reached.add(f.rule)
                    want = "block" if level == "estate" else BEFORE[f.rule]
                    self.assertEqual(want, f.response, (level, f.rule))
        self.assertEqual(set(BEFORE) - {ss.EXEMPT_PRIVATE_KEY_RULE}, reached,
                         "the corpus must reach every rule, or this proves nothing")

    def test_every_rule_is_in_the_table_of_what_it_did_before(self):
        self.assertEqual({ss.canonical_rule(r) for r in ss.ALL_RULES}, set(BEFORE))

    def test_any_declaration_blocks_at_least_what_none_does(self):
        rng = random.Random(140)
        numbered = list(enumerate(shapes.GatesAreNecessary.lines(1500), 1))
        before = {(f.line, f.rule, f.excerpt)
                  for f in ss.scan_lines("t", numbered) if f.blocks}
        names = ("token", "sk", "github", "pass", "hex", "val", "secret", "api_key")
        for _ in range(12):
            got = impact.Impact({n: rng.choice(impact.LEVELS)
                                 for n in rng.sample(names, rng.randint(1, 5))})
            with self.subTest(levels=got.levels):
                now = {(f.line, f.rule, f.excerpt) for f in ss.scan_lines(
                    "t", numbered, impacts=got) if f.blocks}
                self.assertLessEqual(before, now)

    def test_a_private_key_in_an_exempt_file(self):
        key = shapes.pem_lines("PRIVATE KEY", shapes.synthetic_private_der("EC_PKCS8"))
        self.put(".secretscanignore", "# made-up fixtures\nfixtures/*\n")
        self.put("fixtures/t.txt", "\n".join([f"{NAME}: |", *key, ""]))
        self.put("fixtures/u.txt", f"{NAME} = {' '.join(key[:1])}\n" + "\n".join(key[1:]) + "\n")
        for level, blocking in ((None, 0), ("local", 0), ("repo", 0), ("estate", 1)):
            if level:
                self.declare(**{NAME: level})
            rc, doc = self.scan_json()
            with self.subTest(level=level):
                # u.txt names the key on the line the finding is reported at; in
                # t.txt the name is on the line above, which is not read.
                self.assertEqual((bool(blocking), blocking, 2 - blocking),
                                 (bool(rc), doc["counts"]["blocking"],
                                  doc["counts"]["advisory"]))


class ThroughMain(Repo):
    def test_estate_blocks_only_the_line_that_names_the_key(self):
        self.put("app.conf", f"{NAME} = {HEX}\ncommit {HEX}\n")
        rc, before = self.scan_json()
        self.assertEqual((0, 2), (rc, before["counts"]["advisory"]))
        self.assertEqual({"estate": 0, "repo": 0, "local": 0}, before["impact_declared"])
        self.declare(**{NAME: "estate"})
        rc, doc = self.scan_json()
        self.assertEqual((1, {"blocking": 1, "advisory": 1}), (rc, doc["counts"]))
        self.assertEqual({"estate": 1, "repo": 0, "local": 0}, doc["impact_declared"])
        self.assertEqual(
            [(1, "low", "estate", "high", "block"), (2, "low", "repo", "low", "advisory")],
            [(f["line"], f["confidence"], f["impact"], f["severity"], f["response"])
             for f in doc["findings"]])

    def test_the_report_says_why_it_blocked_and_never_the_name(self):
        self.put("app.conf", f"{NAME} = {HEX}\n")
        self.declare(**{NAME: "estate"})
        rc, out, _ = self.scan()
        self.assertEqual(1, rc)
        self.assertIn("app.conf:1  [low/entropy, impact estate] low-variety-entropy", out)
        self.assertIn("impact declared in .atelier-floor.json, by key name: "
                      "1 estate, 0 repo, 0 local", out)
        self.assertIn("what would only be", out)
        self.assertNotIn(NAME, out)
        self.assertNotIn(HEX, out)

    def test_with_nothing_declared_the_report_says_nothing_of_it(self):
        self.put("app.conf", f"k {MIXED}\nid {HEX}\n")
        rc, out, _ = self.scan()
        self.assertEqual(1, rc)
        self.assertIn("[medium/entropy] high-entropy", out)
        self.assertNotIn("impact", out)

    def test_a_marker_still_excuses_a_raised_finding(self):
        self.put("app.conf", f"{NAME} = {HEX}  # secretscan:allow:"
                 "low-variety-entropy: a made-up value\n")
        self.declare(**{NAME: "estate"})
        self.assertEqual(0, self.scan()[0])

    def test_the_staged_plane_agrees(self):
        git = lambda *a: subprocess.run(  # noqa: E731
            ["git", "-C", str(self.root), *a], check=True, capture_output=True)
        git("init", "-q")
        self.put("app.conf", f"{NAME} = {HEX}\n")
        git("add", "--", "app.conf")
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(self.root)
        self.assertEqual(0, self.scan("--staged")[0])
        self.declare(**{NAME: "estate"})
        self.assertEqual(1, self.scan("--staged")[0])
        self.config({"impact": {"secretscan": {NAME: "huge"}}})
        self.assertEqual(2, self.scan("--staged")[0])

    def test_one_line_of_many_findings_is_read_for_the_name_once(self):
        calls = []
        got = declared(mesh_join_code="estate")
        real, got.of = got.of, lambda line: calls.append(1) or real(line)
        found = ss.scan_lines("t", [(1, f"{NAME} " + f"{HEX} " * 50), (2, "x = 1")],
                              impacts=got)
        self.assertEqual((50, 1), (len(found), len(calls)))


class TheFloor(Repo):
    COUNTS = {"estate": 1, "repo": 0, "local": 0}
    NOTE = "impact declared by key name: 1 estate, 0 repo, 0 local"

    def test_the_line_says_so_and_moves_no_mark(self):
        for said in ({}, self.COUNTS):
            line = floor.render([floor.Result("secretscan", "enforced", 0, impact=said)],
                                "hook").splitlines()[1]
            with self.subTest(said=said):
                self.assertIn("✅ secretscan", line)
                self.assertEqual(bool(said), self.NOTE in line)

    def test_a_real_run_carries_it_and_blocks(self):
        self.put("docs/README.md", "# x\n")
        self.put("app.conf", f"{NAME} = {HEX}\n")
        self.declare(**{NAME: "estate"})
        cfg = floor.Config.load(self.root)
        only = [(floor.BY_NAME["secretscan"], "enforced")]
        with unittest.mock.patch.object(floor, "plan", return_value=only), \
                contextlib.redirect_stderr(io.StringIO()):
            got = floor.run("ci", self.root, Path(floor.__file__).parent, cfg, ci=False,
                            json_mode=True)
        self.assertEqual([(1, self.COUNTS, 0)], [(r.rc, r.impact, r.advisory) for r in got])

    def test_the_declarations_view_says_so_without_the_name(self):
        for visibility, levels in (("private", {}), ("private", {NAME: "estate"})):
            self.config({"visibility": visibility,
                         **({"impact": {"secretscan": levels}} if levels else {})})
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(0, floor.main(["--declarations", "--root", str(self.root)]))
            with self.subTest(levels=levels):
                self.assertEqual(bool(levels), self.NOTE in out.getvalue())
                self.assertNotIn(NAME, out.getvalue())
        report = floor.declarations_report(
            floor.Config.load(self.root), Path(floor.__file__).parent, self.root)
        self.assertEqual({"secretscan": self.COUNTS},
                         {e["name"]: e["impact"] for e in report["entries"] if e["impact"]})

    def test_a_bad_one_blocks_the_floor(self):
        self.config({"impact": {"secretscan": {NAME: "huge"}}})
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            self.assertEqual(1, floor.main(["--plane", "ci", "--root", str(self.root)]))
        self.assertIn("'huge'", err.getvalue())


if __name__ == "__main__":
    unittest.main()
