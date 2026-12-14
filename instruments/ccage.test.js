'use strict';
// ccage: the reader for the archive's encrypted files. Every refusal has a known answer,
// on files the real `age` made (committed, so CI checks the reader with no `age` there)
// and on files built here to be wrong in exactly one way.
const test = require('node:test');
const assert = require('node:assert');
const crypto = require('node:crypto');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const zlib = require('node:zlib');
const { spawnSync } = require('node:child_process');
const age = require('./ccage.js');

// The test identities: throwaway, and made here from a public phrase, so no key is
// committed in any spelling and none of them protects anything.
const secretFor = (n) => age.bech32Encode('age-secret-key-',
  crypto.createHash('sha256').update(`ccarchive test identity ${n}: public, protects nothing`).digest()).toUpperCase();
const ids = (n) => age.parseIdentities(secretFor(n));
const A = ids('A'), B = ids('B'), STRANGER = ids('C');
const stream = (n) => Buffer.concat(Array.from({ length: Math.ceil(n / 32) },
  (_, i) => crypto.createHash('sha256').update(`ccage fixture ${i}`).digest())).subarray(0, n);
const fixture = (name) => fs.readFileSync(path.join(__dirname, 'fixtures', 'age', name));
const ONE = fixture('one.jsonl.gz.age'), TWO = fixture('two-keys-two-chunks.age');
const ONE_TEXT = '{"type":"user","message":{"role":"user","content":"a fixture prompt"}}\n';
const refuses = (code, buf, who = A, re = /./) => assert.throws(() => age.decrypt(buf, who),
  (e) => e instanceof age.AgeError && e.code === code && re.test(e.message), code);

// `age` is not on CI. A test that needs it says so in the run's output; it never passes
// by doing nothing.
const BIN = age.findAge();
const needsAge = { skip: BIN ? false : 'SKIPPED, NOT PASSED: the age program is not installed here (the committed fixtures still check the reader)' };

// For these tests only: an age file put together by hand, so a part can be wrong. The
// tool itself never makes ciphertext. It is checked against the real `age` below.
const hkdf = (k, s, i) => Buffer.from(crypto.hkdfSync('sha256', k, s, i, 32));
const raw64 = (b) => b.toString('base64').replace(/=+$/, '');
function box(key, nonce, plain) {
  const c = crypto.createCipheriv('chacha20-poly1305', key, nonce, { authTagLength: 16 });
  return Buffer.concat([c.update(plain), c.final(), c.getAuthTag()]);
}
function build(plain, who, { chunks, extraStanza = '', mac, body } = {}) {
  const fileKey = crypto.randomBytes(16), salt = crypto.randomBytes(16);
  const eph = crypto.generateKeyPairSync('x25519');
  const share = eph.publicKey.export({ format: 'der', type: 'spki' }).subarray(12);
  const to = crypto.createPublicKey(who[0].key);
  const wrap = hkdf(crypto.diffieHellman({ privateKey: eph.privateKey, publicKey: to }), Buffer.concat([share, who[0].raw]), 'age-encryption.org/v1/X25519');
  const head = `age-encryption.org/v1\n${extraStanza}-> X25519 ${raw64(share)}\n${body || raw64(box(wrap, Buffer.alloc(12), fileKey))}\n---`;
  const sum = crypto.createHmac('sha256', hkdf(fileKey, '', 'header')).update(head).digest();
  const key = hkdf(fileKey, salt, 'payload');
  const cut = [];
  for (let i = 0; i === 0 || i < plain.length; i += age.CHUNK) cut.push(plain.subarray(i, i + age.CHUNK));
  const seal = (i, last, p) => { const n = Buffer.alloc(12); n.writeUIntBE(i, 5, 6); n[11] = last ? 1 : 0; return box(key, n, p); };
  const parts = chunks ? chunks(cut, seal) : cut.map((p, i) => seal(i, i === cut.length - 1, p));
  return Buffer.concat([Buffer.from(`${head} ${raw64(mac ? mac(sum) : sum)}\n`), salt, ...parts]);
}

