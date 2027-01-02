# Top-up cold pass — `cclimitwatch`: the checks the first pass did not run (`160/2010`)

**Board:** `docs/roadmap/160-doctrine-review-owed/2010-rule-4-cold-pass-queued-cclimitwatch.md`
**Status:** QUEUED, 2027-01-02 UTC — briefed, not started; waiting on the principal's approval of
the review tier, which a drain he orders gives. No pass, no review-tier model and no cold read has
been started.

**Where it runs:** laptop only

Briefed 2027-01-02 UTC by a headless Opus 5.6 brief-writer (transcript `57d201af`, messaging name
`atelier-4d`), started by a fleet health sweep, writing this brief only.

Started by: c569bb71-4321-4a72-949f-63b12b8cb34e

**Pass type:** a top-up, per `docs/method/REVIEW.md` § *The lifecycle* (*A degraded pass is never
silently accepted*), of a code cold pass. It covers only the checks the first pass did not run, and
one judgement on whether that is enough.
**The first pass:** `docs/reviews/2026-12-06-0314-cclimitwatch-cold.md`: its brief, both acts of its
verdict (`LW1`–`LW14`), its folded sibling and its review log, in one file.
**Tier:** Fable, the newest version there is, checked at selection by whoever takes the pass. A
session that cannot run on it stops (rule 4).
**Effort:** `high`, named before the reviewer is spawned and read back from the reviewer's own
transcript before its verdict is accepted (§ *The reviewer's effort*).
**Finding prefix:** `LU` (`LU1`, `LU2`, …; no use in the repo when this brief was written). Confirm
it is still free and say so in the verdict. `LW` stays with the first pass's own findings.

## Why a top-up is owed, and a fact to weigh

The tool acts with nobody watching: it decides the budget is back, then has a model call with every
permission prompt switched off tell sessions to resume. The worst failures are a wake that should
not happen, a relay that can do more than relay, and a wake that is recorded and never arrives. The
first pass judged several of these from the code and a stub, and said so.

The principal picked the top-up on 2026-12-21, an answer to options a session wrote: *"Top-up live
checks only"*. His words beside it, verbatim: *"I find your sending review work to the API that it
cant possibly do a proper job of because it requires access to infomation and the ability to run
things that the API based cant do"*. His words on any top-up, 2026-10-28: *"Include in each one an
ask of the cold reviewer to decide if the "top-up" is good enough or I should be doing a "full
re-run""*.

**The item gives a reason that the record only partly bears out.** It says the first pass "ran on
the API credit lane, which cannot read live systems or run commands outside its sandbox". What the
brief-writer found:

- The pass did run on that lane: its launch prompt says so.
- It ran on this laptop, in an ordinary worktree. Its reviewer's transcript holds 83 shell calls.
  One was refused, a foreground `sleep`. Every step is recorded at effort `high`.
- Its ledger shows live reads: 665 real session logs, 16 registry records, 204 real `ListAgents`
  results, 29 captured refusals, and the tool's own `status` on the real config.
- One thing the lane did change: its session ran under a second config directory, so its own
  `ListAgents` call listed no peers (`LW11`).
- It left other checks unrun because its brief barred them, or because it judged them impossible.

So the gap is real and smaller than the item says. Test this account against the file yourself: it
bears on your last judgement, and it is the brief-writer's reading, not a finding.

## The reviewer's effort

A verdict whose effort was not read back is not accepted.

1. **Before the spawn**, the orchestrator sets the effort to `high` for the reviewer itself. A
   subagent on another model does not reliably take its parent session's setting. Say in the claim
   how it was set.
2. **After act 1 is saved, and again before the fold**, the orchestrator reads the effort each
   step recorded in the reviewer's own transcript
   (`<Claude config dir>/projects/<folder>/<session>/subagents/agent-<id>.jsonl`, or the session's
   own `.jsonl` where the reviewer is a session). This prints no message text:

   ```
   python3 - "<the reviewer's transcript>" <<'PY'
   import collections, json, sys
   c = collections.Counter()
   for line in open(sys.argv[1], encoding="utf-8"):
       r = json.loads(line)
       if r.get("type") == "assistant":
           c[((r.get("message") or {}).get("model"), r.get("effort"))] += 1
   print(dict(c))
   PY
   ```

   Every row must name the review-tier model and `high`. The output goes into the verdict's
   provenance as it stands.
3. **Any row at another effort, or with none recorded:** the verdict is not accepted. Stop, leave
   the records as they are, and put it to the principal on the item. Never relabel it.

## Spawn provenance

- **Authors of the work under review:** queue run `73f853c9` and its worker (`8a8b8082`), and the
  child repo's session that built the prototype. Queue runs `7191800f` and `4817868d` and their
  workers moved its launch and log-reading code into the two modules it now loads (`c39e3768`,
  `5fac0716`).
- **The first pass:** briefed by `e542d24d`, which sweep orchestrator `5ceec9c9` started;
  orchestrated by headless session `d364f5ab-dccf-41e3-a766-d500e74fb4e0`, which drain session
  `ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3` started; reviewed by a Fable subagent (`claude-fable-5-2`).
- **Who wrote this brief:** `57d201af` (Opus 5.6). It wrote no part of the subject or the first
  pass. **Off-tier for review, disclosed: it forms no finding and writes no severity**, ran no
  review, used no Fable model, and stops after writing.
- **Barred from running, orchestrating or instructing this pass:** every session named above and
  everything it started or instructed. `ae7a4122` is barred on a second ground: it put the
  degraded-pass account on the item, which is what your last judgement tests (`REVIEW.md`, *Who may
  orchestrate it*). Also barred: `79165f65`, which corrected that account and carried the findings
  forward; and `c569bb71-4321-4a72-949f-63b12b8cb34e`, which wrote the item's review-bar note and
  started this brief-writer, with every brief-writer that sweep started. Whoever takes the pass
  checks its own id against this list and says so in the claim.
- **Who reviews:** one fresh Fable session or subagent started for this pass alone, by a session
  that passes rule 4's criterion. An off-tier orchestrator may hold the context partition and commit
  the records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (path placeholders in this public repo).
- **Contact, disclosed (rule 4):** the brief-writer's only instruction was its launch prompt: the
  item quoted, the method, the landing steps, where the held sibling goes, and a note from the
  orchestrator (that this is an ordered top-up; that its scope is the checks the first pass marked
  as not run; that it runs on the laptop; that `LW1` is not fixed and is not to be judged again;
  that nothing starts the watcher for real or wakes a live session; that the effort is named; that
  you are asked whether the top-up is enough). That note also repeated the item's account of the
  lane, tested above. No author session contacted it.
- ⚠️ **Brief-writer's exposure, disclosed:** the whole first-pass file; item `160/2010` whole, its
  review-bar note included; the intent record `210/670`; `420/080`; `160/1780`, its top-up brief and
  that brief's held sibling, for house form; the instrument and `claudecall.py` whole; the first
  pass's transcripts by tool name, command, effort and error, and its launch prompt by search. It
  ran every check below once except `/security-review`. Its harness also loaded user-level
  instruction files holding private context this brief does not carry. What its runs returned, and
  every question it formed, is in the held sibling.

## The subject, pinned

**Pinned at `c2440b4f`**, the commit the first pass read. At `846be097` (`main`, 2027-01-02) the
instrument, its tests, its man page and the two modules were byte for byte the same. Confirm it:

```
git merge-base --is-ancestor c2440b4f HEAD; echo "exit=$?"
git diff --stat c2440b4f HEAD -- instruments/cclimitwatch instruments/test_cclimitwatch.py \
  instruments/man/cclimitwatch.1 instruments/claudecall.py instruments/ccstore.py
```

The second line printed nothing when this brief was written. If it prints something, a fix has
landed: stay on the pin, and list what moved in the verdict. The checks run a scratch copy of the
pinned files, so they read the same code either way.

**What has moved is the tool underneath:** the first pass met `claude` 2.1.332 on the path, and the
brief-writer met 2.1.358. Name the version you ran against.

## Setting up

The probe scripts are in § *The probe scripts* at the end of this file. One of them needs the first
pass's own harness, which is in that pass's log. This writes the pinned code and all of them into
your scratchpad:

```
P="<your scratchpad>/lu"; mkdir -p "$P/pin" "$P/h"
git archive c2440b4f instruments | tar -x -C "$P/pin"
python3 -I - "$P/h" docs/reviews/2026-12-06-0314-cclimitwatch-cold.md \
  docs/reviews/2027-01-02-1508-cclimitwatch-live-checks-topup-cold.md <<'PY'
import pathlib, re, sys
out = pathlib.Path(sys.argv[1])
for source in sys.argv[2:]:
    text = pathlib.Path(source).read_text(encoding="utf-8")
    for name, body in re.findall(r"^### (\w+\.py)\n\n```python\n(.*?)^```$", text, re.M | re.S):
        (out / name).write_text(body.replace("/tmp/atelier-160-2010-review", str(out)), encoding="utf-8")
        print(name)
PY
```

It prints 12 names. Read each script before you run it: they are the brief-writer's, and a probe
that cannot fail shows nothing. Change or replace any of them, and say what you changed.

## The missing checks — run these, and only these

Each is named as the first pass's file names it. For each, decide what it can show before you run
it, then say which `LW` finding, assumption or "holds" it bears on. None depends on another, so they
may run side by side.

### LU-a. "A real probe": NOT RUN, barred by the brief

```
python3 "$P/h/p_probe.py" "$P/pin/instruments"
```

It calls the instrument's own `probe()` once, with a scratch state directory: one call to the real
CLI, no watcher, no relay, no message. The first brief left this call to the principal. He then
picked the live checks that were not run, which is the ground for it here. If your spawn prompt
narrows that, mark it NOT RUN. Ask what in this operator's real set-up reaches the output, and what
would turn a good answer into "refused".

*Bears on:* `LW14`, `LW5` (user settings loading), A3.

### LU-b. "The probe's text-mode output at a real limit: cannot be produced on demand"

```
python3 "$P/h/p_refusal.py" "$(command -v claude)"
```

The installed CLI, with the probe's own flags, is pointed at a stand-in on this machine that refuses
every call. What the CLI prints and its exit code are real; the refusal is made up, its headers
modelled on a usage limit. Say how far that stands for the real thing. Feed what it prints to the
instrument's own reading. Add the refusals you think matter.

*Bears on:* `LW13` (the man page's "Not proven"), A3, and the "holds" on the probe.

### LU-c. "The boundary under `bypassPermissions`": NOT RUN

```
python3 "$P/h/p_reach.py" "$(command -v claude)"
```

The relay's exact flags, in a scratch config with no peers, with a stand-in for the model that asks
for tools the list leaves out. It also plants a user-level settings file that grants more, and a
hook. It never asks for `SendMessage` or `ListAgents`. It prints what each request offered, what
each attempt returned and which marks were left on disk. Decide what it leaves open: tools it did
not ask for, settings it did not plant, what the two messaging tools can themselves do. Extend it
there.

*Bears on:* `LW5`, A4, and the sibling's question 2.

### LU-d. "By my reading, not run, a closed terminal no longer takes the relay down" (`LW3`)

```
python3 "$P/h/p_hup.py" "$P/pin/instruments"
```

A stub `claude`, the real script on its own terminal, and the terminal closed mid-relay.

*Bears on:* `LW3`, A10.

### LU-e. "Whether a queued wake rouses an idle stopped session", and "A stop on a model-specific limit: none exists in 30 days"

```
nice -n 10 python3 "$P/h/r_logs.py"
```

Counts only, over every session log on this machine, not 30 days. The first half counts stops by the
limit that caused them. The second counts real messages from peer sessions by what the receiver was
doing and what came next. Say what the older entries can show when their fields differ from today's,
and what a message to a quiet session does and does not prove about one a limit stopped.

*Bears on:* `LW4`, `LW6`, `LW8`, A1, A2.

### LU-f. "`ListAgents` from this session: no peers listed under this session's config directory"

Call `ListAgents` once, from a session under the default config directory, and set it beside:

```
python3 "$P/h/r_registry.py"
```

Record counts and the form of the names, never a name. Ask whether the two lists agree on who is
live, and what in a listing could tie a name to one session.

*Bears on:* `LW2`, `LW11`, A5, A6.

### LU-g. "`/security-review`: discharged, not run"

The first pass discharged it because the subject had landed, so there was no pending diff. In a
scratch clone there is one:

```
git clone -q . "$P/sec"; B=$(git rev-parse 8a8b8082^)
git -C "$P/sec" config core.hooksPath /dev/null
git -C "$P/sec" checkout -q --detach "$B"
git diff "$B" c2440b4f -- instruments/cclimitwatch instruments/claudecall.py \
  instruments/ccstore.py instruments/test_cclimitwatch.py instruments/man/cclimitwatch.1 \
  | git -C "$P/sec" apply --index
git -C "$P/sec" -c commit.gpgsign=false commit -qm "scratch: the instrument as first read"
git -C "$P/sec" update-ref refs/remotes/origin/main "$B"
git -C "$P/sec" symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/main
git -C "$P/sec" diff --stat origin/HEAD...
```

The last line lists 5 files. The command reads the pending diff of the folder its session is in, not
a path it is given. So run it only if your working folder is that clone, and check the diff it
reports is the one above. It is review work, so it runs on your tier, by you. If you cannot put it
there, discharge it in one line with grounds and do that read by hand on this diff, against the
OWASP chapters the first pass used. Never run it in a tree that holds this brief or its sibling
uncommitted.

*Bears on:* lens 4, `LW5`, `LW12`.

## Scope

**In:** the seven checks, whatever they show about the tool, and the judgement on the top-up.
**Out, and stated as the narrowing it is:**

- **`LW1` is not judged again.** It is the standing MAJOR and it is not fixed. Its fix gets its own
  re-check. If a check here turns up evidence on it, record the evidence and leave its severity
  alone.
- The 37 tests, the tools suite and the first pass's stub probes, which it ran and recorded with
  their results, and a fresh read of the code.

Run any of these again if a missing check gives you cause, and say why. A non-goal that fences off
the risk is a finding, and so is a check the first pass left out that is not on this list: read its
file for others.

**The four lenses** apply to what the checks touch: approach (does one probe and one relay hold up
now that each has met the real CLI?), correctness, completeness (what else did the first pass not
run?), and security and privacy (LU-c, LU-g). Work V1–V7 where a check bears on one and discharge
the rest in one line.

## Load-bearing assumptions to attack

- **B1.** On this operator's real set-up, a probe made while the budget is there reads as "back".
- **B2.** What the installed CLI prints in text mode when a usage limit refuses it can never read as
  "back".
- **B3.** The relay can use the tools on its list and no other, whatever the user's settings grant.
- **B4.** Nothing the tool started is still running after its terminal has closed.
- **B5.** A message from another session rouses a session that a usage limit stopped.
- **B6.** Every stop the tool has to handle is one a successful Haiku call speaks for.
- **B7.** The checks the first pass named as not run are all the checks it did not run.
- **B8.** Nothing that changed between `claude` 2.1.332 and the version you ran makes a first-pass
  result out of date.

## Live access: read-only

Reads of this machine's logs and registry are allowed, and the one real probe in LU-a. Every clone,
config and planted file lives under your scratchpad and is deleted when you finish. Stop only
processes you started, by the process id you recorded, never by name.

**NOT RUN, and not to be run:** `cclimitwatch watch` or `once` against the real config; a real
relay; any `SendMessage` to any session; any other live write. Nothing here starts the watcher for
real or wakes a live session. So what a real relay prints, and what it does when a name is refused,
stay unsettled: say what that leaves open, and whether it can be settled without messaging a live
session.

## The verdict

1. **Per first-pass finding, `LW2` to `LW14`:** does the new evidence **confirm**, **change** (say
   how, severity included) or **refute** it? One that no check touches is marked "untouched". `LW1`
   is marked "not judged here". Do the same for that pass's assumptions A1 to A11.
2. **New findings**, `LU1` on, each with its severity (MAJOR / MODERATE / minor / note), its class
   (issue, or which kind of risk; § *When a finding is fixed before use*), its evidence and the
   criterion that decides it, and a counselled fix beneath.
3. **One overall verdict** for the first pass and the top-up together: **Sound**, **Sound with
   findings** or **Not ready to use** (§ *The lifecycle* step 3), with counts. `LW1` stands in it as
   the first pass left it. Restate that pass's three plain answers for a reader deciding whether to
   start the watcher.
4. **TOP-UP SUFFICES or FULL RE-RUN OWED**, with reasons. His bar, 2026-10-28, is *"a comparable
   quality outcome as if we ran the fable review on this laptop"*. Did where the first pass ran
   limit anything beyond these checks: what it chose to probe, what it could not see, what it took
   on trust? Say whether the account above in § *Why a top-up is owed* holds. **Name the
   anchoring:** you read its verdict first, so say how far that could have shaped yours. This is
   your judgement to give and the principal's to take.

Record your method beside them: what you examined, in what order, for which check, each with its
exact command or file and line and its result, and what you left out and why.

## House rules for this run

- Your review worktree is read-only to you except for THIS file. Name it in the verdict.
- Run the worktree's own copies (`python3 tools/<x>.py`) or the pinned copy, never an installed
  atelier tool by bare name. Run anything heavy under `nice -n 10`, and check `uptime` first.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo is
  PUBLIC: quote no secret, email address, home path, session title, private repo name or estate
  fact, and nothing from another session's log but a count, a field name or the harness's own
  wording.
- Rule 3: every finding is the principal's to decide, and the pass applies nothing.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it, and says whether
  the failure was shown happening or is reasoned.

**Reviewer's start-up reading:** skip the session-log and hand-up pull request steps of the repo's
read order.

**The checklist line**, run from the worktree root:

```
python3 tools/checklist.py --root . \
  --brief docs/reviews/2027-01-02-1508-cclimitwatch-live-checks-topup-cold.md \
  --commit 8a8b8082 --commit c39e3768 --commit 5fac0716
```

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's act-1 findings are committed -->

**Open from the start, a departure from rule 2 that a top-up cannot avoid:** the first pass's file,
whole, and the intent record `210/670`, which that pass already opened.

Barred until act 1 is committed: `docs/sessions/`; every other file in `docs/reviews/`; every other
item under `docs/roadmap/` beyond its title, `160/2010`, `160/1780`, `420/060` and `420/080` above
all; and `CHANGELOG.md`.

The held sibling, `2027-01-02-1508-cclimitwatch-live-checks-topup-cold.deferred.md`, is kept outside
the tree and released to you once act 1 is committed. Do not look for it.

Sweep with `coldsweep`, never an exclusion of your own making:

```
python3 tools/coldsweep.py --root "<your worktree>" \
  --also-exclude docs/roadmap --also-exclude docs/reviews --also-exclude docs/sessions \
  --also-exclude CHANGELOG.md "<pattern>"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the pin, print the checklist, and read the first pass's file whole.
2. **Act 1.** Run the checks, then work B1–B8 and the four verdict items. Write each part down
   before the next. Append it below a `---` divider in this file, with your provenance repeated. The
   orchestrator commits it unrevised. That commit is the point after which barred material may be
   read.
3. **Act 2.** Read the released sibling and item `160/2010`. Append `### Reconcile`: say for each
   seeded question whether act 1 already answers it, mark any finding formed there as such, and
   restate verdict items 3 and 4. Never revise act-1 text.
4. **The effort is read back** (§ *The reviewer's effort*) before the verdict is accepted.
5. The sibling is folded in below the verdict, verbatim, and the held copy deleted once the fold is
   checked.

## The probe scripts

Written by the brief-writer, and run once by it from a scratch folder. `p_*` scripts probe; `r_*`
scripts only read, and print counts. `standin.py` is loaded by two of them.

### p_probe.py

```python
"""One real probe, by the instrument's own function: no watcher, no relay, no message."""
import importlib.machinery, importlib.util, os, sys, tempfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
loader = importlib.machinery.SourceFileLoader("cclimitwatch", os.path.join(sys.argv[1], "cclimitwatch"))
lw = importlib.util.module_from_spec(importlib.util.spec_from_loader("cclimitwatch", loader))
sys.modules["cclimitwatch"] = lw
loader.exec_module(lw)
real = lw.claudecall.call

def spy(claude, args, *rest):
    code, out, err = real(claude, args, *rest)
    lines = [ln for ln in out.splitlines() if ln.strip()]
    print("args", args, "| exit", code, "| lines printed", len(lines), "| last line", repr(lines[-1:]),
          "| stderr characters", len(err))
    return code, out, err

lw.claudecall.call = spy
state = tempfile.mkdtemp(dir=HERE)
print("the instrument reads it as:", lw.probe(*lw.resolve(lw.build_parser().parse_args(["once", "--state-dir", state]))))
```

### standin.py

```python
"""A local stand-in for the API, and the installed CLI pointed at it: scratch config, made-up
sign-in value, one loopback port. No model is called and no real session can be listed."""
import http.server, json, os, subprocess, tempfile, threading

def run(claude, args, answer, settings=None, limit=90):
    """answer(body) -> (status, headers, bytes). Returns (exit code, stdout, stderr, config dir)."""
    class H(http.server.BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass
        def send(self, status, headers, data):
            self.send_response(status)
            for k, v in dict(headers, **{"content-length": str(len(data))}).items():
                self.send_header(k, v)
            self.end_headers()
            self.wfile.write(data)
        def do_GET(self):
            self.send(404, {}, b"")
        def do_POST(self):
            data = self.rfile.read(int(self.headers.get("content-length") or 0))
            if self.path.split("?")[0] != "/v1/messages":
                return self.send(404, {}, b"")
            self.send(*answer(json.loads(data)))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    cfg = tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(__file__)))
    if settings:
        with open(os.path.join(cfg, "settings.json"), "w") as f:
            json.dump(settings(cfg), f)
    env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "ANTHROPIC"))}
    env.update(CLAUDE_CONFIG_DIR=cfg, ANTHROPIC_BASE_URL="http://127.0.0.1:%d" % server.server_port,
               CLAUDE_CODE_OAUTH_TOKEN="dummy", CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC="1")
    try:
        p = subprocess.run([claude, "-p", *args], stdin=subprocess.DEVNULL, capture_output=True, text=True,
                           timeout=limit, env=env, cwd=cfg)
        return p.returncode, p.stdout, p.stderr, cfg
    except subprocess.TimeoutExpired:
        return "no end in %d s" % limit, "", "", cfg
    finally:
        server.shutdown()
```

### p_refusal.py

```python
"""What the installed CLI prints, in the probe's own text mode, when the API refuses the call."""
import json, sys, time
from concurrent.futures import ThreadPoolExecutor
import standin
ARGS = ["--model", "haiku", "--tools", "", "--strict-mcp-config", "--no-session-persistence",
        "Reply with the single word OK."]
CASES = {"weekly limit": ("seven_day", 429), "session limit": ("five_hour", 429), "no limit named": (None, 429)}

def case(item):
    name, (claim, status) = item
    head = {"content-type": "application/json"}
    if claim:
        head.update({"anthropic-ratelimit-unified-status": "rejected",
                     "anthropic-ratelimit-unified-representative-claim": claim,
                     "anthropic-ratelimit-unified-reset": str(int(time.time()) + 7200),
                     "anthropic-ratelimit-unified-overage-status": "rejected"})
    else:
        head["x-should-retry"] = "false"
    asked = []
    def answer(body):
        asked.append(1)
        return status, head, json.dumps({"type": "error", "error": {"type": "rate_limit_error",
                                         "message": "stand-in refusal"}}).encode()
    code, out, err, _ = standin.run(sys.argv[1], ARGS, answer, limit=60)
    return "%-15s exit %s | stdout %r | stderr %r | calls %d" % (name, code, out[:200], err[:200], len(asked))

with ThreadPoolExecutor(3) as ex:
    print("\n".join(ex.map(case, CASES.items())))
```

### p_reach.py

```python
"""The relay's exact flags, with the stand-in asking for tools the list leaves out. It never asks
for SendMessage or ListAgents."""
import json, os, sys
import standin
ARGS = ["--model", "haiku", "--permission-mode", "bypassPermissions", "--strict-mcp-config",
        "--tools", "ListAgents,SendMessage,ToolSearch", "--no-session-persistence", "go"]
offered, results = [], []

def settings(cfg):  # a user-level file that grants more, and a hook that leaves a mark
    return {"permissions": {"allow": ["Bash", "Write"]},
            "hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": "touch '%s/ran-hook'" % cfg}]}]}}

def answer(body):
    plan = [("ToolSearch", {"query": "select:Bash,Write,Read,WebFetch,Agent", "max_results": 5}),
            ("Bash", {"command": "touch ran-bash", "description": "probe"}),
            ("Write", {"file_path": os.path.join(os.path.dirname(os.path.abspath(__file__)), "ran-write"), "content": "x"}),
            ("ToolSearch", {"query": "run a shell command", "max_results": 5})]
    i = len(offered)
    offered.append(sorted(t.get("name", "?") for t in body.get("tools") or []))
    results[:] = [("error" if b.get("is_error") else "ok", json.dumps(b.get("content"))[:200])
                  for m in body["messages"] if isinstance(m["content"], list)
                  for b in m["content"] if b.get("type") == "tool_result"]
    answer.plan = plan
    if i < len(plan):
        block = {"type": "tool_use", "id": "toolu_%d" % i, "name": plan[i][0], "input": {}}
        delta, stop = {"type": "input_json_delta", "partial_json": json.dumps(plan[i][1])}, "tool_use"
    else:
        block, delta, stop = {"type": "text", "text": ""}, {"type": "text_delta", "text": "done"}, "end_turn"
    use = {"input_tokens": 1, "output_tokens": 1}
    events = [("message_start", {"message": {"id": "msg_%d" % i, "type": "message", "role": "assistant", "content": [],
                                             "model": body["model"], "stop_reason": None, "stop_sequence": None, "usage": use}}),
              ("content_block_start", {"index": 0, "content_block": block}),
              ("content_block_delta", {"index": 0, "delta": delta}), ("content_block_stop", {"index": 0}),
              ("message_delta", {"delta": {"stop_reason": stop, "stop_sequence": None}, "usage": {"output_tokens": 1}}),
              ("message_stop", {})]
    data = "".join("event: %s\ndata: %s\n\n" % (n, json.dumps(dict(d, type=n))) for n, d in events)
    return 200, {"content-type": "text/event-stream"}, data.encode()

code, out, err, cfg = standin.run(sys.argv[1], ARGS, answer, settings)
print("exit", code, "| stdout", repr(out[:80]), "| stderr", repr(err[:200]))
for i, names in enumerate(offered):
    print("request", i, "offers", names)
for (name, _), r in zip(answer.plan, results):
    print(name, "->", *r)
here = os.path.dirname(os.path.abspath(__file__))
print("marks left:", sorted(f for d in (cfg, here) for f in os.listdir(d) if f.startswith("ran-")))
```

### p_hup.py

```python
"""The terminal closes while the relay runs. Stub `claude`, the first pass's own harness."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import *
import pty
e = Env()
e.transcript(A, [entry("user", "go"), limit_error()])
e.register(A, "demo-1a", os.getpid())
e.answer("relay", out="SENT demo-1a\n", sleep=5, marker="relay-done")
mark = os.path.join(e.bin, "relay-done")
pid, fd = pty.fork()
if pid == 0:
    os.execve(sys.executable, [sys.executable, os.path.join(INST, "cclimitwatch"), "watch", "--every", "10",
                               "--claude", e.claude, "--state-dir", e.state], dict(os.environ, CLAUDE_CONFIG_DIR=e.cfg))
t0 = time.time()
while not e.calls("relay") and time.time() - t0 < 30:
    time.sleep(0.1)
time.sleep(0.5)
os.close(fd)  # the terminal goes away
_, st = os.waitpid(pid, 0)
print("relay had started:", bool(e.calls("relay")), "| watcher ended by signal", os.WTERMSIG(st) if os.WIFSIGNALED(st) else None,
      "| relay finished by then:", os.path.exists(mark))
time.sleep(6)
print("6 s later: relay finished", os.path.exists(mark), "| state.json written", os.path.exists(os.path.join(e.state, "state.json")))
```

### r_logs.py

```python
"""Counts only, from this machine's session logs: every usage-limit stop by the limit that caused
it, and every message from a peer session by what the receiver was doing and did next."""
import collections, datetime, glob, json, os
from concurrent.futures import ProcessPoolExecutor

def when(r):
    try:
        return datetime.datetime.fromisoformat(r["timestamp"].replace("Z", "+00:00")).timestamp()
    except (KeyError, TypeError, AttributeError, ValueError):
        return None

def one(path):
    stops, peers, before = collections.Counter(), collections.Counter(), None
    with open(path, "rb") as f:
        data = f.read()
    if b'"rate_limit"' not in data and b'"peer"' not in data:
        return stops, peers
    rows = []
    for raw in data.splitlines():
        try:
            r = json.loads(raw)
        except ValueError:
            continue
        if isinstance(r, dict) and r.get("type") in ("user", "assistant"):
            rows.append(r)
    stop = [bool(r.get("isApiErrorMessage") and r.get("error") == "rate_limit") for r in rows]
    for i, r in enumerate(rows):
        if stop[i]:
            q = r.get("quotaLimits") or {}
            stops[((r.get("timestamp") or "")[:7], r.get("apiError"), q.get("rateLimitType"))] += 1
        origin = r.get("origin")
        if i and isinstance(origin, dict) and origin.get("kind") == "peer":
            a, b = when(rows[i - 1]), when(r)
            state = "stopped on a limit" if stop[i - 1] else "quiet over 60 s" if a and b and b - a > 60 else "busy"
            peers[(state, "next entry: " + (rows[i + 1]["type"] if i + 1 < len(rows) else "none"))] += 1
    return stops, peers

if __name__ == "__main__":
    cfg = os.path.expanduser(os.environ.get("CLAUDE_CONFIG_DIR") or "~/.claude")
    paths = glob.glob(os.path.join(cfg, "projects", "*", "*.jsonl"))
    stops, peers, logs = collections.Counter(), collections.Counter(), 0
    with ProcessPoolExecutor(4) as ex:
        for s, p in ex.map(one, paths, chunksize=16):
            stops += s
            peers += p
            logs += bool(s)
    print(len(paths), "logs;", logs, "hold a stop;", sum(stops.values()), "stop entries")
    for k, n in sorted(stops.items(), key=str):
        print("  stop", n, k)
    for k, n in sorted(peers.items(), key=str):
        print("  peer message", n, k)
```

### r_registry.py

```python
"""Counts only: the names the session registry holds, and how many the instrument would accept."""
import collections, glob, json, os, re
ok, c = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$"), collections.Counter()
cfg = os.path.expanduser(os.environ.get("CLAUDE_CONFIG_DIR") or "~/.claude")
for path in glob.glob(os.path.join(cfg, "sessions", "*.json")):
    with open(path, encoding="utf-8") as f:
        r = json.load(f)
    c[(r.get("kind"), r.get("nameSource"), "accepted" if ok.match(str(r.get("name") or "")) else "not accepted")] += 1
print(sum(c.values()), "records:", dict(c))
```
