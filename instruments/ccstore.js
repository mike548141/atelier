'use strict';
/*
 * ccstore: where Claude Code keeps its session logs, and whether a file there
 * can be read without a download. Not a tool: the Node instruments load it.
 *
 * It holds one copy of each rule the tools that read the logs used to hold
 * apiece (boards 490/070 and 490/030): the config folder, the name of a project's
 * folder, whether a logged directory may name that folder, where the ccarchive
 * mirror is, the iCloud "not on this disk" test, and what is read from inside a
 * log: its records, a record's text, its first working directory, a session's
 * subagent logs, the one copy of a message written on several lines, and the
 * archive as the place a pruned session is found, and how an archived file is
 * opened, encrypted or not (ccage.js has the decrypting). A format change in Claude
 * Code's logs is fixed here, once. The two Python callers read the same facts
 * through ccstore.py, held to the same fixtures (fixtures/store/).
 */
const { execFileSync } = require('node:child_process');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const readline = require('node:readline');
const zlib = require('node:zlib');
const age = require(path.join(__dirname, 'ccage.js'));

// Claude Code's own folder: $CLAUDE_CONFIG_DIR, else ~/.claude. A store moved by
// that variable is the store, so every reader follows it. The instruments' own
// files under ~/.claude (a price table, a signing key) are not Claude Code's and
// stay where they are.
function configDir(env = process.env) {
  const v = env.CLAUDE_CONFIG_DIR;
  return v ? path.resolve(v.replace(/^~(?=$|\/)/, os.homedir())) : path.join(os.homedir(), '.claude');
}
function projectsDir(env) { return path.join(configDir(env), 'projects'); }
// Its registry of running sessions, one record per process (cclive reads it).
function sessionsDir(env) { return path.join(configDir(env), 'sessions'); }

// Claude Code names a project folder after the session's cwd, with every
// character outside [A-Za-z0-9] replaced by '-': one dash each, so `/.pets` is
// `--pets`. Several paths share a name, so it cannot be turned back.
function encodeProjectDir(cwd) { return String(cwd).replace(/[^A-Za-z0-9]/g, '-'); }

// A logged cwd names this folder's repo only when it encodes to the folder's own
// name. A transcript copied in from a checkout that was since renamed or moved
// still carries the old cwd, and must not label the folder with the old name.
function cwdLabelFor(encoded, cwd) {
  return cwd && encodeProjectDir(cwd) === encoded ? path.basename(cwd) : null;
}

// Where the ccarchive mirror lives: the caller's own flag, then $CCARCHIVE_DEST,
// then iCloud Drive. Worked out at run time: a home path written here would be
// personal data in a public repo (ADR 0005/0006).
function defaultArchiveDest(home) {
  return path.join(home, 'Library', 'Mobile Documents', 'com~apple~CloudDocs', 'cc-transcripts');
}
function archiveRoot(flag) { return flag || process.env.CCARCHIVE_DEST || defaultArchiveDest(os.homedir()); }

// --- an archived file: <name>.gz, or <name>.gz.age when the archive is encrypted ------
// The one place the two spellings are known. An archive may hold both at once: turning
// encryption on changes what is written from then on, and older files stay as they are
// until `ccarchive --encrypt-archive` is run.
const MIRROR = { plain: '.gz', encrypted: '.gz.age' };
function mirrorSuffix(name) {
  return name.endsWith(MIRROR.encrypted) ? MIRROR.encrypted : name.endsWith(MIRROR.plain) ? MIRROR.plain : '';
}
const isMirror = (name) => mirrorSuffix(name) !== '';
const isEncrypted = (name) => mirrorSuffix(name) === MIRROR.encrypted;
const stripMirror = (name) => name.slice(0, name.length - mirrorSuffix(name).length);

// Names from one folder, with a file present in both spellings listed once. That is the
// moment between writing one and removing the other; the newer is the current one, and
// with equal times the bytes are the same, so the one that needs no key is kept.
function oneMirrorEach(dir, names) {
  const have = new Set(names);
  const time = (n) => { try { return fs.statSync(path.join(dir, n)).mtimeMs; } catch { return -1; } };
  return names.filter((n) => {
    const s = mirrorSuffix(n);
    const other = s && stripMirror(n) + (s === MIRROR.plain ? MIRROR.encrypted : MIRROR.plain);
    if (!other || !have.has(other)) return true;
    const a = time(n), b = time(other);
    return a === b ? s === MIRROR.plain : a > b;
  });
}