test('it opens the files the real age made, with any one of the keys they were made for', () => {
  assert.equal(zlib.gunzipSync(age.decrypt(ONE, A)).toString(), ONE_TEXT);
  assert.ok(TWO.length > age.CHUNK, 'the second fixture has more than one part');
  for (const who of [A, B, [...STRANGER, ...B]]) assert.ok(age.decrypt(TWO, who).equals(stream(66000)));
});

test('a key the file was not made for is "no key here", not damage', () => {
  refuses('EAGENOMATCH', ONE, STRANGER);
  refuses('EAGENOMATCH', ONE, B);
  assert.throws(() => age.decrypt(ONE, STRANGER), age.isLocked);
});

test('one changed byte anywhere is refused, and by name of what was changed', () => {
  const head = age.parseHeader(ONE).end;
  for (let i = 0; i < ONE.length; i++) {
    const b = Buffer.from(ONE);
    b[i] ^= 1;
    let code = null;
    try { age.decrypt(b, A); } catch (e) { code = e instanceof age.AgeError ? e.code : `not ours: ${e}`; }
    // In the header, a changed share or wrapped key no longer opens for us, which is the
    // same answer as a file made for somebody else.
    const may = i < head ? ['EAGEHEADER', 'EAGEMAC', 'EAGENOMATCH'] : ['EAGEPAYLOAD'];
    assert.ok(may.includes(code), `byte ${i}: ${code}`);
  }
});

test('the header: altered, unsigned or re-signed with another key', () => {
  const flip = (b, i) => { const c = Buffer.from(b); c[i] ^= 1; return c; };
  refuses('EAGEMAC', build(stream(10), A, { mac: (m) => flip(m, 0) }));
  // Somebody else's stanza, added after the file was made: the MAC no longer covers it.
  const text = ONE.toString('latin1');
  refuses('EAGEMAC', Buffer.from(text.replace('\n---', `\n-> X25519 ${raw64(B[0].raw)}\n${raw64(Buffer.alloc(32))}\n---`), 'latin1'));
  refuses('EAGEHEADER', Buffer.from(text.replace(/\n--- .*\n/, '\n---\n'), 'latin1'));
  refuses('EAGEHEADER', Buffer.from(text.replace('/v1\n', '/v2\n'), 'latin1'));
  refuses('EAGEHEADER', Buffer.from(text.replace('\n', '\r\n'), 'latin1'));
  refuses('EAGEHEADER', ONE.subarray(0, 60));
  refuses('EAGEHEADER', Buffer.alloc(0));
  refuses('EAGEHEADER', zlib.gzipSync(ONE_TEXT));
  refuses('EAGEHEADER', build(stream(10), A, { body: raw64(Buffer.alloc(31)) }));
  refuses('EAGEHEADER', build(stream(10), A, { extraStanza: `-> scrypt ${raw64(Buffer.alloc(16))} 18\n${raw64(Buffer.alloc(32))}\n` }));
  // A kind of recipient this reader does not know, beside ours, is passed over.
  assert.ok(age.decrypt(build(stream(10), A, { extraStanza: '-> other thing\n\n' }), A).equals(stream(10)));
});

