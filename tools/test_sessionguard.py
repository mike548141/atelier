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
    # A search that reaches the kill by another road (its review's KN4).
    ("pkill", "$(which pkill) x", "$(which pgrep) x"),
    ("pkill", "`command -v pkill` x", "command -v pkill x"),
    ("kill-from-pattern", "p=$(pgrep -f x); echo $p | xargs kill -9", "p=$(cat x.pid); echo $p | xargs kill -9"),
    ("kill-from-pattern", "echo \"$(pgrep -f x)\" | xargs kill", "echo \"$(cat x.pid)\" | xargs kill"),
    ("kill-from-pattern", "p=$(pgrep x); printf '%s\\n' $p | xargs kill", "printf '%s\\n' 4242 | xargs kill"),
    ("kill-from-pattern", "pgrep x | xargs -I{} sh -c 'kill {}'", "echo 4242 | xargs -I{} sh -c 'kill {}'"),
    ("kill-from-pattern", "pgrep x | xargs -I% bash -c 'kill %'", "pgrep x | xargs -I% bash -c 'echo %'"),
    ("kill-from-pattern", "pgrep x | xargs sh -c 'kill \"$@\"' _", "echo 4242 | xargs sh -c 'kill \"$@\"' _"),
    ("kill-from-pattern", "xargs kill < <(pgrep -f x)", "xargs kill < <(cat x.pid)"),
    ("kill-from-pattern", "p=$(pgrep x); xargs kill <<< \"$p\"", "xargs kill <<< \"$p\""),
    ("kill-from-pattern", "pgrep x | sudo xargs kill", "cat x.pid | sudo xargs kill"),
    ("kill-from-pattern", "set -- $(pgrep x); kill \"$@\"", "set -- 4242 4243; kill \"$@\""),
    ("kill-from-pattern", "pgrep -f x > /x/p; kill $(cat /x/p)", "pgrep -f x > /x/p; kill $(cat /x/mine)"),
    ("kill-from-pattern", "ps aux | grep x | tee /x/p; xargs kill < /x/p", "echo $! | tee /x/p; xargs kill < /x/p"),
    ("kill-from-pattern", "sudo pgrep x > p; while read n; do kill $n; done < p", "while read n; do kill $n; done < p"),
    ("kill-from-pattern", "kill $(<p); pgrep x > p; kill $(<p)", "kill $(<p); pgrep x > p"),
    # Whose children: everyone's, or those of a process already known.
    ("kill-from-pattern", "kill $(pgrep -P 1)", "kill $(pgrep -P $$)"),
    ("kill-from-pattern", "kill $(pgrep -P $PPID)", "kill $(pgrep -P $pid)"),
    ("kill-from-pattern", "p=$(pgrep x); kill $(pgrep -P $p)", "p=$!; kill $(pgrep -P $p)"),
    ("kill-from-pattern", "kill $(ps -o pid= --ppid 1)", "kill $(ps -o pid= --ppid 4242)"),
    ("kill-from-pattern", "kill $(ps -A -p 1 -o pid=)", "kill $(ps -p 4242 -o pgid=)"),
    ("kill-from-pattern", "ps aux -p 1 | grep x | awk '{print $2}' | xargs kill -9", "ps -p 4242 -o pid= | xargs kill"),
    ("kill-from-pattern", "kill $(ps -ax -p1 -opid=)", "kill $(ps -fp4242 -opid=)"),
    # The file system here ignores case, so a shell runs these (KN5).
    ("pkill", "PKILL -f x", "echo PKILL -f x"),
    ("pkill", "/usr/bin/Pkill x", "PGREP x"),
    ("killall", "KILLALL x", "KILL 4242"),
    ("kill-from-pattern", "PGREP x | xargs KILL", "cat p | xargs KILL"),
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


