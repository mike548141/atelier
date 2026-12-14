'use strict';
/*
 * ccage: the archive's age-encrypted files. Not a tool: ccstore.js and ccarchive
 * load it, and every other reader of the archive goes through ccstore.js.
 *
 * The split is the design's option C' (ccarchive.encryption.design.md, section 5):
 *   READING is done here, in process, with node:crypto and no `age` binary. A whole
 *     archive is swept by one process, and one spawn per file cost 40 times more.
 *   WRITING is done by the `age` binary, always. Nothing in this file makes
 *     ciphertext: a fault in a decrypter fails loudly on the spot, a fault in an
 *     encrypter can write weak files nobody notices for years.
 * So the files are standard age v1 (age-encryption.org/v1), and any `age` or `rage`
 * build opens them with the identity and none of this code.
 *
 * What the reader accepts: the binary format, with X25519 recipients. A passphrase
 * (scrypt), plugin or post-quantum stanza is never opened here; a file that carries
 * one beside an X25519 stanza for our identity is read by that stanza. What it
 * refuses, always by throwing and never by returning what it had so far: a header
 * that is not exactly the format, a header MAC that does not match, a chunk that
 * does not authenticate in its own place, a missing last chunk, anything after it.
 *
 * Identities (private keys) are read from one file, named by $CCARCHIVE_IDENTITY,
 * else beside ccarchive's signing key. No message here ever quotes a line of it.
 */
const { spawnSync } = require('node:child_process');
const crypto = require('node:crypto');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');

const VERSION_LINE = 'age-encryption.org/v1';
const CHUNK = 64 * 1024;
const TAG = 16;
const NONCE = 16;                 // the payload's own nonce, in front of the chunks
const FILE_KEY = 16;
const MAX_HEADER = 1024 * 1024;   // far past any real recipient list; bounds the header scan of a junk file

// One class for everything that can go wrong with an encrypted file, so a reader can
// tell "no key here" from "this file is damaged":
//   ENOIDENTITY   there is no usable identity file on this machine
//   EAGENOMATCH   the file is sound as far as it can be read, and not for this identity
//   EAGEHEADER    the header is not a well-formed age v1 header
//   EAGEMAC       the header was changed after it was written
//   EAGEPAYLOAD   the contents were changed, cut short, reordered or added to
//   EAGEWRITE     the `age` binary is missing or did not produce a sound file
class AgeError extends Error {
  constructor(message, code) { super(message); this.name = 'AgeError'; this.code = code; }
}
const isLocked = (e) => e instanceof AgeError && (e.code === 'ENOIDENTITY' || e.code === 'EAGENOMATCH');

// --- keys: bech32, the spelling of an age recipient and identity ------------------
const B32 = 'qpzry9x8gf2tvdw0s3jn54khce6mua7l';
function polymod(values) {
  let c = 1;
  for (const v of values) {
    const top = c >>> 25;
    c = ((c & 0x1ffffff) << 5) ^ v;
    [0x3b6a57b2, 0x26508e6d, 0x1ea119fa, 0x3d4233dd, 0x2a1462b3].forEach((g, i) => { if ((top >>> i) & 1) c ^= g; });
  }
  return c >>> 0;
}
const hrpExpand = (hrp) => [...[...hrp].map((c) => c.charCodeAt(0) >>> 5), 0, ...[...hrp].map((c) => c.charCodeAt(0) & 31)];
function regroup(values, from, to, pad) {
  const out = [];
  let acc = 0, bits = 0;
  for (const v of values) {
    acc = (acc << from) | v;
    bits += from;
    while (bits >= to) { bits -= to; out.push((acc >>> bits) & ((1 << to) - 1)); }
    acc &= (1 << bits) - 1;
  }
  if (pad) { if (bits) out.push((acc << (to - bits)) & ((1 << to) - 1)); }
  else if (bits >= from || acc !== 0) return null;      // leftover bits that are not zero padding
  return out;
}
// { hrp, bytes }, or null for anything that is not valid bech32 (its checksum catches
// a mistyped character). Upper or lower case, never mixed.
function bech32Decode(text) {
  const s = text.toLowerCase();
  if (text !== s && text !== text.toUpperCase()) return null;
  const cut = s.lastIndexOf('1');
  if (cut < 1 || cut + 7 > s.length) return null;
  const hrp = s.slice(0, cut);
  const data = [...s.slice(cut + 1)].map((c) => B32.indexOf(c));
  if (data.includes(-1) || polymod([...hrpExpand(hrp), ...data]) !== 1) return null;
  const bytes = regroup(data.slice(0, -6), 5, 8, false);
  return bytes && { hrp, bytes: Buffer.from(bytes) };
}
function bech32Encode(hrp, buf) {
  const data = regroup(buf, 8, 5, true);
  const mod = polymod([...hrpExpand(hrp), ...data, 0, 0, 0, 0, 0, 0]) ^ 1;
  for (let i = 0; i < 6; i++) data.push((mod >>> (5 * (5 - i))) & 31);
  return `${hrp}1${data.map((v) => B32[v]).join('')}`;
}

