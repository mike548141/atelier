"""Tests for `ccfleet status` (320/1150): one reading of a long run, its budgets,
the computer and the processes. The machine's commands are stubbed, so the
macOS readings are tested on any system; the Linux ones read files the tests
write. No network, no real Claude session. Every repo name here is fictional."""
import contextlib
import datetime as dt
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import test_ccfleet as base  # noqa: E402  (its classes are borrowed, not imported, so they run once)

cf, TOOL, wr, rd = base.cf, base.TOOL, base.wr, base.rd
REAL_QUICK, REAL_USAGE = cf.quick, cf.read_usage

# What macOS prints, with the trap the tool exists to miss: the warning lines
# read clear while the speed limit does not.
THERM = ("Note: No thermal warning level has been recorded\nNote: No performance warning level has been recorded\n"
         "\tCPU_Scheduler_Limit \t= 100\n\tCPU_Available_CPUs \t= 12\n\tCPU_Speed_Limit \t= %s\n")
IOSTAT = ("      cpu    load average\n us sy id   1m   5m   15m\n 1 1 98  7.85 7.81 9.44\n 34 25 41  7.85 7.81 9.44\n")
SWAP = "total = 4096.00M  used = 3295.25M  free = 800.75M  (encrypted)\n"
BATT = "Now drawing from 'AC Power'\n -InternalBattery-0 (id=1)\t87%; charging; 0:40 remaining present: true\n"
IOREG = ('    | |   "PerformanceStatistics" = {"Device Utilization %"=28,"Renderer Utilization %"=21}\n'
         '    | |   "PerformanceStatistics" = {"Device Utilization %"=3,"Tiler Utilization %"=0}\n')
USAGE = {"all models": {"used_pct": 71, "resets": "Dec 14 at 12pm (Pacific/Auckland)"},
         "Fable": {"used_pct": 63, "resets": "Dec 14 at 12pm (Pacific/Auckland)"}}


def ago(seconds):
    return cf.now_utc() - dt.timedelta(seconds=seconds)


def touch(path, seconds):
    t = time.time() - seconds
    os.utime(path, (t, t))


class StatusBase(unittest.TestCase):
    def setUp(self):
        self.tmp = os.path.realpath(tempfile.mkdtemp(prefix="ccfleet-status-"))
        self.addCleanup(subprocess.run, ["rm", "-rf", self.tmp])
        self.conf = os.path.join(self.tmp, "claude-config")
        self.kit = os.path.join(self.tmp, "kit")
        self.logs = os.path.join(self.kit, "logs")
        for d in (self.logs, os.path.join(self.tmp, "src", "alpha")):
            os.makedirs(d)
        self.cfgpath = os.path.join(self.tmp, "cfg.json")
        self.cfg = {"kit_dir": self.kit, "repos_root": os.path.join(self.tmp, "src"),
                    "worktrees_root": os.path.join(self.tmp, "wt"), "default_model": "m"}
        self.said = {"pmset -g therm": (THERM % 100, ""), "iostat": (IOSTAT, ""), "sysctl": (SWAP, ""),
                     "pmset -g batt": (BATT, ""), "ioreg": (IOREG, "")}
        self.headroom = {"load": (3.0, 4.0, 5.0), "mem_pct": 62, "disk_gb": 84}
        self.usage = mock.Mock(return_value=(USAGE, ""))
        env = {k: v for k, v in os.environ.items() if k != "CCFLEET_CONFIG"}
        env["CLAUDE_CONFIG_DIR"] = self.conf
        for p in (mock.patch.dict(os.environ, env, clear=True),
                  mock.patch.object(cf.sys, "platform", "darwin"),
                  mock.patch.object(cf, "quick", side_effect=self.quick),
                  mock.patch.object(cf, "read_headroom", side_effect=lambda cfg, timeout=20: dict(self.headroom)),
                  mock.patch.object(cf, "read_usage", self.usage)):
            p.start()
            self.addCleanup(p.stop)

    def quick(self, argv, timeout=cf.MACHINE_TIMEOUT):
        self.assertLessEqual(timeout, cf.MACHINE_TIMEOUT)
        if argv[0] == "ps":
            return REAL_QUICK(argv, timeout)
        return next(v for k, v in self.said.items() if " ".join(argv).startswith(k))

    def status(self, *args, config=True, rc=0):
        wr(self.cfgpath, json.dumps(self.cfg))
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            got = cf.main([*(["--config", self.cfgpath] if config else []), "status", *args])
        self.assertEqual(got, rc, out.getvalue() + err.getvalue())
        return out.getvalue() + err.getvalue()

    def data(self, *args, **kw):
        return json.loads(self.status("--json", *args, **kw))

    def process(self, *words):
        p = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)", *words])
        self.addCleanup(lambda: (p.kill(), p.wait()))
        return p

    def log(self, label, sid, result="DONE", began=600, ended=60, rc=0, cost=None, name=None):
        """A session log in the kit: ended with `result`, or (None) with no END line."""
        stamp = f"{ago(began):%Y%m%dT%H%M%S}"
        path = os.path.join(self.logs, f"{name or label + '-0925'}-{stamp}.json")
        wr(path, "" if result is None else json.dumps({"session_id": sid, "result": "x", "total_cost_usd": cost}))
        wr(os.path.join(self.logs, f"pass-{label}-{stamp}.out"),
           f"START 2026-12-13T09:25:24Z {label} model=m session={sid} wt={self.tmp}/wt/{label}-0925/alpha log={path}\n")
        if result is not None:
            wr(path + ".end", f"END 2026-12-13T10:00:00Z rc={rc} result={result} session={sid} models=- "
                              f"review_model=- result_line=in-shape out=x\n")
            touch(path + ".end", ended)
        touch(path, ended if result is not None else began)
        return path

    def running(self, label, sid, began=600, wrote=5):
        """A session that runs: its empty log, its process record and its transcript."""
        path = self.log(label, sid, None, began)
        p = self.process(sid)
        wr_in(os.path.join(self.kit, "sessions", sid + ".pid"), f"{p.pid}\t1\t2026-12-13T09:25:24Z\t/x\n")
        t = os.path.join(self.conf, "projects", "-enc", sid + ".jsonl")
        wr_in(t, "{}\n")
        touch(t, wrote)
        return path, t

    def driver(self, log, began=1200, wrote=60, max_n=2):
        p = self.process("ccfleet")
        wr(os.path.join(self.kit, "driver.pid"), str(p.pid))
        touch(os.path.join(self.kit, "driver.pid"), began)
        wr(os.path.join(self.kit, "driver.log"), log)
        touch(os.path.join(self.kit, "driver.log"), wrote)
        wr(os.path.join(self.kit, "max"), f"{max_n}\n")
        return p


