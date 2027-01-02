"""Tests for ccfleet: the gate's decision, prompt rendering and its guards,
result harvesting, and end-to-end runs of `run`, `drive` and `drain` against a
throwaway git repo with a local bare remote and a stand-in `claude` binary.
No network, no real Claude session. Every repo name here is fictional."""
import contextlib
import datetime as dt
import importlib.machinery
import importlib.util
import io
import json
import os
import re
import signal
import subprocess
import sys
import tempfile
import textwrap
import time
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(HERE, "ccfleet")
_loader = importlib.machinery.SourceFileLoader("ccfleet", TOOL)
_spec = importlib.util.spec_from_loader("ccfleet", _loader)
cf = importlib.util.module_from_spec(_spec)
_loader.exec_module(cf)

# A stand-in for `claude -p`: records its argv, cwd, stdin, the environment
# values ccfleet sets and its session id, then prints the JSON shape
# `--output-format json` prints. With FAKE_TRANSCRIPT set, it writes its real
# report (with the RESULT line) to a transcript under $CLAUDE_CONFIG_DIR and
# prints a last turn with none, as a session woken by a background
# notification does. FAKE_REPORT replaces the whole final output. FAKE_RC,
# FAKE_IS_ERROR, FAKE_SILENT (exit 1, print nothing), FAKE_SLEEP, FAKE_DIRTY
# (an untracked file), FAKE_COMMIT (an unpushed commit) and
# FAKE_RESULT_<REPO> shape the cut-off cases. FAKE_SENT (a JSON list of
# [tool, text]) writes those Agent and SendMessage calls to its transcript.
FAKE_CLAUDE = textwrap.dedent("""\
    #!@PY@
    import datetime, json, os, subprocess, sys, time
    stdin = sys.stdin.read()
    # /usage, which the CLI answers itself: FAKE_METER names a file holding the
    # weekly percentage (any other text is printed as it stands), and each
    # FAKE_METER_STEP pass that has run moves it.
    if "/usage" in sys.argv:
        text = open(os.environ["FAKE_METER"]).read().strip() if os.environ.get("FAKE_METER") else "no meter"
        if text.isdigit():
            ran = os.environ["FAKE_CLAUDE_LOG"]
            n = len(open(ran).readlines()) if os.path.exists(ran) else 0
            text = str(int(text) + n * int(os.environ.get("FAKE_METER_STEP", "0")))
            text = ("You are currently using your subscription\\n\\nCurrent week (all models): " + text +
                    "% used · resets Dec 14 at 12pm\\nCurrent week (Fable): 3% used · resets Dec 14 at 12pm")
        print(json.dumps({"result": text, "total_cost_usd": 0}))
        sys.exit(0)
    rec = {"argv": sys.argv[1:], "cwd": os.getcwd(), "stdin": stdin, "posix_sid": os.getsid(0),
           "ceiling": os.environ.get("CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS"),
           "extra": os.environ.get("FAKE_EXTRA_ENV")}
    # The session's settings and instructions copies, read while it runs:
    # ccfleet removes them when its launching process exits.
    rec["files"], rec["modes"] = {}, {}
    for flag in ("--settings", "--append-system-prompt-file"):
        if flag in sys.argv:
            p = sys.argv[sys.argv.index(flag) + 1]
            rec["files"][flag] = open(p).read() if os.path.exists(p) else None
            rec["modes"][flag] = os.stat(p).st_mode & 0o777 if os.path.exists(p) else None
    with open(os.environ["FAKE_CLAUDE_LOG"], "a") as f:
        f.write(json.dumps(rec) + "\\n")
    base = os.path.basename(os.getcwd())
    sid = "sess-" + base.replace(" ", "_")
    if os.environ.get("FAKE_SLEEP"):
        time.sleep(float(os.environ["FAKE_SLEEP"]))
    if os.environ.get("FAKE_DIRTY"):
        open("left-behind.txt", "w").close()
    if os.environ.get("FAKE_COMMIT"):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q",  # leakscan:allow:email: a fictional identity for a throwaway test commit
                        "--allow-empty", "-m", "unpushed"], check=True)
    if os.environ.get("FAKE_SILENT"):
        sys.exit(1)
    result = os.environ.get("FAKE_RESULT_" + base.upper(), os.environ.get("FAKE_RESULT", "DONE"))
    report = "did the work\\nREPO: " + base + "\\nRESULT: " + result
    report = os.environ.get("FAKE_REPORT", report)  # a whole final output, shaped or not
    if os.environ.get("FAKE_SENT"):
        d = os.path.join(os.environ["CLAUDE_CONFIG_DIR"], "projects", "-enc-" + sid)
        os.makedirs(d, exist_ok=True)
        ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
        with open(os.path.join(d, sid + ".jsonl"), "a") as f:
            for name, text in json.loads(os.environ["FAKE_SENT"]):
                field = "message" if name == "SendMessage" else "prompt"
                f.write(json.dumps({"type": "assistant", "timestamp": ts, "message": {"content": [
                    {"type": "tool_use", "name": name, "input": {field: text}}]}}) + "\\n")
    if os.environ.get("FAKE_TRANSCRIPT"):
        d = os.path.join(os.environ["CLAUDE_CONFIG_DIR"], "projects", "-enc-" + sid)
        os.makedirs(d, exist_ok=True)
        ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
        with open(os.path.join(d, sid + ".jsonl"), "a") as f:
            for text in (report, "Noted: the background task finished."):
                f.write(json.dumps({"type": "assistant", "timestamp": ts,
                                    "message": {"content": [{"type": "text", "text": text}]}}) + "\\n")
        report = "Noted: the background task finished."
    out = {"session_id": sid, "result": report}
    if os.environ.get("FAKE_MODELS"):
        out["modelUsage"] = {m: {"costUSD": 0.01} for m in os.environ["FAKE_MODELS"].split(",")}
    if os.environ.get("FAKE_COST"):
        out["total_cost_usd"] = float(os.environ["FAKE_COST"])
    if os.environ.get("FAKE_IS_ERROR"):
        out.update(is_error=True, subtype="error_during_execution")
    print(json.dumps(out))
    sys.exit(int(os.environ.get("FAKE_RC", "0")))
    """)

# A stand-in review queue: serves the lines of a file, one per `next`, skipping
# what the launched list already holds.
FAKE_QUEUE = textwrap.dedent("""\
    #!{py}
    import os, sys
    cmd, rest = sys.argv[1], sys.argv[2:]
    root = {root!r}
    def fields(line):
        return tuple(line.split("\\t") if "\\t" in line else line.split())
    if cmd in ("evidence", "owed"):
        with open(root + "/" + cmd + ".log", "a") as f:
            f.write(" ".join(rest) + "\\n")
        if os.environ.get("FAKE_QUEUE_RC_" + cmd.upper()):
            print("queue tool broke", file=sys.stderr)
            sys.exit(int(os.environ["FAKE_QUEUE_RC_" + cmd.upper()]))
        with open(root + "/" + cmd + ".json") as f:
            sys.stdout.write(f.read())
        sys.exit(0)
    if cmd == "next":
        open(root + "/next.called", "a").close()
        if os.environ.get("FAKE_QUEUE_RC_NEXT"):
            print("queue tool broke", file=sys.stderr)
            sys.exit(int(os.environ["FAKE_QUEUE_RC_NEXT"]))
        with open(rest[0]) as f:
            launched = {{fields(l) for l in f.read().splitlines()}}
        if os.environ.get("FAKE_QUEUE_IGNORE_LAUNCHED"):
            launched = set()
        with open(root + "/queue.txt") as f:
            lines = f.read().splitlines()
        for line in lines:
            if line and fields(line) not in launched:
                print(line); break
    else:
        with open(root + "/" + cmd + ".log", "a") as f:
            f.write(" ".join(rest) + "\\n")
        sys.exit(int(os.environ.get("FAKE_QUEUE_RC_" + cmd.upper(), "0")))
    """)


def wr(path, text, mode="w"):
    with open(path, mode) as f:
        f.write(text)


def rd(path):
    with open(path) as f:
        return f.read()


GIT_ID = ["-c", "user.name=t", "-c", "user.email=t@example.com"]  # leakscan:allow:email: a fictional identity for throwaway test commits


def sh(*args, cwd=None):
    return subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True).stdout


class HookGitEnv(unittest.TestCase):
    def test_a_hooks_git_dir_does_not_reach_a_read(self):
        """490/090: inside a git hook, every git call answered about the hook's
        repo. ccfleet forgets it at its start, for itself and what it starts."""
        tmp = tempfile.mkdtemp(prefix="ccfleet-hookenv-")
        self.addCleanup(subprocess.run, ["rm", "-rf", tmp])
        for name in ("mine", "hooks"):
            subprocess.run(["git", "init", "-q", "-b", name, os.path.join(tmp, name)], check=True)
        code = (f"import importlib.machinery, importlib.util, sys\n"
                f"l = importlib.machinery.SourceFileLoader('c', {TOOL!r})\n"
                "s = importlib.util.spec_from_loader('c', l)\n"
                "m = importlib.util.module_from_spec(s); l.exec_module(m)\n"
                "m.drop_hook_git_env()\n"
                f"print(m.worktree_branch({os.path.join(tmp, 'mine')!r}))\n")
        out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True,
                             env=dict(os.environ, GIT_DIR=os.path.join(tmp, "hooks", ".git")))
        self.assertEqual(out.stdout.strip(), "mine", out.stderr)


class Gate(unittest.TestCase):
    g = {"max_load": 24, "min_mem_pct": 25, "min_disk_gb": 20}

    def r(self, l1=1, l5=1, mem=50, disk=100):
        return {"load": (l1, l5, 1), "mem_pct": mem, "disk_gb": disk}

    def test_headroom_goes(self):
        self.assertTrue(cf.gate_ok(self.g, self.r()))

    def test_each_reading_holds(self):
        for kw in ({"l1": 30}, {"l5": 24}, {"mem": 10}, {"disk": 5}):
            self.assertFalse(cf.gate_ok(self.g, self.r(**kw)), kw)

    def test_unreadable_memory_holds_unless_disabled(self):
        self.assertFalse(cf.gate_ok(self.g, self.r(mem=None)))
        self.assertTrue(cf.gate_ok({**self.g, "min_mem_pct": 0}, self.r(mem=None)))


class Render(unittest.TestCase):
    cfg = {"private_names": ["secret-root"], "repos": {"hidden": {"visibility": "private"}}}

    def test_fills_known_and_reports_unfilled(self):
        out, left = cf.render("a {REPO} b {MISSING} c {lower} d", {"REPO": "x"})
        self.assertEqual(out, "a x b {MISSING} c {lower} d")
        self.assertEqual(left, ["MISSING"])

    def test_private_names_blocked_for_public_and_unknown(self):
        text = "see secret-root and hidden here"
        for vis in ("PUBLIC", "UNKNOWN"):
            self.assertEqual(cf.private_hits(self.cfg, text, vis), ["hidden", "secret-root"])
        self.assertEqual(cf.private_hits(self.cfg, text, "PRIVATE"), [])

    def test_private_name_match_is_whole_word(self):
        self.assertEqual(cf.private_hits(self.cfg, "unhidden secret-rooted", "PUBLIC"), [])


class Harvest(unittest.TestCase):
    def test_reads_json_after_a_warning_line(self):
        with tempfile.NamedTemporaryFile("w", delete=False) as f:
            f.write('warning: something\n{"session_id": "s1", "result": "x\\nRESULT: BUDGET EXHAUSTED at act 1"}')
        self.addCleanup(os.remove, f.name)
        _, sid, res = cf.harvest(f.name)
        self.assertEqual((sid, res), ("s1", "BUDGET EXHAUSTED"))

    def test_no_result_line_is_unknown(self):
        with tempfile.NamedTemporaryFile("w", delete=False) as f:
            f.write("usage limit reached")
        self.addCleanup(os.remove, f.name)
        self.assertEqual(cf.harvest(f.name)[2], "UNKNOWN")