// The DER wrappers node:crypto wants around a raw 32-byte X25519 key.
const PKCS8 = Buffer.from('302e020100300506032b656e04220420', 'hex');
const SPKI = Buffer.from('302a300506032b656e032100', 'hex');
const publicKey = (raw) => crypto.createPublicKey({ key: Buffer.concat([SPKI, raw]), format: 'der', type: 'spki' });

// Is this an X25519 recipient (age1...)? The one kind this archive encrypts to: every
// file has to open in the reader below.
function isRecipient(text) {
  const d = typeof text === 'string' ? bech32Decode(text) : null;
  return !!d && d.hrp === 'age' && d.bytes.length === 32 && text === text.toLowerCase();
}

function identityFrom(line) {
  const d = bech32Decode(line);
  if (!d || d.hrp !== 'age-secret-key-' || d.bytes.length !== 32) return null;
  const key = crypto.createPrivateKey({ key: Buffer.concat([PKCS8, d.bytes]), format: 'der', type: 'pkcs8' });
  const raw = crypto.createPublicKey(key).export({ format: 'der', type: 'spki' }).subarray(SPKI.length);
  return { key, raw, recipient: bech32Encode('age', raw) };
}

// The identities in an identity file's text: one a line, blank lines and # comments
// passed over. A line it cannot use is named by number only, never quoted.
function parseIdentities(text, where = 'the identity file') {
  if (/^(age-encryption\.org\/|-----BEGIN AGE ENCRYPTED FILE)/.test(text)) {
    throw new AgeError(`${where} is itself encrypted with a passphrase, which is not supported here; ` +
      `keep a plain identity file with mode 0600`, 'ENOIDENTITY');
  }
  const out = [];
  text.split('\n').forEach((raw, i) => {
    const line = raw.trim();
    if (!line || line.startsWith('#')) return;
    const id = identityFrom(line);
    if (!id) {
      throw new AgeError(`${where}, line ${i + 1}: not an X25519 age identity (a plugin or post-quantum one is not ` +
        `supported, and a mistyped one fails its checksum)`, 'ENOIDENTITY');
    }
    out.push(id);
  });
  if (!out.length) throw new AgeError(`${where} holds no identity`, 'ENOIDENTITY');
  return out;
}

