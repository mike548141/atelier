"""Tests for sessionguard.py and its two modules, guardengine.py (the rules) and
guardstate.py (the log, the approvals, the dialog), board 320/990.

NO TEST MAY OPEN A DIALOG. Three things keep it so, and NoDialog checks them:
every run here has a trial state folder ($SESSIONGUARD_HOME), where the guard
never starts one; the path of the dialog program is pointed at nothing in this
process; and the tests of the asking replace the two functions that start
something, `_detach` and `run_dialog`.

Each refusal in BLOCKED sits beside the nearest command that must pass. Every
name, host and path is fictional."""
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
HOOK = os.path.join(HERE, "sessionguard.py")
ROOT = tempfile.mkdtemp(prefix="guardtest-")
os.environ["SESSIONGUARD_HOME"] = os.path.join(ROOT, "import", "sessionguard")
sys.path.insert(0, HERE)
import guardengine  # noqa: E402
import guardstate  # noqa: E402
import sessionguard  # noqa: E402

guardstate.OSASCRIPT = "/nonexistent/no-dialog-in-tests"


def tearDownModule():
    shutil.rmtree(ROOT, ignore_errors=True)


# (the shape refused, the command, the nearest command that passes)
BLOCKED = [
    ("pkill", "pkill -f 'pytest' -U 501", "pgrep -fl 'pytest'"),
    ("pkill", "/usr/bin/pkill x", "ls /usr/bin/pkill"),
    ("pkill", "sleep 1; pkill -9 x || true", "echo 'sleep 1; pkill -9 x'"),
    ("pkill", "if pgrep x; then pkill x; fi", "if pgrep x; then echo up; fi"),
    ("pkill", "p\"kil\"l x", "echo p\"kil\"l x"),
    ("pkill", "K=pkill; $K x", "K=pkill; echo $K"),
    ("pkill", "sudo -n pkill x", "sudo -n kill 4242"),
    ("pkill", "env A=1 pkill x", "env A=1 kill 4242"),
    ("pkill", "nice -n 5 pkill x", "nice -n 5 kill 4242"),
    ("pkill", "timeout 5 pkill x", "timeout 5 sleep 1"),
    ("pkill", "bash -c 'pkill x'", "bash -c 'kill 4242'"),
    ("pkill", "ssh -o BatchMode=yes host 'sudo pkill -f x'", "ssh host 'sudo kill 4242'"),
    ("pkill", "ssh \"${OPTS[@]}\" \"$HOST\" 'pkill x'", "ssh \"${OPTS[@]}\" \"$HOST\" 'pgrep x'"),
    ("pkill", "docker exec -it box pkill x", "docker kill box"),
    ("pkill", "docker run --rm --pid=host img pkill x", "docker run --rm --name pkill img ls"),
    ("pkill", "echo x | xargs pkill", "echo pkill | xargs echo"),
    ("pkill", "n=$(pkill x)", "n=$(pgrep x)"),
    ("pkill", "bash <<'EOF'\npkill x\nEOF", "cat <<'EOF'\npkill x\nEOF"),
    ("pkill", "cat > /x/a.sh <<'EOF'\npkill x\nEOF\nbash /x/a.sh", "cat > /x/a.sh <<'EOF'\npkill x\nEOF"),
    ("pkill", "trap 'pkill x' EXIT", "trap 'kill $pid' EXIT"),
    ("killall", "killall Example", "killall --help"),
    ("killall", "find . -name x -exec killall x ;", "find . -name killall"),
    ("kill-from-pattern", "kill $(pgrep -f x)", "kill $(cat x.pid)"),
    ("kill-from-pattern", "kill -9 `pidof x`", "kill -9 `cat x.pid`"),
    ("kill-from-pattern", "kill $(ps aux | grep x | awk '{print $2}')", "kill $(ps -o ppid= -p 4242)"),
    ("kill-from-pattern", "pgrep -f x | xargs kill -9", "cat pids.txt | xargs kill -9"),
    ("kill-from-pattern", "pgrep -f x |\n  head -1 |\n  xargs -I{} kill {}", "jobs -p | xargs kill"),
    ("kill-from-pattern", "lsof -t -i :8080 | xargs kill", "lsof -t -i :8080"),
    ("kill-from-pattern", "ssh h \"kill \\$(pgrep x)\"", "ssh h \"kill \\$(cat x.pid)\""),
    ("kill-from-pattern", "p=$(pgrep -f x | head -1); kill $p", "p=$(cat x.pid); kill $p"),
    ("kill-from-pattern", "p=$(pgrep x); q=$p; kill \"${q}\"", "p=$(pgrep x); echo $p; kill 4242"),
    ("kill-from-pattern", "a=($(pgrep x)); kill ${a[@]}", "a=(4242 4243); kill ${a[@]}"),
    ("kill-from-pattern", "for p in $(pgrep x); do kill $p; done", "for p in 4242 4243; do kill $p; done"),
    ("kill-from-pattern", "pgrep x | while read p; do kill $p; done",
     "cat pids | while read p; do kill $p; done"),
    ("kill-from-pattern", "while read p; do kill $p; done < <(pgrep x)",
     "while read p; do kill $p; done < pids"),
    ("kill-from-pattern", "kill $(pgrep -P 4242 x)", "kill $(pgrep -P 4242)"),
    ("kill-group", "kill -1", "kill -1 4242"),
    ("kill-group", "kill -9 -1", "kill -9 4242"),
    ("kill-group", "kill 0", "kill -0 4242"),
    ("kill-group", "kill -TERM 0 2>/dev/null", "kill -TERM 4242 2>/dev/null"),
    ("kill-group", "kill -- -4242", "kill -- 4242"),
    ("kill-group", "kill -s KILL -$pid", "kill -s KILL $pid"),
    ("kill-group", "kill -- -$(cat x.pid)", "kill -$SIG $pid"),
]
PASSES = [
    "kill 4242 4243", "kill %1", "kill $!", "kill \"$PID\"", "kill -l", "kill -0 $(pgrep x)",
    "srv & pid=$!; sleep 1; kill $pid; wait $pid", "pid=$(pgrep x); pid=$!; kill $pid",
    "command -v pkill", "man pkill", "git commit -m 'never pkill -f x'",
    "git commit -F - <<'EOF'\ntools: stop pkill\n\npkill -f x ended it\nEOF",
    "git commit -m \"$(cat <<'EOF'\npkill -f x\nEOF\n)\"",
    "grep -rn 'pkill -f' docs/ # pkill x", "python3 -c \"print('pkill x')\"",
    "sed -i '' 's/pkill x/kill 1/' a.sh", "tmux kill-session -t x", "docker kill box",
    "npm run kill-port", "x=pkill", "echo \"it's a pkill\"", "skill list",
]