def wr_in(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    wr(path, text)


class NoConfig(StatusBase):
    def test_the_computer_and_the_budgets_are_read_with_no_config(self):
        out = self.status(config=False)
        for text in ("RUN: not given", "Week used: 71% all models · 63% Fable",
                     "Resets Dec 14 at 12pm (Pacific/Auckland); read under a minute ago",
                     "CPU speed limit: 100% (full speed) · CPU in use: 59% · load 3.0/4.0/5.0 on",
                     "Memory free: 62% · swap used: 3.2 of 4 GB · disk free: 84 GB", "Power: mains · battery: 87%",
                     "PROCESSES: none to check"):
            self.assertIn(text, out)

    def test_the_json_has_every_section_and_utc_times(self):
        d = self.data(config=False)
        self.assertEqual(sorted(d), ["at", "machine", "meter", "own_run", "run", "starts_stop_at", "trend"])
        self.assertIsNone(d["run"])
        self.assertEqual(sorted(d["machine"]), sorted(["at", "cpus", "why", *cf.MACHINE_KEYS]))
        self.assertRegex(d["at"], r"^\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ$")
        self.assertEqual(d["meter"]["meters"], USAGE)

    def test_flags_that_read_a_ccfleet_run_need_a_config(self):
        self.assertIn("give --config", self.status("--since", "2026-12-13", config=False, rc=cf.EXIT_USAGE))
        self.assertIn("--since must be", self.status("--since", "yesterday", rc=cf.EXIT_USAGE))


class Told(StatusBase):
    """430/010 (c): a pass whose orchestrator sent its reviewer cost, budget or time
    words is listed, to look at, never as a bad end."""

    def end_told(self, path, told):
        end = path + ".end"
        wr(end, rd(end).replace(" review_model=- ", f" review_model=- told={told} "))

    def test_a_told_pass_is_listed_apart_and_changes_no_result(self):
        self.end_told(self.log("alpha-010-1", "s1", "DONE"), "budget,time")
        self.log("alpha-010-2", "s2", "DONE")  # an END line written before the field existed
        self.end_told(self.log("alpha-010-3", "s3", "DONE"), "-")
        self.end_told(self.log("alpha-010-4", "s4", "FAILED"), "cost")
        d = self.data()["run"]
        self.assertEqual(d["told"], [{"label": "alpha-010-1", "words": "budget,time"},
                                     {"label": "alpha-010-4", "words": "cost"}])
        self.assertEqual((d["results"], d["not_clean"]), ({"DONE": 3, "FAILED": 1},
                                                          [{"label": "alpha-010-4", "result": "FAILED"}]),
                         "the verdicts are as they were")
        out = self.status()
        self.assertIn("👀 2 whose reviewer was sent cost, budget or time words (to look at, no verdict): "
                      "alpha-010-1 (budget,time), alpha-010-4 (cost)", out)
        self.assertIn("⚠️ 1 to look at: alpha-010-4 (FAILED)", out)

    def test_nothing_told_says_nothing(self):
        self.log("alpha-010-1", "s1", "DONE")
        self.assertEqual(self.data()["run"]["told"], [])
        self.assertNotIn("👀", self.status())

    def test_the_close_record_carries_it(self):
        self.end_told(self.log("alpha-010-1", "s1", "DONE"), "time")
        self.log("alpha-010-2", "s2", "DONE")
        recs = {r["session"]: r["end"] for r in cf.close_log_records(cf.load_config(self.write_conf()))}
        self.assertEqual((recs["s1"]["told"], recs["s2"]["told"]), ("time", None))

    def write_conf(self):
        wr(self.cfgpath, json.dumps(self.cfg))
        return self.cfgpath


class HeldCeiling(StatusBase):
    """The governor's working ceiling beside the maximum (320/980)."""

    def test_status_shows_the_working_ceiling_beside_the_maximum_and_why(self):
        self.driver("09:24Z drain up: max 4, gate {}\n", max_n=4)
        out = self.status()
        self.assertIn("(most at once: 4)", out, "no ceiling file: the maximum alone")
        d = self.data()["run"]
        self.assertEqual((d["most_at_once"], d["ceiling_in_force"], d["ceiling_why"]), (4, None, None))
        wr(os.path.join(self.kit, "ceiling"), json.dumps(
            {"in_force": 2, "max": 4, "working": 2, "pace": None, "why": "strained: the CPU speed limit is 80%"}))
        self.assertIn("(most at once: 4; held to 2 now: strained: the CPU speed limit is 80%)", self.status())
        d = self.data()["run"]
        self.assertEqual((d["most_at_once"], d["ceiling_in_force"], d["ceiling_why"]),
                         (4, 2, "strained: the CPU speed limit is 80%"), "fields are added, none renamed")
        wr(os.path.join(self.kit, "ceiling"), json.dumps({"in_force": 4, "max": 4, "working": 4, "pace": None, "why": ""}))
        self.assertIn("(most at once: 4)", self.status(), "equal to the maximum: nothing to say")
        for bad in ("{half", "[1]", json.dumps({"in_force": "2"}), json.dumps({"in_force": True})):
            wr(os.path.join(self.kit, "ceiling"), bad)
            self.assertIn("(most at once: 4)", self.status(), bad)

    def test_a_driver_with_its_working_ceiling_full_is_not_called_quiet(self):
        self.driver("09:24Z drain up: max 4, gate {}\n", max_n=4, wrote=3600)
        self.running("alpha-010-1", "s1")
        self.running("alpha-010-2", "s2")
        self.assertIn("with a slot free", self.status(), "two running under a maximum of 4")
        wr(os.path.join(self.kit, "ceiling"), json.dumps({"in_force": 2, "max": 4, "why": "x"}))
        out = self.status()
        self.assertIn("every slot in use", out)
        self.assertNotIn("with a slot free", out)


class MachineOnly(StatusBase):
    """`status --machine` (490/120): the one computer reading, for a tool such as
    ccopen that wants nothing else, and so does not wait on the meter."""

    def test_it_prints_the_computer_and_asks_for_nothing_else(self):
        d = self.data("--machine", config=False)
        self.assertEqual(sorted(d), ["at", "machine"])
        self.assertEqual(sorted(d["machine"]), sorted(["at", "cpus", "why", *cf.MACHINE_KEYS]))
        self.assertEqual(d["machine"]["load"], [3.0, 4.0, 5.0])
        self.assertEqual(d["machine"]["mem_pct"], 62)
        self.usage.assert_not_called()
        self.assertFalse(os.path.exists(os.path.join(self.conf, "ccfleet")), "nothing is kept: no meter, no history")
        out = self.status("--machine", config=False)
        self.assertIn("COMPUTER", out)
        self.assertIn("Memory free: 62%", out)
        for absent in ("BUDGETS", "RUN:", "PROCESSES", "Last hour"):
            self.assertNotIn(absent, out)

    def test_a_value_it_cannot_read_is_null_with_its_reason(self):
        self.headroom["mem_pct"] = None
        m = self.data("--machine", config=False)["machine"]
        self.assertIsNone(m["mem_pct"])
        self.assertEqual(m["why"]["mem_pct"], "cannot be read")

    def test_it_takes_no_other_flag(self):
        for extra in (["--fresh"], ["--since", "2026-12-13"], ["--run-file", "/x"]):
            self.assertIn("reads the computer only", self.status("--machine", *extra, config=False, rc=cf.EXIT_USAGE))
        self.assertIn("reads the computer only", self.status("--machine", rc=cf.EXIT_USAGE))


class Machine(StatusBase):
    def test_the_gpu_is_the_busiest_accelerator_and_only_a_figure(self):
        """The GPU's use is shown and never held on: the busiest of several
        accelerators, read without root; one that prints none is not reported
        or unknown with its reason, never a zero."""
        m = cf.read_machine()
        self.assertEqual(m["gpu_use_pct"], 28)
        self.assertIn("GPU in use: 28%", self.status(config=False))
        gate = {"max_load": 9, "min_mem_pct": 25, "min_disk_gb": 20, "min_cpu_speed_pct": 70}
        self.assertTrue(cf.gate_ok(gate, {**m, "gpu_use_pct": 100}), "a busy GPU holds no start")
        self.said["ioreg"] = ("no figures here\n", "")
        self.assertEqual(cf.read_machine()["why"]["gpu_use_pct"], cf.NOT_REPORTED)
        self.said["ioreg"] = (None, "cannot run ioreg (No such file or directory)")
        self.assertIn("GPU in use: unknown (cannot run ioreg", self.status(config=False))
        with mock.patch.object(cf.sys, "platform", "linux"):
            self.assertEqual(cf.machine_gpu(), ({}, {"gpu_use_pct": cf.NOT_REPORTED}))

    def test_the_gate_holds_on_a_slow_cpu_and_not_on_one_that_reports_none(self):
        m = {**cf.read_machine(), "cpu_speed_pct": 69}
        gate = {"max_load": 99, "min_mem_pct": 25, "min_disk_gb": 20, "min_cpu_speed_pct": 70}
        self.assertFalse(cf.gate_ok(gate, m))
        self.assertTrue(cf.gate_ok(gate, {**m, "cpu_speed_pct": 70}), "at the floor is not under it")
        self.assertTrue(cf.gate_ok(gate, {**m, "cpu_speed_pct": None}), "a machine that reports none is not held")
        self.assertTrue(cf.gate_ok({**gate, "min_cpu_speed_pct": 0}, m), "0 switches it off")
        self.assertTrue(cf.gate_ok({k: v for k, v in gate.items() if k != "min_cpu_speed_pct"}, m),
                        "a gate written before the key existed does not hold on it")

    def test_a_held_back_cpu_is_said_though_the_warning_line_reads_clear(self):
        self.said["pmset -g therm"] = (THERM % 53, "")
        out = self.status(config=False)
        self.assertIn("⚠️ CPU speed limit: 53% (held back for heat or power)", out)
        self.assertIn("below full speed in 1 of 1 reading(s), lowest 53%", out)

    def test_a_machine_that_prints_no_limit_is_not_reported_never_fine(self):
        self.said["pmset -g therm"] = (THERM.partition("\tCPU_Sch")[0], "")
        out = self.status(config=False)
        self.assertIn("CPU speed limit: not reported ·", out)
        self.assertNotIn("full speed)", out)
        self.assertIn("1 reading(s), none with a speed limit", out)

    def test_every_unread_value_is_unknown_with_its_reason_never_a_zero(self):
        for k in self.said:
            self.said[k] = (None, "cannot run it (No such file or directory)")
        self.headroom["mem_pct"] = None
        out = self.status(config=False)
        for name in ("CPU speed limit", "CPU in use", "Memory free", "swap used", "Power", "battery"):
            self.assertIn(f"{name}: unknown (", out)
        with mock.patch.object(cf, "read_headroom", side_effect=OSError(5, "no")):
            m = cf.read_machine()
        self.assertEqual([k for k in cf.MACHINE_KEYS if m[k] is not None], [])
        self.assertEqual(sorted(m["why"]), sorted(cf.MACHINE_KEYS), "each unread value has its reason")

    def test_output_that_is_not_the_expected_shape_is_unknown(self):
        self.said.update({"iostat": ("a b c\n", ""), "sysctl": ("none\n", "")})
        m = cf.read_machine()
        self.assertEqual((m["cpu_use_pct"], m["swap_used_gb"]), (None, None))

    def test_the_gate_takes_the_same_dict(self):
        m = cf.read_machine()
        self.assertTrue(cf.gate_ok({"max_load": 9, "min_mem_pct": 25, "min_disk_gb": 20}, m))
        self.assertFalse(cf.gate_ok({"max_load": 4, "min_mem_pct": 25, "min_disk_gb": 20}, m))

    def test_linux_reads_files_and_reports_no_speed_limit(self):
        supply = os.path.join(self.tmp, "supply")
        wr_in(os.path.join(supply, "AC", "type"), "Mains\n")
        wr(os.path.join(supply, "AC", "online"), "0\n")
        wr_in(os.path.join(supply, "BAT0", "type"), "Battery\n")
        wr(os.path.join(supply, "BAT0", "capacity"), "41\n")
        info = {"MemTotal": 4, "MemAvailable": 1, "SwapTotal": 2 * 2**20, "SwapFree": 2**20}
        with mock.patch.object(cf.sys, "platform", "linux"), mock.patch.object(cf, "meminfo", return_value=info), \
                mock.patch.object(cf, "cpu_ticks", side_effect=[(100, 1000), (130, 1100)]):
            self.assertEqual(cf.machine_speed(), ({}, {"cpu_speed_pct": cf.NOT_REPORTED}))
            self.assertEqual(cf.machine_use(), ({"cpu_use_pct": 30}, {}))
            self.assertEqual(cf.machine_swap(), ({"swap_used_gb": 1.0, "swap_total_gb": 2.0}, {}))
            self.assertEqual(cf.machine_power(supply), ({"battery_pct": 41, "power": "battery"}, {}))
            self.assertEqual(cf.machine_power(os.path.join(self.tmp, "none"))[1],
                             {"power": cf.NOT_REPORTED, "battery_pct": cf.NOT_REPORTED})
            self.assertEqual(cf.read_mem_pct(), 25)

    def test_a_command_that_hangs_fails_or_is_missing_is_given_up_with_a_reason(self):
        began = time.time()
        out, why = REAL_QUICK(["sleep", "30"], 0.2)
        self.assertLess(time.time() - began, 5)
        self.assertEqual((out, why), (None, "sleep gave no answer in 0.2 s"))
        self.assertIn("cannot run no-such-tool-here", REAL_QUICK(["no-such-tool-here"])[1])
        self.assertEqual(REAL_QUICK([sys.executable, "-c", "raise SystemExit(3)"], 20)[0], None)


class Trend(StatusBase):
    def history(self, text=None):
        path = os.path.join(self.conf, "ccfleet", "machine-history.json")
        if text is not None:
            wr_in(path, text)
        return path

    def test_the_last_hour_counts_only_readings_taken_in_it(self):
        rows = [{"at": cf.utc_text(ago(60 * m)), "cpu_speed_pct": v}
                for m, v in ((90, 10), (50, 62), (40, None), (30, 100), (10, 53), (-30, 20))]  # the last is still to come
        self.history(json.dumps(rows))
        self.said["pmset -g therm"] = (THERM % 80, "")
        out = self.status(config=False)
        self.assertIn("below full speed in 3 of 4 reading(s), lowest 53%", out)
        self.assertEqual(len(json.loads(rd(self.history()))), 6)

    def test_a_corrupt_history_is_said_and_started_afresh(self):
        for text in ("{half", '{"a": 1}'):
            self.history(text)
            out = self.status(config=False)
            self.assertIn("could not be read; started afresh", out)
            self.assertIn("in 0 of 1 reading(s)", out)
        self.history(json.dumps([1, {"at": 5}, {"at": "x"}, {}, {"at": cf.utc_text(ago(9)), "cpu_speed_pct": "y"}]))
        self.assertIn("in 0 of 1 reading(s)", self.status(config=False))

    def test_the_history_is_bounded(self):
        self.history(json.dumps([{"at": cf.utc_text(ago(60)), "cpu_speed_pct": 100}] * 900))
        self.status(config=False)
        self.assertEqual(len(json.loads(rd(self.history()))), cf.HISTORY_MAX)
        self.assertEqual([f for f in os.listdir(os.path.dirname(self.history())) if f.endswith(".tmp")], [])

    def test_a_history_that_cannot_be_kept_is_said_and_nothing_else_is_lost(self):
        wr(self.conf, "a file where the folder should be")
        out = self.status(config=False)
        self.assertIn("readings are not being kept", out)
        self.assertIn("Week used: 71%", out)


class Meter(StatusBase):
    def cache(self, age, pct=40):
        wr_in(os.path.join(self.conf, "ccfleet", "meter.json"), json.dumps(
            {"at": cf.utc_text(ago(age)), "meters": {"all models": {"used_pct": pct, "resets": None}}}))

    def test_a_young_reading_stands_with_its_age_and_fresh_reads_again(self):
        self.cache(20 * 60)
        out = self.status(config=False)
        self.assertIn("Week used: 40% all models\n  Read 20 min ago", out)
        self.usage.assert_not_called()
        self.assertIn("71% all models", self.status("--fresh", config=False))
        self.assertEqual(self.usage.call_args[0][1], cf.STATUS_FRESH_TIMEOUT)

    def test_a_stale_reading_is_read_again_with_a_short_limit(self):
        self.cache(31 * 60)
        self.assertIn("71% all models", self.status(config=False))
        self.assertEqual(self.usage.call_args[0][1], cf.STATUS_METER_TIMEOUT)
        self.status(config=False)
        self.assertEqual(self.usage.call_count, 1, "the new reading was kept")

    def test_a_failed_reading_leaves_the_old_one_with_its_age_and_the_reason(self):
        self.cache(3 * 3600)
        self.usage.return_value = (None, "claude /usage gave no answer in 10 s")
        out = self.status(config=False)
        self.assertIn("Read 3 h 0 min ago", out)
        self.assertIn("could not be read again: claude /usage gave no answer", out)

    def test_nothing_cached_and_no_answer_is_unknown(self):
        self.usage.return_value = (None, "no such thing")
        self.assertIn("⚠️ Week used: unknown (no such thing)", self.status(config=False))
        wr_in(os.path.join(self.conf, "ccfleet", "meter.json"), '{"at": 3, "meters": {"all models": 9}}')
        self.assertIn("unknown", self.status(config=False), "a corrupt cache is no reading")

    def test_a_config_with_its_own_account_settings_has_its_own_cache(self):
        self.cache(60)
        self.cfg["env"] = {"CLAUDE_CONFIG_DIR": "/elsewhere"}
        self.status()
        self.usage.assert_called_once()

    def test_a_meter_that_hangs_is_bounded_and_the_rest_is_printed(self):
        slow = os.path.join(self.tmp, "claude")
        wr(slow, "#!/bin/sh\nexec sleep 60\n")
        os.chmod(slow, 0o755)
        self.cfg["claude_bin"] = slow
        with mock.patch.object(cf, "read_usage", REAL_USAGE), mock.patch.object(cf, "STATUS_METER_TIMEOUT", 0.5):
            began = time.time()
            out = self.status()
        self.assertLess(time.time() - began, 10)
        self.assertIn("unknown (claude /usage gave no answer in 0.5 s)", out)
        self.assertIn("CPU speed limit: 100%", out)

    def test_the_reset_is_read_from_usages_own_words(self):
        m = {g.group(1): g.group(3) for g in cf.METER_RX.finditer(
            "Current week (all models): 71% used · resets Dec 14 at 12pm (Pacific/Auckland)\n"
            "Current week (Fable): 63% used\n")}
        self.assertEqual(m, {"all models": "Dec 14 at 12pm (Pacific/Auckland)", "Fable": None})


class Run(StatusBase):
    def test_finished_running_and_ended_with_no_result(self):
        self.log("alpha-010-1", "s1", "DONE", cost=1.25)
        self.log("alpha-010-2", "s2", "PARTIAL", cost=2)
        self.log("alpha-010-3", "s3", "UNKNOWN")
        self.log("alpha-010-4", "s4", "ERROR", rc=1)
        self.log("alpha-010-5", "s5", None)
        self.log("alpha-010-6", "s6", "FAILED")
        self.running("alpha-020-2080", "s7")
        out = self.status()
        self.assertIn("RUN: kit, since", out)
        self.assertIn("3 finished (1 DONE, 1 FAILED, 1 PARTIAL) · 1 running · left: unknown", out)
        self.assertIn("Now: alpha-020-2080 (10 min)", out)
        self.assertIn("⚠️ 3 ended with no result: alpha-010-3 (no verdict in its output), "
                      "alpha-010-4 (ended on an error), alpha-010-5 (cut off: no END line)", out)
        self.assertIn("⚠️ 1 to look at: alpha-010-6 (FAILED)", out)
        self.assertIn("US$3.25 at list price", out)

    def test_a_resume_or_a_fold_replaces_the_pass_it_finished(self):
        self.log("alpha-010-1", "s1", "ERROR", began=900, rc=1)
        self.log("alpha-010-1", "s1", "DONE", began=300, name="resume-alpha-010-1")
        self.log("alpha-010-2", "s2", None, began=900)
        self.log("alpha-010-2", "s3", "DONE", began=300, name="alpha-010-2-0925-in")
        r = self.data()["run"]
        self.assertEqual((r["results"], r["no_result"]), ({"DONE": 2}, []))

    def test_the_window_is_the_live_drivers_start_or_since(self):
        self.log("alpha-010-1", "s1", "DONE", began=5000, ended=3000)
        self.log("alpha-010-2", "s2", "DONE", began=900, ended=60)
        self.log("alpha-010-9", "s9", "DONE", began=10**6, ended=10**6)
        self.assertEqual(self.data()["run"]["finished"], 2, "no driver: the last 24 hours")
        self.driver("09:24Z drain up: max 2, gate {}\n")
        self.assertEqual(self.data()["run"]["finished"], 1)
        self.assertEqual(self.data("--since", f"{ago(4000):%Y-%m-%dT%H:%M}")["run"]["finished"], 2)

    def test_a_started_child_with_no_session_log_yet_is_running(self):
        p = self.process("ccfleet")
        wr(os.path.join(self.kit, "children.tsv"), f"{p.pid}\t{int(time.time()) - 30}\talpha 010/7\n")
        self.assertEqual([x["label"] for x in self.data()["run"]["running"]], ["alpha-010-7"])

    def test_nothing_under_the_kit_is_written(self):
        self.log("alpha-010-1", "s1")
        self.running("alpha-010-2", "s2")
        wr(os.path.join(self.kit, "children.tsv"), "999999\t1\tgone\n")
        wr(os.path.join(self.kit, "sessions", "s-gone.pid"), "999999\t1\tx\t/x\n")
        snap = lambda: {p: (os.stat(p).st_mtime_ns, rd(p)) for p in base.glob_all(self.kit)}
        before = snap()
        self.status()
        self.assertEqual(snap(), before)

    def test_an_empty_kit_says_so_plainly(self):
        subprocess.run(["rm", "-rf", self.kit])
        out = self.status()
        self.assertIn("0 finished · 0 running · left: unknown", out)
        self.assertIn("Driver: not running", out)


class Left(StatusBase):
    def queue(self, rows):
        wr(os.path.join(self.tmp, "rows.json"), json.dumps(rows))
        self.cfg["queue"] = {"evidence": [sys.executable, "-c", "import sys; open(sys.argv[2],'a').write('x'); "
                                          "print(open(sys.argv[1]).read())", os.path.join(self.tmp, "rows.json"),
                                          os.path.join(self.tmp, "called"), "{FETCH}"]}

    ROWS = [{"repo": "alpha", "item": f"010/{n}", "brief": "b", "title": "t", "lane": lane, "rank": r}
            for n, lane, r in ((1, "plan", 3), (2, "api", 1), (3, "plan", 2), (4, "plan", 4))]

    def test_the_queue_is_read_only_when_fresh_and_then_kept_per_lane(self):
        self.queue(self.ROWS)
        self.assertIn("The review queue: not read yet (--fresh reads it)", self.status())
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "called")))
        self.assertIn("4 review(s) left in the queue (1 api, 3 plan)", self.status("--fresh"))
        out = self.status()
        self.assertIn("Next: alpha 010/2, alpha 010/3, alpha 010/1", out)
        self.assertEqual(rd(os.path.join(self.tmp, "called")), "x", "the second reading came from the cache")

    def test_what_has_started_since_is_taken_off(self):
        self.queue(self.ROWS)
        self.status("--fresh")
        wr(os.path.join(self.kit, f"launched-{cf.now_utc():%Y-%m-%d}.txt"), "alpha\t010/2\tb\n")
        self.running("alpha-010-3", "s3")
        out = self.status()
        self.assertIn("2 review(s) left in the queue (2 plan)", out)
        self.assertIn("Next: alpha 010/1, alpha 010/4", out)

    def test_a_queue_with_no_rank_never_names_a_next(self):
        self.queue([{k: v for k, v in r.items() if k != "rank"} for r in self.ROWS])
        out = self.status("--fresh")
        self.assertIn("Next: not known from here", out)

    def test_a_queue_that_fails_is_unknown_with_its_reason(self):
        self.cfg["queue"] = {"evidence": [sys.executable, "-c", "raise SystemExit('broke')"]}
        out = self.status("--fresh")
        self.assertIn("left: unknown", out)
        self.assertIn("The review queue: queue.evidence failed (rc=1): broke", out)

    DRIVE = ("09:00Z drive up: 9 jobs, max 1, results day 2026-12-01\n09:20Z drive down\n"
             "09:24Z drive up: 5 jobs, max 2, results day {day}\n09:24Z skip one (a clean result exists)\n"
             "09:25Z start two (1/2, load 1)\n")

    def test_a_drives_left_is_read_from_its_log_and_its_next_from_the_jobs_file(self):
        day = f"{cf.now_utc():%Y-%m-%d}"
        self.driver(self.DRIVE.replace("{day}", day))
        self.running("two", "s2", began=60)
        out = self.status()
        self.assertIn("3 left\n", out)
        self.assertIn("Next: not known from here", out)
        wr_in(os.path.join(self.kit, "results", day, "one.md"), "<!-- session s1 rc=0 result=DONE -->\n")
        jobs = os.path.join(self.tmp, "jobs.tsv")
        wr(jobs, "".join(f"alpha\t{n}\tp.md\n" for n in ("one", "two", "three", "four", "five")))
        self.assertIn("Next: three, four, five", self.status("--jobs", jobs))
        out = self.status("--jobs", os.path.join(self.tmp, "gone.tsv"), rc=1)
        self.assertIn("gone.tsv: cannot read it", out)
        self.assertIn("left: unknown", out)


