'use strict';
// ccarchive's encryption at rest (ccarchive.encryption.design.md; section 12 says what
// done looks like, and the numbers in the test names are its conditions).
//
// SAFETY: every run gets a whole environment of its own, not this process's with changes:
// a made-up HOME, store, archive, keys and scheduler log, all in one temp folder. So no
// test can reach a real archive, ~/.claude, keychain or schedule.
//
// The real `age` is used when it is installed. Where it is not (CI), a stand-in is
// (fixtures/age/stand-in.js), which ccage.test.js holds to the real one, and the run says
// which. CCARCHIVE_TEST_STANDIN=1 asks for the stand-in.
const test = require('node:test');
const assert = require('node:assert');
const crypto = require('node:crypto');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const zlib = require('node:zlib');
const { spawnSync } = require('node:child_process');
const cc = require('./ccarchive');
const age = require('./ccage.js');
const store = require('./ccstore.js');

const REAL = process.env.CCARCHIVE_TEST_STANDIN ? null : age.findAge();
const BASE = fs.realpathSync(fs.mkdtempSync(path.join(os.tmpdir(), 'ccarchive-enc-')));
test.after(() => fs.rmSync(BASE, { recursive: true, force: true }));
const BIN = path.join(BASE, 'bin');
fs.mkdirSync(BIN);
const STANDIN = path.join(__dirname, 'fixtures', 'age', 'stand-in.js');
for (const name of ['age', 'age-keygen']) {
  if (REAL) fs.symlinkSync(path.join(path.dirname(REAL), name), path.join(BIN, name));
  else fs.writeFileSync(path.join(BIN, name), `#!/bin/sh\nexec '${process.execPath}' '${STANDIN}' ${name} "$@"\n`, { mode: 0o755 });
}
// Some tests make a key in this process, so it looks in the same folder as the tools it starts.
process.env.PATH = `${BIN}${path.delimiter}${process.env.PATH || ''}`;
test('which age these tests ran with', (t) => {
  t.diagnostic(REAL ? `the real one: ${REAL}` : 'THE STAND-IN, because the age program is not installed here: the writer is tested, the real age is not');
});

const MARK = 'ZEBRAMARK';
const S1 = '-w-a/11111111-1111-4111-8111-111111111111.jsonl', S2 = '-w-a/22222222-2222-4222-8222-222222222222.jsonl';
const SUB = '-w-a/11111111-1111-4111-8111-111111111111/subagents/agent-x.jsonl', NOTE = '-w-a/memory/note.md';
const sha = (b) => crypto.createHash('sha256').update(b).digest('hex');
function turns(id, n) {
  let s = '';
  for (let i = 0; i < n; i++) {
    const at = `2026-01-02T03:${String(i % 60).padStart(2, '0')}:00.000Z`;
    s += JSON.stringify({ type: 'user', uuid: `${id}u${i}`, sessionId: id, cwd: '/w/a', timestamp: at, message: { role: 'user', content: `${MARK} ask ${i}` } }) + '\n';
    s += JSON.stringify({ type: 'assistant', uuid: `${id}a${i}`, sessionId: id, cwd: '/w/a', timestamp: at, requestId: `r${id}${i}`, message: { id: `m${id}${i}`, role: 'assistant',
      model: 'claude-opus-4-8', content: [{ type: 'text', text: `${MARK} ${sha(`${id}${i}`).repeat(6)}` }], usage: { input_tokens: 10, output_tokens: 5 } } }) + '\n';
  }
  return s;
}
let worlds = 0;
function world() {
  const dir = path.join(BASE, `w${++worlds}`);
  const w = { dir, home: path.join(dir, 'home'), dest: path.join(dir, 'archive'), tmp: path.join(dir, 'tmp'), spare: path.join(dir, 'stick', 'spare.txt') };
  w.src = path.join(w.home, '.claude', 'projects');
  w.id = path.join(w.home, '.claude', 'ccarchive-identity.txt');
  w.key = path.join(w.home, '.claude', 'ccarchive-signing.key');
  fs.mkdirSync(w.tmp, { recursive: true });
  let clock = 1700000000;
  w.live = (rel, text) => {
    const p = path.join(w.src, rel);
    fs.mkdirSync(path.dirname(p), { recursive: true });
    fs.writeFileSync(p, text);
    fs.utimesSync(p, ++clock, clock);
  };
  w.grow = (rel, text) => w.live(rel, fs.readFileSync(path.join(w.src, rel), 'utf8') + text);
  w.env = { HOME: w.home, PATH: `${BIN}:/usr/bin:/bin`, TMPDIR: w.tmp, CCARCHIVE_SCHEDULER_LOG: path.join(dir, 'sched.log') };
  w.tool = (name, args, env = {}) => spawnSync(process.execPath, [path.join(__dirname, name), ...args], { encoding: 'utf8', cwd: w.tmp, env: { ...w.env, ...env } });
  w.run = (...args) => w.tool('ccarchive', ['--dest', w.dest, ...args]);
  w.runEnv = (env, ...args) => w.tool('ccarchive', ['--dest', w.dest, ...args], env);
  w.ok = (...args) => { const r = w.run(...args); assert.equal(r.status, 0, `${args.join(' ')}: ${r.stdout}${r.stderr}`); return r; };
  w.setup = () => w.ok('--encrypt-setup', '--break-glass', w.spare);
  w.files = () => cc.walkFiles(w.dest, []).map((p) => path.relative(w.dest, p)).sort();
  w.mirrors = () => w.files().filter(store.isMirror);
  w.manifest = () => JSON.parse(fs.readFileSync(path.join(w.dest, 'manifest.json'), 'utf8'));
  w.at = (rel) => path.join(w.dest, rel);
  w.live(S1, turns('s1', 150));                    // past one 64 KiB part once packed
  w.live(S2, turns('s2', 2));
  w.live(SUB, turns('s3', 1));
  w.live(SUB.replace('.jsonl', '.meta.json'), `{"agentType":"${MARK}"}`);
  w.live(NOTE, `${MARK} a note long enough to get shorter\n`);
  w.live('../history.jsonl', `{"display":"${MARK}"}\n`);
  return w;
}
// What any archived file holds, whichever way it is kept.
const idsOf = (f) => age.parseIdentities(fs.readFileSync(f, 'utf8'));
const opened = (p, idFile) => zlib.gunzipSync(store.isEncrypted(p) ? age.decrypt(fs.readFileSync(p), idsOf(idFile)) : fs.readFileSync(p));
function assertNoPlaintext(w, roots) {
  for (const p of roots.flatMap((r) => cc.walkFiles(r, []))) {
    const b = fs.readFileSync(p);
    let unzipped = Buffer.alloc(0);
    try { unzipped = zlib.gunzipSync(b); } catch {}
    assert.ok(!b.includes(MARK) && !unzipped.includes(MARK), `${p} holds transcript text`);
  }
}
// Every file with its bytes, time and inode: "wrote nothing" means nothing was replaced.
const snapshot = (...dirs) => JSON.stringify(dirs.flatMap((d) => cc.walkFiles(d, [])).sort().map((p) => { const s = fs.statSync(p); return [p, s.ino, s.mtimeMs, sha(fs.readFileSync(p))]; }));
const resign = (w, edit) => {                       // an index edited by someone who HAS the signing key
  const m = w.manifest(), key = cc.loadKey(w.key);
  edit(m);
  const seq = cc.chainFor(w.key, w.dest, key, cc.signatureSeq(cc.loadSig(w.dest), key, fs.readFileSync(cc.manifestPath(w.dest)))).seq + 1;
  const bytes = Buffer.from(JSON.stringify(m, null, 2) + '\n');
  fs.writeFileSync(cc.manifestPath(w.dest), bytes);
  cc.signManifest(w.dest, key, bytes, seq);
  cc.writeLastSaved(w.key, w.dest, key, seq, bytes);
};