// Encrypted files this process tried to open and could not, by why. A reader that swallows
// the failure (most do: one bad file must not end a sweep) would otherwise report fewer
// sessions and say nothing, so every reader of the archive prints encryptedGap() at its end.
const unopened = new Map();
function openAge(file, read) {
  try {
    const out = read(age.loadIdentities());
    unopened.delete(file);
    return out;
  } catch (e) {
    if (e instanceof age.AgeError) unopened.set(file, e);
    throw e;
  }
}
// { locked, damaged, why } for this process so far: locked is no identity, or not this one.
function encryptedUnread() {
  const errors = [...unopened.values()];
  const locked = errors.filter(age.isLocked);
  return { locked: locked.length, damaged: errors.length - locked.length, why: (locked[0] || errors[0] || { message: null }).message };
}
// One line saying so, or null when every encrypted file met was read.
function encryptedGap() {
  const { locked, damaged, why } = encryptedUnread();
  if (!locked && !damaged) return null;
  const files = (n) => `${n} encrypted archive file${n === 1 ? '' : 's'}`;
  return [locked && `${files(locked)} could not be read: ${why}`,
    damaged && `${files(damaged)} would not decrypt (damaged; ccarchive --verify names ${damaged === 1 ? 'it' : 'them'})`]
    .filter(Boolean).join('; ') + '. What they hold is NOT in this output.';
}

// An archived file's gzip bytes, decrypted when it is encrypted. Whole or not at all.
function mirrorGzip(file) {
  const raw = fs.readFileSync(file);
  return isEncrypted(file) ? openAge(file, (ids) => age.decrypt(raw, ids)) : raw;
}

// --- records ---------------------------------------------------------------
// A log is JSON lines, one record each. Claude Code adds record kinds without
// notice, a live session's last line may be torn, and a line that is not an
// object is no record. Every reader takes records through this one tolerant read
// and ignores what it does not know.
function parseRecord(line) {
  if (!line) return null;
  try {
    const o = JSON.parse(line);
    return o !== null && typeof o === 'object' && !Array.isArray(o) ? o : null;
  } catch { return null; }
}

// The text of a message.content, which is a string or an array of typed blocks:
// the text blocks, joined by newlines. A block without a string `text` adds an
// empty one, so the same bytes read the same in ccstore.py.
function extractText(content) {
  if (typeof content === 'string') return content;
  if (!Array.isArray(content)) return '';
  return content.filter((b) => b && b.type === 'text').map((b) => (typeof b.text === 'string' ? b.text : '')).join('\n');
}

function messageKey(o) {
  const mid = o && o.message && o.message.id;
  return mid ? mid + '|' + (o.requestId || '') : null;
}
// One message, several lines. Claude Code writes the same message (the same
// message.id and requestId) on more than one line of a log, and a tool that adds
// up tokens or cost must count it once. messageKey is that identity, null for a
// record with no message id (kept as it is). keepRicher keeps, for one key, the
// copy with the most tokens: the one with the most tokens wins
// (max-total-wins). Claude Code re-emits the same (message.id, requestId) on more
// than one JSONL line — a streaming/replay artefact — and the copies can differ:
// an earlier line carries the complete usage, a trailing line carries partial or
// zeroed counts. Last-wins takes that trailing line and undercounts; first-wins
// undercounts the other way (~4% on partial-first streams). The complete line is
// always the max, so max-total-wins recovers it in both directions — and matches
// ccusage exactly (measured $0.00 per-model on the static matched set; last-wins
// left sonnet-5 short by ~1.5% via zero/partial-tail duplicate lines). For the
// ordinary single-copy or ascending-stream case the final line already *is* the
// max, so this is identical to last-wins there. Mutates `map`; returns nothing.
function keepRicher(map, key, e) {
  const prev = map.get(key);
  if (!prev || (e.total || 0) > (prev.total || 0)) map.set(key, e);
}

