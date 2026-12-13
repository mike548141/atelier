'use strict';
/*
 * ccstore: where Claude Code keeps its session logs, and whether a file there
 * can be read without a download. Not a tool: the Node instruments load it.
 *
 * It holds one copy of rules that five tools each had, two of them wrong
 * (board 490/070): the config folder, the name of a project's folder, whether a
 * logged directory may name that folder, where the ccarchive mirror is, and the
 * iCloud "not on this disk" test. Reading the records inside a log is 490/030's,
 * and comes here too.
 */
const { execFileSync } = require('node:child_process');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const zlib = require('node:zlib');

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

// A log's full text, an archived .gz gunzipped.
function readLogText(file) {
  const raw = fs.readFileSync(file);
  return file.endsWith('.gz') ? zlib.gunzipSync(raw).toString('utf8') : raw.toString('utf8');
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
    const n = Number(execFileSync('stat', ['-f', '%f', p], { encoding: 'utf8' }).trim());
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
// "<flags>\t<path>", so a failed path (stderr, no line) cannot shift the rest.
function statFlagsBatch(paths) {
  const out = new Map();
  if (process.platform !== 'darwin') return out;
  const CHUNK = 400;
  for (let i = 0; i < paths.length; i += CHUNK) {
    const chunk = paths.slice(i, i + CHUNK);
    let text = '';
    try {
      text = execFileSync('stat', ['-f', '%f\t%N', ...chunk],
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
  isDatalessFlags, statFlags, statFlagsBatch, isDataless, datalessPaths,
};