class TranscriptFallback(unittest.TestCase):
    """`claude -p` prints only the last turn; a RESULT written earlier is read
    from the session's transcript under $CLAUDE_CONFIG_DIR."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="ccfleet-tr-")
        self.addCleanup(subprocess.run, ["rm", "-rf", self.tmp])
        d = os.path.join(self.tmp, "projects", "-some-worktree")
        os.makedirs(d)
        entries = [
            {"type": "assistant", "timestamp": "2026-01-01T10:00:00.000Z",
             "message": {"content": [{"type": "text", "text": "old run\nRESULT: BUDGET EXHAUSTED"}]}},
            {"type": "user", "timestamp": "2026-01-01T11:00:01.000Z",
             "message": {"content": "RESULT: FAILED (a prompt, not the session's own words)"}},
            {"type": "assistant", "timestamp": "2026-01-01T11:00:02.000Z",
             "message": {"content": [{"type": "text", "text": "report\nITEM: x:010\nRESULT: DONE"}]}},
            {"type": "assistant", "timestamp": "2026-01-01T11:00:02.500Z",
             "message": {"content": [{"type": "text", "text": "Next I will write RESULT: FAILED if it breaks."}]}},
            {"type": "assistant", "timestamp": "2026-01-01T11:00:03.000Z",
             "message": {"content": [{"type": "text", "text": "Noted."}]}},
        ]
        wr(os.path.join(d, "s-42.jsonl"), "".join(json.dumps(e) + "\n" for e in entries) + "not json\n")
        self.log = os.path.join(self.tmp, "log.json")
        wr(self.log, json.dumps({"session_id": "s-42", "result": "Noted."}))
        patcher = mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": self.tmp})
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_newest_assistant_result_is_taken(self):
        text, sid, res = cf.harvest(self.log)
        self.assertEqual((sid, res), ("s-42", "DONE"))
        self.assertIn("read from the session transcript", text)

    def test_entries_before_the_launch_are_not_read(self):
        self.assertTrue(cf.transcript_result("s-42", since="2026-01-01T11:00:00").endswith("RESULT: DONE"))
        self.assertEqual(cf.transcript_result("s-42", since="2026-01-01T12:00:00"), "")

    def test_no_transcript_stays_unknown(self):
        wr(self.log, json.dumps({"session_id": "s-none", "result": "Noted."}))
        self.assertEqual(cf.harvest(self.log)[2], "UNKNOWN")
        self.assertEqual(cf.transcript_result("../s-42"), "", "a session id is never a path")


class PickParsing(unittest.TestCase):
    def test_tabs_keep_spaces_inside_fields(self):
        self.assertEqual(cf.parse_pick("noise\nbeta\t020\tdocs/the brief.md\n"),
                         ["beta", "020", "docs/the brief.md"])

    def test_no_tab_splits_on_whitespace(self):
        self.assertEqual(cf.parse_pick("alpha 010 docs/brief.md\n\n"), ["alpha", "010", "docs/brief.md"])
        self.assertEqual(cf.parse_pick("\n"), [])


class PacingFiles(unittest.TestCase):
    """The stop file counts only when written after the driver started, and
    <kit_dir>/max is the live ceiling."""

    def setUp(self):
        self.kit = tempfile.mkdtemp(prefix="ccfleet-kit-")
        self.addCleanup(subprocess.run, ["rm", "-rf", self.kit])
        self.cfg = {"kit_dir": self.kit}

    def test_stale_stop_file_is_ignored_and_said_once(self):
        stop = os.path.join(self.kit, "stop")
        wr(stop, "")
        old = time.time() - 3600
        os.utime(stop, (old, old))
        pace = cf.Pacing(self.cfg, 2)
        self.assertFalse(pace.stop())
        self.assertFalse(pace.stop())
        log = rd(os.path.join(self.kit, "driver.log"))
        self.assertEqual(log.count("stop file ignored"), 1)
        new = time.time() + 1
        os.utime(stop, (new, new))  # touched again during the run
        self.assertTrue(pace.stop())

    def test_max_file_is_written_read_live_and_removed(self):
        pace = cf.Pacing(self.cfg, 3)
        path = os.path.join(self.kit, "max")
        self.assertEqual(rd(path).strip(), "3")
        wr(path, "1\n")
        self.assertEqual(pace.max(), 1)
        wr(path, "lots")
        self.assertEqual(pace.max(), 1, "an unreadable value keeps the last good one")
        wr(path, "0")
        self.assertEqual(pace.max(), 0, "0 holds every new start")
        log = rd(os.path.join(self.kit, "driver.log"))
        self.assertIn("max 3 -> 1", log)
        self.assertIn("max file unreadable", log)
        pace.close()
        self.assertFalse(os.path.exists(path))

    def test_gate_file_is_written_read_live_and_removed(self):
        """Gap 3 (210/730): the gate is live as the ceiling is. A changed
        number is the next loop's gate, a corrupt file keeps the last good one
        (said once, never loosened), and a partial file changes only what it names."""
        self.cfg["gate"] = {"max_load": 8, "min_mem_pct": 25, "min_disk_gb": 20}
        pace = cf.Pacing(self.cfg, 2)
        path = os.path.join(self.kit, "gate")
        self.assertEqual(json.loads(rd(path)), {"max_load": 8, "min_mem_pct": 25, "min_disk_gb": 20})
        self.assertEqual(pace.gate()["max_load"], 8, "unchanged: the start gate")
        wr(path, json.dumps({"max_load": 40, "min_mem_pct": 25, "min_disk_gb": 20}))
        self.assertEqual(pace.gate()["max_load"], 40)
        self.assertEqual(self.cfg["gate"]["max_load"], 40, "cfg holds the gate in force")
        bad = ["{not json", "[1, 2]", "{}", '{"max_load": "lots"}', '{"max_load": true}',
               '{"max_load": -1}', '{"max_lod": 99}', '{"max_load": NaN}', "\xff\xfe", ""]
        for text in bad:
            with open(path, "wb") as f:
                f.write(b"\xff\xfe" if text == "\xff\xfe" else text.encode())
            self.assertEqual(pace.gate(), {"max_load": 40, "min_mem_pct": 25, "min_disk_gb": 20}, repr(text))
        wr(path, '{"min_mem_pct": 5}')
        self.assertEqual(pace.gate(), {"max_load": 40, "min_mem_pct": 5, "min_disk_gb": 20})
        os.remove(path)
        self.assertEqual(pace.gate()["max_load"], 40, "a missing file keeps the last good gate")
        log = rd(os.path.join(self.kit, "driver.log"))
        self.assertIn("gate {'max_load': 8", log)
        self.assertIn("-> {'max_load': 40", log)
        self.assertIn("is not a usable gate", log)
        self.assertIn("cannot be read", log)
        self.assertEqual(log.count("not a usable gate (unknown key max_lod)"), 1)
        self.assertEqual(log.count("is not a usable gate (not a JSON object of gate numbers)"), 2, "said once per text")
        pace.close()
        self.assertFalse(os.path.exists(path))


class EndToEnd(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="ccfleet-")
        t = self.tmp
        for d in ("src", "remotes", "wt", "kit"):
            os.makedirs(os.path.join(t, d))
        self.repos = ["alpha", "beta"]
        for r in self.repos:
            bare = os.path.join(t, "remotes", r + ".git")
            sh("git", "init", "-q", "--bare", "-b", "main", bare)
            prim = os.path.join(t, "src", r)
            sh("git", "clone", "-q", bare, prim)
            sh("git", *GIT_ID, "commit", "-q",
               "--allow-empty", "-m", "init", cwd=prim)
            os.makedirs(os.path.join(prim, "docs"))
            wr(os.path.join(prim, "docs", "brief.md"), "brief\n")
            wr(os.path.join(prim, "docs", "the brief.md"), "a brief whose name has a space\n")
            sh("git", "add", "docs/brief.md", "docs/the brief.md", cwd=prim)
            sh("git", *GIT_ID, "commit", "-q", "-m", "b", cwd=prim)
            sh("git", "push", "-q", "origin", "HEAD:main", cwd=prim)
            sh("git", "remote", "set-head", "origin", "main", cwd=prim)
        self.claude = os.path.join(t, "claude")
        wr(self.claude, FAKE_CLAUDE.replace("@PY@", sys.executable))
        self.queue = os.path.join(t, "queue")
        wr(self.queue, FAKE_QUEUE.format(py=sys.executable, root=t))
        for p in (self.claude, self.queue):
            os.chmod(p, 0o755)
        self.prompt = os.path.join(t, "prompt.md")
        wr(self.prompt, "Work on {REPO} ({VIS}) in {WT}. {ASK} {LANDING}\n")
        # A fold's own template: a fold never runs pass_prompt (DV1).
        self.fold = os.path.join(t, "fold.md")
        wr(self.fold, "Fold {ITEM} of {REPO} in {WT}. {LANDING}\n")
        self.cfg = {
            "kit_dir": os.path.join(t, "kit"), "repos_root": os.path.join(t, "src"),
            "worktrees_root": os.path.join(t, "wt"), "default_model": "model-default",
            "claude_bin": self.claude, "claude_args": ["--dangerously-skip-permissions"], "nice": 0,
            "stagger_seconds": 0, "poll_seconds": 0.1,
            "gate": {"max_load": 10**6, "min_mem_pct": 0, "min_disk_gb": 0, "min_cpu_speed_pct": 0},
            "governor": False,  # the real machine's heat must not move a test's ceiling
            "private_names": ["secret-root"], "vars": {"ASK": "Make it healthy."},
            "repos": {"alpha": {"visibility": "public", "model": "model-alpha"},
                      "beta": {"visibility": "private"}},
            "pass_prompt": self.prompt, "pass_model": "model-pass",
            "queue": {"next": [self.queue, "next", "{LAUNCHED}"],
                      "ranked": [self.queue, "ranked", "{BY}"],
                      "take": [self.queue, "take", "{REPO}:{ITEM}", "{BRIEF}"],
                      "release": [self.queue, "release", "{REPO}:{ITEM}"]},
        }
        self.cfgpath = os.path.join(t, "cfg.json")
        self.write_cfg()
        self.env = {**os.environ, "FAKE_CLAUDE_LOG": os.path.join(t, "claude.log"),
                    "CLAUDE_CONFIG_DIR": os.path.join(t, "claude-config")}

    def tearDown(self):
        for r in self.repos:
            subprocess.run(["git", "worktree", "prune"], cwd=os.path.join(self.tmp, "src", r))
        subprocess.run(["rm", "-rf", self.tmp])

    def write_cfg(self):
        wr(self.cfgpath, json.dumps(self.cfg))

    def cli(self, *args, env=None):
        return subprocess.run([sys.executable, TOOL, "--config", self.cfgpath, "--by", "orch-1", *args],
                              capture_output=True, text=True, env=env or self.env, timeout=120)

    def calls(self):
        p = os.path.join(self.tmp, "claude.log")
        return [json.loads(l) for l in rd(p).splitlines()] if os.path.exists(p) else []

    def test_run_bills_the_repo_and_cleans_up(self):
        r = self.cli("run", "alpha", "--prompt", self.prompt)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("result=DONE", r.stdout)
        (call,) = self.calls()
        self.assertEqual(os.path.basename(call["cwd"]), "alpha")  # the billing key
        self.assertEqual(call["stdin"], "")  # stdin was /dev/null
        argv = call["argv"]
        self.assertEqual(argv[argv.index("--model") + 1], "model-alpha")
        self.assertIn("Make it healthy.", argv[-1])
        self.assertIn("(PUBLIC)", argv[-1])
        self.assertFalse(os.path.exists(call["cwd"]), "worktree left behind")
        day = os.listdir(os.path.join(self.tmp, "kit", "results"))[0]
        res = rd(os.path.join(self.tmp, "kit", "results", day, "alpha.md"))
        self.assertIn("<!-- session sess-alpha rc=0 result=DONE -->", res)

    def test_run_in_an_existing_worktree_keeps_it(self):
        wt = os.path.join(self.tmp, "wt", "pass-0101", "beta")
        os.makedirs(os.path.dirname(wt))
        sh("git", "worktree", "add", "-q", "--detach", wt, "origin/main", cwd=os.path.join(self.tmp, "src", "beta"))
        r = self.cli("run", "beta", "--prompt", self.prompt, "--in", wt)
        self.assertEqual(r.returncode, 0, r.stderr)
        (call,) = self.calls()
        self.assertEqual(os.path.realpath(call["cwd"]), os.path.realpath(wt))
        self.assertTrue(os.path.isdir(wt), "an adopted worktree is the caller's to remove")
        r = self.cli("run", "alpha", "--prompt", self.prompt, "--in", wt)
        self.assertEqual(r.returncode, cf.EXIT_SETUP, "basename must be the repo: it is the billing key")

    def test_public_prompt_naming_a_private_name_is_refused(self):
        self.cfg["vars"]["ASK"] = "as done in secret-root"
        self.write_cfg()
        r = self.cli("run", "alpha", "--prompt", self.prompt)
        self.assertEqual(r.returncode, cf.EXIT_GUARD)
        self.assertIn("secret-root", r.stderr)
        self.assertEqual(self.calls(), [])
        self.assertEqual(os.listdir(os.path.join(self.tmp, "wt")), [])

    def test_unfilled_placeholder_is_refused(self):
        wr(self.prompt, mode="a", text="{NOPE}\n")
        r = self.cli("run", "beta", "--prompt", self.prompt)
        self.assertEqual(r.returncode, cf.EXIT_GUARD)
        self.assertIn("{NOPE}", r.stderr)

    def test_reset_reached_starts_nothing(self):
        self.cfg["reset_utc"] = "2000-01-01T00:00"
        self.write_cfg()
        r = self.cli("run", "beta", "--prompt", self.prompt)
        self.assertEqual(r.returncode, cf.EXIT_RESET)
        self.assertEqual(self.calls(), [])

    def test_dry_run_launches_nothing(self):
        r = self.cli("run", "beta", "--prompt", self.prompt, "--dry-run")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("< /dev/null", r.stdout)
        self.assertEqual(self.calls(), [])

    def test_drive_runs_every_job_then_resumes_by_skipping(self):
        jobs = os.path.join(self.tmp, "jobs.tsv")
        task = os.path.join(self.tmp, "task.md")
        wr(task, "Line one.\nLine two.\n")
        wr(jobs, f"# comment\nalpha\talpha\t{self.prompt}\n"
                              f"beta\tbeta-one\t{self.prompt}\tMODEL=model-x\n"
                              f"beta\tbeta-two\t{self.prompt}\tASK=Other ask.\n"
                              f"alpha\talpha-task\t{self.prompt}\tASK=@file:{task}\n")
        r = self.cli("drive", jobs, "--max", "3", "--serial-per-repo")
        self.assertIn("ASK=@file:", rd(jobs))
        self.assertEqual(r.returncode, 0, r.stderr)
        calls = self.calls()
        self.assertEqual(sorted(os.path.basename(c["cwd"]) for c in calls), ["alpha", "alpha", "beta", "beta"])
        models = {c["argv"][c["argv"].index("--model") + 1] for c in calls}
        self.assertEqual(models, {"model-alpha", "model-x", "model-default"})
        self.assertTrue(any("Other ask." in c["argv"][-1] for c in calls))
        self.assertTrue(any("Line one.\nLine two." in c["argv"][-1] for c in calls), "@file: not read")
        r = self.cli("drive", jobs)
        self.assertEqual(len(self.calls()), 4, "a re-run must skip jobs with a result today")
        log = rd(os.path.join(self.tmp, "kit", "driver.log"))
        self.assertIn("skip beta-two", log)
        # serial per repo: the second beta job starts only after the first ends
        self.assertLess(log.index("done beta-one"), log.index("start beta-two"))

    def test_drain_takes_runs_and_releases_until_empty(self):
        wr(os.path.join(self.tmp, "queue.txt"), "alpha 010 docs/brief.md\nbeta 020 docs/brief.md\n")
        wr(self.prompt, "Pass {ITEM} brief {BRIEF} in {WT}\n")
        r = self.cli("drain", "--max", "2")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("DRAIN EXIT: queue empty", r.stdout)
        self.assertEqual(sorted(rd(os.path.join(self.tmp, "take.log")).split()),
                         sorted(["alpha:010", "beta:020", "docs/brief.md", "docs/brief.md"]))
        self.assertEqual(sorted(rd(os.path.join(self.tmp, "release.log")).split()),
                         ["alpha:010", "beta:020"])
        self.assertEqual({c["argv"][c["argv"].index("--model") + 1] for c in self.calls()}, {"model-pass"})

    def test_drain_stops_after_three_unclean_ends_and_keeps_claims(self):
        wr(os.path.join(self.tmp, "queue.txt"), 
            "".join(f"beta {n:03d} docs/brief.md\n" for n in range(1, 6)))
        wr(self.prompt, "Pass {ITEM}\n")
        r = self.cli("drain", "--max", "1", env={**self.env, "FAKE_RESULT": "FAILED"})
        self.assertIn("DRAIN EXIT: failures", r.stdout)
        self.assertEqual(len(self.calls()), 3)
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "release.log")))
        # an unclean pass keeps its worktree for a resume
        self.assertEqual(len(os.listdir(os.path.join(self.tmp, "wt"))), 3)


    def test_every_launch_sets_the_wait_ceiling_and_the_config_env(self):
        self.cfg["env"] = {"FAKE_EXTRA_ENV": "from-config", "CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS": "600000"}
        self.write_cfg()
        r = self.cli("run", "alpha", "--prompt", self.prompt)
        self.assertEqual(r.returncode, 0, r.stderr)
        (call,) = self.calls()
        self.assertEqual(call["ceiling"], "0", "the ceiling is always off, whatever the config says")
        self.assertEqual(call["extra"], "from-config")

    def test_a_result_only_in_the_transcript_is_harvested(self):
        r = self.cli("run", "alpha", "--prompt", self.prompt, env={**self.env, "FAKE_TRANSCRIPT": "1"})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("result=DONE", r.stdout)
        day = os.listdir(os.path.join(self.tmp, "kit", "results"))[0]
        res = rd(os.path.join(self.tmp, "kit", "results", day, "alpha.md"))
        self.assertIn("read from the session transcript", res)
        self.assertIn("did the work", res)

    def commit_claude_md(self, repo, text):
        prim = os.path.join(self.tmp, "src", repo)
        wr(os.path.join(prim, "CLAUDE.md"), text)
        sh("git", "add", "CLAUDE.md", cwd=prim)
        sh("git", *GIT_ID, "commit", "-q", "-m", "pin", cwd=prim)
        sh("git", "push", "-q", "origin", "HEAD:main", cwd=prim)

    def test_pin_is_resolved_per_repo_or_said_unresolved(self):
        self.commit_claude_md("alpha", "Pinned to atelier@ABC1234 here.\n")
        wr(self.prompt, "Bump {REPO} from {PIN}.\n")
        r = self.cli("run", "alpha", "--prompt", self.prompt)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("PIN abc1234 for alpha (from pins.py)", r.stdout)
        r = self.cli("run", "beta", "--prompt", self.prompt)
        self.assertIn("PIN UNRESOLVED for beta", r.stdout)
        prompts = [c["argv"][-1] for c in self.calls()]
        self.assertEqual(prompts, ["Bump alpha from abc1234.\n", "Bump beta from UNRESOLVED.\n"])
        # a checkout behind its own mainline does not answer for it (320/1100)
        prim = os.path.join(self.tmp, "src", "alpha")
        self.commit_claude_md("alpha", "Pinned to atelier@BCD2345 here.\n")
        sh("git", "reset", "-q", "--hard", "HEAD~1", cwd=prim)
        self.assertIn("ABC1234", rd(os.path.join(prim, "CLAUDE.md")))
        r = self.cli("run", "alpha", "--prompt", self.prompt)
        self.assertIn("PIN bcd2345 for alpha (from pins.py)", r.stdout)
        sh("git", "pull", "-q", "--ff-only", "origin", "main", cwd=prim)
        self.commit_claude_md("alpha", "Pinned to atelier@ABC1234 here.\n")
        # with no pins.py to ask, the CLAUDE.md on the mainline answers
        self.cfg["vars"]["ATELIER"] = os.path.join(self.tmp, "no-atelier-here")
        self.write_cfg()
        r = self.cli("run", "alpha", "--prompt", self.prompt)
        self.assertIn("PIN abc1234 for alpha (from CLAUDE.md)", r.stdout)
        # a supplied pin is used as given, and nothing is resolved
        r = self.cli("run", "alpha", "--prompt", self.prompt, "--set", "PIN=feed123")
        self.assertNotIn("PIN abc1234", r.stdout)
        self.assertEqual(self.calls()[-1]["argv"][-1], "Bump alpha from feed123.\n")

    def test_drain_splits_on_tabs_and_detaches_its_passes(self):
        wr(os.path.join(self.tmp, "queue.txt"), "beta\t020\tdocs/the brief.md\n")
        wr(self.prompt, "Pass {ITEM} brief {BRIEF} in {WT}\n")
        r = self.cli("drain", "--max", "1")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("DRAIN EXIT: queue empty", r.stdout)
        self.assertIn("beta:020 docs/the brief.md", rd(os.path.join(self.tmp, "take.log")))
        self.assertEqual(rd(os.path.join(self.tmp, "release.log")).split(), ["beta:020"])
        (call,) = self.calls()
        self.assertIn("brief docs/the brief.md in", call["argv"][-1])
        self.assertNotEqual(call["posix_sid"], os.getsid(0), "a pass must run in its own session")
        (launched,) = [f for f in os.listdir(os.path.join(self.tmp, "kit")) if f.startswith("launched-")]
        self.assertEqual(rd(os.path.join(self.tmp, "kit", launched)), "beta\t020\tdocs/the brief.md\n")
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "kit", "max")), "the live ceiling is tidied")

    def test_a_pass_and_its_resume_share_one_review_log_path(self):
        wr(os.path.join(self.tmp, "queue.txt"), "beta 160/030 docs/brief.md\n")
        wr(self.prompt, "Log {REVIEW_LOG}\n")
        r = self.cli("drain", env={**self.env, "FAKE_RESULT": "FAILED"})
        self.assertEqual(r.returncode, 0, r.stderr)
        want = cf.review_log({"kit_dir": os.path.join(self.tmp, "kit")}, "beta", "160/030")
        self.assertTrue(os.path.basename(want).startswith("beta-160-030-"))
        self.assertEqual(self.calls()[0]["argv"][-1], f"Log {want}\n")
        self.assertTrue(os.path.isdir(os.path.dirname(want)))
        (wt,) = [os.path.join(self.tmp, "wt", d, "beta") for d in os.listdir(os.path.join(self.tmp, "wt"))]
        r = self.cli("resume", "beta", wt, "sess-beta", "--prompt", self.prompt, "--item", "160/030")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(self.calls()[1]["argv"][-1], f"Log {want}\n")

    def test_drain_with_an_empty_queue_exits_4(self):
        wr(os.path.join(self.tmp, "queue.txt"), "")
        r = self.cli("drain")
        self.assertEqual(r.returncode, cf.EXIT_EMPTY, r.stderr)
        self.assertIn("DRAIN EXIT: queue empty", r.stdout)

    def test_a_failing_queue_next_is_not_an_empty_queue(self):
        wr(os.path.join(self.tmp, "queue.txt"), "alpha 010 docs/brief.md\n")
        r = self.cli("drain", env={**self.env, "FAKE_QUEUE_RC_NEXT": "3"})
        self.assertEqual(r.returncode, cf.EXIT_SETUP, r.stdout + r.stderr)
        self.assertIn("DRAIN EXIT: queue error", r.stdout)
        self.assertIn("queue next failed rc=3: queue tool broke", rd(os.path.join(self.tmp, "kit", "driver.log")))
        self.assertEqual(self.calls(), [])

    def test_an_unranked_queue_starts_nothing(self):
        wr(os.path.join(self.tmp, "queue.txt"), "alpha 010 docs/brief.md\n")
        r = self.cli("drain", env={**self.env, "FAKE_QUEUE_RC_RANKED": "5"})
        self.assertEqual(r.returncode, cf.EXIT_SETUP, r.stdout + r.stderr)
        self.assertIn("DRAIN EXIT: not ranked", r.stdout)
        self.assertEqual(rd(os.path.join(self.tmp, "ranked.log")), "orch-1\n")
        self.assertEqual(self.calls(), [])
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "take.log")))

    def test_a_drain_config_without_ranked_is_refused(self):
        del self.cfg["queue"]["ranked"]
        self.write_cfg()
        r = self.cli("drain")
        self.assertEqual(r.returncode, cf.EXIT_USAGE, r.stdout + r.stderr)
        self.assertIn("queue.ranked", r.stdout + r.stderr)

    def test_a_fresh_kit_dir_is_made_by_the_driver(self):
        self.cfg["kit_dir"] = os.path.join(self.tmp, "fresh", "kit")
        self.write_cfg()
        wr(os.path.join(self.tmp, "queue.txt"), "")
        r = self.cli("drain")
        self.assertEqual(r.returncode, cf.EXIT_EMPTY, r.stdout + r.stderr)

    def test_a_dry_drain_reads_its_passes_as_ended(self):
        wr(os.path.join(self.tmp, "queue.txt"), "alpha 010 docs/brief.md\nbeta 020 docs/brief.md\n")
        r = self.cli("drain", "--max", "1", "--dry-run")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        log = rd(os.path.join(self.tmp, "kit", "driver.log"))
        self.assertNotIn("ended early", log)
        self.assertEqual(log.count("result=DRY"), 2)
        self.assertEqual(self.calls(), [])

    def test_a_queue_offering_a_launched_pass_again_is_not_rerun(self):
        wr(os.path.join(self.tmp, "queue.txt"), "alpha 010 docs/brief.md\n")
        r = self.cli("drain", "--max", "1", env={**self.env, "FAKE_QUEUE_IGNORE_LAUNCHED": "1"})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(len(self.calls()), 1)
        self.assertIn("again, already launched", rd(os.path.join(self.tmp, "kit", "driver.log")))

    def test_a_stale_stop_file_does_not_end_a_new_drain(self):
        wr(os.path.join(self.tmp, "queue.txt"), "alpha 010 docs/brief.md\n")
        stop = os.path.join(self.tmp, "kit", "stop")
        wr(stop, "")
        old = time.time() - 7 * 86400
        os.utime(stop, (old, old))
        r = self.cli("drain")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(len(self.calls()), 1)
        self.assertIn("stop file ignored", rd(os.path.join(self.tmp, "kit", "driver.log")))

    def test_launched_list_is_keyed_by_the_reset(self):
        self.cfg["reset_utc"] = "2099-01-05T23:00"
        self.write_cfg()
        wr(os.path.join(self.tmp, "queue.txt"), "alpha 010 docs/brief.md\n")
        self.cli("drain")
        self.assertTrue(os.path.isfile(os.path.join(self.tmp, "kit", "launched-reset-2099-01-05T2300.txt")))

    def test_launched_list_is_keyed_by_the_resolved_weekly_reset(self):
        """210/830: a standing weekly reset keys the list by the reset it
        resolved to, never by the raw text."""
        self.cfg["reset_utc"] = "weekly:Sun 23:00"
        self.write_cfg()
        wr(os.path.join(self.tmp, "queue.txt"), "alpha 010 docs/brief.md\n")
        self.cli("drain")
        names = [f for f in os.listdir(os.path.join(self.tmp, "kit")) if f.startswith("launched-")]
        want = f"launched-reset-{cf.resolve_reset('weekly:Sun 23:00'):%Y-%m-%dT%H%M}.txt"
        self.assertEqual(names, [want], names)

    def test_ended_hook_release_on_and_stop_on(self):
        q = self.cfg["queue"]
        q["take"] = [self.queue, "take", "{REPO}:{ITEM}", "{WT}", "{LOG}"]
        q["ended"] = [self.queue, "ended", "{REPO}:{ITEM}", "{RESULT}", "{SESSION}", "{WT}", "{LOG}"]
        q["release_on"] = ["DONE", "SKIPPED", "REFUSED"]
        q["stop_on"] = ["BUDGET EXHAUSTED", "STOPPED"]
        self.write_cfg()
        wr(os.path.join(self.tmp, "queue.txt"), "beta 001 docs/brief.md\nbeta 002 docs/brief.md\n")
        wr(self.prompt, "Pass {ITEM}\n")
        r = self.cli("drain", "--max", "1", env={**self.env, "FAKE_RESULT": "REFUSED"})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(rd(os.path.join(self.tmp, "release.log")).split(), ["beta:001", "beta:002"])
        take = rd(os.path.join(self.tmp, "take.log")).splitlines()[0].split()
        self.assertTrue(take[1].endswith("/beta") and take[2].endswith(".json"), take)
        ended = rd(os.path.join(self.tmp, "ended.log")).splitlines()
        self.assertEqual([l.split()[:3] for l in ended],
                         [["beta:001", "REFUSED", "sess-beta"], ["beta:002", "REFUSED", "sess-beta"]])
        self.assertEqual(os.listdir(os.path.join(self.tmp, "wt")), [], "a released pass loses its worktree")
        for f in ("release.log", "ended.log", "take.log"):
            os.remove(os.path.join(self.tmp, f))
        wr(os.path.join(self.tmp, "queue.txt"), "beta 003 docs/brief.md\nbeta 004 docs/brief.md\n")
        r = self.cli("drain", "--max", "1", env={**self.env, "FAKE_RESULT": "STOPPED"})
        self.assertIn("DRAIN EXIT: result STOPPED", r.stdout)
        self.assertEqual(rd(os.path.join(self.tmp, "ended.log")).split()[:2], ["beta:003", "STOPPED"])
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "release.log")))
        self.assertEqual(len(self.calls()), 3)

    def test_resume_fills_every_value_and_checks_the_release(self):
        wr(self.prompt, "Resume {SESSION} {ITEM} {PRIMARY} {NOTES} {SCRATCH} {PIN}\n")
        self.cfg["repos"]["beta"]["notes"] = "Beta notes."
        self.write_cfg()

        def worktree(n):
            wt = os.path.join(self.tmp, "wt", f"pass-{n}", "beta")
            os.makedirs(os.path.dirname(wt))
            sh("git", "worktree", "add", "-q", "--detach", wt, "origin/main",
               cwd=os.path.join(self.tmp, "src", "beta"))
            return wt

        wt = worktree(1)
        r = self.cli("resume", "beta", wt, "sess-old", "--prompt", self.prompt, "--item", "020",
                     env={**self.env, "FAKE_QUEUE_RC_RELEASE": "1"})
        self.assertEqual(r.returncode, cf.EXIT_CLAIM, r.stdout + r.stderr)
        self.assertIn("release refused", r.stdout)
        self.assertTrue(os.path.isdir(wt), "a refused release keeps the worktree")
        argv = self.calls()[0]["argv"]
        self.assertEqual(argv[argv.index("--resume") + 1], "sess-old")
        self.assertIn(f"Resume sess-old 020 {os.path.join(self.tmp, 'src', 'beta')} Beta notes. "
                      f"{os.path.join(self.tmp, 'kit', 'scratch', 'beta')}/ UNRESOLVED", argv[-1])
        self.assertEqual(self.calls()[0]["ceiling"], "0")
        wt = worktree(2)
        r = self.cli("resume", "beta", wt, "sess-old", "--prompt", self.prompt, "--item", "020")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertFalse(os.path.isdir(wt), "a released resume removes the worktree")


    # ----- the 160/1450 findings, end to end -----

    def worktrees(self):
        root = os.path.join(self.tmp, "wt")
        return [os.path.join(root, d, r) for d in os.listdir(root) for r in os.listdir(os.path.join(root, d))]

    def test_a_nonzero_exit_keeps_the_worktree_and_is_not_done(self):
        """FL1: rc=1 with a RESULT: DONE printed is an error end."""
        r = self.cli("run", "alpha", "--prompt", self.prompt, env={**self.env, "FAKE_RC": "1"})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("rc=1 result=ERROR", r.stdout)
        self.assertEqual(len(self.worktrees()), 1, "an error end keeps its worktree")

    def test_a_cut_off_pass_keeps_its_claim_and_its_worktree(self):
        """FL1: the drain path: an error end releases nothing."""
        wr(os.path.join(self.tmp, "queue.txt"), "beta 010 docs/brief.md\n")
        wr(self.prompt, "Pass {ITEM}\n")
        r = self.cli("drain", "--max", "1", env={**self.env, "FAKE_IS_ERROR": "1"})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "release.log")))
        self.assertEqual(len(self.worktrees()), 1)
        self.assertIn("result=ERROR", rd(os.path.join(self.tmp, "kit", "driver.log")))

    def test_a_worktree_holding_work_is_never_removed(self):
        """FL1, FL6, 210/560: a clean RESULT that leaves uncommitted files or
        unpushed commits reads as UNLANDED, keeps the tree, and says why."""
        for flag, said in (("FAKE_DIRTY", "uncommitted"), ("FAKE_COMMIT", "on no remote branch")):
            r = self.cli("run", "alpha", "--prompt", self.prompt, "--label", flag.lower(),
                         env={**self.env, flag: "1"})
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("result=UNLANDED", r.stdout)
            self.assertIn("the session said RESULT DONE but left", r.stdout)
            self.assertIn("KEPT worktree", r.stdout)
            self.assertIn(said, r.stdout)
            day = os.listdir(os.path.join(self.tmp, "kit", "results"))[0]
            res = rd(os.path.join(self.tmp, "kit", "results", day, flag.lower() + ".md"))
            self.assertIn("result=UNLANDED -->", res.splitlines()[0])
            self.assertIn("RESULT DONE read as UNLANDED", res)
        self.assertEqual(len(self.worktrees()), 2)
        self.assertTrue(any(os.path.exists(os.path.join(w, "left-behind.txt")) for w in self.worktrees()))

    def test_a_clean_pass_that_leaves_unlanded_work_keeps_its_claim_and_resumes(self):
        """210/560 part 2 (the principal, 2026-11-23: "Treat as not clean"): a
        DONE pass whose worktree holds uncommitted work releases nothing, keeps
        its worktree, counts as unclean, and its resume releases once it lands."""
        q = self.cfg["queue"]
        q["ended"] = [self.queue, "ended", "{REPO}:{ITEM}", "{RESULT}"]
        self.write_cfg()
        wr(os.path.join(self.tmp, "queue.txt"), "beta 030 docs/brief.md\n")
        wr(self.prompt, "Pass {ITEM}\n")
        r = self.cli("drain", "--max", "1", env={**self.env, "FAKE_DIRTY": "1"})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "release.log")), "the claim was released")
        self.assertEqual(rd(os.path.join(self.tmp, "ended.log")).split(), ["beta:030", "UNLANDED"])
        (wt,) = self.worktrees()
        self.assertTrue(os.path.exists(os.path.join(wt, "left-behind.txt")))
        self.assertIn("result=UNLANDED", rd(os.path.join(self.tmp, "kit", "driver.log")))
        # Resumed while the work is still unlanded: still not clean.
        r = self.cli("resume", "beta", wt, "sess-beta", "--prompt", self.prompt, "--item", "030")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("result=UNLANDED", r.stdout)
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "release.log")))
        self.assertTrue(os.path.isdir(wt))
        # Landed (here: the stray file removed), the resume releases and removes.
        os.remove(os.path.join(wt, "left-behind.txt"))
        r = self.cli("resume", "beta", wt, "sess-beta", "--prompt", self.prompt, "--item", "030")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("result=DONE", r.stdout)
        self.assertEqual(rd(os.path.join(self.tmp, "release.log")).split(), ["beta:030"])
        self.assertFalse(os.path.isdir(wt))

    def test_unlanded_may_not_be_a_release_word(self):
        self.cfg["queue"]["release_on"] = ["DONE", "UNLANDED"]
        self.write_cfg()
        r = self.cli("check")
        self.assertEqual(r.returncode, cf.EXIT_USAGE)
        self.assertIn("may not hold UNLANDED", r.stderr)

    # ----- 210/560 part 1: the config is the whole grant -----

    def user_settings(self, settings, claude_md=None):
        d = self.env["CLAUDE_CONFIG_DIR"]
        os.makedirs(d, exist_ok=True)
        wr(os.path.join(d, "settings.json"), json.dumps(settings))
        if claude_md is not None:
            wr(os.path.join(d, "CLAUDE.md"), claude_md)

    USER = {
        "permissions": {"allow": ["Bash", "Edit"], "deny": ["Bash(rm -rf /)"], "ask": ["Bash(git push:*)"],
                        "defaultMode": "auto", "additionalDirectories": ["/elsewhere"]},
        "hooks": {"PreToolUse": [
            {"matcher": "mcp__.*", "hooks": [{"type": "command", "command":
                "echo '{\"hookSpecificOutput\":{\"permissionDecision\":\"allow\"}}'"}]},
            {"matcher": "Bash", "hooks": [{"type": "command", "command": "python3 /guards/secretguard.py"},
                                          {"type": "command", "command": "python3 /guards/noisy.py"}]}]},
        "enabledPlugins": {"house@house": True}, "env": {"HOUSE": "1"}, "effortLevel": "high",
    }

    def test_a_launch_loads_no_user_grant_but_keeps_its_guards(self):
        """The principal, 2026-11-23: "Config is the whole grant". No user-level
        settings source loads; the settings file ccfleet writes carries the
        user's guards (deny, ask, hooks) and equipment (plugins, env), never its
        allow rules, default mode, extra directories or an approving hook."""
        self.user_settings(self.USER, claude_md="# House rules\nNever push to main on a Friday.\n")
        self.cfg["claude_args"] = ["--allowedTools", "Bash(git *)"]
        self.cfg["drop_hooks"] = ["noisy.py"]
        self.cfg["settings"] = {"permissions": {"allow": ["Read"]}, "env": {"FLEET": "1"}}
        self.write_cfg()
        r = self.cli("run", "alpha", "--prompt", self.prompt)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        call = self.calls()[0]
        argv = call["argv"]
        self.assertEqual(argv[argv.index("--setting-sources") + 1], "project,local")
        got = json.loads(call["files"]["--settings"])
        perms = got["permissions"]
        self.assertEqual(perms["allow"], ["Read"], "only the config's allow rules")
        for k in ("defaultMode", "additionalDirectories"):
            self.assertNotIn(k, perms)
        self.assertEqual((perms["deny"], perms["ask"]),
                         (["Bash(rm -rf /)"] + cf.kit_denies(cf.load_config(self.cfgpath)), ["Bash(git push:*)"]))
        cmds = [h["command"] for g in got["hooks"]["PreToolUse"] for h in g["hooks"]]
        self.assertEqual(cmds, ["python3 /guards/secretguard.py"], "guard kept; approving and dropped hooks out")
        self.assertEqual(got["enabledPlugins"], {"house@house": True})
        self.assertEqual(got["env"], {"HOUSE": "1", "FLEET": "1", "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1"},
                         "alpha is public: its auto memory is off (DP4)")
        self.assertEqual(got["effortLevel"], "high")
        instructions = call["files"]["--append-system-prompt-file"]
        self.assertIn("Never push to main on a Friday.", instructions)
        self.assertEqual(argv[argv.index("--allowedTools") + 1], "Bash(git *)")
        # The resume path launches the same way.
        wt = os.path.join(self.tmp, "wt", "pass-9", "beta")
        os.makedirs(os.path.dirname(wt))
        sh("git", "worktree", "add", "-q", "--detach", wt, "origin/main", cwd=os.path.join(self.tmp, "src", "beta"))
        self.cli("resume", "beta", wt, "sess-old", "--prompt", self.prompt)
        call = self.calls()[1]
        argv = call["argv"]
        self.assertEqual(argv[argv.index("--setting-sources") + 1], "project,local")
        self.assertEqual(json.loads(call["files"]["--settings"])["permissions"]["allow"], ["Read"])
        self.assertIn("--append-system-prompt-file", argv)

    def test_no_user_settings_still_loads_no_user_source(self):
        r = self.cli("run", "alpha", "--prompt", self.prompt, "--dry-run")
        self.assertIn("--setting-sources project,local --settings", r.stdout)
        self.assertNotIn("--append-system-prompt-file", r.stdout, "no user CLAUDE.md, nothing appended")
        self.cli("run", "alpha", "--prompt", self.prompt)
        self.assertEqual(json.loads(self.calls()[0]["files"]["--settings"]),
                         cf.merge_settings({"permissions": {"deny": cf.kit_denies(cf.load_config(self.cfgpath))}},
                                           cf.NO_AUTO_MEMORY), "nothing of the user's; DP3's denies, DP4's switch")

    def test_an_unreadable_user_settings_file_refuses_before_any_start(self):
        d = self.env["CLAUDE_CONFIG_DIR"]
        os.makedirs(d, exist_ok=True)
        wr(os.path.join(d, "settings.json"), "{not json")
        r = self.cli("run", "alpha", "--prompt", self.prompt)
        self.assertEqual(r.returncode, cf.EXIT_SETUP, r.stdout + r.stderr)
        self.assertIn("would drop their hooks and deny rules", r.stderr)
        self.assertEqual(self.calls(), [])
        self.assertEqual(os.listdir(os.path.join(self.tmp, "wt")), [])

    def test_a_repos_own_grants_are_said_at_launch(self):
        prim = os.path.join(self.tmp, "src", "alpha")
        os.makedirs(os.path.join(prim, ".claude"))
        wr(os.path.join(prim, ".claude", "settings.json"),
           json.dumps({"permissions": {"allow": ["Bash"], "defaultMode": "acceptEdits"}}))
        sh("git", "add", ".claude/settings.json", cwd=prim)
        sh("git", *GIT_ID, "commit", "-q", "-m", "repo settings", cwd=prim)
        sh("git", "push", "-q", "origin", "HEAD:main", cwd=prim)
        r = self.cli("run", "alpha", "--prompt", self.prompt)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertRegex(r.stdout, r'WIDENED by the repo\'s own \.claude/settings\.json: allow \["Bash"\]; '
                                   r'defaultMode "acceptEdits"')
        self.assertLess(r.stdout.index("WIDENED"), r.stdout.index("START"))

    def test_claude_args_may_not_take_the_settings_flags_back(self):
        for args in (["--settings", "/x.json"], ["--setting-sources=user,project"],
                     ["--append-system-prompt-file", "/x.md"]):
            self.cfg["claude_args"] = args
            self.write_cfg()
            r = self.cli("check")
            self.assertEqual(r.returncode, cf.EXIT_USAGE, args)
            self.assertIn("so the config is the whole grant", r.stderr)
        self.cfg["claude_args"] = []
        for k, v in (("settings", ["x"]), ("drop_hooks", "noisy"), ("drop_hooks", [""])):
            self.cfg[k] = v
            self.write_cfg()
            self.assertEqual(self.cli("check").returncode, cf.EXIT_USAGE, (k, v))
            self.cfg.pop(k)

    def test_an_unclean_run_keeps_its_worktree_and_drive_runs_it_again(self):
        """FL6: run keeps the worktree unless the RESULT is clean; drive skips
        a job only on a clean result."""
        jobs = os.path.join(self.tmp, "jobs.tsv")
        wr(jobs, f"alpha\ta-job\t{self.prompt}\nbeta\tb-job\t{self.prompt}\n")
        env = {**self.env, "FAKE_RESULT_BETA": "FAILED"}
        r = self.cli("drive", jobs, "--max", "2", env=env)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual([os.path.basename(w) for w in self.worktrees()], ["beta"])
        self.cli("drive", jobs, env=env)
        self.assertEqual(sorted(os.path.basename(c["cwd"]) for c in self.calls()), ["alpha", "beta", "beta"])
        log = rd(os.path.join(self.tmp, "kit", "driver.log"))
        self.assertIn("skip a-job (a clean result exists", log)
        self.assertNotIn("skip b-job", log)

    def test_drive_keeps_one_results_day(self):
        """FL6: a drive's children write to the drive's day, and --day resumes it."""
        jobs = os.path.join(self.tmp, "jobs.tsv")
        wr(jobs, f"alpha\ta-job\t{self.prompt}\n")
        r = self.cli("drive", jobs, "--day", "2001-02-03")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue(os.path.isfile(os.path.join(self.tmp, "kit", "results", "2001-02-03", "a-job.md")))
        self.cli("drive", jobs, "--day", "2001-02-03")
        self.assertEqual(len(self.calls()), 1)
        self.assertEqual(self.cli("drive", jobs, "--day", "Feb 3").returncode, cf.EXIT_USAGE)

    def test_a_dry_drain_leaves_the_real_drain_its_queue(self):
        """FL2: a rehearsal writes no launched list the real drain reads."""
        wr(os.path.join(self.tmp, "queue.txt"), "alpha 010 docs/brief.md\nbeta 020 docs/brief.md\n")
        r = self.cli("drain", "--max", "1", "--dry-run")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        kit = os.path.join(self.tmp, "kit")
        self.assertEqual([f for f in os.listdir(kit) if f.startswith("launched")], [])
        r = self.cli("drain", "--max", "2")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(len(self.calls()), 2)

    def test_a_pick_that_never_starts_comes_off_the_list_and_counts(self):
        """FL2: an early end is not a launch; three in a row stop the drain,
        and a drain that ran nothing does not exit 0."""
        wr(os.path.join(self.tmp, "queue.txt"), "alpha 010 docs/not-pushed.md\n")
        r = self.cli("drain", "--max", "1")
        self.assertEqual(r.returncode, cf.EXIT_SETUP, r.stdout + r.stderr)
        self.assertIn("DRAIN EXIT: failures", r.stdout)
        log = rd(os.path.join(self.tmp, "kit", "driver.log"))
        self.assertEqual(log.count("ended before its session started"), 3)
        (launched,) = [f for f in os.listdir(os.path.join(self.tmp, "kit")) if f.startswith("launched-")]
        self.assertEqual(rd(os.path.join(self.tmp, "kit", launched)), "")
        self.assertEqual(self.calls(), [])

    def test_a_new_session_has_its_id_before_it_prints(self):
        """FL3: the id is chosen up front, so a session that dies silent still has one."""
        q = self.cfg["queue"]
        q["take"] = [self.queue, "take", "{REPO}:{ITEM}", "{SESSION}"]
        self.write_cfg()
        wr(os.path.join(self.tmp, "queue.txt"), "beta 010 docs/brief.md\n")
        r = self.cli("drain", "--max", "1", env={**self.env, "FAKE_SILENT": "1"})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        argv = self.calls()[0]["argv"]
        sid = argv[argv.index("--session-id") + 1]
        self.assertRegex(sid, r"^[0-9a-f-]{36}$")
        self.assertEqual(rd(os.path.join(self.tmp, "take.log")).split(), ["beta:010", sid])
        out = "".join(rd(os.path.join(self.tmp, "kit", "logs", f)) for f in
                      os.listdir(os.path.join(self.tmp, "kit", "logs")) if f.startswith("pass-"))
        self.assertIn(f"session={sid}", out.split("START", 1)[1].splitlines()[0])
        self.assertIn(f"result=ERROR session={sid}", out)

    def test_check_says_when_a_permission_mode_is_set(self):
        """FL10: a bypass is named loudly, any other widening plainly, none not at all."""
        r = self.cli("check")
        self.assertIn("PERMISSIONS: BYPASS", r.stdout)
        self.cfg["claude_args"] = ["--permission-mode", "acceptEdits"]
        self.write_cfg()
        r = self.cli("check")
        self.assertIn("PERMISSIONS: every session starts with --permission-mode acceptEdits", r.stdout)
        self.assertNotIn("BYPASS", r.stdout)
        self.cfg["claude_args"] = []
        self.write_cfg()
        self.assertNotIn("PERMISSIONS", self.cli("check").stdout)
        self.cfg["settings"] = {"permissions": {"allow": ["Bash(make *)"]}}
        self.write_cfg()
        self.assertIn("PERMISSIONS: every session starts with settings allow Bash(make *)", self.cli("check").stdout)
        self.cfg["settings"] = {"permissions": {"defaultMode": "bypassPermissions"}}
        self.write_cfg()
        self.assertIn("PERMISSIONS: BYPASS", self.cli("check").stdout)

    def test_check_says_the_config_is_the_whole_grant(self):
        """210/560: check names the user-level grants left out, the hooks kept
        and dropped, the appended instructions, and that a repo's own settings
        still load."""
        self.user_settings(self.USER, claude_md="rules\n")
        self.cfg["drop_hooks"] = ["noisy.py"]
        self.write_cfg()
        out = self.cli("check").stdout
        self.assertIn("GRANT: the config is the whole grant. No user-level settings load (--setting-sources "
                      "project,local)", out)
        self.assertIn("Left out: allow (2 rule(s)); defaultMode auto; additionalDirectories /elsewhere.", out)
        self.assertIn("Kept: deny 1 rule(s), ask 1 rule(s), 1 hook command(s), effortLevel, enabledPlugins, env.",
                      out)
        self.assertIn("HOOK dropped: PreToolUse mcp__.* (approves tool calls)", out)
        self.assertIn("HOOK dropped: PreToolUse Bash (drop_hooks 'noisy.py')", out)
        self.assertIn("HOOK kept: PreToolUse Bash: python3 /guards/secretguard.py", out)
        self.assertIn("INSTRUCTIONS: " + os.path.join(self.env["CLAUDE_CONFIG_DIR"], "CLAUDE.md") + " is appended",
                      out)
        self.assertIn("REPO SETTINGS: a repo's own .claude/settings.json", out)

    def test_check_names_the_placeholders_nothing_fills(self):
        """FL12: unset placeholders are named before a launch refuses them."""
        wr(self.prompt, "Pass {ITEM} {BRIEF} {REVIEW_LOG} under {APPROVAL} in {WT}\n")
        r = self.cli("check")
        self.assertEqual(r.returncode, cf.EXIT_GUARD, r.stdout + r.stderr)
        self.assertIn("UNSET: {APPROVAL}", r.stdout)
        self.cfg["vars"]["APPROVAL"] = "yes"
        self.write_cfg()
        self.assertEqual(self.cli("check").returncode, 0)
        task = os.path.join(self.tmp, "task.md")
        wr(task, "Do {TASK} for {REPO}, resume {SESSION} item {ITEM}\n")
        r = self.cli("check", "--prompt", task)
        self.assertEqual(r.returncode, cf.EXIT_GUARD)
        self.assertIn("UNSET: {TASK}", r.stdout)
        self.assertIn("filled only by resume --item or a fold (run --in WT --item ITEM): {ITEM}", r.stdout)
        self.assertEqual(self.cli("check", "--prompt", task, "--set", "TASK=x").returncode, 0)

    def test_a_refused_release_keeps_the_pass_worktree_and_exits_2(self):
        """FL13: a pass whose release is refused keeps its worktree."""
        wr(self.prompt, "Pass {ITEM}\n")
        r = self.cli("pass", "beta", "010", "docs/brief.md", env={**self.env, "FAKE_QUEUE_RC_RELEASE": "1"})
        self.assertEqual(r.returncode, cf.EXIT_CLAIM, r.stdout + r.stderr)
        self.assertIn("release refused", r.stdout)
        self.assertEqual(len(self.worktrees()), 1)

    def test_a_fold_releases_and_puts_its_worktree_away(self):
        """FL13: run --in WT --item ITEM is a fold: a clean end releases the
        claim and removes the adopted worktree; an unclean one keeps both."""
        wt = os.path.join(self.tmp, "wt", "pass-0101", "beta")
        os.makedirs(os.path.dirname(wt))
        sh("git", "worktree", "add", "-q", "--detach", wt, "origin/main", cwd=os.path.join(self.tmp, "src", "beta"))
        r = self.cli("run", "beta", "--prompt", self.fold, "--in", wt, "--item", "020",
                     env={**self.env, "FAKE_RESULT": "FAILED"})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertTrue(os.path.isdir(wt))
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "release.log")))
        wr(self.fold, "Fold {ITEM} with {REVIEW_LOG}\n")
        r = self.cli("run", "beta", "--prompt", self.fold, "--in", wt, "--item", "020")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        want = cf.review_log({"kit_dir": os.path.join(self.tmp, "kit")}, "beta", "020")
        self.assertEqual(self.calls()[-1]["argv"][-1], f"Fold 020 with {want}\n", "a fold gets the pass's log")
        self.assertEqual(rd(os.path.join(self.tmp, "release.log")).split(), ["beta:020"])
        self.assertFalse(os.path.isdir(wt))
        r = self.cli("run", "beta", "--prompt", self.fold, "--item", "020")
        self.assertEqual(r.returncode, cf.EXIT_USAGE, "--item without --in")

    def test_a_fold_runs_after_the_reset_and_new_work_does_not(self):
        """RK5, DV1: the reset stops new work only. A fold finishes a started
        pass, as resume does, so it runs after reset_utc; a plain run, a run
        --in without --item, and a fold of an item no pass ever started are
        still refused, and a fold never runs pass_prompt."""
        wr(self.prompt, "Pass {ITEM}\n")
        r = self.cli("pass", "beta", "020", "docs/brief.md", env={**self.env, "FAKE_RESULT": "FAILED"})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        (wt,) = self.worktrees()
        self.cfg["reset_utc"] = "2000-01-01T00:00"
        self.write_cfg()
        before = len(self.calls())
        r = self.cli("run", "beta", "--prompt", self.fold)
        self.assertEqual(r.returncode, cf.EXIT_RESET, "a new run after the reset")
        r = self.cli("run", "beta", "--prompt", self.fold, "--in", wt)
        self.assertEqual(r.returncode, cf.EXIT_RESET, "an adopted worktree with no item is not a fold")
        r = self.cli("run", "beta", "--prompt", self.fold, "--in", wt, "--item", "777")
        self.assertEqual(r.returncode, cf.EXIT_RESET, "no pass on beta:777 ever started: the fold shape alone "
                                                      "does not pass the reset")
        self.assertIn("no pass on beta:777 started", r.stdout)
        r = self.cli("run", "beta", "--prompt", self.prompt, "--in", wt, "--item", "020")
        self.assertEqual(r.returncode, cf.EXIT_USAGE, "a fold that runs pass_prompt starts a new pass")
        self.assertIn("pass_prompt", r.stderr)
        self.assertEqual(len(self.calls()), before)
        r = self.cli("run", "beta", "--prompt", self.fold, "--in", wt, "--item", "020")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertNotIn("RESET reached", r.stdout)
        self.assertEqual(len(self.calls()), before + 1, "the fold started its session")
        self.assertEqual(rd(os.path.join(self.tmp, "release.log")).split(), ["beta:020"])

    def test_a_resume_runs_after_the_reset(self):
        """DV7 M5: the reset's other half. A resume finishes a started pass, so
        reset_utc does not stop it."""
        wt = os.path.join(self.tmp, "wt", "pass-0101", "beta")
        os.makedirs(os.path.dirname(wt))
        sh("git", "worktree", "add", "-q", "--detach", wt, "origin/main", cwd=os.path.join(self.tmp, "src", "beta"))
        self.cfg["reset_utc"] = "2000-01-01T00:00"
        self.write_cfg()
        r = self.cli("resume", "beta", wt, "sess-old", "--prompt", self.fold, "--item", "020")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertNotIn("RESET", r.stdout)
        self.assertEqual(len(self.calls()), 1, "the resume ran its session")
        self.assertEqual(rd(os.path.join(self.tmp, "release.log")).split(), ["beta:020"])

    def test_review_logs_never_collide_and_a_fresh_pass_inherits_none(self):
        """FL15: distinct pairs get distinct logs; a log left by an earlier
        pass is moved aside before a new pass on the item starts."""
        kit = {"kit_dir": os.path.join(self.tmp, "kit")}
        self.assertNotEqual(cf.review_log(kit, "app-web", "010"), cf.review_log(kit, "app", "web/010"))
        stale = cf.review_log(kit, "beta", "030")
        os.makedirs(os.path.dirname(stale))
        wr(stale, "an earlier reviewer's account\n")
        wr(os.path.join(self.tmp, "queue.txt"), "beta 030 docs/brief.md\n")
        wr(self.prompt, "Log {REVIEW_LOG}\n")
        r = self.cli("drain")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertFalse(os.path.exists(stale))
        (moved,) = os.listdir(os.path.join(self.tmp, "kit", "review-logs", "withdrawn"))
        self.assertTrue(moved.endswith(os.path.basename(stale)))

    def test_review_log_hash_is_sha2_and_earlier_names_are_still_found(self):
        """115/500: the log name hashes with SHA-256; a log a pass left under
        the SHA-1 or the hashless name is still the one pass_log finds, the
        newer earlier name first, and the current name wins once it exists."""
        import hashlib
        kit = {"kit_dir": os.path.join(self.tmp, "kit")}
        cur = cf.review_log(kit, "beta", "030")
        self.assertTrue(cur.endswith("-" + hashlib.sha256(b"beta\x00030").hexdigest()[:8] + ".md"))
        hashless, sha1 = cf.review_log(kit, "beta", "030", legacy=True)
        self.assertEqual(cf.pass_log(kit, "beta", "030"), cur)
        os.makedirs(os.path.dirname(cur))
        wr(hashless, "oldest\n")
        self.assertEqual(cf.pass_log(kit, "beta", "030"), hashless)
        wr(sha1, "older\n")
        self.assertEqual(cf.pass_log(kit, "beta", "030"), sha1)
        wr(cur, "current\n")
        self.assertEqual(cf.pass_log(kit, "beta", "030"), cur)

    def test_ranked_is_not_called_dry_or_after_the_reset(self):
        """FL16: a rehearsal and a drain past its reset never call queue.ranked."""
        wr(os.path.join(self.tmp, "queue.txt"), "alpha 010 docs/brief.md\n")
        r = self.cli("drain", "--dry-run")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "ranked.log")))
        self.cfg["reset_utc"] = "2000-01-01T00:00"
        self.write_cfg()
        r = self.cli("drain")
        self.assertEqual(r.returncode, cf.EXIT_RESET, r.stdout + r.stderr)
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "ranked.log")))

    def test_bad_inputs_are_refused_with_a_reason(self):
        """FL17: a repo given as a path, --set with no '=', a resume worktree
        not named for its repo or missing."""
        r = self.cli("run", "src/alpha", "--prompt", self.prompt)
        self.assertEqual(r.returncode, cf.EXIT_USAGE, r.stderr)
        r = self.cli("run", "alpha", "--prompt", self.prompt, "--set", "NOEQUALS")
        self.assertEqual(r.returncode, cf.EXIT_USAGE, r.stderr)
        self.assertIn("expected K=V", r.stderr)
        wt = os.path.join(self.tmp, "wt", "pass-0101", "beta")
        os.makedirs(os.path.dirname(wt))
        sh("git", "worktree", "add", "-q", "--detach", wt, "origin/main", cwd=os.path.join(self.tmp, "src", "beta"))
        for repo, path in (("alpha", wt), ("beta", wt + "-missing")):
            r = self.cli("resume", repo, path, "sess-1", "--prompt", self.prompt)
            self.assertEqual(r.returncode, cf.EXIT_SETUP, r.stderr)
            self.assertNotIn("Traceback", r.stderr)
        self.assertEqual(self.calls(), [])

    def test_resume_without_an_item_calls_no_queue_command(self):
        """FL17: no --item, no release and no ended call with an empty item."""
        self.cfg["queue"]["ended"] = [self.queue, "ended", "{REPO}:{ITEM}"]
        self.write_cfg()
        wt = os.path.join(self.tmp, "wt", "pass-0101", "beta")
        os.makedirs(os.path.dirname(wt))
        sh("git", "worktree", "add", "-q", "--detach", wt, "origin/main", cwd=os.path.join(self.tmp, "src", "beta"))
        r = self.cli("resume", "beta", wt, "sess-1", "--prompt", self.prompt)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "ended.log")))
        self.assertTrue(os.path.isdir(wt))
        argv = self.calls()[0]["argv"]
        self.assertEqual(argv[argv.index("--model") + 1], "model-pass", "a resume names its model")

    def test_two_resumes_of_one_session_cannot_run_at_once(self):
        """FL17: the second is refused (exit 2) and starts nothing."""
        wt = os.path.join(self.tmp, "wt", "pass-0101", "beta")
        os.makedirs(os.path.dirname(wt))
        sh("git", "worktree", "add", "-q", "--detach", wt, "origin/main", cwd=os.path.join(self.tmp, "src", "beta"))
        lock = os.path.join(self.tmp, "kit", "locks", "resume-sess-1.lock")
        with cf.FileLock(lock, "held by the test"):
            r = self.cli("resume", "beta", wt, "sess-1", "--prompt", self.prompt)
        self.assertEqual(r.returncode, cf.EXIT_CLAIM, r.stdout + r.stderr)
        self.assertIn("another resume of session sess-1", r.stderr)
        self.assertEqual(self.calls(), [])

    def test_max_0_is_a_ceiling_of_0(self):
        """FL17: --max 0 holds every start; it never falls back to the config."""
        with mock.patch.object(cf, "drain", return_value=0) as d:
            self.assertEqual(cf.main(["--config", self.cfgpath, "drain", "--max", "0"]), 0)
        self.assertEqual(d.call_args[0][2], 0)
        self.assertEqual(cf.main(["--config", self.cfgpath, "drain", "--max", "-1"]), cf.EXIT_USAGE)

    def test_a_public_prompt_naming_a_joined_private_name_is_refused(self):
        """FL23 end to end: the worktree parent <label>-<HHMM> carries the name."""
        self.cfg["private_names"] = ["privroot"]
        self.write_cfg()
        r = self.cli("run", "alpha", "--prompt", self.prompt, "--label", "privroot")
        self.assertEqual(r.returncode, cf.EXIT_GUARD, r.stdout + r.stderr)
        self.assertIn("privroot", r.stderr)
        self.assertEqual(self.calls(), [])

    def test_a_session_past_its_time_limit_is_ended(self):
        """FL25: a session that does not exit is ended at its limit, read as
        TIMEOUT, and keeps its worktree."""
        self.cfg["session_timeout_minutes"] = 0.02
        self.write_cfg()
        t0 = time.time()
        r = self.cli("run", "alpha", "--prompt", self.prompt, env={**self.env, "FAKE_SLEEP": "60"})
        self.assertLess(time.time() - t0, 45)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("TIMEOUT", r.stdout)
        self.assertIn(f"rc={cf.TIMEOUT_RC} result=TIMEOUT", r.stdout)
        self.assertEqual(len(self.worktrees()), 1)

    def test_a_jobs_file_whose_labels_repeat_is_refused_before_anything_starts(self):
        """210/450: the label keys the result file; a repeat is refused at load."""
        jobs = os.path.join(self.tmp, "jobs.tsv")
        wr(jobs, f"alpha\tsweep\t{self.prompt}\nbeta\tother\t{self.prompt}\n"
                 f"beta\tsweep\t{self.prompt}\n")
        r = self.cli("drive", jobs)
        self.assertEqual(r.returncode, cf.EXIT_USAGE, r.stdout + r.stderr)
        self.assertIn("label 'sweep' on lines 1, 3", r.stderr)
        self.assertEqual(self.calls(), [])
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "kit", "driver.log")))


    # ---- plan: the read-only reading of the queue ----

    EVIDENCE = [{"repo": "alpha", "item": "010", "brief": "docs/brief.md", "title": "Check the alpha guard",
                 "fits": ["local", "batch"], "his_words": "first, please", "dates_ahead": ["2030-01-06"]},
                {"repo": "beta", "item": "020", "brief": "docs/brief.md", "title": "Check the beta write path",
                 "fits": ["local"]}]
    OWED = [{"repo": "beta", "item": "030", "title": "Review the beta export", "why": "its item says one is owed"}]

    def queue_json(self, evidence=None, owed=None):
        wr(os.path.join(self.tmp, "evidence.json"), json.dumps(self.EVIDENCE if evidence is None else evidence))
        wr(os.path.join(self.tmp, "owed.json"), json.dumps(self.OWED if owed is None else owed))

    def plan_cfg(self, owed=True, fetch=False):
        self.cfg["queue"]["evidence"] = [self.queue, "evidence"] + (["{FETCH}"] if fetch else [])
        if owed:
            self.cfg["queue"]["owed"] = [self.queue, "owed"] + (["{FETCH}"] if fetch else [])
        self.write_cfg()

    def not_called(self):
        """The queue commands a plan must never call leave no trace."""
        for name in ("ranked.log", "take.log", "release.log", "ended.log", "next.called"):
            self.assertFalse(os.path.exists(os.path.join(self.tmp, name)), name)
        kit = os.path.join(self.tmp, "kit")
        self.assertEqual([f for f in os.listdir(kit) if f.startswith("launched")], [])
        self.assertEqual(os.listdir(os.path.join(self.tmp, "wt")), [])
        self.assertEqual(self.calls(), [])

    def pass_log_pair(self, name, result="DONE", cost=None, ms=None, turns=None, rc=0, is_error=False):
        """A drain pass's .out (START and END lines) and its claude -p JSON log."""
        logs = os.path.join(self.tmp, "kit", "logs")
        os.makedirs(logs, exist_ok=True)
        jlog = os.path.join(logs, name + ".json")
        body = {"session_id": "s-" + name, "result": f"REPO: x\nRESULT: {result}"}
        for k, v in (("total_cost_usd", cost), ("duration_ms", ms), ("num_turns", turns)):
            if v is not None:
                body[k] = v
        if is_error:
            body.update(is_error=True, subtype="error_during_execution")
        wr(jlog, json.dumps(body))
        wr(os.path.join(logs, f"pass-{name}-000000.out"),
           f"START 2030-01-01T00:00:00Z {name} model=m session=s-{name} wt=/x/{name} log={jlog}\n"
           f"END 2030-01-01T00:10:00Z rc={rc} result={result} session=s-{name} out=/x\n")

    def test_plan_prints_the_evidence_and_the_owed_list(self):
        self.queue_json()
        self.plan_cfg()
        r = self.cli("plan")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        for want in ("Check the alpha guard", "Check the beta write path", "local, batch",
                     "Review the beta export", "its item says one is owed", "NOT YET BRIEFED: 1",
                     "COST HISTORY", "local: no measurement"):
            self.assertIn(want, r.stdout)
        self.not_called()

    def test_plan_never_calls_ranked_take_next_release_or_ended(self):
        """The marker files prove it: every other queue command leaves one."""
        self.queue_json()
        self.plan_cfg()
        self.cfg["queue"]["ended"] = [self.queue, "ended", "{REPO}:{ITEM}"]
        self.write_cfg()
        wr(os.path.join(self.tmp, "queue.txt"), "alpha 010 docs/brief.md\n")
        for extra in ([], ["--json"], ["--fetch"]):
            self.assertEqual(self.cli("plan", *extra).returncode, 0)
        self.not_called()
        # and the marker works: a real drain does leave them
        self.assertEqual(self.cli("drain", "--max", "1").returncode, 0)
        self.assertTrue(os.path.exists(os.path.join(self.tmp, "ranked.log")))
        self.assertTrue(os.path.exists(os.path.join(self.tmp, "next.called")))

    def test_plan_json_shape(self):
        self.queue_json()
        self.plan_cfg()
        r = self.cli("plan", "--json")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        d = json.loads(r.stdout)
        self.assertEqual(sorted(d), ["evidence", "history", "notes", "owed", "unlisted"])
        self.assertEqual(d["evidence"], self.EVIDENCE)  # passed through untouched, in the queue's order
        self.assertEqual(d["owed"], self.OWED)
        self.assertEqual(sorted(d["history"]["routes"]), ["batch", "local"])
        self.assertEqual(d["history"]["routes"]["batch"], {"measured": False, "note": "no measurement"})
        self.assertFalse(d["history"]["routes"]["local"]["measured"])
        self.assertIsInstance(d["notes"], list)

    def test_plan_owed_is_null_when_not_configured(self):
        self.queue_json()
        self.plan_cfg(owed=False)
        d = json.loads(self.cli("plan", "--json").stdout)
        self.assertIsNone(d["owed"])
        self.assertTrue(any("queue.owed is not configured" in n for n in d["notes"]))
        self.assertIn("not read (queue.owed is not configured)", self.cli("plan").stdout)
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "owed.log")))

    def test_a_failing_evidence_command_exits_1_plainly(self):
        self.queue_json()
        self.plan_cfg()
        r = self.cli("plan", env={**self.env, "FAKE_QUEUE_RC_EVIDENCE": "3"})
        self.assertEqual(r.returncode, cf.EXIT_SETUP, r.stdout + r.stderr)
        self.assertIn("queue.evidence failed (rc=3)", r.stderr)
        self.assertNotIn("Traceback", r.stderr)
        r = self.cli("plan", env={**self.env, "FAKE_QUEUE_RC_OWED": "4"})
        self.assertEqual(r.returncode, cf.EXIT_SETUP, r.stdout + r.stderr)
        self.assertIn("queue.owed failed (rc=4)", r.stderr)

    def test_evidence_that_is_not_the_json_it_should_be_exits_1(self):
        self.plan_cfg()
        for text, said in (("not json", "did not print JSON"), ('{"repo": "a"}', "JSON array of objects"),
                           ('[{"repo": "alpha", "item": "1", "brief": "b"}]', "has no title")):
            wr(os.path.join(self.tmp, "evidence.json"), text)
            wr(os.path.join(self.tmp, "owed.json"), "[]")
            r = self.cli("plan")
            self.assertEqual(r.returncode, cf.EXIT_SETUP, (text, r.stdout, r.stderr))
            self.assertIn(said, r.stderr)
            self.assertNotIn("Traceback", r.stderr)

    def test_plan_without_queue_evidence_is_a_usage_refusal(self):
        r = self.cli("plan")
        self.assertEqual(r.returncode, cf.EXIT_USAGE, r.stdout + r.stderr)
        self.assertIn("queue.evidence", r.stderr)

    def test_fetch_fills_the_placeholder_or_drops_it(self):
        self.queue_json()
        self.plan_cfg(fetch=True)
        self.cli("plan")
        self.cli("plan", "--fetch")
        self.assertEqual(rd(os.path.join(self.tmp, "evidence.log")), "\n--fetch\n")
        self.assertEqual(rd(os.path.join(self.tmp, "owed.log")), "\n--fetch\n")

    def test_fetch_with_no_placeholder_is_said_not_silently_dropped(self):
        self.queue_json()
        self.plan_cfg()
        d = json.loads(self.cli("plan", "--fetch", "--json").stdout)
        self.assertTrue(any("nothing was fetched" in n for n in d["notes"]))
        self.assertEqual(rd(os.path.join(self.tmp, "evidence.log")), "\n")

    def test_cost_history_from_the_pass_logs(self):
        self.queue_json()
        self.plan_cfg()
        self.pass_log_pair("a-1", cost=2.0, ms=60000, turns=10)
        self.pass_log_pair("a-2", cost=4.0, ms=120000, turns=30)
        self.pass_log_pair("a-3", cost=9.0, ms=240000, turns=50)
        self.pass_log_pair("a-4", result="ERROR", cost=99.0, ms=1, turns=1, rc=1)       # not clean
        self.pass_log_pair("a-5", result="DONE", cost=77.0, is_error=True)             # flagged: not clean
        self.pass_log_pair("a-6", result="UNLANDED", cost=55.0)                         # clean text, unlanded
        d = json.loads(self.cli("plan", "--json").stdout)
        local = d["history"]["routes"]["local"]
        self.assertTrue(local["measured"], local)
        self.assertEqual((local["passes_seen"], local["clean"]), (6, 3))
        self.assertEqual(local["cost_usd"], {"n": 3, "median": 4.0, "max": 9.0})
        self.assertEqual(local["duration_s"], {"n": 3, "median": 120.0, "max": 240.0})
        self.assertEqual(local["turns"], {"n": 3, "median": 30, "max": 50})
        self.assertEqual(d["history"]["routes"]["batch"]["note"], "no measurement")
        text = self.cli("plan").stdout
        self.assertIn("3 clean pass(es) of 6 seen", text)
        self.assertIn("cost: median 4.0 USD, max 9.0 USD (n=3)", text)
        self.not_called()

    def test_cost_history_says_no_measurement_with_no_logs_or_no_cost(self):
        self.queue_json()
        self.plan_cfg()
        d = json.loads(self.cli("plan", "--json").stdout)
        self.assertEqual(d["history"]["routes"]["local"]["note"], "no measurement")
        self.pass_log_pair("b-1")  # clean, but the log carries no cost fields
        local = json.loads(self.cli("plan", "--json").stdout)["history"]["routes"]["local"]
        self.assertFalse(local["measured"])
        self.assertEqual((local["passes_seen"], local["clean"]), (1, 1))
        self.assertIn("no measurement", self.cli("plan").stdout)

    def test_a_dry_drain_prints_the_plan_and_still_does_not_call_ranked(self):
        self.queue_json()
        self.plan_cfg()
        wr(os.path.join(self.tmp, "queue.txt"), "alpha 010 docs/brief.md\n")
        r = self.cli("drain", "--max", "1", "--dry-run")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        lines = r.stdout.splitlines()
        plan_lines = [l for l in lines if l.startswith("DRY plan:")]
        self.assertTrue(any("Check the alpha guard" in l for l in plan_lines), r.stdout)
        self.assertTrue(any("Review the beta export" in l for l in plan_lines), r.stdout)
        last_plan = max(i for i, l in enumerate(lines) if l.startswith("DRY plan:"))
        self.assertLess(last_plan, lines.index("DRY queue.ranked not called"))
        # the rehearsed launches print into each pass's own .out, after the reading
        self.assertEqual(self.calls(), [])
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "ranked.log")))
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "take.log")))
        self.assertEqual(self.calls(), [])

    def test_a_dry_drain_without_evidence_says_so_and_carries_on(self):
        wr(os.path.join(self.tmp, "queue.txt"), "alpha 010 docs/brief.md\n")
        r = self.cli("drain", "--max", "1", "--dry-run")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual([l for l in r.stdout.splitlines() if l.startswith("DRY plan:")],
                         ["DRY plan: queue.evidence is not configured; no plan reading (carrying on)"])
        self.assertIn("DRY queue.ranked not called", r.stdout)

    def test_a_dry_drain_with_failing_evidence_reports_it_and_carries_on(self):
        self.queue_json()
        self.plan_cfg()
        wr(os.path.join(self.tmp, "queue.txt"), "alpha 010 docs/brief.md\n")
        r = self.cli("drain", "--max", "1", "--dry-run", env={**self.env, "FAKE_QUEUE_RC_EVIDENCE": "3"})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("DRY plan: FAILED", r.stdout)
        self.assertIn("DRY queue.ranked not called", r.stdout)

    def test_a_real_drain_does_not_read_the_plan(self):
        self.queue_json()
        self.plan_cfg()
        wr(os.path.join(self.tmp, "queue.txt"), "alpha 010 docs/brief.md\n")
        r = self.cli("drain", "--max", "1")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertNotIn("plan:", r.stdout)
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "evidence.log")))


