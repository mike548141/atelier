"""Tests for ccstore.py, the Python half of the session-log reader (`490/030`).

It reads the same synthetic tree and the same expected answers as `ccstore.test.js`
(`fixtures/store/cases.json`), so the two cannot drift: a reading that one learns
and the other misses fails here or there. Everything is synthetic; the machine's own
Claude config folder is never read, every test points CLAUDE_CONFIG_DIR at a copy.

Run:  python3 -m unittest discover -s instruments -p 'test_ccstore.py' -v
"""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ccstore  # noqa: E402

FIXTURES = os.path.join(HERE, "fixtures", "store")
CASES = json.load(open(os.path.join(FIXTURES, "cases.json"), encoding="utf-8"))


def projects(rel=""):
    return os.path.join(FIXTURES, "projects", rel)


class ConfigFolder(unittest.TestCase):
    def test_the_variable_names_the_store_else_the_default(self):
        self.assertEqual(ccstore.config_dir({"CLAUDE_CONFIG_DIR": "/elsewhere/c"}), "/elsewhere/c")
        self.assertEqual(ccstore.projects_dir("/elsewhere/c"), "/elsewhere/c/projects")
        self.assertEqual(ccstore.config_dir({}), os.path.join(os.path.expanduser("~"), ".claude"))
        self.assertEqual(ccstore.config_dir({"CLAUDE_CONFIG_DIR": "~/c"}), os.path.join(os.path.expanduser("~"), "c"))
        self.assertEqual(ccstore.config_dir({"CLAUDE_CONFIG_DIR": ""}), os.path.join(os.path.expanduser("~"), ".claude"))


class FindingLogs(unittest.TestCase):
    def setUp(self):
        self.cfg = os.path.join(HERE, "fixtures", "store")

    def test_a_session_is_found_by_id_in_any_project_folder_and_nothing_else_is(self):
        rel = lambda ps: [os.path.relpath(p, projects()) for p in ps]  # noqa: E731
        for sid, want in CASES["find"]["present"].items():
            self.assertEqual(rel(ccstore.session_logs(sid, self.cfg)), [want], sid)
        for sid in CASES["find"]["absent"]:
            self.assertEqual(ccstore.session_logs(sid, self.cfg), [], repr(sid))

    def test_the_top_level_logs_are_every_sessions_own_and_none_of_a_subagents(self):
        self.assertEqual(rel_all(ccstore.top_level_logs(self.cfg)), CASES["find"]["top_level"])

    def test_a_sessions_subagent_logs_are_found_at_any_depth_and_no_stray_file_is(self):
        c = CASES["subagents"]
        got = ccstore.subagent_logs(projects(c["session"]))
        self.assertEqual([os.path.basename(p) for p in got], c["python"])
        self.assertEqual(ccstore.subagent_logs(projects(c["none"])), [])
        self.assertEqual(ccstore.subagent_logs(projects("-w-nowhere/x.jsonl")), [])
        with tempfile.TemporaryDirectory() as d:  # a log a level deeper is work too
            deep = os.path.join(d, "s", "subagents", "workflows", "w1")
            os.makedirs(deep)
            open(os.path.join(deep, "agent-c3.jsonl"), "w").close()
            self.assertEqual(ccstore.subagent_logs(os.path.join(d, "s.jsonl")), [os.path.join(deep, "agent-c3.jsonl")])

    def test_the_registry_of_running_sessions_is_its_json_files(self):
        self.assertEqual([os.path.basename(p) for p in ccstore.registry_files(self.cfg)], CASES["registry"])


