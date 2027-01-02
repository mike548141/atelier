"""Tests for secretguard.py, the PreToolUse hook that refuses a Bash command
which would print a secret file (board 450/010 row 6). Each case runs the hook
as Claude Code does: a JSON payload on stdin, a deny decision (or nothing) on
stdout. Every path, host, container and tool name here is fictional.

The ESTATE cases are the original guard's own selftest, carried over with its
estate paths moved into a repo-level config: the generalisation must block and
allow exactly what the original did once the same paths are configured."""
import importlib.util
import json
import os
import random
import subprocess
import sys
import tempfile
import time
import unittest

HOOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "secretguard.py")
_spec = importlib.util.spec_from_file_location("secretguard", HOOK)
secretguard = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(secretguard)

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
    (True, "grep -n config-read.py /run/secrets/x"),
    (True, "cat tools/config-read.py /run/secrets/x"),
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

# Every built-in shape, one by one (160/1620 SG8).
SHAPES = [(True, "cat x/" + name) for name in (
    ".env", ".env.local", "prod.env", "id_rsa", "id_dsa", "id_ecdsa", "id_ed25519", "server.key", "privkey1.pem",
    "tls-key.pem", "tls_key.pem", ".netrc", ".pgpass", ".git-credentials", ".aws/credentials")] + [
    (True, "cat /run/secrets/x")] + [
    (False, "cat x/.env." + name) for name in ("example", "sample", "template", "dist", "defaults")]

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
    (True, "cat .env | tee x"),
    (True, "cat .env | sort"),
    (True, "cat .env | sort | uniq -c"),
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


# Each printing verb, one by one (160/1620 SG3, SG8).
VERBS = [(True, v + " .env") for v in (
    "cat head tail less more strings xxd od hexdump awk sed tac nl bat base64 jq yq gawk most base32 "
    "sort uniq cut paste column fold rev comm fmt pr expand zcat").split()] + [
    (True, v + " KEY .env") for v in "grep egrep fgrep rg".split()]