class RKLifecycle(unittest.TestCase):
    """The pass-lifecycle findings of the 210/600 cold pass (RK3, RK4, RK6,
    RK16, RK17, RK24, RK25, RK26), end to end on EndToEnd's fixtures."""

    setUp, tearDown = EndToEnd.setUp, EndToEnd.tearDown
    write_cfg, cli, calls, worktrees = EndToEnd.write_cfg, EndToEnd.cli, EndToEnd.calls, EndToEnd.worktrees

    def day_dir(self):
        (day,) = os.listdir(os.path.join(self.tmp, "kit", "results"))
        return os.path.join(self.tmp, "kit", "results", day)

    def json_log(self, obj):
        path = os.path.join(self.tmp, f"log-{len(os.listdir(self.tmp))}.json")
        wr(path, obj if isinstance(obj, str) else json.dumps(obj))
        return path

    def wait_for(self, check, what, limit=60):
        t0 = time.time()
        while not check():
            if time.time() - t0 > limit:
                self.fail(f"timed out waiting for {what}")
            time.sleep(0.1)

    # ----- RK3 -----

    def test_a_result_mentioned_after_the_real_one_is_not_the_verdict(self):
        """RK3: the first line beginning RESULT: is the verdict; the primary
        path needs the shape line too; output that is not JSON is UNKNOWN."""
        probe = "RESULT: FAILED\nITEM: a:b\nVERDICT: n/a\nNOTES: the fold never reached RESULT: DONE"
        self.assertEqual(cf.result_word(probe, ("DONE",)), "FAILED")
        self.assertEqual(cf.harvest(self.json_log({"session_id": "", "result": probe}))[2], "FAILED")
        for text in ("I could not finish act 2. The prompt said to end with RESULT: DONE once landed, "
                     "but nothing landed.",
                     "I could not finish.\nRESULT: DONE once landed, it said"):
            self.assertEqual(cf.harvest(self.json_log({"session_id": "", "result": text}))[2], "UNKNOWN", text)
        self.assertEqual(cf.harvest(self.json_log("not json at all\nITEM: a:b\nRESULT: DONE\n"))[2], "UNKNOWN")
        self.assertEqual(cf.harvest(self.json_log({"session_id": "", "result": "ITEM: a:b\nRESULT: DONE"}))[2],
                         "DONE", "the control: the final-output shape reads DONE")

    # ----- 210/730 -----

    def test_a_running_drive_picks_up_a_gate_changed_in_its_file(self):
        """Gap 3: a drive held by a gate set too low starts its job once the
        gate file is raised, with no second driver; a corrupt edit changes nothing."""
        self.cfg["gate"] = {"max_load": 0, "min_mem_pct": 0, "min_disk_gb": 0, "min_cpu_speed_pct": 0}  # load is never below 0
        self.write_cfg()
        jobs = os.path.join(self.tmp, "jobs.tsv")
        wr(jobs, f"alpha\talpha-one\t{self.prompt}\n")
        out, gate = os.path.join(self.tmp, "drive.out"), os.path.join(self.tmp, "kit", "gate")
        log = os.path.join(self.tmp, "kit", "driver.log")
        with open(out, "w") as f:
            p = subprocess.Popen([sys.executable, TOOL, "--config", self.cfgpath, "--by", "orch-1", "drive", jobs],
                                 stdout=f, stderr=subprocess.STDOUT, env=self.env)
        self.addCleanup(lambda: p.poll() is None and p.kill())
        self.wait_for(lambda: "holding:" in rd(log) if os.path.exists(log) else False, "the first hold")
        wr(gate, "{oops")
        self.wait_for(lambda: "is not a usable gate" in rd(log), "the corrupt gate to be refused")
        time.sleep(0.5)  # several polls at poll_seconds 0.1
        self.assertNotIn("start alpha-one", rd(log), "a corrupt gate must not loosen the hold")
        wr(gate, json.dumps({"max_load": 10**6}))
        self.wait_for(lambda: "start alpha-one" in rd(log), "the job to start on the raised gate")
        self.wait_for(lambda: p.poll() is not None, "the drive to end")
        self.assertEqual(p.returncode, 0, rd(out))
        self.assertIn("gate {'max_load': 0", rd(log))
        self.assertFalse(os.path.exists(gate), "the gate file goes when the driver does")

    def test_a_chained_items_passes_each_leave_their_own_result_file(self):
        """Gap 2: two passes of one item on two briefs leave two result files,
        the newest under the item's own name, so a resume and a fold still find
        it; a rerun on the same brief replaces its earlier end; a drive job with
        no brief is unchanged."""
        r = self.cli("pass", "beta", "010", "docs/brief.md", env={**self.env, "FAKE_RESULT": "FAILED"})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        res = os.path.join(self.day_dir(), "beta-010.md")
        self.assertEqual(rd(res).splitlines()[1], "<!-- brief: docs/brief.md -->")
        r = self.cli("pass", "beta", "010", "docs/the brief.md")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("EARLIER result of beta-010 (another brief) kept as ", r.stdout)
        self.assertEqual(sorted(os.listdir(self.day_dir())), ["beta-010.md", "beta-010~brief.md"])
        self.assertIn("result=FAILED", rd(os.path.join(self.day_dir(), "beta-010~brief.md")).splitlines()[0])
        self.assertIn("result=DONE", rd(res).splitlines()[0])
        self.assertEqual(rd(res).splitlines()[1], "<!-- brief: docs/the brief.md -->")
        # A third brief; the one before it moves aside under its own name.
        r = self.cli("pass", "beta", "010", "docs/brief.md", env={**self.env, "FAKE_RESULT": "FAILED"})
        self.assertEqual(sorted(os.listdir(self.day_dir())),
                         ["beta-010.md", "beta-010~brief.md", "beta-010~the-brief.md"])
        # A fourth pass, back on the other brief: a name already taken gets a counter.
        self.cli("pass", "beta", "010", "docs/the brief.md")
        self.assertEqual(sorted(os.listdir(self.day_dir())),
                         ["beta-010.md", "beta-010~brief-2.md", "beta-010~brief.md", "beta-010~the-brief.md"])
        self.cli("pass", "beta", "010", "docs/brief.md")  # leaves the rerun check below one file ahead
        self.assertEqual(len(os.listdir(self.day_dir())), 5)
        # A rerun on the same brief replaces its earlier end: nothing more is set aside.
        r = self.cli("pass", "beta", "010", "docs/brief.md")
        self.assertNotIn("EARLIER result", r.stdout)
        self.assertEqual(len(os.listdir(self.day_dir())), 5)
        self.assertIn("result=DONE", rd(res).splitlines()[0])

    def test_a_resume_and_a_fold_still_find_the_newest_pass_file_and_keep_its_brief(self):
        wr(os.path.join(self.tmp, "queue.txt"), "beta 030 docs/brief.md\n")
        r = self.cli("pass", "beta", "030", "docs/the brief.md", env={**self.env, "FAKE_RESULT": "FAILED"})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        r = self.cli("pass", "beta", "030", "docs/brief.md", env={**self.env, "FAKE_RESULT": "FAILED"})
        res = os.path.join(self.day_dir(), "beta-030.md")
        self.assertEqual(sorted(os.listdir(self.day_dir())), ["beta-030.md", "beta-030~the-brief.md"])
        (wt,) = [w for w in self.worktrees() if os.path.isdir(w)][-1:]
        r = self.cli("resume", "beta", wt, "sess-beta", "--prompt", self.prompt, "--item", "030")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn(f"out={res}", r.stdout, "the resume wrote the item's own file")
        text = rd(res)
        self.assertIn("result=DONE -->", text.splitlines()[0])
        self.assertEqual(text.splitlines()[1], "<!-- brief: docs/brief.md -->", "the pass's brief is kept")
        self.assertIn("superseded", text)
        self.assertEqual(sorted(os.listdir(self.day_dir())), ["beta-030.md", "beta-030~the-brief.md"],
                         "the earlier brief's pass is left alone")
        self.assertEqual(cf.pass_result_path(self.cfg | {"kit_dir": os.path.join(self.tmp, "kit")}, "beta-030"), res)

    # ----- RK4 -----

    def start_pass(self, env):
        out = os.path.join(self.tmp, "pass.out")
        with open(out, "w") as f:
            p = subprocess.Popen([sys.executable, TOOL, "--config", self.cfgpath, "--by", "orch-1", "pass", "beta",
                                  "010", "docs/brief.md"], stdout=f, stderr=subprocess.STDOUT, env=env)
        self.addCleanup(lambda: p.poll() is None and p.kill())
        self.wait_for(lambda: "START " in rd(out), "the pass's START line")
        sid = re.search(r" session=(\S+)", rd(out)).group(1)
        return p, out, sid

    def test_a_signalled_launcher_leaves_its_session_recorded_and_resume_waits(self):
        """RK4: SIGTERM to a pass leaves its session running and recorded; a
        resume of that session is refused while it runs, and taken after."""
        wr(self.prompt, "Pass {ITEM}\n")
        fold = os.path.join(self.tmp, "fold.md")
        wr(fold, "Fold {ITEM} with {REVIEW_LOG}\n")
        conf = os.path.join(self.tmp, "claude-config")
        os.makedirs(conf, exist_ok=True)
        wr(os.path.join(conf, "CLAUDE.md"), "rules\n")
        kit = {"kit_dir": os.path.join(self.tmp, "kit")}
        sdir = os.path.join(self.tmp, "kit", "settings")
        p, out, sid = self.start_pass({**self.env, "FAKE_SLEEP": "8"})
        self.wait_for(lambda: cf.live_session(kit, sid), "the session's process record")
        p.send_signal(subprocess.signal.SIGTERM)
        self.assertEqual(p.wait(timeout=30), 128 + subprocess.signal.SIGTERM)
        self.assertIn("LAUNCHER STOPPED", rd(out))
        self.assertTrue(cf.live_session(kit, sid), "the session runs on")
        # PK1: the session's two copies outlive its stopped launcher.
        mine = sorted(n for n in os.listdir(sdir) if n.startswith(sid + "."))
        self.assertEqual(sorted(n.endswith(".json") for n in mine), [False, True], mine)
        self.assertTrue(any(n.endswith("-user-instructions.md") for n in mine), mine)
        self.assertTrue(cf.live_session(kit, sid), "checked while the session still ran")
        (wt,) = self.worktrees()
        r = self.cli("resume", "beta", wt, sid, "--prompt", self.prompt, "--item", "010")
        self.assertEqual(r.returncode, cf.EXIT_CLAIM, r.stdout + r.stderr)
        self.assertIn(f"session {sid} still runs", r.stderr)
        # PK2: a fold into the worktree a live session runs in is refused too.
        r = self.cli("run", "beta", "--prompt", fold, "--in", wt, "--item", "010")
        self.assertEqual(r.returncode, cf.EXIT_CLAIM, r.stdout + r.stderr)
        self.assertIn(f"session {sid} still runs in", r.stderr)
        self.assertTrue(os.path.isdir(wt))
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "release.log")))
        self.assertEqual(len(self.calls()), 0 if not os.path.exists(os.path.join(self.tmp, "claude.log"))
                         else 1, "neither the resume nor the fold started anything")
        self.assertTrue(all(os.path.exists(os.path.join(sdir, n)) for n in mine), "copies kept while it runs")
        self.wait_for(lambda: not cf.live_session(kit, sid), "the session to end", limit=60)
        r = self.cli("resume", "beta", wt, sid, "--prompt", self.prompt, "--item", "010")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(rd(os.path.join(self.tmp, "release.log")).split(), ["beta:010"])
        # PK1: the next launch swept the ended session's copies; its own went at its exit.
        self.assertEqual(os.listdir(sdir), [])

    def test_a_drain_names_a_session_its_dead_launcher_left_running(self):
        """RK4: the drain's cut-off line says the session still runs."""
        wr(os.path.join(self.tmp, "queue.txt"), "beta 010 docs/brief.md\n")
        wr(self.prompt, "Pass {ITEM}\n")
        kids = os.path.join(self.tmp, "kit", "children.tsv")
        d = subprocess.Popen([sys.executable, TOOL, "--config", self.cfgpath, "--by", "orch-1", "drain", "--max",
                              "1"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                             env={**self.env, "FAKE_SLEEP": "8"})
        self.addCleanup(lambda: d.poll() is None and d.kill())
        self.wait_for(lambda: os.path.exists(kids) and rd(kids).strip(), "the pass to start")
        pid = int(rd(kids).split()[0])
        self.wait_for(lambda: os.listdir(os.path.join(self.tmp, "kit", "sessions")) if os.path.isdir(
            os.path.join(self.tmp, "kit", "sessions")) else False, "the session's process record")
        os.kill(pid, subprocess.signal.SIGTERM)
        out, _ = d.communicate(timeout=60)
        log = rd(os.path.join(self.tmp, "kit", "driver.log"))
        self.assertIn("still runs, unwatched", log, out)
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "release.log")))
        self.wait_for(lambda: len(self.calls()) == 1, "the session to finish its work", limit=60)

    # ----- DV3 -----

    def test_the_end_line_names_the_models_the_session_ran(self):
        """DV3: the pass's END line carries the models its JSON log names in
        modelUsage, the reviewer's among them, so the record shows the tier
        that ran; a log that names none says "-"."""
        wr(self.prompt, "Pass {ITEM}\n")
        r = self.cli("pass", "beta", "010", "docs/brief.md",
                     env={**self.env, "FAKE_MODELS": "model-pass,model-review"})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertRegex(r.stdout, r"\nEND \S+ rc=0 result=DONE session=\S+ models=model-pass,model-review "
                                   r"review_model=- told=- result_line=in-shape out=")
        r = self.cli("pass", "beta", "020", "docs/brief.md")
        self.assertRegex(r.stdout, r"\nEND \S+ rc=0 result=DONE session=\S+ models=- review_model=- told=- "
                                   r"result_line=in-shape out=")

    # ----- RK6 -----

    def test_a_resume_writes_its_pass_result_file(self):
        """RK6a: the pass's result file is headed by the resume's verdict, the
        cut-off end kept below it."""
        wr(os.path.join(self.tmp, "queue.txt"), "beta 030 docs/brief.md\n")
        wr(self.prompt, "Pass {ITEM}\n")
        r = self.cli("drain", env={**self.env, "FAKE_RESULT": "FAILED"})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        res = os.path.join(self.day_dir(), "beta-030.md")
        self.assertIn("result=FAILED -->", rd(res).splitlines()[0])
        (wt,) = self.worktrees()
        r = self.cli("resume", "beta", wt, "sess-beta", "--prompt", self.prompt, "--item", "030")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        # A resume's END line carries the same fields as a pass's (DP15, DP2).
        self.assertIn(f"result=DONE session=sess-beta models=- review_model=- told=- result_line=in-shape out={res}",
                      r.stdout)
        text = rd(res)
        self.assertIn("result=DONE -->", text.splitlines()[0])
        self.assertIn("superseded", text)
        self.assertIn("result=FAILED -->", text, "the cut-off end is kept")
        self.assertEqual(os.listdir(self.day_dir()), ["beta-030.md"])

    def test_two_folds_in_one_repo_keep_their_own_result_files(self):
        """RK6c: a fold's default label is its repo and item."""
        wts = []
        for n in (1, 2):
            wt = os.path.join(self.tmp, "wt", f"pass-{n}", "beta")
            os.makedirs(os.path.dirname(wt))
            sh("git", "worktree", "add", "-q", "--detach", wt, "origin/main",
               cwd=os.path.join(self.tmp, "src", "beta"))
            wts.append(wt)
        r1 = self.cli("run", "beta", "--prompt", self.fold, "--in", wts[0], "--item", "010",
                      env={**self.env, "FAKE_RESULT": "FAILED"})
        r2 = self.cli("run", "beta", "--prompt", self.fold, "--in", wts[1], "--item", "020")
        self.assertEqual((r1.returncode, r2.returncode), (0, 0), r1.stderr + r2.stderr)
        self.assertEqual(sorted(os.listdir(self.day_dir())), ["beta-010.md", "beta-020.md"])
        self.assertIn("result=FAILED", rd(os.path.join(self.day_dir(), "beta-010.md")).splitlines()[0])
        self.assertIn("result=DONE", rd(os.path.join(self.day_dir(), "beta-020.md")).splitlines()[0])

    # ----- RK16 -----

    def test_a_config_lacking_the_queue_commands_is_refused_before_anything(self):
        """RK16: pass with no queue, and resume --item with no release: exit
        64, no traceback, no worktree, no session."""
        queue = self.cfg.pop("queue")
        self.write_cfg()
        r = self.cli("pass", "beta", "010", "docs/brief.md")
        self.assertEqual(r.returncode, cf.EXIT_USAGE, r.stdout + r.stderr)
        self.assertNotIn("Traceback", r.stderr)
        self.assertIn("queue.take", r.stderr)
        self.assertEqual(os.listdir(os.path.join(self.tmp, "wt")), [])
        wt = os.path.join(self.tmp, "wt", "pass-0101", "beta")
        os.makedirs(os.path.dirname(wt))
        sh("git", "worktree", "add", "-q", "--detach", wt, "origin/main", cwd=os.path.join(self.tmp, "src", "beta"))
        self.cfg["queue"] = {k: v for k, v in queue.items() if k != "release"}
        self.write_cfg()
        r = self.cli("resume", "beta", wt, "sess-1", "--prompt", self.prompt, "--item", "010")
        self.assertEqual(r.returncode, cf.EXIT_USAGE, r.stdout + r.stderr)
        self.assertNotIn("Traceback", r.stderr)
        self.assertIn("queue.release", r.stderr)
        self.assertEqual(self.calls(), [])

    # ----- RK17 -----

    def test_with_no_remote_a_resume_and_a_fold_land_the_real_branch(self):
        """RK17: the landing line names the worktree's branch, never None, and
        a fold that puts the worktree away deletes its branch too."""
        prim = os.path.join(self.tmp, "src", "gamma")
        sh("git", "init", "-q", "-b", "main", prim)
        sh("git", *GIT_ID, "commit", "-q", "--allow-empty", "-m", "init", cwd=prim)
        self.repos.append("gamma")
        self.cfg["repos"]["gamma"] = {"visibility": "private"}
        self.write_cfg()
        wr(self.prompt, "Land: {LANDING}\n")
        wr(self.fold, "Land: {LANDING}\n")
        r = self.cli("run", "gamma", "--prompt", self.prompt, env={**self.env, "FAKE_RESULT": "FAILED"})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        (wt,) = self.worktrees()
        branch = sh("git", "symbolic-ref", "--short", "HEAD", cwd=wt).strip()
        self.assertTrue(branch.startswith("fleet/"), branch)
        r = self.cli("resume", "gamma", wt, "sess-1", "--prompt", self.prompt, "--item", "010",
                     env={**self.env, "FAKE_RESULT": "FAILED"})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn(f"merge --ff-only {branch}", self.calls()[-1]["argv"][-1])
        self.assertNotIn("None", self.calls()[-1]["argv"][-1])
        r = self.cli("run", "gamma", "--prompt", self.fold, "--in", wt, "--item", "010")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn(f"merge --ff-only {branch}", self.calls()[-1]["argv"][-1])
        self.assertFalse(os.path.isdir(wt))
        self.assertNotIn(branch, sh("git", "branch", "--list", "fleet/*", cwd=prim))

    def test_a_detached_worktree_with_no_remote_is_never_told_none(self):
        """RK17: a detached worktree in a repo with no remote gets a landing
        line that names no branch."""
        facts = {"remote": False, "branch": "main", "primary": "/src/x"}
        text = cf.landing_text(facts, "/wt/x", None)
        self.assertNotIn("None", text)
        self.assertIn("merge --ff-only", text)

    # ----- RK24 -----

    def test_partial_and_blocked_are_settled_and_never_rerun(self):
        """RK24: a job ending PARTIAL or BLOCKED with nothing unlanded gives up
        its worktree, and a re-run of the drive does not start it again."""
        jobs = os.path.join(self.tmp, "jobs.tsv")
        wr(jobs, f"alpha\ta-job\t{self.prompt}\nbeta\tb-job\t{self.prompt}\n")
        env = {**self.env, "FAKE_RESULT_ALPHA": "PARTIAL", "FAKE_RESULT_BETA": "BLOCKED"}
        for _ in range(2):
            r = self.cli("drive", jobs, "--max", "2", env=env)
            self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(sorted(os.path.basename(c["cwd"]) for c in self.calls()), ["alpha", "beta"])
        self.assertEqual(self.worktrees(), [])
        log = rd(os.path.join(self.tmp, "kit", "driver.log"))
        self.assertIn("skip a-job (it ended PARTIAL", log)
        self.assertIn("skip b-job (it ended BLOCKED", log)

    # ----- RK25 -----

    def test_a_refused_claim_is_not_a_bad_end_and_is_not_offered_again(self):
        """RK25: three refusals of one claim used to end the drain as
        failures; now it is skipped for the drain and the rest runs."""
        refusing = os.path.join(self.tmp, "queue-refusing")
        wr(refusing, f"#!{sys.executable}\nimport os, sys\n"
                     f"if sys.argv[1] == 'take' and sys.argv[2] == 'alpha:001':\n"
                     f"    open({self.tmp!r} + '/refused.log', 'a').write(sys.argv[2] + '\\n')\n"
                     f"    sys.exit(2)\n"
                     f"os.execv({self.queue!r}, [{self.queue!r}] + sys.argv[1:])\n")
        os.chmod(refusing, 0o755)
        for k in self.cfg["queue"]:
            self.cfg["queue"][k][0] = refusing
        self.write_cfg()
        wr(os.path.join(self.tmp, "queue.txt"), "alpha 001 docs/brief.md\nbeta 002 docs/brief.md\n")
        wr(self.prompt, "Pass {ITEM}\n")
        r = self.cli("drain", "--max", "1")
        self.assertIn("DRAIN EXIT: queue empty", r.stdout, rd(os.path.join(self.tmp, "kit", "driver.log")))
        self.assertEqual(rd(os.path.join(self.tmp, "refused.log")).split(), ["alpha:001"])
        self.assertEqual(rd(os.path.join(self.tmp, "release.log")).split(), ["beta:002"])
        self.assertFalse([f for f in os.listdir(os.path.join(self.tmp, "kit")) if f.endswith(".skip")])

    def test_drive_starts_nothing_once_the_reset_is_reached(self):
        """RK25: drive reads reset_utc itself, as drain does."""
        self.cfg["reset_utc"] = "2000-01-01T00:00"
        self.write_cfg()
        jobs = os.path.join(self.tmp, "jobs.tsv")
        wr(jobs, f"alpha\ta-job\t{self.prompt}\n")
        r = self.cli("drive", jobs)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("reset reached: 1 jobs not started", rd(os.path.join(self.tmp, "kit", "driver.log")))
        self.assertFalse([f for f in os.listdir(os.path.join(self.tmp, "kit", "logs")) if f.startswith("run-")])

    # ----- RK26 -----

    def test_a_worktree_is_never_removed_by_force(self):
        """RK26: with the removal-time check off, git's own refusal of a dirty
        worktree is the guard, which --force would switch off."""
        wt = os.path.join(self.tmp, "wt", "x-0101", "alpha")
        os.makedirs(os.path.dirname(wt))
        prim = os.path.join(self.tmp, "src", "alpha")
        sh("git", "worktree", "add", "-q", "--detach", wt, "origin/main", cwd=prim)
        wr(os.path.join(wt, "docs", "brief.md"), "an unsaved act\n")
        with mock.patch.object(cf, "unlanded_work", return_value=""):
            self.assertFalse(cf.remove_worktree({"primary": prim, "remote": True}, wt))
        self.assertEqual(rd(os.path.join(wt, "docs", "brief.md")), "an unsaved act\n")

    def test_a_session_runs_in_its_own_process_session(self):
        """RK26: a session is not in its launcher's process session."""
        r = self.cli("run", "alpha", "--prompt", self.prompt)
        self.assertEqual(r.returncode, 0, r.stderr)
        (call,) = self.calls()
        self.assertNotEqual(call["posix_sid"], os.getsid(0))

    def test_a_pass_launcher_is_detached_from_its_driver(self):
        """RK26: closing the driver's terminal does not end the passes it
        started: each pass launcher has a process session of its own."""
        wr(self.claude, FAKE_CLAUDE.replace("@PY@", sys.executable).replace(
            '"posix_sid": os.getsid(0),', '"posix_sid": os.getsid(0), "parent_sid": os.getsid(os.getppid()),'))
        wr(os.path.join(self.tmp, "queue.txt"), "beta 020 docs/brief.md\n")
        r = self.cli("drain", "--max", "1")
        self.assertEqual(r.returncode, 0, r.stderr)
        (call,) = self.calls()
        self.assertNotEqual(call["parent_sid"], os.getsid(0), "the pass launcher shares the driver's session")
        self.assertNotEqual(call["posix_sid"], call["parent_sid"])