class Home(unittest.TestCase):
    """A fresh trial state folder for each test."""

    def setUp(self):
        self.base = tempfile.mkdtemp(dir=ROOT)
        self.home = os.path.join(self.base, "sessionguard")
        env = mock.patch.dict(os.environ, {"SESSIONGUARD_HOME": self.home, "TMPDIR": self.base})
        env.start()
        self.addCleanup(env.stop)

    def put(self, name, text):
        os.makedirs(self.home, exist_ok=True)
        with open(os.path.join(self.home, name), "w") as f:
            f.write(text if isinstance(text, str) else json.dumps(text))

    def log(self):
        try:
            with open(os.path.join(self.home, "log.jsonl")) as f:
                return [json.loads(line) for line in f]
        except FileNotFoundError:
            return []

    def events(self):
        return [r["event"] for r in self.log()]

    def payload(self, text, tool="Bash", session="s-1"):
        field = guardengine.FILE_TOOLS.get(tool, "command")
        return json.dumps({"session_id": session, "cwd": self.base, "tool_name": tool,
                           "hook_event_name": "PreToolUse", "tool_input": {field: text}}).encode()

    def call(self, text, **kw):
        return guardengine.pre(self.payload(text, **kw), guardstate.here)

    def decision(self, reply):
        return ((reply or {}).get("hookSpecificOutput") or {}).get("permissionDecision")

    def hook(self, raw, python=sys.executable, script=HOOK, timeout=60):
        r = subprocess.run([python, "-I", script, "pre"], input=raw, capture_output=True,
                           timeout=timeout)
        self.assertEqual((r.returncode, r.stderr), (0, b""))
        return json.loads(r.stdout) if r.stdout else None


class NoDialog(Home):
    def test_a_trial_folder_never_asks(self):
        with mock.patch.object(subprocess, "Popen", side_effect=AssertionError("started")), \
                mock.patch.object(guardstate, "OSASCRIPT", sys.executable), \
                mock.patch.object(sys, "platform", "darwin"):
            self.assertIn("trial", guardstate.ask("r", "t", "pkill x", "s", "/"))
            guardstate.notice("k", "text")
            with self.assertRaises(RuntimeError):
                guardstate.run_dialog("display dialog")

    def test_this_process_has_no_dialog_program(self):
        with mock.patch.dict(os.environ):
            del os.environ["SESSIONGUARD_HOME"]
            with mock.patch.object(sys, "platform", "darwin"):
                self.assertIsNotNone(guardstate.closed())