// Where the identity lives: $CCARCHIVE_IDENTITY, else beside ccarchive's signing key
// (which $CCARCHIVE_KEYFILE can move). One rule, read by the writer and every reader.
const IDENTITY_NAME = 'ccarchive-identity.txt';
function identityPath(env = process.env) {
  if (env.CCARCHIVE_IDENTITY) return path.resolve(env.CCARCHIVE_IDENTITY);
  return path.join(env.CCARCHIVE_KEYFILE ? path.dirname(path.resolve(env.CCARCHIVE_KEYFILE))
    : path.join(os.homedir(), '.claude'), IDENTITY_NAME);
}
// Read once per process and file, and only when an encrypted file is met.
const loaded = new Map();
function loadIdentities(file = identityPath()) {
  if (loaded.has(file)) return loaded.get(file);
  let text;
  try { text = fs.readFileSync(file, 'utf8'); } catch (e) {
    throw new AgeError(e.code === 'ENOENT'
      ? `no identity at ${file} (name it with $CCARCHIVE_IDENTITY)`
      : `the identity at ${file} could not be read (${e.code || 'error'})`, 'ENOIDENTITY');
  }
  const ids = parseIdentities(text, file);
  loaded.set(file, ids);
  return ids;
}

// --- the header -------------------------------------------------------------------
// Unpadded, canonical base64, or null: a second spelling of the same bytes is refused.
function b64(text) {
  if (!/^[A-Za-z0-9+/]*$/.test(text)) return null;
  const buf = Buffer.from(text, 'base64');
  return buf.toString('base64').replace(/=+$/, '') === text ? buf : null;
}
const badHeader = (why) => new AgeError(`not a sound age file: ${why}`, 'EAGEHEADER');

// { stanzas: [{ type, args, body }], mac, signed, end }: `signed` is the exact bytes
// the MAC covers and `end` where the payload begins. The MAC is NOT yet checked here
// (that needs the file key), so nothing from this is trusted until unwrap() returns.
function parseHeader(buf) {
  let at = 0;
  const line = () => {
    const nl = buf.indexOf(0x0a, at);
    if (nl < 0 || nl > MAX_HEADER) throw badHeader('its header has no end');
    const s = buf.toString('latin1', at, nl);
    at = nl + 1;
    return s;
  };
  if (line() !== VERSION_LINE) throw badHeader('it does not begin with the age v1 line');
  const stanzas = [];
  for (;;) {
    const start = at;
    const l = line();
    if (l.startsWith('---')) {
      const mac = l.startsWith('--- ') ? b64(l.slice(4)) : null;
      if (!mac || mac.length !== 32) throw badHeader('its header MAC line is malformed');
      if (!stanzas.length) throw badHeader('it names no recipient');
      return { stanzas, mac, signed: buf.subarray(0, start + 3), end: at };
    }
    const args = l.startsWith('-> ') ? l.slice(3).split(' ') : [];
    if (!args.length || !args.every((a) => /^[\x21-\x7e]+$/.test(a))) throw badHeader('a recipient line is malformed');
    const parts = [];
    for (;;) {                                  // full 64-character lines, then one shorter (perhaps empty)
      const b = line();
      const bytes = b.length <= 64 ? b64(b) : null;
      if (!bytes) throw badHeader('a recipient body is malformed');
      parts.push(bytes);
      if (b.length < 64) break;
    }
    stanzas.push({ type: args[0], args: args.slice(1), body: Buffer.concat(parts) });
  }
}

const hkdf = (key, salt, info) => Buffer.from(crypto.hkdfSync('sha256', key, salt, info, 32));
// One ChaCha20-Poly1305 open, or null when it does not authenticate.
function open(key, nonce, sealed) {
  const d = crypto.createDecipheriv('chacha20-poly1305', key, nonce, { authTagLength: TAG });
  d.setAuthTag(sealed.subarray(sealed.length - TAG));
  const plain = d.update(sealed.subarray(0, sealed.length - TAG));
  try { d.final(); } catch { return null; }
  return plain;
}