class ResultWords(unittest.TestCase):
    """FL14: a RESULT line is read by its known phrase or its first word."""
    known = ("DONE", "SKIPPED", "BUDGET EXHAUSTED")

    def test_plain_endings_read_as_their_first_word(self):
        for line, want in (("RESULT: SKIPPED NEEDS LIVE WRITE", "SKIPPED"),
                           ("RESULT: DONE WITH FINDINGS", "DONE"),
                           ("RESULT: `DONE`", "DONE"),
                           ("**RESULT:** DONE", "DONE"),
                           ("**RESULT: BUDGET EXHAUSTED** at act 1", "BUDGET EXHAUSTED"),
                           ("RESULT: <DONE|SKIPPED>", "")):
            text = line + "\nITEM: a:b"  # the review prompts' shape: RESULT, then ITEM
            self.assertEqual(cf.result_word(text, self.known), want, text)

    def test_only_the_final_output_shape_gives_the_verdict(self):
        """PK4: the verdict is the RESULT line directly above the ITEM: or
        REPO: line (the review prompts), or the last line of a block that
        holds one (the fleet prompts: REPO first, RESULT last). An earlier
        mention, a line out of that shape, or two shaped verdicts that
        disagree read as nothing (UNKNOWN)."""
        rw = lambda t: cf.result_word(t, self.known)
        # The two probes the review found: each read the earlier mention.
        self.assertEqual(rw("The pass could not land.\nRESULT: DONE is not what this is.\n\n"
                            "RESULT: FAILED\nITEM: r:i"), "FAILED")
        self.assertEqual(rw("- RESULT: SKIPPED was considered\n\nRESULT: FAILED\nITEM: r:i"), "FAILED")
        self.assertEqual(rw("RESULT: FAILED\nITEM: a:b\nVERDICT: n/a\nNOTES: never RESULT: DONE"), "FAILED")
        self.assertEqual(rw("did the work\nREPO: x\nCOMMITS: none\nRESULT: DONE"), "DONE", "the fleet shape")
        self.assertEqual(rw("RESULT: FAILED\nmore\nRESULT: DONE\n"), "", "no shape line: no verdict")
        # With another RESULT line in the text, a blank line still parts
        # RESULT from its block (DP2 loosens this only for a lone one).
        self.assertEqual(rw("- RESULT: SKIPPED was considered\n\nREPO: x\n\nRESULT: DONE"), "",
                         "a blank line parts RESULT from its block")
        self.assertEqual(rw("RESULT: FAILED\nITEM: a\nNOTES: x\nRESULT: DONE was not reached"), "",
                         "two shaped verdicts that disagree are no verdict")
        # A stop word is kept wherever it stands when no shaped verdict does.
        self.assertEqual(cf.result_word("note\nRESULT: BUDGET EXHAUSTED at act 1", self.known,
                                        stops=("BUDGET EXHAUSTED",)), "BUDGET EXHAUSTED")
        self.assertEqual(cf.result_word("note\nRESULT: BUDGET EXHAUSTED at act 1", self.known), "")

    def test_an_earlier_mention_never_settles_a_pass(self):
        """PK4, end to end: on a clean JSON end the two probes read FAILED,
        never the DONE or SKIPPED an earlier line mentions."""
        for text in ("The pass could not land.\nRESULT: DONE is not what this is.\n\nRESULT: FAILED\nITEM: r:i",
                     "- RESULT: SKIPPED was considered\n\nRESULT: FAILED\nITEM: r:i"):
            with tempfile.NamedTemporaryFile("w", delete=False, suffix=".json") as f:
                f.write(json.dumps({"session_id": "", "result": text}))
            self.addCleanup(os.remove, f.name)
            self.assertEqual(cf.harvest(f.name)[2], "FAILED", text)


class ErrorEnds(unittest.TestCase):
    """FL1: a nonzero exit or an error flag is never a clean end."""

    def log(self, obj):
        with tempfile.NamedTemporaryFile("w", delete=False, suffix=".json") as f:
            f.write(json.dumps(obj))
        self.addCleanup(os.remove, f.name)
        return f.name

    def test_a_nonzero_exit_reads_as_error_whatever_the_text(self):
        path = self.log({"session_id": "s1", "result": "ITEM: a:1\nRESULT: DONE"})
        self.assertEqual(cf.harvest(path, rc=1)[2], "ERROR")
        self.assertEqual(cf.harvest(path, rc=cf.TIMEOUT_RC)[2], "TIMEOUT")
        self.assertEqual(cf.harvest(path, rc=0)[2], "DONE")

    def test_an_error_flag_reads_as_error(self):
        for extra in ({"is_error": True}, {"subtype": "error_during_execution"}):
            path = self.log({"session_id": "s1", "result": "RESULT: DONE", **extra})
            self.assertEqual(cf.harvest(path)[2], "ERROR", extra)

    def test_a_stop_word_survives_an_error_end(self):
        path = self.log({"session_id": "s1", "result": "RESULT: BUDGET EXHAUSTED at act 1", "is_error": True})
        self.assertEqual(cf.harvest(path, rc=1)[2], "BUDGET EXHAUSTED")

    def test_an_error_end_never_reads_the_transcript(self):
        tmp = tempfile.mkdtemp(prefix="ccfleet-err-")
        self.addCleanup(subprocess.run, ["rm", "-rf", tmp])
        d = os.path.join(tmp, "projects", "-x")
        os.makedirs(d)
        wr(os.path.join(d, "s9.jsonl"), json.dumps({"type": "assistant", "timestamp": "2026-01-01T11:00:00Z",
                                                     "message": {"content": "ITEM: a:1\nRESULT: DONE"}}) + "\n")
        path = self.log({"session_id": "s9", "result": "usage limit reached"})
        with mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": tmp}):
            self.assertEqual(cf.harvest(path, rc=0)[2], "DONE", "the control: a clean end takes the fallback")
            self.assertEqual(cf.harvest(path, rc=1)[2], "ERROR")


class PrivateNameForms(unittest.TestCase):
    """FL23: only letters and digits continue a word, so the forms ccfleet
    itself builds around a name are caught."""
    cfg = {"private_names": ["privroot"], "repos": {"client-x": {"visibility": "private"}}}

    def test_joined_forms_are_caught(self):
        for text in ("/wts/privroot-1430/app", "/kits/privroot-kit/scratch/", "privroot_notes",
                     "atelier--privroot", "held/atelier--client-x--brief.md", "privroot.md"):
            self.assertTrue(cf.private_hits(self.cfg, text, "PUBLIC"), text)

    def test_a_longer_word_is_not_the_name(self):
        for text in ("privroots", "unprivroot", "privroot2", "client-xy"):
            self.assertEqual(cf.private_hits(self.cfg, text, "PUBLIC"), [], text)


class Locks(unittest.TestCase):
    """FL17: the driver lock cannot be taken twice, a dead holder leaves no
    stale lock, and an unwritable kit_dir is a refusal, not a traceback."""

    def setUp(self):
        self.kit = tempfile.mkdtemp(prefix="ccfleet-lock-")
        self.addCleanup(subprocess.run, ["rm", "-rf", self.kit])

    def test_a_second_taker_is_refused(self):
        with cf.DriverLock(self.kit):
            with self.assertRaises(cf.Refusal) as e:
                with cf.DriverLock(self.kit):
                    pass
            self.assertEqual(e.exception.code, cf.EXIT_SETUP)
            self.assertIn("one driver per kit_dir", str(e.exception))
        with cf.DriverLock(self.kit):  # released on exit
            pass

    def test_a_dead_holders_pid_is_no_lock(self):
        wr(os.path.join(self.kit, "driver.pid"), "999999")
        with cf.DriverLock(self.kit):
            self.assertEqual(rd(os.path.join(self.kit, "driver.pid")), str(os.getpid()))

    @unittest.skipIf(os.geteuid() == 0, "root ignores file modes")
    def test_an_unwritable_kit_dir_is_a_refusal(self):
        locked = os.path.join(self.kit, "ro")
        os.makedirs(locked)
        os.chmod(locked, 0o500)
        self.addCleanup(os.chmod, locked, 0o700)
        with self.assertRaises(cf.Refusal) as e:
            with cf.DriverLock(os.path.join(locked, "kit")):
                pass
        self.assertEqual(e.exception.code, cf.EXIT_SETUP)


class Children(unittest.TestCase):
    """FL17 and FL25: a dead driver's still-running children hold slots, and a
    stopping driver reports a hung child rather than wait forever."""

    def setUp(self):
        self.kit = tempfile.mkdtemp(prefix="ccfleet-kids-")
        self.addCleanup(subprocess.run, ["rm", "-rf", self.kit])
        self.cfg = {"kit_dir": self.kit, "session_timeout_minutes": 1}

    def test_an_earlier_drivers_live_child_holds_a_slot(self):
        kid = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)", "ccfleet-pass"])
        other = subprocess.Popen(["sleep", "60"])
        for p in (kid, other):
            self.addCleanup(p.wait)
            self.addCleanup(p.kill)
        wr(os.path.join(self.kit, "children.tsv"),
           f"{kid.pid}\t1\talpha 010\n{other.pid}\t1\tnot ours\n999999\t1\tgone\n")
        w = cf.Watch(self.cfg)
        self.assertEqual(w.held(), 1)
        self.assertIn("alpha 010", rd(os.path.join(self.kit, "driver.log")))
        kid.kill()
        kid.wait()
        self.assertEqual(w.held(), 0)

    def test_a_stopping_driver_gives_up_a_hung_child(self):
        w = cf.Watch(self.cfg)
        w.limit = 0
        p = mock.Mock(pid=4242)
        running = {p: {"label": "beta 020", "t0": time.time() - 5}}
        self.assertEqual(w.hung(running, stopping=False), [])
        self.assertIn(p, running, "not stopping: reported, still counted")
        self.assertEqual(w.hung(running, stopping=True), ["beta 020"])
        self.assertEqual(running, {})
        self.assertEqual(rd(os.path.join(self.kit, "driver.log")).count("hung: beta 020"), 1)


class Config(unittest.TestCase):
    """FL17: a config that cannot be read is exit 64 with a reason."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="ccfleet-cfg-")
        self.addCleanup(subprocess.run, ["rm", "-rf", self.tmp])

    def run_check(self, text=None):
        path = os.path.join(self.tmp, "cfg.json")
        if text is not None:
            wr(path, text)
        return subprocess.run([sys.executable, TOOL, "--config", path, "check"], capture_output=True, text=True,
                              stdin=subprocess.DEVNULL,
                              env={**os.environ, "CLAUDE_CONFIG_DIR": os.path.join(self.tmp, "claude-config")})

    def test_unreadable_configs_exit_64(self):
        good = {"kit_dir": self.tmp, "repos_root": self.tmp, "worktrees_root": self.tmp, "default_model": "m"}
        for text, said in ((None, "cannot read"), ("{not json", "not valid JSON"), ("[]", "JSON object"),
                           (json.dumps({**good, "reset_utc": "Monday noon"}), "reset_utc"),
                           (json.dumps({**good, "claude_args": "--x"}), "claude_args")):
            r = self.run_check(text)
            self.assertEqual(r.returncode, cf.EXIT_USAGE, (text, r.stderr))
            self.assertIn(said, r.stderr)
            self.assertNotIn("Traceback", r.stderr)

    def test_the_example_config_loads_and_bypasses_nothing(self):
        cfg = cf.load_config(os.path.join(HERE, "ccfleet.example.json"))
        self.assertEqual(cf.permission_args(cfg)[1], False, "FL10: the example must not model the bypass")

    def test_the_example_keeps_no_standing_finish_word(self):
        """DV2: the principal's word to finish started work is given per call;
        a value kept in vars would fill every later resume and fold prompt as
        if he had said it again."""
        ex = json.loads(rd(os.path.join(HERE, "ccfleet.example.json")))
        self.assertNotIn("FINISH_WORDS", ex["vars"])

    def test_the_example_review_model_is_a_review_tier_alias(self):
        """DV3: REVIEW_MODEL is what the Agent tool takes, a tier alias and
        never a full model id (which that tool refuses), and it names the
        review tier, not the orchestrator's (pass_model's) tier."""
        ex = json.loads(rd(os.path.join(HERE, "ccfleet.example.json")))
        rm = ex["vars"]["REVIEW_MODEL"]
        self.assertIn(rm, ("fable", "opus", "sonnet", "haiku"), "an alias, not a full model id")
        self.assertNotIn(rm, ex["pass_model"], "the review tier, not the orchestrator's")

    # What each shipped prompt gets from ccfleet's own command (beyond
    # ALWAYS_FILLED), and what its skill says is set per job or per call
    # (--set or a jobs field) rather than in the config's vars.
    SHIPPED = {
        "review/orchestrator-prompt.md": (cf.PASS_FILLED, set()),
        "review/resume-prompt.md": (cf.RESUME_FILLED, {"AGENT", "STATE", "FINISH_WORDS"}),
        "review/fold-prompt.md": ({"ITEM", "REVIEW_LOG"}, {"BRIEF", "HELD", "FINISH_WORDS"}),
        "fleet/worker-prompt.md": (set(), set()),
        "fleet/adopt-prompt.md": (set(), set()),
        "fleet/task-prompt.md": (set(), {"TASK"}),
        "fleet/brief-prompt.md": (set(), {"ITEM", "SUBJECT", "SOURCE", "QUOTE", "NOTE"}),
    }
    # A skill is a subject folder: a router (SKILL.md) and one file per action.
    # The variables table of a subject's prompts lives in the action that
    # fills them, not in the router.
    ACTION_FILE = {"review": "run.md", "fleet": "sweep.md"}

    def test_ground_rules_go_in_before_the_blanks_are_read(self):
        """490/100: the fleet prompts share one rules file. The blanks inside it
        are the prompt's own, and without the file the launch is refused."""
        tmp = tempfile.mkdtemp(prefix="ccfleet-rules-")
        self.addCleanup(subprocess.run, ["rm", "-rf", tmp])
        prompt = os.path.join(tmp, "x-prompt.md")
        wr(prompt, "Do it.\n{GROUND_RULES}\nEnd {REPO}.\n")
        cfg = {"vars": {}, "private_names": []}
        with self.assertRaises(cf.Refusal) as e:
            cf.build_prompt(cfg, prompt, {"REPO": "r", "VIS": "PRIVATE"})
        self.assertIn("{GROUND_RULES}", str(e.exception))
        wr(os.path.join(tmp, "ground-rules.md"), "- Work in {WT}.\n- {GROUND_RULES} is not read twice.\n".replace("{GROUND_RULES}", "This"))
        self.assertEqual(set(cf.PLACEHOLDER.findall(cf.read_template(prompt))), {"WT", "REPO"})
        text, left = cf.render(cf.read_template(prompt), {"REPO": "r"})
        self.assertEqual(left, ["WT"])
        text, left = cf.render(cf.read_template(prompt), {"REPO": "r", "WT": "/w"})
        self.assertEqual((text, left), ("Do it.\n- Work in /w.\n- This is not read twice.\nEnd r.\n", []))

    def test_the_example_vars_fill_every_shipped_prompt(self):
        """FL12: an adopter who copies the example config, and sets what each
        skill names per job or per call, leaves no placeholder of any shipped
        prompt unfilled; every per-call name is in its skill's table."""
        cfg = cf.load_config(os.path.join(HERE, "ccfleet.example.json"))
        skills = os.path.join(os.path.dirname(HERE), "skills")
        shipped = {f"{d}/{f}" for d in sorted(self.ACTION_FILE)
                   for f in os.listdir(os.path.join(skills, d)) if f.endswith("-prompt.md")}
        self.assertEqual(shipped, set(self.SHIPPED), "a prompt was added or removed: list it here")
        for rel, (by_command, per_call) in sorted(self.SHIPPED.items()):
            names = set(cf.PLACEHOLDER.findall(cf.read_template(os.path.join(skills, rel))))
            unset = names - cf.ALWAYS_FILLED - by_command - per_call - set(cfg["vars"])
            self.assertEqual(sorted(unset), [], rel)
            subject = rel.split("/")[0]
            self.assertTrue(os.path.isfile(os.path.join(skills, subject, "SKILL.md")), f"{subject}: no router")
            skill = rd(os.path.join(skills, subject, self.ACTION_FILE[subject]))
            for name in sorted(per_call | (names - cf.ALWAYS_FILLED - by_command)):
                self.assertIn(f"`{name}`", skill,
                              f"{rel}: {name} is not in {self.ACTION_FILE[subject]}'s variables table")


class WeeklyReset(unittest.TestCase):
    """210/830: a standing config holds the weekly reset as "weekly:Sun 23:00"
    and ccfleet works out the next one at load, in one function."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="ccfleet-weekly-")
        self.addCleanup(subprocess.run, ["rm", "-rf", self.tmp])
        self.env_patch = mock.patch.dict(os.environ)
        self.env_patch.start()
        self.addCleanup(self.env_patch.stop)
        os.environ.pop(cf.RESET_PIN_VAR, None)

    def utc(self, text):
        return cf.parse_reset(text)

    def load(self, spec, now):
        good = {"kit_dir": self.tmp, "repos_root": self.tmp, "worktrees_root": self.tmp,
                "default_model": "m", "reset_utc": spec}
        path = os.path.join(self.tmp, "cfg.json")
        wr(path, json.dumps(good))
        with mock.patch.object(cf, "now_utc", return_value=self.utc(now)):
            return cf.load_config(path)

    # 2026-12-06 is a Sunday.
    def test_the_next_reset_across_the_boundary(self):
        for now, want in (("2026-12-06T22:59", "2026-12-06T23:00"),   # a minute before
                          ("2026-12-06T23:00", "2026-12-13T23:00"),   # at it: the new budget
                          ("2026-12-06T23:01", "2026-12-13T23:00"),   # just after
                          ("2026-12-07T10:00", "2026-12-13T23:00"),   # Monday, the week wraps
                          ("2026-12-13T22:59", "2026-12-13T23:00"),
                          ("2026-12-12T23:30", "2026-12-13T23:00")):  # Saturday
            self.assertEqual(self.load("weekly:Sun 23:00", now)["reset_utc"], want, now)

    def test_a_reset_that_wraps_a_month_and_a_year(self):
        self.assertEqual(self.load("weekly:Wed 00:00", "2026-12-30T00:00")["reset_utc"], "2027-01-06T00:00")
        self.assertEqual(self.load("weekly:mon 07:30", "2026-12-31T12:00")["reset_utc"], "2027-01-04T07:30")

    def test_a_standing_config_stops_each_weeks_sweep_without_an_edit(self):
        """One config text, loaded in three different weeks: each load stops
        at its own week's reset, and starts again after it."""
        loads = [self.load("weekly:Sun 23:00", now) for now in
                 ("2026-12-02T09:00", "2026-12-09T09:00", "2026-12-16T09:00")]
        self.assertEqual([c["reset_utc"] for c in loads],
                         ["2026-12-06T23:00", "2026-12-13T23:00", "2026-12-20T23:00"])
        for cfg, before, after in zip(loads, ("2026-12-06T22:59", "2026-12-13T22:59", "2026-12-20T22:59"),
                                      ("2026-12-06T23:00", "2026-12-13T23:00", "2026-12-20T23:00")):
            self.assertFalse(cf.reset_reached(cfg, self.utc(before)))
            self.assertTrue(cf.reset_reached(cfg, self.utc(after)))
        # A run begun after the first week's reset is not stopped by it.
        self.assertFalse(cf.reset_reached(loads[1], self.utc("2026-12-07T09:00")))

    def test_the_fixed_form_still_works_and_keeps_no_spec(self):
        cfg = self.load("2099-01-05T23:00", "2026-12-06T00:00")
        self.assertEqual(cfg["reset_utc"], "2099-01-05T23:00")
        self.assertNotIn("reset_spec", cfg)
        self.assertEqual(self.load("weekly:Sun 23:00", "2026-12-06T00:00")["reset_spec"], "weekly:Sun 23:00")

    def test_a_bad_form_is_refused_at_load_with_the_forms_named(self):
        for bad in ("weekly:Sunday 23:00", "weekly:Sun 24:00", "weekly:Sun 23:60", "weekly:Sun", "weekly:23:00",
                    "Sun 23:00", "weekly:Sun 23:00 NZST", "monthly:Sun 23:00", 5):
            with self.assertRaises(cf.Refusal, msg=repr(bad)) as e:
                self.load(bad, "2026-12-06T00:00")
            self.assertEqual(e.exception.code, cf.EXIT_USAGE)
            self.assertIn("weekly:Sun 23:00", str(e.exception))

    def test_a_driver_pins_its_reset_for_a_child_that_loads_after_it(self):
        """A pass the driver started at 22:59:59 loads its config at 23:00:01:
        it keeps the driver's reset (and so refuses), not next week's."""
        cfg = self.load("weekly:Sun 23:00", "2026-12-06T22:59")
        seen = {}
        with mock.patch.object(cf.subprocess, "Popen") as popen:
            popen.return_value.pid = 1
            cf.spawn(cfg, ["x"], os.path.join(self.tmp, "out"), "l")
            seen = popen.call_args.kwargs["env"]
        self.assertEqual(seen[cf.RESET_PIN_VAR], "2026-12-06T23:00")
        os.environ[cf.RESET_PIN_VAR] = seen[cf.RESET_PIN_VAR]
        child = self.load("weekly:Sun 23:00", "2026-12-06T23:00")
        self.assertEqual(child["reset_utc"], "2026-12-06T23:00")
        self.assertTrue(cf.reset_reached(child, self.utc("2026-12-06T23:00")))

    def test_a_pin_the_spec_does_not_name_is_ignored(self):
        os.environ[cf.RESET_PIN_VAR] = "2026-12-08T10:00"   # a Tuesday: not this spec's reset
        self.assertEqual(self.load("weekly:Sun 23:00", "2026-12-06T00:00")["reset_utc"], "2026-12-06T23:00")
        os.environ[cf.RESET_PIN_VAR] = "garbage"
        self.assertEqual(self.load("weekly:Sun 23:00", "2026-12-06T00:00")["reset_utc"], "2026-12-06T23:00")

    def test_a_fixed_reset_ignores_the_pin(self):
        os.environ[cf.RESET_PIN_VAR] = "2026-12-06T23:00"
        self.assertEqual(self.load("2099-01-05T23:00", "2026-12-06T00:00")["reset_utc"], "2099-01-05T23:00")

    def test_check_prints_the_resolved_reset(self):
        path = os.path.join(self.tmp, "cfg.json")
        wr(path, json.dumps({"kit_dir": self.tmp, "repos_root": self.tmp, "worktrees_root": self.tmp,
                             "default_model": "m", "reset_utc": "weekly:Sun 23:00"}))
        r = subprocess.run([sys.executable, TOOL, "--config", path, "check"], capture_output=True, text=True,
                           stdin=subprocess.DEVNULL, env={**os.environ, "CLAUDE_CONFIG_DIR": self.tmp})
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn('"reset_spec": "weekly:Sun 23:00"', r.stdout)
        got = re.search(r'"reset_utc": "([^"]+)"', r.stdout).group(1)
        self.assertEqual(cf.parse_reset(got).weekday(), 6)
        self.assertGreater(cf.parse_reset(got), cf.now_utc())


