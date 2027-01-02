"""Tests for secretguard.py, the PreToolUse hook that refuses a Bash command
which would print a secret file (board 450/010 row 6). Each case runs the hook
as Claude Code does: a JSON payload on stdin, a deny decision (or nothing) on
stdout. Every path, host, container and tool name here is fictional.

The ESTATE cases are the original guard's own selftest, carried over with its
estate paths moved into a repo-level config: the generalisation must block and
allow exactly what the original did once the same paths are configured."""
import json
import os
import subprocess
import sys
import tempfile
import unittest

HOOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "secretguard.py")

ESTATE_CONFIG = """\
# a fictional service estate's secret paths
/run/secrets/
/srv/vault/docker/secrets/
forwarding.secret
*/periphery/stacks/*.env   # inline comment
pointer: Use tools/config-read.py, which masks credentials.
reader: config-read.py
reader: gamectl.py config show
reveal: --reveal
"""

# (expect_block, command)
ESTATE = [
    (True, "cat /run/secrets/db_password"),
    (True, "ssh h 'sudo docker exec mc cat /server/forwarding.secret'"),
    (True, "sudo cat /srv/vault/docker/secrets/abc-def"),
    (True, "grep pass /srv/ops/periphery/stacks/gaming/.env"),
    (True, "head -c 40 /run/secrets/x | od -c"),
    (False, "grep -c pass /run/secrets/x"),
    (False, "cat /run/secrets/x | sha256sum"),
    (False, "PGPASSWORD=$(cat /run/secrets/db) psql -c 'select 1'"),
    (False, "python3 tools/config-read.py --container mc /server/forwarding.secret"),
    (False, "ls -l /run/secrets/"),
    (False, "cat docs/ROADMAP.md"),
    (False, "git log --oneline"),
    # the bypasses a cold pass measured on the original, each blocked ...
    (True, "cat /run/secrets/x # config-read.py"),
    (True, "echo config-read.py; cat /run/secrets/x"),
    (True, "config-read.py --key k --reveal f | cat"),
    (True, "python3 tools/config-read.py --key k --reveal /run/secrets/x | tee /tmp/x"),
    # ... and their near relatives
    (True, "python3 tools/config-read.py --key k --reveal f.yaml | cat"),
    (True, "python3 tools/config-read.py --key k --reveal f.yaml |& less"),
    (True, "nice -n 19 /usr/bin/python3 tools/config-read.py --key k --reveal f.yaml | xargs echo"),
    (True, "python3 tools/config-read.py --key k --reveal f.yaml >&2"),
    (True, "python3 tools/config-read.py --key k --reveal f.yaml > >(cat)"),
    (True, "tools/gamectl.py config show mc-home /data/x.yml --key k --reveal | cat"),
    (True, "cat /run/secrets/x; python3 tools/config-read.py f"),
    (True, "python3 -c 'import os' tools/config-read.py; cat /run/secrets/x"),
    (True, "tools/gamectl.py rcon mc-home cat /server/forwarding.secret"),
    # ... while the legitimate forms still pass
    (False, "python3 tools/config-read.py stacks/proxy-config/proxy.toml"),
    (False, "tools/config-read.py --key proxies.proxy.secret /data/x.yml"),
    (False, "nice -n 19 python3 tools/config-read.py --selftest"),
    (False, "/usr/bin/python3 -I tools/config-read.py /run/secrets/x"),
    (False, "cd /x && python3 tools/config-read.py --container mc /run/secrets/db"),
    (False, "python3 tools/config-read.py --container mc-proxy /server/forwarding.secret --reveal"
            " | sha256sum | cut -c1-8"),
    (False, "python3 tools/config-read.py --key k --reveal f.yaml 2>/dev/null | sha256sum"),
    (False, "tools/gamectl.py config show mc-home /data/x.yml --key proxy.secret --reveal | sha256sum"),
    (False, "docker logs proxy 2>&1 | tools/config-read.py -"),
    (False, "python3 tools/config-read.py --key tail /data/x.yml"),
]