class Processes(StatusBase):
    UP = "09:24Z drain up: max 2, gate {}\n09:25Z started alpha 010/1 (1/2, load 1)\n"

    def test_a_live_session_that_writes_nothing_is_quiet(self):
        self.running("alpha-010-1", "s1", began=9000, wrote=50 * 60)
        self.assertIn("⚠️ alpha-010-1: alive, but quiet 50 min", self.status())

    def test_a_subagents_transcript_counts_as_writing(self):
        _, t = self.running("alpha-010-1", "s1", began=9000, wrote=50 * 60)
        sub = os.path.join(t[:-len(".jsonl")], "subagents", "agent-1.jsonl")
        wr_in(sub, "{}\n")
        out = self.status()
        self.assertNotIn("quiet", out)
        self.assertIn("1 run(s) alive and writing", out)

    def test_a_quiet_driver_is_flagged_only_with_a_slot_free(self):
        self.driver(self.UP, began=9000, wrote=45 * 60)
        self.running("alpha-010-1", "s1")
        out = self.status()
        self.assertRegex(out, r"⚠️ Driver: running \(pid \d+\), its log last written 45 min ago with a slot free: "
                              r"09:25Z started alpha 010/1")
        wr(os.path.join(self.kit, "max"), "1\n")
        out = self.status()
        self.assertNotIn("⚠️ Driver", out)
        self.assertIn("45 min ago, every slot in use", out)

    def test_a_driver_that_ended_and_one_that_died_are_told_apart(self):
        wr(os.path.join(self.kit, "driver.pid"), "")
        wr(os.path.join(self.kit, "driver.log"), "06:41Z drain down: queue empty (6 started)\n")
        self.assertIn("  Driver: not running; its log ends under a minute ago: 06:41Z drain down: queue empty",
                      self.status())
        wr(os.path.join(self.kit, "driver.pid"), "999999")
        self.assertIn("⚠️ Driver: died (pid 999999 is gone", self.status())
        p = self.process("another-program")  # the id was given to something else
        wr(os.path.join(self.kit, "driver.pid"), str(p.pid))
        self.assertIn("⚠️ Driver: died", self.status())