// A log's full text, an archived one decrypted and gunzipped.
function readLogText(file) {
  return (isMirror(file) ? zlib.gunzipSync(mirrorGzip(file)) : fs.readFileSync(file)).toString('utf8');
}

// --- the head and the tail of a log -----------------------------------------
// The one head-read size: the cwd read's bound, the least compressed prefix
// gunzipHead ever reads, and the first-prompt search's bound (a smaller `want`
// would not make the read cheaper, so the three are the same number by
// construction rather than by a comment saying they agree).
const HEAD_BYTES = 65536;
const SEALED_HEAD = 4096;      // room for an encrypted file's own header, before its first part

// The first `want` bytes of a .gz's decompressed text (fewer if the log is
// shorter), without gunzipping the whole mirror: read a prefix of the
// compressed bytes and inflate with Z_SYNC_FLUSH, which yields what the prefix
// holds instead of failing on a cut stream. If the prefix gave too little,
// double it. Once the prefix IS the whole file, use the plain strict gunzip so
// a genuinely truncated or corrupt mirror still throws, as it always did.
//
// WHAT A PREFIX READ DOES NOT VERIFY (160/680, FP1). gzip checks its data only
// in the trailer, and a prefix read never reaches the trailer. So bytes taken
// from a prefix are UNVERIFIED: a damaged mirror whose damage still decodes
// yields wrong or partial text here where the whole-file read refuses. Integrity
// is `ccarchive --verify`'s job, not this read's.
//
// An encrypted mirror is read the same way: the prefix's whole 64 KiB parts are decrypted,
// each authenticated in its place, so a byte changed there is refused; that the rest of the
// file is there is what only the whole read shows.
//
// Returns { buf, whole }: `whole` is true when `buf` is the strict, verified
// inflate of the entire file, so a caller holding it has no reason to read the
// file a second time.
function gunzipHeadEx(file, want) {
  const sealed = isEncrypted(file);
  const plainOf = (bytes, whole) => (sealed
    ? openAge(file, (ids) => (whole ? age.decrypt : age.decryptPrefix)(bytes, ids)) : bytes);
  const fd = fs.openSync(file, 'r');
  try {
    const size = fs.fstatSync(fd).size;
    // An encrypted prefix is of use only once it holds a whole part, past its header.
    let take = Math.max(want, HEAD_BYTES) + (sealed ? SEALED_HEAD : 0);
    for (;;) {
      if (take >= size) {
        const all = Buffer.alloc(size);
        fs.readSync(fd, all, 0, size, 0);
        return { buf: zlib.gunzipSync(plainOf(all, true)), whole: true };
      }
      const buf = Buffer.alloc(take);
      const n = fs.readSync(fd, buf, 0, take, 0);
      const part = zlib.gunzipSync(plainOf(buf.subarray(0, n), false), { finishFlush: zlib.constants.Z_SYNC_FLUSH });
      if (part.length >= want) return { buf: part, whole: false };
      take *= 2;
    }
  } finally { fs.closeSync(fd); }
}
function gunzipHead(file, want) { return gunzipHeadEx(file, want).buf; }

// The whole lines of a log's first `bytes` (an archived one through gunzipHead),
// or null when it cannot be read. When the log is longer than that the last
// line is cut and is dropped, so every line returned is whole.
function headLines(file, bytes = HEAD_BYTES) {
  let buf, whole;
  try {
    if (isMirror(file)) {
      ({ buf, whole } = gunzipHeadEx(file, bytes));
    } else {
      const fd = fs.openSync(file, 'r');
      try {
        const b = Buffer.alloc(bytes);
        const n = fs.readSync(fd, b, 0, bytes, 0);
        buf = b.subarray(0, n);
        whole = n < bytes;
      } finally { fs.closeSync(fd); }
    }
  } catch { return null; }
  whole = whole && buf.length <= bytes;
  const lines = buf.toString('utf8', 0, bytes).split('\n');
  if (!whole) lines.pop();                         // cut mid-line
  else if (lines[lines.length - 1] === '') lines.pop();   // the file's own last newline
  return lines;
}