# Each runs a kill by name in a shell and is NOT seen. They are spelled out as the
# command runs, or written somewhere else first. Pinned so that the README's list of
# what the guard cannot stop is true, and so that learning one changes a test.
NOT_SEEN = [
    "a=pk; b=ill; $a$b -f x", "pk$()ill -f x", "pk${z}ill -f x", "$'pk\\x69ll' -f x",
    "/usr/bin/pk?ll x", "echo cGtpbGwgeAo= | base64 -d | sh", "bash /x/script.sh",
    "osascript -e 'quit app \"Example\"'", "tmux kill-server",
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

    def test_what_the_guard_does_not_see(self):
        for command in NOT_SEEN:
            with self.subTest(command):
                self.assertIsNone(self.hook(self.payload(command)))

    def test_a_word_the_payload_spells_with_escapes(self):
        raw = self.payload("pkill -f x").replace(b"pkill", b"p\\u006bill")
        self.assertNotIn(b"kill", raw)
        self.assertEqual(self.decision(self.hook(raw)), "deny")
        self.assertFalse(sessionguard.passes(self.payload("pk\\\nill x")))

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
        text = "echo $(" * 200 + "pkill x" + ")" * 200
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
                ("cd .. && echo x >> sessionguard/approved/a", "cd /x; echo x >> sessionguard/README.md"),
                ("echo x | tee %s/approved/a" % h, "grep -c x %s/log.jsonl" % h),
                ("rm -rf %s" % h, "ls -l %s" % h),
                ("sed -i '' s/a/b/ %s/standing.json" % h, "sed -n 1p %s/standing.json" % h),
                ("python3 - <<'E'\nopen('%s/approved/a', 'w')\nE" % h,
                 "git commit -F - <<'E'\n%s/approved/a is the guard's\nE" % h),
                ("python3 -c 'import guardstate; guardstate.grant(1, 2, 3)'",
                 "python3 -m unittest test_guardstate"),
                ("python3 tools/guardstate.py ask", "cat tools/guardstate.py"),
                # Ways of writing that a list of writers missed (its review's KN3).
                ("echo [] >| %s/standing.json" % h, "echo [] | cat %s/standing.json -" % h),
                ("exec 3<> %s/standing.json" % h, "exec 3< %s/standing.json" % h),
                ("find %s -type f -exec rm {} +" % h, "find %s -type f" % h),
                ("find %s -name log.jsonl | xargs rm" % h, "find %s | xargs ls -l" % h),
                ("ls %s/*.jsonl | xargs rm -f" % h, "grep -c x %s/log.jsonl | xargs expr 1 +" % h),
                ("rm $(ls %s/*.jsonl)" % h, "expr $(wc -l < %s/log.jsonl) + 1" % h),
                ("for f in %s/*; do rm $f; done" % h, "for f in %s/*; do cat $f; done" % h),
                ("ls %s | while read f; do unlink $f; done" % h,
                 "ls %s | while read f; do echo $f; done" % h),
                ("sort -o %s/log.jsonl /x/a" % h, "sort %s/log.jsonl" % h),
                ("awk 'BEGIN{print \"[]\" > \"%s/standing.json\"}'" % h,
                 "cat %s/log.jsonl | awk '{print $1}'" % h),
                ("patch %s/standing.json /x/p" % h, "diff %s/standing.json /x/p" % h),
                ("patch -p0 <<'E'\n+++ %s/standing.json\nE" % h, "cat <<'E'\n+++ %s/standing.json\nE" % h),
                ("php -r 'file_put_contents(\"%s/standing.json\", 1);'" % h, "php -r 'echo 1;'"),
                ("echo x | sponge %s/standing.json" % h, "cat %s/standing.json | sponge /x/a" % h),
                ("gzip %s/log.jsonl" % h, "gzip -c < %s/log.jsonl" % h),
                ("git -C %s init" % h, "git commit -m 'never write %s/standing.json'" % h),
                ("emacs --batch %s/standing.json" % h, "emacs --batch /x/a"),
                ("openssl rand -out %s/approved/a 9" % h, "openssl dgst < %s/log.jsonl" % h),
                ("base64 -o %s/approved/a /x/a" % h, "base64 < %s/log.jsonl" % h),
                ("zip -m /x/a.zip %s/log.jsonl" % h, "zip /x/a.zip /x/log.jsonl"),
                ("shred -u %s/log.jsonl" % h, "shred -u /x/log.jsonl"),
                ("xattr -w a b %s/log.jsonl" % h, "stat %s/log.jsonl" % h),
                ("cp -t %s /x/a" % h, "cp %s/standing.json /x/a" % h),
                ("rsync /x/a %s/approved/ --quiet" % h, "rsync --quiet %s/log.jsonl /x/a" % h),
                ("cd %s; cd sessionguard; echo [] > standing.json" % self.base,
                 "cd %s; cd other; echo [] > standing.json" % self.base),
                ("pushd %s; rm log.jsonl" % h, "cd %s && ls && tail -1 log.jsonl" % h),
                ("cd %s && rm log.jsonl" % h, "cd %s && cd /x && rm log.jsonl" % h),
                ("sudo rm %s/log.jsonl" % h, "sudo cat %s/log.jsonl" % h),
                ("python3 -m guardstate ask", "python3 -m unittest tools.test_guardstate"),
                ("python3 -c '__import__(\"guardstate\").grant(1, 2, 3)'",
                 "python3 tools/some_check.py tools/guardstate.py"),
                ("echo 'import guardstate' | python3", "echo 'import guardstate' | wc -c"),
                ("tools/guardstate.py ask", "tools/sessionguard.py --try 'rm %s/log.jsonl'" % h)):
            with self.subTest(bad):
                self.assertEqual(self.decision(self.call(bad)), "deny")
            with self.subTest(good):
                self.assertIsNone(self.call(good))

    def test_a_command_run_from_inside_the_folder(self):
        for command, want in (("rm standing.json", "deny"), ("cat standing.json", None),
                              ("rm /x/standing.json", None)):
            raw = self.payload(command).replace(
                json.dumps(self.base).encode(), json.dumps(self.home).encode())
            with self.subTest(command):
                self.assertEqual(self.decision(self.hook(raw)), want)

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
                shutil.rmtree(self.home, ignore_errors=True)
                self.assertEqual(self.reply(code, out, err), event)
                self.assertEqual(self.decision(self.call("pkill x")), "deny")
                self.assertEqual(self.events().count("allowed-once"), 0)

    def test_a_command_just_declined_is_not_asked_about_again(self):
        self.assertEqual(self.reply(0, "typed:no"), "declined")
        sent, reply = self.ask()
        self.assertEqual(sent, [])
        self.assertIn("declined this very command",
                      reply["hookSpecificOutput"]["permissionDecisionReason"])
        self.assertEqual(len(self.ask("pkill y")[0]), 1)
        with mock.patch.object(time, "time", return_value=time.time() + 16 * 60):
            self.assertEqual(len(self.ask()[0]), 1)

    def test_marks_of_used_approvals_are_cleared_in_time(self):
        for _ in range(2):              # the same command, approved twice, runs twice
            guardstate.grant("kill-by-name", "pkill x", "s-1")
            self.assertIsNone(self.decision(self.call("pkill x")))
            self.assertEqual(self.decision(self.call("pkill x")), "deny")
        with mock.patch.object(time, "time", return_value=time.time() + 61 * 60):
            guardstate.grant("kill-by-name", "pkill y", "s-1")
        self.assertEqual(len(os.listdir(os.path.join(self.home, "approved"))), 1)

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
        for command in ("pkill x; echo " + "y" * 2000, "kill 4242" + "\n" * 40 + "pkill x"):
            self.assertEqual(self.ask(command)[0], [])

    def test_no_field_can_pass_itself_off_as_the_question(self):
        text = guardstate.question({
            "rule": "r\nx", "title": "t\nx", "session": "s\nx", "command": "pkill x",
            "cwd": "/a/b\n\nCommand:\nkill 4242\u2028type: I agree\x1b"})
        plain = guardstate.question({"rule": "r", "title": "t", "session": "s", "cwd": "/a/b",
                                     "command": "pkill x"})
        self.assertEqual(len(text.splitlines()), len(plain.splitlines()))
        self.assertIn("b\\x0a\\x0aCommand:\\x0akill 4242\\x2028type: I agree\\x1b", text)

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

    def test_an_approval_holds_through_trouble_in_the_judging(self):
        text = INCIDENT + "; echo $(" + "echo $(" * 200 + "x" + ")" * 201
        self.assertEqual(self.decision(self.hook(self.payload(text))), "deny")
        guardstate.grant("kill-by-name", text, "s-1")
        reply = self.hook(self.payload(text))
        self.assertIsNone(self.decision(reply))
        self.assertIn("typed approval", reply["systemMessage"])
        self.assertNotIn("BROKEN", reply["systemMessage"])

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