# A verb by path, a program that only some stages run, and a name the shell makes
# (160/1620 SG3, 160/2090 GV5). Built-in set alone.
READS = [
    # by path, by backslash, behind a wrapper or a remote shell
    (True, "/bin/cat .env"),
    (True, "/usr/bin/head -3 .env"),
    (True, "ls; /opt/homebrew/bin/rg KEY .env"),
    (True, "\\cat .env"),
    (True, "LC_ALL=C sudo sort .env"),
    (True, "ssh h 'sort /x/a.env'"),
    (True, "ssh -p 22 u@h sort /x/a.env"),
    (True, "bash -c 'sort .env'"),
    (True, "docker exec -i app cut -c1-80 /x/a.env"),
    (True, "for f in *.env; do sort \"$f\"; done"),
    (True, "F=.env; sort $F | head"),
    (True, "diff .env .env.example"),
    (True, "tr -d '\\r' < .env"),
    (True, "F=.env; tr a b < \"$F\""),
    (True, "tee /dev/stderr < .env"),
    (True, "dd if=.env"),
    (True, "cut -d= -f2 .env"),
    (True, "cut -d= -f1,2 .env"),
    # a file they write, names only, or a word that is no such program
    (False, "echo A=b | tee -a .env"),
    (False, "dd if=/dev/urandom of=server.key count=1"),
    (False, "dd if=.env of=/x/copy"),
    (False, "sort -u a.txt b.txt > .env"),
    (False, "sort -o .env .env"),
    (False, "diff -q .env .env.example"),
    (False, "diff --brief .env b.env"),
    (False, "cut -d= -f1 .env"),
    (False, "cut -d '=' -f 1 .env"),
    (False, "ls .env | sort"),
    (False, "sort notes.txt; ls .env"),
    (False, "git diff --stat -- .env"),
    (False, "git log --sort x; docker pull sort; ls .env"),
    (False, "git commit -m 'sort: diff and cut of the .env names'"),
    (False, "ls docs/head-notes.md cat.txt .env"),
    (False, "git cat-file -t HEAD:.env"),
    (False, "M=\"grep -E 'a|b' .env\"; echo x"),
    # a glob or a brace list the shell would expand to one
    (True, "cat .env*"),
    (True, "cat /x/*.env*"),
    (True, "cat /x/.e*"),
    (True, "cat /x/*env"),
    (True, "cat .en[v]"),
    (True, "cat ~/.ssh/id_*"),
    (True, "cat ~/.aws/*"),
    (True, "cat .env{,.local}"),
    (True, "tail -n +1 .env*"),
    (True, "cat \"$D\"/.env*"),
    (True, "ssh h 'cat /x/.env*'"),
    (True, "for f in .env*; do cat \"$f\"; done"),
    (True, "for f in /x/*.env*; do echo \"== $f\"; cat \"$f\"; done"),
    (True, "for f in /x/.env{,.local}; do cat \"$f\"; done"),
    (True, "F=/x/.env*; cat $F"),
    (False, "cat *"),
    (False, "head -3 *"),
    (False, "cat docs/*"),
    (False, "cat *.md *.txt"),
    (False, "cat certs/*.pem"),
    (False, "grep -rn x src/*/*.py"),
    (False, "cat *.env.example"),
    (False, "cat ~/.ssh/id_*.pub"),
    (False, "cat ~/.ssh/*.pub"),
    (False, "cat notes/e*"),
    (False, "grep -n 'id_[a-z]*' src/x.py"),
    (False, "grep -rn \"\\.e.*\" src"),
    (False, "P='id_[a-z]*'; grep -n \"$P\" src/x.py"),
    (False, "sed -n 's/.e*//p' notes.md"),
    (False, "grep -n '? *em\\(a\\|b\\)' src/x.js | head"),
    (False, "grep -nE '.*key' src/x.py; echo it's; grep -n .*key x.py"),
    (False, "jq '{a,b}' x.json"),
    (False, "ls .env*"),
    (False, "for f in .env*; do ls -l \"$f\"; done"),
    (False, "for f in .env*; do wc -l < \"$f\"; done"),
    (False, "cat /run/[z-a]/x"),
    # a default names a file as plainly as an assignment does
    (True, "cat \"${ENV_FILE:-/x/a.env}\""),
    (True, "cat ${F-/x/a.env}"),
    (True, "cat ${1:-${HOME}/.env}"),
    (True, "F=\"${1:-/x/a.env}\"; cat \"$F\""),
    (True, "ENV_FILE=${ENV_FILE:=/x/a.env}; head -5 \"$ENV_FILE\""),
    (True, "cat \"${D:-/x}/a.env\""),
    (False, "cat \"${F:-.env.example}\""),
    (False, "F=${1:-README.md}; cat $F; ls .env"),
    (False, "sha256sum \"${F:-.env}\""),
]