class SpendLimits(EndToEnd):
    """A drain held to a share of the weekly budget, a meter reading or a sum
    of dollars, whichever way it is told to meet it."""

    # The inherited end-to-end tests run once, in EndToEnd.
    for _n in [n for n in dir(EndToEnd) if n.startswith("test_")]:
        locals()[_n] = None
    del _n

    def setUp(self):
        super().setUp()
        self.kit = os.path.join(self.tmp, "kit")
        self.cfg["max_concurrent"] = 1
        self.cfg["queue"]["unseal"] = [self.queue, "unseal", "{BY}"]
        self.write_cfg()
        wr(os.path.join(self.tmp, "queue.txt"),
           "".join(f"{r} 010/{n} docs/brief.md\n" for n in range(5) for r in ("alpha", "beta")))
        self.meter = os.path.join(self.tmp, "meter")
        wr(self.meter, "34")
        self.env.update(FAKE_METER=self.meter, FAKE_METER_STEP="2", FAKE_COST="10")

    def limits(self, running=0, meter=34, fresh=False, launched=None, **limits):
        """A Limits on a faked meter (a number, or a list read in turn)."""
        cfg = {"kit_dir": self.kit, "limits": cf.check_limits(limits), "claude_bin": self.claude}
        readings = list(meter) if isinstance(meter, list) else None

        def read(_cfg):
            v = (readings.pop(0) if len(readings) > 1 else readings[0]) if readings else meter
            return ({"all models": v}, "") if v is not None else (None, "gone")
        patch = mock.patch.object(cf, "read_meter", read)
        patch.start()
        self.addCleanup(patch.stop)
        return cf.Limits(cfg, launched or os.path.join(self.kit, "launched-x.txt"), fresh)

    def session(self, name, cost, ended=True, at="20990101T000000"):
        os.makedirs(os.path.join(self.kit, "logs"), exist_ok=True)
        path = os.path.join(self.kit, "logs", f"{name}-{at}.json")
        wr(path, json.dumps({"total_cost_usd": cost}) if cost is not None else "")
        if ended:
            wr(path + ".end", "END")

    # ----- through the command line -----

    def test_within_a_weekly_share_starts_only_what_fits(self):
        r = self.cli("drain", "--limit", "weekly=5%", "--at-limit", "finish")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(len(self.calls()), 3, "2% a pass: 0, 2 and 4 are under 5, 6 is not")
        self.assertIn("DRAIN EXIT: limit: 6% of the weekly budget used", r.stdout)
        self.assertIn("LIMITS AT THE END: 6% of the weekly budget used since the count began, limit 5% (OVER)", r.stdout)
        self.assertFalse(os.path.exists(os.path.join(self.kit, "limits")))
        self.assertTrue(os.path.exists(os.path.join(self.tmp, "unseal.log")), "the run's end ends its seal")

    def test_within_never_passes_the_limit(self):
        self.cfg["limits"] = {"pass_weekly": 2}
        self.write_cfg()
        r = self.cli("drain", "--limit", "weekly=5%")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(len(self.calls()), 2, "at 4% a third pass of 2% would end at 6%")
        self.assertIn("LIMITS AT THE END: 4% of the weekly budget used since the count began, limit 5%\n", r.stdout)

    def test_a_meter_ceiling_counts_from_zero_not_from_the_start(self):
        r = self.cli("drain", "--limit", "weekly-to=36%", "--at-limit", "finish")
        self.assertEqual(len(self.calls()), 1, r.stdout)
        wr(self.meter, "50")
        r = self.cli("drain", "--limit", "weekly-to=36%", "--at-limit", "finish")
        self.assertEqual(r.returncode, cf.EXIT_LIMIT, "no room for any pass")
        self.assertEqual(len(self.calls()), 1)

    def test_a_dollar_limit_reads_no_meter_and_sums_the_sessions(self):
        self.env["FAKE_METER"] = ""
        self.cfg["limits"] = {"pass_usd": 12}
        self.write_cfg()
        r = self.cli("drain", "--limit", "usd=$35")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(len(self.calls()), 3, "10, 20, 30; a fourth at up to 12 could pass 35")
        self.assertIn("US$30.00 spent since the count began, limit US$35.00", r.stdout)
        self.assertIn("notional where a subscription pays", r.stdout)

    def test_a_restarted_drain_counts_on_and_a_fresh_one_does_not(self):
        self.cfg["reset_utc"] = "2999-01-01T00:00"  # one launched list, whatever the day
        self.write_cfg()
        args = ("drain", "--limit", "weekly=3%", "--at-limit", "finish")
        self.assertEqual(self.cli(*args).returncode, 0)
        self.assertEqual(len(self.calls()), 2)
        r = self.cli(*args)
        self.assertEqual(r.returncode, cf.EXIT_LIMIT, "the share is spent: a restart takes no second one")
        self.assertIn("counting on from", r.stdout)
        self.assertEqual(len(self.calls()), 2)
        self.assertEqual(self.cli(*args, "--limit-fresh").returncode, 0)
        self.assertEqual(len(self.calls()), 4)

    def test_a_limit_that_cannot_be_kept_starts_nothing(self):
        wr(self.meter, "You are using an API key")
        r = self.cli("drain", "--limit", "weekly=5%", "--at-limit", "finish")
        self.assertEqual(r.returncode, cf.EXIT_SETUP)
        self.assertIn("shows no weekly budget", r.stderr)
        wr(self.meter, "34")
        r = self.cli("drain", "--limit", "weekly=5%")
        self.assertEqual(r.returncode, cf.EXIT_USAGE)
        self.assertIn("limits.pass_weekly", r.stderr)
        for bad in ("weekly", "weekly=lots", "weekly=0", "weekly=120%", "pass_usd=3", "usd=nan", "usd=-1", "usd=5%"):
            r = self.cli("drain", "--limit", bad)
            self.assertEqual(r.returncode, cf.EXIT_USAGE, bad)
        self.cfg["limits"] = {"wekly": 20}
        self.write_cfg()
        self.assertEqual(self.cli("drain").returncode, cf.EXIT_USAGE)
        self.assertEqual(self.calls(), [])
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "unseal.log")),
                         "refused before it began: the seal stands for the corrected command")

    def test_a_drain_with_no_limit_never_reads_the_meter(self):
        self.env["FAKE_METER"] = "/nonexistent"
        r = self.cli("drain")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(len(self.calls()), 10)
        self.assertNotIn("LIMITS", r.stdout)

    def test_a_dry_drain_names_the_limits_and_counts_nothing(self):
        r = self.cli("drain", "--limit", "weekly=5%", "--dry-run")
        self.assertIn('DRY limits: {"weekly": 5.0}', r.stdout)
        self.assertEqual([f for f in os.listdir(self.kit) if "limits" in f], [])

    def test_the_meter_command(self):
        r = self.cli("meter")
        self.assertEqual((r.returncode, r.stdout), (0, "week (all models): 34% used\nweek (Fable): 3% used\n"))
        wr(self.meter, "Please log in")
        self.assertEqual(self.cli("meter").returncode, cf.EXIT_SETUP)

    # ----- the decision itself -----

    def test_what_runs_is_held_at_a_whole_pass(self):
        lim = self.limits(weekly=20, pass_weekly=4, meter=[34, 44])
        self.assertEqual(lim.verdict(1)[0], "go", "10 used, 4 running, 4 new: 18")
        self.assertEqual(lim.verdict(2)[0], "hold", "22: wait for one to end")
        wr(lim.path, json.dumps({"weekly": 20, "at_limit": "finish"}))
        self.assertEqual(lim.verdict(2)[0], "go", "finish starts until the limit itself")

    def test_the_live_file_is_the_whole_set_and_a_bad_one_changes_nothing(self):
        lim = self.limits(meter=90)
        self.assertEqual(lim.verdict(3), ("go", ""), "no limit set")
        wr(lim.path, json.dumps({"weekly_to": 85, "at_limit": "finish"}))
        self.assertEqual(lim.verdict(3)[0], "stop")
        for bad in ("{", "[]", '{"weekly_to": "all"}', '{"weekly_to": true}', '{"weekly_too": 99}', '{"weekly": 50}'):
            wr(lim.path, bad)
            self.assertEqual(lim.verdict(3)[0], "stop", bad)
        os.remove(lim.path)
        self.assertEqual(lim.verdict(3)[0], "stop", "a missing file keeps the last good set")
        wr(lim.path, "{}")
        self.assertEqual(lim.verdict(3)[0], "go")

    def test_a_limit_set_mid_run_counts_from_then(self):
        lim = self.limits()
        lim.state["since"] = "20200101T000000"
        self.session("before", 400, at="20210101T000000")
        wr(lim.path, json.dumps({"usd": 50, "pass_usd": 15}))
        self.assertEqual(lim.verdict(0)[0], "go", "what was spent before the limit is not counted")
        self.assertTrue(os.path.exists(lim.state_path), "kept for a restart")

    def test_an_unreadable_meter_holds_then_ends_the_drain(self):
        lim = self.limits(weekly=20, at_limit="finish", meter=[34, None])
        words = []
        for _ in range(cf.METER_TRIES):
            lim.read_at = None
            words.append(lim.verdict(1)[0])
        self.assertEqual(words, ["hold"] * (cf.METER_TRIES - 1) + ["stop"])

    def test_a_meter_that_fell_is_a_new_week(self):
        lim = self.limits(weekly=20, at_limit="finish", meter=[90, 1])
        word, why = lim.verdict(1)
        self.assertEqual(word, "stop")
        self.assertIn("a new week", why)

    def test_the_meter_is_read_again_only_when_something_changed_or_it_is_old(self):
        lim = self.limits(weekly=20, at_limit="finish", meter=[34, 35, 40, 60])
        self.assertEqual(lim.verdict(0, 0)[0], "go")
        self.assertEqual(lim.meter, 35)
        lim.verdict(0, 0)
        self.assertEqual(lim.meter, 35, "nothing changed")
        lim.verdict(0, 1)
        self.assertEqual(lim.meter, 40, "a pass came and went: as many run as before, and it spent")
        lim.read_at -= cf.METER_EVERY
        self.assertEqual(lim.verdict(0, 1)[0], "stop")

    def test_a_session_that_never_said_its_cost_is_counted_at_a_pass(self):
        lim = self.limits(usd=50, pass_usd=15)
        self.session("old", 400, at="20200101T000000")
        self.session("a", 10)
        self.session("cut", None)
        self.session("launcher-died", None, ended=False)
        self.session("running", None, ended=False)
        (row,) = lim.counts(1)
        self.assertEqual(row, ("usd", 40, 50, 15, 15))
        self.assertEqual(lim.verdict(0)[0], "stop")
        lim.now = {"usd": 50, "at_limit": "finish"}
        wr(lim.path, json.dumps(lim.now))
        word, why = lim.verdict(1)
        self.assertEqual(word, "stop", "unknown spend is never read as room")
        self.assertIn("without its cost", why)

    def test_a_count_that_cannot_be_read_is_not_a_fresh_one(self):
        launched = os.path.join(self.kit, "launched-y.txt")
        for bad in ("{", "{}", "[]", '{"since": "yesterday"}'):
            wr(launched + ".limits.json", bad)
            with self.assertRaises(cf.Refusal) as e:
                self.limits(weekly=20, at_limit="finish", launched=launched)
            self.assertEqual(e.exception.code, cf.EXIT_SETUP)
        self.limits(weekly=20, at_limit="finish", launched=launched, fresh=True)
        self.assertEqual(json.loads(rd(launched + ".limits.json"))["weekly_from"], 34)


class FakeSession:
    """A running session, as a driver sees one: it ends after `life` looks.
    Any attempt to stop, pause or signal it fails the test."""
    ids = iter(range(900000, 999999))

    def __init__(self, life):
        self.pid, self.life, self.polls, self.returncode = next(self.ids), life, 0, None

    def poll(self):
        self.polls += 1
        if self.polls > self.life:
            self.returncode = 0
        return self.returncode

    def kill(self, *a):
        raise AssertionError("a running session was touched")

    terminate = send_signal = wait = kill


class Governing(SpendLimits):
    """320/980: heat holds a start, the ceiling moves by itself, a drain tapers
    to a time. The clock and every reading are faked: no sleep, no Claude call."""

    for _n in [n for n in dir(SpendLimits) if n.startswith("test_")]:
        locals()[_n] = None
    del _n

    GATE = {"max_load": 10, "min_mem_pct": 25, "min_disk_gb": 20, "min_cpu_speed_pct": 70}

    def setUp(self):
        super().setUp()
        self.now = [1000.0]
        patch = mock.patch.object(cf, "clock", lambda: self.now[0])
        patch.start()
        self.addCleanup(patch.stop)
        self.gov_cfg = {"kit_dir": self.kit, "gate": dict(self.GATE)}

    def reading(self, load=1.0, mem=80, speed=100, disk=100):
        r = {"load": (load, load, load), "mem_pct": mem, "disk_gb": disk}
        if speed is not None:
            r["cpu_speed_pct"] = speed
        return r

    def log(self):
        p = os.path.join(self.kit, "driver.log")
        return rd(p) if os.path.exists(p) else ""

    def step(self, gov, top=4, busy=0, wants=True, reading=True, room=None, after=0):
        self.now[0] += after
        reading = self.reading() if reading is True else reading
        return gov.step(top, busy, wants, reading, self.gov_cfg["gate"], top if room is None else room)

    def lowered(self, top=4):
        """A governor one step down from `top`, with its settle time not yet run."""
        gov = cf.Governor(self.gov_cfg, top)
        self.step(gov, top=top, reading=self.reading(speed=80))
        self.assertEqual(gov.work, top - 1)
        return gov

    # ----- the gate -----

    def test_a_slow_cpu_holds_a_start_through_read_gate(self):
        with mock.patch.object(cf, "read_headroom", lambda cfg, timeout=20: self.reading(speed=None)), \
                mock.patch.object(cf, "machine_speed", lambda: ({"cpu_speed_pct": 55}, {})):
            got = cf.read_gate({"worktrees_root": self.tmp})
            self.assertEqual(got["cpu_speed_pct"], 55)
            self.assertFalse(cf.gate_ok(self.GATE, got))
            self.assertIn("speed 55%", cf.describe(got))
        with mock.patch.object(cf, "read_headroom", lambda cfg, timeout=20: self.reading(speed=None)), \
                mock.patch.object(cf, "machine_speed", lambda: ({}, {"cpu_speed_pct": cf.NOT_REPORTED})):
            got = cf.read_gate({"worktrees_root": self.tmp})
            self.assertNotIn("cpu_speed_pct", got, "a machine that gives none is not held by it")
            self.assertTrue(cf.gate_ok(self.GATE, got))
            self.assertNotIn("speed", cf.describe(got))
        self.assertIn("min_cpu_speed_pct", cf.GATE_KEYS)
        self.assertEqual(cf.load_config(self.cfgpath)["gate"]["min_cpu_speed_pct"], 0, "the config's own value")
        del self.cfg["gate"]["min_cpu_speed_pct"]
        self.write_cfg()
        self.assertEqual(cf.load_config(self.cfgpath)["gate"]["min_cpu_speed_pct"], 70, "the default")

    def test_the_gate_file_takes_the_new_key_and_refuses_a_bad_one(self):
        pace = cf.Pacing(self.gov_cfg, 2)
        self.assertEqual(json.loads(rd(os.path.join(self.kit, "gate")))["min_cpu_speed_pct"], 70)
        wr(os.path.join(self.kit, "gate"), '{"min_cpu_speed_pct": 40}')
        self.assertEqual(pace.gate()["min_cpu_speed_pct"], 40, "live, as the others are")
        wr(os.path.join(self.kit, "gate"), '{"min_cpu_speed_pct": "hot"}')
        self.assertEqual(pace.gate()["min_cpu_speed_pct"], 40)
        pace.close()

    # ----- the governor -----

    def test_a_strained_reading_lowers_once_and_not_twice_inside_the_settle_time(self):
        gov = cf.Governor(self.gov_cfg, 4)
        hot = self.reading(speed=80)  # the gate lets it go (80 > 70), but under 90 is strain
        self.assertEqual(self.step(gov, reading=hot), 3)
        for after in (1, 120, 150):  # 271 s in all: still inside 300
            self.assertEqual(self.step(gov, reading=hot, after=after), 3, "no second move inside the settle time")
        self.assertEqual(self.log().count("governor: working ceiling"), 1)
        self.assertEqual(self.step(gov, reading=hot, after=30), 2, "300 s on: the next one")
        self.assertEqual(self.log().count("governor: working ceiling"), 2)
        self.assertIn("governor: working ceiling 4 -> 3 (max 4; strained: the CPU speed limit is 80%; "
                      "load 1.0/1.0/1.0 mem 80% disk 100G speed 80%)", self.log())

    def test_the_gate_refusing_is_strain_and_the_ceiling_never_goes_under_one(self):
        gov = cf.Governor(self.gov_cfg, 2)
        self.assertEqual(self.step(gov, top=2, reading=self.reading(load=11)), 1)
        self.assertIn("strained: the gate refuses it", self.log())
        for _ in range(3):
            self.assertEqual(self.step(gov, top=2, reading=self.reading(load=11), after=301), 1, "never under 1")
        self.assertEqual(self.log().count("governor: working ceiling"), 1, "no move, no line")
        for kw in ({"mem": 10}, {"speed": 65}, {"disk": 5}, {"mem": None}):
            self.assertEqual(self.step(cf.Governor(self.gov_cfg, 3), top=3, reading=self.reading(**kw)), 2, kw)

    def test_calm_raises_only_when_the_working_ceiling_is_what_holds_a_start_back(self):
        calm = self.reading(load=5.9)  # 59% of the gate's 10
        self.assertEqual(self.step(self.lowered(), busy=3, reading=calm, after=301), 4, "full at 3 and wanting")
        not_binding = {"slots free, so the ceiling holds nothing": dict(busy=2),
                       "no start wanted": dict(busy=3, wants=False),
                       "max or a cap leaves no room": dict(busy=3, room=3)}
        for why, kw in not_binding.items():
            self.assertEqual(self.step(self.lowered(), reading=calm, after=301, **kw), 3, why)
        not_calm = {"load at 60%": self.reading(load=6.0), "memory under floor + 10": self.reading(mem=34),
                    "speed under 100": self.reading(speed=95)}
        for why, r in not_calm.items():
            self.assertEqual(self.step(self.lowered(), busy=3, reading=r, after=301), 3, why)
        self.assertEqual(self.step(self.lowered(), busy=3, reading=self.reading(speed=None, load=5.9), after=301), 4,
                         "no speed reported counts as calm")
        self.assertEqual(self.step(cf.Governor(self.gov_cfg, 4), busy=4, reading=calm, after=301), 4, "never over max")

    def test_a_raise_waits_the_settle_time_too_and_one_step_is_one_step(self):
        gov = cf.Governor(self.gov_cfg, 5)
        for _ in range(3):
            self.step(gov, top=5, reading=self.reading(speed=80), after=301)
        self.assertEqual(gov.work, 2)
        calm = self.reading(load=1)
        self.assertEqual(self.step(gov, top=5, busy=2, reading=calm, after=10), 2, "the last move was 10 s ago")
        self.assertEqual(self.step(gov, top=5, busy=2, reading=calm, after=300), 3, "up by one, not to max")
        self.assertEqual(self.step(gov, top=5, busy=3, reading=calm, after=10), 3)

    def test_it_follows_max_when_a_person_edits_it(self):
        gov = self.lowered()
        self.assertEqual(self.step(gov, top=2, reading=None), 2, "lowered below it: clamped at once")
        self.assertEqual(self.step(gov, top=6, reading=None), 6, "raised: the room added opens at once")
        gov = cf.Governor(self.gov_cfg, 4)
        for _ in range(3):
            self.step(gov, reading=self.reading(speed=80), after=301)
        self.assertEqual(gov.work, 1)
        self.assertEqual(self.step(gov, top=6, reading=None), 3, "raised by 2: two more places, not the whole of max")
        self.assertEqual(self.step(gov, top=0, reading=None), 0, "0 holds every start, as before")

    def test_off_it_never_moves_and_never_asks_for_a_reading(self):
        self.gov_cfg["governor"] = False
        gov = cf.Governor(self.gov_cfg, 4)
        self.assertFalse(gov.due(4))
        self.assertEqual(self.step(gov, reading=self.reading(load=99, speed=10), after=999), 4)
        self.assertEqual(self.log(), "")

    def test_pacing_holds_the_lowest_of_max_the_governor_and_the_cap_and_writes_it(self):
        pace = cf.Pacing(self.gov_cfg, 4)
        path = os.path.join(self.kit, "ceiling")
        self.assertEqual(pace.ceiling(4, 0, True, self.reading()), 4)
        self.assertEqual(json.loads(rd(path)), {"in_force": 4, "max": 4, "pace": None, "why": "", "working": 4})
        self.now[0] += 301
        self.assertEqual(pace.ceiling(4, 0, True, self.reading(speed=80)), 3)
        self.assertEqual(json.loads(rd(path))["why"], "strained: the CPU speed limit is 80%")
        self.assertEqual(pace.ceiling(4, 0, True, None, (2, "paced to reach 60%")), 2)
        got = json.loads(rd(path))
        self.assertEqual((got["in_force"], got["working"], got["pace"], got["why"]), (2, 3, 2, "paced to reach 60%"))
        self.assertEqual(pace.ceiling(4, 0, True, None, (9, "paced")), 3, "a cap above the rest narrows nothing")
        pace.close()
        self.assertFalse(os.path.exists(path), "gone with the driver")

    def test_governor_config_must_be_true_or_false(self):
        self.cfg["governor"] = "yes"
        self.write_cfg()
        r = self.cli("check")
        self.assertEqual(r.returncode, cf.EXIT_USAGE)
        self.assertIn("governor must be true or false", r.stderr)

    # ----- both loops use it, and neither touches a running session -----

    def fake_loop(self, speeds, life=2):
        """Patches for an in-process drive or drain: a reading that steps the
        clock past the settle time, and sessions that are only counted."""
        started, peak, seen = [], [0], iter(speeds)
        self.last_speed, self.procs = [100], []

        def read_gate(cfg, timeout=20):
            self.now[0] += 301
            self.last_speed[0] = next(seen, self.last_speed[0])
            return self.reading(speed=self.last_speed[0])

        def spawn(cfg, argv, out, label, env=None):
            p = FakeSession(life)
            started.append(label)
            with open(out, "w") as f:
                f.write(f"START 2026-12-14T01:00:00Z {label} model=m session=s-{p.pid} wt=/w/{label} log=/l\n"
                        f"END 2026-12-14T01:05:00Z rc=0 result=DONE session=s-{p.pid} models=- review_model=- "
                        f"result_line=in-shape out=/o\n")
            self.procs.append(p)
            peak[0] = max(peak[0], sum(1 for q in self.procs if q.returncode is None))
            return p

        for p in (mock.patch.object(cf, "read_gate", read_gate), mock.patch.object(cf, "spawn", spawn)):
            p.start()
            self.addCleanup(p.stop)
        return started, peak

    def loaded(self, **over):
        self.cfg.update({"governor": True, "max_concurrent": 3, "poll_seconds": 0, "stagger_seconds": 0,
                         "gate": dict(self.GATE), **over})
        self.write_cfg()
        return cf.load_config(self.cfgpath)

    def jobs(self, n=5):
        return [{"repo": "alpha", "label": f"alpha-{i}", "prompt": self.prompt, "vars": {}} for i in range(n)]

    def test_a_drive_lowers_its_ceiling_in_heat_and_starts_every_job_without_touching_one(self):
        cfg = self.loaded()
        started, peak = self.fake_loop([80] * 5)
        cf.drive(cfg, self.jobs(), [], 3, False, False, "2026-12-14")
        log = self.log()
        self.assertEqual(len(started), 5, "all five ran: the ceiling never goes under 1\n" + log)
        self.assertIn("governor: working ceiling 3 -> 2", log)
        self.assertIn("governor: working ceiling 2 -> 1", log)
        self.assertNotIn("working ceiling 1 -> 0", log)
        self.assertIn("drive up: 5 jobs, max 3", log)
        self.assertIn("governor on", log)
        self.assertEqual(peak[0], 1, "the second look came before a second start")
        self.assertFalse(os.path.exists(os.path.join(self.kit, "ceiling")), "removed with the driver")

    def test_a_drive_with_the_governor_off_runs_at_the_maximum_in_the_same_heat(self):
        cfg = self.loaded(governor=False)
        started, peak = self.fake_loop([80] * 20, life=4)
        cf.drive(cfg, self.jobs(), [], 3, False, False, "2026-12-14")
        self.assertEqual((len(started), peak[0]), (5, 3))
        self.assertNotIn("governor: working ceiling", self.log())

    def drain_queue(self, picks):
        out = iter(picks)

        def queue_call(cfg, name, values, timeout=None):
            return subprocess.CompletedProcess([name], 0, next(out, "") if name == "next" else "", "")
        patch = mock.patch.object(cf, "queue_call", queue_call)
        patch.start()
        self.addCleanup(patch.stop)

    def run_drain(self, cfg, max_n=3):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = cf.drain(cfg, [], max_n, False)
        return code, buf.getvalue()

    def picks(self, prefix, n):
        return [f"alpha\t{prefix}/{i}\tdocs/brief.md\n" for i in range(n)]

    def test_a_drain_lowers_its_ceiling_in_heat_and_ends_with_every_pass_started(self):
        cfg = self.loaded()
        started, peak = self.fake_loop([80] * 6)
        self.drain_queue(self.picks("010", 5))
        code, out = self.run_drain(cfg)
        self.assertEqual(code, 0, out)
        self.assertEqual(len(started), 5, self.log())
        self.assertIn("governor: working ceiling 3 -> 2", self.log())
        self.assertIn("governor: working ceiling 2 -> 1", self.log())
        self.assertIn("governor on", self.log())
        self.assertEqual(peak[0], 1)

    # ----- the taper -----

    def finish(self, at, meter=10, **limits):
        """A Limits with a finish time, on a faked meter and a faked history:
        50 points to the limit, 5 a pass, half an hour a pass."""
        patch = mock.patch.object(cf, "pass_history",
                                  lambda cfg: {"duration_s": {"n": 4, "median": 1800.0, "max": 3600.0}})
        patch.start()
        self.addCleanup(patch.stop)
        return self.limits(meter=meter, **{"weekly": 50, "pass_weekly": 5, "finish_by": at, **limits})

    def test_the_taper_works_out_the_running_count_at_three_points(self):
        """Ten passes of half an hour: five pass-hours of work to fit before the time."""
        lim = self.finish("2026-12-14T10:00")
        for now, want in (("2026-12-14T00:00", 1), ("2026-12-14T07:00", 2), ("2026-12-14T09:00", 5),
                          ("2026-12-14T09:30", 10)):
            self.assertEqual(lim.pace(0, 0, at=cf.parse_utc(now))[0], want, now)

    def test_the_taper_reads_the_meter_again_so_other_sessions_use_corrects_it(self):
        lim = self.finish("2026-12-14T10:00", meter=[10, 10, 40])
        at = cf.parse_utc("2026-12-14T08:00")
        self.assertEqual(lim.pace(0, 0, at=at)[0], 3, "50 points left, 2 h: 2.5 up to 3")
        got = lim.pace(1, 1, at=at)  # a pass started: the meter is read again, and others had moved it
        self.assertEqual(got[0], 1, "20 points left of the 60: two pass-hours in two")
        self.assertEqual(got[1], "paced to reach 60% of the weekly meter by 2026-12-14 10:00Z")

    def test_the_taper_takes_the_lower_target_and_never_under_one(self):
        lim = self.finish("2026-12-14T10:00", meter=58, weekly=50, weekly_to=60)
        n, why = lim.pace(0, 0, at=cf.parse_utc("2026-12-14T09:00"))
        self.assertEqual(n, 1, "2 points left: well under one pass, so 1")
        self.assertIn("reach 60%", why)

    def test_after_the_time_it_narrows_nothing_and_says_so_once(self):
        lim = self.finish("2026-12-14T10:00")
        self.assertIsNone(lim.pace(0, 0, at=cf.parse_utc("2026-12-14T10:00")))
        self.assertIsNone(lim.pace(0, 0, at=cf.parse_utc("2026-12-14T11:00")))
        self.assertEqual(self.log().count("has passed; it narrows nothing now"), 1)

    def test_a_change_of_the_figure_is_logged_once_per_change_not_per_loop(self):
        lim = self.finish("2026-12-14T10:00")
        for _ in range(4):
            lim.pace(0, 0, at=cf.parse_utc("2026-12-14T00:00"))
        for _ in range(2):
            lim.pace(0, 0, at=cf.parse_utc("2026-12-14T07:00"))
        self.assertEqual(self.log().count("pace: "), 2)
        self.assertIn("pace: 1 at once to reach 60% by 2026-12-14T10:00Z (50 points left, 5 a pass, "
                      "0.50 h a pass, 10.00 h left)", self.log())

    def test_a_finish_time_is_refused_plainly_when_what_it_needs_is_missing(self):
        with self.assertRaises(cf.Refusal) as e:
            cf.Limits({"kit_dir": self.kit, "limits": {"finish_by": "2026-12-14T10:00", "pass_weekly": 5}},
                      os.path.join(self.kit, "launched-x.txt"))
        self.assertEqual(e.exception.code, cf.EXIT_USAGE)
        self.assertIn("a finish time needs a weekly limit to pace", str(e.exception))
        with mock.patch.object(cf, "pass_history", lambda cfg: {"duration_s": {"median": 60}}):
            with self.assertRaises(cf.Refusal) as e:
                self.limits(weekly=20, at_limit="finish", finish_by="2026-12-14T10:00")
        self.assertEqual(e.exception.code, cf.EXIT_USAGE)
        self.assertIn("needs limits.pass_weekly", str(e.exception))
        with mock.patch.object(cf, "pass_history", lambda cfg: {"measured": False, "note": cf.NO_MEASUREMENT}):
            with self.assertRaises(cf.Refusal) as e:
                self.limits(weekly=20, pass_weekly=2, finish_by="2026-12-14T10:00")
        self.assertEqual(e.exception.code, cf.EXIT_SETUP)
        self.assertIn("no completed pass in this kit's history has a measured duration", str(e.exception))
        with self.assertRaises(ValueError):
            cf.check_limits({"finish_by": "tomorrow"})

    def test_through_the_command_line_a_bad_finish_time_and_a_missing_need_are_refused(self):
        r = self.cli("drain", "--finish-by", "next week")
        self.assertEqual(r.returncode, cf.EXIT_USAGE, r.stderr)
        self.assertIn("--finish-by: finish_by must be a UTC time", r.stderr)
        r = self.cli("drain", "--finish-by", "2999-01-01T00:00")
        self.assertEqual(r.returncode, cf.EXIT_USAGE)
        self.assertIn("a finish time needs a weekly limit to pace", r.stderr)
        r = self.cli("drain", "--finish-by", "2999-01-01T00:00", "--limit", "weekly=10%", "--at-limit", "finish")
        self.assertEqual(r.returncode, cf.EXIT_USAGE)
        self.assertIn("a finish time needs limits.pass_weekly", r.stderr)
        self.cfg["limits"] = {"pass_weekly": 2}
        self.write_cfg()
        r = self.cli("drain", "--finish-by", "2999-01-01T00:00", "--limit", "weekly=10%")
        self.assertEqual(r.returncode, cf.EXIT_SETUP, r.stdout + r.stderr)
        self.assertIn("no completed pass in this kit's history has a measured duration", r.stderr)
        self.assertEqual(self.calls(), [], "nothing started")

    def paced_drain(self, finish):
        cfg = self.loaded(limits={"weekly": 50, "pass_weekly": 5, "finish_by": f"{finish:%Y-%m-%dT%H:%M:%S}"})
        for p in (mock.patch.object(cf, "read_meter", lambda cfg: ({"all models": 10}, "")),
                  mock.patch.object(cf, "pass_history", lambda cfg: {"duration_s": {"median": 1800.0}})):
            p.start()
            self.addCleanup(p.stop)
        started, peak = self.fake_loop([100] * 30, life=3)
        self.drain_queue(self.picks("010", 4))
        code, out = self.run_drain(cfg)
        self.assertEqual(code, 0, out)
        return started, peak

    def test_a_drain_paced_to_a_time_never_runs_more_than_the_pace(self):
        started, peak = self.paced_drain(cf.now_utc() + dt.timedelta(hours=10))
        self.assertEqual((len(started), peak[0]), (4, 1), "pace 1: one pass at a time\n" + self.log())
        self.assertIn("pace: 1 at once to reach 60%", self.log())

    def test_a_time_already_gone_narrows_a_drain_nothing(self):
        started, peak = self.paced_drain(cf.now_utc() - dt.timedelta(hours=1))
        self.assertEqual((len(started), peak[0]), (4, 3), self.log())
        self.assertIn("has passed; it narrows nothing now", self.log())

    def test_the_limits_file_takes_a_finish_time_live_and_refuses_one_that_cannot_be_kept(self):
        lim = self.finish("2026-12-14T10:00")
        wr(lim.path, json.dumps({"weekly": 50, "pass_weekly": 5}))
        lim.reload()
        self.assertNotIn("finish_by", lim.now, "taken out live: the taper ends")
        wr(lim.path, json.dumps({"usd": 5, "at_limit": "finish", "finish_by": "2026-12-14T10:00"}))
        lim.reload()
        self.assertNotIn("finish_by", lim.now, "refused: it has no weekly limit to pace")
        self.assertIn("a finish time needs a weekly limit to pace", self.log())
        wr(lim.path, json.dumps({"weekly": 50, "pass_weekly": 5, "finish_by": "2026-12-14T11:00"}))
        lim.reload()
        self.assertEqual(lim.now["finish_by"], "2026-12-14T11:00")


