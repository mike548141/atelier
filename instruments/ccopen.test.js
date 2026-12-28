// Stdlib-only tests for ccopen — node:test + node:assert, zero third-party dep.
// Run:  node --test instruments/ccopen.test.js
//
// Every test builds its own world in a temporary directory: throwaway git repos
// with a local bare origin, a fake HOME (so ~/.claude/projects is a fixture,
// never the real store), an isolated git config, synthetic transcripts, and a
// stub standing in for `gh` through $CCCLOSE_GH (ccopen reuses ccclose's seams).
// No test reads the real ~/.claude, a real repo or the network.

const test = require('node:test');
const assert = require('node:assert');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { execFileSync, spawnSync } = require('node:child_process');

const co = require('./ccopen');

const SCRIPT = path.join(__dirname, 'ccopen');
const TOOLS = path.join(__dirname, '..', 'tools');
const MIN = 60000;
const NOW = Date.now();
// A synthetic identity, spelled so no scanner reads it as a real address.
const EMAIL = 't' + String.fromCharCode(64) + 'x.invalid';
const SELF = 'aaaa1111-0000-4000-8000-000000000001';
const OTHER = 'bbbb2222-0000-4000-8000-000000000002';
const DEAD = 'dead0001-0000-4000-8000-000000000003';
const READ_IDS = ['kind', 'sync', 'live', 'interrupted', 'handups', 'ci', 'pin', 'files', 'load', 'waiting', 'scanners'];

// --- the fixture world ---------------------------------------------------

function world() {
  // realpath: a transcript's cwd is matched to a worktree by real path, and the
  // temp dir is a symlink on macOS.
  const base = fs.realpathSync(fs.mkdtempSync(path.join(os.tmpdir(), 'ccopen-test-')));
  const home = path.join(base, 'home');
  fs.mkdirSync(path.join(home, '.claude', 'projects', 'proj'), { recursive: true });
  const gitconfig = path.join(base, 'gitconfig');
  fs.writeFileSync(gitconfig, '');
  const env = {
    PATH: process.env.PATH, HOME: home, TMPDIR: os.tmpdir(),
    GIT_CONFIG_GLOBAL: gitconfig, GIT_CONFIG_NOSYSTEM: '1',
    GIT_AUTHOR_NAME: 'T', GIT_AUTHOR_EMAIL: EMAIL, GIT_COMMITTER_NAME: 'T', GIT_COMMITTER_EMAIL: EMAIL,
    CCCLOSE_GH: path.join(base, 'no-gh-here'),
    // No atelier checkout unless a test points one: the pin read must say so.
    CCCLOSE_ATELIER: path.join(base, 'no-atelier-here'),
    // A quiet machine unless a test says otherwise: the real load average must
    // never decide whether a fixture reads as ready (180/220).
    CCOPEN_LOADAVG: '0.10,0.10,0.10', CCOPEN_CORES: '4',
    // The machine reading is ccfleet's (490/120). A stand-in that reports a
    // quiet machine, so the real memory, swap and heat never decide a fixture.
    CCOPEN_CCFLEET: path.join(base, 'ccfleet-stand-in'),
  };
  const w = { base, home, env };
  machineStub(w, {});
  return w;
}

// The ccfleet stand-in: prints `{at, machine}` as `ccfleet status --machine --json`
// does, with the fields overridden, or misbehaves the way `fail` says.
function machineStub(w, fields, fail = null) {
  const machine = { at: '2026-12-13T00:00:00Z', cpus: 4, cpu_speed_pct: 100, cpu_use_pct: 5, load: [0.1, 0.1, 0.1], mem_pct: 62,
    swap_used_gb: 0.5, swap_total_gb: 4, disk_gb: 84, power: 'mains', battery_pct: 100, why: {}, ...fields };
  const body = fail && fail.text !== undefined ? fail.text : JSON.stringify({ at: machine.at, machine });
  const file = w.env.CCOPEN_CCFLEET;
  fs.writeFileSync(file, [
    fail && fail.shebang ? `#!/usr/bin/env ${fail.shebang}` : '#!/bin/sh',
    fail && fail.sleep ? `exec sleep ${fail.sleep}` : ':',
    // The arguments are what ccopen asked for: the stand-in refuses any other call.
    '[ "$1 $2 $3" = "status --machine --json" ] || { echo "stand-in: unexpected arguments: $*" >&2; exit 64; }',
    `cat <<'END'`, body, 'END',
    fail && fail.exit ? `exit ${fail.exit}` : ':', ''].join('\n'));
  fs.chmodSync(file, 0o755);
}