# Which heredocs a shell reads, and where one ends (160/1620 SG9, 160/2090 GV4).
R = "\ncat /x/a.env\nEOF"
HERE = [
    (True, "ssh h <<EOF" + R),
    (True, "ssh -T -p 22 u@h <<'EOF'" + R),
    (True, "sudo -i <<EOF" + R),
    (True, "sudo -u app -i <<EOF" + R),
    (True, "sudo su - app <<EOF" + R),
    (True, "bash -euo pipefail <<EOF" + R),
    (True, "bash -o pipefail <<EOF" + R),
    (True, "bash -s -- 'one arg' <<EOF" + R),
    (True, "bash 2>&1 <<EOF" + R),
    (True, "bash > /x/out.log <<EOF" + R),
    (True, "ssh h bash <<EOF" + R),
    (True, "ssh h 'bash' <<EOF" + R),
    (True, "ssh h 'cd /x && sudo bash -s' <<EOF" + R),
    (True, "docker exec -i app sh <<EOF" + R),
    (True, "kubectl exec -i pod -- bash <<EOF" + R),
    (True, "zsh <<EOF" + R),
    (True, "dash <<EOF" + R),
    (True, "ksh <<EOF" + R),
    (True, "busybox sh <<EOF" + R),
    (True, "nohup sh <<EOF &" + R),
    (True, "source /dev/stdin <<EOF" + R),
    (True, "cat <<EOF | ssh h bash" + R),
    (True, "cat <<EOF | ssh h" + R),
    (True, "cat <<EOF | sudo -u app bash" + R),
    (True, "cat <<EOF |& sh" + R),
    (True, "cat <<EOF | tee /x/y.sh | bash" + R),
    (True, "ssh h 'bash -s' <<EOF 2>&1 | tail -5" + R),
    (True, "bash -c \"$(cat <<EOF" + R + "\n)\""),
    (True, "sh -ec \"$(cat <<'EOF'" + R + "\n)\""),
    (True, "eval \"$(cat <<'EOF'" + R + "\n)\""),
    (True, "bash < <(cat <<EOF" + R + "\n)"),
    (True, "bash <<\\EOF" + R),
    (True, "bash <<'END-1'\ncat /x/a.env\nEND-1"),
    (True, "ssh h 'bash <<EOF" + R + "'"),
    (True, "bash <<A <<B\nx\nA\ncat /x/a.env\nB"),
    (True, "bash <<EOF\nbash <<IN\ncat /x/a.env\nIN\nEOF"),
    # lines the shell joins
    (True, "bash \\\n<<EOF" + R),
    (True, "bash \\\n  -s <<EOF" + R),
    (True, "cat <<EOF | \\\nsh" + R),
    (True, "ssh h 'bash -s' \\\n  <<EOF" + R),
    (True, "ssh h \\\n  'bash -s' <<EOF" + R),
    # what follows a heredoc, or a `<<` that is none, is still read
    (True, "cat <<EOF-1\nhello\nEOF-1\ncat /x/a.env"),
    (True, "echo \"note: use <<EOF for heredocs\"\ncat .env"),
    (True, "n=2; echo $((1 << n))\ncat .env"),
    (True, ": <<X-1\ncat .env"),
    (True, "ssh h 'cat > /x/y <<EOF\nhi\nEOF'; cat .env"),
    # data: a script is named, or no shell reads it
    (False, "cat <<EOF | bash /x/render.sh" + R),
    (False, "bash -x /x/a.sh <<EOF" + R),
    (False, "bash -c 'wc -l' <<EOF" + R),
    (False, "tee /x/sh <<EOF" + R),
    (False, "git commit -m 'use zsh' <<EOF" + R),
    (False, "git commit -m \"$(cat <<'EOF'" + R + "\n)\""),
    (False, "gh pr create --body \"$(cat <<'EOF'" + R + "\n)\""),
    (False, "ssh h 'cat > /x/y' <<EOF" + R),
    (False, "ssh h 'cat > /x/y <<EOF" + R + "'"),
    (False, "ssh h psql <<EOF" + R),
    (False, "python3 - <<'EOF'\nprint('cat /x/a.env; bash')\nEOF"),
    (False, "bash <<EOF | sha256sum" + R),
    (False, "cat <<EOF | sh | wc -l" + R),
]