// --- not set up: nothing changes ----------------------------------------------------

test('an archive never set up is written as it always was: plain files, no new file, one line on stderr', () => {
  const w = world();
  const r = w.ok();
  assert.equal(r.stderr, 'ccarchive: this archive is NOT encrypted; set it up with: ccarchive --encrypt-setup (man ccarchive, ENCRYPTION)\n');
  assert.doesNotMatch(r.stdout.replaceAll(w.dir, ''), /encrypt/i);
  assert.ok(w.mirrors().length === 6 && w.mirrors().every((f) => !f.endsWith('.age')));
  assert.deepEqual(w.files().filter((f) => !store.isMirror(f)), ['manifest.json', 'manifest.json.sig']);
  assert.ok(Object.values(w.manifest()).every((e) => !('cipherSha256' in e)) && !('policy' in w.manifest()));
  for (const args of [['--json'], ['--verify', '--json'], ['--audit', '--json']]) assert.ok(!('encryption' in JSON.parse(w.ok(...args).stdout)), args[0]);
  assert.ok(!fs.existsSync(w.id), 'no identity is made by a run');
  assert.ok(!cc.walkFiles(path.join(w.home, '.claude', 'ccarchive-state'), []).some((p) => p.endsWith('.encryption')));
});

// --- setting it up ------------------------------------------------------------------

test('setup proves the keys, says where they are and what losing them means, and shows no key', () => {
  const w = world();
  w.ok();
  const r = w.setup();
  for (const want of [/turned ON/, /proved: a test file/, /nobody can open it/, /6 file\(s\) already here are still in plaintext/]) assert.match(r.stdout, want);
  assert.ok(r.stdout.includes(w.id) && r.stdout.includes(w.spare));
  for (const f of [w.id, w.spare]) assert.equal(fs.statSync(f).mode & 0o777, 0o600);
  // The two secrets are in their two files and nowhere else: not in any output, the
  // archive, the state folder or the temp folder.
  const more = [r, w.ok(), w.ok('--verify', '--deep'), w.ok('--encrypt-archive', '--apply'), w.ok('--encrypt-setup', '--break-glass', w.spare, '--json')];
  const secrets = [w.id, w.spare].map((f) => /AGE-SECRET-KEY-\S+/.exec(fs.readFileSync(f, 'utf8'))[0]);
  for (const s of secrets) {
    for (const m of more) assert.ok(!(m.stdout + m.stderr).includes(s));
    const holders = cc.walkFiles(w.dir, []).filter((p) => fs.readFileSync(p).includes(s));
    assert.equal(holders.length, 1, String(holders));
  }
});