function sh(w, cwd, args) {
  return execFileSync('git', args, { cwd, env: w.env, encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'] }).trim();
}
function write(root, rel, text) {
  const p = path.join(root, rel);
  fs.mkdirSync(path.dirname(p), { recursive: true });
  fs.writeFileSync(p, text);
}
function commit(w, root, msg) {
  sh(w, root, ['add', '--', '.']);
  sh(w, root, ['commit', '-q', '-m', msg]);
  return sh(w, root, ['rev-parse', 'HEAD']);
}
// A repo on main with one commit, pushed to a local bare origin.
function repo(w, name = 'repo') {
  const root = path.join(w.base, name);
  const bare = path.join(w.base, `${name}.git`);
  fs.mkdirSync(root);
  sh(w, w.base, ['init', '-q', '--bare', '-b', 'main', bare]);
  sh(w, root, ['init', '-q', '-b', 'main']);
  sh(w, root, ['remote', 'add', 'origin', bare]);
  write(root, 'README.md', 'demo\n');
  commit(w, root, 'init');
  sh(w, root, ['push', '-q', '-u', 'origin', 'main']);
  sh(w, root, ['remote', 'set-head', 'origin', 'main']);
  return root;
}
// Land a commit on origin from another clone, so root's ref is stale until a fetch.
function pushElsewhere(w, root, file = 'peer.txt') {
  const bare = path.join(w.base, `${path.basename(root)}.git`);
  const other = fs.mkdtempSync(path.join(w.base, 'peer-'));
  sh(w, w.base, ['clone', '-q', bare, other]);
  write(other, file, 'from a peer\n');
  commit(w, other, `peer adds ${file}`);
  sh(w, other, ['push', '-q', 'origin', 'main']);
  return sh(w, other, ['rev-parse', 'HEAD']);
}
// Make a repo read as atelier itself, or as a child pinned at an atelier sha.
function asAtelier(w, root) {
  write(root, 'tools/pins.py', '# stand-in\n');
  write(root, 'docs/method/PROPAGATION.md', '# propagation\n');
  commit(w, root, 'atelier markers');
  sh(w, root, ['push', '-q', 'origin', 'main']);
}
function asChild(w, root, sha = 'abc1234def') {
  write(root, 'CLAUDE.md', `# child\n\nDoctrine pinned \`atelier@${sha}\`.\n`);
  commit(w, root, 'claude');
  sh(w, root, ['push', '-q', 'origin', 'main']);
}
// A generated board with one item file per entry, committed and pushed.
function withBoard(w, root, items) {
  write(root, 'docs/ROADMAP.md', '<!-- GENERATED by tools/board.py -->\n# Board\n');
  Object.entries(items).forEach(([name, text]) => write(root, `docs/roadmap/010-area/${name}`, text));
  commit(w, root, 'board');
  sh(w, root, ['push', '-q', 'origin', 'main']);
}

// A transcript for `session` working in `cwd`, written `agoMs` ago.
function transcript(w, session, cwd, agoMs = 0) {
  const file = path.join(w.home, '.claude', 'projects', 'proj', `${session}.jsonl`);
  fs.writeFileSync(file, `${JSON.stringify({ type: 'user', cwd, gitBranch: 'main' })}\n${JSON.stringify({ type: 'ai-title', aiTitle: 'Some other work' })}\n`);
  const t = (NOW - agoMs) / 1000;
  fs.utimesSync(file, t, t);
  return file;
}

// A gh stub: auth status, `pr list` and `run list` from JSON files. Every
// `run list` call's arguments are appended to run-list.args, one line a call.
function ghStub(w, { prs = [], authOk = true, listOk = true, runs = [], runsErr = null } = {}) {
  const dir = path.join(w.base, 'gh');
  fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(path.join(dir, 'prs.json'), JSON.stringify(prs));
  fs.writeFileSync(path.join(dir, 'runs.json'), JSON.stringify(runs));
  const stub = path.join(dir, 'gh');
  fs.writeFileSync(stub, `#!/bin/sh
case "$1 $2" in
  "auth status") ${authOk ? 'exit 0' : 'exit 1'} ;;
  "pr list") ${listOk ? `cat "${dir}/prs.json"` : 'exit 1'} ;;
  "run list") echo "$*" >> "${dir}/run-list.args"; ${runsErr === null ? `cat "${dir}/runs.json"` : `echo '${runsErr}' >&2; exit 1`} ;;
  *) exit 2 ;;
esac
`);
  fs.chmodSync(stub, 0o755);
  return stub;
}
const githubRemote = (w, root) => sh(w, root, ['remote', 'set-url', 'origin', 'https://github.com/example/demo.git']);
const pr = (number, title, head, body) => ({ number, title, headRefName: head, ...(body === undefined ? {} : { body }), createdAt: new Date(NOW).toISOString(), url: `https://example.invalid/pull/${number}` });

function ccopen(w, cwd, args = [], envExtra = {}) {
  const r = spawnSync('node', [SCRIPT, ...args], { cwd, env: { ...w.env, ...envExtra }, encoding: 'utf8' });
  return { code: r.status, out: r.stdout, err: r.stderr };
}
function json(w, cwd, args = [], envExtra = {}) {
  const r = ccopen(w, cwd, ['--json', ...args], envExtra);
  assert.ok(r.out, `no output: ${r.err}`);
  const j = JSON.parse(r.out);
  j.code = r.code;
  j.by = Object.fromEntries(j.reads.map((x) => [x.id, x]));
  return j;
}

// --- surface -------------------------------------------------------------

test('help fits a screen, names every flag and points at the man page', () => {
  const w = world();
  const r = ccopen(w, w.base, ['-h']);
  assert.equal(r.code, 0);
  assert.ok(r.out.split('\n').length <= 32, 'a screen');
  for (const f of ['--root', '--json', '--no-fetch', '-h, --help', 'man ccopen']) assert.ok(r.out.includes(f), f);
  assert.match(r.out, /never a\s+hook/);
});

test('usage errors exit 2: unknown flag, a flag with no value, a root that is not a directory', () => {
  const w = world();
  assert.equal(ccopen(w, w.base, ['--nope']).code, 2);
  assert.match(ccopen(w, w.base, ['--root']).err, /--root needs a value/);
  assert.equal(ccopen(w, w.base, ['--root', path.join(w.base, 'absent')]).code, 2);
  assert.equal(co.parseArgs(['--no-fetch', '--json']).noFetch, true);
});

test('the field set is the same on every run, in the fixed order, zeros printed', () => {
  const w = world();
  const root = repo(w);
  const j = json(w, root, ['--no-fetch']);
  assert.deepEqual(j.reads.map((x) => x.id), READ_IDS);
  for (const x of j.reads) {
    assert.deepEqual(Object.keys(x).sort(), ['advice', 'data', 'flag', 'id', 'items', 'label', 'status', 'summary']);
  }
  assert.equal(j.by.sync.data.dirty, 0);
  assert.equal(j.by.live.data.sessions, 0);
  assert.equal(j.by.interrupted.data.stashes, 0);
  assert.equal(j.by.handups.status, 'na');
  assert.deepEqual(Object.keys(j.verdict).sort(), ['look', 'recover', 'status', 'text']);
  assert.match(ccopen(w, root, ['--no-fetch']).out, /Interrupted predecessor +claims n\/a \(no board\) · 0 worktrees left · 0 branches left · 0 stash entries/);
});

test('it is read-only: nothing in the repo changes, no lock is taken, and --no-fetch moves no ref', () => {
  const w = world();
  const root = repo(w);
  write(root, 'dirty.txt', 'x\n');
  const snap = () => [sh(w, root, ['status', '--porcelain']), sh(w, root, ['for-each-ref']), sh(w, root, ['stash', 'list']), fs.existsSync(path.join(root, '.git', 'index.lock'))].join('|');
  const before = snap();
  pushElsewhere(w, root);
  const staleRefs = snap();
  ccopen(w, root, ['--no-fetch']);
  assert.equal(snap(), staleRefs, 'no ref moved under --no-fetch');
  assert.equal(staleRefs, before);
  ccopen(w, root, []);
  assert.notEqual(sh(w, root, ['rev-parse', 'origin/main']), sh(w, root, ['rev-parse', 'main']), 'the fetch (and only the fetch) moved origin/main');
  assert.equal(sh(w, root, ['status', '--porcelain']), '?? dirty.txt', 'the working tree is untouched by the fetch');
});

// --- read 1: kind of session ---------------------------------------------

test('kind: atelier itself is recognised, with its queue file', () => {
  const w = world();
  const root = repo(w);
  asAtelier(w, root);
  withBoard(w, root, { '010-item.md': '- [ ] an item\n' });
  const j = json(w, root, ['--no-fetch']);
  assert.equal(j.by.kind.status, 'pass');
  assert.equal(j.by.kind.data.kind, 'atelier');
  assert.match(j.by.kind.summary, /^atelier itself .* queue docs\/ROADMAP\.md/);
  assert.equal(j.by.pin.status, 'na');
});

test('kind: a child names its pin; a floor stamp with no pin says so', () => {
  const w = world();
  const root = repo(w);
  asChild(w, root, 'abc1234def');
  let j = json(w, root, ['--no-fetch']);
  assert.equal(j.by.kind.data.kind, 'child');
  assert.equal(j.by.kind.data.pin, 'abc1234');
  assert.match(j.by.kind.summary, /child of atelier — pinned atelier@abc1234 · no queue file/);
  write(root, 'CLAUDE.md', '# c\n\n<!-- stamp:begin source=docs/method/PROPAGATION.md region=floor -->\nx\n<!-- stamp:end -->\n');
  commit(w, root, 'stamp only');
  j = json(w, root, ['--no-fetch']);
  assert.equal(j.by.kind.data.kind, 'child');
  assert.match(j.by.kind.summary, /floor stamped, no pin named/);
});

test('kind: a repo without doctrine is a look-first that names its queue file, or says none', () => {
  const w = world();
  const root = repo(w);
  let j = json(w, root, ['--no-fetch']);
  assert.equal(j.by.kind.status, 'warn');
  assert.equal(j.by.kind.data.kind, 'no-doctrine');
  assert.equal(j.by.kind.data.queue, null);
  assert.match(j.by.kind.summary, /no CLAUDE\.md; .*minimum viable version.*queue = none found/);
  assert.match(j.verdict.text, /^⚠️ look first: no doctrine here/);
  write(root, 'CLAUDE.md', '# plain repo, no floor\n');
  write(root, 'ROADMAP.md', '- [ ] a thing\n');
  commit(w, root, 'roadmap');
  j = json(w, root, ['--no-fetch']);
  assert.equal(j.by.kind.data.queue, 'ROADMAP.md');
  assert.match(j.by.kind.summary, /CLAUDE\.md carries no atelier pin or floor block; .*queue = ROADMAP\.md/);
});

test('kind: not a repo is not applicable throughout (the machine load apart), and ready (there is nothing to read)', () => {
  const w = world();
  const plain = path.join(w.base, 'plain');
  fs.mkdirSync(plain);
  const j = json(w, plain);
  assert.equal(j.repo.isGit, false);
  // The machine's load needs no repo, so that read still runs.
  assert.ok(j.reads.every((x) => (x.id === 'load' ? x.status === 'pass' : x.status === 'na')), j.reads.map((x) => x.status).join());
  assert.equal(j.verdict.status, 'ready');
  assert.equal(j.code, 0);
  assert.equal(j.fetch.state, 'none');
  assert.match(ccopen(w, plain).out, /➖ Kind of session +not a git repository/);
});

// --- read 2: sync --------------------------------------------------------

test('sync: a clean tree level with the remote passes, and says it fetched', () => {
  const w = world();
  const root = repo(w);
  const j = json(w, root);
  assert.equal(j.by.sync.status, 'pass', j.by.sync.summary);
  assert.equal(j.fetch.state, 'fetched');
  assert.match(j.by.sync.summary, /tree clean · 0 ahead, 0 behind origin\/main \(fetched\)/);
  assert.match(ccopen(w, root).out, /Fetch +git fetch origin: done \(the one write ccopen makes\)/);
});

test('sync: a dirty tree lists its files and says someone else may be editing: take a worktree, never autostash', () => {
  const w = world();
  const root = repo(w);
  write(root, 'README.md', 'changed\n');
  write(root, 'new.txt', 'n\n');
  const j = json(w, root, ['--no-fetch']);
  assert.equal(j.by.sync.status, 'warn');
  assert.equal(j.by.sync.data.dirty, 2);
  assert.deepEqual(j.by.sync.items.sort(), ['?? new.txt', 'M README.md']);
  assert.match(j.by.sync.advice.join(' '), /someone else may be editing: take a worktree, never autostash/);
  assert.match(j.verdict.text, /dirty tree \(2 changed\)/);
  assert.equal(j.code, 0);
});

test('sync: behind and clean warns with the pull command; --no-fetch does not see it and says so', () => {
  const w = world();
  const root = repo(w);
  pushElsewhere(w, root);
  let j = json(w, root, ['--no-fetch']);
  assert.equal(j.by.sync.data.behind, 0);
  assert.match(j.by.sync.summary, /not fetched \(--no-fetch\): as of the last fetch/);
  j = json(w, root);
  assert.equal(j.by.sync.status, 'warn');
  assert.equal(j.by.sync.data.behind, 1);
  assert.deepEqual(j.by.sync.advice, ['behind origin/main by 1: git pull --rebase']);
  assert.match(j.verdict.text, /behind origin\/main by 1/);
});

test('sync: behind AND dirty is not told to pull', () => {
  const w = world();
  const root = repo(w);
  pushElsewhere(w, root);
  write(root, 'README.md', 'mine\n');
  const j = json(w, root);
  assert.match(j.by.sync.advice.join(' '), /pull only on a clean tree/);
  assert.doesNotMatch(j.by.sync.advice.join(' '), /git pull --rebase$/);
});

test('sync: unpushed commits, a diverged branch and a detached HEAD each warn in words', () => {
  const w = world();
  const root = repo(w);
  write(root, 'a.txt', 'a\n');
  commit(w, root, 'local only');
  let j = json(w, root, ['--no-fetch']);
  assert.match(j.verdict.text, /1 unpushed commit on origin\/main/);
  pushElsewhere(w, root);
  j = json(w, root);
  assert.match(j.by.sync.advice.join(' '), /diverged: 1 ahead, 1 behind origin\/main/);
  sh(w, root, ['checkout', '-q', '--detach']);
  j = json(w, root, ['--no-fetch']);
  assert.match(j.verdict.text, /detached HEAD/);
});

test('sync: a failed fetch warns and says the counts are as of the last fetch', () => {
  const w = world();
  const root = repo(w);
  sh(w, root, ['remote', 'set-url', 'origin', path.join(w.base, 'gone.git')]);
  const j = json(w, root);
  assert.equal(j.fetch.state, 'failed');
  assert.equal(j.by.sync.status, 'warn');
  assert.match(j.by.sync.summary, /fetch failed .* as of the last fetch/);
  assert.match(j.verdict.text, /fetch failed/);
});

test('sync: a repo with no remote is a clean pass that says ahead/behind does not apply', () => {
  const w = world();
  const root = path.join(w.base, 'solo');
  fs.mkdirSync(root);
  sh(w, root, ['init', '-q', '-b', 'main']);
  write(root, 'a.txt', 'a\n');
  commit(w, root, 'init');
  const j = json(w, root);
  assert.equal(j.fetch.state, 'none');
  assert.equal(j.by.sync.status, 'pass');
  assert.match(j.by.sync.summary, /no remote, so ahead\/behind does not apply/);
});

// --- read 3: live work ---------------------------------------------------

test('live: another session working in the repo is a look-first, listed with its title', () => {
  const w = world();
  const root = repo(w);
  transcript(w, OTHER, root);
  const j = json(w, root, ['--no-fetch']);
  assert.equal(j.by.live.status, 'warn');
  assert.equal(j.by.live.data.sessions, 1);
  assert.equal(j.by.live.data.sessionList[0].session, OTHER.slice(0, 8));
  assert.match(j.by.live.items[0], /^session bbbb2222 · written .* ago · .* · Some other work/);
  assert.match(j.by.live.advice.join(' '), /take a worktree, skip any item with a live claim/);
  assert.match(j.verdict.text, /other live work in this repo/);
});

test('live: the calling session is left out, a quiet transcript and one in another repo do not count', () => {
  const w = world();
  const root = repo(w);
  const elsewhere = repo(w, 'sibling');
  transcript(w, SELF, root);
  transcript(w, OTHER, root, 3 * 60 * MIN);
  transcript(w, DEAD, elsewhere);
  let j = json(w, root, ['--no-fetch'], { CLAUDE_CODE_SESSION_ID: SELF });
  assert.equal(j.by.live.status, 'pass', j.by.live.summary);
  assert.equal(j.by.live.data.sessions, 0);
  assert.equal(j.session.excludedFromLiveWork, true);
  // Not told who it is, it cannot leave itself out, and says so.
  j = json(w, root, ['--no-fetch']);
  assert.equal(j.by.live.data.sessions, 1);
  assert.match(ccopen(w, root, ['--no-fetch']).out, /Session +unknown \(\$CLAUDE_CODE_SESSION_ID is not set\)/);
});

// A registry record for `session` (Claude Code's own list of running sessions).
// The pid is this test process's own, which is alive and began before NOW. Never
// the real registry: the fixture HOME holds it.
function register(w, session, cwd, extra = {}) {
  const dir = path.join(w.home, '.claude', 'sessions');
  fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(path.join(dir, `${session.slice(0, 8)}.json`),
    JSON.stringify({ pid: process.pid, sessionId: session, cwd, startedAt: NOW, status: 'idle', updatedAt: NOW - 90 * MIN, name: 'quiet-one', ...extra }));
}

test('live (490/080): a registered session waiting on its person is seen though its transcript is old, and the caller is not', () => {
  const w = world();
  const root = repo(w);
  transcript(w, OTHER, root, 3 * 60 * MIN);
  register(w, OTHER, root);
  register(w, SELF, root);
  transcript(w, SELF, root, 3 * 60 * MIN);
  const j = json(w, root, ['--no-fetch'], { CLAUDE_CODE_SESSION_ID: SELF });
  assert.equal(j.by.live.status, 'warn');
  assert.equal(j.by.live.data.sessions, 1, 'the other one only: the caller is never another');
  assert.equal(j.by.live.data.sessionList[0].session, OTHER.slice(0, 8));
  assert.equal(j.by.live.data.sessionList[0].quiet, true);
  assert.match(j.by.live.items[0], /^session bbbb2222 · quiet \d+[hm] \(idle\), process alive · /);
  assert.match(j.by.live.summary, /1 other live session \(1 quiet, registered\)/);
  assert.match(j.by.live.summary, /registry read: 2 sessions with a live process on this machine/);
  // The same machine without the registry: file times alone say nobody is here, and the line says why that may be wrong.
  fs.rmSync(path.join(w.home, '.claude', 'sessions'), { recursive: true });
  const bare = json(w, root, ['--no-fetch'], { CLAUDE_CODE_SESSION_ID: SELF });
  assert.equal(bare.by.live.data.sessions, 0);
  assert.match(bare.by.live.summary, /session registry not used \(no registry folder\), so a session waiting on its person may be missing/);
});

test('live: a claim naming a live session is live (and not residue); no board means claims are unknown, not zero', () => {
  const w = world();
  const root = repo(w);
  let j = json(w, root, ['--no-fetch']);
  assert.match(j.by.live.summary, /claims \? \(no board\)/);
  assert.equal(j.by.live.data.liveClaims, null);
  withBoard(w, root, { '010-item.md': `- [~] **an item** (claimed 2026-11-22 10:00 UTC, session ${OTHER.slice(0, 8)}, wt: wt-x)\n` });
  transcript(w, OTHER, path.join(w.base, 'somewhere-else'));
  j = json(w, root, ['--no-fetch']);
  assert.equal(j.by.live.status, 'warn');
  assert.equal(j.by.live.data.liveClaims, 1);
  assert.match(j.by.live.items.join('\n'), /claim 010\/010 · .* · live · session bbbb2222/);
  assert.equal(j.by.interrupted.data.quietClaims, 0, 'a live claim is not residue');
  assert.equal(j.by.interrupted.status, 'pass');
});

// --- read 4: interrupted predecessor -------------------------------------

test('interrupted: a clean repo passes with every count at zero, and shows the commits-after-session-file context', () => {
  const w = world();
  const root = repo(w);
  write(root, 'docs/sessions/2026-11-01-0100-first.md', 'x\n');
  commit(w, root, 'session file');
  write(root, 'a.txt', 'a\n');
  commit(w, root, 'work after the session file');
  sh(w, root, ['push', '-q', 'origin', 'main']);
  const j = json(w, root, ['--no-fetch']);
  assert.equal(j.by.interrupted.status, 'pass', j.by.interrupted.summary);
  assert.equal(j.by.interrupted.data.commitsAfterSessionFile, 1);
  assert.match(j.by.interrupted.items.join('\n'), /context: 1 commit on origin\/main after the newest commit touching docs\/sessions\/ \(context only/);
});

test('interrupted: a dated claim no live session holds is residue: recover first, exit 1', () => {
  const w = world();
  const root = repo(w);
  withBoard(w, root, {
    '010-dead.md': '- [~] **dead work** (claimed 2026-11-01 10:00 UTC, session dead0001, wt: gone)\n',
    '020-undated.md': '- [~] **old progress mark** with no stamp\n',
  });
  const j = json(w, root, ['--no-fetch']);
  assert.equal(j.by.interrupted.status, 'fail');
  assert.equal(j.by.interrupted.data.quietClaims, 1);
  assert.equal(j.by.interrupted.data.undatedClaims, 1);
  assert.match(j.by.interrupted.summary, /1 quiet claim \(\+1 undated, not judged\) · 0 worktrees left/);
  assert.match(j.by.interrupted.items[0], /^claim 010\/010 · .* ago · no live session \(names dead0001\) · wt gone/);
  assert.match(j.verdict.text, /^❌ recover first: residue no live session explains \(1 quiet claim\)/);
  assert.equal(j.verdict.status, 'recover');
  assert.equal(j.code, 1);
  assert.equal(ccopen(w, root, ['--no-fetch']).code, 1);
  assert.match(j.by.interrupted.advice.join(' '), /never on a timer/);
});

test('interrupted: this session\'s own claim is not residue', () => {
  const w = world();
  const root = repo(w);
  withBoard(w, root, { '010-mine.md': `- [~] **mine** (claimed 2026-11-01 10:00 UTC, session ${SELF.slice(0, 8)})\n` });
  const j = json(w, root, ['--no-fetch'], { CLAUDE_CODE_SESSION_ID: SELF });
  assert.equal(j.by.interrupted.data.quietClaims, 0);
  assert.equal(j.by.interrupted.status, 'pass');
});

test('interrupted: a linked worktree no live session is in is left, with its changed files; a live one is not', () => {
  const w = world();
  const root = repo(w);
  const wt = path.join(w.base, 'wt-left');
  sh(w, root, ['worktree', 'add', '-q', '-b', 'feature-left', wt]);
  write(wt, 'wip.txt', 'half done\n');
  let j = json(w, root, ['--no-fetch']);
  assert.equal(j.by.interrupted.status, 'fail');
  assert.equal(j.by.interrupted.data.worktrees, 1);
  assert.equal(j.by.interrupted.data.branches, 0, 'a branch a worktree holds is counted once, as the worktree');
  assert.match(j.by.interrupted.items[0], /^worktree wt-left · feature-left · last commit .* · 1 changed · no live session/);
  transcript(w, OTHER, wt);
  j = json(w, root, ['--no-fetch']);
  assert.equal(j.by.interrupted.status, 'pass');
  assert.equal(j.by.live.status, 'warn');
  assert.equal(j.by.live.data.liveWorktrees, 1);
});

test('interrupted: a session opened inside a linked worktree does not count that worktree as left', () => {
  const w = world();
  const root = repo(w);
  const mine = path.join(w.base, 'wt-mine');
  sh(w, root, ['worktree', 'add', '-q', '-b', 'mine', mine]);
  const j = json(w, mine, ['--no-fetch']);
  assert.equal(j.by.interrupted.data.worktrees, 0);
  assert.equal(j.by.interrupted.data.branches, 0, 'neither is the branch it is on');
  assert.equal(j.by.interrupted.status, 'pass', j.by.interrupted.summary);
});

test('interrupted: branches left are listed merged or not merged; the default, the current and an open PR head are not', () => {
  const w = world();
  const root = repo(w);
  githubRemote(w, root);
  sh(w, root, ['branch', 'merged-stray']);
  sh(w, root, ['checkout', '-q', '-b', 'unmerged-stray']);
  write(root, 'u.txt', 'u\n');
  commit(w, root, 'unmerged work');
  sh(w, root, ['checkout', '-q', '-b', 'in-flight']);
  write(root, 'f.txt', 'f\n');
  commit(w, root, 'in flight');
  sh(w, root, ['checkout', '-q', 'main']);
  sh(w, root, ['checkout', '-q', '-b', 'current-one']);
  const gh = ghStub(w, { prs: [pr(7, 'A normal change', 'in-flight')] });
  const j = json(w, root, ['--no-fetch'], { CCCLOSE_GH: gh });
  const names = j.by.interrupted.data.branchList.map((b) => `${b.name}:${b.merged}`).sort();
  assert.deepEqual(names, ['merged-stray:true', 'unmerged-stray:false']);
  assert.equal(j.by.interrupted.status, 'fail');
  assert.match(j.by.interrupted.items.join('\n'), /branch merged-stray · merged, not deleted/);
  assert.match(j.by.interrupted.items.join('\n'), /branch unmerged-stray · not merged/);
  // Without gh the heads of open PRs are unknown: the in-flight branch shows, and the read says why it might.
  const j2 = json(w, root, ['--no-fetch']);
  assert.ok(j2.by.interrupted.data.branchList.some((b) => b.name === 'in-flight'));
  assert.match(j2.by.interrupted.advice.join(' '), /Open-PR heads could not be read/);
});

test('interrupted: a stash entry is residue, and the cap counts what it hides', () => {
  const w = world();
  const root = repo(w);
  for (let i = 0; i < 7; i++) {
    write(root, 'README.md', `edit ${i}\n`);
    sh(w, root, ['stash', 'push', '-q', '-m', `parked ${i}`]);
  }
  const j = json(w, root, ['--no-fetch']);
  assert.equal(j.by.interrupted.status, 'fail');
  assert.equal(j.by.interrupted.data.stashes, 7);
  assert.match(j.by.interrupted.summary, /7 stash entries/);
  assert.equal(j.by.interrupted.items.filter((s) => /^stash@/.test(s)).length, 5);
  assert.ok(j.by.interrupted.items.includes('… and 2 more stash entries'));
  assert.match(j.verdict.text, /7 stash entries/);
});

// --- read 5: hand-up PRs -------------------------------------------------

test('handups: in atelier itself a hand-up PR (head ref or title) is recover-first; other PRs are only counted', () => {
  const w = world();
  const root = repo(w);
  asAtelier(w, root);
  githubRemote(w, root);
  const gh = ghStub(w, { prs: [pr(1, 'A feature', 'feat-x'), pr(2, 'Finding from a child', 'report-abc'), pr(3, 'Another', 'handup/y'), pr(4, 'Hand-up: a thing', 'misc')] });
  const j = json(w, root, ['--no-fetch'], { CCCLOSE_GH: gh });
  assert.equal(j.by.handups.status, 'fail');
  assert.equal(j.by.handups.data.handups, 3);
  assert.equal(j.by.handups.data.otherOpen, 1);
  assert.match(j.by.handups.summary, /3 hand-up PRs open · 1 other open/);
  assert.deepEqual(j.by.handups.data.list.map((p) => p.number), [2, 3, 4]);
  assert.match(j.by.handups.items[0], /^#2 Finding from a child \(report-abc\)/);
  assert.match(j.verdict.text, /^❌ recover first: .*3 hand-up PRs to land/);
  assert.equal(j.code, 1);
});

test('handups: a filing on a hyphen `handup-` head, or an ordinary title with the hand-up said in the body, is read as one (210/680)', () => {
  const w = world();
  const root = repo(w);
  asAtelier(w, root);
  githubRemote(w, root);
  const gh = ghStub(w, { prs: [
    pr(1, 'board 210/670: a watch instrument', 'handup-limit-watch-instrument'),
    pr(2, 'board 320/900: a rule is ambiguous', 'misc-branch', 'This is a filed finding from a private child, not parent work.\n\nMore text.'),
    pr(3, 'A feature', 'feat-x', 'Lands the hand-up PRs the last session left.'),
    pr(4, 'Another feature', 'feat-y'),
  ] });
  const j = json(w, root, ['--no-fetch'], { CCCLOSE_GH: gh });
  assert.equal(j.by.handups.status, 'fail');
  assert.equal(j.by.handups.data.handups, 2);
  assert.equal(j.by.handups.data.otherOpen, 2);
  assert.deepEqual(j.by.handups.data.list.map((p) => [p.number, p.by]), [[1, 'head'], [2, 'body']]);
  assert.match(j.by.handups.items.join('\n'), /#2 board 320\/900.*read as a hand-up by its body/);
  // a body that only mentions a hand-up past its first line, or in passing, is not one
  assert.deepEqual(j.by.handups.data.other.map((p) => p.number), [3, 4]);
});

test('handups: every other open PR is listed by number and title, and the list is there when none is a hand-up', () => {
  const w = world();
  const root = repo(w);
  githubRemote(w, root);
  const prs = [];
  for (let i = 1; i <= 7; i++) prs.push(pr(i, `Plain change ${i}`, `feat-${i}`));
  let j = json(w, root, ['--no-fetch'], { CCCLOSE_GH: ghStub(w, { prs }) });
  assert.equal(j.by.handups.status, 'pass');
  assert.match(j.by.handups.summary, /^0 hand-up PRs open · 7 other open/);
  assert.equal(j.by.handups.data.other.length, 7);
  assert.deepEqual(j.by.handups.data.list, []);
  assert.match(j.by.handups.items[0], /^other open: #1 Plain change 1 \(feat-1\)/);
  assert.equal(j.by.handups.items.filter((s) => /^other open: #/.test(s)).length, 5);
  assert.ok(j.by.handups.items.includes('… and 2 more other open PR(s)'));
  // the field set is stable: the zero case carries the same keys as the hit case
  j = json(w, root, ['--no-fetch'], { CCCLOSE_GH: ghStub(w, { prs: [] }) });
  assert.deepEqual(Object.keys(j.by.handups.data).sort(), ['handups', 'list', 'listCut', 'listed', 'other', 'otherOpen']);
  assert.equal(j.by.handups.data.otherOpen, 0);
  assert.deepEqual(j.by.handups.data.other, []);
  assert.deepEqual(j.by.handups.items, []);
});

test('handups: elsewhere a hand-up-shaped PR only warns; none is a pass with the zero printed', () => {
  const w = world();
  const root = repo(w);
  githubRemote(w, root);
  let j = json(w, root, ['--no-fetch'], { CCCLOSE_GH: ghStub(w, { prs: [pr(2, 'x', 'report-1')] }) });
  assert.equal(j.by.handups.status, 'warn');
  assert.match(j.by.handups.advice.join(' '), /landing a hand-up is atelier's job/);
  j = json(w, root, ['--no-fetch'], { CCCLOSE_GH: ghStub(w, { prs: [pr(5, 'Plain', 'plain')] }) });
  assert.equal(j.by.handups.status, 'pass');
  assert.match(j.by.handups.summary, /^0 hand-up PRs open · 1 other open/);
});

test('handups: open PRs are read past 100, and a list cut at the bound is said and is never a pass (350/020)', () => {
  const w = world();
  const root = repo(w);
  asAtelier(w, root);
  githubRemote(w, root);
  const max = require('./ccclose').PR_LIST_MAX;
  const list = (n) => Array.from({ length: n }, (_, i) => pr(i + 1, `Plain ${i + 1}`, `feat-${i + 1}`));
  const run = (prs) => json(w, root, ['--no-fetch'], { CCCLOSE_GH: ghStub(w, { prs }) });
  // The hand-up past the old 100 is found, and the whole list is counted.
  let h = run([...list(150), pr(900, 'Finding', 'report-z')]).by.handups;
  assert.equal(h.status, 'fail');
  assert.deepEqual([h.data.handups, h.data.listed, h.data.listCut], [1, 151, false]);
  h = run(list(max)).by.handups;
  assert.equal(h.status, 'pass');
  assert.doesNotMatch(h.summary, /cut/);
  const j = run(list(max + 1));
  h = j.by.handups;
  assert.equal(h.status, 'warn');
  assert.deepEqual([h.data.listed, h.data.listCut], [max, true]);
  assert.match(h.summary, /^0 hand-up PRs open · 1000 other open · the list of open PRs was cut at 1000: there are more, and they were not read$/);
  assert.match(j.verdict.text, /hand-up PRs unknown \(list cut at 1000\)/);
  assert.equal(run([pr(901, 'Finding', 'report-z'), ...list(max)]).by.handups.status, 'fail');
});

test('handups: gh missing, unauthenticated or failing is unknown (a warn), never a pass; no GitHub remote is not applicable', () => {
  const w = world();
  const root = repo(w);
  assert.equal(json(w, root, ['--no-fetch']).by.handups.status, 'na');
  githubRemote(w, root);
  let j = json(w, root, ['--no-fetch']);
  assert.equal(j.by.handups.status, 'warn');
  assert.match(j.by.handups.summary, /unknown — gh is not installed/);
  j = json(w, root, ['--no-fetch'], { CCCLOSE_GH: ghStub(w, { authOk: false }) });
  assert.match(j.by.handups.summary, /unknown — gh is not authenticated/);
  j = json(w, root, ['--no-fetch'], { CCCLOSE_GH: ghStub(w, { listOk: false }) });
  assert.match(j.by.handups.summary, /unknown — gh pr list failed/);
  assert.equal(j.by.handups.data.handups, null);
  assert.match(j.verdict.text, /hand-up PRs unknown \(gh\)/);
});

// --- read 6: published CI (320/520) ---------------------------------------

// A repo with a workflow, a GitHub remote and the gh stub. `runs` are newest
// first as gh lists them; ids fall as the list goes down.
function ciRepo(w, { workflows = true, name = 'repo' } = {}) {
  const root = repo(w, name);
  if (workflows) {
    write(root, '.github/workflows/floor.yml', 'name: floor\n');
    commit(w, root, 'a workflow');
    sh(w, root, ['push', '-q', 'origin', 'main']);
  }
  githubRemote(w, root);
  return root;
}
let runId = 1000;
const run = (workflowName, sha, conclusion, createdAt, extra = {}) => ({
  databaseId: extra.id || runId--, workflowName, event: 'push', headBranch: 'main', headSha: sha.repeat(40).slice(0, 40),
  createdAt, status: conclusion === null ? 'in_progress' : 'completed', conclusion: conclusion === null ? '' : conclusion,
  url: `https://github.invalid/example/demo/actions/runs/${sha}`, ...extra,
});
const ci = (j) => j.by.ci;
const ciJson = (w, root, runs, env = {}) => json(w, root, ['--no-fetch'], { CCCLOSE_GH: ghStub(w, { runs }), ...env });

test('ci: every workflow green at its last finished run passes, from one gh call with a limit, the default branch and the push event', () => {
  const w = world();
  const root = ciRepo(w);
  const j = ciJson(w, root, [run('floor', 'a', 'success', '2026-12-10T01:00:00Z'), run('lint', 'a', 'success', '2026-12-10T01:00:00Z'), run('floor', 'b', 'success', '2026-12-09T01:00:00Z')]);
  assert.equal(ci(j).status, 'pass');
  assert.match(ci(j).summary, /^2 workflows green on main: the last finished run of each is at the head$/);
  assert.equal(ci(j).data.workflows.length, 2);
  assert.deepEqual(ci(j).data.red, []);
  assert.ok(!/CI/.test(j.verdict.text), j.verdict.text);
  const calls = fs.readFileSync(path.join(w.base, 'gh', 'run-list.args'), 'utf8').trim().split('\n');
  assert.equal(calls.length, 1, 'one gh run list call');
  assert.match(calls[0], /^run list --branch main --event push --limit 100 --json databaseId,workflowName,event,headBranch,headSha,createdAt,status,conclusion,url$/);
});

test('ci: red at the head names the workflow, commit, run URL and the date of the first red after the last green; the verdict is recover-first', () => {
  const w = world();
  const root = ciRepo(w);
  const j = ciJson(w, root, [
    run('floor', 'c', 'failure', '2026-12-11T01:00:00Z'),
    run('floor', 'b', 'timed_out', '2026-12-10T01:00:00Z'),
    run('floor', 'a', 'success', '2026-12-09T01:00:00Z'),
  ]);
  const x = ci(j);
  assert.equal(x.status, 'fail');
  assert.match(x.summary, /^floor red on main since 2026-12-10/);
  assert.ok(x.items[0].includes('floor RED at cccccccc https://github.invalid/example/demo/actions/runs/c'), x.items[0]);
  assert.match(x.items[0], /red since 2026-12-10 \(2 finished red runs\)$/);
  assert.equal(x.data.workflows[0].redRuns, 2);
  assert.equal(x.data.workflows[0].atLeast, false);
  assert.equal(j.verdict.status, 'recover');
  assert.equal(j.verdict.text, '❌ recover first: CI red since 2026-12-10: fix it, or say who holds it, before calling anything verified');
  assert.equal(j.code, 1);
});

test('ci: a red for several commits with no green in the list says "at least"', () => {
  const w = world();
  const root = ciRepo(w);
  const j = ciJson(w, root, [run('floor', 'c', 'failure', '2026-12-11T01:00:00Z'), run('floor', 'b', 'failure', '2026-12-10T01:00:00Z'), run('floor', 'a', 'failure', '2026-12-08T01:00:00Z')]);
  assert.equal(ci(j).status, 'fail');
  assert.equal(ci(j).data.workflows[0].atLeast, true);
  assert.match(ci(j).flag, /^CI red since at least 2026-12-08: fix it, or say who holds it, before calling anything verified$/);
  assert.match(ci(j).items[0], /red since at least 2026-12-08 \(3 finished red runs, no green in the list\)/);
});

test('ci: a cancelled head is looked past to the newest finished run, which is green, and the distance is said', () => {
  const w = world();
  const root = ciRepo(w);
  const j = ciJson(w, root, [run('floor', 'd', 'cancelled', '2026-12-12T01:00:00Z'), run('floor', 'c', 'cancelled', '2026-12-11T01:00:00Z'), run('floor', 'b', 'success', '2026-12-10T01:00:00Z'), run('floor', 'a', 'failure', '2026-12-09T01:00:00Z')]);
  const x = ci(j);
  assert.equal(x.status, 'pass');
  assert.equal(x.data.workflows[0].commitsBack, 2);
  assert.equal(x.data.workflows[0].cancelledNewer, 2);
  assert.equal(x.items[0], 'floor: green at bbbbbbbb, 2 commits back · 2 newer cancelled, looked past');
  assert.match(x.summary, /up to 2 commits back/);
});

test('ci: a cancelled head over a red is still red: a cancelled run is not a pass', () => {
  const w = world();
  const root = ciRepo(w);
  const j = ciJson(w, root, [run('floor', 'c', 'cancelled', '2026-12-12T01:00:00Z'), run('floor', 'b', 'failure', '2026-12-11T01:00:00Z'), run('floor', 'a', 'success', '2026-12-10T01:00:00Z')]);
  assert.equal(ci(j).status, 'fail');
  assert.match(ci(j).items[0], /^floor RED at bbbbbbbb .* red since 2026-12-11 \(1 finished red run\)$/);
});

test('ci: every listed run cancelled is unknown, never a pass', () => {
  const w = world();
  const root = ciRepo(w);
  const j = ciJson(w, root, [run('floor', 'b', 'cancelled', '2026-12-12T01:00:00Z'), run('floor', 'a', 'cancelled', '2026-12-11T01:00:00Z')]);
  assert.equal(ci(j).status, 'warn');
  assert.match(ci(j).summary, /^unknown — floor has no finished, non-cancelled run to judge on main/);
  assert.match(ci(j).items[0], /floor: no finished run to judge \(every listed run cancelled \(2\)\)/);
  assert.equal(j.verdict.status, 'look');
  assert.match(j.verdict.text, /published CI not judged/);
});

test('ci: a run still going at the head is named, not waited for, and the last finished run is judged', () => {
  const w = world();
  const root = ciRepo(w);
  const j = ciJson(w, root, [run('floor', 'b', null, '2026-12-12T01:00:00Z'), run('floor', 'a', 'success', '2026-12-11T01:00:00Z')]);
  const x = ci(j);
  assert.equal(x.status, 'pass');
  assert.equal(x.items[0], 'floor: green at aaaaaaaa, 1 commit back · 1 newer run still going at bbbbbbbb');
  assert.equal(x.data.workflows[0].pending.length, 1);
  // Nothing finished at all is not a pass either.
  const k = ciJson(w, root, [run('floor', 'b', null, '2026-12-12T01:00:00Z')]);
  assert.equal(ci(k).status, 'warn');
  assert.match(ci(k).items[0], /1 run still going, none finished/);
});

test('ci: each workflow is judged on its own, and a red in one makes the read red while the green one is still listed', () => {
  const w = world();
  const root = ciRepo(w);
  const j = ciJson(w, root, [run('lint', 'b', 'success', '2026-12-12T01:00:00Z'), run('floor', 'a', 'failure', '2026-12-11T01:00:00Z')]);
  assert.equal(ci(j).status, 'fail');
  assert.deepEqual(ci(j).data.red, ['floor']);
  assert.ok(ci(j).items.includes('lint: green at bbbbbbbb, the head'), ci(j).items.join('|'));
});

test('ci: only push runs on the default branch count: a red scheduled or pull-request run is not read', () => {
  const w = world();
  const root = ciRepo(w);
  const j = ciJson(w, root, [
    run('floor', 'c', 'failure', '2026-12-12T01:00:00Z', { event: 'schedule' }),
    run('floor', 'b', 'failure', '2026-12-12T00:00:00Z', { event: 'pull_request', headBranch: 'feature' }),
    run('floor', 'a', 'success', '2026-12-11T01:00:00Z'),
  ]);
  assert.equal(ci(j).status, 'pass');
  assert.equal(ci(j).data.workflows[0].sha, 'a'.repeat(40));
});

test('ci: gh missing, unauthenticated or failing is unknown with its own error text; an empty list is unknown; never a pass', () => {
  const w = world();
  const root = ciRepo(w);
  let j = json(w, root, ['--no-fetch']);
  assert.equal(ci(j).status, 'warn');
  assert.match(ci(j).summary, /^unknown — gh is not installed, so whether the last finished CI was green is not known$/);
  assert.match(j.verdict.text, /published CI unknown/);
  j = json(w, root, ['--no-fetch'], { CCCLOSE_GH: ghStub(w, { authOk: false }) });
  assert.match(ci(j).summary, /unknown — gh is not authenticated/);
  j = json(w, root, ['--no-fetch'], { CCCLOSE_GH: ghStub(w, { runsErr: 'HTTP 502: Bad Gateway (https://api.github.com/x)' }) });
  assert.equal(ci(j).status, 'warn');
  assert.match(ci(j).summary, /unknown — gh run list failed \(HTTP 502: Bad Gateway/);
  j = ciJson(w, root, []);
  assert.equal(ci(j).status, 'warn');
  assert.match(ci(j).summary, /no push run is listed on main/);
});

test('ci: no GitHub remote, or no workflows, is not applicable', () => {
  const w = world();
  const plain = repo(w, 'plain');
  assert.equal(ci(json(w, plain, ['--no-fetch'])).status, 'na');
  assert.match(ci(json(w, plain, ['--no-fetch'])).summary, /no GitHub remote/);
  const bare = ciRepo(w, { workflows: false, name: 'bare' });
  const j = ciJson(w, bare, [run('floor', 'a', 'failure', '2026-12-11T01:00:00Z')]);
  assert.equal(ci(j).status, 'na');
  assert.match(ci(j).summary, /no workflows under \.github\/workflows/);
  assert.ok(!/CI/.test(j.verdict.text), j.verdict.text);
});

test('ci: it follows the hand-up read in the order and in the verdict, and shares ccclose\'s run rules', () => {
  const w = world();
  const root = repo(w);
  asAtelier(w, root);
  write(root, '.github/workflows/floor.yml', 'name: floor\n');
  commit(w, root, 'a workflow');
  sh(w, root, ['push', '-q', 'origin', 'main']);
  githubRemote(w, root);
  const j = json(w, root, ['--no-fetch'], { CCCLOSE_GH: ghStub(w, { prs: [pr(9, 'Finding', 'report-x')], runs: [run('floor', 'a', 'failure', '2026-12-11T01:00:00Z')] }) });
  assert.ok(READ_IDS.indexOf('ci') === READ_IDS.indexOf('handups') + 1);
  assert.match(j.verdict.text, /^❌ recover first: 1 hand-up PR to land; CI red since at least 2026-12-11: fix it/);
  const cc = require('./ccclose');
  const states = { success: 'green', skipped: 'green', neutral: 'green', failure: 'red', timed_out: 'red', startup_failure: 'red', action_required: 'red', cancelled: 'cancelled', stale: 'unknown', '': 'unknown' };
  for (const [c, want] of Object.entries(states)) assert.equal(cc.runState({ status: 'completed', conclusion: c }), want, c);
  assert.equal(cc.runState({ status: 'in_progress', conclusion: '' }), 'pending');
});

// --- read 7: pin currency ------------------------------------------------

const PINS_FILES = ['pins.py', 'estate.py', 'stampscan.py', 'filewalk.py', 'allowmarker.py', 'report.py'];
const FLOOR = ['## Doctrine — inherited from atelier (pinned `atelier@<SHA>`)', '', '- **Rule one:** keep the safety rule verbatim.'];
const propagation = (region) => `# PROPAGATION\n\nprose\n\n<!-- floor:begin -->\n\`\`\`markdown\n${region.join('\n')}\n\`\`\`\n<!-- floor:end -->\n\ntail\n`;
const filledFloor = (sha) => FLOOR.join('\n').replace('<SHA>', sha.slice(0, 7));
function atelierFixture(w) {
  const dir = path.join(w.base, 'atelier');
  const bare = path.join(w.base, 'atelier.git');
  fs.mkdirSync(path.join(dir, 'tools'), { recursive: true });
  for (const f of PINS_FILES) fs.copyFileSync(path.join(TOOLS, f), path.join(dir, 'tools', f));
  write(dir, 'docs/method/PROPAGATION.md', propagation(FLOOR));
  sh(w, w.base, ['init', '-q', '--bare', '-b', 'main', bare]);
  sh(w, dir, ['init', '-q', '-b', 'main']);
  sh(w, dir, ['remote', 'add', 'origin', bare]);
  commit(w, dir, 'floor v1');
  sh(w, dir, ['push', '-q', '-u', 'origin', 'main']);
  return { dir, sha: sh(w, dir, ['rev-parse', 'HEAD']) };
}
function stampedChild(w, a) {
  const root = repo(w, 'child');
  write(root, 'CLAUDE.md', `# child\n\n<!-- stamp:begin source=docs/method/PROPAGATION.md region=floor -->\n${filledFloor(a.sha)}\n<!-- stamp:end -->\n`);
  commit(w, root, 'claude');
  sh(w, root, ['push', '-q', 'origin', 'main']);
  return root;
}

test('pin: a current pin passes; a child with no atelier to measure against says no result, never current', () => {
  const w = world();
  const a = atelierFixture(w);
  const root = stampedChild(w, a);
  let j = json(w, root, ['--no-fetch'], { CCCLOSE_ATELIER: a.dir });
  assert.equal(j.by.pin.status, 'pass', j.by.pin.summary);
  assert.match(j.by.pin.summary, /is current with HEAD; floor copy identical \(offline: measured against atelier's local HEAD, --no-fetch\)/);
  j = json(w, root, [], { CCCLOSE_ATELIER: a.dir });
  assert.match(j.by.pin.summary, /current with origin\/main; floor copy identical$/);
  j = json(w, root, ['--no-fetch']);
  assert.equal(j.by.pin.status, 'warn');
  assert.match(j.by.pin.summary, /^no result — \$CCCLOSE_ATELIER .* has no tools\/pins\.py/);
  assert.doesNotMatch(j.by.pin.summary, /current/);
});

test('pin: a pin behind with the floor unchanged warns; a moved floor is recover-first, as ccclose check 14 has it', () => {
  const w = world();
  const a = atelierFixture(w);
  const root = stampedChild(w, a);
  write(a.dir, 'docs/method/other.md', 'x\n');
  commit(w, a.dir, 'unrelated change');
  sh(w, a.dir, ['push', '-q', 'origin', 'main']);
  let j = json(w, root, [], { CCCLOSE_ATELIER: a.dir });
  assert.equal(j.by.pin.status, 'warn');
  assert.match(j.by.pin.summary, /1 commit\(s\) behind origin\/main; floor unchanged since the pin/);
  assert.match(j.by.pin.advice.join(' '), /read the delta and decide deliberately/);
  assert.equal(j.code, 0);
  write(a.dir, 'docs/method/PROPAGATION.md', propagation(FLOOR.map((l) => l.replace('verbatim', 'verbatim, always'))));
  commit(w, a.dir, 'floor v2');
  sh(w, a.dir, ['push', '-q', 'origin', 'main']);
  j = json(w, root, [], { CCCLOSE_ATELIER: a.dir });
  assert.equal(j.by.pin.status, 'fail');
  assert.match(j.by.pin.summary, /safety floor has changed since the pin/);
  assert.match(j.verdict.text, /^❌ recover first: pin or floor copy not current/);
  assert.equal(j.code, 1);
});

// --- read 7: newest session files ----------------------------------------

test('files: the newest three at the integration ref, newest first, from the remote\'s copy not the working tree', () => {
  const w = world();
  const root = repo(w);
  for (const n of ['2026-11-01-0100-a', '2026-11-03-0900-c', '2026-11-02-1200-b', '2026-10-30-0800-old']) write(root, `docs/sessions/${n}.md`, 'x\n');
  write(root, 'docs/sessions/README.md', 'not a session file\n');
  commit(w, root, 'sessions');
  sh(w, root, ['push', '-q', 'origin', 'main']);
  write(root, 'docs/sessions/2026-11-09-0100-uncommitted.md', 'x\n');
  const j = json(w, root, ['--no-fetch']);
  assert.equal(j.by.files.status, 'pass');
  assert.deepEqual(j.by.files.items, [
    'docs/sessions/2026-11-03-0900-c.md', 'docs/sessions/2026-11-02-1200-b.md', 'docs/sessions/2026-11-01-0100-a.md']);
  assert.match(j.by.files.summary, /4 session files in docs\/sessions\/ at origin\/main; read the newest 3/);
});

test('files: no session log is not applicable; only the retired index is a warn that says to read it by hand', () => {
  const w = world();
  const root = repo(w);
  let j = json(w, root, ['--no-fetch']);
  assert.equal(j.by.files.status, 'na');
  write(root, 'docs/SESSIONS.md', '# index\n');
  commit(w, root, 'retired index');
  sh(w, root, ['push', '-q', 'origin', 'main']);
  j = json(w, root, ['--no-fetch']);
  assert.equal(j.by.files.status, 'warn');
  assert.equal(j.by.files.data.retiredIndex, 'docs/SESSIONS.md');
  assert.match(j.by.files.summary, /the retired one-file index docs\/SESSIONS\.md .* by hand/);
});

// --- the verdict ---------------------------------------------------------

test('verdict: ready, look first or recover first; recover wins, and each phrase names its read', () => {
  const r = (status, flag) => ({ status, flag, label: 'L' });
  assert.deepEqual(co.verdictOf([r('pass', null), r('na', null)]), { status: 'ready', text: '✅ ready to start', recover: [], look: [] });
  const look = co.verdictOf([r('warn', 'dirty tree'), r('warn', 'behind')]);
  assert.equal(look.text, '⚠️ look first: dirty tree; behind');
  const both = co.verdictOf([r('warn', 'dirty tree'), r('fail', 'stash')]);
  assert.equal(both.status, 'recover');
  assert.equal(both.text, '❌ recover first: stash');
  assert.deepEqual(both.look, ['dirty tree']);
});

test('a ready repo prints the whole screen: header, eleven reads, one verdict line, exit 0', () => {
  const w = world();
  const root = repo(w);
  asAtelier(w, root);
  withBoard(w, root, { '010-item.md': '- [ ] an item\n' });
  write(root, 'docs/sessions/2026-11-01-0100-first.md', 'x\n');
  commit(w, root, 'session file');
  sh(w, root, ['push', '-q', 'origin', 'main']);
  const r = ccopen(w, root, [], { CLAUDE_CODE_SESSION_ID: SELF });
  assert.equal(r.code, 0, r.out);
  const out = r.out.trim().split('\n');
  assert.match(out[0], /^ccopen · session-open check · repo$/);
  assert.equal(out[out.length - 1], '✅ ready to start');
  for (const label of ['Kind of session', 'Sync', 'Live work', 'Interrupted predecessor', 'Hand-up PRs', 'Published CI', 'Pin currency', 'Newest session files', 'Machine load', 'Waiting on the principal', 'Hook scanners']) {
    assert.ok(out.some((l) => l.includes(label)), label);
  }
});

// --- read 8: machine load (180/220) ----------------------------------------

test('load: a quiet machine passes and says what it measured against and where the threshold came from', () => {
  const w = world();
  const root = repo(w);
  const j = json(w, root, ['--no-fetch'], { CCOPEN_LOADAVG: '0.50,1.00,2.00', CCOPEN_CORES: '8' });
  const x = j.by.load;
  assert.equal(x.status, 'pass');
  assert.match(x.summary, /^quiet: load 1m 0\.50 · 5m 1\.00 · 15m 2\.00 on 8 cores \(threshold 8\.00, from core count\) · memory 62% free \(holds under 25%\) · swap 0\.5 of 4 GB · CPU full speed · disk 84 GB free · read by ccfleet status$/);
  assert.deepEqual(x.data, { load1: 0.5, load5: 1, load15: 2, cores: 8, threshold: 8, threshold_source: 'core count', busy: false, recheck_min: 30, recheck_source: 'default',
    source: 'ccfleet status --machine', busy_by: [], mem_pct: 62, min_mem_pct: 25, swap_used_gb: 0.5, swap_total_gb: 4, disk_gb: 84, cpu_speed_pct: 100, fallback_why: null });
});

test('load: quiet needs BOTH the 5- and 15-minute averages under the threshold, so a dip is still busy: warn, "machine busy" in the verdict, exit 0', () => {
  const w = world();
  const root = repo(w);
  const busy = ccopen(w, root, ['--no-fetch'], { CCOPEN_LOADAVG: '20.00,12.00,13.50', CCOPEN_CORES: '12' });
  assert.equal(busy.code, 0);
  assert.match(busy.out, /⚠️ Machine load +busy: load 1m 20\.00 · 5m 12\.00 · 15m 13\.50 on 12 cores \(threshold 12\.00, from core count\) · memory 62% free .*: don't start; re-check in 30 min \(from default\)/);
  assert.match(busy.out, /⚠️ look first: .*machine busy/);
  const j = json(w, root, ['--no-fetch'], { CCOPEN_LOADAVG: '20.00,12.00,13.50', CCOPEN_CORES: '12' });
  assert.equal(j.by.load.status, 'warn');
  assert.equal(j.by.load.data.busy, true);
  assert.ok(j.verdict.look.includes('machine busy'));
  // A 1-minute burst alone is not busy; a dip (5m under, 15m still over) is
  // still busy, and so is a fresh climb (5m over, 15m not yet).
  assert.equal(json(w, root, ['--no-fetch'], { CCOPEN_LOADAVG: '40,3,3', CCOPEN_CORES: '4' }).by.load.data.busy, false);
  assert.equal(json(w, root, ['--no-fetch'], { CCOPEN_LOADAVG: '9,9,3.99', CCOPEN_CORES: '4' }).by.load.data.busy, true);
  assert.equal(json(w, root, ['--no-fetch'], { CCOPEN_LOADAVG: '1,3.99,9', CCOPEN_CORES: '4' }).by.load.data.busy, true, 'a momentary dip is still busy');
  assert.equal(json(w, root, ['--no-fetch'], { CCOPEN_LOADAVG: '1,3.99,3.99', CCOPEN_CORES: '4' }).by.load.data.busy, false, 'both under: quiet');
  assert.equal(json(w, root, ['--no-fetch'], { CCOPEN_LOADAVG: '0,4,4', CCOPEN_CORES: '4' }).by.load.data.busy, true, 'at the threshold is busy');
});

test('load: $CCOPEN_MAX_LOAD overrides the core count and the line says so; junk is ignored and said', () => {
  const w = world();
  const root = repo(w);
  const lo = json(w, root, ['--no-fetch'], { CCOPEN_LOADAVG: '3,3,3', CCOPEN_CORES: '4', CCOPEN_MAX_LOAD: '2.5' });
  assert.equal(lo.by.load.data.busy, true);
  assert.equal(lo.by.load.data.threshold, 2.5);
  assert.equal(lo.by.load.data.threshold_source, '$CCOPEN_MAX_LOAD');
  assert.match(lo.by.load.summary, /threshold 2\.50, from \$CCOPEN_MAX_LOAD/);
  const hi = json(w, root, ['--no-fetch'], { CCOPEN_LOADAVG: '6,6,6', CCOPEN_CORES: '4', CCOPEN_MAX_LOAD: '10' });
  assert.equal(hi.by.load.data.busy, false, 'over the core count but under the operator\'s threshold');
  const junk = json(w, root, ['--no-fetch'], { CCOPEN_LOADAVG: '6,6,6', CCOPEN_CORES: '4', CCOPEN_MAX_LOAD: 'lots' });
  assert.equal(junk.by.load.data.threshold, 4);
  assert.equal(junk.by.load.data.threshold_source, 'core count');
  assert.match(junk.by.load.summary, /\$CCOPEN_MAX_LOAD=lots is not a positive number: ignored/);
});

test('load: $CCOPEN_RECHECK_MIN sets the re-check interval and the line says so; junk is ignored and said', () => {
  const w = world();
  const root = repo(w);
  const set = json(w, root, ['--no-fetch'], { CCOPEN_LOADAVG: '6,6,6', CCOPEN_CORES: '4', CCOPEN_RECHECK_MIN: '20' });
  assert.equal(set.by.load.data.recheck_min, 20);
  assert.equal(set.by.load.data.recheck_source, '$CCOPEN_RECHECK_MIN');
  assert.match(set.by.load.summary, /re-check in 20 min \(from \$CCOPEN_RECHECK_MIN\)$/);
  const junk = json(w, root, ['--no-fetch'], { CCOPEN_LOADAVG: '6,6,6', CCOPEN_CORES: '4', CCOPEN_RECHECK_MIN: 'soon' });
  assert.equal(junk.by.load.data.recheck_min, 30);
  assert.match(junk.by.load.summary, /\$CCOPEN_RECHECK_MIN=soon is not a positive number: ignored/);
});

test('load: with no seam it reads the real averages and core count, every field present', () => {
  const w = world();
  const root = repo(w);
  const env = { ...w.env };
  // No seam and no stand-in: the real ccfleet reads the real machine.
  delete env.CCOPEN_LOADAVG; delete env.CCOPEN_CORES; delete env.CCOPEN_CCFLEET;
  const r = spawnSync('node', [SCRIPT, '--json', '--no-fetch'], { cwd: root, env, encoding: 'utf8' });
  const d = JSON.parse(r.stdout).reads.find((x) => x.id === 'load').data;
  assert.deepEqual(Object.keys(d).sort(), ['busy', 'busy_by', 'cores', 'cpu_speed_pct', 'disk_gb', 'fallback_why', 'load1', 'load15', 'load5', 'mem_pct', 'min_mem_pct', 'recheck_min', 'recheck_source', 'source', 'swap_total_gb', 'swap_used_gb', 'threshold', 'threshold_source']);
  assert.equal(d.source, 'ccfleet status --machine', `the real ccfleet answered: ${d.fallback_why}`);
  assert.ok(Number.isFinite(d.mem_pct) && d.mem_pct >= 0 && d.mem_pct <= 100, 'memory is read');
  assert.equal(d.cores, os.cpus().length);
  assert.equal(d.threshold, d.cores);
  for (const k of ['load1', 'load5', 'load15']) assert.ok(Number.isFinite(d[k]) && d[k] >= 0, k);
});

// --- read 8, machine reading from ccfleet (490/120) ---------------------------

test('machine (490/120): low free memory holds a start though the load is fine, and the line says so', () => {
  const w = world();
  const root = repo(w);
  machineStub(w, { mem_pct: 8, load: [0.2, 0.2, 0.2] });
  const j = json(w, root, ['--no-fetch'], { CCOPEN_LOADAVG: '0.20,0.20,0.20' });
  assert.equal(j.by.load.status, 'warn');
  assert.equal(j.by.load.data.busy, true);
  assert.deepEqual(j.by.load.data.busy_by, ['memory']);
  assert.match(j.by.load.summary, /^busy: load .* · memory 8% free \(holds under 25%\) · .*: don't start; re-check in 30 min/);
  assert.match(j.by.load.advice.join(' '), /free memory 8% is under 25%/);
  assert.ok(j.verdict.look.includes('machine busy'));
  // At the floor is not low; $CCOPEN_MIN_MEM_PCT moves the floor; junk is said and ignored.
  machineStub(w, { mem_pct: 25 });
  assert.equal(json(w, root, ['--no-fetch']).by.load.data.busy, false);
  assert.equal(json(w, root, ['--no-fetch'], { CCOPEN_MIN_MEM_PCT: '30' }).by.load.data.busy, true);
  assert.equal(json(w, root, ['--no-fetch'], { CCOPEN_MIN_MEM_PCT: '0' }).by.load.data.busy, false);
  const junk = json(w, root, ['--no-fetch'], { CCOPEN_MIN_MEM_PCT: 'lots' });
  assert.equal(junk.by.load.data.min_mem_pct, 25);
  assert.match(junk.by.load.summary, /\$CCOPEN_MIN_MEM_PCT=lots is not a number from 0 to 100: ignored/);
});

test('machine (490/120): load is judged by ccopen\'s limit, not ccfleet\'s: 18 on 12 cores is busy here though ccfleet\'s gate would start', () => {
  const w = world();
  const root = repo(w);
  machineStub(w, { cpus: 12, load: [18, 18, 18], mem_pct: 60 });
  const env = { ...w.env };
  delete env.CCOPEN_LOADAVG; delete env.CCOPEN_CORES;
  const r = spawnSync('node', [SCRIPT, '--json', '--no-fetch'], { cwd: root, env, encoding: 'utf8' });
  const x = JSON.parse(r.stdout).reads.find((y) => y.id === 'load');
  assert.equal(x.status, 'warn');
  assert.deepEqual([x.data.load5, x.data.cores, x.data.threshold, x.data.busy_by], [18, 12, 12, ['load']]);
  assert.match(x.summary, /on 12 cores \(threshold 12\.00, from core count\)/);
});

test('machine (490/120): swap, heat and disk come from the reading; a held-back CPU is said but does not hold', () => {
  const w = world();
  const root = repo(w);
  machineStub(w, { cpu_speed_pct: 53, swap_used_gb: 3.5, swap_total_gb: 4, disk_gb: 6 });
  const x = json(w, root, ['--no-fetch']).by.load;
  assert.equal(x.status, 'pass');
  assert.match(x.summary, /swap 3\.5 of 4 GB · CPU held back to 53% for heat or power · disk 6 GB free/);
  assert.deepEqual([x.data.cpu_speed_pct, x.data.disk_gb, x.data.swap_used_gb], [53, 6, 3.5]);
});

test('machine (490/120): a memory figure ccfleet could not read is unknown, said with its reason, and asks for a look', () => {
  const w = world();
  const root = repo(w);
  machineStub(w, { mem_pct: null, why: { mem_pct: 'cannot be read' } });
  const j = json(w, root, ['--no-fetch']);
  assert.equal(j.by.load.status, 'warn');
  assert.match(j.by.load.summary, /^quiet by load, memory unread: .* · memory unknown \(cannot be read\)/);
  assert.equal(j.by.load.data.mem_pct, null);
  assert.ok(j.verdict.look.includes('machine memory unread'));
});

test('machine (490/120): with ccfleet missing, failing, slow or unreadable the load line stands alone and says why', () => {
  const cases = [
    ['missing', (w) => { w.env.CCOPEN_CCFLEET = path.join(w.base, 'no-such-ccfleet'); }, /ccfleet could not be run \(ENOENT\)/],
    ['Python missing', (w) => machineStub(w, {}, { shebang: 'python3-no-such-interpreter' }), /ccfleet exited 127/],
    ['exits non-zero', (w) => machineStub(w, {}, { exit: 3, text: '' }), /ccfleet exited 3/],
    ['not JSON', (w) => machineStub(w, {}, { text: 'status: fine' }), /not JSON/],
    ['no load figures', (w) => machineStub(w, { load: null, why: { load: 'cannot be read (no)' } }), /could not read the load \(cannot be read \(no\)\)/],
    ['wrong shape', (w) => machineStub(w, {}, { text: '{"machine": 5}' }), /no load figures/],
    ['slow', (w) => machineStub(w, {}, { sleep: 20 }), /ccfleet gave no answer in 1 s/, '1000'],
  ];
  for (const [name, set, why, limit = '5000'] of cases) {
    const w = world();
    const root = repo(w);
    set(w);
    const t0 = Date.now();
    const j = json(w, root, ['--no-fetch'], { CCOPEN_MACHINE_TIMEOUT_MS: limit, CCOPEN_LOADAVG: '3,3,3', CCOPEN_CORES: '4' });
    assert.ok(Date.now() - t0 < 20000, name);
    const x = j.by.load;
    assert.equal(x.status, 'pass', name);
    assert.match(x.summary, /^quiet: load 1m 3\.00 · 5m 3\.00 · 15m 3\.00 on 4 cores \(threshold 4\.00, from core count\) · ccfleet's machine reading was not used \(/, name);
    assert.match(x.data.fallback_why, why, name);
    assert.equal(x.data.source, 'own load reading', name);
    assert.equal(x.data.mem_pct, null, name);
    assert.match(x.summary, /so memory, swap, heat and disk are unread/, name);
    // And a busy load still holds, as it did before.
    const busy = json(w, root, ['--no-fetch'], { CCOPEN_MACHINE_TIMEOUT_MS: limit, CCOPEN_LOADAVG: '9,9,9', CCOPEN_CORES: '4' });
    assert.equal(busy.by.load.status, 'warn', name);
    assert.deepEqual(busy.by.load.data.busy_by, ['load'], name);
  }
});

// --- read 9: waiting on the principal (180/220) ------------------------------

// Write item files under docs/roadmap/ (rel -> text), with a generated index,
// commit and push: one commit per call, so a test orders changes by calling it.
function boardAt(w, root, files, msg = 'board') {
  if (!fs.existsSync(path.join(root, 'docs', 'ROADMAP.md'))) write(root, 'docs/ROADMAP.md', '<!-- GENERATED by tools/board.py -->\n# Board\n');
  for (const [rel, text] of Object.entries(files)) write(root, `docs/roadmap/${rel}`, text);
  commit(w, root, msg);
  sh(w, root, ['push', '-q', 'origin', 'main']);
}
const ask = (title, extra = '') => `- [ ] 🎯 **${title}**\n      detail line\n${extra}`;
const PARK = (date, words = 'not now, hold until the review lands') => `      💤 PARKED ${date} — ${words}\n`;
const waiting = (j) => j.by.waiting;

test('waiting: no board, and a hand-kept board, are not applicable and say why', () => {
  const w = world();
  const root = repo(w);
  let x = waiting(json(w, root, ['--no-fetch']));
  assert.equal(x.status, 'na');
  assert.match(x.summary, /no board in this repo/);
  assert.equal(x.data.waiting, null);
  write(root, 'ROADMAP.md', '# hand kept\n- [ ] 🎯 something\n');
  commit(w, root, 'hand-kept board');
  sh(w, root, ['push', '-q', 'origin', 'main']);
  x = waiting(json(w, root, ['--no-fetch']));
  assert.equal(x.status, 'na');
  assert.match(x.summary, /ROADMAP\.md is hand-kept/);
  assert.equal(waiting(json(w, w.base, ['--no-fetch'])).status, 'na', 'not a repo');
});

test('waiting: no 🎯 prints the zeros and passes; 🎯 in a code span, on a done item or off the state line does not count', () => {
  const w = world();
  const root = repo(w);
  boardAt(w, root, {
    '010-area/010-plain.md': '- [ ] a plain item\n      detail 🎯 in the body\n',
    '010-area/020-span.md': '- [ ] the `🎯` mark is documented here\n',
    '010-area/030-done.md': '- [x] 🎯 done\n',
    '010-area/040-claimed.md': '- [~] a claimed item (claimed 2026-11-20-0100)\n',
  });
  const x = waiting(json(w, root, ['--no-fetch']));
  assert.equal(x.status, 'pass');
  assert.deepEqual([x.data.open, x.data.waiting, x.data.parked, x.data.parkedWaiting, x.data.unparkedWaiting, x.data.changed], [3, 0, 0, 0, 0, 0]);
  assert.match(x.summary, /^0 open asks waiting on the principal \(🎯\) · 0 parked · 0 not parked .* · 0 changed since parked$/);
});

test('waiting: an unparked 🎯 is counted and not listed; the read passes', () => {
  const w = world();
  const root = repo(w);
  boardAt(w, root, { '010-area/010-a.md': ask('First ask'), '010-area/020-b.md': ask('Second ask') });
  const j = json(w, root, ['--no-fetch']);
  const x = waiting(j);
  assert.equal(x.status, 'pass');
  assert.equal(x.data.waiting, 2);
  assert.equal(x.data.unparkedWaiting, 2);
  assert.deepEqual(x.items, []);
  assert.match(x.summary, /^2 open asks waiting on the principal \(🎯\) · 0 parked · 2 not parked/);
  assert.ok(!j.verdict.look.some((t) => /parked|busy/.test(t)), 'unparked asks never reach the verdict');
});

test('waiting: a parked item nothing has touched since is counted as parked and passes, with the zero printed', () => {
  const w = world();
  const root = repo(w);
  boardAt(w, root, { '010-area/010-a.md': ask('Parked ask', PARK('2026-11-20')), '010-area/020-b.md': ask('Open ask') });
  boardAt(w, root, { '020-other/010-unrelated.md': '- [ ] unrelated\n' }, 'something else moves');
  const x = waiting(json(w, root, ['--no-fetch']));
  assert.equal(x.status, 'pass');
  assert.deepEqual([x.data.waiting, x.data.parked, x.data.parkedWaiting, x.data.unparkedWaiting, x.data.changed], [2, 1, 1, 1, 0]);
  assert.match(x.summary, /2 open asks .* 1 parked · 1 not parked .* 0 changed since parked/);
});

test('waiting: a parked item whose own file changed after the park is listed, warns, and the verdict says look', () => {
  const w = world();
  const root = repo(w);
  boardAt(w, root, { '010-area/010-a.md': ask('Parked ask', PARK('2026-11-20')) }, 'park it');
  boardAt(w, root, { '010-area/010-a.md': ask('Parked ask', PARK('2026-11-20')) + '      a review landed\n' }, 'the item moves');
  const r = ccopen(w, root, ['--no-fetch']);
  assert.match(r.out, /⚠️ Waiting on the principal +1 open ask waiting on the principal .* parked items changed since you parked them: look \(1, listed below\)/);
  assert.match(r.out, /- 010\/010 · Parked ask · parked 2026-11-20 · its own file changed \(1 commit\)/);
  assert.match(r.out, /⚠️ look first: .*1 parked item changed since parked/);
  const x = waiting(json(w, root, ['--no-fetch']));
  assert.equal(x.status, 'warn');
  assert.equal(x.data.changed, 1);
  assert.deepEqual(x.data.changedList.map((c) => [c.id, c.parkedOn, c.changes]), [['010/010', '2026-11-20', [{ kind: 'own', id: '010/010', commits: 1 }]]]);
});

test('waiting: a cited item changing after the park wakes it; a change BEFORE the park, and an uncited item, do not', () => {
  const w = world();
  const root = repo(w);
  boardAt(w, root, {
    '010-area/010-dep.md': '- [ ] the thing it waits on\n',
    '010-area/020-other.md': '- [ ] an uncited item\n',
  }, 'items');
  boardAt(w, root, { '010-area/010-dep.md': '- [ ] the thing it waits on\n      edited before the park\n' }, 'edit before');
  boardAt(w, root, { '010-area/030-parked.md': ask('Waits on a dep', `      Waits on \`010/010\` and \`010/999\` (not an item).\n${PARK('2026-11-20')}`) }, 'park it');
  let x = waiting(json(w, root, ['--no-fetch']));
  assert.equal(x.status, 'pass', 'the dep changed before the park only');
  boardAt(w, root, { '010-area/020-other.md': '- [ ] an uncited item\n      edited\n' }, 'uncited edit');
  assert.equal(waiting(json(w, root, ['--no-fetch'])).status, 'pass', 'an uncited item moving wakes nothing');
  boardAt(w, root, { '010-area/010-dep.md': '- [x] the thing it waits on\n      done now\n' }, 'the dep is done');
  const j = json(w, root, ['--no-fetch']);
  x = waiting(j);
  assert.equal(x.status, 'warn');
  assert.deepEqual(x.data.changedList[0].changes, [{ kind: 'cited', id: '010/010', commits: 1 }]);
  assert.match(ccopen(w, root, ['--no-fetch']).out, /parked 2026-11-20 · cited 010\/010 changed \(1 commit\)/);
});

test('waiting: the NEWEST PARKED line is the park; a re-park resets what counts as changed; a line in a code fence is no park', () => {
  const w = world();
  const root = repo(w);
  const text = (...parks) => ask('Re-parked', parks.join(''));
  boardAt(w, root, { '010-area/010-a.md': text(PARK('2026-11-10', 'first answer')) }, 'park 1');
  boardAt(w, root, { '010-area/010-a.md': text(PARK('2026-11-10', 'first answer')) + '      new evidence\n' }, 'moves');
  assert.equal(waiting(json(w, root, ['--no-fetch'])).status, 'warn');
  boardAt(w, root, { '010-area/010-a.md': text(PARK('2026-11-10', 'first answer'), PARK('2026-11-22', 'asked again, still not now')) + '      new evidence\n' }, 'park 2');
  const x = waiting(json(w, root, ['--no-fetch']));
  assert.equal(x.status, 'pass', 're-parked after the change');
  assert.equal(x.data.parked, 1);
  boardAt(w, root, { '010-area/020-fenced.md': ask('Fenced', '      ```\n      💤 PARKED 2026-11-23 — an example in a code block\n      ```\n') }, 'a fenced example');
  assert.equal(waiting(json(w, root, ['--no-fetch'])).data.parked, 1, 'the fenced example is not a park');
});

test('waiting: changed parks are capped at five in the text and counted whole; the JSON carries them all', () => {
  const w = world();
  const root = repo(w);
  const files = {};
  for (let i = 1; i <= 7; i++) files[`010-area/0${i}0-p.md`.replace('-p.md', `-p${i}.md`)] = ask(`Parked ${i}`, PARK('2026-11-20'));
  boardAt(w, root, files, 'seven parks');
  const edited = {};
  for (const f of Object.keys(files)) edited[f] = files[f] + '      moved\n';
  boardAt(w, root, edited, 'all seven move');
  const r = ccopen(w, root, ['--no-fetch']);
  assert.equal(r.out.split('\n').filter((l) => /^ +- 010\/0\d0 · Parked/.test(l)).length, 5);
  assert.match(r.out, /… and 2 more changed park\(s\)/);
  const x = waiting(json(w, root, ['--no-fetch']));
  assert.equal(x.data.changed, 7);
  assert.equal(x.data.changedList.length, 7);
});

test('waiting: it reads the pushed board, not the working tree, and changes nothing', () => {
  const w = world();
  const root = repo(w);
  boardAt(w, root, { '010-area/010-a.md': ask('Pushed ask') });
  write(root, 'docs/roadmap/010-area/020-unsaved.md', ask('An unsaved ask'));
  const before = sh(w, root, ['status', '--porcelain']);
  const x = waiting(json(w, root, ['--no-fetch']));
  assert.equal(x.data.waiting, 1);
  assert.equal(sh(w, root, ['status', '--porcelain']), before);
});

// --- read 11: the scanners the hook runs (030/150) ---------------------------

const HOOK = '#!/bin/sh\ntools_dir="${ATELIER_TOOLS:-$(git config --get hooks.atelierTools)}"\npython3 "$tools_dir/floor.py"\n';
// A repo whose pre-commit hook runs the scanners, with the setting as given.
function hooked(w, setting, name = 'child') {
  const root = repo(w, name);
  write(root, '.git/hooks/pre-commit', HOOK);
  if (setting !== null) sh(w, root, ['config', 'hooks.atelierTools', setting]);
  return root;
}
// The checkout the hook runs from: a clone with tools/floor.py, its origin fetched.
function scannerCheckout(w, name = 'gate') {
  const dir = repo(w, name);
  write(dir, 'tools/floor.py', '# stand-in\n');
  commit(w, dir, 'floor');
  sh(w, dir, ['push', '-q', 'origin', 'main']);
  sh(w, dir, ['fetch', '-q', 'origin']);
  return dir;
}
const quoted = (p) => `'${p}'`;

test('scanners: a checkout level with its origin/main is current, with the date of its last fetch', () => {
  const w = world();
  const gate = scannerCheckout(w);
  const root = hooked(w, path.join(gate, 'tools'));
  const x = json(w, root, ['--no-fetch']).by.scanners;
  assert.equal(x.status, 'pass', x.summary);
  assert.match(x.summary, /^current: \S+ is 0 commits behind origin\/main, 0 files under tools\/ differ · last fetched \d{4}-\d\d-\d\d \d\d:\d\d UTC \(\d+s ago\)$/);
  assert.equal(x.data.source, 'hooks.atelierTools');
  assert.equal(x.data.checkout, gate);
  assert.deepEqual([x.data.behind, x.data.ahead, x.data.toolsDiffer, x.data.dirty, x.data.fetchOld], [0, 0, 0, 0, false]);
});

test('scanners: behind with no tools file differing passes and says so; a push not yet fetched there is not seen', () => {
  const w = world();
  const gate = scannerCheckout(w);
  const root = hooked(w, path.join(gate, 'tools'));
  pushElsewhere(w, gate, 'docs/page.md');
  assert.equal(json(w, root, []).by.scanners.data.behind, 0, 'it fetches nothing in that checkout');
  sh(w, gate, ['fetch', '-q', 'origin']);
  const x = json(w, root, ['--no-fetch']).by.scanners;
  assert.equal(x.status, 'pass', x.summary);
  assert.match(x.summary, /is 1 commit behind origin\/main, 0 files under tools\/ differ \(the same scanners\)/);
  assert.doesNotMatch(x.summary, /current/);
});

test('scanners: behind with tools files differing warns with the command, which works; verdict and exit code unchanged', () => {
  const w = world();
  const gate = scannerCheckout(w);
  const root = hooked(w, path.join(gate, 'tools'));
  pushElsewhere(w, gate, 'tools/newscan.py');
  sh(w, gate, ['fetch', '-q', 'origin']);
  const j = json(w, root, ['--no-fetch']);
  const x = j.by.scanners;
  assert.equal(x.status, 'warn');
  assert.match(x.summary, /is 1 commit behind origin\/main, 1 file under tools\/ differs/);
  assert.deepEqual(x.items, ['tools/newscan.py']);
  assert.equal(x.data.command, `git -C ${quoted(gate)} pull --ff-only origin main`);
  assert.ok(x.advice[0].endsWith(x.data.command));
  assert.equal(j.code, 0);
  assert.doesNotMatch(JSON.stringify(j.verdict), /scanner/);
  assert.equal(co.verdictOf([x]).status, 'ready');
  execFileSync('/bin/sh', ['-c', x.data.command], { cwd: w.base, env: w.env, stdio: 'ignore' });
  assert.equal(json(w, root, ['--no-fetch']).by.scanners.status, 'pass');
});

test('scanners: a dirty checkout is said so and nothing in it is written; dirty tools are never called current', () => {
  const w = world();
  const gate = scannerCheckout(w);
  const root = hooked(w, path.join(gate, 'tools'));
  write(gate, 'tools/floor.py', '# mid-edit\n');
  write(gate, 'notes.txt', 'x\n');
  const index = path.join(gate, '.git', 'index');
  const snap = () => [sh(w, gate, ['--no-optional-locks', 'status', '--porcelain']), sh(w, gate, ['for-each-ref']), fs.statSync(index).mtimeMs, fs.statSync(path.join(gate, '.git', 'FETCH_HEAD')).mtimeMs].join('|');
  const before = snap();
  let x = json(w, root, []).by.scanners;
  assert.equal(snap(), before);
  assert.match(x.summary, /DIRTY: 2 changed files, 1 under tools\/, which the hook runs as they stand/);
  assert.doesNotMatch(x.summary, /current/);
  pushElsewhere(w, gate, 'tools/newscan.py');
  sh(w, gate, ['fetch', '-q', 'origin']);
  x = json(w, root, ['--no-fetch']).by.scanners;
  assert.equal(x.status, 'warn');
  assert.match(x.advice[0], /may be a live peer's: settle them first, never stash them; then bring it up to date/);
});

test('scanners: a checkout on another branch, or ahead, gets the command for that state', () => {
  const w = world();
  const gate = scannerCheckout(w);
  const root = hooked(w, path.join(gate, 'tools'));
  pushElsewhere(w, gate, 'tools/newscan.py');
  sh(w, gate, ['fetch', '-q', 'origin']);
  sh(w, gate, ['switch', '-q', '-c', 'side']);
  let x = json(w, root, ['--no-fetch']).by.scanners;
  assert.match(x.summary, /on branch side/);
  assert.equal(x.data.command, `git -C ${quoted(gate)} switch main && git -C ${quoted(gate)} pull --ff-only origin main`);
  sh(w, gate, ['switch', '-q', 'main']);
  write(gate, 'local.txt', 'x\n');
  commit(w, gate, 'unpushed');
  x = json(w, root, ['--no-fetch']).by.scanners;
  assert.match(x.summary, /1 commit ahead/);
  assert.equal(x.data.command, `git -C ${quoted(gate)} pull --rebase origin main`);
});

test('scanners: a ref fetched over a day ago, or at an unknown time, cannot be called current', () => {
  const w = world();
  const gate = scannerCheckout(w);
  const root = hooked(w, path.join(gate, 'tools'));
  const head = path.join(gate, '.git', 'FETCH_HEAD');
  const t = (NOW - 72 * 3600 * 1000) / 1000;
  fs.utimesSync(head, t, t);
  let x = json(w, root, ['--no-fetch']).by.scanners;
  assert.equal(x.status, 'warn');
  assert.match(x.summary, /\(3d ago, old\), so it cannot be called current$/);
  assert.equal(x.data.command, `git -C ${quoted(gate)} fetch origin`);
  fs.writeFileSync(head, '');   // what a failed fetch leaves
  x = json(w, root, ['--no-fetch']).by.scanners;
  assert.equal(x.status, 'warn');
  assert.match(x.summary, /last fetch unknown/);
  // A fetch from a linked worktree moves the shared ref and dates it.
  const wt = path.join(w.base, 'gate-wt');
  sh(w, gate, ['worktree', 'add', '-q', '-b', 'wt', wt]);
  sh(w, wt, ['fetch', '-q', 'origin']);
  x = json(w, root, ['--no-fetch']).by.scanners;
  assert.equal(x.status, 'pass', x.summary);
});

test('scanners: a setting that is unset, relative, dangling or a copy in no repository says what it could not read, never current', () => {
  const w = world();
  const gate = scannerCheckout(w);
  const plugin = path.join(w.base, 'plugins', 'atelier', '1.0', 'tools');
  fs.mkdirSync(plugin, { recursive: true });
  fs.writeFileSync(path.join(plugin, 'floor.py'), '# a copy\n');
  // The same copy inside some other repository, which does not track it.
  const dots = repo(w, 'dots');
  write(dots, 'plugins/tools/floor.py', '# a copy\n');
  const cases = [
    [null, /hooks\.atelierTools is unset and this repo has no tools\/floor\.py/],
    ['../gate/tools', /is a relative path/],
    [path.join(w.base, 'gone', 'tools'), /holds no floor\.py/],
    [plugin, /git reads no repository at/],
    [path.join(dots, 'plugins', 'tools'), /is not tracked by the repository it sits in/],
  ];
  cases.forEach(([setting, why], i) => {
    const j = json(w, hooked(w, setting, `child${i}`), ['--no-fetch']);
    const x = j.by.scanners;
    assert.equal(x.status, 'warn', x.summary);
    assert.match(x.summary, /^unknown — /);
    assert.match(x.summary, why);
    assert.doesNotMatch(x.summary, /current/);
    assert.equal(x.data.behind, null);
    assert.equal(j.code, 0);
    assert.doesNotMatch(JSON.stringify(j.verdict), /scanner/);
  });
  // The environment wins over the config, as it does in the hook.
  const x = json(w, path.join(w.base, 'child2'), ['--no-fetch'], { ATELIER_TOOLS: path.join(gate, 'tools') }).by.scanners;
  assert.equal(x.status, 'pass', x.summary);
  assert.equal(x.data.source, '$ATELIER_TOOLS');
});

test('scanners: not applicable in atelier itself, whose hook runs its own tools, and where no hook runs them', () => {
  const w = world();
  const own = hooked(w, null, 'atelier');
  write(own, 'tools/floor.py', '# stand-in\n');
  let x = json(w, own, ['--no-fetch']).by.scanners;
  assert.equal(x.status, 'na');
  assert.match(x.summary, /the hook runs this repo's own tools\//);
  sh(w, own, ['config', 'hooks.atelierTools', path.join(own, 'tools')]);
  assert.equal(json(w, own, ['--no-fetch']).by.scanners.status, 'na', 'the setting naming its own tools/ is the same case');
  const bare = repo(w, 'plain');
  x = json(w, bare, ['--no-fetch']).by.scanners;
  assert.equal(x.status, 'na');
  assert.match(x.summary, /no pre-commit hook to read/);
  write(bare, '.git/hooks/pre-commit', '#!/bin/sh\nmake lint\n');
  assert.match(json(w, bare, ['--no-fetch']).by.scanners.summary, /does not run atelier's scanners/);
});