# Whether a later value replaces an earlier one (160/2090 GV1), and the trims.
A = "D=/x/a.env; "
SCOPES = [
    # bash still holds the first value at the read
    (True, A + "[ -f \"$D\" ] || { echo missing; D=README.md; }; cat \"$D\""),
    (True, A + "[ -f \"$D\" ] ||\n{ echo missing\nD=README.md\n}\ncat \"$D\""),
    (True, A + "[ -n \"$1\" ] && { echo x; D=README.md; }; cat \"$D\""),
    (True, A + "f() { D=README.md; }; cat \"$D\""),
    (True, "file=/x/a.env\nshow() { local file=$1; echo \"$file\"; }\ncat \"$file\""),
    (True, A + "(D=README.md; ls); cat \"$D\""),
    (True, A + "D=README.md true; cat \"$D\""),
    (True, A + "echo D=README.md; cat \"$D\""),
    (True, A + "docker run -e D=/app/x img; cat \"$D\""),
    (True, "D=/x/a.env\n# D=README.md\ncat \"$D\""),
    (True, A + "ssh h 'D=README.md; ls'; cat \"$D\""),
    (True, A + "bash -c \"D=README.md; ls\"; cat \"$D\""),
    (True, A + "case $1 in a) if [ -n \"$2\" ]; then echo x; fi; D=README.md;; esac; cat $D"),
    (True, A + "select x in a; do D=README.md; break; done; cat \"$D\""),
    (True, A + "while true; do D=README.md; break; done; cat $D"),
    (True, A + "until true; do D=README.md; done; cat $D"),
    (True, A + "false || D=README.md; cat $D"),
    (True, A + "true | D=README.md; cat $D"),
    (True, A + "for i in 1; do D=README.md; done; cat \"$D\""),
    (True, "declare -x D=/x/a.env; cat $D"),
    (True, "readonly D=/x/a.env; cat $D"),
    (True, "typeset D=/x/a.env; cat $D"),
    # a plain one, in this shell, replaces it
    (False, A + "stat $D; D=README.md; cat $D"),
    (False, A + "export D=README.md; cat $D"),
    (False, A + "D='a;b.md' E=x; cat $D"),
    (False, A + "{ D=README.md; }; cat \"$D\""),
    (False, A + "ls $D\nD=README.md\ncat $D"),
    (False, "for f in *.env; do ls -l \"$f\"; done; for f in *.md; do cat \"$f\"; done"),
    (False, "for f in *.env; do ls -l \"$f\"; done; f=README.md; cat \"$f\""),
    (False, "if true; then ls; fi; " + A + "D=b.md; cat $D"),
    # trims
    (True, "f=zz/x/a.env; cat ${f#zz}"),
    (True, "f=/x/a.env.x.y; cat ${f%%.x*}"),
    (True, "f=my-.netrc; cat ${f#my-}"),
    (True, "f=a-b-.netrc; cat ${f##*-}"),
    (False, "f=/x/a.env; cat ${f%.env}.md"),
    (False, "f=/x/a.env; cat /y/${f##*env}b"),
    (True, "F=/x/a.env; cat ${F%[z-a]}"),
    (True, "F=/x/a.env; cat ${F%[a-Z]}"),
    # a read named before its verb, and a `>` inside quotes
    (True, "F=/x/a.env; < \"$F\" cat"),
    (True, "F=/x/a.env; grep -e '->' \"$F\" -e 'x'"),
    (True, "F=/x/a.env; awk '$1 > 0' \"$F\" 'z'"),
    (False, "F=/x/a.env; grep -e 'x' b.md > \"$F\""),
    (False, "F=/x/a.env; case \"$F\" in a) cat README.md;; esac"),
    # said in the docstring to be out of reach
    (False, "D=/x/a; D+=.env; cat $D"),
    (False, "show() { cat \"$1\"; }; show /x/a.env"),
]