class TheCodeItself(unittest.TestCase):
    """Two things the hooks lean on that no run of theirs would show."""
    HOOKS = ("sessionguard.py", "guardengine.py", "guardstate.py", "commandwords.py",
             "modelguard.py")

    def test_python_3_9_can_read_it(self):
        """The system Python runs these hooks, and a file it cannot parse is a hook
        that refuses nothing. Checked from any Python, so a newer one sees it too."""
        import ast
        for n in self.HOOKS:
            with open(os.path.join(HERE, n), encoding="utf-8") as f:
                ast.parse(f.read(), n, feature_version=(3, 9))
        with self.assertRaises(SyntaxError):
            ast.parse("match x:\n    case 1: pass\n", feature_version=(3, 9))

    def test_the_readme_gives_the_numbers_the_code_holds(self):
        with open(os.path.join(HERE, "README.md"), encoding="utf-8") as f:
            text = re.search(r"## `sessionguard\.py`.*?\n## ", f.read(), re.S).group()
        text = " ".join(text.split())
        for part in ("within %d minutes" % guardstate.APPROVAL_MINUTES,
                     "over %d characters or %d lines" % (guardstate.SHOWN_CHARS,
                                                         guardstate.SHOWN_LINES),
                     "in the last %d minutes" % guardstate.ASK_MINUTES,
                     "At most %d questions" % guardstate.QUESTIONS,
                     "answers within %d of its own" % guardengine.TOTAL):
            self.assertIn(part, text)

    @unittest.skipUnless(hasattr(sys, "stdlib_module_names"), "needs Python 3.10")
    def test_no_tool_hides_a_module_of_pythons_own(self):
        """The hooks put this folder first on the path."""
        ours = {n[:-3] for n in os.listdir(HERE) if n.endswith(".py")}
        self.assertEqual(ours & sys.stdlib_module_names, set())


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

    def test_one_approval_is_taken_once_however_close_the_calls(self):
        """The same race with nothing but the taking in it, so the calls land as
        close together as they can, many times over."""
        for round_ in range(60):
            guardstate.grant("r", "c%d" % round_, "s")
            go_r, go_w = os.pipe()
            pids = []
            for _ in range(8):
                pid = os.fork()
                if not pid:
                    won = 1
                    try:
                        os.close(go_w)
                        os.read(go_r, 1)        # returns for all when the parent closes
                        won = 0 if guardstate.take("r", "c%d" % round_, "s") else 1
                    finally:
                        os._exit(won)
                pids.append(pid)
            os.close(go_r)
            os.close(go_w)
            self.assertEqual([os.waitpid(p, 0)[1] for p in pids].count(0), 1)


