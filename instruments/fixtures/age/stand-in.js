'use strict';
// FOR TESTS ONLY. A stand-in for the `age` and `age-keygen` programs, so that the tests of
// ccarchive's encryption run where they are not installed (CI). The tool never loads it, and
// never makes ciphertext itself. ccage.test.js holds what this makes to the real `age`.
//   node stand-in.js age -r <recipient>...        encrypt standard input
//   node stand-in.js age -d -i <identity file> [file]    decrypt
//   node stand-in.js age-keygen -o <file>         make an identity, never over one that is there
const crypto = require('node:crypto');
const fs = require('node:fs');
const path = require('node:path');
const age = require(path.join(__dirname, '..', '..', 'ccage.js'));

// The test identities: throwaway, and made here from a public phrase, so no key is
// committed in any spelling and none of them protects anything.
const secretFor = (n) => age.bech32Encode('age-secret-key-',
  crypto.createHash('sha256').update(`ccarchive test identity ${n}: public, protects nothing`).digest()).toUpperCase();

const SPKI = Buffer.from('302a300506032b656e032100', 'hex');
const hkdf = (k, s, i) => Buffer.from(crypto.hkdfSync('sha256', k, s, i, 32));
const raw64 = (b) => b.toString('base64').replace(/=+$/, '');
function box(key, nonce, plain) {
  const c = crypto.createCipheriv('chacha20-poly1305', key, nonce, { authTagLength: 16 });
  return Buffer.concat([c.update(plain), c.final(), c.getAuthTag()]);
}
// One age file. The options each make it wrong in one way: `chunks(cut, seal)` gives the
// parts itself, `mac(sum)` changes the header MAC, `body` a stanza's body, and
// `extraStanza` is text put in front of the real ones.
function build(plain, recipients, { chunks, extraStanza = '', mac, body } = {}) {
  const fileKey = crypto.randomBytes(16), salt = crypto.randomBytes(16);
  const stanzas = recipients.map((r) => {
    const raw = age.bech32Decode(r).bytes;
    const eph = crypto.generateKeyPairSync('x25519');
    const share = eph.publicKey.export({ format: 'der', type: 'spki' }).subarray(SPKI.length);
    const to = crypto.createPublicKey({ key: Buffer.concat([SPKI, raw]), format: 'der', type: 'spki' });
    const wrap = hkdf(crypto.diffieHellman({ privateKey: eph.privateKey, publicKey: to }),
      Buffer.concat([share, raw]), 'age-encryption.org/v1/X25519');
    return `-> X25519 ${raw64(share)}\n${body || raw64(box(wrap, Buffer.alloc(12), fileKey))}\n`;
  });
  const head = `age-encryption.org/v1\n${extraStanza}${stanzas.join('')}---`;
  const sum = crypto.createHmac('sha256', hkdf(fileKey, '', 'header')).update(head).digest();
  const key = hkdf(fileKey, salt, 'payload');
  const cut = [];
  for (let i = 0; i === 0 || i < plain.length; i += age.CHUNK) cut.push(plain.subarray(i, i + age.CHUNK));
  const seal = (i, last, p) => { const n = Buffer.alloc(12); n.writeUIntBE(i, 5, 6); n[11] = last ? 1 : 0; return box(key, n, p); };
  const parts = chunks ? chunks(cut, seal) : cut.map((p, i) => seal(i, i === cut.length - 1, p));
  return Buffer.concat([Buffer.from(`${head} ${raw64(mac ? mac(sum) : sum)}\n`), salt, ...parts]);
}

function main([name, ...args]) {
  const after = (f) => args.flatMap((a, i) => (args[i - 1] === f ? [a] : []));
  if (name === 'age-keygen') {
    const raw = crypto.generateKeyPairSync('x25519').privateKey.export({ format: 'der', type: 'pkcs8' }).subarray(-32);
    fs.writeFileSync(after('-o')[0], `# made by a test\n${age.bech32Encode('age-secret-key-', raw).toUpperCase()}\n`, { flag: 'wx', mode: 0o600 });
    return;
  }
  const file = args.length && after('-i').length && args[args.length - 1] !== after('-i')[0] ? args[args.length - 1] : 0;
  const input = fs.readFileSync(file);
  process.stdout.write(args.includes('-d') ? age.decrypt(input, age.loadIdentities(after('-i')[0])) : build(input, after('-r')));
}
if (require.main === module) main(process.argv.slice(2));

module.exports = { secretFor, build, raw64 };