# Flags, quotes and messages (160/1620 SG11, 160/2090 GV7, GV8).
FLAGS = [
    # a flag's value, or a word of a quoted pattern, is no flag
    (True, "grep -e KEY -e -c .env"),
    (True, "grep -e 'A|B' -e -c .env"),
    (True, "grep 'KEY -q' .env"),
    (True, "grep 'D -c' .env"),
    (True, "grep -e 'A -l' -e KEY .env"),
    (True, "grep -A1 KEY .env"),
    (True, "grep -i KEY .env"),
    (True, "grep -n KEY .env -- -c"),
    (True, "rg -r -l KEY .env"),
    (True, "F=.env; grep -e -q \"$F\""),
    (False, "grep -rlE 'A|B' .env"),
    (False, "grep -e 'A|B' -c .env"),
    (False, "grep KEY .env -ic"),
    (False, "grep --count KEY .env"),
    (False, "grep --quiet KEY .env && echo yes"),
    (False, "rg --files-with-matches KEY .env"),
    (False, "egrep -q KEY .env"),
    # `-i` after the file is, to BSD sed, another file
    (True, "sed -n p .env -i.bak"),
    (True, "sed -e p .env -i"),
    (True, "sed -n -e -i .env"),
    (False, "sed -i.bak s/a/b/ .env"),
    (False, "sed -i '' -e s/a/b/ .env"),
    (False, "sed -Ei s/a/b/ .env"),
    (False, "sed -e s/a/b/ -i .env"),
    (False, "sed s/a/b/ -i .env"),
    # quotes: a flag that holds a command, a host named like a verb, three levels
    (True, "gcloud compute ssh vm --command=\"grep -E 'A|B' /x/a.env\""),
    (True, "ssh tail-host \"grep -E 'A|B' /x/a.env\""),
    (True, "F=/x/a.env; ssh grep-l-host cat $F"),
    (True, "ssh h \"bash -c \\\"sh -c 'grep -E \\\\\\\"A|B\\\\\\\" /x/a.env'\\\"\""),
    (True, "ssh a \"ssh b 'ssh c \\\"cd /x; grep -E A a.env\\\"'\""),
    (False, "gh api x --jq='.a | .b' ; ls .env"),
    # a message is no command; what stands beside one is
    (False, "git commit -m \"fix: grep -E 'a|b' now reads .env files\""),
    (False, "git commit -am 'docs: cat .env is refused; head .env too'"),
    (False, "git commit -m 'one' -m 'then `cat .env` | head' -- a.py"),
    (False, "git tag -a v1 -m 'cat .env'"),
    (False, "gh pr create --title 'cat .env' --body \"never cat .env; say why\""),
    (True, "git commit -m 'x'; cat .env"),
    (True, "git commit -m 'x' && head .env"),
    (True, "git commit -m \"it's `cat .env`\""),
    (True, "git commit -m 'x | cat .env"),
    (True, "sh -m 'cat .env; ls'"),
    (True, "ssh h 'git status; cat .env' -m 'x'"),
]


# Lines that once cost a regular expression or a loop minutes, or the hook its
# answer (160/1620 SG10, 160/2090 GV2): (the name, the command, whether refused).
def _nested_loops(words, trims):
    head = "".join("for %s in %s; do " % (v, " ".join(["x" * 50] * words)) for v in "abcd")
    return head + "cat " + "".join("${%s%%%%*}" % "abcd"[i % 4] for i in range(trims)) + "; done" * 4