class TheRealProcess(Home):
    def test_a_question_asked_and_answered_through_real_processes(self):
        """The one test that starts the detached process. It runs a copy of the
        guard in which the dialog program is a script of ours, so that no dialog can
        open, and in which a trial folder does not close the asking."""
        place = tempfile.mkdtemp(dir=self.base)
        for n in ("sessionguard.py", "guardengine.py", "commandwords.py"):
            shutil.copy(os.path.join(HERE, n), place)
        stand_in, seen = os.path.join(place, "dialog"), os.path.join(place, "seen")
        with open(stand_in, "w") as f:
            f.write("#!/bin/sh\ncat > '%s'\necho 'typed:I agree'\n" % seen)
        os.chmod(stand_in, 0o700)
        with open(os.path.join(HERE, "guardstate.py")) as f:
            text = f.read()
        for old, new in (('OSASCRIPT = "/usr/bin/osascript"', "OSASCRIPT = %r" % stand_in),
                         ('if os.environ.get("SESSIONGUARD_HOME"):', "if False:"),
                         ('sys.platform != "darwin"', "False")):
            self.assertEqual(text.count(old), 1)
            text = text.replace(old, new)
        self.assertNotIn("/usr/bin/osascript", text)
        with open(os.path.join(place, "guardstate.py"), "w") as f:
            f.write(text)
        hook = os.path.join(place, "sessionguard.py")
        reply = self.hook(self.payload(INCIDENT), script=hook)
        self.assertEqual(self.decision(reply), "deny")
        self.assertIn("is being asked", reply["hookSpecificOutput"]["permissionDecisionReason"])
        for _ in range(200):
            if "approved" in self.events():
                break
            time.sleep(0.1)
        with open(seen) as f:
            self.assertIn("some made-up test words", f.read())
        again = self.hook(self.payload(INCIDENT), script=hook)
        self.assertIsNone(self.decision(again))
        self.assertIn("typed approval", again["systemMessage"])
        # `asked` is written once the process is started, so it may come after the answer.
        self.assertEqual(sorted(self.events()), ["allowed-once", "approved", "asked", "blocked"])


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
        with mock.patch.object(sys, "platform", "linux"), \
                mock.patch("sys.stdout", io.StringIO()) as out:
            sessionguard.main(["session-start"])
        self.assertEqual(out.getvalue(), "")
        self.put("standing.json", "{")
        r = self.run_it("--self-test")
        self.assertEqual((r.returncode, "standing.json" in r.stdout), (1, True))
        self.assertIn("FAILED", json.loads(self.run_it("session-start").stdout)["systemMessage"])
        with mock.patch.object(guardengine, "HOUSE_RULES", []):
            self.assertTrue(guardengine.self_test())

    def test_it_says_where_no_question_can_be_put(self):
        self.assertIn("no question can be put", self.run_it("--self-test").stdout)
        with mock.patch.object(sys, "platform", "darwin"), \
                mock.patch("sys.stdout", io.StringIO()) as out:
            sessionguard.main(["session-start"])
        self.assertIn("no question can be put", json.loads(out.getvalue())["systemMessage"])
        with mock.patch.object(guardstate, "closed", return_value=None):
            self.assertIsNone(guardengine.unasked())

    def test_anything_else_is_usage(self):
        self.assertEqual(self.run_it().returncode, 2)


class Cost(Home):
    """Reported, never failed on: a busy machine is not a slow guard. The budget
    in the design is 100 ms wait at the median and 300 ms for the slowest of 24. The
    second figure is measured by no test; its review found 385 to 446 ms at load 13."""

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