// The file key, found by trying each identity on each X25519 stanza, and proved by the
// header MAC: a header altered in any byte stops here.
function unwrap(header, identities) {
  if (header.stanzas.length > 1 && header.stanzas.some((s) => s.type === 'scrypt')) {
    throw badHeader('a passphrase stanza sits beside another recipient');
  }
  const mine = header.stanzas.filter((s) => s.type === 'X25519').map((s) => {
    const share = s.args.length === 1 ? b64(s.args[0]) : null;
    if (!share || share.length !== 32 || s.body.length !== FILE_KEY + TAG) throw badHeader('an X25519 stanza is malformed');
    return { share, body: s.body };
  });
  for (const { share, body } of mine) {
    for (const id of identities) {
      let secret;
      try { secret = crypto.diffieHellman({ privateKey: id.key, publicKey: publicKey(share) }); }
      catch { throw badHeader('an X25519 share is not a usable point'); }
      if (secret.every((b) => b === 0)) throw badHeader('an X25519 share is not a usable point');
      const fileKey = open(hkdf(secret, Buffer.concat([share, id.raw]), 'age-encryption.org/v1/X25519'), Buffer.alloc(12), body);
      if (!fileKey) continue;
      const mac = crypto.createHmac('sha256', hkdf(fileKey, '', 'header')).update(header.signed).digest();
      if (!crypto.timingSafeEqual(mac, header.mac)) {
        throw new AgeError('the encrypted file\'s header was altered (its MAC does not match)', 'EAGEMAC');
      }
      return fileKey;
    }
  }
  throw new AgeError('the file is not encrypted to the identity on this machine', 'EAGENOMATCH');
}

// --- the payload ------------------------------------------------------------------
// Chunks of 64 KiB, each sealed under a nonce made of its number and a last-chunk flag,
// so a chunk moved, dropped, repeated or added does not open in the place it is in.
const badPayload = (why) => new AgeError(`the encrypted contents are damaged: ${why}`, 'EAGEPAYLOAD');
function chunkNonce(i, last) {
  const n = Buffer.alloc(12);
  n.writeUIntBE(i, 5, 6);
  n[11] = last ? 1 : 0;
  return n;
}
function payloadKey(buf, header, identities) {
  const fileKey = unwrap(header, identities);
  if (buf.length < header.end + NONCE) throw badPayload('it ends before the contents begin');
  return hkdf(fileKey, buf.subarray(header.end, header.end + NONCE), 'payload');
}

// The whole plaintext of one encrypted file's bytes. Every chunk is authenticated, and
// the last one is proved to be the last, before anything is returned.
function decrypt(buf, identities) {
  const header = parseHeader(buf);
  const key = payloadKey(buf, header, identities);
  const body = buf.subarray(header.end + NONCE);
  const count = Math.ceil(body.length / (CHUNK + TAG));
  if (count === 0) throw badPayload('its last part is missing');
  const out = [];
  for (let i = 0; i < count; i++) {
    const sealed = body.subarray(i * (CHUNK + TAG), (i + 1) * (CHUNK + TAG));
    const last = i === count - 1;
    if (sealed.length < TAG) throw badPayload('it is cut short, or something was added to its end');
    const plain = open(key, chunkNonce(i, last), sealed);
    if (!plain) {
      throw badPayload(last && open(key, chunkNonce(i, false), sealed)
        ? `it is cut short after part ${i + 1}: the last part is missing`
        : `part ${i + 1} of ${count} does not authenticate`);
    }
    if (last && i > 0 && plain.length === 0) throw badPayload('it ends in an empty part');
    out.push(plain);
  }
  return Buffer.concat(out);
}

// The plaintext of the whole chunks in `prefix`, the first bytes of a LONGER file. Each
// chunk is authenticated in its place, so what comes back is genuine; what it cannot
// tell is whether the rest of the file is there. For a bounded look at the head only.
function decryptPrefix(prefix, identities) {
  const header = parseHeader(prefix);
  const key = payloadKey(prefix, header, identities);
  const body = prefix.subarray(header.end + NONCE);
  const out = [];
  for (let i = 0; (i + 1) * (CHUNK + TAG) <= body.length; i++) {
    const plain = open(key, chunkNonce(i, false), body.subarray(i * (CHUNK + TAG), (i + 1) * (CHUNK + TAG)));
    if (!plain) throw badPayload(`part ${i + 1} does not authenticate`);
    out.push(plain);
  }
  return Buffer.concat(out);
}

