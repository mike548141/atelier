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
 * archive as the place a pruned session is found. A format change in Claude
 * Code's logs is fixed here, once. The two Python callers read the same facts
 * through ccstore.py, held to the same fixtures (fixtures/store/).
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

// A log's full text, an archived .gz gunzipped.
function readLogText(file) {
  const raw = fs.readFileSync(file);
  return file.endsWith('.gz') ? zlib.gunzipSync(raw).toString('utf8') : raw.toString('utf8');
}

// --- a session's subagent logs -------------------------------------------------
// The harness writes one log per agent that actually RAN, beside the session's own:
// <session-uuid>/subagents/agent-<id>.jsonl next to <session-uuid>.jsonl, with an
// agent-<id>.meta.json sidecar (description, model). ccarchive mirrors every .jsonl
// at the same relative path, gzipped, so this reads a mirror as it reads the live
// store (the sidecar is mirrored as .meta.json.gz). Other entries (a model-calls/
// folder, a stray file) are not logs.
const AGENT_LOG = /^agent-(.+)\.jsonl(\.gz)?$/;
function sessionStem(file) { return path.basename(file).replace(/\.jsonl(\.gz)?$/, ''); }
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
  for (const name of names.sort()) {
    const m = AGENT_LOG.exec(name);
    if (m) logs.push({ id: m[1], name, file: path.join(dir, name) });
  }
  return { dir, logs, unreadable: false };
}

// One agent's sidecar, or {} when it is missing or unreadable.
function subagentMeta(log) {
  const gz = log.file.endsWith('.gz');
  try { return JSON.parse(readLogText(log.file.replace(/\.jsonl(\.gz)?$/, '.meta.json') + (gz ? '.gz' : ''))) || {}; } catch { return {}; }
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
  parseRecord, extractText, messageKey, keepRicher, sessionStem, subagentDir, subagentLogs, subagentMeta,
  isDatalessFlags, statFlags, statFlagsBatch, isDataless, datalessPaths,
};