class LastRecord(unittest.TestCase):
    def test_the_last_user_or_assistant_record_of_each_fixture(self):
        for c in CASES["last"]:
            got = ccstore.last_record(projects(c["file"]))
            self.assertEqual((got["type"], got["timestamp"], got.get("error")), (c["type"], c["timestamp"], c.get("error")), c["file"])

    def test_a_cut_tail_drops_its_torn_first_line_and_a_short_log_is_all_of_it(self):
        f = projects(CASES["records"]["file"])
        whole = ccstore.tail_lines(f, 10 ** 6)
        with open(f, encoding="utf-8") as fh:
            self.assertEqual(len(whole), len(fh.read().split("\n")))
        cut = ccstore.tail_lines(f, 330)
        self.assertTrue(2 <= len(cut) < len(whole))
        self.assertEqual(cut[-1], whole[-1])
        with self.assertRaises(OSError):
            ccstore.tail_lines(projects("nothing-here"), 100)

    def test_a_record_with_a_separator_inside_it_stays_one_line(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "x.jsonl")
            with open(p, "w", encoding="utf-8", newline="") as f:
                f.write(json.dumps({"type": "user", "t": "a\u2028b\x0bc"}, ensure_ascii=False) + "\n")
            self.assertEqual(ccstore.last_record(p)["t"], "a\u2028b\x0bc")
            self.assertEqual([o["type"] for _, o in ccstore.records(p)], ["user"])


def rel_all(paths):
    return [os.path.relpath(p, projects()) for p in paths]


class Records(unittest.TestCase):
    def test_a_log_is_read_as_records_unknown_kinds_kept_torn_lines_dropped(self):
        got = [o["type"] for _, o in ccstore.records(projects(CASES["records"]["file"]))]
        self.assertEqual(got, CASES["records"]["types"])
        for bad in ("", "null", "[1,2]", "12", '"s"', '{"type":"assistant","timest'):
            self.assertIsNone(ccstore.parse_record(bad), bad)

    def test_a_message_text_is_its_text_blocks_whatever_shape_the_content_takes(self):
        for c in CASES["text"]:
            self.assertEqual(ccstore.content_text(c["content"]), c["text"], c["content"])
        self.assertEqual(ccstore.message_text({"content": "x"}), "x")
        self.assertEqual(ccstore.message_text(None), "")


class TheTwoToolsLoadIt(unittest.TestCase):
    """Each tool is run through a symlink in another folder, as `instruments/install` installs it,
    and must still find ccstore.py beside the real file."""

    def test_a_tool_run_through_a_symlink_from_elsewhere_finds_the_module(self):
        for tool in ("ccfleet", "cclimitwatch"):
            with tempfile.TemporaryDirectory() as d:
                link = os.path.join(d, tool)
                os.symlink(os.path.join(HERE, tool), link)
                r = subprocess.run([sys.executable, link, "--help"], cwd=d, capture_output=True, text=True,
                                   env={**os.environ, "PYTHONPATH": ""})
                self.assertEqual(r.returncode, 0, r.stderr)

    def test_the_two_tools_read_what_the_fixtures_say(self):
        import importlib.machinery
        import importlib.util
        mods = {}
        for name in ("ccfleet", "cclimitwatch"):
            loader = importlib.machinery.SourceFileLoader(name, os.path.join(HERE, name))
            spec = importlib.util.spec_from_loader(name, loader)
            mods[name] = importlib.util.module_from_spec(spec)
            loader.exec_module(mods[name])
        env = {**os.environ, "CLAUDE_CONFIG_DIR": os.path.join(HERE, "fixtures", "store")}
        with mock.patch.dict(os.environ, env):
            self.assertEqual(mods["ccfleet"].config_dir(), mods["cclimitwatch"].config_dir())
            for sid, want in CASES["find"]["present"].items():
                self.assertEqual(rel_all(mods["ccfleet"].transcript_paths(sid)), [want])
            for c in CASES["last"]:
                got = mods["cclimitwatch"].last_message(projects(c["file"]))
                self.assertEqual((got["type"], got["timestamp"]), (c["type"], c["timestamp"]))
            stopped = mods["cclimitwatch"].find_stopped(mods["cclimitwatch"].config_dir(), 36500, now=None)
            self.assertEqual([s["session"] for s in stopped], ["33333333-cccc-4ccc-8ccc-000000000003"])
            self.assertEqual(stopped[0]["cwd"], "/w/gamma")


if __name__ == "__main__":
    unittest.main()