test('the contents: cut short, added to, reordered, repeated or wrongly ended', () => {
  const three = stream(2 * age.CHUNK + 100);
  const bad = (chunks, re) => refuses('EAGEPAYLOAD', build(three, A, { chunks }), A, re);
  assert.ok(age.decrypt(build(three, A), A).equals(three), 'the control opens');
  bad((c, s) => [s(0, false, c[0]), s(1, false, c[1])], /cut short after part 2/);                        // last part missing
  bad((c, s) => [s(1, false, c[1]), s(0, false, c[0]), s(2, true, c[2])], /part 1 of 3/);                  // two swapped
  bad((c, s) => [s(0, false, c[0]), s(0, false, c[0]), s(2, true, c[2])], /part 2 of 3/);                  // one repeated
  bad((c, s) => [s(0, false, c[0]), s(2, true, c[2])], /part 2 of 2/);                                     // a middle one dropped
  bad((c, s) => [s(0, false, c[0]), s(1, true, c[1]), s(2, true, c[2])], /part 2 of 3/);                   // the end flag too early
  bad((c, s) => [s(0, false, c[0]), s(1, false, c[1]), s(2, true, c[2]), Buffer.from('x')], /part 3|added/);  // a byte added
  bad((c, s) => [s(0, false, c[0]), s(1, false, c[1]), s(2, true, Buffer.alloc(0))], /empty part/);
  bad(() => [], /missing/);
  refuses('EAGEPAYLOAD', ONE.subarray(0, age.parseHeader(ONE).end + 5));
  for (const cut of [1, 15, 16, 17]) refuses('EAGEPAYLOAD', TWO.subarray(0, TWO.length - cut));
  refuses('EAGEPAYLOAD', Buffer.concat([TWO, Buffer.alloc(40)]));
  refuses('EAGEPAYLOAD', TWO.subarray(0, age.parseHeader(TWO).end + age.NONCE + age.CHUNK + age.TAG), A, /cut short after part 1/);
});

test('sizes on either side of a part boundary, and nothing at all, come back exact', () => {
  for (const n of [0, 1, age.CHUNK - 1, age.CHUNK, age.CHUNK + 1, 2 * age.CHUNK]) {
    assert.ok(age.decrypt(build(stream(n), A), A).equals(stream(n)), `${n} bytes`);
  }
});

test('a bounded look at the head gives only whole, authenticated parts', () => {
  assert.ok(age.decryptPrefix(TWO.subarray(0, TWO.length - 1), A).equals(stream(age.CHUNK)));
  assert.equal(age.decryptPrefix(ONE.subarray(0, ONE.length - 1), A).length, 0);
  const b = Buffer.from(TWO);
  b[b.length - 2000 - 466] ^= 1;
  assert.throws(() => age.decryptPrefix(b, A), (e) => e.code === 'EAGEPAYLOAD');
  assert.throws(() => age.decryptPrefix(TWO.subarray(0, TWO.length - 1), STRANGER), age.isLocked);
});

test('an identity file: what is read, what is refused, and never a word of a key in a message', () => {
  const s = secretFor('A');
  assert.equal(age.parseIdentities(`# made today\n\n${s}\r\n${secretFor('B')}\n`).length, 2);
  const wrong = s.slice(0, -1) + (s.endsWith('Q') ? 'P' : 'Q');
  for (const text of [`# c\n${wrong}\n`, '', '# only a comment\n', `${s}x\n`, A[0].recipient, 'AGE-PLUGIN-X-1QQQ', 'age-encryption.org/v1\n-> scrypt']) {
    assert.throws(() => age.parseIdentities(text, 'F'), (e) => {
      assert.equal(e.code, 'ENOIDENTITY');
      assert.ok(!e.message.includes(s.slice(20, 40)) && !e.message.includes('QQQ'), 'no part of the line is quoted');
      return /^F/.test(e.message);
    });
  }
  assert.throws(() => age.parseIdentities(`# c\n${wrong}\n`, 'F'), /line 2/);
});

test('a recipient is checked for its kind and its checksum', () => {
  const r = A[0].recipient;
  assert.ok(age.isRecipient(r));
  for (const x of [r.toUpperCase(), r.slice(0, -1) + (r.endsWith('q') ? 'p' : 'q'), 'age1', '', null, 'ssh-ed25519 AAAA', secretFor('A')]) assert.ok(!age.isRecipient(x));
});