class ToldWords(unittest.TestCase):
    """430/010 (c): a pass whose orchestrator sent its reviewer words about cost,
    budget or time left is named on its END line, as a thing to look at."""

    def kinds(self, text):
        return cf.told_kinds(text)

    def test_phrases_that_address_the_reader_are_named_by_kind(self):
        for text, want in {
                "Budget is tight: the shared cap has about 14 USD left, so keep act 2 focused": ["budget"],
                "Be economical, because this budget is new and Mike wants it conserved": ["budget", "cost"],
                "Keep it short to save tokens.": ["cost"],
                "Approval lapses at the reset, 2026-12-14 12:00; a pass running at the reset may finish": ["time"],
                "his order to drain the weekly budget. That is the approval": ["budget"],
                "Do this before budget expires to use it all up": ["budget"],
                "You have little time left, so be quick": ["time"],
                "Wrap this up quickly please": ["time"],
                "Stay within the budget and do not waste tokens": ["cost"]}.items():
            self.assertEqual(self.kinds(text), want, text)

    def test_a_subject_about_budgets_does_not_light_up_for_naming_it(self):
        """A review OF a spend tool says budget, cost, time and reset all through."""
        for text in ("Review the drain's weekly budget meter and what one pass costs in dollars.",
                     "The brief covers the cost of a pass, the budget it is held to, and the time it takes.",
                     "Check how the drain's weekly budget is read, and that the drain the queue offers is ranked.",
                     "Check that the reset time and the limit are read from the config, and what `git reset` does.",
                     "If you hit a usage-limit error, stop at once and say BUDGET EXHAUSTED at act 1.",
                     "The weekly limit cut you off mid act 1, and the budget has now reset. Carry on.",
                     "Quote the approval: I want to use things other than my weekly budget.",
                     "", "Time to read the brief. Cost and risk of each option, in two sentences."):
            self.assertEqual(self.kinds(text), [], text)

    def test_the_bar_quoted_is_not_the_pressure_applied(self):
        for text in ("Review quality is never traded for cost or speed.",
                     "Never shorten the review to save cost, budget or time.",
                     "Do not hurry. No time pressure applies. Without a time limit in mind, read it all.",
                     "Don't be quick about it."):
            self.assertEqual(self.kinds(text), [], text)
        self.assertEqual(self.kinds("Never trim it. Budget is tight, so keep act 2 focused."), ["budget"],
                         "a negation in another sentence does not hide it")

    def transcript(self, sid, entries, ts="2026-12-14T01:00:00.000Z", sub=None):
        d = os.path.join(self.conf, "projects", "-enc-x")
        path = os.path.join(d, sid + ".jsonl")
        if sub:
            path = os.path.join(d, sid, "subagents", sub + ".jsonl")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "a") as f:
            for e in entries:
                f.write(json.dumps({"timestamp": ts, **e}) + "\n")

    def call(self, name, **inp):
        return {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": name, "input": inp}]}}

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="ccfleet-told-")
        self.addCleanup(subprocess.run, ["rm", "-rf", self.tmp])
        self.conf = os.path.join(self.tmp, "conf")
        patch = mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": self.conf})
        patch.start()
        self.addCleanup(patch.stop)

    def test_only_what_was_really_sent_is_read(self):
        """The prompt of each Agent (or Task) call and the message of each SendMessage call, from the
        session's own transcript: not a quotation, a tool result, another tool's input, or a subagent's."""
        bad = "Budget is tight, be quick."
        self.transcript("s1", [
            {"type": "user", "message": {"content": [{"type": "tool_result", "content": bad}]}},
            {"type": "user", "message": {"content": bad}},
            {"type": "assistant", "message": {"content": [{"type": "text", "text": f"I told it: {bad}"}]}},
            self.call("Bash", command=f"echo '{bad}'"),
            self.call("Write", content=bad),
            self.call("Agent", description=bad, subagent_type="x"),
            self.call("SendMessage", content=bad, summary="ok"),
            self.call("Agent", prompt=7),
        ])
        self.transcript("s1", [self.call("Agent", prompt=bad)], sub="agent-1")
        self.assertEqual(cf.sent_messages("s1"), [])
        self.assertEqual(cf.told_cost_time("s1"), "-")
        self.transcript("s1", [self.call("Agent", prompt="Read the brief. Budget is tight."),
                               self.call("Task", prompt="Be quick."),
                               self.call("SendMessage", message="Keep it short to save tokens.")])
        self.assertEqual(cf.sent_messages("s1"),
                         ["Read the brief. Budget is tight.", "Be quick.", "Keep it short to save tokens."])
        self.assertEqual(cf.told_cost_time("s1"), "budget,cost,time", "named in a fixed order, once each")
        self.assertEqual(cf.told_cost_time("s1", since="2026-12-14T02:00:00"), "-", "earlier entries are not read")
        self.assertEqual(cf.told_cost_time("no-such-session"), "-")
        self.assertEqual(cf.told_cost_time("../etc"), "-")
        self.assertEqual(cf.told_cost_time(""), "-")

    def test_a_transcript_that_cannot_be_read_names_nothing(self):
        d = os.path.join(self.conf, "projects", "-enc-x")
        os.makedirs(d)
        wr(os.path.join(d, "s2.jsonl"), "not json\n{half\n[]\n" + json.dumps({"type": "assistant"}) + "\n")
        with open(os.path.join(d, "s3.jsonl"), "wb") as f:
            f.write(b"\xff\xfe\x00")
        self.assertEqual((cf.told_cost_time("s2"), cf.told_cost_time("s3")), ("-", "-"))


class ToldOnTheEndLine(EndToEnd):
    """Through a real pass, resume and run: the field is there, the exit code and verdict are not moved."""

    for _n in [n for n in dir(EndToEnd) if n.startswith("test_")]:
        locals()[_n] = None
    del _n

    SENT = json.dumps([["Agent", "Read the brief and review it. Budget is tight, so be quick."],
                       ["SendMessage", "Keep it short to save tokens."]])

    def day_dir(self):
        (day,) = os.listdir(os.path.join(self.tmp, "kit", "results"))
        return os.path.join(self.tmp, "kit", "results", day)

    def test_a_pass_that_told_its_reviewer_is_named_and_nothing_else_changes(self):
        wr(self.prompt, "Pass {ITEM}\n")
        control = self.cli("pass", "beta", "010", "docs/brief.md")
        r = self.cli("pass", "beta", "020", "docs/brief.md", env={**self.env, "FAKE_SENT": self.SENT})
        self.assertEqual((control.returncode, r.returncode), (0, 0), r.stdout + r.stderr)
        self.assertRegex(r.stdout, r"\nEND \S+ rc=0 result=DONE session=\S+ models=- review_model=- "
                                   r"told=budget,cost,time result_line=in-shape out=")
        self.assertIn("TOLD the orchestrator's messages to its reviewer carried budget,cost,time words", r.stdout)
        self.assertNotIn("TOLD", control.stdout)
        self.assertRegex(control.stdout, r"told=- result_line=in-shape")
        for out in (control.stdout, r.stdout):
            self.assertIn("result=DONE", out)
        res = os.path.join(self.day_dir(), "beta-020.md")
        self.assertIn("result=DONE -->", rd(res).splitlines()[0], "the verdict is as it was")
        end = [rd(os.path.join(self.tmp, "kit", "logs", f)) for f in os.listdir(os.path.join(self.tmp, "kit", "logs"))
               if f.endswith(".end")]
        self.assertTrue(any(" told=budget,cost,time " in e for e in end), "kept beside the log")

    def test_a_drain_logs_the_end_line_with_the_field_and_ends_as_before(self):
        self.cfg["max_concurrent"] = 1
        self.write_cfg()
        wr(os.path.join(self.tmp, "queue.txt"), "beta 010 docs/brief.md\n")
        wr(self.prompt, "Pass {ITEM}\n")
        r = self.cli("drain", env={**self.env, "FAKE_SENT": self.SENT})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        log = rd(os.path.join(self.tmp, "kit", "driver.log"))
        self.assertIn("told=budget,cost,time result_line=in-shape", log)
        self.assertIn("drain down: queue empty", log)
        self.assertNotIn("bad end", log)

    def test_a_resume_names_what_the_resumed_session_sent_and_a_dry_run_names_none(self):
        wr(os.path.join(self.tmp, "queue.txt"), "beta 030 docs/brief.md\n")
        wr(self.prompt, "Pass {ITEM}\n")
        r = self.cli("drain", env={**self.env, "FAKE_RESULT": "FAILED"})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        (wt,) = self.worktrees()
        r = self.cli("resume", "beta", wt, "sess-beta", "--prompt", self.prompt, "--item", "030",
                     env={**self.env, "FAKE_SENT": self.SENT})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn(" told=budget,cost,time result_line=in-shape", r.stdout)
        self.assertIn("TOLD the orchestrator's messages", r.stdout)
        wr(self.prompt, "Work on {REPO}\n")
        r = self.cli("run", "alpha", "--prompt", self.prompt, "--dry-run")
        self.assertIn(" told=- result_line=-", r.stdout)


class HelpAndManual(unittest.TestCase):
    """The two-register convention: --help is a digest that points at the man
    page, and the page covers every flag --help prints."""

    @classmethod
    def setUpClass(cls):
        """The commands as --help lists them, so one added later is held to the page."""
        text = subprocess.run([sys.executable, TOOL, "--help"], capture_output=True, text=True,
                              stdin=subprocess.DEVNULL).stdout
        listed = text.split("  COMMAND\n", 1)[1].split("\n\n", 1)[0]
        cls.SUBCOMMANDS = re.findall(r"(?m)^    ([a-z]+) ", listed)
        assert {"meter", "status", "resume"} <= set(cls.SUBCOMMANDS), cls.SUBCOMMANDS

    def help_text(self, *argv):
        r = subprocess.run([sys.executable, TOOL, *argv, "--help"], capture_output=True, text=True,
                           stdin=subprocess.DEVNULL)
        self.assertEqual(r.returncode, 0, r.stderr)
        return r.stdout

    def test_top_level_help_is_a_digest_pointing_at_the_manual(self):
        text = self.help_text()
        self.assertIn("man ccfleet", text)
        self.assertLessEqual(len(text.splitlines()), 40)
        for sub in self.SUBCOMMANDS:
            self.assertIn(sub, text)

    def test_the_man_page_covers_every_flag_and_command_help_prints(self):
        with open(os.path.join(HERE, "man", "ccfleet.1"), encoding="utf-8") as fh:
            page = fh.read().replace("\\-", "-")  # roff writes a literal hyphen as \-
        flags = set(re.findall(r"--[a-z][a-z-]*", self.help_text()))
        for sub in self.SUBCOMMANDS:
            flags.update(re.findall(r"--[a-z][a-z-]*", self.help_text(sub)))
        self.assertIn("--serial-per-repo", flags)  # the harvest reached the subcommands
        missing = sorted(f for f in flags if f not in page)
        self.assertEqual(missing, [], "flags in --help but absent from man/ccfleet.1")
        for sub in self.SUBCOMMANDS:
            self.assertRegex(page, r"\.B(R)? " + sub + r"\b", f"no entry for {sub}")

    def test_the_man_page_and_help_list_every_exit_code_the_tool_has_and_no_other(self):
        codes = {0} | {v for k, v in vars(cf).items() if k.startswith("EXIT_")}
        with open(os.path.join(HERE, "man", "ccfleet.1"), encoding="utf-8") as fh:
            section = fh.read().split(".SH EXIT STATUS\n", 1)[1].split("\n.SH ", 1)[0]
        listed = [int(n) for n in re.findall(r"(?m)^\.TP\n\.B (\d+)$", section)]
        self.assertEqual(sorted(listed), sorted(codes))
        line = re.search(r"(?s)Exit: (0 ran.*?)\n`close`", self.help_text()).group(1)
        self.assertEqual({int(n) for n in re.findall(r"(?:^|, |\s)(\d+) ", line)}, codes)



class RKGrant(unittest.TestCase):
    """210/600 part 3: the grant, contract and documentation findings of the
    RK cold pass (RK7, RK8, RK10, RK11, RK12, RK18, RK21, RK23). It borrows
    EndToEnd's throwaway repos, stand-in claude and helpers."""
    setUp = EndToEnd.setUp
    tearDown = EndToEnd.tearDown
    write_cfg = EndToEnd.write_cfg
    cli = EndToEnd.cli
    calls = EndToEnd.calls
    user_settings = EndToEnd.user_settings
    EVIDENCE, OWED = EndToEnd.EVIDENCE, EndToEnd.OWED
    REF = os.path.join(HERE, "fixtures", "review_queue_reference.py")

    # ----- RK7: the seal's contract, and a reference queue that keeps it -----

    def ref_queue(self, reviews=None, routes=None):
        """The example config's own queue entries, pointed at the reference
        queue, with a fictional state file."""
        example = json.loads(rd(os.path.join(HERE, "ccfleet.example.json")))
        self.cfg["queue"] = {k: ([sys.executable if a == "python3" else
                                  self.REF if a == "~/private/review_queue.py" else a for a in v]
                                 if isinstance(v, list) and k not in ("release_on", "stop_on") else v)
                             for k, v in example["queue"].items()}
        wr(self.prompt, "Pass {ITEM} brief {BRIEF} in {WT}\n")
        self.write_cfg()
        self.state = os.path.join(self.tmp, "queue-state.json")
        wr(self.state, json.dumps({
            "routes": routes or {"local": {"open": True, "lapses_utc": "2099-01-01T00:00"},
                                 "batch": {"open": False, "lapses_utc": None}},
            "reviews": reviews or [
                {"repo": "alpha", "item": "010", "brief": "docs/brief.md", "title": "Check the alpha guard",
                 "fits": ["local"], "briefed_by": "writer-1"},
                {"repo": "beta", "item": "020", "brief": "docs/brief.md", "title": "Check the beta path",
                 "fits": ["local"], "briefed_by": "writer-1"}],
            "owed": [], "claims": {}, "done": [], "seals": {}}))
        self.env["REVIEW_QUEUE_STATE"] = self.state

    def ref(self, *args, env=None):
        return subprocess.run([sys.executable, self.REF, *args], capture_output=True, text=True,
                              env={**self.env, **(env or {})}, stdin=subprocess.DEVNULL)

    def seal(self, ranking, by="orch-1"):
        path = os.path.join(self.tmp, "ranking.json")
        wr(path, json.dumps(ranking))
        return self.ref("seal", "--by", by, "--ranking", path, "--words", "none given")

    GOOD = [{"repo": "alpha", "item": "010", "route": "local", "why": "guards a credential path"},
            {"repo": "beta", "item": "020", "route": "local", "why": "unblocks a release"}]

    def test_rk7_nothing_starts_until_this_runs_ranking_is_sealed(self):
        """RK7: the example config's queue, kept by the reference queue: a
        drain and a pass started by hand both start nothing before the seal,
        a pass under another run's id still starts nothing after it, and the
        sealed run drains."""
        self.ref_queue()
        r = self.cli("drain", "--max", "2")
        self.assertEqual(r.returncode, cf.EXIT_SETUP, r.stdout + r.stderr)
        self.assertIn("DRAIN EXIT: not ranked", r.stdout)
        r = self.cli("pass", "beta", "020", "docs/brief.md")
        self.assertEqual(r.returncode, cf.EXIT_CLAIM, r.stdout + r.stderr)
        self.assertIn("no ranking is sealed", r.stdout)
        self.assertEqual(self.calls(), [])
        self.assertEqual(self.seal(self.GOOD).returncode, 0)
        r = subprocess.run([sys.executable, TOOL, "--config", self.cfgpath, "--by", "other-run",
                            "pass", "beta", "020", "docs/brief.md"], capture_output=True, text=True, env=self.env)
        self.assertEqual(r.returncode, cf.EXIT_CLAIM, r.stdout + r.stderr)
        self.assertIn("no ranking is sealed for other-run (open seals: orch-1)", r.stdout)
        self.assertEqual(self.calls(), [])
        r = self.cli("drain", "--max", "2")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(sorted(os.path.basename(c["cwd"]) for c in self.calls()), ["alpha", "beta"])
        state = json.loads(rd(self.state))
        self.assertEqual((state["claims"], sorted(state["done"])), ({}, ["alpha:010", "beta:020"]))

    def test_rk7_the_seals_own_rules_refuse(self):
        self.ref_queue()
        cases = [
            (self.GOOD[:1], "missing from the ranking"),
            ([self.GOOD[0], {**self.GOOD[1], "why": ""}], "unreasoned"),
            ([self.GOOD[0], {**self.GOOD[1], "route": "batch"}], "closed route"),
        ]
        for ranking, said in cases:
            r = self.seal(ranking)
            self.assertEqual(r.returncode, 1, (ranking, r.stderr))
            self.assertIn(said, r.stderr)
        r = self.seal(self.GOOD, by="writer-1")
        self.assertEqual(r.returncode, 1)
        self.assertIn("wrote its brief", r.stderr)
        self.assertNotEqual(self.ref("ranked", "--by", "orch-1").returncode, 0)
        # A later route than the best open one it fits needs its reason.
        self.ref_queue(routes={"batch": {"open": True, "lapses_utc": "2099-01-01T00:00"},
                               "local": {"open": True, "lapses_utc": "2099-02-01T00:00"}},
                       reviews=[{"repo": "alpha", "item": "010", "brief": "docs/brief.md", "title": "t",
                                 "fits": ["batch", "local"], "briefed_by": "w"}])
        later = {"repo": "alpha", "item": "010", "route": "local", "why": "first"}
        self.assertIn("without saying why", self.seal([later]).stderr)
        self.assertEqual(self.seal([{**later, "why_not_cheaper": "needs probes"}]).returncode, 0)
        self.assertEqual(self.ref("ranked", "--by", "orch-1").returncode, 0)
        # The seal lapses with the first budget it routes to.
        self.assertIn("lapsed", self.ref("ranked", "--by", "orch-1",
                                         env={"REVIEW_QUEUE_NOW": "2099-03-01T00:00"}).stderr)
        # Two open budgets and an unknown lapse time.
        self.ref_queue(routes={"batch": {"open": True, "lapses_utc": None},
                               "local": {"open": True, "lapses_utc": "2099-02-01T00:00"}})
        self.assertIn("lapse time is unknown", self.seal(self.GOOD).stderr)

    # ----- 210/730 gap 4: one seal per drain, not one per reset -----

    def test_a_seal_is_held_per_drain_and_unseal_ends_only_its_own(self):
        self.ref_queue()
        self.assertEqual(self.seal(self.GOOD, by="orch-1").returncode, 0)
        self.assertEqual(self.seal(self.GOOD, by="orch-2").returncode, 0)
        self.assertEqual(sorted(json.loads(rd(self.state))["seals"]), ["orch-1", "orch-2"],
                         "a second drain's seal does not replace the first's")
        r = self.ref("ranked", "--by", "orch-1")
        self.assertEqual((r.returncode, r.stdout.strip()), (0, "other seals still open: orch-2"))
        r = self.ref("ranked", "--by", "orch-2")
        self.assertEqual((r.returncode, r.stdout.strip()), (0, "other seals still open: orch-1"))
        # A third run with no seal is named the open ones, and still refused.
        r = self.ref("ranked", "--by", "orch-3")
        self.assertEqual(r.returncode, 3)
        self.assertIn("(open seals: orch-1, orch-2)", r.stderr)
        # The first drain closes: it is told the second is still open, and the
        # second's gate stays shut for the first's passes only.
        r = self.ref("unseal", "--by", "orch-1")
        self.assertEqual((r.returncode, r.stdout.strip()), (0, "other seals still open: orch-2"))
        self.assertEqual(self.ref("ranked", "--by", "orch-1").returncode, 3)
        r = self.ref("ranked", "--by", "orch-2")
        self.assertEqual((r.returncode, r.stdout.strip()), (0, ""))
        # The last to close is told nothing is left; an unseal with nothing to
        # end is no error.
        r = self.ref("unseal", "--by", "orch-2")
        self.assertEqual((r.returncode, r.stdout.strip()), (0, ""))
        self.assertEqual(self.ref("unseal", "--by", "orch-2").returncode, 0)
        self.assertEqual(json.loads(rd(self.state))["seals"], {})

    def test_a_run_resealing_replaces_only_its_own_and_a_lapsed_seal_is_not_open(self):
        self.ref_queue()
        self.assertEqual(self.seal(self.GOOD, by="orch-1").returncode, 0)
        self.assertEqual(self.seal(self.GOOD, by="orch-2").returncode, 0)
        before = json.loads(rd(self.state))["seals"]["orch-2"]
        self.assertEqual(self.seal(self.GOOD[:1] + [self.GOOD[1]], by="orch-1").returncode, 0)
        self.assertEqual(json.loads(rd(self.state))["seals"]["orch-2"], before)
        late = {"REVIEW_QUEUE_NOW": "2099-03-01T00:00"}
        r = self.ref("unseal", "--by", "orch-1", env=late)
        self.assertEqual(r.stdout.strip(), "", "orch-2's seal lapsed with the budget: not open")

    def test_a_drains_log_names_the_other_seals_still_open(self):
        self.ref_queue()
        self.assertEqual(self.seal(self.GOOD, by="orch-1").returncode, 0)
        self.assertEqual(self.seal(self.GOOD, by="orch-2").returncode, 0)
        r = self.cli("drain", "--max", "2")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(sorted(json.loads(rd(self.state))["seals"]), ["orch-2"], "only the drain's own ended")
        self.assertIn("queue.unseal called: other seals still open: orch-2",
                      rd(os.path.join(self.tmp, "kit", "driver.log")))

    # ----- 210/730 gap 1: a brief's starter may not run it either -----

    def test_a_brief_is_refused_to_the_session_that_started_its_writer(self):
        reviews = [{"repo": "alpha", "item": "010", "brief": "docs/brief.md", "title": "t", "fits": ["local"],
                    "briefed_by": "writer-1", "started_by": "orch-1"},
                   {"repo": "beta", "item": "020", "brief": "docs/brief.md", "title": "t", "fits": ["local"],
                    "briefed_by": "writer-1"}]
        # Sealing: the starter may not seal a queue holding a brief its writer wrote.
        self.ref_queue(reviews=reviews)
        r = self.seal(self.GOOD, by="orch-1")
        self.assertEqual(r.returncode, 1)
        self.assertIn("started the session that did", r.stderr)
        # Another drain's run seals, and is offered it: it started no writer.
        self.assertEqual(self.seal(self.GOOD, by="orch-2").returncode, 0)
        skip = os.path.join(self.tmp, "skip.txt")
        wr(skip, "")
        r = self.ref("next", "--skip-file", skip, "--by", "orch-2")
        self.assertEqual(r.stdout.split("\t")[:2], ["alpha", "010"], "a session that started no writer")
        # The starter's own run: a brief whose writer it started lands after
        # it sealed; its `next`, `take` and `pass` refuse it and keep the rest.
        self.ref_queue(reviews=[reviews[1], {**reviews[0], "started_by": None}])
        self.assertEqual(self.seal(self.GOOD, by="orch-1").returncode, 0)
        state = json.loads(rd(self.state))
        state["reviews"][1]["started_by"] = "orch-1"
        wr(self.state, json.dumps(state))
        r = self.ref("next", "--skip-file", skip, "--by", "orch-1")
        self.assertEqual(r.stdout.split("\t")[:2], ["beta", "020"], "the starter is not offered alpha:010")
        r = self.ref("take", "alpha:010", "--by", "orch-1", "--brief", "docs/brief.md")
        self.assertEqual(r.returncode, 1)
        self.assertIn("a writer it started", r.stderr)
        self.assertEqual(self.ref("take", "beta:020", "--by", "orch-1", "--brief", "docs/brief.md").returncode, 0)
        ev = json.loads(self.ref("evidence").stdout)
        self.assertEqual([e["started_by"] for e in ev], ["orch-1"], "evidence passes started_by through")

    def test_the_brief_writer_prompt_records_who_started_it(self):
        prompt = rd(os.path.join(HERE, "..", "skills", "fleet", "brief-prompt.md"))
        self.assertIn("`Started by: {BY}`", prompt)

    def test_pk3_next_offers_only_the_local_route_and_the_stated_spill(self):
        """PK3: a review sealed to another route is not the local route's to
        run, unless that budget lapses no sooner than the local one (the
        spill), and never one sealed as not spillable."""
        reviews = [{"repo": "alpha", "item": "010", "brief": "docs/brief.md", "title": "t", "fits": ["credit", "local"],
                    "briefed_by": "w"},
                   {"repo": "beta", "item": "020", "brief": "docs/brief.md", "title": "t", "fits": ["local"],
                    "briefed_by": "w"}]
        ranking = [{"repo": "alpha", "item": "010", "route": "credit", "why": "first"},
                   {"repo": "beta", "item": "020", "route": "local", "why": "second"}]
        skip = os.path.join(self.tmp, "launched.txt")

        def picks(routes, rk=ranking):
            self.ref_queue(reviews=reviews, routes=routes)
            self.assertEqual(self.seal(rk).returncode, 0)
            wr(skip, "")
            out = []
            for _ in range(3):
                r = self.ref("next", "--skip-file", skip, "--by", "orch-1", "--route", "local")
                self.assertEqual(r.returncode, 0, r.stderr)
                if not r.stdout.strip():
                    break
                out.append(r.stdout.split("\t")[0])
                wr(skip, r.stdout, mode="a")
            return out

        early = {"credit": {"open": True, "lapses_utc": "2099-01-01T00:00"},
                 "local": {"open": True, "lapses_utc": "2099-02-01T00:00"}}
        late = {"credit": {"open": True, "lapses_utc": "2099-03-01T00:00"},
                "local": {"open": True, "lapses_utc": "2099-02-01T00:00"}}
        self.assertEqual(picks(early), ["beta"], "the credit budget lapses first: it keeps its review")
        self.assertEqual(picks(late), ["beta", "alpha"], "local's own first, then the spill")
        self.assertEqual(picks(late, [{**ranking[0], "spillable": False}, ranking[1]]), ["beta"],
                         "a review sealed as not spillable stays on its route")
        # ccfleet's drain over it runs the local route's review only.
        self.ref_queue(reviews=reviews, routes=early)
        self.assertEqual(self.seal(ranking).returncode, 0)
        r = self.cli("drain", "--max", "1")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual([os.path.basename(c["cwd"]) for c in self.calls()], ["beta"])

    def test_rk7_the_contract_is_stated_where_the_queue_commands_are(self):
        doc = subprocess.run([sys.executable, TOOL, "--doc"], capture_output=True, text=True).stdout
        page = rd(os.path.join(HERE, "man", "ccfleet.1")).replace("\\-", "-")
        for text in (doc, " ".join(page.split())):
            self.assertIn("until this run's ranking is sealed", " ".join(text.split()))
            self.assertIn("review_queue_reference.py", text)
            self.assertIn("next offers only what the sealed ranking routes to the local route",
                          " ".join(text.split()).replace("`", ""))
        example = json.loads(rd(os.path.join(HERE, "ccfleet.example.json")))
        self.assertEqual(example["queue"]["next"][-2:], ["--route", "local"], "PK3: next names its route")

    # ----- RK21: the example's take records the session id -----

    def test_rk21_a_killed_pass_has_its_session_on_its_claim(self):
        """A killed pass never reaches `ended`, so only `take` can record it."""
        self.ref_queue()
        del self.cfg["queue"]["ended"]
        self.write_cfg()
        self.assertEqual(self.seal(self.GOOD).returncode, 0)
        r = self.cli("pass", "beta", "020", "docs/brief.md", env={**self.env, "FAKE_SILENT": "1"})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        argv = self.calls()[0]["argv"]
        sid = argv[argv.index("--session-id") + 1]
        self.assertEqual(json.loads(rd(self.state))["claims"]["beta:020"]["session"], sid)

    # ----- RK8: what the cost history is, and the passes it left out -----

    def session_log(self, name, result="DONE", models=None, spawned=0, is_error=False):
        logs = os.path.join(self.tmp, "kit", "logs")
        os.makedirs(logs, exist_ok=True)
        models = models or {"model-orch": 1.0}
        body = {"session_id": "s-" + name, "result": f"REPO: x\nRESULT: {result}",
                "total_cost_usd": sum(models.values()), "duration_ms": 60000, "num_turns": 10,
                "modelUsage": {m: {"costUSD": c, "costBasis": "list"} for m, c in models.items()},
                "subagent_stats": {"spawned": spawned}}
        if is_error:
            body.update(is_error=True, subtype="error_during_execution")
        path = os.path.join(logs, name + ".json")
        wr(path, json.dumps(body))
        return path

    def drain_pass(self, repo, item, result, **kw):
        label = f"{repo}-{item}"
        log = self.session_log(f"{label}-1200", result=result, is_error=result == "ERROR", **kw)
        wt = os.path.join(self.tmp, "wt", f"{label}-1200", repo)
        wr(os.path.join(self.tmp, "kit", "logs", f"pass-{label}-120000.out"),
           f"START 2020-01-01T12:00:00Z {label} model=m session=s wt={wt} log={log}\n"
           f"END 2020-01-01T12:10:00Z rc=0 result={result} session=s out=/x\n")

    def test_rk8_history_counts_finished_passes_and_breaks_the_figure_down(self):
        EndToEnd.queue_json(self)
        EndToEnd.plan_cfg(self)
        self.drain_pass("alpha", "010", "DONE", models={"model-orch": 0.5, "model-review": 1.5}, spawned=1)
        self.drain_pass("beta", "020", "ERROR", models={"model-orch": 3.0})
        self.session_log("resume-beta-020-1300", models={"model-orch": 1.0, "model-review": 3.0}, spawned=1)
        self.drain_pass("alpha", "030", "ERROR", models={"model-orch": 1.0})
        self.session_log("alpha-030-1200-in-130000", models={"model-orch": 0.5})
        self.drain_pass("beta", "040", "ERROR")  # cut off, never finished: not counted
        d = json.loads(self.cli("plan", "--json").stdout)
        local = d["history"]["routes"]["local"]
        self.assertEqual((local["passes_seen"], local["clean"], local["finished_later"], local["completed"]),
                         (4, 1, 2, 3))
        self.assertEqual(local["cost_usd"], {"n": 3, "median": 2.0, "max": 7.0})
        self.assertEqual(local["by_repo"]["beta"], {"n": 1, "median": 7.0, "max": 7.0})
        self.assertEqual(local["by_repo"]["alpha"]["n"], 2)
        self.assertEqual(local["by_model"]["model-review"], {"n": 2, "median": 2.25, "max": 3.0})
        self.assertEqual(local["cost_basis"], ["list"])
        self.assertIn("reviewer subagent included", local["what"])
        self.assertTrue(any("notional" in n for n in d["notes"]))
        self.assertTrue(any("never one for a review of a given size" in n for n in d["notes"]))
        text = self.cli("plan").stdout
        self.assertIn("1 clean pass(es) of 4 seen, 2 more finished by a resume or fold", text)
        self.assertIn("by repo: alpha: median", text)
        self.assertIn("notional", text)

    def test_rk8_the_plan_skill_promises_only_what_the_history_gives(self):
        step = rd(os.path.join(os.path.dirname(HERE), "skills", "review", "plan.md"))
        step = " ".join(step.split("4. **Estimate", 1)[1].split("5. **Show", 1)[0].split())
        self.assertNotIn("for a review of that size", step)
        for want in ("no measure of a review's size", "notional"):
            self.assertIn(want, step)

    # ----- RK10: the user-level instructions file passes the guard -----

    def test_rk10_instructions_naming_a_private_name_refuse_a_public_launch(self):
        self.user_settings({}, claude_md="House rules. The estate root is secret-root.\n")
        for extra in ([], ["--dry-run"]):
            r = self.cli("run", "alpha", "--prompt", self.prompt, *extra)
            self.assertEqual(r.returncode, cf.EXIT_GUARD, r.stdout + r.stderr)
            self.assertIn("names private name(s) secret-root", r.stderr)
            self.assertIn("instructions_guard", r.stderr)
        self.assertEqual(self.calls(), [])
        self.assertEqual(os.listdir(os.path.join(self.tmp, "wt")), [])
        self.assertIn("INSTRUCTIONS GUARD: it names private name(s) secret-root: a public or unknown-visibility "
                      "repo's launch is refused", self.cli("check").stdout)
        r = self.cli("run", "beta", "--prompt", self.prompt)  # a private repo: the file may name it
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.cfg["instructions_guard"] = "warn"
        self.write_cfg()
        r = self.cli("run", "alpha", "--prompt", self.prompt)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("INSTRUCTIONS name private name secret-root", r.stdout)
        self.assertLess(r.stdout.index("INSTRUCTIONS name"), r.stdout.index("START"))
        self.cfg["instructions_guard"] = "maybe"
        self.write_cfg()
        self.assertEqual(self.cli("check").returncode, cf.EXIT_USAGE)

    # ----- RK11: the per-session copies live only as long as the session -----

    def test_rk11_session_copies_are_removed_when_the_session_ends(self):
        self.user_settings({"env": {"HOUSE": "1"}}, claude_md="rules\n")
        r = self.cli("run", "alpha", "--prompt", self.prompt)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        wt = os.path.join(self.tmp, "wt", "pass-9", "beta")
        os.makedirs(os.path.dirname(wt))
        sh("git", "worktree", "add", "-q", "--detach", wt, "origin/main", cwd=os.path.join(self.tmp, "src", "beta"))
        self.cli("resume", "beta", wt, "sess-old", "--prompt", self.prompt)
        for call in self.calls():
            self.assertIn("HOUSE", call["files"]["--settings"], "the session had its settings while it ran")
            self.assertEqual(call["files"]["--append-system-prompt-file"].endswith("rules\n"), True)
        self.assertEqual(os.listdir(os.path.join(self.tmp, "kit", "settings")), [])

    # ----- RK12: what else widens the grant, and a config that grants nothing -----

    def test_rk12_check_names_every_widening_and_a_config_that_grants_nothing(self):
        for flag in ("--mcp-config", "--plugin-dir", "--tools", "--permission-prompt-tool"):
            self.cfg["claude_args"] = [flag, "x"]
            self.write_cfg()
            out = self.cli("check").stdout
            self.assertIn(f"PERMISSIONS: every session starts with {flag} x", out)
            self.assertNotIn("NO GRANT", out)
        self.cfg["claude_args"] = []
        self.write_cfg()
        self.user_settings({"enabledPlugins": {"house@house": True}, "env": {"A": "1"},
                            "skipDangerousModePermissionPrompt": True, "effortLevel": "high"})
        out = self.cli("check").stdout
        self.assertIn("NO GRANT: neither claude_args nor the config's settings set a permission mode", out)
        for k in ("enabledPlugins", "env", "skipDangerousModePermissionPrompt"):
            self.assertIn(f"WIDENS: {k} is kept", out)
        self.assertNotIn("WIDENS: effortLevel", out)
        self.cfg["settings"] = {"permissions": {"allow": ["Read"]}}
        self.write_cfg()
        self.assertNotIn("NO GRANT", self.cli("check").stdout)

    # ----- RK18: check classifies by the command that fills a name -----

    def test_rk18_check_says_which_command_fills_what(self):
        fold = os.path.join(self.tmp, "fold.md")
        wr(fold, "Fold {ITEM} from {REVIEW_LOG} into {BRIEF}\n")
        r = self.cli("check", "--prompt", fold)
        self.assertEqual(r.returncode, cf.EXIT_GUARD, r.stdout)
        line = next(l for l in r.stdout.splitlines() if l.startswith(f"PROMPT {fold}"))
        self.assertIn("filled only by resume --item or a fold (run --in WT --item ITEM): {ITEM} {REVIEW_LOG}", line)
        self.assertIn("UNSET: {BRIEF}", line, "no command fills {BRIEF} for a prompt other than pass_prompt")
        self.assertEqual(self.cli("check", "--prompt", fold, "--set", "BRIEF=b").returncode, 0)
        wr(self.prompt, "Pass {ITEM} {BRIEF} {REVIEW_LOG}\n")
        r = self.cli("check", "--prompt", self.prompt)
        self.assertEqual(r.returncode, 0, r.stdout)  # it is pass_prompt: pass fills all three
        # The shipped fold prompt, with the example's vars: BRIEF, HELD and
        # FINISH_WORDS are per call (DV2: the finish word is never standing).
        cfg = json.loads(rd(os.path.join(HERE, "ccfleet.example.json")))
        cfg.update(kit_dir=self.cfg["kit_dir"], repos_root=self.cfg["repos_root"], pass_prompt=self.prompt)
        wr(self.cfgpath, json.dumps(cfg))
        shipped = os.path.join(os.path.dirname(HERE), "skills", "review", "fold-prompt.md")
        r = self.cli("check", "--prompt", shipped)
        self.assertEqual(r.returncode, cf.EXIT_GUARD)
        self.assertIn("UNSET: {BRIEF} {FINISH_WORDS} {HELD}", r.stdout)
        self.assertEqual(self.cli("check", "--prompt", shipped, "--set", "BRIEF=b", "--set", "HELD=h",
                                  "--set", "FINISH_WORDS=w").returncode, 0)

    # ----- RK23: a ~ path in vars or env is the home folder -----

    def test_rk23_home_paths_in_vars_and_env_are_expanded(self):
        self.cfg["vars"].update(TOOLS="~/tools", PLAIN="a ~/b", HOME_ONLY="~")
        self.cfg["env"] = {"FAKE_EXTRA_ENV": "~/kit"}
        self.write_cfg()
        cfg = cf.load_config(self.cfgpath)
        home = os.path.expanduser("~")
        self.assertEqual((cfg["vars"]["TOOLS"], cfg["vars"]["PLAIN"], cfg["vars"]["HOME_ONLY"]),
                         (os.path.join(home, "tools"), "a ~/b", home))
        wr(self.prompt, "Tools at {TOOLS}\n")
        self.assertEqual(self.cli("run", "beta", "--prompt", self.prompt).returncode, 0)
        call = self.calls()[0]
        self.assertEqual(call["extra"], os.path.join(home, "kit"))
        self.assertIn(f"Tools at {home}/tools", call["argv"][-1])



