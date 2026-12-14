'use strict';
// ccstore: the one copy of where the session logs are (board 490/070), and that
// the five Node tools which read them take it from there.
const test = require('node:test');
const assert = require('node:assert');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { spawnSync, execFileSync } = require('node:child_process');
const store = require('./ccstore.js');

function world() {
  const base = fs.realpathSync(fs.mkdtempSync(path.join(os.tmpdir(), 'ccstore-test-')));
  const home = path.join(base, 'home'), moved = path.join(base, 'moved');
  fs.mkdirSync(path.join(home, '.claude', 'projects'), { recursive: true });
  fs.mkdirSync(path.join(moved, 'projects'), { recursive: true });
  return { base, home, moved, env: { PATH: process.env.PATH, HOME: home, TMPDIR: os.tmpdir() } };
}
const rec = (id, cwd, n = 100) => [
  { type: 'user', uuid: `${id}-u`, sessionId: id, cwd, timestamp: new Date().toISOString(), message: { role: 'user', content: 'hello there' } },
  { type: 'assistant', uuid: `${id}-a`, sessionId: id, cwd, timestamp: new Date().toISOString(), requestId: `r-${id}`,
    message: { id: `m-${id}`, role: 'assistant', model: 'claude-opus-4-8', content: [{ type: 'text', text: 'hi' }], usage: { input_tokens: n, output_tokens: 1 } } },
].map((o) => JSON.stringify(o)).join('\n') + '\n';
function log(projects, folder, id, cwd) {
  fs.mkdirSync(path.join(projects, folder), { recursive: true });
  fs.writeFileSync(path.join(projects, folder, `${id}.jsonl`), rec(id, cwd));
}
const tool = (w, name, args, opts = {}) => spawnSync('node', [path.join(__dirname, name), ...args], { encoding: 'utf8', env: { ...w.env, ...opts.env }, cwd: opts.cwd || w.base });
const FIXTURES = path.join(__dirname, 'fixtures', 'store');
const cases = JSON.parse(fs.readFileSync(path.join(FIXTURES, 'cases.json'), 'utf8'));
const fixtureText = (rel) => fs.readFileSync(path.join(FIXTURES, 'projects', rel), 'utf8');
const ID = '11111111-2222-4333-8444-555555555555', OTHER = '99999999-2222-4333-8444-555555555555';

test('a folder name is one dash for each odd character, never one for a run', () => {
  assert.equal(store.encodeProjectDir('/Users/x/.dots/my_repo'), '-Users-x--dots-my-repo');
  assert.equal(store.cwdLabelFor('-Users-x--dots-my-repo', '/Users/x/.dots/my_repo'), 'my_repo');
  assert.equal(store.cwdLabelFor('-Users-x--dots-my-repo', '/Users/x/old-name'), null);
  assert.equal(store.cwdLabelFor('-Users-x', null), null);
});

test('the config folder is $CLAUDE_CONFIG_DIR when set, read at each call', () => {
  const was = process.env.CLAUDE_CONFIG_DIR;
  try {
    process.env.CLAUDE_CONFIG_DIR = '/elsewhere/c';
    assert.equal(store.projectsDir(), '/elsewhere/c/projects');
    delete process.env.CLAUDE_CONFIG_DIR;
    assert.equal(store.projectsDir(), path.join(os.homedir(), '.claude', 'projects'));
  } finally { if (was === undefined) delete process.env.CLAUDE_CONFIG_DIR; else process.env.CLAUDE_CONFIG_DIR = was; }
});