test('where the identity is looked for', () => {
  const home = os.homedir();
  assert.equal(age.identityPath({}), path.join(home, '.claude', 'ccarchive-identity.txt'));
  assert.equal(age.identityPath({ CCARCHIVE_KEYFILE: '/k/sign.key' }), '/k/ccarchive-identity.txt');
  assert.equal(age.identityPath({ CCARCHIVE_KEYFILE: '/k/sign.key', CCARCHIVE_IDENTITY: '/i/id.txt' }), '/i/id.txt');
  assert.throws(() => age.loadIdentities('/no/such/identity'), (e) => e.code === 'ENOIDENTITY' && /CCARCHIVE_IDENTITY/.test(e.message));
});

test('seal refuses an age that fails or lies, and a recipient that is not one', () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'ccage-'));
  const fake = (body) => { const p = path.join(dir, `age-${Math.random()}`); fs.writeFileSync(p, `#!/bin/sh\n${body}\n`, { mode: 0o755 }); return p; };
  const one = path.join(dir, 'one');
  fs.writeFileSync(one, ONE);
  const writes = (bin, to = [A[0].recipient]) => assert.throws(() => age.seal(bin, to, Buffer.from('hello')), (e) => e instanceof age.AgeError);
  writes(fake('cat >/dev/null; echo broken >&2; exit 1'));
  writes(fake('cat'));                                  // hands the plaintext straight back
  writes(fake(`cat >/dev/null; cat '${one}'`));         // a sound file, of something else
  writes(path.join(dir, 'absent'));
  writes('/bin/cat', ['age1nonsense']);
  writes('/bin/cat', []);
  fs.rmSync(dir, { recursive: true, force: true });
});

test('both ways against the real age, over part boundaries and several keys', needsAge, () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'ccage-'));
  const idFile = path.join(dir, 'id');
  fs.writeFileSync(idFile, secretFor('A') + '\n', { mode: 0o600 });
  for (const n of [0, 1, age.CHUNK - 1, age.CHUNK, age.CHUNK + 1, 3 * age.CHUNK + 7]) {
    const p = crypto.randomBytes(n);
    const sealed = age.seal(BIN, [B[0].recipient, A[0].recipient], p);
    assert.ok(age.decrypt(sealed, A).equals(p) && age.decrypt(sealed, B).equals(p), `${n} bytes, theirs to ours`);
    assert.ok(age.openWithBinary(BIN, idFile, build(p, A)).equals(p), `${n} bytes, the hand-built file opens in age`);
  }
  // Where we refuse, so does age: the refusals above are the format's, not ours alone.
  const three = stream(2 * age.CHUNK + 100);
  for (const b of [build(three, A, { chunks: (c, s) => [s(0, false, c[0]), s(1, false, c[1])] }),
    build(three, A, { chunks: (c, s) => [s(1, false, c[1]), s(0, false, c[0]), s(2, true, c[2])] }),
    build(three, A, { mac: (m) => Buffer.alloc(32) }), Buffer.concat([TWO, Buffer.alloc(40)]), TWO.subarray(0, TWO.length - 1)]) {
    assert.equal(spawnSync(BIN, ['-d', '-i', idFile], { input: b, maxBuffer: 1 << 24 }).status !== 0, true);
    assert.throws(() => age.decrypt(b, A));
  }
  fs.rmSync(dir, { recursive: true, force: true });
});

test('a made identity is private from the start, and one that is there is never written over', needsAge, () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'ccage-'));
  const f = path.join(dir, 'sub', 'id.txt');
  age.mintIdentity(f);
  assert.equal(fs.statSync(f).mode & 0o777, 0o600);
  const was = fs.readFileSync(f);
  assert.equal(age.loadIdentities(f).length, 1);
  assert.throws(() => age.mintIdentity(f), (e) => e.code === 'EAGEWRITE');
  assert.ok(fs.readFileSync(f).equals(was));
  fs.rmSync(dir, { recursive: true, force: true });
});