# The built-in set alone: no config file anywhere.
DEFAULTS = [
    (True, "cat .env"),
    (True, "grep API_KEY config/.env.production"),
    (True, "tail -n 5 deploy/stack.env"),
    (True, "cat ~/.ssh/id_ed25519"),
    (True, "head certs/server.key"),
    (True, "cat /etc/ssl/private/privkey1.pem"),
    (True, "cat ~/.aws/credentials"),
    (True, "cat /run/secrets/db"),
    (True, "bash -c 'cat .env'"),
    (True, "cat ./*.env"),
    (False, "cat .env.example"),
    (False, "cat config/.env.sample"),
    (False, "cat ~/.ssh/id_ed25519.pub"),
    (False, "cat certs/fullchain.pem"),
    (False, "cat credentials.json"),
    (False, "cat package.json"),
    (False, "cat .envrc"),
    (False, "grep -q API_KEY .env"),
    (False, "grep -l API_KEY -r ."),
    (False, "rg -c API_KEY .env"),
    (False, "rg -n API_KEY --glob '!*.env' ."),
    (False, "sed -i 's/old/new/' .env"),
    (False, "sed --in-place 's/old/new/' .env"),
    (False, "sha256sum .env"),
    (False, "cat .env | wc -l"),
    # a bare `shasum` is SHA-1, so only one told to compute SHA-2 is a digest here
    (True, "cat .env | shasum"),
    (True, "cat .env | shasum -a 1"),
    (True, "cat .env | shasum -b | cut -c1-8"),
    (True, "cat .env | shasum; shasum -a 256 notes.md"),
    (False, "cat .env | shasum -a 256"),
    (False, "cat .env | shasum -a256 | cut -c1-8"),
    (False, "cat .env | shasum -ba 512"),
    (False, "cat .env | shasum --algorithm=384"),
    (False, "shasum .env"),
    (False, "ls -la .env"),
    (False, "git commit -F - <<EOF\ndocs: never cat .env\n\ncat .env printed it once\nEOF"),
    (False, "cat > notes.md <<'EOF'\nrun: grep KEY .env\nEOF"),
]

# Everyday commands on files that are not secret, a bare `shasum` among them:
# the hook stands in front of every one a session runs.
ORDINARY = [
    "git status --short && git log --oneline -5 | cat",
    "git diff HEAD~1 -- tools/floor.py | head -50",
    "git show HEAD:README.md | sed -n 1,40p",
    "git commit -m 'env: say what .env is for' -- docs/setup.md",
    "git ls-files | grep -v node_modules | wc -l",
    "git archive HEAD | shasum",
    "git log --format='%h %s' | grep -i secret | head",
    "ssh host.example.com 'uptime; df -h | tail -3'",
    "ssh -p 2222 host.example.com 'cat /etc/os-release'",
    "docker ps --format '{{.Names}}' | grep web",
    "docker logs --tail 50 web 2>&1 | grep -i error",
    "docker compose --env-file .env up -d",
    "docker inspect web | jq '.[0].State'",
    "python3 -m unittest tools.test_floor 2>&1 | tail -5",
    "python3 -c 'import json; print(json.load(open(\"package.json\")))'",
    "nice -n 15 python3 tools/floor.py --plane hook --root . | tail -20",
    "gh pr list --state open --json number,title | jq '.[].title'",
    "gh run view 1 --log | grep -n 'exit code' | head",
    "ls -la ~/.ssh /run/secrets",
    "ls *.env | head",
    "grep -rn 'TODO' src | head -20",
    "grep -n shasum tools/README.md",
    "rg -n 'sha256sum|shasum' docs | cat",
    "cat README.md | shasum",
    "cat a.txt b.txt | shasum | cut -d' ' -f1",
    "find . -name '*.md' -print0 | xargs -0 cat | shasum",
    "shasum -a 256 dist/*.tar.gz | tee checksums.txt",
    "tar cf - src | shasum > /tmp/a.sum && cat /tmp/a.sum",
    "for f in *.md; do cat \"$f\" | shasum; done",
    "sed -n '1,20p' docs/notes.md; awk '{print $1}' data.csv | sort | uniq -c",
    "curl -s https://example.com/x.json | jq .name",
    "npm test 2>&1 | tail -30",
    "cp .env.example .env && chmod 600 .env",
    "node --test instruments/a.test.js | grep -E '^# (pass|fail)'",
]