test('setup turns nothing on, and changes nothing, unless everything it needs is there', () => {
  const w = world();
  w.ok();
  const before = snapshot(w.dest);
  const refused = (re, env, ...args) => {
    const r = w.runEnv(env, '--encrypt-setup', ...args);
    assert.equal(r.status, 2, r.stdout + r.stderr);
    assert.match(r.stderr, re);
    assert.equal(snapshot(w.dest), before, 'the archive was not touched');
  };
  refused(/losing the only key loses the whole archive/, {});
  assert.ok(!fs.existsSync(w.id), 'and no key was made');
  refused(/mistyped/, {}, '--recipient', 'age1nonsense');
  refused(/inside the archive/, { CCARCHIVE_IDENTITY: path.join(w.dest, 'id.txt') }, '--no-break-glass');
  refused(/inside the archive/, {}, '--break-glass', path.join(w.dest, 'spare.txt'));
  fs.mkdirSync(path.join(w.dir, 'repo', '.git'), { recursive: true });
  refused(/git work tree/, { CCARCHIVE_IDENTITY: path.join(w.dir, 'repo', 'id.txt') }, '--no-break-glass');
  assert.ok(fs.existsSync(w.id), 'the identity an earlier try made is kept, and used next time');
  fs.copyFileSync(w.id, path.join(w.dir, 'copy.txt'));
  refused(/same key/, {}, '--break-glass', path.join(w.dir, 'copy.txt'));
  fs.chmodSync(w.id, 0o644);
  refused(/chmod 600/, {}, '--no-break-glass');
  fs.chmodSync(w.id, 0o600);
  // An `age` that encrypts and cannot open what it made.
  const broken = path.join(w.dir, 'broken-age');
  fs.writeFileSync(broken, `#!/bin/sh\ncase "$1" in -d) exit 1;; esac\nexec '${path.join(BIN, 'age')}' "$@"\n`, { mode: 0o755 });
  refused(/did not open.*not turned on/, { CCARCHIVE_AGE: broken }, '--no-break-glass');
  assert.equal(w.run('--encrypt-archive').status, 2, 'still not on');
});

test('setup makes no new key when files are already encrypted to one that is missing', () => {
  const w = world();
  w.setup();
  w.ok();
  fs.renameSync(w.id, path.join(w.dir, 'away'));
  const r = w.run('--encrypt-setup', '--no-break-glass');
  assert.equal(r.status, 2);
  assert.match(r.stderr, /A new key would not open them/);
  assert.ok(!fs.existsSync(w.id));
});

test('setup with only the public half of a second key says that half was not proved', () => {
  const w = world();
  fs.mkdirSync(path.dirname(w.spare), { recursive: true });
  age.mintIdentity.call(null, w.spare);
  const pub = idsOf(w.spare)[0].recipient;
  const r = w.ok('--encrypt-setup', '--recipient', pub);
  assert.ok(r.stdout.includes(`NOT proved here, because only its public half was given: ${pub}`));
  w.ok();
  assert.ok(opened(w.at(S1 + '.gz.age'), w.spare).includes(MARK), 'and it does open what is written');
});

// --- what a run writes ----------------------------------------------------------------

test('1, 2: a whole archive is written with no identity on the machine, and no transcript text reaches the disk', () => {
  const w = world();
  w.setup();
  fs.renameSync(w.id, path.join(w.dir, 'stick', 'main.txt'));
  w.ok();
  // A kept version, a kept anomaly, a grown log: every way a run writes a file.
  w.live(NOTE, `${MARK} short\n`);
  w.live(S2, turns('s9', 1));
  w.grow(S1, turns('s1b', 1));
  assert.equal(w.run().status, 1, 'the rewritten transcript is an anomaly, reported as ever');
  const kinds = w.mirrors();
  assert.ok(kinds.every((f) => f.endsWith('.gz.age')), String(kinds));
  assert.ok(kinds.some((f) => f.startsWith('_versions/')) && kinds.some((f) => f.startsWith('_anomalies/')));
  assertNoPlaintext(w, [w.dest, w.tmp, path.join(w.home, '.claude', 'ccarchive-state')]);
  const id = path.join(w.dir, 'stick', 'main.txt');
  assert.ok(opened(w.at(S1 + '.gz.age'), id).equals(fs.readFileSync(path.join(w.src, S1))));
  assert.ok(opened(w.at(kinds.find((f) => f.startsWith('_versions/'))), id).includes('long enough'));
  assert.ok(opened(w.at(kinds.find((f) => f.startsWith('_anomalies/'))), id).includes('s9'));
  assert.equal(w.manifest()[S1].cipherSha256, sha(fs.readFileSync(w.at(S1 + '.gz.age'))));
  assert.ok(w.manifest()[S1].gzBytes === fs.statSync(w.at(S1 + '.gz.age')).size && w.manifest()[S1].gzMtimeMs > 0);
});

test('an unchanged run writes nothing at all, and does not run age', () => {
  const w = world();
  w.setup();
  w.ok();
  const state = path.join(w.home, '.claude');
  const before = snapshot(w.dest, state);
  const spy = path.join(w.dir, 'spy-age');
  fs.writeFileSync(spy, `#!/bin/sh\ntouch '${w.dir}/age-ran'\nexit 1\n`, { mode: 0o755 });
  assert.equal(w.runEnv({ CCARCHIVE_AGE: spy }).status, 0);
  assert.equal(snapshot(w.dest, state), before);
  assert.ok(!fs.existsSync(path.join(w.dir, 'age-ran')));
});