// The first record of a log that names a working directory: { cwd, gitBranch }
// or null. Claude Code's folder names dash-mangle every separator alike and cannot
// be reversed, so the real directory (and hence a repo's name) is recovered from
// inside the log. A record that is not an object, or names no directory, is passed.
function firstCwdRecord(file) {
  const lines = headLines(file);
  if (!lines) return null;
  for (const l of lines) {
    if (!l.includes('"cwd"')) continue;
    const o = parseRecord(l);
    if (o && typeof o.cwd === 'string' && o.cwd) return { cwd: o.cwd, gitBranch: typeof o.gitBranch === 'string' ? o.gitBranch : null };
  }
  return null;
}
function cwdFromLog(file) { const r = firstCwdRecord(file); return r ? r.cwd : null; }

// The whole lines of a log's last `bytes`, oldest first, or null when it cannot be
// read. The first line of a cut tail is torn and is dropped. A live session's
// newest facts (its last directory, branch, title) are in the tail.
function tailLines(file, bytes) {
  let size;
  try { size = fs.statSync(file).size; } catch { return null; }
  const start = Math.max(0, size - bytes);
  let text;
  try {
    const fd = fs.openSync(file, 'r');
    try {
      const b = Buffer.alloc(Math.min(size, bytes));
      const n = fs.readSync(fd, b, 0, b.length, start);
      text = b.toString('utf8', 0, n);
    } finally { fs.closeSync(fd); }
  } catch { return null; }
  const lines = text.split('\n');
  if (start > 0) lines.shift();
  return lines;
}

// The folders ccarchive keeps at the archive's root that are not a project's:
// its history, files it set aside, and the copies it keeps beside a mirror. A
// project's folder always begins with '-', so none can collide with one. Every
// reader of the mirror skips them, and ccarchive takes its own names from here.
const ARCHIVE_FOLDERS = { external: '_external', untrusted: '_untrusted', anomalies: '_anomalies', versions: '_versions' };
const ARCHIVE_RESERVED = Object.values(ARCHIVE_FOLDERS);

// --- finding a session's own log --------------------------------------------
// A session's log by id, or by an id's first characters with { prefix: true }:
// the live store first (a session that moved into a worktree still logs under the
// folder it began in, so every folder is looked in), then the ccarchive mirror
// (<archive>/<folder>/<id>.jsonl.gz, or .jsonl.gz.age) when Claude Code has pruned it. { live: false }
// or { archive: false } leaves one out; { dest } names the archive. With several
// matches the newest by mtime wins. Metadata only: a mirror iCloud has evicted is
// found but not fetched; reading it does that, which is for the caller to choose.
//   { file, folder, archived } or null
function findSessionLog(id, opts = {}) {
  const want = String(id || '');
  if (!want || /[\\/]/.test(want) || want.startsWith('.')) return null;
  const places = [];
  if (opts.live !== false) places.push({ root: projectsDir(), exts: ['.jsonl'], archived: false });
  if (opts.archive !== false) {
    places.push({ root: archiveRoot(opts.dest), exts: Object.values(MIRROR).map((x) => '.jsonl' + x), archived: true });
  }
  for (const { root, exts, archived } of places) {
    let folders;
    try { folders = fs.readdirSync(root); } catch { continue; }
    let best = null;
    for (const folder of folders) {
      if (archived && ARCHIVE_RESERVED.includes(folder)) continue;
      let names = exts.map((x) => want + x);
      if (opts.prefix) {
        try { names = fs.readdirSync(path.join(root, folder)).filter((n) => n.startsWith(want) && exts.some((x) => n.endsWith(x))); } catch { continue; }
      }
      for (const name of names) {
        const file = path.join(root, folder, name);
        let st;
        try { st = fs.statSync(file); } catch { continue; }
        if (st.isFile() && (!best || st.mtimeMs > best.mtimeMs)) best = { file, folder, archived, mtimeMs: st.mtimeMs };
      }
    }
    if (best) return { file: best.file, folder: best.folder, archived };
  }
  return null;
}