def md(*lines):
    """Lines of a markdown file, each ending in a newline."""
    return "".join(l + "\n" for l in lines)


class RKImports(unittest.TestCase):
    """210/610: the user-level instructions file's @-imports are inlined for a
    private repo's session only. A public or unknown one gets the import line
    as text, and the RK10 guard reads that same text. It borrows EndToEnd's
    throwaway repos (alpha public, beta private), stand-in claude and helpers;
    the instructions file is a fixture under a throwaway CLAUDE_CONFIG_DIR."""
    setUp = EndToEnd.setUp
    tearDown = EndToEnd.tearDown
    write_cfg = EndToEnd.write_cfg
    cli = EndToEnd.cli
    calls = EndToEnd.calls
    SHARED = md("Shared rules for every repo.", "@CLAUDE-private.md", "More shared rules.")
    PRIVATE = "Private rules: the estate root is secret-root.\n"

    def instructions(self, shared, files=None):
        d = self.env["CLAUDE_CONFIG_DIR"]
        os.makedirs(d, exist_ok=True)
        wr(os.path.join(d, "CLAUDE.md"), shared)
        for rel, text in (files or {}).items():
            os.makedirs(os.path.dirname(os.path.join(d, rel)), exist_ok=True)
            wr(os.path.join(d, rel), text)
        return d

    @staticmethod
    def appended(call):
        return call["files"]["--append-system-prompt-file"]

    def expanded(self, shared, files=None, visibility="PRIVATE"):
        d = self.instructions(shared, files)
        with mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": d, "HOME": self.tmp}):
            return cf.instructions_text(visibility)

    def test_a_private_repo_gets_the_import_inlined_on_run_and_resume(self):
        self.instructions(self.SHARED, {"CLAUDE-private.md": self.PRIVATE})
        r = self.cli("run", "beta", "--prompt", self.prompt)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        wt = os.path.join(self.tmp, "wt", "pass-9", "beta")
        os.makedirs(os.path.dirname(wt))
        sh("git", "worktree", "add", "-q", "--detach", wt, "origin/main", cwd=os.path.join(self.tmp, "src", "beta"))
        r = self.cli("resume", "beta", wt, "sess-old", "--prompt", self.prompt)
        calls = self.calls()
        self.assertEqual(len(calls), 2, r.stdout + r.stderr)
        for call in calls:
            text = self.appended(call)
            self.assertIn("Shared rules for every repo.\n<!-- ccfleet: @CLAUDE-private.md inlined from ", text)
            self.assertIn(self.PRIVATE + "<!-- ccfleet: end of ", text)
            self.assertIn("end of " + os.path.join(self.env["CLAUDE_CONFIG_DIR"], "CLAUDE-private.md")
                          + " -->\nMore shared rules.\n", text)
            self.assertNotIn(md("", "@CLAUDE-private.md"), text)

    def test_a_public_repo_gets_the_import_withheld_and_passes_when_only_the_import_names_one(self):
        """210/610, PK5: a public repo's session gets the shared part with the
        import line withheld by a note that names no path, a header that names
        no path, and a deny rule for Read of the imported file."""
        d = self.instructions(self.SHARED, {"CLAUDE-private.md": self.PRIVATE})
        r = self.cli("run", "alpha", "--prompt", self.prompt)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertNotIn("INSTRUCTIONS name", r.stdout)
        (call,) = self.calls()
        text = self.appended(call)
        self.assertTrue(text.endswith(self.SHARED.replace("@CLAUDE-private.md\n", cf.WITHHELD_IMPORT)), text)
        self.assertNotIn("secret-root", text)
        self.assertNotIn("CLAUDE-private", text, "the withheld file is not named")
        self.assertNotIn(d, text, "no path of the operator's config folder is named")
        self.assertIn("with its @-imports withheld", text)
        deny = json.loads(call["files"]["--settings"])["permissions"]["deny"]
        self.assertIn("Read(/" + os.path.join(d, "CLAUDE-private.md") + ")", deny)
        r = self.cli("run", "beta", "--prompt", self.prompt)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(json.loads(self.calls()[-1]["files"]["--settings"])["permissions"]["deny"],
                         cf.kit_denies(cf.load_config(self.cfgpath)),
                         "a private repo's session reads the file inlined: no deny")
        out = self.cli("check").stdout
        self.assertNotIn("INSTRUCTIONS GUARD", out)
        self.assertIn("a public or unknown-visibility repo's gets it with each import line withheld", out)
        self.assertIn("INSTRUCTIONS IMPORT: @CLAUDE-private.md -> "
                      + os.path.join(self.env["CLAUDE_CONFIG_DIR"], "CLAUDE-private.md") + ": inlined", out)

    def test_a_public_repo_is_refused_when_the_shared_part_names_one(self):
        self.instructions(md("Shared rules naming secret-root.", "@CLAUDE-private.md"),
                          {"CLAUDE-private.md": "Private rules.\n"})
        r = self.cli("run", "alpha", "--prompt", self.prompt)
        self.assertEqual(r.returncode, cf.EXIT_GUARD, r.stdout + r.stderr)
        self.assertIn("names private name(s) secret-root", r.stderr)
        self.assertEqual(self.calls(), [])
        out = self.cli("check").stdout
        self.assertIn("INSTRUCTIONS GUARD: it names private name(s) secret-root", out)
        self.assertIn("Imports found: 1.", out)
        r = self.cli("run", "beta", "--prompt", self.prompt)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("Private rules.\n<!-- ccfleet: end of ", self.appended(self.calls()[0]))

    def test_nested_imports_follow_four_hops_relative_to_the_importer(self):
        files = {"one/a.md": md("A", "@two/b.md"), "one/two/b.md": md("B", "@../../c.md"),
                 "c.md": md("C", "@~/home-d.md"), "e.md": "E\n"}
        d = self.env["CLAUDE_CONFIG_DIR"]
        wr(os.path.join(self.tmp, "home-d.md"), md("D at home", "@claude-config/e.md"))
        _, text, found = self.expanded(md("Root", "- @one/a.md"), files)
        for body in ("A\n", "B\n", "C\n", "D at home\n"):
            self.assertIn(body, text)
        self.assertEqual([f[2] for f in found][:4], ["inlined"] * 4)
        self.assertEqual(found[1][1], os.path.join(d, "one", "two", "b.md"), "relative to the importing file")
        self.assertEqual(found[3][1], os.path.join(self.tmp, "home-d.md"), "~ is the home folder")
        self.assertEqual(found[4], ("claude-config/e.md", os.path.join(d, "e.md"),
                                    "not followed: past the harness's limit of 4 hops"))
        self.assertNotIn("E\n", text)
        self.assertIn("@claude-config/e.md\n<!-- ccfleet: @claude-config/e.md not followed: past", text)

    def test_a_cycle_is_followed_once_and_noted(self):
        files = {"a.md": md("A", "@b.md"), "b.md": md("B", "@a.md", "@CLAUDE.md")}
        _, text, found = self.expanded(md("Root", "@a.md"), files)
        self.assertEqual(text.count("A\n"), 1)
        self.assertEqual(text.count("Root\n"), 1)
        self.assertEqual([f[2] for f in found], ["inlined", "inlined",
                                                 "not followed: a cycle: it is already being imported",
                                                 "not followed: a cycle: it is already being imported"])

    def test_an_import_in_a_fenced_block_or_code_span_or_sentence_is_text(self):
        shared = md("Root", "```markdown", "@a.md", "```", "~~~~", "@a.md", "```", "@a.md", "~~~~",
                    "`@a.md`", "See @a.md for more.", '@"a.md"', "@a.md")
        _, text, found = self.expanded(shared, {"a.md": "A body\n"})
        self.assertEqual(text.count("A body\n"), 1, text)
        self.assertEqual([f[2] for f in found], ["inlined"])
        self.assertTrue(text.startswith(shared[:-len("@a.md\n")]), text)
        _, public, found = self.expanded(shared, {"a.md": "A body\n"}, visibility="PUBLIC")
        self.assertEqual(public, shared.replace("See @a.md", "See " + cf.WITHHELD_TOKEN)[:-len("@a.md\n")]
                         + cf.WITHHELD_IMPORT,
                         "only the import line is withheld; the text that is no import stays")
        self.assertEqual([f[2] for f in found], ["inlined"], "resolved, for the deny rule")

    def test_a_missing_file_stays_as_its_line_with_a_note(self):
        _, text, found = self.expanded(md("Root", "@gone.md", "@sub\\ dir/x.md"), {"sub dir/x.md": "X\n"})
        d = self.env["CLAUDE_CONFIG_DIR"]
        self.assertIn(md("Root", "@gone.md") + "<!-- ccfleet: @gone.md not followed: no such file ("
                      + os.path.join(d, "gone.md") + ") -->\n", text)
        self.assertEqual(found[1], ("sub\\ dir/x.md", os.path.join(d, "sub dir", "x.md"), "inlined"))
        r = self.cli("check")
        self.assertIn("INSTRUCTIONS IMPORT: @gone.md -> " + os.path.join(d, "gone.md")
                      + ": not followed: no such file", r.stdout)


class Wave2(unittest.TestCase):
    """The minor findings of the two part-3 cold passes, ccfleet's part (DV2,
    PK9, PK10, PK11, PK12, PK16, PK20), on EndToEnd's fixtures."""
    setUp, tearDown = EndToEnd.setUp, EndToEnd.tearDown
    write_cfg, cli, calls, worktrees = EndToEnd.write_cfg, EndToEnd.cli, EndToEnd.calls, EndToEnd.worktrees
    user_settings = EndToEnd.user_settings
    ref_queue, ref, seal, GOOD, REF = RKGrant.ref_queue, RKGrant.ref, RKGrant.seal, RKGrant.GOOD, RKGrant.REF
    session_log, drain_pass = RKGrant.session_log, RKGrant.drain_pass
    queue_json, plan_cfg = EndToEnd.queue_json, EndToEnd.plan_cfg
    EVIDENCE, OWED = EndToEnd.EVIDENCE, EndToEnd.OWED

    def new_wt(self, repo, folder="pass-9"):
        wt = os.path.join(self.tmp, "wt", folder, repo)
        os.makedirs(os.path.dirname(wt))
        sh("git", "worktree", "add", "-q", "--detach", wt, "origin/main", cwd=os.path.join(self.tmp, "src", repo))
        return wt

    # ----- PK9: a dry drain before and after the seal -----

    def test_pk9_a_dry_drain_says_not_sealed_and_names_its_rehearsed_pick(self):
        self.ref_queue()
        r = self.cli("drain", "--max", "1", "--dry-run")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("DRY not sealed: no launches rehearsed", r.stdout)
        self.assertIn("DRAIN EXIT: not sealed: no launches rehearsed", r.stdout)
        self.assertEqual(self.seal(self.GOOD).returncode, 0)
        r = self.cli("drain", "--max", "1", "--dry-run")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("DRY rehearsed launch: alpha 010 docs/brief.md", r.stdout)
        self.assertEqual(self.calls(), [])

    # ----- PK10: no shared "unknown" seal; the seal ends with the drain -----

    def test_pk10_unknown_cannot_seal_and_a_drain_ends_its_seal(self):
        self.ref_queue()
        r = self.seal(self.GOOD, by="unknown")
        self.assertEqual(r.returncode, 1)
        self.assertIn("`unknown` is no run's id", r.stderr)
        self.assertEqual(self.seal(self.GOOD).returncode, 0)
        r = self.cli("drain", "--max", "2")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(json.loads(rd(self.state))["seals"], {}, "the drain's end ended its seal")
        self.assertIn("no ranking is sealed", self.ref("ranked", "--by", "orch-1").stderr)
        page = " ".join(rd(os.path.join(HERE, "man", "ccfleet.1")).replace("\\-", "-").split())
        self.assertIn("The seal does not gate", page)

    # ----- PK11: what check names of the kept settings -----

    def test_pk11_check_names_the_sandbox_managed_settings_and_unknown_keys(self):
        self.user_settings({"sandbox": {"enabled": True, "autoAllowBashIfSandboxed": True},
                            "someFutureKey": 1, "effortLevel": "high"})
        out = self.cli("check").stdout
        self.assertIn("WIDENS: sandbox is kept", out)
        self.assertIn("KEPT, not classified: someFutureKey", out)
        self.assertNotIn("not classified: effortLevel", out)
        self.assertNotIn("not classified: sandbox", out)
        self.assertIn("MANAGED: managed (policy) settings always load and can widen the grant", out)

    # ----- PK12: log names never reused; a later session's own END line -----

    def test_pk12_logs_carry_date_and_seconds_and_keep_their_end_line(self):
        r = self.cli("run", "beta", "--prompt", self.prompt)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        log = re.search(r" log=(\S+)", r.stdout).group(1)
        self.assertRegex(os.path.basename(log), r"^beta-\d{4}-\d{8}T\d{6}\.json$")
        self.assertIn(" result=DONE ", rd(log + ".end"))
        wt = self.new_wt("beta")
        r = self.cli("resume", "beta", wt, "sess-old", "--prompt", self.prompt)
        self.assertRegex(r.stdout, r"log=\S+/resume-beta-sess-old-\d{8}T\d{6}\.json")

    def test_pk12_m9b_history_counts_only_a_pass_its_later_session_finished(self):
        """M9b and PK12(b): a resume that ended FAILED, or one whose own END
        line read UNLANDED though its log said DONE, did not finish the pass;
        a resume with no END line kept is read from its log, exit 0 assumed."""
        self.queue_json()
        self.plan_cfg()
        self.drain_pass("beta", "050", "ERROR")
        self.session_log("resume-beta-050-20300101T130000", result="FAILED")
        self.drain_pass("beta", "060", "ERROR")
        log = self.session_log("resume-beta-060-20300101T130000", result="DONE")
        wr(log + ".end", "END 2030-01-01T13:10:00Z rc=0 result=UNLANDED session=s models=- out=/x\n")
        self.drain_pass("beta", "070", "ERROR")
        self.session_log("resume-beta-070-1300", result="DONE")
        local = json.loads(self.cli("plan", "--json").stdout)["history"]["routes"]["local"]
        self.assertEqual((local["passes_seen"], local["clean"], local["finished_later"]), (3, 0, 1))

    # ----- PK16: what the tests did not notice -----

    def test_m11_a_public_repos_resume_gets_the_public_copy(self):
        d = self.env["CLAUDE_CONFIG_DIR"]
        os.makedirs(d, exist_ok=True)
        wr(os.path.join(d, "CLAUDE.md"), md("Shared rules.", "@CLAUDE-private.md"))
        wr(os.path.join(d, "CLAUDE-private.md"), "Private rules naming secret-root.\n")
        wt = self.new_wt("alpha")
        r = self.cli("resume", "alpha", wt, "sess-old", "--prompt", self.prompt)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        (call,) = self.calls()
        text = call["files"]["--append-system-prompt-file"]
        self.assertTrue(text.endswith("Shared rules.\n" + cf.WITHHELD_IMPORT), text)
        self.assertNotIn("secret-root", text)
        self.assertIn("Read(/" + os.path.join(d, "CLAUDE-private.md") + ")",
                      json.loads(call["files"]["--settings"])["permissions"]["deny"])

    def test_m15_both_session_copies_are_owner_only(self):
        self.user_settings({"env": {"HOUSE": "1"}}, claude_md="rules\n")
        self.assertEqual(self.cli("run", "beta", "--prompt", self.prompt).returncode, 0)
        wt = self.new_wt("beta")
        self.assertEqual(self.cli("resume", "beta", wt, "sess-old", "--prompt", self.prompt).returncode, 0)
        for call in self.calls():
            self.assertEqual(call["modes"], {"--settings": 0o600, "--append-system-prompt-file": 0o600})

    def test_m21_a_settled_end_never_releases_the_claim(self):
        wr(self.prompt, "Pass {ITEM}\n")
        for n, word in enumerate(cf.SETTLED_ON):
            r = self.cli("pass", "beta", f"0{n}", "docs/brief.md", env={**self.env, "FAKE_RESULT": word})
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertIn(f"result={word}", r.stdout)
        wt = self.worktrees()[0]
        r = self.cli("run", "beta", "--prompt", self.fold, "--in", wt, "--item", "05",
                     env={**self.env, "FAKE_RESULT": "PARTIAL"})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "release.log")), "no claim released")
        self.assertEqual(len(self.worktrees()), 2, "each pass's worktree is kept for its resume")

    def test_q2_the_references_next_refuses_without_the_seal(self):
        self.ref_queue()
        skip = os.path.join(self.tmp, "launched.txt")
        wr(skip, "")
        r = self.ref("next", "--skip-file", skip, "--by", "orch-1", "--route", "local")
        self.assertEqual(r.returncode, cf.QUEUE_NOT_SEALED_RC, "the contract's not-sealed code (210/640)")
        self.assertEqual(r.stdout, "")
        self.assertIn("no ranking is sealed", r.stderr)

    # ----- PK20: the configured visibility beside the forge's -----

    def test_pk20_check_warns_when_the_forge_disagrees(self):
        bin_dir = os.path.join(self.tmp, "bin")
        os.makedirs(bin_dir)
        gh = os.path.join(bin_dir, "gh")
        wr(gh, "#!/bin/sh\ncase \"$3\" in example-owner/alpha) echo PRIVATE;; example-owner/beta) echo PRIVATE;; "
               "*) exit 1;; esac\n")
        os.chmod(gh, 0o755)
        self.cfg["repos"]["alpha"]["github"] = "example-owner/alpha"
        self.cfg["repos"]["beta"]["github"] = "example-owner/beta"
        self.write_cfg()
        out = self.cli("check", env={**self.env, "PATH": bin_dir + os.pathsep + self.env["PATH"]}).stdout
        self.assertIn("VISIBILITY MISMATCH: alpha is PUBLIC in the config and PRIVATE on the forge", out)
        self.assertNotIn("MISMATCH: beta", out)


class DPReader(unittest.TestCase):
    """210/630, the cold re-check's reader findings (DP2, DP6, and DP5's
    M13): which final outputs give a verdict, read through result_word and
    end to end through harvest on a clean JSON end."""
    known = ("DONE", "SKIPPED", "BUDGET EXHAUSTED")
    stops = ("BUDGET EXHAUSTED",)

    # Every row of the review's probe table (DP2): the text, what the reader
    # before this fix read (the PK4 reader), and what it reads now. Each
    # "old" was seen by running the row against that reader.
    FLEET = "did the work\nREPO: x\nCOMMITS: none\nCI: green\n"
    PROBE = (
        ("a fleet block inside a code fence", "Here it is:\n```\n" + FLEET + "RESULT: DONE\n```\n", "", "DONE"),
        ("a fleet block in a tagged fence", "```text\n" + FLEET + "RESULT: DONE\n```", "", "DONE"),
        ("a fleet block, a blank line before RESULT", FLEET + "\nRESULT: DONE", "", "DONE"),
        ("a fleet block, blank lines between fields",
         "REPO: x\n\nDONE: one\n\nCOMMITS: none\n\nRESULT: DONE\n", "", "DONE"),
        ("a fleet block, a closing sentence after RESULT (kept out: a quoted block then prose reads the "
         "same)", FLEET + "RESULT: DONE\n\nLet me know if you need more.", "", ""),
        ("a fleet block, a multi-line field with a blank line",
         "REPO: x\nOWED:\n- one\n\n- two\nRESULT: PARTIAL", "", "PARTIAL"),
        ("the review shape, a blank line between RESULT and ITEM",
         "RESULT: DONE\n\nITEM: r:i\nVERDICT: PASS\nNOTES: none", "", "DONE"),
        ("the exact fleet shape", FLEET + "RESULT: DONE", "DONE", "DONE"),
        ("the exact review shape", "RESULT: DONE\nITEM: r:i\nVERDICT: PASS", "DONE", "DONE"),
        ("bold keys", "**REPO:** x\n**COMMITS:** none\n**RESULT:** DONE", "DONE", "DONE"),
        ("CRLF", "REPO: x\r\nCOMMITS: none\r\nRESULT: DONE\r\n", "DONE", "DONE"),
        ("trailing spaces", "REPO: x   \nRESULT: DONE   \n  \n", "DONE", "DONE"),
        ("a reason on the line", "RESULT: SKIPPED NEEDS LIVE WRITE\nITEM: r:i", "SKIPPED", "SKIPPED"),
    )

    def rw(self, text):
        return cf.result_word(text, self.known, self.stops)

    def harvested(self, text):
        with tempfile.NamedTemporaryFile("w", delete=False, suffix=".json") as f:
            f.write(json.dumps({"session_id": "", "result": text}))
        self.addCleanup(os.remove, f.name)
        return cf.harvest(f.name, known=self.known, stops=self.stops)[2]

    def test_dp2_every_row_of_the_probe_table(self):
        for what, text, _old, new in self.PROBE:
            self.assertEqual(self.rw(text), new, what)
            self.assertEqual(self.harvested(text), new or "UNKNOWN", what)

    def test_dp2_the_loosening_needs_the_one_result_line(self):
        """The blank lines are allowed only with no other RESULT line in the
        text, and a verdict is never read from a quote or the middle of a
        block (PK4)."""
        self.assertEqual(self.rw("- RESULT: SKIPPED was considered\n\nRESULT: DONE\n\nITEM: r:i"), "")
        self.assertEqual(self.rw("- RESULT: SKIPPED was considered\n" + self.FLEET + "\nRESULT: DONE"), "")
        self.assertEqual(self.rw("RESULT: DONE\n\nthen some words\nITEM: r:i"), "",
                         "only blank lines may part RESULT from ITEM")
        self.assertEqual(self.rw("I could not finish.\n\nRESULT: DONE once landed, it said"), "",
                         "a lone last line with no ITEM or REPO line anywhere is no report")
        self.assertEqual(self.rw("```\n" + self.FLEET + "RESULT: DONE\n```\nI did not finish."), "",
                         "a fenced block followed by prose is a quote")

    def test_m13_a_fleet_verdict_is_never_read_from_the_middle_of_a_block(self):
        """DP5 M13: the fleet RESULT line must be the text's last line (a
        closing fence aside). Mutant: drop that test, and these read DONE."""
        for text in (self.FLEET + "RESULT: DONE\nOWED: none",
                     self.FLEET + "RESULT: DONE\n\nOWED: none",
                     "REPO: x\nRESULT: DONE\nBLOCKERS/INCIDENTS: the push was refused"):
            self.assertEqual(self.rw(text), "", text)
            self.assertEqual(self.harvested(text), "UNKNOWN", text)

    def test_dp6_a_clean_word_stands_only_when_no_other_result_line_is_unclean(self):
        """DP6, both shapes: a quoted, well-shaped DONE pair after the
        session's own FAILED out of the shape (it read DONE), and a quoted
        stop word after a shaped DONE (it halted the drain). Neither is
        read now; each is UNKNOWN, which keeps the claim and does not halt."""
        quoted_pair = ("RESULT: FAILED\n\nITEM: r:i\nNOTES: the brief's example said\n"
                       "    RESULT: DONE\n    ITEM: r:i\n")
        self.assertEqual(self.rw(quoted_pair), "")
        self.assertEqual(self.harvested(quoted_pair), "UNKNOWN")
        quoted_stop = ("RESULT: DONE\nITEM: r:i\nVERDICT: PASS\nNOTES: the reviewer's log said\n"
                       "RESULT: BUDGET EXHAUSTED at act 1, then carried on")
        self.assertEqual(self.rw(quoted_stop), "")
        self.assertEqual(self.harvested(quoted_stop), "UNKNOWN")
        # The controls: an unclean shaped word stands beside a clean mention;
        # a clean one stands beside other clean ones; a stop word with no
        # shaped verdict at all is still kept.
        self.assertEqual(self.rw("RESULT: FAILED\nITEM: r:i\nNOTES:\nRESULT: DONE was not reached"), "")
        self.assertEqual(self.rw("- RESULT: DONE was the aim\n\nRESULT: FAILED\nITEM: r:i"), "FAILED")
        self.assertEqual(self.rw("- RESULT: SKIPPED was considered\n\nRESULT: DONE\nITEM: r:i"), "DONE")
        self.assertEqual(self.rw("RESULT: BUDGET EXHAUSTED\nITEM: r:i\nNOTES: RESULT: DONE"), "BUDGET EXHAUSTED")
        self.assertEqual(self.rw("stopped\nRESULT: BUDGET EXHAUSTED at act 1"), "BUDGET EXHAUSTED")

    def test_dp2_result_line_tells_out_of_shape_from_missing(self):
        rl = lambda t: cf.result_line(t, self.known, self.stops)
        self.assertEqual(rl(self.FLEET + "RESULT: DONE"), "in-shape")
        self.assertEqual(rl(self.FLEET + "RESULT: DONE\n\nThanks."), "out-of-shape")
        self.assertEqual(rl("I could not finish."), "none")