test('with age missing or failing, a run stops with exit 2 and writes nothing in plaintext', (t) => {
  const w = world();
  w.setup();
  const before = snapshot(w.dest);
  const note = cc.encryptionNotePath(w.key, w.dest);
  const failing = path.join(w.dir, 'failing-age');
  fs.writeFileSync(failing, '#!/bin/sh\ncat >/dev/null\nexit 1\n', { mode: 0o755 });
  const f = w.runEnv({ CCARCHIVE_AGE: failing });
  assert.equal(f.status, 2, f.stdout + f.stderr);
  assert.match(f.stderr, /could not encrypt/);
  assert.deepEqual(w.mirrors(), []);
  assertNoPlaintext(w, [w.dest, w.tmp]);
  if (['/opt/homebrew/bin/age', '/usr/local/bin/age', '/usr/bin/age'].some((p) => fs.existsSync(p))) {
    t.diagnostic('NOT CHECKED HERE: the missing-age half, because age is in a folder the tool always looks in');
    return;
  }
  const n = JSON.parse(fs.readFileSync(note, 'utf8'));
  fs.writeFileSync(note, JSON.stringify({ ...n, ageBin: '/no/such/age' }));
  const r = w.runEnv({ PATH: '/usr/bin:/bin' });
  assert.equal(r.status, 2);
  assert.match(r.stderr, /was not found. Nothing was written, in plaintext or otherwise/);
  assert.equal(snapshot(w.dest), before);
});