class RunFile(StatusBase):
    def file(self, data):
        path = os.path.join(self.tmp, "run.json")
        wr(path, data if isinstance(data, str) else json.dumps(data))
        return path

    def test_the_callers_own_run_is_printed_and_its_processes_checked(self):
        p, log = self.process("w"), os.path.join(self.tmp, "w.log")
        wr(log, "x")
        touch(log, 40 * 60)
        path = self.file({"title": "Docs sweep", "started": "2026-12-13T09:00:00Z", "done": ["one", "two"],
                          "running": ["three", {"label": "four", "note": "tests", "pid": p.pid, "log": log},
                                      {"label": "five", "pid": 999999}, {"label": "six", "log": log + ".gone"}],
                          "queued": ["seven"], "blocked": [{"label": "eight", "note": "needs a ruling"}]})
        with mock.patch.dict(os.environ, {"CCFLEET_CONFIG": "/no/such/config.json"}):
            out = self.status("--run-file", path, config=False)
        for text in ("RUN: Docs sweep, since ", "2 finished · 4 running · 1 left · 1 blocked",
                     "Now: three, four (tests), five, six", "Next: seven", "⚠️ Blocked: eight (needs a ruling)",
                     "⚠️ four: alive, but quiet 40 min", "⚠️ five: listed as running, but its process is gone",
                     "⚠️ six: its log cannot be read"):
            self.assertIn(text, out)

    def test_with_a_config_both_runs_are_printed(self):
        out = self.status("--run-file", self.file({"title": "Mine"}))
        self.assertIn("RUN: kit, since", out)
        self.assertIn("RUN: Mine\n  0 finished · 0 running · 0 left · 0 blocked", out)

    def test_a_bad_run_file_is_said_exits_1_and_the_rest_is_printed(self):
        for bad in ("{half", "[]", '{"done": 3}', '{"running": [{"pid": 1}]}',
                    '{"running": [{"label": "a", "pid": "x"}]}'):
            out = self.status("--run-file", self.file(bad), config=False, rc=1)
            self.assertIn("RUN: unknown", out, bad)
            self.assertIn("cannot be read", out)
            self.assertIn("CPU speed limit", out)
        self.assertIn("No such file", self.status("--run-file", "/no/such/file", config=False, rc=1))


class HelpAndManual(unittest.TestCase):
    def test_the_man_page_and_the_reference_text_cover_status(self):
        r = subprocess.run([sys.executable, TOOL, "status", "--help"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        page = rd(os.path.join(HERE, "man", "ccfleet.1")).replace("\\-", "-")
        section = page.partition(".SS Of status")[2].partition("\n.S")[0]
        flags = set(re.findall(r"--[a-z][a-z-]*", r.stdout)) - {"--help"}
        self.assertEqual(flags, {"--json", "--machine", "--fresh", "--since", "--jobs", "--run-file"})
        for f in flags:
            self.assertIn(f, section)
            self.assertIn(f, cf.__doc__)
        self.assertRegex(page, r"\.B status\b")


if __name__ == "__main__":
    unittest.main()