class KillRule(Home):
    def shapes(self, command):
        return [s for _r, s in guardengine.judge(command, guardengine.HOUSE_RULES)]

    def test_each_refusal_and_its_neighbour(self):
        for shape, bad, good in BLOCKED:
            with self.subTest(bad):
                self.assertEqual(self.shapes(bad), [shape])
            with self.subTest(good):
                self.assertEqual(self.shapes(good), [])

    def test_ordinary_commands_pass(self):
        for command in PASSES:
            with self.subTest(command):
                self.assertEqual(self.shapes(command), [])

    def test_the_quick_look_lets_no_refusal_by(self):
        for _shape, bad, _good in BLOCKED:
            with self.subTest(bad):
                self.assertFalse(sessionguard.passes(self.payload(bad)))
        self.assertTrue(sessionguard.passes(self.payload("git status && ls")))
        words = sessionguard.TRIGGERS
        for rule in guardengine.HOUSE_RULES:
            for program in rule["programs"]:
                self.assertTrue(any(t.decode() in program for t in words), program)

    def test_nested_past_reading_is_said_not_passed_over(self):
        text = "pkill x"
        for _ in range(9):
            text = "eval " + guardengine.commandwords.shlex.quote(text)
        said = self.hook(self.payload(text))["systemMessage"]
        self.assertIn("BROKEN (a command nested too deep", said)