# A path held in a variable is judged on the values the same command gave it
# (board 320/1130). Built-in set alone.
VARIABLES = [
    # the five rows of the report
    (True, "cat /x/a.env"),
    (True, "for f in a b; do cat /x/$f.env; done"),
    (True, 'for f in /x/*.env; do cat "$f"; done'),
    (True, 'D=/x/a.env; cat "$D"'),
    (True, "F=a.env; cat /x/$F"),
    # ways to set one
    (True, "export D=/x/a.env; cat $D"),
    (True, "show() { local D=/x/a.env; cat $D; }; show"),
    (True, "D=/x E=b.env; cat $D/$E"),
    (True, "D=/x/a.env && cat ${D}"),
    (True, "D='/x/a.env'\ncat \"$D\""),
    (True, 'D="/x/my dir/a.env"; cat "$D"'),
    (True, "D=/run/secrets; cat $D/db"),
    (True, 'D="$(dirname /x/y)/.env"; cat "$D"'),
    (True, "FILES='a.txt\nb.env'; for f in $FILES; do cat $f; done"),
    (True, "for f in notes.txt \\\n  b.env; do\n  echo \"== $f\"\n  head -5 \"$f\"\ndone"),
    (True, "ssh h 'D=/x/a.env; sudo cat \"$D\"'"),
    (True, 'ssh h "D=/x/a.env; cat \\$D"'),
    # nesting, in order
    (True, 'R=/x; D=$R/conf; for f in "$D"/*.env; do tail -3 "$f"; done'),
    (True, "for d in a b; do for f in x.md y.env; do cat $d/$f; done; done"),
    (False, "cat $D; D=/x/a.env"),
    # trims
    (True, "for f in *.env.example; do cat ${f%.example}; done"),
    (True, "f=/x/a.env; cat /y/${f##*/}"),
    (True, "f=/x/a.env; cat ${f:-none}"),
    (False, "f=/x/a.env; cat ${f%.env}.md"),
    (False, "f=/x/a.env; cat ${f%%/a*}/README"),
    # a later plain value replaces; one that may not have run does not
    (False, "D=/x/a.env; stat $D; D=README.md; cat $D"),
    (True, "D=/x/a.env; if test -n \"$1\"; then D=README.md; fi; cat $D"),
    (True, "if test -n \"$1\"; then D=/x/a.env; else D=b.md; fi; cat $D"),
    (True, "case $1 in a) D=/x/a.env;; *) D=b.md;; esac; cat $D"),
    (True, "D=/x/a.env; [ -n \"$1\" ] && D=b.md; cat $D"),
    (True, 'for f in *.env; do case "$f" in a*) cat "$f";; esac; done'),
    (True, 'for f in *.env; do if [ -s "$f" ]; then cat "$f"; fi; done'),
    # the contents are not printed
    (False, 'for f in *.env; do echo "$f"; done'),
    (False, 'for f in *.env; do grep -c KEY "$f"; grep -q KEY "$f" && echo yes; done'),
    (False, 'for f in *.env; do stat -f %Lp "$f"; ls -l "$f"; wc -l "$f"; done'),
    (False, 'for f in *.env; do cp "$f" /y/; chmod 600 "$f"; sha256sum "$f"; done'),
    (False, 'for f in *.env; do cat "$f" | sha256sum; done'),
    (False, "D=/x/a.env; sed -i s/a/b/ $D"),
    (False, "D=/x/a.env"),
    (False, "D=/x/a.env; cat README.md"),
    (False, 'D=/x/a.env; cat > "$D" <<EOF\nA=b\nEOF'),
    (False, 'D=/x/a.env; grep -v x notes.md >> $D'),
    (False, 'for f in a.env b; do case "$f" in b) cat README.md;; esac; done'),
    # a read fed to a program, brackets and nesting included
    (False, 'D=/x/a.env; P=$(cat "$D") psql'),
    (False, "D=/x/a.env; V=$(grep '(a)' \"$(dirname $D)/notes\" $D | cut -c1) run"),
    (False, "D=/x/a.env; V=`cat $D` run"),
    # exempt shapes, and names the command never gave a value
    (False, "for f in *.env.example; do cat $f; done"),
    (False, "cat $D"),
    (False, "awk '{print $1}' a.md"),
    # out of reach, and said so in the docstring
    (False, "ls *.env | while read f; do cat $f; done"),
    (False, "F=$(ls *.env); cat $F"),
    (False, "F=(a.env b.env); cat ${F[@]}"),
]


