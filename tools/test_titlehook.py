"""Tests for tools/titlehook.py (board 210/710)."""
import json
import os
import subprocess
import sys
import tempfile
import unittest

HOOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "titlehook.py")
SID = "00000000-1111-2222-3333-444444444444"


class TitleHook(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.ud = os.path.join(self.t.name, "claude")
        os.makedirs(os.path.join(self.ud, "sessions"))
        self.env = dict(os.environ, CLAUDE_CONFIG_DIR=self.ud)
        self.env.pop("CLAUDE_CODE_SESSION_ID", None)
        with open(os.path.join(self.ud, "sessions", "9.json"), "w") as f:
            json.dump({"pid": 9, "sessionId": SID, "name": "infra-4c"}, f)

    def tearDown(self):
        self.t.cleanup()

    def hook(self, prompt, **extra):
        payload = dict({"session_id": SID, "prompt": prompt, "cwd": "/x/infra",
                        "hook_event_name": "UserPromptSubmit"}, **extra)
        r = subprocess.run([sys.executable, "-I", HOOK], input=json.dumps(payload),
                           capture_output=True, text=True, env=self.env, timeout=20)
        self.assertEqual(r.returncode, 0)
        out = r.stdout.strip()
        return json.loads(out)["hookSpecificOutput"]["sessionTitle"] if out else None

    def test_work_run_is_named_for_the_session_not_atelier(self):
        title = self.hook("/atelier:work run")
        self.assertEqual(title, "infra-4c · queue run")
        self.assertNotIn("telier", title)

    def test_typed_brief_joins_the_title(self):
        self.assertEqual(self.hook("/atelier:work run  NAS backup fixes\nmore lines"),
                         "infra-4c · queue run: NAS backup fixes")

    def test_long_brief_is_clipped_on_a_word(self):
        title = self.hook("/atelier:work run " + "progress the certificate rotation work " * 3)
        self.assertTrue(title.endswith("…"))
        self.assertLessEqual(len(title.split(": ", 1)[1]), 49)

    def test_other_labels(self):
        self.assertEqual(self.hook("/atelier:review run"), "infra-4c · review drain")

    def test_commands_that_say_nothing_about_the_work_are_left_alone(self):
        for p in ("/atelier:work", "/atelier:session close", "/atelier:session onramp",
                  "/atelier:worktree list", "/atelier:work runner", "fix the tab names",
                  "/atelier:workrun"):
            self.assertIsNone(self.hook(p), p)

    def test_a_paste_is_not_a_brief(self):
        self.assertEqual(self.hook("/atelier:work run\n<pasted_content id=\"a\">\nx\n"),
                         "infra-4c · queue run")

    def test_hand_set_title_is_never_overwritten(self):
        self.assertIsNone(self.hook("/atelier:work run", session_title="Black Friday buys"))

    def test_own_title_can_be_replaced_by_a_later_command(self):
        first = self.hook("/atelier:work plan")
        self.assertEqual(first, "infra-4c · queue plan")
        self.assertEqual(self.hook("/atelier:work run", session_title=first),
                         "infra-4c · queue run")

    def test_same_title_is_not_set_twice(self):
        first = self.hook("/atelier:work run")
        self.assertIsNone(self.hook("/atelier:work run", session_title=first))

    def test_no_registry_name_falls_back_to_the_folder(self):
        os.remove(os.path.join(self.ud, "sessions", "9.json"))
        self.assertEqual(self.hook("/atelier:work run"), "infra · queue run")

    def test_bad_input_is_silent(self):
        r = subprocess.run([sys.executable, "-I", HOOK], input="not json",
                           capture_output=True, text=True, env=self.env, timeout=20)
        self.assertEqual((r.returncode, r.stdout), (0, ""))


if __name__ == "__main__":
    unittest.main()
