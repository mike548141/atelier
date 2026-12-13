"""Tests for claudecall.py, the one place a Claude session is started (490/020).

A shell script stands in for `claude`; no session is started.
"""

import os
import stat
import sys
import tempfile
import time
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import claudecall  # noqa: E402


def alive(pid):
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False


class LaunchLine(unittest.TestCase):
    def test_the_prompt_is_last_and_nice_goes_first(self):
        self.assertEqual(claudecall.launch_line("claude", ["--model", "m"], "-x go"),
                         ["claude", "-p", "--model", "m", "-x go"])
        self.assertEqual(claudecall.launch_line("claude", [], "go", nice=5), ["nice", "-n", "5", "claude", "-p", "go"])


class Call(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = tmp.name

    def fake(self, body):
        path = os.path.join(self.dir, "claude")
        with open(path, "w") as f:
            f.write("#!/bin/sh\n" + body + "\n")
        os.chmod(path, os.stat(path).st_mode | stat.S_IXUSR)
        return path

    def test_it_hands_back_the_exit_code_and_both_streams(self):
        c = self.fake('echo "$1|$2|$3|$HERE|$(pwd -P)"; echo why >&2; exit 3')
        rc, out, err = claudecall.call(c, ["--a"], "hello", 20, cwd=self.dir, env={**os.environ, "HERE": "y"})
        self.assertEqual((rc, out, err), (3, f"-p|--a|hello|y|{os.path.realpath(self.dir)}\n", "why\n"))

    def test_stdin_is_empty_so_a_session_never_waits_on_the_callers(self):
        read, write = os.pipe()  # an open stdin nobody writes to: `cat` on it would wait for ever
        saved = os.dup(0)
        try:
            os.dup2(read, 0)
            self.assertEqual(claudecall.call(self.fake("cat; echo read"), [], "p", 20)[:2], (0, "read\n"))
        finally:
            os.dup2(saved, 0)
            for fd in (read, write, saved):
                os.close(fd)

    def test_a_time_limit_ends_everything_the_session_started(self):
        # The child holds the output pipe: ending `claude` alone would leave the
        # call waiting for it to close.
        note = os.path.join(self.dir, "pid")
        c = self.fake(f"sleep 60 & echo $! > {note}; wait")
        began = time.monotonic()
        rc, out, err = claudecall.call(c, [], "p", 1)
        self.assertLess(time.monotonic() - began, 15)
        self.assertEqual((rc, out, err), (claudecall.TIMED_OUT, "", "no answer in 1 s"))
        with open(note) as f:
            pid = int(f.read())
        for _ in range(50):
            if not alive(pid):
                break
            time.sleep(0.1)
        self.assertFalse(alive(pid))

    def test_a_missing_binary_is_an_answer(self):
        rc, out, err = claudecall.call(os.path.join(self.dir, "none"), [], "p", 5)
        self.assertEqual((rc, out), (claudecall.NOT_STARTED, ""))
        self.assertIn("cannot run", err)


if __name__ == "__main__":
    unittest.main()