test('a store moved by the variable is the one every tool reads, and the default one is not', () => {
  const w = world();
  const repo = path.join(w.base, 'repo');
  fs.mkdirSync(repo);
  execFileSync('git', ['init', '-q', '-b', 'main', repo]);
  log(path.join(w.moved, 'projects'), store.encodeProjectDir(repo), ID, repo);
  for (const id of [OTHER, OTHER.replace(/5$/, '6')]) log(path.join(w.home, '.claude', 'projects'), store.encodeProjectDir(repo), id, repo);
  const env = { CLAUDE_CONFIG_DIR: w.moved };
  const runs = {
    ccrepo: ['-g', 'session', '--json', '--no-reconcile', '--fx', 'usd'],
    cctranscript: ['--list', '--all', '--json'],
    cclive: ['--root', w.base, '--all', '--json'],
    ccopen: ['--root', repo, '--no-fetch', '--json'],
    ccclose: ['--root', repo, '--session', ID, '--json'],
    ccarchive: ['--dest', path.join(w.base, 'mirror'), '--dry-run'],
  };
  for (const [name, args] of Object.entries(runs)) {
    const r = tool(w, name, args, { env });
    const out = r.stdout + r.stderr;
    // ccarchive's dry run names no log: one to archive is the moved store, two the default.
    assert.ok(name === 'ccarchive' ? /\(1 sessions?,/.test(out) : out.includes(ID.slice(0, 8)), `${name} did not read the moved store: ${out.slice(0, 400)}`);
    assert.ok(!out.includes(OTHER.slice(0, 8)), `${name} read the default store`);
  }
});

test('cctranscript finds the folder of a repo under a dotted path by name, and says none rather than take a copy elsewhere', () => {
  const w = world();
  const repo = path.join(w.base, '.dots', 'my_repo');
  fs.mkdirSync(repo, { recursive: true });
  const projects = path.join(w.home, '.claude', 'projects');
  log(projects, '-a-copy-of-it', OTHER, repo);
  const none = tool(w, 'cctranscript', ['--list', '--json'], { cwd: repo });
  assert.equal(none.status, 1);
  assert.match(none.stderr, /No Claude sessions found for this directory/);
  log(projects, store.encodeProjectDir(repo), ID, repo);
  const got = JSON.parse(tool(w, 'cctranscript', ['--list', '--json'], { cwd: repo }).stdout);
  assert.deepEqual((got.sessions || got).map((s) => s.id), [ID]);
});

test('a log copied from a renamed checkout takes the name its folder proves, in cctranscript as in ccrepo', () => {
  const w = world();
  const projects = path.join(w.home, '.claude', 'projects');
  log(projects, '-w-new-name', ID, '/w/new-name');
  log(projects, '-w-new-name', OTHER, '/w/old-name');
  log(projects, '-w-unproved-7', '77777777-2222-4333-8444-555555555555', '/w/some-repo');
  const j = JSON.parse(tool(w, 'cctranscript', ['--list', '--all', '--json']).stdout);
  const by = Object.fromEntries((j.sessions || j).map((s) => [s.id.slice(0, 1), s.repo]));
  assert.deepEqual(by, { 1: 'new-name', 9: 'new-name', 7: 'some-repo' });
});

test('an archive-wide ccrepo run asks about iCloud once, not once per file', { skip: process.platform !== 'darwin' }, () => {
  const w = world();
  const mirror = path.join(w.base, 'mirror'), bin = path.join(w.base, 'bin'), seen = path.join(w.base, 'stat.log');
  for (let i = 0; i < 9; i++) {
    const id = `${i}1111111-2222-4333-8444-555555555555`;
    fs.mkdirSync(path.join(mirror, `-w-r${i % 3}`), { recursive: true });
    fs.writeFileSync(path.join(mirror, `-w-r${i % 3}`, `${id}.jsonl.gz`), require('node:zlib').gzipSync(rec(id, `/w/r${i % 3}`)));
  }
  fs.mkdirSync(bin);
  fs.writeFileSync(path.join(bin, 'stat'), `#!/bin/sh\necho x >> '${seen}'\nexec /usr/bin/stat "$@"\n`, { mode: 0o755 });
  const r = tool(w, 'ccrepo', ['--from-archive', '--dest', mirror, '--json', '--no-rollup', '--fx', 'usd'], { env: { PATH: `${bin}:${process.env.PATH}` } });
  assert.equal(r.status, 0, r.stderr);
  assert.equal(fs.readFileSync(seen, 'utf8').trim().split('\n').length, 1);
});

// --- what is read from inside a log (490/030), held to the fixtures ccstore.py reads too

test('a log is read as records: unknown kinds kept, torn or non-object lines dropped', () => {
  const got = fixtureText(cases.records.file).split('\n').map(store.parseRecord).filter(Boolean).map((o) => o.type);
  assert.deepEqual(got, cases.records.types);
  for (const bad of ['', 'null', '[1,2]', '12', '"s"', '{"type":"assistant","timest']) assert.equal(store.parseRecord(bad), null, bad);
});

test('a message text is its text blocks, whatever shape the content takes', () => {
  for (const c of cases.text) assert.equal(store.extractText(c.content), c.text, JSON.stringify(c.content));
});

test('one message written on several lines is kept once, as its fullest copy', () => {
  const total = (o) => ((o.message.usage || {}).input_tokens || 0) + ((o.message.usage || {}).output_tokens || 0);
  const keys = [], byKey = new Map();
  let unkeyed = 0;
  for (const o of fixtureText(cases.duplicates.file).split('\n').map(store.parseRecord).filter((r) => r && r.type === 'assistant')) {
    const k = store.messageKey(o);
    if (!k) { unkeyed++; continue; }
    keys.push(k);
    store.keepRicher(byKey, k, { total: total(o) });
  }
  assert.deepEqual(keys, cases.duplicates.keys);
  assert.deepEqual(Object.fromEntries([...byKey].map(([k, e]) => [k, e.total])), cases.duplicates.kept);
  assert.equal(unkeyed, cases.duplicates.unkeyed);
  assert.equal(store.messageKey({ message: { id: 'a' } }), 'a|');
  assert.equal(store.messageKey({ message: {} }), null);
  assert.equal(store.messageKey(null), null);
});

test('a session\'s subagent logs are its agent-<id> logs, live or mirrored, and nothing else in that folder', () => {
  const dir = (rel) => path.join(FIXTURES, 'projects', rel);
  const got = store.subagentLogs(dir(cases.subagents.session));
  assert.equal(got.unreadable, false);
  assert.deepEqual(got.logs.map((l) => l.id), cases.subagents.ids);
  assert.deepEqual(got.logs.map((l) => l.name), cases.subagents.ids.map((i) => `agent-${i}.jsonl`));
  for (const l of got.logs) assert.deepEqual(store.subagentMeta(l), cases.subagents.meta[l.id]);
  assert.equal(store.subagentLogs(dir(cases.subagents.none)), null);
  assert.equal(store.subagentDir('/p/-repo/abc.jsonl'), path.join('/p/-repo/abc', 'subagents'));
  assert.equal(store.subagentDir('/p/-repo/abc.jsonl.gz'), path.join('/p/-repo/abc', 'subagents'));
  // A mirror: the same folder, every file gzipped, the sidecar as .meta.json.gz.
  const w = world(), zlib = require('node:zlib');
  const mirror = path.join(w.base, 'mirror', '-w-alpha');
  fs.mkdirSync(path.join(mirror, 'abc', 'subagents'), { recursive: true });
  fs.writeFileSync(path.join(mirror, 'abc.jsonl.gz'), zlib.gzipSync('{}\n'));
  fs.writeFileSync(path.join(mirror, 'abc', 'subagents', 'agent-q9.jsonl.gz'), zlib.gzipSync('{}\n'));
  fs.writeFileSync(path.join(mirror, 'abc', 'subagents', 'agent-q9.meta.json.gz'), zlib.gzipSync('{"description":"mirrored"}'));
  const m = store.subagentLogs(path.join(mirror, 'abc.jsonl.gz'));
  assert.deepEqual(m.logs.map((l) => l.id), ['q9']);
  assert.deepEqual(store.subagentMeta(m.logs[0]), { description: 'mirrored' });
});

test('gunzipHead: equals the full gunzip prefix, whatever the compression ratio', () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'ccstore-gh-'));
  const crypto = require('node:crypto');
  const cases = {
    short: Buffer.from('{"cwd":"/a/b"}\n'),
    compressible: Buffer.from('{"cwd":"/a/b","pad":"' + 'z'.repeat(2e6) + '"}\n'),
    incompressible: Buffer.concat([Buffer.from('{"cwd":"/a/b"}\n'), crypto.randomBytes(500000)]),
  };
  for (const [name, body] of Object.entries(cases)) {
    const f = path.join(dir, `${name}.jsonl.gz`);
    fs.writeFileSync(f, require('node:zlib').gzipSync(body));
    const want = require('node:zlib').gunzipSync(fs.readFileSync(f)).subarray(0, 65536);
    assert.ok(store.gunzipHead(f, 65536).subarray(0, 65536).equals(want), name);
  }
});