// --- writing, by the `age` binary ---------------------------------------------------
// A scheduled job's PATH does not hold the folders a person's shell does, so the binary
// is looked for where it was found at set-up, then on PATH, then in the usual places.
function findAge(hint, name = 'age') {
  const dirs = [...(process.env.PATH || '').split(path.delimiter), path.join(os.homedir(), '.local', 'bin'),
    '/opt/homebrew/bin', '/usr/local/bin', '/usr/bin'];
  const asked = name === 'age' ? [process.env.CCARCHIVE_AGE, hint] : [hint];
  for (const p of [...asked, ...dirs.filter(Boolean).map((d) => path.join(d, name))]) {
    if (!p || !path.isAbsolute(p)) continue;
    try { fs.accessSync(p, fs.constants.X_OK); if (fs.statSync(p).isFile()) return p; } catch {}
  }
  return null;
}

// Encrypt bytes to the recipients. They go through pipes: no plaintext touches a disk
// and no secret is involved. What comes back is checked as far as it can be without a
// key: one stanza per recipient, and exactly the length this plaintext must have.
function seal(ageBin, recipients, plain) {
  if (!recipients.length || !recipients.every(isRecipient)) throw new AgeError('no valid recipient to encrypt to', 'EAGEWRITE');
  const r = spawnSync(ageBin, recipients.flatMap((x) => ['-r', x]),
    { input: plain, maxBuffer: plain.length * 2 + MAX_HEADER, stdio: ['pipe', 'pipe', 'pipe'] });
  if (r.error || r.status !== 0) {
    const why = r.error ? r.error.code || r.error.message : `exit ${r.status}: ${String(r.stderr).trim().split('\n')[0]}`;
    throw new AgeError(`${ageBin} could not encrypt (${why})`, 'EAGEWRITE');
  }
  const header = parseHeader(r.stdout);
  const want = header.end + NONCE + plain.length + TAG * Math.max(1, Math.ceil(plain.length / CHUNK));
  if (header.stanzas.filter((s) => s.type === 'X25519').length !== recipients.length || r.stdout.length !== want) {
    throw new AgeError(`${ageBin} produced a file that is not the one asked for (${r.stdout.length} bytes, ${want} expected)`, 'EAGEWRITE');
  }
  return r.stdout;
}

// Make a new identity file. age-keygen writes it itself, mode 0600, and refuses to write
// over one that is there, so the key is never in an argument, a pipe or any output.
function mintIdentity(file) {
  const keygen = findAge(null, 'age-keygen');
  if (!keygen) throw new AgeError('age-keygen was not found, so no identity could be made. Install age (https://age-encryption.org). Nothing was changed', 'EAGEWRITE');
  fs.mkdirSync(path.dirname(file), { recursive: true });
  const r = spawnSync(keygen, ['-o', file], { stdio: 'ignore' });
  if (r.error || r.status !== 0) throw new AgeError(`age-keygen could not make an identity at ${file} (${r.error ? r.error.code : `exit ${r.status}`})`, 'EAGEWRITE');
  fs.chmodSync(file, 0o600);
}
// The same file opened by the `age` binary, or null: the second opinion --encrypt-setup
// asks for, so the archive is known to open without this reader.
function openWithBinary(ageBin, identityFile, sealed) {
  const r = spawnSync(ageBin, ['-d', '-i', identityFile], { input: sealed, maxBuffer: sealed.length + MAX_HEADER, stdio: ['pipe', 'pipe', 'pipe'] });
  return r.error || r.status !== 0 ? null : r.stdout;
}

module.exports = {
  AgeError, isLocked, isRecipient, parseIdentities, identityPath, loadIdentities,
  parseHeader, decrypt, decryptPrefix, findAge, seal, mintIdentity, openWithBinary, bech32Encode, bech32Decode, CHUNK, TAG, NONCE,
};