// A log's lines as a readline interface, an archived .gz gunzipped as it streams.
// A log that cannot be read, or a mirror that is damaged, ends the iteration with
// an error rather than hanging. An encrypted mirror is decrypted whole first: none of
// its lines is handed on until every part of it has authenticated.
function lineReader(file) {
  if (isEncrypted(file)) {
    const gunzip = zlib.createGunzip();
    try { gunzip.end(mirrorGzip(file)); } catch (e) { process.nextTick(() => gunzip.destroy(e)); }
    return readline.createInterface({ input: gunzip, crlfDelay: Infinity });
  }
  const raw = fs.createReadStream(file);
  if (!isMirror(file)) return readline.createInterface({ input: raw, crlfDelay: Infinity });
  const gz = zlib.createGunzip();
  raw.on('error', (e) => gz.destroy(e));
  raw.pipe(gz);
  return readline.createInterface({ input: gz, crlfDelay: Infinity });
}

// --- a session's subagent logs -------------------------------------------------
// The harness writes one log per agent that actually RAN, beside the session's own:
// <session-uuid>/subagents/agent-<id>.jsonl next to <session-uuid>.jsonl, with an
// agent-<id>.meta.json sidecar (description, model). ccarchive mirrors every .jsonl
// at the same relative path, gzipped, so this reads a mirror as it reads the live
// store (the sidecar is mirrored as .meta.json.gz; encrypted, each has .age after it). Other entries (a model-calls/
// folder, a stray file) are not logs.
const AGENT_LOG = /^agent-(.+)\.jsonl$/;
function sessionStem(file) { return stripMirror(path.basename(file)).replace(/\.jsonl$/, ''); }
function subagentDir(file) { return path.join(path.dirname(file), sessionStem(file), 'subagents'); }

// The agent logs of the session whose own log is `file`, sorted by name:
//   null                                 no subagents folder (the session ran none, or the store never kept them)
//   { dir, logs: [{ id, name, file }], unreadable }   unreadable: the folder is there and cannot be read
// Names only: no log is opened, so an iCloud-evicted mirror is not fetched back.
function subagentLogs(file) {
  const dir = subagentDir(file);
  let names;
  try { names = fs.readdirSync(dir); } catch (e) {
    return e && (e.code === 'ENOENT' || e.code === 'ENOTDIR') ? null : { dir, logs: [], unreadable: true };
  }
  const logs = [];
  for (const name of oneMirrorEach(dir, names.sort())) {
    const m = AGENT_LOG.exec(stripMirror(name));
    if (m) logs.push({ id: m[1], name, file: path.join(dir, name) });
  }
  return { dir, logs, unreadable: false };
}

// One agent's sidecar, or {} when it is missing or unreadable. An archive that is part
// encrypted can hold a log in one spelling and its sidecar in the other.
function subagentMeta(log) {
  const base = stripMirror(log.file).replace(/\.jsonl$/, '.meta.json');
  for (const ext of isMirror(log.file) ? Object.values(MIRROR) : ['']) {
    try { return JSON.parse(readLogText(base + ext)) || {}; } catch {}
  }
  return {};
}

// --- iCloud dataless-file awareness --------------------------------------
// iCloud Drive's "Optimise Mac Storage" evicts the local bytes of files it
// judges unused, leaving a *dataless* placeholder: the content still lives in
// the cloud and faults back on the next read, but no bytes sit on disk. The
// archive dest defaults to iCloud Drive, so its .gz files are prime eviction
// targets. Reading one re-downloads it — fine for a deliberate restore, ruinous
// for a whole-archive --verify that would drag the entire history back onto disk
// and defeat the point of eviction.
//
// macOS records eviction as the SF_DATALESS bit in st_flags. Node's fs.Stats
// does NOT expose st_flags (no `flags` field, even with { bigint: true } —
// checked on Node 24), and process.binding is off-limits, so the only
// stdlib-clean signal is to shell out to BSD `stat -f %f`, which prints st_flags
// as a decimal. `stat` reads metadata only — it does NOT fault an evicted file
// back (verified read-only against a genuinely dataless iCloud file: repeated
// stat left it dataless). fs.statSync, used elsewhere only for mtime, is
// likewise non-faulting — so the incremental archive freshness check and the
// manifest write never re-download an evicted mirror.
const SF_DATALESS = 0x40000000;

// Pure: does a st_flags value carry the dataless bit? Unit-tested against the
// real observed value on an evicted iCloud file (0x40000060 = SF_DATALESS +
// UF_COMPRESSED; UF_COMPRESSED alone does NOT mean evicted).
function isDatalessFlags(flags) {
  return Number.isFinite(flags) && (flags & SF_DATALESS) !== 0;
}