test('gunzipHead: a truncated mirror still throws, as the full gunzip did', () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'ccstore-ght-'));
  const f = path.join(dir, 'cut.jsonl.gz');
  fs.writeFileSync(f, require('node:zlib').gzipSync(Buffer.from('{"cwd":"/a"}\n'.repeat(50))).subarray(0, 20));
  assert.throws(() => store.gunzipHead(f, 65536));
});

test('a log\'s first working directory is the first whole record that names one, live or mirrored', () => {
  const zlib = require('node:zlib'), w = world();
  for (const c of cases.cwd) {
    const f = path.join(FIXTURES, 'projects', c.file);
    const want = c.cwd === null ? null : { cwd: c.cwd, gitBranch: c.gitBranch };
    assert.deepEqual(store.firstCwdRecord(f), want, c.file);
    assert.equal(store.cwdFromLog(f), c.cwd, c.file);
    const gz = path.join(w.base, path.basename(c.file) + '.gz');
    fs.writeFileSync(gz, zlib.gzipSync(fs.readFileSync(f)));
    assert.equal(store.cwdFromLog(gz), c.cwd, `${c.file} as a mirror`);
  }
  assert.equal(store.cwdFromLog(path.join(w.base, 'no-such.jsonl')), null);
  // A record longer than the head read is cut, so it is passed; a directory named only past the head is not read.
  const long = path.join(w.base, 'long.jsonl');
  fs.writeFileSync(long, JSON.stringify({ type: 'user', pad: 'x'.repeat(70000), cwd: '/w/in-the-cut-line' }) + '\n' + JSON.stringify({ type: 'user', cwd: '/w/after' }) + '\n');
  assert.equal(store.cwdFromLog(long), null);
  const late = path.join(w.base, 'late.jsonl');
  fs.writeFileSync(late, JSON.stringify({ type: 'user', pad: 'x'.repeat(30000) }) + '\n' + JSON.stringify({ type: 'user', cwd: '/w/second' }) + '\n');
  assert.equal(store.cwdFromLog(late), '/w/second');
  // A short log whose last line has no newline is still whole.
  const bare = path.join(w.base, 'bare.jsonl');
  fs.writeFileSync(bare, JSON.stringify({ type: 'user', cwd: '/w/bare' }));
  assert.equal(store.cwdFromLog(bare), '/w/bare');
});

test('a log\'s tail is whole lines: a cut tail drops its torn first line, a short log is all of it', () => {
  const f = path.join(FIXTURES, 'projects', cases.records.file);
  const all = store.tailLines(f, 1e6);
  assert.equal(all.length, fixtureText(cases.records.file).split('\n').length);
  const cut = store.tailLines(f, 330);
  assert.ok(cut.length >= 2 && cut.length < all.length);
  for (const l of cut.slice(0, -1)) assert.ok(store.parseRecord(l) || /^(null|\[1,2\]|12|this line)/.test(l), l);
  assert.equal(cut[cut.length - 1], all[all.length - 1]);
  assert.equal(store.tailLines(path.join(FIXTURES, 'nothing-here'), 100), null);
});