test('10: plaintext is loud, and a run whose flags or index disagree with the posture is refused', () => {
  const w = world();
  assert.match(w.ok('--plaintext').stderr, /WARNING: --plaintext: this run stores transcripts UNENCRYPTED/);
  w.setup();
  w.live(S2, turns('s2', 3));
  const before = snapshot(w.dest);
  const refused = (re, ...args) => { const r = w.run(...args); assert.equal(r.status, 2, r.stdout); assert.match(r.stderr, re); };
  refused(/--encrypt-off first/, '--plaintext');
  for (const args of [['--encrypt-setup', '--encrypt-off'], ['--apply'], ['--encrypt-archive', '--force'], ['--deep'], ['--verify', '--plaintext'], ['--encrypt-setup', '--recipient']]) refused(/refused, nothing was done/, ...args);
  assert.equal(snapshot(w.dest), before);

  // The index started afresh: its folder emptied, then a new one signed by the tool.
  const kept = path.join(w.dir, 'kept');
  fs.renameSync(w.dest, kept);
  fs.mkdirSync(w.dest);
  w.ok('--rekey', '--accept-unverified');
  refused(/its index now says something else \(nothing/);
  assert.deepEqual(w.mirrors(), []);
});

test('a key added to the index, or encryption turned off in it, is refused even after --rekey --accept-unverified', () => {
  for (const edit of [(p, pub) => p.recipients.push(pub), (p) => { p.encryption = 'none'; p.recipients = []; }]) {
    const w = world();
    w.setup();
    w.ok();
    const theirs = path.join(w.dir, 'theirs');
    age.mintIdentity(theirs);
    const pub = idsOf(theirs)[0].recipient;
    const m = w.manifest();
    edit(m.policy, pub);
    fs.writeFileSync(cc.manifestPath(w.dest), JSON.stringify(m, null, 2) + '\n');
    w.live(S2, turns('s2', 4));
    assert.equal(w.run().status, 2, 'the signature alone stops it');
    w.ok('--rekey', '--accept-unverified');
    const before = w.mirrors().map((f) => sha(fs.readFileSync(w.at(f)))).join();
    for (const args of [[], ['--encrypt-archive', '--apply']]) {
      const r = w.run(...args);
      assert.equal(r.status, 2, r.stdout);
      assert.match(r.stderr, /If you did not make that change, someone else did/);
    }
    assert.equal(w.mirrors().map((f) => sha(fs.readFileSync(w.at(f)))).join(), before);
    w.setup();                                       // naming the keys again puts it right
    w.ok();
    assert.deepEqual(w.manifest().policy.recipients.includes(pub), false);
  }
});

test('RECIPIENTS is for people: editing it changes nothing', () => {
  const w = world();
  w.setup();
  const theirs = path.join(w.dir, 'theirs');
  age.mintIdentity(theirs);
  fs.writeFileSync(w.at('RECIPIENTS'), idsOf(theirs)[0].recipient + '\n');
  w.ok();
  assert.throws(() => opened(w.at(S1 + '.gz.age'), theirs), age.isLocked);
  assert.equal(opened(w.at(S1 + '.gz.age'), w.id).length, fs.statSync(path.join(w.src, S1)).size);
});

// --- verify, audit and rollback ---------------------------------------------------------

test('4: verify needs no key and sees one changed byte; --deep also sees a false file put in by someone with the public key', () => {
  const w = world();
  w.setup();
  w.ok();
  const away = path.join(w.dir, 'away');
  fs.renameSync(w.id, away);
  const v = w.ok('--verify');
  assert.match(v.stdout, /✓ encryption on \(2 recipients\): 6 files encrypted, 0 plaintext/);
  const deep = w.run('--verify', '--deep');
  assert.equal(deep.status, 1);
  assert.match(deep.stdout, /LOCKED 6 encrypted files could not be opened/);
  fs.renameSync(away, w.id);
  w.ok('--verify', '--deep');

  const p = w.at(S2 + '.gz.age'), good = fs.readFileSync(p);
  const bad = Buffer.from(good);
  bad[bad.length - 20] ^= 1;
  fs.writeFileSync(p, bad);
  assert.deepEqual(JSON.parse(w.run('--verify', '--json').stdout).mismatch, [S2]);

  // Re-encrypted to the right keys, its encrypted hash put in the index, the text's hash not.
  const forged = age.seal(path.join(BIN, 'age'), w.manifest().policy.recipients, zlib.gzipSync('{"not":"what was said"}\n'));
  fs.writeFileSync(p, forged);
  resign(w, (m) => { m[S2].cipherSha256 = sha(forged); });
  w.ok('--verify');
  assert.deepEqual(JSON.parse(w.run('--verify', '--deep', '--json').stdout).mismatch, [S2]);
});

test('5: an older file, or a whole older archive, put back is caught though every byte of it decrypts', () => {
  const w = world();
  w.setup();
  w.ok();
  const older = path.join(w.dir, 'older');
  fs.cpSync(w.dest, older, { recursive: true, preserveTimestamps: true });
  w.grow(S1, turns('s1b', 1));
  w.ok();
  fs.copyFileSync(path.join(older, S1 + '.gz.age'), w.at(S1 + '.gz.age'));
  assert.deepEqual(JSON.parse(w.run('--verify', '--json').stdout).mismatch, [S1]);
  fs.rmSync(w.dest, { recursive: true });
  fs.renameSync(older, w.dest);
  assert.match(w.run('--verify').stdout, /older|rolled/i);
  assert.equal(w.run('--verify').status, 1);
  assert.equal(w.run().status, 2, 'and a run will not build on it');
});

test('audit and restore --delta judge an encrypted copy from the signed index, with no key', () => {
  const w = world();
  w.setup();
  w.ok();
  fs.renameSync(w.id, path.join(w.dir, 'away'));
  w.grow(S1, turns('s1b', 1));
  w.live(S2, turns('s8', 2));
  fs.rmSync(path.join(w.src, SUB));
  const a = JSON.parse(w.run('--audit', '--json').stdout);
  assert.deepEqual(a.mutated.map((m) => m.rel), [S2]);
  assert.deepEqual([a.grown, a.pruned], [1, 1]);
  const r = w.run('--restore', '--delta');
  assert.equal(r.status, 2);
  assert.match(r.stderr, /are encrypted, and no identity at .*Nothing was restored/);
});

// --- the surfaces the hardening added ------------------------------------------------------

test('a run killed after a file landed and before the index was saved: the next adopts it, with no key', () => {
  const w = world();
  w.setup();
  fs.renameSync(w.id, path.join(w.dir, 'away'));
  for (const after of ['1', '2']) {
    const k = w.runEnv({ CCARCHIVE_TEST_FAIL_AFTER: after, CCARCHIVE_TEST_FAIL_HOW: 'kill' });
    assert.equal(k.signal, 'SIGKILL');
  }
  assert.ok(w.mirrors().length > 0 && w.mirrors().length < 6);
  const j = fs.readFileSync(cc.journalPath(w.key, w.dest), 'utf8');
  assert.ok(!j.includes(MARK) && j.includes('cipherSha256'));
  const r = JSON.parse(w.ok('--json').stdout);
  assert.ok(r.repaired.length >= 1 && r.setAside.length === 0, JSON.stringify(r.setAside));
  w.ok('--verify');
  assert.equal(w.mirrors().length, 6);
});

test('a kept version whose run was killed is recovered too', () => {
  const w = world();
  w.setup();
  w.ok();
  w.live(NOTE, `${MARK} short\n`);
  assert.equal(w.runEnv({ CCARCHIVE_TEST_FAIL_AFTER: '1', CCARCHIVE_TEST_FAIL_HOW: 'kill' }).signal, 'SIGKILL');
  w.ok();
  w.ok('--verify', '--deep');
  const kept = w.mirrors().filter((f) => f.startsWith('_versions/'));
  assert.ok(kept.length === 1 && opened(w.at(kept[0]), w.id).includes('long enough'));
});

test('a log that grows after setup is written encrypted, and its old plain copy goes only once the index says so', () => {
  const w = world();
  w.ok();
  w.setup();
  w.grow(S1, turns('s1b', 1));
  assert.equal(w.runEnv({ CCARCHIVE_TEST_FAIL_AFTER: '1', CCARCHIVE_TEST_FAIL_HOW: 'kill' }).signal, 'SIGKILL');
  assert.ok(w.mirrors().includes(S1 + '.gz') && w.mirrors().includes(S1 + '.gz.age'), 'killed between the two: both are there');
  const r = JSON.parse(w.ok('--json').stdout);
  assert.deepEqual([r.setAside, r.repaired], [[], [S1]]);
  assert.ok(!w.mirrors().includes(S1 + '.gz') && w.mirrors().filter((f) => f.endsWith('.gz')).length === 5);
  assert.deepEqual([r.encryption.encrypted, r.encryption.plaintext], [1, 5]);
  assert.ok(opened(w.at(S1 + '.gz.age'), w.id).equals(fs.readFileSync(path.join(w.src, S1))));
  w.ok('--verify', '--deep');
  // The same with no kill, and turned off again: a legal mixture all the way.
  w.grow(S1, turns('s1c', 1));
  w.ok('--encrypt-off');
  w.ok();
  assert.ok(w.mirrors().includes(S1 + '.gz') && !w.mirrors().includes(S1 + '.gz.age'));
  w.ok('--verify');
});

test('a file the index does not vouch for goes to _untrusted/ as it is, encrypted or not', () => {
  const w = world();
  w.setup();
  w.ok();
  const pub = w.manifest().policy.recipients;
  const planted = age.seal(path.join(BIN, 'age'), pub, zlib.gzipSync('{"planted":1}\n'));
  fs.writeFileSync(w.at('-w-a/planted.jsonl.gz.age'), planted);           // anyone with the public key can make one
  fs.writeFileSync(w.at(S2 + '.gz'), zlib.gzipSync('{"second":"copy"}\n'));  // a second, plain spelling of a real one
  const r = w.run('--json');
  assert.equal(r.status, 1);
  const aside = JSON.parse(r.stdout).setAside;
  assert.deepEqual(aside.map((s) => s.rel).sort(), [S2, '-w-a/planted.jsonl']);
  assert.equal(aside.find((s) => s.rel === S2).reason, 'second-copy');
  const un = w.mirrors().filter((f) => f.startsWith('_untrusted/'));
  assert.ok(un.length === 2 && un.some((f) => f.endsWith(S2 + '.gz')) && un.some((f) => f.endsWith('planted.jsonl.gz.age')));
  assert.ok(fs.readFileSync(w.at(un.find((f) => f.endsWith('.age')))).equals(planted), 'moved, not rewritten');
  w.ok('--verify', '--deep');
  assert.match(w.ok('--verify').stdout, /1 file set aside in plaintext/, 'the plain one is still counted as plaintext');
});

test('--rekey keeps the posture and the pending journal', () => {
  const w = world();
  w.setup();
  assert.equal(w.runEnv({ CCARCHIVE_TEST_FAIL_AFTER: '1', CCARCHIVE_TEST_FAIL_HOW: 'kill' }).signal, 'SIGKILL');
  w.ok('--rekey');
  const r = JSON.parse(w.ok('--json').stdout);
  assert.equal(r.repaired.length, 1);
  assert.equal(r.encryption.policy, 'age');
  w.ok('--verify', '--deep');
});

test('6: files iCloud has taken away are never opened, and are counted exactly as in a plain archive', () => {
  const counts = (w) => {
    const sim = { CCARCHIVE_SIMULATE_DATALESS: '11111111' };
    const got = [];
    for (const args of [[], ['--verify'], ['--audit']]) {
      const r = JSON.parse(w.runEnv(sim, '--json', ...args).stdout);
      got.push([r.archived, r.skipped, r.offloaded, r.evicted, r.ok, r.missing, r.mismatch, r.checked, r.unreadable]);
    }
    return got;
  };
  const plain = world(), sealed = world();
  plain.ok();
  sealed.setup();
  sealed.ok();
  // Made unreadable too, so opening one would show as a failure.
  for (const w of [plain, sealed]) for (const f of w.mirrors().filter((x) => x.includes('11111111'))) fs.chmodSync(w.at(f), 0);
  assert.deepEqual(counts(sealed), counts(plain));
  assert.ok(JSON.stringify(counts(sealed)).includes('11111111') || counts(sealed).flat().some((n) => n === 3));
  for (const f of sealed.mirrors()) fs.chmodSync(sealed.at(f), 0o644);
});

// --- converting what is already there ---------------------------------------------------------

function mixed() {                                        // every kind of file, in plaintext, then set up
  const w = world();
  w.ok();
  w.live(NOTE, `${MARK} short\n`);
  w.live(S2, turns('s9', 1));
  fs.writeFileSync(w.at('-w-a/stray.jsonl.gz'), zlib.gzipSync(`${MARK} stray\n`));
  assert.equal(w.run().status, 1);
  w.setup();
  return w;
}
const hashes = (m) => Object.fromEntries(Object.entries(m).filter(([k]) => k !== 'policy').map(([k, e]) => [k, [e.sha256, e.rawBytes, e.archivedAt, e.kind, e.of]]));

test('8: converting is a preview until --apply, covers every area, and converts back to the same files', () => {
  const w = mixed();
  const plainBytes = Object.fromEntries(w.mirrors().map((f) => [f, sha(fs.readFileSync(w.at(f)))]));
  const was = hashes(w.manifest());
  const before = snapshot(w.dest, path.join(w.home, '.claude'));
  const p = w.ok('--encrypt-archive');
  assert.match(p.stdout, /preview: nothing was changed/);
  assert.match(p.stdout, /9 file\(s\)/);
  assert.equal(snapshot(w.dest, path.join(w.home, '.claude')), before);

  const a = w.ok('--encrypt-archive', '--apply');
  assert.match(a.stdout, /9 file\(s\) encrypted/);
  assert.ok(w.mirrors().length === 9 && w.mirrors().every((f) => f.endsWith('.gz.age')), String(w.mirrors()));
  for (const area of ['_versions/', '_anomalies/', '_untrusted/']) assert.ok(w.mirrors().some((f) => f.startsWith(area)), area);
  assertNoPlaintext(w, [w.dest, w.tmp, path.join(w.home, '.claude', 'ccarchive-state')]);
  assert.deepEqual(hashes(w.manifest()), was);
  w.ok('--verify', '--deep');
  const quiet = snapshot(w.dest);
  assert.equal(w.run().status, 1, 'the anomaly is still reported, as it would be in plaintext');
  assert.equal(snapshot(w.dest), quiet, 'the next run finds nothing to do');
  assert.match(w.ok('--encrypt-archive', '--apply').stdout, / 0 file\(s\) encrypted/);

  assert.equal(w.run('--decrypt-archive', '--apply').status, 2, 'not while encryption is on');
  assert.match(w.ok('--encrypt-off').stdout, /turned OFF.*PLAINTEXT/);
  w.ok('--decrypt-archive', '--apply');
  assert.deepEqual(Object.fromEntries(w.mirrors().map((f) => [f, sha(fs.readFileSync(w.at(f)))])), plainBytes, 'byte for byte the files there were');
  assert.deepEqual(hashes(w.manifest()), was);
  w.ok('--verify');
  assert.match(w.run().stderr, /NOT encrypted \(turned off /);
});

test('converting can be stopped at any file and run again: nothing is lost, and every stop is an archive that still opens', () => {
  const w = mixed();
  const want = w.mirrors().map((f) => sha(opened(w.at(f), w.id))).sort();
  const contents = () => [...new Set(w.mirrors().map((f) => sha(opened(w.at(f), w.id))))].sort();
  let stops = 0;
  for (const after of ['1', '3', '2', '1', '2']) {
    const k = w.runEnv({ CCARCHIVE_TEST_FAIL_AFTER: after, CCARCHIVE_TEST_FAIL_HOW: 'kill', CCARCHIVE_CHECKPOINT_EVERY: '2' }, '--encrypt-archive', '--apply');
    if (k.signal === 'SIGKILL') stops++;
    assert.deepEqual(contents(), [...new Set(want)].sort(), `after a stop at ${after}`);
  }
  assert.ok(stops >= 3, `${stops} stops`);
  w.ok('--encrypt-archive', '--apply');
  assert.deepEqual(w.mirrors().map((f) => sha(opened(w.at(f), w.id))).sort(), want);
  assert.ok(w.mirrors().every((f) => f.endsWith('.age')));
  w.ok('--verify', '--deep');
});

test('an ordinary run after a stopped conversion tidies up what it left, and sets nothing aside', () => {
  const w = world();
  w.ok();
  w.setup();
  assert.equal(w.runEnv({ CCARCHIVE_TEST_FAIL_AFTER: '2', CCARCHIVE_TEST_FAIL_HOW: 'kill' }, '--encrypt-archive', '--apply').signal, 'SIGKILL');
  const r = JSON.parse(w.ok('--json').stdout);
  assert.deepEqual([r.setAside, r.archived], [[], 0]);
  assert.equal(w.mirrors().length, 6, String(w.mirrors()));
  w.ok('--verify', '--deep');
});

test('a plain copy is never removed unless it is the recorded file and its encrypted copy has been opened', () => {
  const w = world();
  w.ok();
  w.setup();
  const damaged = w.at(S2 + '.gz');
  const st = fs.statSync(damaged);
  fs.writeFileSync(damaged, zlib.gzipSync('{"changed":"since"}\n'));
  fs.utimesSync(damaged, st.atime, st.mtime);
  const bytes = fs.readFileSync(damaged);
  const r = w.run('--encrypt-archive', '--apply');
  assert.equal(r.status, 1);
  assert.match(r.stdout, new RegExp(`NOT CONVERTED ${S2}: it does not match its signed record`));
  assert.ok(fs.readFileSync(damaged).equals(bytes));
  assert.match(r.stdout, /1 file still PLAINTEXT/);

  // With the identity gone, or an age that writes something that does not open, nothing goes.
  const v = world();
  v.ok();
  v.setup();
  const before = snapshot(v.dest);
  fs.renameSync(v.id, path.join(v.dir, 'away'));
  assert.equal(v.run('--encrypt-archive', '--apply').status, 2);
  fs.renameSync(path.join(v.dir, 'away'), v.id);
  const wrong = path.join(v.dir, 'wrong-age');              // encrypts to somebody else, as many keys as asked
  const other = path.join(v.dir, 'other');
  age.mintIdentity(other);
  const pub = idsOf(other)[0].recipient;
  fs.writeFileSync(wrong, `#!/bin/sh\nexec '${path.join(BIN, 'age')}' -r ${pub} -r ${pub}\n`, { mode: 0o755 });
  const x = v.runEnv({ CCARCHIVE_AGE: wrong }, '--encrypt-archive', '--apply');
  assert.equal(x.status, 1, x.stdout + x.stderr);
  assert.match(x.stdout, / 0 file\(s\) encrypted/);
  assert.equal(snapshot(v.dest), before);
});

test('converting leaves an offloaded file alone and says so, and --materialise takes it', () => {
  const w = world();
  w.ok();
  w.setup();
  const sim = { CCARCHIVE_SIMULATE_DATALESS: '22222222' };
  const r = w.runEnv(sim, '--encrypt-archive', '--apply');
  assert.equal(r.status, 1);
  assert.match(r.stdout, /1 more are in iCloud/);
  assert.ok(w.mirrors().includes(S2 + '.gz'));
  assert.equal(w.runEnv(sim, '--encrypt-archive', '--apply', '--materialise').status, 0);
  assert.ok(w.mirrors().includes(S2 + '.gz.age') && !w.mirrors().includes(S2 + '.gz'));
});

// --- getting it back ----------------------------------------------------------------------------

test('9: the restore drill, with only the break-glass key', () => {
  const w = mixed();
  w.ok('--encrypt-archive', '--apply');
  const want = cc.walkFiles(w.src, []).filter((p) => !p.includes('22222222')).map((p) => [path.relative(w.src, p), sha(fs.readFileSync(p))]).sort();
  fs.rmSync(w.id);
  const back = path.join(w.dir, 'back', 'projects');
  const r = w.runEnv({ CCARCHIVE_IDENTITY: w.spare }, '--restore', '--source', back);
  assert.equal(r.status, 0, r.stdout + r.stderr);
  for (const [rel, h] of want) assert.equal(sha(fs.readFileSync(path.join(back, rel))), h, rel);
  assert.ok(fs.existsSync(path.join(back, '..', 'history.jsonl')));
});

test('9: the commands in HOW-TO-DECRYPT.txt open the archive with no ccarchive at all', () => {
  const w = world();
  w.setup();
  w.ok();
  const copy = path.join(w.dir, 'copy');
  fs.cpSync(w.dest, copy, { recursive: true });
  const text = fs.readFileSync(path.join(copy, 'HOW-TO-DECRYPT.txt'), 'utf8');
  const cmd = /^ {2}(find .*)$/m.exec(text)[1].replace('IDENTITY-FILE', `'${w.spare}'`);
  const r = spawnSync('/bin/sh', ['-c', cmd], { cwd: copy, encoding: 'utf8', env: w.env });
  assert.equal(r.status, 0, r.stderr);
  assert.ok(fs.readFileSync(path.join(copy, S1)).equals(fs.readFileSync(path.join(w.src, S1))));
  assert.ok(fs.existsSync(path.join(copy, SUB)));
});

// --- the readers ----------------------------------------------------------------------------------

const REPO = ['--from-archive', '--fx', 'usd', '--no-billing', '--no-rollup', '-g', 'repo,session'];
const ASKS = [['ccrepo', REPO], ['ccrepo', [...REPO, '--csv']], ['cctranscript', ['--from-archive', '11111111', '--full']], ['cctranscript', ['--from-archive', '--list', '--all']],
  ['cctranscript', ['--from-archive', '--search', 'ask 1', '--all']], ['cctranscript', ['--from-archive', '--json', '22222222']]];

test('3: ccrepo and cctranscript give the same answer, to the byte, over an encrypted archive, with no age on the machine', () => {
  const w = world();
  w.ok();
  const ask = (env) => ASKS.map(([tool, args]) => { const r = w.tool(tool, [...args, '--dest', w.dest], env); return [tool, args.join(' '), r.status, r.stdout, r.stderr]; });
  const plain = ask();
  for (const [tool, args, status, out] of plain) assert.ok(status === 0 && out.length > 50, `${tool} ${args}: ${status}`);
  w.setup();
  w.ok('--encrypt-archive', '--apply');
  assert.deepEqual(ask({ PATH: '/usr/bin:/bin' }), plain);
});

test('a reader with no identity says how many files it could not read, and never just shows fewer', () => {
  const w = world();
  w.setup();
  w.ok();
  fs.renameSync(w.id, path.join(w.dir, 'away'));
  const gap = /3 encrypted archive files could not be read: no identity at .*NOT in this output/;
  const say = (tool, ...args) => w.tool(tool, [...args, '--dest', w.dest]);
  assert.match(say('ccrepo', ...REPO).stdout, gap);
  const csv = say('ccrepo', ...REPO, '--csv');
  assert.match(csv.stderr, gap);
  assert.doesNotMatch(csv.stdout, /could not be read/, 'the CSV itself stays a CSV');
  assert.equal(JSON.parse(say('ccrepo', ...REPO, '--json').stdout).meta.encryptedUnread.locked, 3);
  assert.match(say('cctranscript', '--from-archive', '--search', 'ask', '--all').stderr, /encrypted archive files? could not be read/);
  const one = say('cctranscript', '--from-archive', '11111111');
  assert.equal(one.status, 1);
  assert.match(one.stderr, /no identity at/);
  assert.equal(one.stdout, '');
  // The wrong identity is told apart from none.
  age.mintIdentity(w.id);
  assert.match(say('ccrepo', ...REPO).stdout, /not encrypted to the identity/);
});

test('a session read while its key was away is not remembered as empty once the key is back', () => {
  const w = world();
  w.setup();
  w.ok();
  const ask = () => JSON.parse(w.tool('ccrepo', [...REPO.filter((a) => a !== '--no-rollup'), '--json', '--dest', w.dest]).stdout);
  fs.renameSync(w.id, path.join(w.dir, 'away'));
  const none = ask();
  fs.renameSync(path.join(w.dir, 'away'), w.id);
  const all = ask();
  assert.ok(none.meta.encryptedUnread.locked === 3 && all.meta.encryptedUnread.locked === 0);
  assert.notDeepEqual(all.totals || all.rows, none.totals || none.rows);
  assert.deepEqual(ask().rows, all.rows, 'and from the cache the same');
});

test('11: the man page has an ENCRYPTION section, and --help says how to turn it on', () => {
  assert.match(fs.readFileSync(path.join(__dirname, 'man', 'ccarchive.1'), 'utf8'), /^\.SH ENCRYPTION$/m);
  const w = world();
  assert.match(w.run('--help').stdout, /--encrypt-setup/);
});
