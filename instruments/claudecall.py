"""The one place atelier starts a headless Claude session (`490/020`).

Not a tool: `ccfleet` and `cclimitwatch` load it. It builds the launch line and
ends what it started. For a short call it also runs it to its end and hands back
what it printed. Which repo a session runs in, what it may do, its worktree and
its claim stay with the caller: those are `ccfleet`'s, and a probe needs none.

Three things every launch here does, each learnt from a run that went wrong:

  * stdin is /dev/null. `claude -p` waits on an inherited stdin for ever.
  * The session gets its own process group, and a time limit or a ^C ends the
    whole group. Ending only `claude` leaves what it started running, and one of
    those holding the output pipe keeps the caller waiting past its limit.
  * A call that cannot start or runs out of time is an answer, not an exception:
    the exit codes 127 and 124, as a shell gives them.

Python 3.9, standard library only.
"""

import os
import signal
import subprocess

NOT_STARTED = 127
TIMED_OUT = 124


def launch_line(claude, args, prompt, nice=0):
    """The argv of one headless session. The prompt goes last, so `args` must
    not end in an option that takes a list."""
    return [*(["nice", "-n", str(nice)] if nice else []), claude, "-p", *args, prompt]


def start(argv, cwd, stdout, stderr, env=None, text=None):
    """Start a session and return its process: no stdin, its own process group."""
    return subprocess.Popen(argv, cwd=cwd, stdin=subprocess.DEVNULL, stdout=stdout, stderr=stderr,
                            env=env, text=text, start_new_session=True)


def kill_group(p, grace=30):
    """End a session and everything it started: TERM to its process group,
    then KILL after `grace` seconds."""
    for sig, wait in ((signal.SIGTERM, grace), (signal.SIGKILL, 10)):
        try:
            os.killpg(p.pid, sig)
        except (ProcessLookupError, PermissionError):
            pass
        try:
            p.wait(timeout=wait)
            return
        except subprocess.TimeoutExpired:
            continue


def call(claude, args, prompt, timeout, cwd=None, env=None):
    """(exit code, stdout, stderr) of one short session, run to its end within
    `timeout` seconds. It never raises for a session that could not start
    (NOT_STARTED) or ran out of time (TIMED_OUT): stderr says which."""
    try:
        p = start(launch_line(claude, args, prompt), cwd, subprocess.PIPE, subprocess.PIPE, env, text=True)
    except OSError as e:
        return NOT_STARTED, "", f"cannot run {claude}: {e.strerror or e}"
    try:
        out, err = p.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        kill_group(p, grace=2)
        for pipe in (p.stdout, p.stderr):
            pipe.close()
        return TIMED_OUT, "", f"no answer in {timeout} s"
    except BaseException:
        kill_group(p, grace=2)
        raise
    return p.returncode, out or "", err or ""