# A separator inside quotes does not end a stage (board 320/1180). Built-in set alone.
# A heredoc a shell reads is commands; any other is data (490/010's census).
FED = [
    (True, "bash <<EOF\ncat /x/a.env\nEOF"),
    (True, "bash -s one <<'EOF'\ncat /x/a.env\nEOF"),
    (True, "sudo /bin/sh -eu <<-EOF\n\tF=/x/a.env\n\tcat \"$F\"\nEOF"),
    (True, "ssh h 'bash -s' <<'EOF'\ncat /x/a.env\nEOF"),
    (True, "cat <<EOF | sh\ncat /x/a.env\nEOF"),
    (True, "cat <<EOF | sudo -n bash -s\nhead /x/a.env\nEOF"),
    (False, "bash <<EOF\nsha256sum /x/a.env\nEOF"),
    (False, "bash <<EOF\ncat > /x/note <<IN\ncat /x/a.env\nIN\nEOF"),
    (False, "cat > /x/run.sh <<EOF\ncat /x/a.env\nEOF"),
    (False, "git commit -F - <<EOF\nbash and sh: cat /x/a.env\nEOF"),
    (False, "bash /x/a.sh <<EOF\ncat /x/a.env\nEOF"),
    (False, "cat <<EOF | sha256sum\ncat /x/a.env\nEOF"),
    (False, "cat <<EOF\ncat /x/a.env\nEOF\nbash /x/b.sh"),
]

QUOTED = [
    # a pattern or a script that holds one: written out, in a variable, in a loop
    (True, "grep -E 'A|B' /x/a.env"),
    (True, 'grep -E "A|B" /x/a.env'),
    (True, "D=/x/a.env; grep -nE 'A|B' \"$D\""),
    (True, "K=/x; for f in a.env b.env; do echo \"== $f\"; grep -E '^(export )?(A|B)=' $K/$f; done"),
    (True, "sed -n '1p;2p' /x/a.env"),
    (True, "awk '/A/ {print; next}\n/B/ {print}' /x/a.env"),
    (True, "jq '.a | .b' /run/secrets/x"),
    (True, "grep a\\|b /x/a.env"),
    (True, "grep KEY \\\n  /x/a.env"),
    (True, "grep $'it\\'s|B' /x/a.env"),
    # the same inside a remote command or an inline shell
    (True, "ssh h \"grep -E 'A|B' /x/a.env\""),
    (True, "ssh h 'cd /x; sudo grep -E \"A|B\" a.env'"),
    (True, 'ssh h "cd /x; grep -E \\"A|B\\" a.env"'),
    (True, "D=/x/a.env; ssh h \"cd /x; grep -E 'A|B' $D\""),
    # a quoted command is judged as it was: its separators are the inner shell's
    (True, 'bash -c "cat /x/a.env | head"'),
    (True, "ssh h 'sudo cat /x/a.env; ls'"),
    (True, "ssh h 'ls; sudo cat /x/a.env'"),
    (True, "ssh h 'D=/x/a.env; ls | head; cat $D'"),
    (False, "ssh h 'cat /etc/hosts; ls -l /x/a.env'"),
    (False, "D=/x/a.env; ssh h \"cat /etc/hosts; ls -l $D\""),
    (False, "bash -c 'head README.md && stat /x/a.env'"),
    # a list of paths in a quoted value is still read
    (True, "L='/x/a.env\n/x/b.env'; for f in $L; do grep -E 'A|B' $f; done"),
    (True, 'D=/run/secrets; cat "$D"/db'),
    # a value, a message or a pattern that names one is not a read of it
    (False, "M='head of the list; see .env'; echo \"$M\""),
    (False, "git commit -m 'docs: the head of it; and .env too'"),
    (False, "grep -nE 'KEY|\\.env' README.md"),
    (False, "grep -nE 'a|b' README.md; ls /x/a.env"),
    (False, "grep -nE 'a|b' .env.example"),
    (False, "grep -E 'a|b' README.md # not /x/a.env"),
    # the flags and the sinks that print no contents
    (False, "grep -cE 'A|B' /x/a.env"),
    (False, "grep -E 'A|B' -q /x/a.env"),
    (False, "sed -i 's|a|b|;s|c|d|' /x/a.env"),
    (False, "grep -E 'A|B' /x/a.env | wc -l"),
    (False, "ssh h 'grep -E \"A|B\" /x/a.env | sha256sum'"),
    (False, "cat /x/a.env | ssh h 'cat | wc -l'"),
    (False, "V=$(grep -E 'A|B' /x/a.env) run"),
    (True, "grep -E 'x|wc' /x/a.env"),            # a pattern is not a sink
    # an unbalanced quote falls back to the plain split; a comment is no quote
    (True, "echo it's; cat /x/a.env"),
    (True, "ls # don't\ncat /x/a.env"),
    (True, "ls # don't\ngrep -E 'A|B' /x/a.env"),
    (True, "D=/x/a.env; echo it's; cat $D"),
    (False, "echo it's; cat README.md; ls /x/a.env"),
    (False, "cat README.md # don't\nls /x/a.env # can't"),
]