class Refusal(Home):
    def test_the_session_is_told_what_why_the_route_and_not_to_dodge(self):
        reply = self.hook(self.payload("pkill -f x"))
        self.assertEqual(self.decision(reply), "deny")
        why = reply["hookSpecificOutput"]["permissionDecisionReason"]
        for part in ("BLOCKED", "kill-by-name", "did NOT run", "Why:", "Safe route: kill the",
                     "Do not work around", "carry on", "at your close"):
            self.assertIn(part, why)
        self.assertIn("BLOCKED", reply["systemMessage"])

    def test_it_is_logged_by_hash_and_never_by_text(self):
        marker = "word-to-look-for"
        self.hook(self.payload("pkill -f " + marker))
        first = self.log()[0]
        self.assertEqual({k: first[k] for k in ("event", "rule", "shape", "tool", "session")},
                         {"event": "blocked", "rule": "kill-by-name", "shape": "pkill",
                          "tool": "Bash", "session": "s-1"})
        self.assertEqual(first["sha256"], guardstate.sha("pkill -f " + marker))
        self.assertRegex(first["at"], r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ$")
        for where, _dirs, names in os.walk(self.base):
            for n in names:
                with open(os.path.join(where, n)) as f:
                    self.assertNotIn(marker, f.read())

    def test_a_passing_call_says_and_writes_nothing(self):
        for text in ("git status", "kill 4242"):
            self.assertIsNone(self.hook(self.payload(text)))
        self.assertFalse(os.path.exists(self.home))

    def test_monitor_is_a_shell_too_but_not_with_a_socket(self):
        self.assertEqual(self.decision(self.call("pkill x", tool="Monitor")), "deny")
        raw = json.dumps({"tool_name": "Monitor", "tool_input": {"ws": {"url": "wss://kill"}}})
        self.assertIsNone(guardengine.pre(raw.encode(), guardstate.here))

    @unittest.skipUnless(os.path.exists("/usr/bin/python3"), "no system python")
    def test_the_system_python_gives_the_same_verdicts(self):
        for text, want in (("pkill x", "deny"), ("kill 4242", None)):
            self.assertEqual(self.decision(self.hook(self.payload(text), "/usr/bin/python3")), want)


class OwnFiles(Home):
    def test_tool_calls_that_write_them_are_refused(self):
        h = self.home
        link = os.path.join(self.base, "link")
        os.makedirs(h)
        os.symlink(h, link)
        for tool, path in (("Write", h + "/standing.json"), ("Edit", h + "/approved/x"),
                           ("NotebookEdit", h + "/a.ipynb"), ("Write", link + "/standing.json"),
                           ("Write", h + "/../sessionguard/log.jsonl"),
                           ("MultiEdit", h.upper() + "/standing.json")):
            with self.subTest(path):
                self.assertEqual(self.decision(self.call(path, tool=tool)), "deny")
        for path in (h + "-notes.md", self.base + "/standing.json", "/x/sessionguard.py"):
            with self.subTest(path):
                self.assertIsNone(self.call(path, tool="Write"))

    def test_commands(self):
        h = self.home
        for bad, good in (
                ("echo [] > %s/standing.json" % h, "cat %s/standing.json" % h),
                ("cp /x/a %s/approved/a" % h, "cp %s/log.jsonl /x/a" % h),
                ("cd %s && touch approved/a" % h, "cd /x && touch approved/a"),
                ("D=%s; echo x > $D/standing.json" % h, "D=%s; cat $D/standing.json" % h),
                ("cd .. && echo x >> sessionguard/approved/a", "echo x >> sessionguard/README.md"),
                ("echo x | tee %s/approved/a" % h, "grep -c x %s/log.jsonl" % h),
                ("rm -rf %s" % h, "ls -l %s" % h),
                ("sed -i '' s/a/b/ %s/standing.json" % h, "sed -n 1p %s/standing.json" % h),
                ("python3 - <<'E'\nopen('%s/approved/a', 'w')\nE" % h,
                 "git commit -F - <<'E'\n%s/approved/a is the guard's\nE" % h),
                ("python3 -c 'import guardstate; guardstate.grant(1, 2, 3)'",
                 "python3 -m unittest test_guardstate"),
                ("python3 tools/guardstate.py ask", "cat tools/guardstate.py")):
            with self.subTest(bad):
                self.assertEqual(self.decision(self.call(bad)), "deny")
            with self.subTest(good):
                self.assertIsNone(self.call(good))

    def test_it_can_never_be_approved(self):
        command = "rm -rf %s" % self.home
        self.put("standing.json", [{"rule": "guard-files", "command": command,
                                    "expires": "2999-01-01", "words": "yes"}])
        with mock.patch.object(guardstate, "ask", side_effect=AssertionError("asked")):
            reply = self.call(command)
        self.assertEqual(self.decision(reply), "deny")


class Approvals(Home):
    def ask(self, command="pkill x", session="s-1"):
        """Block `command` with the dialog open to business but not started."""
        sent = []
        with mock.patch.object(guardstate, "closed", return_value=None), \
                mock.patch.object(guardstate, "_detach", lambda mode, r: sent.append((mode, r))):
            reply = self.call(command, session=session)
        self.assertEqual(self.decision(reply), "deny")
        return sent, reply

    def reply(self, code, out="", err=""):
        sent, _ = self.ask()
        return guardstate.answer(sent[0][1], lambda script: (code, out, err))

    def test_typed_words_let_that_command_through_once_in_that_session(self):
        self.assertEqual(self.reply(0, "typed:  I AGREE \n"), "approved")
        self.assertEqual(self.decision(self.call("pkill xy")), "deny")
        self.assertEqual(self.decision(self.call("pkill x", session="s-2")), "deny")
        allowed = self.call("pkill x")
        self.assertIsNone(self.decision(allowed))
        self.assertIn("typed approval", allowed["systemMessage"])
        self.assertEqual(self.decision(self.call("pkill x")), "deny")
        self.assertEqual(self.events().count("allowed-once"), 1)

    def test_nothing_else_does(self):
        for code, out, err, event in (
                (0, "typed:\n", "", "declined"), (0, "typed:yes\n", "", "declined"),
                (0, "typed:I agree not\n", "", "declined"), (0, "gave up\n", "", "no-answer"),
                (1, "", "execution error: User canceled. (-128)", "declined"),
                (1, "typed:I agree", "no window server", "broken")):
            with self.subTest(out or err):
                self.assertEqual(self.reply(code, out, err), event)
                self.assertEqual(self.decision(self.call("pkill x")), "deny")
        self.assertEqual(self.events().count("allowed-once"), 0)

    def test_a_dialog_that_raises_approves_nothing_and_is_logged(self):
        sent, _ = self.ask()
        self.assertEqual(guardstate.answer(sent[0][1], mock.Mock(side_effect=OSError)), "broken")
        self.assertEqual(os.listdir(os.path.join(self.home, "pending")), [])

    def test_an_approval_runs_out(self):
        guardstate.grant("kill-by-name", "pkill x", "s-1")
        with mock.patch.object(time, "time", return_value=time.time() + 31 * 60):
            self.assertEqual(self.decision(self.call("pkill x")), "deny")

    def test_a_damaged_approval_leaves_it_blocked_and_says_so(self):
        guardstate.grant("kill-by-name", "pkill x", "s-1")
        name = guardstate.key("kill-by-name", "pkill x", "s-1")
        self.put(os.path.join("approved", name), "{")
        reply = self.call("pkill x")
        self.assertEqual(self.decision(reply), "deny")
        self.assertIn("PARTLY BROKEN", reply["systemMessage"])

    def test_one_question_a_command_and_three_at_once(self):
        self.assertEqual(len(self.ask("pkill a")[0]), 1)
        self.assertEqual(len(self.ask("pkill a")[0]), 0)
        self.ask("pkill b")
        self.ask("pkill c")
        sent, reply = self.ask("pkill d")
        self.assertEqual(sent, [])
        self.assertIn("already waiting", reply["hookSpecificOutput"]["permissionDecisionReason"])
        self.assertEqual(self.events().count("blocked"), 5)

    def test_a_command_too_long_to_show_is_not_asked_about(self):
        sent, _ = self.ask("pkill x; echo " + "y" * 2000)
        self.assertEqual(sent, [])

    def test_the_question_shows_the_command_and_cannot_be_broken_out_of(self):
        request = {"rule": "r", "title": "t", "session": "s", "cwd": "/a/repo",
                   "command": 'pkill "x" \\ \u202e end\x07'}
        script = guardstate.question_script(request)
        self.assertIn('pkill \\"x\\" \\\\ \\\\x202e end\\\\x07', script)
        self.assertIn("type: I agree", script)
        self.assertIn('default answer ""', script)
        self.assertIn("in repo", script)

    def test_the_command_is_never_on_an_argument_list(self):
        started = mock.Mock()
        with mock.patch.object(subprocess, "Popen", return_value=started) as popen:
            guardstate._detach("ask", {"command": "pkill secret-word"})
        self.assertNotIn("secret-word", str(popen.call_args))
        self.assertIn(b"secret-word", started.stdin.write.call_args[0][0])
        self.assertTrue(popen.call_args[1]["start_new_session"])

    def entry(self, **over):
        e = {"rule": "kill-by-name", "command": "pkill x", "expires": "2999-01-01",
             "words": "fine by me"}
        e.update(over)
        return e

    def test_a_standing_approval_is_exact_and_dated(self):
        self.put("standing.json", [self.entry()])
        self.assertIsNone(self.decision(self.call("pkill x")))
        self.assertIsNone(self.decision(self.call("pkill x", session="s-2")))
        self.assertEqual(self.decision(self.call("pkill x ")), "deny")
        self.assertEqual(self.events().count("allowed-standing"), 2)
        for over in ({"expires": "2020-01-01"}, {"rule": "other"}):
            self.put("standing.json", [self.entry(**over)])
            self.assertEqual(self.decision(self.call("pkill x")), "deny")
        self.put("standing.json", [self.entry(expires=time.strftime("%Y-%m-%d"))])
        self.assertIsNone(self.decision(self.call("pkill x")))

    def test_a_faulty_standing_file_approves_nothing_and_says_so(self):
        for text in ("{not json", {"rule": "x"}, [self.entry(words="")],
                     [self.entry(expires="soon")], [self.entry(expires=None)], ["pkill x"]):
            self.put("standing.json", text)
            with self.subTest(text):
                reply = self.call("pkill x")
                self.assertEqual(self.decision(reply), "deny")
                self.assertIn("standing.json", reply["systemMessage"])
        self.assertIn("broken", self.events())


class Broken(Home):
    """The ruling: the call goes through, with a loud warning and a log line."""

    def loud(self, reply):
        self.assertIsNone(self.decision(reply))
        self.assertIn("BROKEN", reply["systemMessage"])
        self.assertIn("Tell the principal", reply["hookSpecificOutput"]["additionalContext"])

    def test_payloads_that_make_no_sense(self):
        for raw in (b"", b"{not json", b"[]", b'"x"', b"{}", b'{"tool_name": "Bash"',
                    b'{"tool_name": 3, "tool_input": {"command": "pkill x"}}', b'{"tool_name": "Bash"}',
                    b'{"tool_name": "Bash", "tool_input": "kill"}',
                    b'{"tool_name": "Bash", "tool_input": {"cmd": "pkill x"}}',
                    b'{"tool_name": "Bash", "tool_input": {"command": ["pkill"]}}',
                    b'\xff\xfe{"tool_name"'):
            with self.subTest(raw):
                self.loud(self.hook(raw))
        self.assertEqual(set(self.events()), {"broken"})

    def test_the_line_names_the_session_and_not_the_command(self):
        self.hook(b'{"session_id": "s-9", "tool_name": "Bash", "tool_input": "pkill hidden"}')
        self.assertEqual(self.log()[0]["session"], "s-9")
        self.assertNotIn("hidden", json.dumps(self.log()))

    def test_a_part_that_will_not_import(self):
        for missing in ("guardengine.py", "commandwords.py", "guardstate.py"):
            place = tempfile.mkdtemp(dir=self.base)
            for n in ("sessionguard.py", "guardengine.py", "guardstate.py", "commandwords.py"):
                shutil.copy(os.path.join(HERE, n), place)
            with open(os.path.join(place, missing), "w") as f:
                f.write("def broken(:\n")
            with self.subTest(missing):
                self.loud(self.hook(self.payload("pkill x"), script=os.path.join(
                    place, "sessionguard.py")))

    def test_a_judgement_that_hangs(self):
        with mock.patch.object(guardengine, "SECONDS", 1), \
                mock.patch.object(guardengine, "judge", side_effect=lambda *_: time.sleep(30)):
            with self.assertRaises(guardengine.Broken):
                self.call("pkill x")

    def test_an_error_inside_the_judging_never_quotes_the_command(self):
        with mock.patch.object(guardengine, "judge", side_effect=KeyError("pkill hidden")), \
                mock.patch.object(sys, "stdin", mock.Mock(buffer=io.BytesIO(self.payload("pkill x")))), \
                mock.patch("sys.stdout", io.StringIO()) as out:
            self.assertEqual(sessionguard.pre(), 0)
        self.loud(json.loads(out.getvalue()))
        self.assertIn("KeyError", out.getvalue())
        self.assertNotIn("hidden", out.getvalue() + json.dumps(self.log()))

    def test_a_faulty_rule_file_leaves_the_house_rules_standing(self):
        good = {"id": "example", "action": "deny", "programs": ["examplecloud"],
                "why": "w", "route": "r"}
        for text in ("{not json", [], {"rules": [dict(good, colour="red")]},
                     {"rules": [dict(good, id="kill-by-name")]}, {"rules": [dict(good, action="x")]},
                     {"rules": [dict(good, programs="examplecloud")]}, {"rules": ["x"]},
                     {"rules": [dict(good, allow_verbs=["a"], deny_verbs=["b"])]}):
            self.put("rules.json", text)
            with self.subTest(text):
                reply = self.hook(self.payload("pkill x"))
                self.assertEqual(self.decision(reply), "deny")
                self.assertIn("PARTLY BROKEN", reply["systemMessage"])
        self.put("rules.json", "{not json")
        self.loud(self.hook(self.payload("git status")))

    def test_a_log_folder_that_cannot_be_written(self):
        with open(self.home, "w") as f:
            f.write("a file where the folder should be")
        reply = self.hook(self.payload("pkill x"))
        self.assertEqual(self.decision(reply), "deny")
        self.assertIn("cannot be written", reply["systemMessage"])
        with open(guardstate.fallback_log()) as f:
            self.assertIn("blocked", [json.loads(line)["event"] for line in f])


# The shape that has twice ended every session on a machine; the words are made up.
INCIDENT = 'pkill -f "some made-up test words" -u someone'
PYTHONS = sorted({sys.executable} | ({"/usr/bin/python3"} if os.path.exists("/usr/bin/python3")
                                     else set()))


class OnceFired(Home):
    """Nothing that goes wrong after a rule has fired lets the command run."""
    WITHIN = 10         # seconds; the README's wiring gives the hook longer

    def stall(self, *names):
        """A named pipe nobody reads or writes stands in for a file on a disk that
        waits: opening it neither works nor fails."""
        for n in names:
            path = os.path.join(self.home, n)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            if os.path.exists(path):
                os.unlink(path)
            os.mkfifo(path)

    def denied(self, command=INCIDENT, **kw):
        reply = self.hook(self.payload(command), timeout=self.WITHIN, **kw)
        self.assertEqual(self.decision(reply), "deny")
        self.assertIn("did NOT run", reply["hookSpecificOutput"]["permissionDecisionReason"])
        return reply["systemMessage"]

    def test_the_incident_itself(self):
        for python in PYTHONS:
            with self.subTest(python):
                self.assertNotIn("BROKEN", self.denied(python=python))
        self.assertEqual(self.events(), ["blocked", "not-asked"] * len(PYTHONS))

    def test_each_file_that_stalls(self):
        approval = "approved/" + guardstate.key("kill-by-name", INCIDENT, "s-1")
        spare = "../" + os.path.basename(guardstate.fallback_log())
        for names in (["log.jsonl"], ["standing.json"], ["rules.json"], [approval],
                      ["log.jsonl", spare], ["log.jsonl", spare, "standing.json", "rules.json",
                                             approval]):
            self.stall(*names)
            for python in PYTHONS:
                with self.subTest(names=names, python=python):
                    self.assertIn("BROKEN", self.denied(python=python))
            for n in names:
                os.unlink(os.path.join(self.home, n))

    def test_a_stalled_log_goes_to_the_spare_one(self):
        self.stall("log.jsonl")
        self.denied()
        with open(guardstate.fallback_log()) as f:
            self.assertEqual([json.loads(line)["event"] for line in f], ["blocked", "not-asked"])

    def test_a_wait_no_signal_can_end(self):
        """What a real disk does: whoever asked is held, alarm or no alarm."""
        import signal

        def held(*_a, **_k):
            signal.pthread_sigmask(signal.SIG_BLOCK, {signal.SIGALRM, signal.SIGTERM})
            time.sleep(30)
        for what in ("log", "standing", "take", "ask"):
            with self.subTest(what), mock.patch.object(guardstate, what, held), \
                    mock.patch.object(guardengine, "FILES", 1):
                began = time.monotonic()
                reply = guardengine.pre(self.payload(INCIDENT))
                self.assertLess(time.monotonic() - began, 5)
                self.assertEqual(self.decision(reply), "deny")
                self.assertIn("did not answer in time", reply["systemMessage"])

    def test_errors_of_every_kind(self):
        for where, what in ((guardengine, "settle"), (guardengine, "load_rules"),
                            (guardengine, "approval"), (guardstate, "log"), (guardstate, "ask"),
                            (guardstate, "standing"), (guardstate, "sha"), (os, "fork"),
                            (os, "pipe")):
            for error in (OSError, MemoryError, RecursionError, KeyError):
                if where is os and error is not OSError:
                    continue
                with self.subTest(what=what, error=error), \
                        mock.patch.object(where, what, side_effect=error("hidden")):
                    reply = guardengine.pre(self.payload(INCIDENT))
                    self.assertEqual(self.decision(reply), "deny")
                    self.assertNotIn("hidden", json.dumps(reply))

    def test_trouble_in_the_judging_after_the_rule_fired(self):
        def late(*_):
            time.sleep(30)
        for then in (KeyError("x"), late):
            later = dict(guardengine.HOUSE_RULES[1], id="later", match=mock.Mock(side_effect=then))
            with self.subTest(then), mock.patch.object(guardengine, "SECONDS", 1), \
                    mock.patch.object(guardengine, "HOUSE_RULES",
                                      guardengine.HOUSE_RULES + [later]):
                self.assertEqual(self.decision(self.call(INCIDENT)), "deny")

    def test_what_was_read_before_the_trouble_counts(self):
        real = guardengine.commandwords.Walk.text
        for trouble in (lambda: time.sleep(30), lambda: {}["x"]):
            def text(walk, cmd, *a):
                for c in real(walk, cmd, *a):
                    yield c
                trouble()
            with mock.patch.object(guardengine.commandwords.Walk, "text", text), \
                    mock.patch.object(guardengine, "SECONDS", 1):
                self.assertEqual(self.decision(self.call(INCIDENT)), "deny")
                with self.assertRaises(guardengine.Broken):
                    self.call("kill 4242")

    def test_a_stalled_rule_file_and_an_ordinary_command(self):
        self.stall("rules.json")
        began = time.monotonic()
        reply = self.hook(self.payload("git status"), timeout=self.WITHIN)
        self.assertLess(time.monotonic() - began, self.WITHIN)
        self.assertIsNone(self.decision(reply))
        self.assertIn("rules.json", reply["systemMessage"])

    def test_a_stalled_log_and_a_broken_payload(self):
        self.stall("log.jsonl", "../" + os.path.basename(guardstate.fallback_log()))
        self.assertIn("BROKEN", self.hook(b"{}", timeout=self.WITHIN)["systemMessage"])

    def test_the_second_process_is_ended_with_the_wait(self):
        r, w = os.pipe()

        def work(_say):
            os.write(w, b"%d" % os.getpid())
            time.sleep(30)
        self.assertEqual(guardstate.aside(work, 0.5), (None, "did not answer in time"))
        pid = int(os.read(r, 20))
        os.close(r)
        os.close(w)
        try:
            self.assertTrue(os.WIFSIGNALED(os.waitpid(pid, 0)[1]))
        except ChildProcessError:
            pass                        # aside() had already collected it

    def test_the_wiring_leaves_the_guard_its_time(self):
        with open(os.path.join(HERE, "README.md"), encoding="utf-8") as f:
            given = [int(n) for n in re.findall(
                r'"timeout": (\d+),\s+"command": "[^"]*sessionguard\.py pre"', f.read())]
        self.assertEqual(len(given), 1)
        self.assertGreaterEqual(given[0], guardengine.TOTAL + 10)
        self.assertLess(guardengine.TOTAL, self.WITHIN)
        self.assertLess(guardengine.SECONDS, guardengine.TOTAL)


class InstanceRules(Home):
    RULES = {"rules": [
        {"id": "example-delete", "action": "deny", "programs": ["examplecloud"],
         "value_options": ["--profile"], "deny_verbs": ["vm terminate", "bucket delete"],
         "why": "w", "route": "r"},
        {"id": "example-pool", "action": "deny", "programs": ["examplefs"],
         "allow_verbs": ["list", "status"], "why": "w", "route": "r"},
        {"id": "example-watch", "action": "observe", "programs": ["examplewatch"],
         "why": "w", "route": "r"}]}

    def test_verbs_through_the_hook(self):
        self.put("rules.json", self.RULES)
        for text, want in (
                ("examplecloud --profile x vm terminate 1", "deny"),
                ("examplecloud vm list", None), ("ssh h 'sudo examplefs destroy a'", "deny"),
                ("examplefs list", None), ("examplefs", "deny"), ("echo examplefs destroy", None),
                ("examplewatch x", None), ("git status", None)):
            with self.subTest(text):
                self.assertEqual(self.decision(self.hook(self.payload(text))), want)
        self.assertIn("observed", self.events())

    def test_a_refusal_by_one_stands_as_the_houses_does(self):
        self.put("rules.json", self.RULES)
        with mock.patch.object(guardstate, "log", lambda *_a, **_k: time.sleep(30)), \
                mock.patch.object(guardengine, "FILES", 1):
            reply = guardengine.pre(self.payload("examplefs destroy x"))
        self.assertEqual(self.decision(reply), "deny")


class Burst(Home):
    def test_calls_that_land_together(self):
        n = 24
        ps = []
        for i in range(n):
            p = subprocess.Popen([sys.executable, "-I", HOOK, "pre"], stdin=subprocess.PIPE,
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            p.stdin.write(self.payload("pkill x%d" % i if i % 2 else "git status"))
            p.stdin.close()
            ps.append(p)
        for i, p in enumerate(ps):
            out = p.stdout.read()
            self.assertEqual(p.wait(60), 0)
            self.assertEqual(b"deny" in out, bool(i % 2))
            self.assertNotIn(b"BROKEN", out)
            p.stdout.close()
            p.stderr.close()
        self.assertEqual(self.events().count("blocked"), n // 2)    # every line parses

    def test_one_approval_lets_one_call_by(self):
        guardstate.grant("kill-by-name", "pkill x", "s-1")
        ps = []
        for _ in range(8):
            p = subprocess.Popen([sys.executable, "-I", HOOK, "pre"], stdin=subprocess.PIPE,
                                 stdout=subprocess.PIPE)
            p.stdin.write(self.payload("pkill x"))
            p.stdin.close()
            ps.append(p)
        outs = []
        for p in ps:
            outs.append(p.stdout.read())
            p.wait(60)
            p.stdout.close()
        self.assertEqual(sum(b"deny" not in o for o in outs), 1)


class Commands(Home):
    def run_it(self, *args):
        return subprocess.run([sys.executable, "-I", HOOK, *args], capture_output=True, text=True,
                              timeout=60)

    def test_try_judges_and_leaves_no_trace(self):
        r = self.run_it("--try", "pkill x")
        self.assertEqual((r.returncode, "BLOCKED" in r.stdout), (1, True))
        self.assertEqual(self.run_it("--try", "kill 4242").returncode, 0)
        self.assertFalse(os.path.exists(self.home))

    def test_the_self_test_passes_and_fails_as_it_should(self):
        self.assertEqual(self.run_it("--self-test").returncode, 0)
        self.assertEqual(self.run_it("session-start").stdout, "")
        self.put("standing.json", "{")
        r = self.run_it("--self-test")
        self.assertEqual((r.returncode, "standing.json" in r.stdout), (1, True))
        self.assertIn("FAILED", json.loads(self.run_it("session-start").stdout)["systemMessage"])
        with mock.patch.object(guardengine, "HOUSE_RULES", []):
            self.assertTrue(guardengine.self_test())

    def test_anything_else_is_usage(self):
        self.assertEqual(self.run_it().returncode, 2)


class Cost(Home):
    """Reported, never failed on: a busy machine is not a slow guard. The budget
    in the design is 100 ms wait at the median and 300 ms for the slowest of 24."""

    def test_what_a_call_costs(self):
        import resource
        import statistics

        def spend(args, raw, n=15):
            waits, r0 = [], resource.getrusage(resource.RUSAGE_CHILDREN)
            for _ in range(n):
                t = time.perf_counter()
                subprocess.run([sys.executable, "-I"] + args, input=raw, capture_output=True)
                waits.append((time.perf_counter() - t) * 1000)
            r1 = resource.getrusage(resource.RUSAGE_CHILDREN)
            cpu = (r1.ru_utime + r1.ru_stime - r0.ru_utime - r0.ru_stime) / n * 1000
            return "%4.0f ms wait, %4.0f ms CPU" % (statistics.median(waits), cpu)
        lines = [("bare interpreter", spend(["-c", "pass"], b"")),
                 ("ordinary command", spend([HOOK, "pre"], self.payload("git status && ls"))),
                 ("names kill, passes", spend([HOOK, "pre"], self.payload("kill 4242"))),
                 ("57 KB heredoc, passes", spend([HOOK, "pre"], self.payload(
                     "git commit -F - <<'M'\n" + "kill a long why-dense line for the body\n" * 1400
                     + "M"))),
                 ("blocked", spend([HOOK, "pre"], self.payload("pkill x")))]
        sys.stderr.write("\nsession guard cost, load %.0f:\n" % os.getloadavg()[0] + "".join(
            "  %-22s %s\n" % line for line in lines))


if __name__ == "__main__":
    unittest.main()