HOSTILE = [
    ("repeated -s", "cat .env; sh" + " -s" * 18, True),
    ("repeated -s -a", "cat .env; bash" + " -s -a" * 12 + " x", True),
    ("trims that leave nothing", _nested_loops(8, 50), False),
    ("long trims", "D=" + "a" * 990 + "; cat " + "${D%%*b} " * 2000, False),
    ("long trims that leave nothing", "D=" + "a" * 990 + "b; cat " + "${D#*b} " * 9000, False),
    ("unended shell heredocs", "cat .env\n" + "sh <<A\n" * 1100, True),
    ("nested shell heredocs", "sh <<A\n" * 1100 + "cat .env\n" + "A\n" * 1100, True),
    ("heredocs on one line", "cat " + "<<A " * 1500 + "\n" + "A\n" * 1500, False),
    ("open substitutions", "$(" * 3000, False),
    ("open quotes", "'\"" * 3000, False),
    ("brackets", "( " * 2000 + "cat .env" + " )" * 2000, True),
    ("globs", "cat " + "*a" * 3000 + "/.e*", True),
    ("braces", "cat " + "{a,b}" * 200, False),
    ("defaults", "cat " + "${1:-" * 3000, False),
    ("assignments", "A=" * 5000 + " x; cat $A", False),
    ("stages", "sort x\n" * 3000 + "cat .env", True),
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


    def assert_verdicts(self, cases):
        """The longer tables, in this process: the built-in set alone, no hook started."""
        for expect, cmd in cases:
            with self.subTest(cmd=cmd[:300]):
                self.assertEqual(self.verdict(cmd) is not None, expect)

    def verdict(self, cmd):
        cfg = secretguard.Config()
        for pat in secretguard.DEFAULTS:
            (cfg.exclude if pat[0] == "!" else cfg.include).append((pat.lstrip("!"), "built-in"))
        return secretguard.verdict(cmd, cfg)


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

    def test_a_raw_value_flag_needs_a_consumer(self):
        # 160/1620 SG6: with no pipe the reader's stdout is the transcript.
        self.assert_cases([
            (True, "config-read.py --reveal db.password"),
            (True, "config-read.py --reveal db.password 2>&1"),
            (True, "ls; python3 tools/config-read.py --key k --reveal f; ls | wc -l"),
            (True, "config-read.py --key k --reveal f && echo ok"),
            (True, "ssh h 'cd /x; config-read.py --key k --reveal f'"),
            (True, "if true; then config-read.py --key k --reveal f; fi"),
            (True, "config-read.py --reveal=db.password"),
            (True, "config-read.py --reveal=db.password | cat"),
            (True, "{ config-read.py --key k --reveal f; } | tee x"),
            (False, "config-read.py --reveal=db.password | sha256sum"),
            (False, "config-read.py --key k --reveal f | docker login -u x --password-stdin r"),
            (False, "config-read.py --key k --reveal f |\n  docker login -u x --password-stdin r"),
            (False, "{ config-read.py --key k --reveal f; echo; } | psql"),
            (False, "config-read.py --reveal --key 'a;b' f | psql"),
            (False, "config-read.py --key 'a|b' --reveal f | psql"),
            (False, "P=$(config-read.py --key k --reveal f) psql -c 'select 1'"),
            (False, "config-read.py --help; grep -n -- --reveal tools/config-read.py"),
        ])

    def test_reveal_without_a_configured_flag_is_not_judged(self):
        self.write("repo/.atelier/secret-paths", ESTATE_CONFIG.replace("reveal: --reveal\n", ""))
        self.assertEqual(self.bash("config-read.py --key k --reveal f | cat"), "")


class BuiltInDefaults(Base):
    def test_defaults_alone(self):
        self.assert_cases(DEFAULTS)

    def test_every_built_in_shape(self):
        self.assert_verdicts(SHAPES)

    def test_ordinary_commands_pass(self):
        self.assert_cases([(False, cmd) for cmd in ORDINARY])

    def test_a_sink_excuses_only_its_own_pipeline(self):
        self.assert_verdicts(SINKS)

    def test_every_printing_verb(self):
        self.assert_verdicts(VERBS)

    def test_reads_by_path_by_glob_and_by_default(self):
        self.assert_verdicts(READS)

    def test_a_flags_value_is_no_flag_and_a_message_no_command(self):
        self.assert_verdicts(FLAGS)

    def test_no_line_is_slow_or_crashes(self):
        # Processor time, so that a busy machine does not fail it.
        for name, cmd, expect in HOSTILE:
            with self.subTest(name):
                start = time.process_time()
                self.assert_verdicts([(expect, cmd)])
                self.assertLess(time.process_time() - start, 5)

    def test_no_random_command_raises(self):
        # An exception is an allow (`main`), so each one is a hole.
        bits = ("cat |head -3 |grep -e |sort |ssh h |bash |bash -c |sudo -i |/x/a.env |.env* |{a,.env} |'|\"|\\|;|"
                "&& |\n|{ |} |( |) |D=/x/a.env |D= |$D |${D%[z-a]} |${1:-.env} |for f in *.env; do |done |if |fi "
                "|case $1 in a) |esac |<<EOF |EOF|\\\n|# |> x |$(|`|& |<( |f() |[|*|[!").split("|") + ["| wc ", "|", "|& "]
        rand = random.Random(1620)
        for _ in range(3000):
            cmd = "".join(rand.choice(bits) for _ in range(rand.randint(2, 16)))
            with self.subTest(cmd=cmd):
                self.assertIn(type(self.verdict(cmd)), (str, type(None)))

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

    def test_which_heredocs_a_shell_reads(self):
        self.assert_verdicts(HERE)

    def test_a_later_value_replaces_only_where_it_ran(self):
        self.assert_verdicts(SCOPES)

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

    def test_one_bad_byte_does_not_drop_the_config(self):
        # 160/1620 SG19: the file was dropped whole, and its paths stopped refusing.
        with open(self.write("claude/secretguard-paths", ""), "wb") as f:
            f.write(b"# caf\xe9\n*.vault\n")
        self.assertIn('"deny"', self.bash("cat x/app.vault"))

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