# A digest or a count excuses the read its own pipeline holds, and no other (160/1620
# SG1, 160/2090 GV3). Built-in set alone.
SINKS = [
    # an unrelated count or digest excuses nothing
    (True, "cat .env; ls | wc -l"),
    (True, "cat .env && echo --- && ls -la | wc -l"),
    (True, "ls | wc -l; cat .env"),
    (True, "git status --short | wc -l; head -20 .env"),
    (True, "ls | wc -l\ncat .env"),
    (True, "cat .env || ls | wc -l"),
    (True, "cat .env & ls | wc -l"),
    (True, "D=.env; ls | wc -l; cat \"$D\""),
    (True, "D=.env; cat \"$D\"; ls | wc -l"),
    (True, "D=.env; cat \"$D\" | sha256sum; cat \"$D\""),
    (True, "for f in *.env; do echo \"== $f\"; cat \"$f\"; done; ls | wc -l"),
    (True, "cat .env; cat .env | wc -l"),
    (True, "{ cat .env; }; ls | wc -l"),
    (True, "if true; then cat .env; fi; ls | wc -l"),
    (True, "ssh h 'cat .env; ls | wc -l'"),
    (True, "ssh h 'cat .env; ls'; ls | wc -l"),
    # one that is text, or a comment, is no sink
    (True, "echo '| wc'; cat .env"),
    (True, "cat .env; : '| wc'"),
    (True, "cat .env # | wc"),
    (True, "cat .env; bash <<EOF\nls | wc -l\nEOF"),
    # shown or stored on the way to the sink
    (True, "cat .env | tee /dev/stderr | wc -l"),
    (True, "cat .env | sudo tee /tmp/x | sha256sum"),
    (True, "cat .env | sort | wc -l | cat; head .env | sort"),
    (True, "{ cat .env | tee /dev/tty; } | wc -l"),
    (True, "cat .env >&2 | wc -l"),
    (True, "cat .env > /tmp/x | wc -l"),
    (True, "{ cat .env; } >&2 | wc -l"),
    (True, "awk '{print > \"/dev/stderr\"}' .env | wc -l"),
    # the read's own pipeline ends in one, at any distance and through any group
    (False, "cat .env | wc -l"),
    (False, "cat .env |& wc -l"),
    (False, "cat .env 2>/dev/null | sha256sum | cut -c1-8"),
    (False, "cat .env 2>&1 | sha256sum"),
    (False, "cat .env | tr -d '\\n' | sha256sum"),
    (False, "grep KEY .env | sort -u | wc -l; ls"),
    (False, "ls; cat .env | wc -l; ls"),
    (False, "cat .env |\n  wc -l"),
    (False, "cat .env \\\n  | wc -l"),
    (False, "cat .env | # how long\n  wc -l"),
    (False, "awk '$1 > 0' .env | wc -l"),
    (False, "{ cat .env; echo x; } | sha256sum"),
    (False, "(cd /x; cat .env; ls) | sha256sum"),
    (False, "{ (cat .env; ls); ls; } | wc -l"),
    (False, "for f in *.env; do cat \"$f\"; done | sha256sum"),
    (False, "for f in *.env; do cat \"$f\" | sha256sum; done"),
    (False, "if [ -f .env ]; then cat .env; else echo none; fi | wc -l"),
    (False, "case $1 in a) cat .env;; *) ls;; esac | wc -l"),
    (False, "while true; do cat .env; break; done | wc -l"),
    (False, "ssh h 'cat .env; ls' | sha256sum"),
    (False, "ssh h 'cat .env | sha256sum; ls'"),
    (False, "cat .env | ssh h 'cat | wc -l'"),
    (False, "D=.env; cat \"$D\" | tr a b | wc -l; ls"),
]