// Read a path's BSD st_flags via `stat -f %f`. Returns null when the signal is
// simply unavailable — non-Darwin, no `stat`, a failed call, or an unparseable
// value — so a caller treats "unknown" as "not evicted". The whole mechanism
// therefore cleanly no-ops off macOS and on non-iCloud volumes (where the bit is
// just 0), never crashing and never false-positiving.
function statFlags(p) {
  if (process.platform !== 'darwin') return null;
  try {
    const n = Number(execFileSync('stat', ['-f', '%f', '--', p], { encoding: 'utf8' }).trim());
    return Number.isFinite(n) ? n : null;
  } catch { return null; }
}

// Is this archive file an evicted iCloud placeholder whose bytes are not local?
// Test seam: CCARCHIVE_SIMULATE_DATALESS holds comma-separated path substrings to
// treat as dataless, so the classify/skip logic is exercisable over synthetic
// fixtures that can never truly be evicted — an eviction cannot be forced on
// demand, and this tool must never evict anything itself. Absent the env var it
// is purely the real stat-based signal above.
function isDataless(p, flags) {
  const sim = process.env.CCARCHIVE_SIMULATE_DATALESS;
  if (sim) return sim.split(',').some((s) => s !== '' && p.includes(s));
  const f = flags ? (flags.has(p) ? flags.get(p) : null) : statFlags(p);
  return f === null ? false : isDatalessFlags(f);
}

// Batched form of statFlags: one stat(1) spawn per chunk of paths instead of
// one per file (a spawn costs ~15 ms; a 960-mirror archive paid ~15 s). Returns
// Map<path, flags>; a path stat could not read is simply absent, which
// isDataless treats exactly like statFlags returning null. Each output line is
// "<flags>\t<path>", so a failed path (stderr, no line) cannot shift the rest;
// and `--` ends the options, so a path that begins with "-" (a relative --dest)
// cannot fail the whole chunk, which would read every mirror in it as local. A
// path with a newline in it would split its own output line, so it is asked alone.
function statFlagsBatch(paths) {
  const out = new Map();
  if (process.platform !== 'darwin') return out;
  const CHUNK = 400;
  const oneLine = paths.filter((p) => {
    if (!p.includes('\n')) return true;
    const f = statFlags(p);
    if (f !== null) out.set(p, f);
    return false;
  });
  for (let i = 0; i < oneLine.length; i += CHUNK) {
    const chunk = oneLine.slice(i, i + CHUNK);
    let text = '';
    try {
      text = execFileSync('stat', ['-f', '%f\t%N', '--', ...chunk],
        { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'], maxBuffer: 64 * 1024 * 1024 });
    } catch (e) { text = (e && typeof e.stdout === 'string') ? e.stdout : ''; }
    for (const line of text.split('\n')) {
      const tab = line.indexOf('\t');
      if (tab < 0) continue;
      const n = Number(line.slice(0, tab));
      if (Number.isFinite(n)) out.set(line.slice(tab + 1), n);
    }
  }
  return out;
}

// Which of these paths are evicted? A Set, from one batched stat.
function datalessPaths(paths) {
  const flags = process.env.CCARCHIVE_SIMULATE_DATALESS ? undefined : statFlagsBatch(paths);
  return new Set(paths.filter((p) => isDataless(p, flags)));
}

module.exports = {
  configDir, projectsDir, sessionsDir, encodeProjectDir, cwdLabelFor, defaultArchiveDest, archiveRoot, readLogText,
  parseRecord, extractText, messageKey, keepRicher, sessionStem, subagentDir, subagentLogs, subagentMeta,
  MIRROR, mirrorSuffix, isMirror, isEncrypted, stripMirror, oneMirrorEach, mirrorGzip, encryptedUnread, encryptedGap,
  ARCHIVE_FOLDERS, ARCHIVE_RESERVED, findSessionLog, lineReader,
  HEAD_BYTES, gunzipHead, gunzipHeadEx, headLines, firstCwdRecord, cwdFromLog, tailLines,
  isDatalessFlags, statFlags, statFlagsBatch, isDataless, datalessPaths,
};