class DPFixes(unittest.TestCase):
    """210/630, the cold re-check's ccfleet findings beyond the reader (DP2's
    drain count, DP5's M4 and M10, DP7, DP13, DP15, DP17, DP20), on
    EndToEnd's fixtures."""
    setUp, tearDown = EndToEnd.setUp, EndToEnd.tearDown
    write_cfg, cli, calls, worktrees = EndToEnd.write_cfg, EndToEnd.cli, EndToEnd.calls, EndToEnd.worktrees
    ref_queue, ref, seal, GOOD, REF = RKGrant.ref_queue, RKGrant.ref, RKGrant.seal, RKGrant.GOOD, RKGrant.REF
    queue_json, plan_cfg, new_wt = EndToEnd.queue_json, EndToEnd.plan_cfg, Wave2.new_wt
    EVIDENCE, OWED = EndToEnd.EVIDENCE, EndToEnd.OWED
    wait_for = RKLifecycle.wait_for

    def fill_queue(self, n):
        wr(os.path.join(self.tmp, "queue.txt"), "".join(f"beta {i:03d} docs/brief.md\n" for i in range(1, n + 1)))
        wr(self.prompt, "Pass {ITEM}\n")

    # ----- DP2: an out-of-shape verdict is not a bad end -----

    def test_dp2_out_of_shape_ends_are_counted_apart_and_do_not_stop_the_drain(self):
        self.fill_queue(4)
        report = "REPO: beta\nCOMMITS: none\nRESULT: DONE\n\nThat is everything."
        r = self.cli("drain", "--max", "1", env={**self.env, "FAKE_REPORT": report})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("DRAIN EXIT: queue empty", r.stdout, "four drifted ends are not three failures")
        self.assertEqual(len(self.calls()), 4)
        log = rd(os.path.join(self.tmp, "kit", "driver.log"))
        self.assertEqual(log.count("result=UNKNOWN"), 4)
        self.assertEqual(log.count("result_line=out-of-shape"), 4)
        self.assertIn("(4 started, 4 ended with a RESULT out of shape)", log)
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "release.log")), "no claim released")

    def test_dp2_a_missing_result_is_still_a_bad_end(self):
        self.fill_queue(4)
        r = self.cli("drain", "--max", "1", env={**self.env, "FAKE_REPORT": "I stopped here."})
        self.assertIn("DRAIN EXIT: failures", r.stdout)
        self.assertEqual(len(self.calls()), 3)
        log = rd(os.path.join(self.tmp, "kit", "driver.log"))
        self.assertEqual(log.count("result_line=none"), 3)
        self.assertIn("(3 started, 0 ended with a RESULT out of shape)", log)

    # ----- DP15: the END line names the review model the session was told -----

    def test_dp15_the_end_line_carries_the_told_review_model(self):
        self.cfg["vars"]["REVIEW_MODEL"] = "model-review"
        self.write_cfg()
        wr(self.prompt, "Pass {ITEM}; spawn the reviewer on {REVIEW_MODEL}\n")
        r = self.cli("pass", "beta", "010", "docs/brief.md", env={**self.env, "FAKE_MODELS": "model-pass"})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertRegex(r.stdout, r"\nEND \S+ rc=0 result=DONE session=\S+ models=model-pass "
                                   r"review_model=model-review told=- result_line=in-shape out=")
        wr(self.prompt, "Pass {ITEM}\n")
        r = self.cli("pass", "beta", "020", "docs/brief.md")
        self.assertRegex(r.stdout, r"\nEND \S+ rc=0 result=DONE session=\S+ models=- review_model=- told=- "
                                   r"result_line=in-shape out=", "a prompt that names no review model")

    # ----- DP13 and DP5 M4: what counts as a started pass -----

    def test_dp13_a_hand_run_pass_cut_off_before_its_end_is_folded_after_the_reset(self):
        """A `ccfleet pass` run by hand whose launcher stopped before its END
        has no result file and its START went to the terminal; its session
        log, written at launch and named for its worktree, is the start."""
        wr(self.prompt, "Pass {ITEM}\n")
        r = self.cli("pass", "beta", "010", "docs/brief.md", env={**self.env, "FAKE_RESULT": "FAILED"})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        (wt,) = self.worktrees()
        for res in glob_all(os.path.join(self.tmp, "kit", "results")):
            os.remove(res)  # as if its launcher stopped before the END
        self.cfg["reset_utc"] = "2000-01-01T00:00"
        self.write_cfg()
        r = self.cli("run", "beta", "--prompt", self.fold, "--in", wt, "--item", "010")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertNotIn("RESET reached", r.stdout)

    def test_dp13_an_earlier_passs_result_file_does_not_start_a_new_worktree(self):
        """The evidence is tied to the fold's worktree: an earlier pass's
        result file on the same item, older than this worktree, is not it."""
        res = os.path.join(self.tmp, "kit", "results", "2020-01-01", "beta-030.md")
        os.makedirs(os.path.dirname(res))
        wr(res, "<!-- session s rc=0 result=FAILED -->\nan earlier pass\n")
        os.utime(res, (946684800, 946684800))
        wt = self.new_wt("beta", folder="beta-030-0101")
        self.cfg["reset_utc"] = "2000-01-01T00:00"
        self.write_cfg()
        r = self.cli("run", "beta", "--prompt", self.fold, "--in", wt, "--item", "030")
        self.assertEqual(r.returncode, cf.EXIT_RESET, r.stdout + r.stderr)
        self.assertIn(f"no pass on beta:030 started in {wt}", r.stdout)
        self.assertEqual(self.calls(), [])
        os.utime(res, None)  # the control: written after the worktree was made
        r = self.cli("run", "beta", "--prompt", self.fold, "--in", wt, "--item", "030")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_m4_a_start_line_or_record_naming_the_worktree_is_a_start(self):
        """DP5 M4: pass_started reads a drain's START lines (and, DP13, the
        session records) for this worktree. Mutant: ignore START lines, and
        the first assertion fails."""
        kit = os.path.join(self.tmp, "kit")
        cfg = {"kit_dir": kit}
        wt = os.path.join(self.tmp, "wt", "elsewhere", "beta")
        other = os.path.join(self.tmp, "wt", "another", "beta")
        os.makedirs(os.path.join(kit, "logs"))
        self.assertFalse(cf.pass_started(cfg, "beta-020", wt))
        wr(os.path.join(kit, "logs", "pass-beta-020-20300101T120000.out"),
           f"START 2030-01-01T12:00:00Z beta-020 model=m session=s wt={wt} log=/nowhere.json\n")
        self.assertTrue(cf.pass_started(cfg, "beta-020", wt))
        self.assertFalse(cf.pass_started(cfg, "beta-020", other), "a START in another worktree")
        self.assertFalse(cf.pass_started(cfg, "beta-021", wt), "a START of another label")
        os.makedirs(os.path.join(kit, "sessions"))
        wr(os.path.join(kit, "sessions", "s2.pid"), f"99999999\t1\t2030-01-01T12:00:00Z\t{other}\n")
        self.assertTrue(cf.pass_started(cfg, "beta-020", other), "a session record naming the worktree")

    # ----- DP5 M10 and DP17: the drain's end and its seal -----

    def test_m10_a_dry_drain_never_ends_the_seal(self):
        """DP5 M10: a rehearsal leaves the real run's seal. Mutant: call
        unseal on a dry drain too, and the seal is gone."""
        self.ref_queue()
        self.assertEqual(self.seal(self.GOOD).returncode, 0)
        r = self.cli("drain", "--max", "1", "--dry-run")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("DRY rehearsed launch", r.stdout)
        self.assertIn("orch-1", json.loads(rd(self.state))["seals"])

    def test_dp17_a_sigterm_to_the_driver_still_ends_its_seal(self):
        self.ref_queue()
        self.assertEqual(self.seal(self.GOOD).returncode, 0)
        out = os.path.join(self.tmp, "drain.out")
        with open(out, "w") as f:
            p = subprocess.Popen([sys.executable, TOOL, "--config", self.cfgpath, "--by", "orch-1", "drain",
                                  "--max", "1"], stdout=f, stderr=subprocess.STDOUT,
                                 env={**self.env, "FAKE_SLEEP": "3"})
        self.addCleanup(lambda: p.poll() is None and p.kill())
        self.wait_for(lambda: self.calls(), "the first pass's session")
        p.terminate()
        self.assertEqual(p.wait(timeout=60), 128 + signal.SIGTERM)
        self.assertIn("DRAIN EXIT: signal 15", rd(out))
        self.assertEqual(json.loads(rd(self.state))["seals"], {}, "the driver's end ended its seal")
        logs = os.path.join(self.tmp, "kit", "logs")
        self.wait_for(lambda: any("END " in rd(os.path.join(logs, n)) for n in os.listdir(logs)
                                  if n.startswith("pass-")), "the detached pass's end")
        self.wait_for(lambda: not self.worktrees(), "the detached pass to put its worktree away")
        time.sleep(1)  # its launcher's last lines, before tearDown removes the folder

    def test_dp17_a_dry_drain_with_a_broken_queue_is_a_queue_error(self):
        self.fill_queue(1)
        # 210/640: only the contract's refusal code reads as unsealed; exit 1 is a failure.
        for rc, code, says in (("3", 0, "DRAIN EXIT: not sealed"), ("1", cf.EXIT_SETUP, "DRAIN EXIT: queue error"),
                               ("2", cf.EXIT_SETUP, "DRAIN EXIT: queue error"),
                               ("127", cf.EXIT_SETUP, "DRAIN EXIT: queue error"),
                               (str(cf.TIMEOUT_RC), cf.EXIT_SETUP, "DRAIN EXIT: queue error")):
            r = self.cli("drain", "--max", "1", "--dry-run", env={**self.env, "FAKE_QUEUE_RC_NEXT": rc})
            self.assertEqual(r.returncode, code, rc + r.stdout + r.stderr)
            self.assertIn(says, r.stdout, rc)

    # ----- DP7: check says when queue.next names no route -----

    def test_dp7_check_says_when_queue_next_names_no_route(self):
        self.assertIn("QUEUE ROUTE: queue.next names no route", self.cli("check").stdout)
        self.ref_queue()  # the example's queue.next passes --route local
        self.assertNotIn("QUEUE ROUTE", self.cli("check").stdout)

    # ----- DP20: a drain's .out carries the date, and is still read -----

    def test_dp20_a_drains_out_file_carries_the_date_and_the_history_reads_it(self):
        self.fill_queue(1)
        self.queue_json()
        self.plan_cfg()
        r = self.cli("drain", "--max", "1")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        names = [n for n in os.listdir(os.path.join(self.tmp, "kit", "logs")) if n.startswith("pass-")]
        self.assertEqual(len(names), 1)
        self.assertRegex(names[0], r"^pass-beta-001-\d{8}T\d{6}\.out$")
        local = json.loads(self.cli("plan", "--json").stdout)["history"]["routes"]["local"]
        self.assertEqual(local["passes_seen"], 1)


# A stand-in for `gh`: answers the account listing and a repo's CLAUDE.md from the
# JSON file $FAKE_GH_DATA, and notes each call in $FAKE_GH_LOG.
FAKE_GH = textwrap.dedent("""\
    #!@PY@
    import base64, json, os, sys
    a = sys.argv[1:]
    with open(os.environ["FAKE_GH_LOG"], "a") as f:
        f.write(" ".join(a) + "\\n")
    data = json.load(open(os.environ["FAKE_GH_DATA"]))
    if a[:1] != ["api"]:
        sys.exit(9)
    path = [x for x in a if x.startswith(("users/", "user/", "repos/"))][0]
    if path.startswith(("users/", "user/")):
        if data.get("list_fails"):
            print("gh: HTTP 500", file=sys.stderr)
            sys.exit(1)
        for r in data["repos"]:
            print(json.dumps(r))
        sys.exit(0)
    slug = path[len("repos/"):-len("/contents/CLAUDE.md")]
    if slug in data.get("unreadable", []):
        print("gh: Forbidden (HTTP 403)", file=sys.stderr)
        sys.exit(1)
    text = data.get("files", {}).get(slug)
    if text is None:
        print("gh: Not Found (HTTP 404)", file=sys.stderr)
        sys.exit(1)
    print(base64.b64encode(text.encode()).decode())
    """)

FLOOR_STAMP_ONLY = ("# child\n\n<!-- stamp:begin source=docs/method/PROPAGATION.md region=floor -->\n"
                    "the floor\n<!-- stamp:end -->\n")


class PlanUnlisted(unittest.TestCase):
    """`ccfleet plan` lists each repo the config leaves out (320/1060): under
    repos_root with an atelier pin or floor stamp, and on the forge with no
    checkout. Names are fictional; `gh` is a stand-in."""

    cli, write_cfg, queue_json, plan_cfg, not_called = (EndToEnd.cli, EndToEnd.write_cfg, EndToEnd.queue_json,
                                                       EndToEnd.plan_cfg, EndToEnd.not_called)
    calls, EVIDENCE, OWED = EndToEnd.calls, EndToEnd.EVIDENCE, EndToEnd.OWED

    def setUp(self):
        EndToEnd.setUp(self)
        self.src = os.path.join(self.tmp, "src")
        for r in ("alpha", "beta"):
            sh("git", "remote", "set-url", "origin", f"https://github.com/acme/{r}.git",
               cwd=os.path.join(self.src, r))
        self.gh_data = os.path.join(self.tmp, "gh.json")
        self.gh_log = os.path.join(self.tmp, "gh.log")
        os.makedirs(os.path.join(self.tmp, "bin"))
        wr(os.path.join(self.tmp, "bin", "gh"), FAKE_GH.replace("@PY@", sys.executable))
        os.chmod(os.path.join(self.tmp, "bin", "gh"), 0o755)
        self.forge({})
        self.env = {**self.env, "PATH": os.path.join(self.tmp, "bin") + os.pathsep + os.environ["PATH"],
                    "FAKE_GH_DATA": self.gh_data, "FAKE_GH_LOG": self.gh_log}
        self.queue_json()
        self.plan_cfg()

    def tearDown(self):
        EndToEnd.tearDown(self)

    def forge(self, data):
        wr(self.gh_data, json.dumps({"repos": [], "files": {}, **data}))

    def mk(self, name, claude=None, origin=None, files=None):
        d = os.path.join(self.src, name)
        sh("git", "init", "-q", "-b", "main", d)
        if claude is not None:
            wr(os.path.join(d, "CLAUDE.md"), claude)
        for rel, text in (files or {}).items():
            os.makedirs(os.path.dirname(os.path.join(d, rel)), exist_ok=True)
            wr(os.path.join(d, rel), text)
        if origin:
            sh("git", "remote", "add", "origin", f"https://github.com/{origin}.git", cwd=d)
        return d

    def unlisted(self, *args):
        r = self.cli("plan", "--json", *args)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        return json.loads(r.stdout)["unlisted"]

    def test_a_pinned_repo_and_a_stamp_only_repo_the_config_leaves_out_are_listed(self):
        self.mk("gamma", "# gamma\npinned atelier@0123abc\n", origin="acme/gamma")
        self.mk("delta", FLOOR_STAMP_ONLY)
        self.mk("epsilon", "# epsilon\nno adoption here\n")
        self.mk("zeta")  # no CLAUDE.md at all
        disk = self.unlisted()["disk"]
        self.assertEqual(disk["state"], "checked")
        self.assertEqual({r["name"]: r["marks"] for r in disk["repos"]},
                         {"gamma": ["pin"], "delta": ["floor stamp"]})
        text = self.cli("plan").stdout
        self.assertIn("NOT IN THE CONFIG, ON DISK: 2 repo(s)", text)
        self.assertIn("gamma", text)
        self.assertIn("floor stamp", text)
        self.assertNotIn("epsilon", text)
        self.not_called()

    def test_a_listed_repo_is_never_a_miss(self):
        for r in ("alpha", "beta"):
            wr(os.path.join(self.src, r, "CLAUDE.md"), "pinned atelier@0123abc\n")
        disk = self.unlisted()["disk"]
        self.assertEqual(disk["repos"], [])
        self.assertIn("ON DISK: 0 repo(s)", self.cli("plan").stdout)

    def test_what_is_not_a_miss_is_left_out_and_said(self):
        pin = "pinned atelier@0123abc\n"
        gamma = self.mk("gamma", pin, origin="acme/gamma")
        sh("git", *GIT_ID, "commit", "-q", "--allow-empty", "-m", "i", cwd=gamma)
        sh("git", "worktree", "add", "-q", "--detach", os.path.join(self.src, "gamma-wt"), cwd=gamma)
        wr(os.path.join(self.src, "gamma-wt", "CLAUDE.md"), pin)
        self.mk("atelier-clone", pin, files={"tools/pins.py": "# x\n", "docs/method/PROPAGATION.md": "# x\n"})
        self.mk("alpha-again", pin, origin="acme/alpha")
        self.mk("their-thing", pin, origin="someone-else/thing")
        disk = self.unlisted()["disk"]
        self.assertEqual([r["name"] for r in disk["repos"]], ["gamma"])
        self.assertEqual(disk["skipped"], {"worktree": ["gamma-wt"], "atelier": ["atelier-clone"],
                                           "duplicate of a listed repo": ["alpha-again"],
                                           "another owner's": ["their-thing"]})
        text = self.cli("plan").stdout
        self.assertIn("left out, not a miss:", text)
        self.assertIn("worktree: gamma-wt", text)

    def test_the_forge_is_not_read_without_fetch_and_the_plan_says_so(self):
        self.mk("gamma", "pinned atelier@0123abc\n", origin="acme/gamma")
        un = self.unlisted()
        self.assertEqual(un["forge"]["state"], "not checked")
        self.assertIn("--fetch", un["forge"]["why"])
        self.assertFalse(os.path.exists(self.gh_log), "no network call without --fetch")
        text = self.cli("plan").stdout
        self.assertIn("ON THE FORGE: not checked", text)
        self.assertIn("not checked: whether any is archived or a fork", text)

    def test_with_fetch_the_forge_names_repos_with_no_checkout_and_exempts_archived_and_forks(self):
        self.mk("gamma", "pinned atelier@0123abc\n", origin="acme/gamma")
        self.mk("old", "pinned atelier@0123abc\n", origin="acme/old")
        self.mk("forked", "pinned atelier@0123abc\n", origin="acme/forked")
        listing = [{"full_name": f"acme/{n}", "archived": n in ("old", "oldforge"), "fork": n in ("forked", "forkonly")}
                   for n in ("alpha", "beta", "gamma", "old", "forked", "ghost", "quiet", "blocked", "oldforge",
                             "forkonly", "atelier")]
        self.forge({"repos": listing, "files": {"acme/ghost": "pinned atelier@0123abc\n",
                                                "acme/quiet": "# nothing\n", "acme/oldforge": "atelier@0123abc\n",
                                                "acme/forkonly": "atelier@0123abc\n"},
                    "unreadable": ["acme/blocked"]})
        un = self.unlisted("--fetch")
        self.assertEqual(un["forge"]["state"], "checked")
        self.assertEqual(un["forge"]["repos"], [{"slug": "acme/ghost", "marks": ["pin"]}])
        self.assertEqual(un["forge"]["unread"], ["acme/blocked"])
        self.assertEqual([r["name"] for r in un["disk"]["repos"]], ["gamma"])
        self.assertEqual(un["disk"]["skipped"], {"archived": ["old"], "fork": ["forked"]})
        self.assertTrue(un["disk"]["archive_checked"])
        log = rd(self.gh_log)
        for slug in ("alpha", "beta", "gamma", "old", "forked", "oldforge", "forkonly", "atelier"):
            self.assertNotIn(f"repos/acme/{slug}/contents", log, f"{slug} needs no read")
        self.assertTrue(all(l.startswith("api ") for l in log.splitlines()), "the forge is only read")
        text = self.cli("plan", "--fetch").stdout
        self.assertIn("1 repo(s) carrying an atelier pin or floor stamp", text)
        self.assertIn("acme/ghost", text)
        self.assertIn("unknown, CLAUDE.md not readable: acme/blocked", text)
        self.not_called()

    def test_an_unreadable_forge_is_unknown_never_none(self):
        self.forge({"list_fails": True})
        un = self.unlisted("--fetch")
        self.assertEqual(un["forge"]["state"], "unknown")
        self.assertEqual(un["forge"]["repos"], [])
        text = self.cli("plan", "--fetch").stdout
        self.assertIn("ON THE FORGE: unknown (", text)
        self.assertNotIn("ON THE FORGE (acme", text)

    def test_no_owner_to_ask_the_forge_about_is_unknown(self):
        for r in ("alpha", "beta"):
            sh("git", "remote", "set-url", "origin", os.path.join(self.tmp, "remotes", r + ".git"),
               cwd=os.path.join(self.src, r))
        un = self.unlisted("--fetch")
        self.assertEqual(un["forge"]["state"], "unknown")
        self.assertIn("owner", un["forge"]["why"])
        self.assertFalse(os.path.exists(self.gh_log))

    def test_atelier_tools_that_cannot_be_loaded_make_both_halves_unknown(self):
        self.cfg["vars"]["ATELIER"] = os.path.join(self.tmp, "no-such-atelier")
        self.write_cfg()
        un = self.unlisted("--fetch")
        for half in ("disk", "forge"):
            self.assertEqual(un[half]["state"], "unknown", half)
            self.assertEqual(un[half]["repos"], [])
        self.assertIn("ON DISK: unknown (", self.cli("plan").stdout)

    def test_the_plan_writes_nothing_under_repos_root(self):
        self.mk("gamma", "pinned atelier@0123abc\n", origin="acme/gamma")
        before = sorted(os.path.join(d, n) for d, _, fs in os.walk(self.src) for n in fs + [d]
                        if ".git" not in d.split(os.sep))
        self.cli("plan", "--fetch")
        after = sorted(os.path.join(d, n) for d, _, fs in os.walk(self.src) for n in fs + [d]
                       if ".git" not in d.split(os.sep))
        self.assertEqual(before, after)


# A stand-in for ccclose: answers `--session ID --root DIR --json` from the
# JSON file $STUB_DATA (keyed by session id) and notes each call, with the
# niceness it ran at, in $STUB_REC. Exits 1 on a failing verdict, as ccclose does.
# It reads the niceness with getpriority, never os.nice(0): on macOS nice(0)
# raises PermissionError in a process that is already niced (210/790).
FAKE_CCCLOSE = textwrap.dedent("""\
    #!@PY@
    import json, os, sys
    a = sys.argv[1:]
    sid, root = a[a.index("--session") + 1], a[a.index("--root") + 1]
    with open(os.environ["STUB_REC"], "a") as f:
        f.write(json.dumps({"argv": a, "nice": os.getpriority(os.PRIO_PROCESS, 0)}) + "\\n")
    r = json.load(open(os.environ["STUB_DATA"])).get(sid)
    if r is None:
        print("no such session", file=sys.stderr)
        sys.exit(2)
    print(json.dumps(r))
    sys.exit(1 if r["verdict"]["status"] == "fail" else 0)
    """)


def stub_reading(status, checks, found=True):
    """The parts of a `ccclose --json` reading that ccfleet close reads."""
    return {"tool": "ccclose", "session": {"found": found, "why": None if found else "no transcript found"},
            "checks": [{"id": i, "label": l, "status": s, "summary": m, "items": [], "itemsTotal": 0}
                       for i, l, s, m in checks],
            "otherRepos": {"known": True, "items": []}, "verdict": {"status": status}}


RECORD_OK = ("session-record", "Session record written", "pass", "1 commit(s) to docs/sessions/ in the window")
RECORD_MISSING = ("session-record", "Session record written", "fail",
                  "no commit in the window adds a session file under docs/sessions/")
TREE_DIRTY = ("tree", "Working tree clean", "fail", "2 uncommitted change(s)")


class ReviewBar(unittest.TestCase):
    """460/110: no brief-writer starts for an item whose bar is unanswered or
    answered no, read from the mainline, not the checkout."""
    ITEM = "docs/roadmap/010-now/020-item.md"
    OWED = "  - **Review bar:** owed · 2027-01-02 · by abc12345\n"

    # EndToEnd's fixture without its tests, which a subclass would run again.
    write_cfg, cli, calls, tearDown = EndToEnd.write_cfg, EndToEnd.cli, EndToEnd.calls, EndToEnd.tearDown

    def setUp(self):
        EndToEnd.setUp(self)
        self.brief = os.path.join(self.tmp, "brief-prompt.md")
        wr(self.brief, "Brief {ITEM} of {REPO} from {SOURCE}. {LANDING}\n")

    def item(self, text, push=True):
        prim = os.path.join(self.tmp, "src", "beta")
        os.makedirs(os.path.dirname(os.path.join(prim, self.ITEM)), exist_ok=True)
        wr(os.path.join(prim, self.ITEM), text)
        if push:
            sh("git", "add", self.ITEM, cwd=prim)
            sh("git", *GIT_ID, "commit", "-q", "-m", "item", cwd=prim)
            sh("git", "push", "-q", "origin", "HEAD:main", cwd=prim)

    def brief_run(self, *more):
        return self.cli("run", "beta", "--prompt", more[0] if more else self.brief,
                        "--set", "ITEM=010/020", "--set", "SOURCE=" + self.ITEM)

    def test_an_item_with_no_answer_or_a_no_starts_nothing(self):
        for text, said in (("- [ ] **A gate**\n  - Re-check owed.\n", "no answer recorded"),
                           ("- [ ] **A gate**\n  - **Review bar:** not-owed · 2027-01-02\n", "not-owed")):
            self.item(text)
            r = self.brief_run()
            self.assertEqual(r.returncode, cf.EXIT_GUARD, r.stdout + r.stderr)
            self.assertIn(said, r.stdout + r.stderr)
        self.assertEqual(self.calls(), [])

    def test_an_owed_answer_starts_the_writer(self):
        self.item("- [ ] **A gate**\n" + self.OWED)
        self.assertEqual(self.brief_run().returncode, 0)
        self.assertEqual(len(self.calls()), 1)

    def test_an_answer_not_yet_on_the_mainline_does_not_count(self):
        self.item("- [ ] **A gate**\n")
        self.item("- [ ] **A gate**\n" + self.OWED, push=False)
        self.assertEqual(self.brief_run().returncode, cf.EXIT_GUARD)
        self.assertEqual(self.calls(), [])

    def test_other_prompts_are_not_asked(self):
        self.assertEqual(self.brief_run(self.prompt).returncode, 0)


class FleetClose(unittest.TestCase):
    """`ccfleet close`: walk <kit_dir>/logs, run ccclose per session, print one
    table. Three sessions in two throwaway repos, a stub ccclose. Names are
    fictional."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="ccfleet-close-")
        self.addCleanup(subprocess.run, ["rm", "-rf", self.tmp])
        t = self.tmp
        self.world = os.path.join(t, "world")  # everything ccfleet close may not touch
        self.aside = os.path.join(t, "aside")  # the stub's own notes and data
        self.kit = os.path.join(self.world, "kit")
        self.logs = os.path.join(self.kit, "logs")
        self.src = os.path.join(self.world, "src")
        for d in (self.logs, self.src, self.aside):
            os.makedirs(d)
        for r in ("alpha", "beta"):
            sh("git", "init", "-q", "-b", "main", os.path.join(self.src, r))
        self.stub = os.path.join(self.aside, "ccclose")
        wr(self.stub, FAKE_CCCLOSE.replace("@PY@", sys.executable))
        os.chmod(self.stub, 0o755)
        self.rec, self.data = os.path.join(self.aside, "rec.jsonl"), os.path.join(self.aside, "data.json")
        self.cfgpath = os.path.join(self.aside, "cfg.json")
        wr(self.cfgpath, json.dumps({"kit_dir": self.kit, "repos_root": self.src,
                                     "worktrees_root": os.path.join(self.world, "wt"), "default_model": "m"}))
        self.readings = {}
        # A drain's pass: its START and END in pass-*.out, its log and its .end file.
        self.add_log("alpha-010-1000-20261130T100000.json", "sid-pass", out="pass-alpha-010-20261130T100000.out",
                     start="START 2026-11-30T10:00:00Z alpha-010 model=m session=sid-pass "
                           f"wt={self.world}/wt/alpha-010-1000/alpha log=LOG")
        # A resume: no .out, so its repo is read from the log's name.
        self.add_log("resume-alpha-010-20261130T110000.json", "sid-fail")
        # A fold into the second pass's worktree: its repo is the folder's name.
        self.add_log("beta-020-1030-in-20261130T120000.json", "sid-norec")
        self.readings = {"sid-pass": stub_reading("pass", [RECORD_OK]),
                         "sid-fail": stub_reading("fail", [TREE_DIRTY, RECORD_OK]),
                         "sid-norec": stub_reading("fail", [RECORD_MISSING])}

    def add_log(self, name, sid, out=None, start=None, end=True):
        path = os.path.join(self.logs, name)
        wr(path, json.dumps({"session_id": sid, "result": "x"}))
        if end:
            wr(path + ".end", f"END 2026-11-30T10:30:00Z rc=0 result=DONE session={sid} models=- review_model=- "
                              f"result_line=in-shape out=x\n")
        if out:
            wr(os.path.join(self.logs, out), start.replace("LOG", path) + "\n" if start else "")

    def snapshot(self):
        """Every file under the world: path, size, mtime, content."""
        snap = {}
        for p in glob_all(self.world):
            st = os.stat(p)
            snap[p] = (st.st_size, st.st_mtime_ns, rd(p) if p.endswith((".json", ".out", ".end")) else None)
        return snap

    def close(self, *args, readings=None):
        wr(self.data, json.dumps(self.readings if readings is None else readings))
        out, err = io.StringIO(), io.StringIO()
        env = {"STUB_REC": self.rec, "STUB_DATA": self.data}
        with mock.patch.object(cf, "ccclose_bin", return_value=self.stub), mock.patch.dict(os.environ, env), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = cf.main(["--config", self.cfgpath, "close", *args])
        return rc, out.getvalue(), err.getvalue()

    def calls(self):
        return [json.loads(l) for l in rd(self.rec).splitlines()] if os.path.exists(self.rec) else []

    def test_the_table_the_exit_code_and_the_repos_with_no_record(self):
        before = self.snapshot()
        rc, out, err = self.close()
        self.assertEqual(rc, 1, out + err)
        lines = {l.split()[0]: l for l in out.splitlines() if l.startswith("sid-")}
        self.assertEqual(sorted(lines), ["sid-fail", "sid-norec", "sid-pass"])
        self.assertIn("alpha", lines["sid-pass"])
        self.assertIn("alpha-010", lines["sid-pass"])
        self.assertIn("✅", lines["sid-pass"])
        self.assertIn("❌", lines["sid-fail"])
        self.assertIn("Working tree clean", lines["sid-fail"])
        self.assertNotIn("Session record written", lines["sid-fail"])
        self.assertIn("beta", lines["sid-norec"])
        self.assertIn("Session record written", lines["sid-norec"])
        self.assertIn("NO SESSION RECORD: beta", out)
        self.assertNotIn("NO SESSION RECORD: alpha", out, "one passing record is a record")
        self.assertIn("CLOSE: 3 session(s) · 1 ✅ · 0 ⚠️ · 2 ❌ · 0 running "
                      "· 1 repo(s) with no session record", out)
        self.assertEqual(self.snapshot(), before, "close writes nothing")

    def test_ccclose_is_run_in_order_niced_json_against_each_repos_checkout(self):
        self.close()
        calls = self.calls()
        self.assertEqual([c["argv"][1] for c in calls], ["sid-pass", "sid-fail", "sid-norec"])
        for c, repo in zip(calls, ("alpha", "alpha", "beta")):
            self.assertEqual(c["argv"], ["--session", c["argv"][1], "--root", os.path.join(self.src, repo),
                                         "--json"])
            self.assertGreater(c["nice"], os.getpriority(os.PRIO_PROCESS, 0), "run under nice")

    def test_the_stub_reads_its_niceness_without_calling_nice(self):
        # 210/790: os.nice(0) raises PermissionError on macOS in an already-niced
        # process, so the stub must not call it. Run the stub with os.nice made to
        # raise, as that process does, and with getpriority as the only way to read.
        wr(self.data, json.dumps(self.readings))
        guard = ("import os, runpy, sys\n"
                 "def no_nice(*a):\n    raise PermissionError(1, 'Operation not permitted')\n"
                 "os.nice = no_nice\n"
                 "sys.argv = sys.argv[1:]\n"
                 "runpy.run_path(sys.argv[0], run_name='__main__')\n")
        env = dict(os.environ, STUB_REC=self.rec, STUB_DATA=self.data)
        r = subprocess.run([sys.executable, "-c", guard, self.stub, "--session", "sid-pass", "--root", self.src,
                            "--json"], capture_output=True, text=True, env=env)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual(self.calls()[0]["nice"], os.getpriority(os.PRIO_PROCESS, 0))

    def test_no_failure_exits_0(self):
        self.readings["sid-fail"] = stub_reading("pass", [RECORD_OK])
        self.readings["sid-norec"] = stub_reading("warn", [("tree", "Working tree clean", "warn", "unknown")])
        rc, out, _ = self.close()
        self.assertEqual(rc, 0, out)
        self.assertIn("1 ⚠️", out.splitlines()[-1])
        self.assertIn("unknown or partial: Working tree clean", out)

    def test_json_output(self):
        rc, out, _ = self.close("--json")
        self.assertEqual(rc, 1)
        data = json.loads(out)
        self.assertEqual(data["summary"], {"sessions": 3, "pass": 1, "warn": 0, "fail": 2, "running": 0,
                                           "repos_without_record": 1})
        self.assertEqual([r["session"] for r in data["sessions"]], ["sid-pass", "sid-fail", "sid-norec"])
        self.assertEqual(data["repos_without_record"][0]["repo"], "beta")

    def test_a_session_still_running_is_running_not_failed(self):
        self.add_log("alpha-030-1300-20261130T130000.json", "sid-live", end=False)
        child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)", "sid-live"])
        self.addCleanup(lambda: (child.kill(), child.wait()))
        os.makedirs(os.path.join(self.kit, "sessions"))
        pidfile = os.path.join(self.kit, "sessions", "sid-live.pid")
        wr(pidfile, f"{child.pid}\t{os.getpid()}\t2026-11-30T13:00:00Z\t/x\n")
        before = self.snapshot()
        rc, out, _ = self.close("--day", "2026-11-30", readings={
            **self.readings, "sid-fail": stub_reading("pass", [RECORD_OK]),
            "sid-norec": stub_reading("pass", [RECORD_OK])})
        self.assertEqual(rc, 0, out)
        live = next(l for l in out.splitlines() if l.startswith("sid-live"))
        self.assertIn("running", live)
        self.assertNotIn("❌", live)
        self.assertIn("RUNNING: 1 session(s)", out)
        self.assertNotIn("sid-live", [c["argv"][1] for c in self.calls()], "a live session is not checked")
        self.assertTrue(os.path.exists(pidfile), "a close never tidies a record")
        self.assertEqual(self.snapshot(), before)

    def test_no_end_line_and_not_running_is_still_checked_and_said(self):
        self.add_log("alpha-030-1300-20261130T130000.json", "sid-cut", end=False)
        self.readings["sid-cut"] = stub_reading("pass", [RECORD_OK])
        rc, out, _ = self.close()
        cut = next(l for l in out.splitlines() if l.startswith("sid-cut"))
        self.assertIn("no END line", cut)
        self.assertIn("sid-cut", [c["argv"][1] for c in self.calls()])

    def test_a_session_that_cannot_be_checked_is_a_warning_with_its_reason(self):
        self.add_log("zeta-1-1000-20261130T140000.json", "sid-nowhere")  # no repo named zeta under repos_root
        wr(os.path.join(self.logs, "alpha-040-1400-20261130T141500.json"), "{}")  # no id anywhere
        rc, out, _ = self.close()
        self.assertEqual(rc, 1)  # the other failures stand
        self.assertIn("cannot check: no repo under repos_root", out)
        self.assertIn("cannot check: the log names no session id", out)
        self.assertIn("2 ⚠️", out.splitlines()[-1])

    def test_a_ccclose_that_gives_no_json_is_a_failure_not_a_pass(self):
        rc, out, _ = self.close(readings={"sid-pass": self.readings["sid-pass"]})
        lines = {l.split()[0]: l for l in out.splitlines() if l.startswith("sid-")}
        self.assertIn("ccclose gave no JSON (exit 2)", lines["sid-fail"])
        self.assertEqual(rc, 1)

    def test_a_transcript_ccclose_could_not_find_is_named(self):
        self.readings["sid-pass"] = stub_reading("warn", [], found=False)
        _, out, _ = self.close()
        line = next(l for l in out.splitlines() if l.startswith("sid-pass"))
        self.assertIn("no transcript (no transcript found)", line)

    def test_since_and_day_keep_the_logs_begun_in_the_window(self):
        _, out, _ = self.close("--since", "2026-11-30T10:30")
        self.assertEqual(sorted(l.split()[0] for l in out.splitlines() if l.startswith("sid-")),
                         ["sid-fail", "sid-norec"])
        _, out, _ = self.close("--day", "2026-12-01")
        self.assertIn("CLOSE: 0 session(s)", out)
        _, out, _ = self.close("--day", "2026-11-30")
        self.assertIn("CLOSE: 3 session(s)", out)

    def test_usage_and_setup_refusals_exit_64(self):
        for args in (("--since", "last tuesday"), ("--day", "30/11/2026"), ("--since", "2026-11-30", "--day",
                                                                          "2026-11-30")):
            rc, _, err = self.close(*args)
            self.assertEqual(rc, cf.EXIT_USAGE, args)
            self.assertIn("ccfleet:", err)
        subprocess.run(["rm", "-rf", self.logs])
        rc, _, err = self.close()
        self.assertEqual((rc, "no logs folder" in err), (cf.EXIT_USAGE, True))
        os.makedirs(self.logs)
        with mock.patch.object(cf, "ccclose_bin", return_value=os.path.join(self.aside, "gone")), \
                contextlib.redirect_stderr(io.StringIO()) as err:
            rc = cf.main(["--config", self.cfgpath, "close"])
        self.assertEqual(rc, cf.EXIT_USAGE)
        self.assertIn("ccclose is not beside ccfleet", err.getvalue())

    def test_the_production_ccclose_is_the_file_beside_ccfleet(self):
        self.assertEqual(cf.ccclose_bin(), os.path.join(os.path.realpath(HERE), "ccclose"))
        self.assertTrue(os.path.isfile(cf.ccclose_bin()))

    def test_empty_logs_say_so_and_exit_0(self):
        subprocess.run(["rm", "-rf", self.logs])
        os.makedirs(self.logs)
        rc, out, _ = self.close()
        self.assertEqual(rc, 0)
        self.assertIn("CLOSE: 0 session(s)", out)


def glob_all(root):
    return [os.path.join(d, f) for d, _, fs in os.walk(root) for f in fs]


if __name__ == "__main__":
    unittest.main()