class Base(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.root = os.path.realpath(self.t.name)
        self.ud = os.path.join(self.root, "claude")   # an empty user config dir
        self.repo = os.path.join(self.root, "repo")
        os.makedirs(self.ud)
        os.makedirs(self.repo)
        self.env = {k: v for k, v in os.environ.items() if k != "SECRETGUARD_PATHS"}
        self.env["CLAUDE_CONFIG_DIR"] = self.ud

    def tearDown(self):
        self.t.cleanup()

    def write(self, rel, text):
        p = os.path.join(self.root, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)
        return p

    def run_hook(self, payload, cwd=None):
        return subprocess.run([sys.executable, HOOK], input=payload, capture_output=True,
                              text=True, env=self.env, cwd=cwd or self.root, timeout=20)

    def bash(self, cmd, cwd=None, payload_cwd=None):
        payload = {"tool_name": "Bash", "tool_input": {"command": cmd},
                   "cwd": payload_cwd or cwd or self.repo}
        r = self.run_hook(json.dumps(payload), cwd=cwd)
        self.assertEqual((r.returncode, r.stderr), (0, ""))
        return r.stdout

    def assert_cases(self, cases, **kw):
        for expect, cmd in cases:
            with self.subTest(cmd=cmd):
                self.assertEqual('"deny"' in self.bash(cmd, **kw), expect)


class EstateConfig(Base):
    def setUp(self):
        super().setUp()
        self.write("repo/.atelier/secret-paths", ESTATE_CONFIG)

    def test_original_cases(self):
        self.assert_cases(ESTATE)

    def test_found_from_a_subdirectory(self):
        sub = os.path.join(self.repo, "a", "b")
        os.makedirs(sub)
        self.assertIn('"deny"', self.bash("sudo cat /srv/vault/docker/secrets/x", cwd=sub))

    def test_payload_cwd_wins_over_process_cwd(self):
        # The process runs outside the repo; the payload says where the session is.
        self.assertIn('"deny"', self.bash("cat /server/forwarding.secret",
                                          cwd=self.root, payload_cwd=self.repo))
        self.assertEqual(self.bash("cat /server/forwarding.secret", cwd=self.root,
                                   payload_cwd=self.ud), "")

    def test_deny_is_well_formed_and_carries_the_pointer(self):
        out = json.loads(self.bash("cat /run/secrets/db"))["hookSpecificOutput"]
        self.assertEqual((out["hookEventName"], out["permissionDecision"]), ("PreToolUse", "deny"))
        reason = out["permissionDecisionReason"]
        self.assertIn("Use tools/config-read.py, which masks credentials.", reason)
        self.assertIn("/run/secrets/", reason)          # the pattern that matched
        self.assertIn(".atelier/secret-paths", reason)  # where it came from

    def test_reveal_without_a_configured_flag_is_not_judged(self):
        self.write("repo/.atelier/secret-paths", ESTATE_CONFIG.replace("reveal: --reveal\n", ""))
        self.assertEqual(self.bash("config-read.py --key k --reveal f | cat"), "")


class BuiltInDefaults(Base):
    def test_defaults_alone(self):
        self.assert_cases(DEFAULTS)

    def test_ordinary_commands_pass(self):
        self.assert_cases([(False, cmd) for cmd in ORDINARY])

    def test_a_sink_excuses_only_its_own_pipeline(self):
        self.assert_cases(SINKS)

    def test_defaults_off(self):
        self.write("repo/.atelier/secret-paths", "defaults: off\n/run/secrets/\n")
        self.assertEqual(self.bash("cat .env"), "")
        self.assertIn('"deny"', self.bash("cat /run/secrets/db"))

    def test_repo_exemption(self):
        self.write("repo/.atelier/secret-paths", "!fixtures/*.env\n")
        self.assertEqual(self.bash("cat tests/fixtures/demo.env"), "")
        self.assertIn('"deny"', self.bash("cat deploy/demo.env"))

    def test_default_pointer(self):
        reason = json.loads(self.bash("cat .env"))["hookSpecificOutput"]["permissionDecisionReason"]
        self.assertIn("masks credentials", reason)
        self.assertIn("built-in default", reason)


class Variables(Base):
    def test_judged_on_the_values_the_command_gave(self):
        self.assert_cases(VARIABLES)

    def test_a_quoted_separator_does_not_end_a_stage(self):
        self.assert_cases(QUOTED)

    def test_a_heredoc_a_shell_reads_is_judged(self):
        self.assert_cases(FED)

    def test_masked_readers_and_reveal_under_quotes(self):
        self.write("repo/.atelier/secret-paths", ESTATE_CONFIG)
        self.assert_cases([
            (False, "python3 tools/config-read.py --key 'a|b' /run/secrets/x"),
            (False, "python3 tools/config-read.py --key 'a|b' --reveal f | sha256sum"),
            (False, "python3 tools/config-read.py --key k --reveal f | ssh h 'cat >> x; ls'"),
            (False, "tools/gamectl.py config show mc 'a;b' /data/x.yml --reveal | sha256sum"),
            (True, "python3 tools/config-read.py --key 'a|b' --reveal f | cat"),
            (True, "ssh h 'cd /x; config-read.py --key k --reveal f' | cat"),
            (True, "tools/gamectl.py rcon mc 'a;b' cat /server/forwarding.secret"),
            (True, "python3 tools/config-read.py --key 'a|b' f; grep -E 'a|b' /run/secrets/x"),
        ])

    def test_masked_reader_named_by_a_variable(self):
        self.write("repo/.atelier/secret-paths", ESTATE_CONFIG)
        self.assert_cases([
            (False, "R=tools/config-read.py; F=/run/secrets/x; python3 $R --key tail $F"),
            (True, "R=tools/config-read.py; F=/run/secrets/x; python3 $R $F; cat $F"),
        ])

    def test_reason_names_the_path_and_the_variable(self):
        out = json.loads(self.bash('D=/x/a.env; cat "$D"'))["hookSpecificOutput"]
        self.assertIn('/x/a.env, from `"$D"`, matches `*.env`', out["permissionDecisionReason"])

    def test_a_long_command(self):
        filler = 'X=/x/notes.md; sed -n 1,5p "$X"\n' * 800
        self.assertEqual(self.bash(filler), "")
        self.assertIn('"deny"', self.bash(filler + 'D=/x/a.env; cat "$D"'))
        many = " ".join(f"/x/{i}.md" for i in range(1000))
        self.assertIn('"deny"', self.bash(f'for f in {many} /x/a.env; do cat "$f"; done'))

    def test_past_the_bound_the_variable_is_not_judged(self):
        # Each ends quickly and allows, as the hook did before it read variables.
        doubled = "D=/x/ab" + "; D=$D$D" * 60 + '; F=$D.env; cat "$F"'
        loops = "".join(f"for {v} in {' '.join(map(str, range(50)))}; do " for v in "abcdef")
        for cmd in (doubled, loops + "cat $a$b$c$d$e$f; " + "done; " * 6 + "D=a.env; cat $D"):
            with self.subTest(cmd=cmd[:40]):
                self.assertEqual(self.bash(cmd), "")
        # A path written out is still judged.
        self.assertIn('"deny"', self.bash(doubled + "; cat /x/a.env"))

    def test_broken_shell_never_crashes(self):
        for cmd in ('D="/x; cat $D', "D='; cat ${D", "for f in; do cat $f; done", "cat ${}$", "$(" * 200 + "cat $F",
                    "F=a; cat ${F%[}", "for f in \\",
                    "grep 'a|b", "ssh h \"a; b 'c|d\" e", "'\"" * 99, "\\", "#'", "$'\\'"):
            with self.subTest(cmd=cmd[:30]):
                self.assertEqual(self.bash(cmd), "")


class UserLevel(Base):
    def test_claude_config_dir_file(self):
        self.write("claude/secretguard-paths", "*.vault\npointer: Use the vault reader.\n")
        reason = json.loads(self.bash("cat x/app.vault"))["hookSpecificOutput"]["permissionDecisionReason"]
        self.assertIn("Use the vault reader.", reason)

    def test_explicit_env_file(self):
        p = self.write("elsewhere/paths", "*.vault\n")
        self.env["SECRETGUARD_PATHS"] = p
        self.assertIn('"deny"', self.bash("cat x/app.vault"))

    def test_repo_pointer_beats_user_pointer(self):
        self.write("claude/secretguard-paths", "pointer: USER POINTER\n")
        self.write("repo/.atelier/secret-paths", "pointer: REPO POINTER\n")
        reason = json.loads(self.bash("cat .env"))["hookSpecificOutput"]["permissionDecisionReason"]
        self.assertIn("REPO POINTER", reason)
        self.assertNotIn("USER POINTER", reason)


class NeverBlocksOnBadInput(Base):
    def test_malformed_payloads(self):
        for payload in ("not json", "[]", "null", json.dumps({"tool_input": {"command": 7}}),
                        json.dumps({"tool_name": "Bash"})):
            with self.subTest(payload=payload):
                r = self.run_hook(payload)
                self.assertEqual((r.returncode, r.stdout, r.stderr), (0, "", ""))

    def test_other_tools_pass(self):
        r = self.run_hook(json.dumps({"tool_name": "Read", "tool_input": {"command": "cat .env"},
                                      "cwd": self.repo}))
        self.assertEqual((r.returncode, r.stdout), (0, ""))

    def test_unreadable_config_falls_back(self):
        os.makedirs(os.path.join(self.repo, ".atelier", "secret-paths"))   # a dir, not a file
        os.makedirs(os.path.join(self.ud, "secretguard-paths"))
        self.assertIn('"deny"', self.bash("cat .env"))                     # defaults still hold

    def test_payload_cwd_missing_on_disk(self):
        self.assertEqual(self.bash("ls", payload_cwd=os.path.join(self.root, "gone")), "")


class Cli(Base):
    def cli(self, *args):
        return subprocess.run([sys.executable, HOOK, *args], capture_output=True, text=True,
                              env=self.env, cwd=self.repo, timeout=20)

    def test_try(self):
        self.write("repo/.atelier/secret-paths", ESTATE_CONFIG)
        r = self.cli("--try", "cat /run/secrets/x")
        self.assertEqual(r.returncode, 1)
        self.assertIn("Refused", r.stdout)
        r = self.cli("--try", "cat README.md")
        self.assertEqual((r.returncode, r.stdout.strip()), (0, "allowed"))

    def test_show(self):
        self.write("repo/.atelier/secret-paths", ESTATE_CONFIG)
        out = self.cli("--show").stdout
        for want in ("built-in defaults", "secret  forwarding.secret", "exempt  .env.example",
                     "reader  gamectl.py config show", "reveal  --reveal",
                     "pointer: Use tools/config-read.py"):
            self.assertIn(want, out)


if __name__ == "__main__":
    unittest.main()
