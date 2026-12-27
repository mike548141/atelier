// Stdlib-only tests for cctranscript — Node's built-in node:test + node:assert,
// zero third-party dep (mirrors tools/'s "stdlib only, no pytest" floor). Named
// *.test.js per node:test convention; the shell glob expands at run time, so a
// new test file is picked up without editing any command. Run:
//   node --test instruments/*.test.js
//
// Two layers:
//   1. Pure-function units — friendlyModel, wrap, styleInline, humanDelta,
//      dateOf/fmtTime, visLen/padLeftTo — required straight from the script
//      (its CLI is guarded by require.main === module, so nothing runs).
//   2. A schema-drift contract test — spawn the real CLI over a checked-in
//      synthetic fixture and assert the --json shape (role classification, model
//      mapping, timestamp/text extraction, --think/--tools gating). This is what
//      catches a Claude Code log-format change: if the .jsonl schema shifts, the
//      contract assertions fail loudly instead of the tool silently mis-rendering.

const test = require('node:test');
// Strict: under the legacy deepEqual a null inside an expected array matches
// anything, so an absent ref was never really checked (160/991 TN5).
const assert = require('node:assert').strict;
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const zlib = require('node:zlib');
const { execFileSync } = require('node:child_process');

const cc = require('./cctranscript');

const SCRIPT = path.join(__dirname, 'cctranscript');
const FIXTURE = path.join(__dirname, 'fixtures', 'session-sample.jsonl');

// --- pure functions -----------------------------------------------------

test('friendlyModel maps the id table', () => {
  assert.equal(cc.friendlyModel('claude-opus-4-8'), 'Opus 4.8');
  assert.equal(cc.friendlyModel('claude-fable-5'), 'Fable 5');
  assert.equal(cc.friendlyModel('fable'), 'Fable');             // bare family
  assert.equal(cc.friendlyModel('claude-sonnet-5-20260101'), 'Sonnet 5'); // trailing date dropped
  assert.equal(cc.friendlyModel('claude-haiku-4-5-20251001'), 'Haiku 4.5');
  assert.equal(cc.friendlyModel('<synthetic>'), null);         // synthetic → no tag
  assert.equal(cc.friendlyModel(''), null);
  assert.equal(cc.friendlyModel(undefined), null);
  assert.equal(cc.friendlyModel('gpt-4'), 'gpt-4');            // unknown → passed through
});

test('contextOf counts the cached prefix, not just the fresh input', () => {
  // The whole point: a long session sends almost everything as cache_read, so
  // input_tokens alone would report a 400k conversation as a handful of tokens.
  assert.equal(cc.contextOf({ input_tokens: 12, cache_creation_input_tokens: 4000, cache_read_input_tokens: 8000 }), 12012);
  assert.equal(cc.contextOf({ input_tokens: 7 }), 7);        // missing cache fields → 0
  assert.equal(cc.contextOf(undefined), null);               // no usage → unknown, not 0
});

test('fmtTokens abbreviates to a magnitude you can read at a glance', () => {
  assert.equal(cc.fmtTokens(477189), '477k');
  assert.equal(cc.fmtTokens(84929), '85k');    // whole thousands from 10k up
  assert.equal(cc.fmtTokens(8532), '8.5k');    // a decimal below it, where it matters
  assert.equal(cc.fmtTokens(12012), '12k');
  assert.equal(cc.fmtTokens(1234567), '1.2M');
  assert.equal(cc.fmtTokens(940), '940');
  assert.equal(cc.fmtTokens(0), null);                       // nothing to report
  assert.equal(cc.fmtTokens(undefined), null);
});

test('wrap word-wraps, hard-breaks over-long tokens, and floors width', () => {
  assert.deepEqual(cc.wrap('the quick brown fox', 9), ['the quick', 'brown fox']);
  assert.deepEqual(cc.wrap('abcdefghijkl', 8), ['abcdefgh', 'ijkl']); // hard break at width
  assert.deepEqual(cc.wrap('', 10), ['']);                                // empty → one blank line
  assert.deepEqual(cc.wrap('   ', 10), ['']);                             // whitespace-only
  // Width below the 8-col floor is clamped up, not honoured literally.
  assert.deepEqual(cc.wrap('hello world', 3), ['hello', 'world']);
});

test('styleInline strips bold/link markers with colour off but keeps code backticks', () => {
  const off = cc.styleInline('**bold** and `code` and [t](u)', false);
  assert.equal(off, 'bold and `code` and t (u)');
  const on = cc.styleInline('**bold** and `code`', true);
  assert.match(on, /\x1b\[1m/);          // bold escape emitted
  assert.ok(!on.includes('`'));          // code rendered by colour, backticks gone
});

test('humanDelta formats compact durations, signed and unsigned', () => {
  assert.equal(cc.humanDelta(500), '+500ms');
  assert.equal(cc.humanDelta(3000), '+3s');
  assert.equal(cc.humanDelta(90000), '+1m30s');
  assert.equal(cc.humanDelta(3600000), '+1h');
  assert.equal(cc.humanDelta(3660000), '+1h1m');
  assert.equal(cc.humanDelta(3000, false), '3s');   // unsigned (span, not delta)
});

test('fmtTime/dateOf under --utc are deterministic; junk is handled', () => {
  const iso = '2026-01-02T03:04:05.000Z';
  assert.equal(cc.fmtTime(iso, true), '03:04:05'); // leakscan:allow: HH:MM:SS clock time, not an IPv6 address
  assert.equal(cc.dateOf(iso, true), '2026-01-02');
  assert.equal(cc.fmtTime('', true), '        ');       // 8 spaces
  assert.equal(cc.fmtTime('garbage', true), '        ');
  assert.equal(cc.dateOf(null, true), '');
  assert.match(cc.fmtTime(iso), /^\d\d:\d\d:\d\d$/);    // local: shape only (tz-agnostic)
});

test('visLen ignores ANSI; padLeftTo right-justifies by visible width', () => {
  assert.equal(cc.visLen('\x1b[1mhi\x1b[0m'), 2);
  assert.equal(cc.visLen('plain'), 5);
  assert.equal(cc.padLeftTo('hi', 5), '   hi');
  assert.equal(cc.padLeftTo('\x1b[1mhi\x1b[0m', 5), '   ' + '\x1b[1mhi\x1b[0m');
  assert.equal(cc.padLeftTo('toolong', 3), 'toolong'); // never truncates
});

test('numberTurns: prompts get N, text replies N.M resetting per prompt; think/tool unnumbered', () => {
  const turns = [
    { role: 'claude' },                 // reply before any prompt → exchange 0
    { role: 'you' }, { role: 'think' }, { role: 'claude' }, { role: 'tool' }, { role: 'claude' },
    { role: 'you' }, { role: 'claude' },
  ];
  cc.numberTurns(turns);
  assert.deepEqual(turns.map((t) => t.ref),
    ['0.1', '1', undefined, '1.1', undefined, '1.2', '2', '2.1']);
});

// isHumanQueuedCommand classifies a "queued_command" attachment (a message
// typed while a turn was already in flight) by commandMode + origin.kind — see
// the function's own comment for the live-store census this is grounded in.
test('isHumanQueuedCommand: a human mid-turn message is claimed', () => {
  assert.equal(cc.isHumanQueuedCommand({
    type: 'queued_command', commandMode: 'prompt', origin: { kind: 'human' },
    prompt: [{ type: 'text', text: 'hi' }],
  }), true);
});
test('isHumanQueuedCommand: a pre-origin-tag record is still claimed (verified plain text, never a wrapper)', () => {
  assert.equal(cc.isHumanQueuedCommand({
    type: 'queued_command', commandMode: 'prompt', prompt: [{ type: 'text', text: 'hi' }],
  }), true);
  assert.equal(cc.isHumanQueuedCommand({
    type: 'queued_command', commandMode: 'prompt', origin: null, prompt: 'hi',
  }), true);
});
test('isHumanQueuedCommand: a peer cross-session message is never claimed as human', () => {
  assert.equal(cc.isHumanQueuedCommand({
    type: 'queued_command', commandMode: 'prompt', isMeta: true,
    origin: { kind: 'peer' }, prompt: '<cross-session-message>...',
  }), false);
});
test('isHumanQueuedCommand: a harness task notification is never claimed as human', () => {
  assert.equal(cc.isHumanQueuedCommand({
    type: 'queued_command', commandMode: 'task-notification', prompt: '<task-notification>...',
  }), false);
});
test('isHumanQueuedCommand: an unrecognised shape is not guessed at', () => {
  // Neither a known commandMode nor origin.kind: the honest answer is "not
  // claimed", not a best guess — the same discipline the function's comment
  // names as the point of the whole exercise.
  assert.equal(cc.isHumanQueuedCommand({
    type: 'queued_command', commandMode: 'prompt', origin: { kind: 'robot' }, prompt: 'x',
  }), false);
  assert.equal(cc.isHumanQueuedCommand({ type: 'queued_command', commandMode: 'something-else' }), false);
  assert.equal(cc.isHumanQueuedCommand({ type: 'not-queued-command', commandMode: 'prompt' }), false);
  assert.equal(cc.isHumanQueuedCommand(null), false);
  assert.equal(cc.isHumanQueuedCommand(undefined), false);
});

// --- schema-drift contract test -----------------------------------------

function runJson(...flags) {
  const out = execFileSync('node', [SCRIPT, '--json', ...flags, FIXTURE], { encoding: 'utf8' });
  return JSON.parse(out);
}
const roles = (j) => j.turns.map((t) => t.role);
const models = (j) => j.turns.map((t) => t.model);

test('contract: repo/cwd recovered from the log', () => {
  const j = runJson();
  assert.equal(j.cwd, '/home/dev/synthetic-repo');
  assert.equal(j.repo, 'synthetic-repo');   // basename of the recorded cwd
});

test('contract: default classifies prompts vs replies, maps models, extracts text/time', () => {
  const j = runJson();
  // Default gates out thinking, tool calls, and tool-result carriers.
  assert.deepEqual(roles(j), ['you', 'claude', 'claude']);
  assert.deepEqual(models(j), [null, 'Opus 4.8', 'Sonnet 5']);
  assert.deepEqual(j.turns.map((t) => t.ref), ['1', '1.1', '1.2']); // citable refs in --json
  assert.equal(j.turns[0].text, 'Add a null check to the parser');
  assert.equal(j.turns[0].timestamp, '2026-01-02T03:04:05.000Z');
  assert.equal(j.turns[1].text, "I'll add the null check now.");
});

test('contract: context peak and final come off the usage records', () => {
  const j = runJson();
  // The fixture's second reply is deliberately smaller than the first, the
  // shape a compacted session leaves: the peak is what the session held, the
  // final only what survived. Reporting one as the other would be a lie.
  assert.equal(j.context.peak, 12012);
  assert.equal(j.context.final, 2105);
});

test('contract: subagent spawns are counted under either tool name, with their types', () => {
  const j = runJson();
  assert.equal(j.agents.started, 2);                        // Agent + the legacy Task name
  assert.deepEqual(j.agents.byType, { Explore: 1, unspecified: 1 });
  // The count is a property of the session, not of the view: it must not move
  // when the flags that gate *rendering* tool turns change.
  assert.equal(runJson('--full').agents.started, 2);
});

// --- agents started vs finished -----------------------------------------
// `started` comes off the spawn tool calls (a ceiling); `finished` off the
// sibling <uuid>/subagents/ directory of per-agent logs (one per agent that
// actually ran). The pair is the point: the gap is a skipped or stopped spawn.
// The one thing that must never happen is a silent zero where the store simply
// didn't say — so these pin the unknown path as hard as the counted one.

// A copy of the fixture with a sibling subagents/ store beside it, shaped as the
// harness writes it: <stem>/subagents/agent-<id>.jsonl (+ the .meta.json sidecar
// the harness also writes, which must not be counted as an agent). `ext` lets
// the archive case lay the same store down as .jsonl.gz.
function withSubagents(tag, n, ext = '.jsonl') {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), `cctranscript-${tag}-`));
  const file = path.join(dir, `${tag}.jsonl`);
  fs.copyFileSync(FIXTURE, file);
  const store = path.join(dir, tag, 'subagents');
  fs.mkdirSync(store, { recursive: true });
  for (let i = 0; i < n; i++) {
    fs.writeFileSync(path.join(store, `agent-a${i}${ext}`), ext === '.jsonl.gz' ? zlib.gzipSync('{}\n') : '{}\n');
    fs.writeFileSync(path.join(store, `agent-a${i}.meta.json`), '{"agentType":"Explore","spawnDepth":1}\n');
  }
  return file;
}

const head = (file, ...flags) => execFileSync('node', [SCRIPT, '--no-color', ...flags, file], { encoding: 'utf8' })
  .split('\n').filter((l) => l.trim())[1];
const jsonOf = (file, ...flags) => JSON.parse(
  execFileSync('node', [SCRIPT, '--json', ...flags, file], { encoding: 'utf8' }));

test('agents: a readable subagents/ directory gives the finished count', () => {
  const file = withSubagents('bothran', 2);
  const j = jsonOf(file);
  assert.equal(j.agents.started, 2);
  assert.equal(j.agents.finished, 2);
  assert.equal(j.agents.finishedKnown, true);
  assert.match(head(file), /2 agents started · 2 finished/);
  // The .meta.json sidecars sit in the same directory and are not agents.
  assert.equal(fs.readdirSync(path.join(path.dirname(file), 'bothran', 'subagents')).length, 4);
});

test('agents: started > finished — the gap a skipped or stopped spawn leaves', () => {
  const file = withSubagents('stopped', 1);   // fixture spawns 2, only 1 ever ran
  const j = jsonOf(file);
  assert.equal(j.agents.started, 2);
  assert.equal(j.agents.finished, 1);
  assert.match(head(file), /2 agents started · 1 finished/);
});

test('agents: finished may exceed started — a nested spawn logs to the same store', () => {
  // An agent that spawns its own agent writes into the principal's subagents/
  // directory, while `started` only ever sees the principal's own spawn calls.
  // Neither figure bounds the other, and clamping would hide the nesting.
  const j = jsonOf(withSubagents('nested', 3));
  assert.equal(j.agents.started, 2);
  assert.equal(j.agents.finished, 3);
});

test('agents: no subagents/ store but spawns recorded → finished is unknown, not zero', () => {
  // The checked-in fixture has no sibling store: spawns happened, nothing here
  // says whether they ran. A 0 would be a claim the evidence cannot support.
  const j = runJson();
  assert.equal(j.agents.started, 2);
  assert.equal(j.agents.finished, null);      // null, never 0
  assert.equal(j.agents.finishedKnown, false);
  assert.ok('finished' in j.agents, 'the key is always present, so absent-vs-zero is never the question');
  assert.match(head(FIXTURE), /2 agents started · finished unknown/);
});

test('agents: no spawns at all → finished is a known zero, the log proves it', () => {
  // No spawn call means no agent could have run: the zero is a fact off the log
  // itself, so it prints as one even with no directory to read.
  const none = variant('noagents', (t) => t.replace(/,\{"type":"tool_use","name":"(Agent|Task)"[^}]*\}\}/g, ''));
  const j = jsonOf(none);
  assert.equal(j.agents.started, 0);
  assert.equal(j.agents.finished, 0);
  assert.equal(j.agents.finishedKnown, true);
  assert.match(head(none), /0 agents started · 0 finished/);
});

test('agents: both tallies are taken before the view gating', () => {
  // --tools/--think change what you SEE; they must never change what the header
  // reports about the session.
  const file = withSubagents('gating', 1);
  for (const flags of [[], ['--tools'], ['--think'], ['--full']]) {
    const j = jsonOf(file, ...flags);
    assert.equal(j.agents.started, 2, `started moved under ${flags.join(' ') || 'default'}`);
    assert.equal(j.agents.finished, 1, `finished moved under ${flags.join(' ') || 'default'}`);
  }
});

test('agents: the two chips hold their place in every case (stable field set)', () => {
  // The summary line is read by comparing two sessions side by side, so the
  // field SET never varies — counted, zero and unknown all print both chips.
  const both = ['agents started', 'finished'];
  for (const line of [head(withSubagents('stable', 2)), head(FIXTURE),
                      head(variant('nospawn', (t) => t.replace(/,\{"type":"tool_use","name":"(Agent|Task)"[^}]*\}\}/g, '')))]) {
    for (const chip of both) assert.ok(line.includes(chip), `missing "${chip}" in: ${line}`);
  }
});

test('the summary line reports the context peak; a log without usage omits it', () => {
  assert.match(head(FIXTURE), /12k context/);

  // Same fixture with the usage records stripped — an older log, or a
  // synthetic one. The chip disappears rather than claiming a context of 0.
  // This is the deliberate opposite of the agent chips, which hold their place
  // and say "unknown" instead: context has no fixed pair to keep aligned.
  const bare = variant('nousage', (t) => t.replace(/"usage":\{[^}]*\},/g, ''));
  assert.ok(!/context/.test(head(bare)), 'no usage records → no context chip');

  const one = variant('oneagent', (t) => t.replace(/,\{"type":"tool_use","name":"Task"[^}]*\}\}/, ''));
  assert.match(head(one), /1 agent started/);   // and one agent isn't "1 agents"
});

// A throwaway copy of the fixture with an edit applied — for the cases that
// need a log the fixture deliberately isn't (no usage records, no spawns).
function variant(tag, edit) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), `cctranscript-${tag}-`));
  const file = path.join(dir, `${tag}.jsonl`);
  fs.writeFileSync(file, edit(fs.readFileSync(FIXTURE, 'utf8')));
  return file;
}

test('contract: --tools admits tool calls and tool-result carriers, in order', () => {
  const j = runJson('--tools');
  assert.deepEqual(roles(j), ['you', 'claude', 'tool', 'tool', 'tool', 'result', 'claude']);
  assert.ok(j.turns[2].text.startsWith('Edit'));      // tool_use summarised
  assert.match(j.turns[3].text, /Agent.*other parsers/); // a spawn is a tool call like any other
  assert.match(j.turns[5].text, /file edited/);       // result carrier
});

test('contract: --think admits thinking blocks (only)', () => {
  const j = runJson('--think');
  assert.deepEqual(roles(j), ['you', 'think', 'claude', 'claude']);
  assert.equal(j.turns[1].text, 'Consider the empty-input edge case first.');
});

test('contract: --list on an explicit path recovers repo and a real timestamp', () => {
  const out = execFileSync('node', [SCRIPT, '--json', '--list', FIXTURE], { encoding: 'utf8' });
  const [entry] = JSON.parse(out);
  assert.equal(entry.repo, 'synthetic-repo');
  // The record comes from the same constructor as walked sessions: a real
  // stat mtime, not the old hardcoded 0 that rendered a blank timestamp.
  assert.ok(entry.lastActivity, 'explicit path must carry the file mtime');
  assert.ok(!isNaN(new Date(entry.lastActivity)));
});

test('requiring cctranscript never acts on the host argv (help lives in the CLI guard)', () => {
  const out = execFileSync('node',
    ['-e', 'require(process.argv[1]); console.log("host-alive")', SCRIPT, '-h'],
    { encoding: 'utf8' });
  assert.equal(out.trim(), 'host-alive');
});

test('contract: --full admits thinking, tools, and results together', () => {
  const j = runJson('--full');
  assert.deepEqual(roles(j), ['you', 'think', 'claude', 'tool', 'tool', 'tool', 'result', 'claude']);
  // Refs number only prompts and text replies; think/tool/result stay null.
  assert.deepEqual(j.turns.map((t) => t.ref), ['1', null, '1.1', null, null, null, null, '1.2']);
});

// --- archive mode: reading ccarchive's compressed mirror ----------------
// A throwaway archive shaped exactly as ccarchive lays it out:
//   <dest>/<encoded-repo>/<uuid>.jsonl.gz
// The contract: the same fixture renders identically whether read live or
// through the gzip mirror, and a --list over the archive never reads an
// evicted (dataless) file — asserted through the same CCARCHIVE_SIMULATE_
// DATALESS seam ccarchive's own tests use, since a real eviction can't be
// forced on demand.

const ARCHIVE_UUID = '0f9e8d7c-0000-4000-8000-000000000000';
function makeArchive() {
  const dest = fs.mkdtempSync(path.join(os.tmpdir(), 'cctranscript-archive-'));
  const repoDir = path.join(dest, '-home-dev-synthetic-repo');
  fs.mkdirSync(repoDir, { recursive: true });
  const gz = path.join(repoDir, `${ARCHIVE_UUID}.jsonl.gz`);
  fs.writeFileSync(gz, zlib.gzipSync(fs.readFileSync(FIXTURE)));
  return { dest, gz };
}

test('contract: --from-archive renders a .gz mirror identically to the live log', () => {
  const { dest } = makeArchive();
  const live = runJson();
  const j = JSON.parse(execFileSync('node',
    [SCRIPT, '--json', '--from-archive', '--dest', dest, ARCHIVE_UUID], { encoding: 'utf8' }));
  assert.equal(j.source, 'archive');
  assert.equal(j.repo, 'synthetic-repo');   // cwd recovered through the gzip
  assert.deepEqual(j.turns, live.turns);    // same turns, byte-format-blind
});

test('contract: --dest alone implies --from-archive; --list finds the mirrored session', () => {
  const { dest } = makeArchive();
  const out = execFileSync('node',
    [SCRIPT, '--json', '--list', '--dest', dest, '--repo', 'synthetic-repo'], { encoding: 'utf8' });
  const [entry] = JSON.parse(out);
  assert.equal(entry.id, ARCHIVE_UUID);     // .jsonl.gz stripped to the uuid
  assert.equal(entry.repo, 'synthetic-repo');
  assert.match(entry.firstPrompt, /null check/);
  assert.equal(entry.evicted, false);
});

test('contract: an explicit .jsonl.gz path needs no flag at all', () => {
  const { gz } = makeArchive();
  const live = runJson();
  const j = JSON.parse(execFileSync('node', [SCRIPT, '--json', gz], { encoding: 'utf8' }));
  assert.equal(j.source, 'archive');
  assert.deepEqual(j.turns, live.turns);
});

test('contract: --list never reads an evicted mirror; --repo still finds it', () => {
  const { dest } = makeArchive();
  const out = execFileSync('node',
    [SCRIPT, '--json', '--list', '--dest', dest, '--repo', 'synthetic-repo'], {
      encoding: 'utf8',
      env: { ...process.env, CCARCHIVE_SIMULATE_DATALESS: ARCHIVE_UUID },
    });
  const [entry] = JSON.parse(out);
  assert.equal(entry.evicted, true);
  assert.equal(entry.firstPrompt, null);    // not read — reading would fault it back
  assert.equal(entry.cwd, null);            // cwd sniff skipped for the same reason
  assert.equal(entry.repo, 'repo');         // lossy folder-tail label, honestly
});

test('contract: archive mode counts the mirrored subagents/ store, and admits when it is missing', () => {
  // ccarchive captures every .jsonl at ANY depth and mirrors it at the same
  // relative path, so <dest>/<repo>/<uuid>/subagents/agent-*.jsonl.gz is really
  // there — the finished count is NOT live-only. Verified against a real archive
  // on 2026-07-26; the .meta.json sidecars are the part that doesn't survive.
  const { dest } = makeArchive();
  const store = path.join(dest, '-home-dev-synthetic-repo', ARCHIVE_UUID, 'subagents');

  // Before the store is laid down: mirrored session, no per-agent logs → unknown.
  const before = JSON.parse(execFileSync('node',
    [SCRIPT, '--json', '--from-archive', '--dest', dest, ARCHIVE_UUID], { encoding: 'utf8' }));
  assert.equal(before.agents.started, 2);
  assert.equal(before.agents.finished, null);
  assert.equal(before.agents.finishedKnown, false);

  fs.mkdirSync(store, { recursive: true });
  for (const n of ['agent-a1', 'agent-a2']) fs.writeFileSync(path.join(store, `${n}.jsonl.gz`), zlib.gzipSync('{}\n'));
  const after = JSON.parse(execFileSync('node',
    [SCRIPT, '--json', '--from-archive', '--dest', dest, ARCHIVE_UUID], { encoding: 'utf8' }));
  assert.equal(after.agents.finished, 2);
  assert.equal(after.agents.finishedKnown, true);

  // The nested store must not turn into a listed "session" of its own.
  const listed = JSON.parse(execFileSync('node',
    [SCRIPT, '--json', '--list', '--dest', dest, '--repo', 'synthetic-repo'], { encoding: 'utf8' }));
  assert.equal(listed.length, 1);
});

test('readLogText gunzips a .gz and passes plain files through', () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'cctranscript-rlt-'));
  const plain = path.join(dir, 'a.jsonl');
  const gz = path.join(dir, 'a.jsonl.gz');
  fs.writeFileSync(plain, 'hello\n');
  fs.writeFileSync(gz, zlib.gzipSync('hello\n'));
  assert.equal(cc.readLogText(plain), 'hello\n');
  assert.equal(cc.readLogText(gz), 'hello\n');
});

test('isDatalessFlags: SF_DATALESS bit only (mirrors ccarchive)', () => {
  assert.equal(cc.isDatalessFlags(0x40000060), true);   // real evicted value
  assert.equal(cc.isDatalessFlags(0x20), false);        // UF_COMPRESSED alone
  assert.equal(cc.isDatalessFlags(NaN), false);
});

test('statFlagsBatch: one spawn, same flags as per-file stat, unreadable path absent', { skip: process.platform !== 'darwin' }, () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'cctranscript-sfb-'));
  const files = [];
  for (let i = 0; i < 5; i++) {
    const f = path.join(dir, `f${i}.jsonl.gz`);
    fs.writeFileSync(f, 'x');
    files.push(f);
  }
  const missing = path.join(dir, 'nope.jsonl.gz');
  const map = cc.statFlagsBatch([files[0], missing, ...files.slice(1)]);
  assert.equal(map.has(missing), false);   // a failed path must not shift the rest
  for (const f of files) {
    const one = Number(execFileSync('stat', ['-f', '%f', f], { encoding: 'utf8' }).trim());
    assert.equal(map.get(f), one);
  }
  assert.deepEqual([...cc.statFlagsBatch([])], []);
});

test('statFlagsBatch: more paths than one chunk still all resolve', { skip: process.platform !== 'darwin' }, () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'cctranscript-sfb2-'));
  const files = [];
  for (let i = 0; i < 850; i++) {
    const f = path.join(dir, `f${i}.jsonl.gz`);
    fs.writeFileSync(f, '');
    files.push(f);
  }
  assert.equal(cc.statFlagsBatch(files).size, 850);
});

test('--from-archive lists sessions only, never what ccarchive keeps in its own four folders (160/670 HD11)', () => {
  const { dest } = makeArchive();
  for (const area of ['_external', '_untrusted', '_anomalies', '_versions']) {
    fs.mkdirSync(path.join(dest, area));
    fs.writeFileSync(path.join(dest, area, `${UUID(7)}.jsonl.gz`), zlib.gzipSync('{}\n'));
  }
  const j = JSON.parse(execFileSync('node', [SCRIPT, '--json', '--list', '--all', '--dest', dest], { encoding: 'utf8' }));
  assert.deepEqual(j.map((s) => s.id), [ARCHIVE_UUID]);
});

test('statFlagsBatch: a path that begins with a dash is a path, and does not lose its chunk', { skip: process.platform !== 'darwin' }, () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'cctranscript-dash-'));
  const good = path.join(dir, 'good.jsonl.gz');
  const dashed = path.join('-pool', 'a.jsonl.gz');
  fs.mkdirSync(path.join(dir, '-pool'));
  fs.writeFileSync(good, 'x');
  fs.writeFileSync(path.join(dir, dashed), 'x');
  const was = process.cwd();
  process.chdir(dir);
  try {
    assert.deepStrictEqual([...cc.statFlagsBatch([dashed, good]).keys()], [dashed, good]);
  } finally { process.chdir(was); }
});

test('statFlagsBatch: a newline in a name neither hides that file nor speaks for another', { skip: process.platform !== 'darwin' }, () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'cctranscript-nl-'));
  const split = path.join(dir, 'new\n1073741824\tother.jsonl.gz');   // its second half looks like an output line
  const good = path.join(dir, 'good.jsonl.gz');
  for (const f of [split, good]) fs.writeFileSync(f, 'x');
  const map = cc.statFlagsBatch([split, good]);
  assert.deepEqual([...map.keys()].sort(), [good, split].sort());
  assert.equal(map.get(split), map.get(good));
});

test('sessionRecord: the batched flags decide what is evicted, and an evicted mirror is not read', () => {
  // A real eviction cannot be forced and the simulate seam skips the batch, so
  // the map is built by hand (160/440 CP5).
  const { dest } = makeArchive();
  const repo = '-home-dev-synthetic-repo';
  const file = path.join(dest, repo, `${ARCHIVE_UUID}.jsonl.gz`);
  const dataless = 0x40000060;
  const evicted = cc.sessionRecord(file, repo, new Map([[file, dataless]]));
  assert.strictEqual(evicted.evicted, true);
  assert.strictEqual(evicted.cwd, null);
  // Local flags, and a path stat could not read (absent), are both read.
  for (const map of [new Map([[file, 0x20]]), new Map([[`${file}x`, dataless]])]) {
    const local = cc.sessionRecord(file, repo, map);
    assert.strictEqual(local.evicted, false);
    assert.ok(local.cwd);
  }
});

// --- first-prompt column: bounded prefix, whole-file fallback ----------------

// A tool-result carrier line (never a prompt) of roughly `bytes` of hex, so the
// padding is skipped by the parser and barely compresses.
function carrierLine(bytes) {
  const crypto = require('node:crypto');
  return JSON.stringify({ type: 'user', toolUseResult: { stdout: crypto.randomBytes(bytes >> 1).toString('hex') },
    message: { content: [{ type: 'tool_result', content: 'x' }] } });
}
const promptLine = (t) => JSON.stringify({ type: 'user', message: { role: 'user', content: t } });

function writeGz(name, lines, { trailingNewline = true } = {}) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'cctranscript-fp-'));
  const f = path.join(dir, `${name}.jsonl.gz`);
  fs.writeFileSync(f, zlib.gzipSync(Buffer.from(lines.join('\n') + (trailingNewline ? '\n' : ''))));
  return f;
}
// The answer the whole-file read gives, i.e. what the function always returned.
const wholeFileAnswer = (f) => zlib.gunzipSync(fs.readFileSync(f)).toString('utf8');

test('first prompt: found inside the prefix, and equal to the whole-file answer', () => {
  const f = writeGz('inside', [
    JSON.stringify({ type: 'summary' }), carrierLine(2000), promptLine('the  first\n prompt'), carrierLine(1.5e6),
    promptLine('a later prompt'),
  ]);
  // The log is far larger than the prefix, so this really was a cut read.
  assert.ok(zlib.gunzipSync(fs.readFileSync(f)).length > 10 * cc.FIRST_PROMPT_PREFIX);
  assert.equal(cc.firstUserPromptText(f), 'the first prompt');
  assert.ok(wholeFileAnswer(f).includes('a later prompt'));   // the rest of the log is there, unread
});

test('first prompt: beyond the prefix, the whole-file fallback still finds it', () => {
  const f = writeGz('beyond', [carrierLine(2e6), promptLine('late but real'), promptLine('a second one')]);
  // Prove the fallback is what answered: the prefix does not hold the prompt.
  const head = cc.gunzipHead(f, cc.FIRST_PROMPT_PREFIX).toString('utf8');
  assert.ok(!head.includes('late but real'));
  assert.equal(cc.firstUserPromptText(f), 'late but real');
});

test('first prompt: a log with no prompt at all gives an empty string', () => {
  const none = writeGz('none', [JSON.stringify({ type: 'summary' }), carrierLine(1e6), carrierLine(1000)]);
  assert.equal(cc.firstUserPromptText(none), '');
  const tiny = writeGz('tiny', [JSON.stringify({ type: 'summary' })]);
  assert.equal(cc.firstUserPromptText(tiny), '');
});

test('first prompt: a short log whose last line has no trailing newline still finds it', () => {
  // The prefix drops the final (possibly partial) line; the fallback recovers it.
  const f = writeGz('nonl', [promptLine('only line, no newline')], { trailingNewline: false });
  assert.equal(cc.firstUserPromptText(f), 'only line, no newline');
});

test('first prompt: a corrupt mirror with no prompt in its prefix still throws, as before', () => {
  const f = writeGz('cut', [carrierLine(2e6), promptLine('never reached')]);
  fs.writeFileSync(f, fs.readFileSync(f).subarray(0, 300000));
  assert.throws(() => cc.firstUserPromptText(f));
});

test('first prompt: a mirror cut off after its first prompt lists it (the disclosed difference)', () => {
  // 160/680 FP2: none of the tests above pins the one place the prefix path
  // differs from the whole-file read. The prompt sits in the intact prefix, the
  // rest of the stream is gone: the whole-file read refuses, the listing shows
  // the row. The listing is a navigation aid; the chosen session still renders
  // through the strict read, which throws.
  const f = writeGz('cutafter', [promptLine('survives the cut'), carrierLine(2e6), promptLine('never reached')]);
  fs.writeFileSync(f, fs.readFileSync(f).subarray(0, 300000));
  assert.throws(() => cc.readLogText(f));
  assert.equal(cc.firstUserPromptText(f), 'survives the cut');
});

test('first prompt: a damaged prefix that still decodes lists wrong text (the contract, pinned)', () => {
  // 160/680 FP1. gzip checks its data only in the trailer, which a prefix read
  // never reaches. At level 0 the prompt's bytes sit in the compressed stream
  // verbatim, so one flipped byte inside them still decodes. The prefix path
  // returns the ALTERED text where the whole-file read throws on the CRC. That is
  // the stated contract (comment, man page, CHANGELOG), pinned so it is explicit
  // rather than accidental; integrity is `ccarchive --verify`'s job.
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'cctranscript-fp1-'));
  const f = path.join(dir, 'damaged.jsonl.gz');
  const body = Buffer.from([promptLine('the original prompt'), carrierLine(2e5)].join('\n') + '\n');
  const gz = zlib.gzipSync(body, { level: 0 });
  assert.ok(gz.length > 3 * cc.FIRST_PROMPT_PREFIX, 'the prefix must be a cut read');
  const at = gz.indexOf('the original prompt');
  assert.ok(at > 0);
  gz[at + 4] ^= 0x01;   // "the orhginal prompt" or similar: one byte, same length
  fs.writeFileSync(f, gz);
  assert.throws(() => cc.readLogText(f), 'the strict whole-file read refuses');
  const listed = cc.firstUserPromptText(f);
  assert.notEqual(listed, 'the original prompt');
  assert.equal(listed.length, 'the original prompt'.length);
});

test('--list: an unreadable mirror is a marked row, not a stack trace (160/680 counsel iii)', () => {
  // The cut mirror has no prompt in its prefix, so the fallback whole-file read
  // runs and throws. The listing used to die with a raw stack; now the row says
  // so, in both outputs, and the command exits 0.
  const f = writeGz('cutlist', [carrierLine(2e6), promptLine('never reached')]);
  fs.writeFileSync(f, fs.readFileSync(f).subarray(0, 300000));
  assert.throws(() => cc.firstUserPromptText(f));
  const j = JSON.parse(execFileSync('node', [SCRIPT, '--json', '--list', f], { encoding: 'utf8' }));
  assert.equal(j.length, 1);
  assert.equal(j[0].firstPrompt, null);
  assert.equal(j[0].unreadable, true);
  const t = execFileSync('node', [SCRIPT, '--no-color', '--list', f], { encoding: 'utf8' });
  assert.match(t, /\(unreadable — /);
  assert.match(t, /1 session\(s\)/);
});

test('--list: a readable mirror carries no unreadable mark', () => {
  const f = writeGz('fine', [promptLine('a fine prompt')]);
  const j = JSON.parse(execFileSync('node', [SCRIPT, '--json', '--list', f], { encoding: 'utf8' }));
  assert.equal(j[0].firstPrompt, 'a fine prompt');
  assert.equal('unreadable' in j[0], false);
});

test('header: the mid-turn and harness chips print at zero, so the field set never varies (160/880 HC11)', () => {
  const out = execFileSync('node', [SCRIPT, '--no-color', FIXTURE], { encoding: 'utf8' });
  const header = out.split('\n').find((l) => / turns · /.test(l));
  assert.match(header, / you · \d+ Claude · \d+ mid-turn · \d+ harness · \d+ queued not shown · \d+ agents? started/);
});

test('first prompt: a small mirror with no prompt is inflated once, not twice', () => {
  // 160/680 FP6. gunzipHead already took the strict whole inflate of a file at
  // most one prefix long; a miss then re-read and re-inflated the same bytes.
  const f = writeGz('tiny-none', [JSON.stringify({ type: 'summary' })]);
  const real = zlib.gunzipSync;
  let calls = 0;
  zlib.gunzipSync = (...a) => { calls++; return real(...a); };
  try { assert.equal(cc.firstUserPromptText(f), ''); } finally { zlib.gunzipSync = real; }
  assert.equal(calls, 1);
});

test('the three head-read sizes are one named number', () => {
  // 160/680 FP7: the cwd sniff, gunzipHead's floor and the first-prompt bound
  // used to be four literals held equal by a comment.
  assert.equal(cc.FIRST_PROMPT_PREFIX, cc.HEAD_BYTES);
  assert.equal(cc.HEAD_BYTES, 65536);
});

// --- --search ------------------------------------------------------------
// Every fixture below is SYNTHETIC and written here in the test: nothing from a
// real Claude Code log, no real session id, no real path under ~/.claude.
// Sessions are laid down in a throwaway HOME so the tool's own live-store
// discovery (~/.claude/projects/<encoded-repo>/<uuid>.jsonl) is what is
// exercised, rather than a single explicit path.

const you = (text, ts = '2026-01-02T03:04:05.000Z') => ({
  type: 'user', timestamp: ts, cwd: '/home/dev/synthetic-repo',
  message: { role: 'user', content: text },
});
const claude = (text, ts = '2026-01-02T03:04:20.000Z') => ({
  type: 'assistant', timestamp: ts,
  message: { role: 'assistant', model: 'claude-opus-4-8', content: [{ type: 'text', text }] },
});
const thinks = (text, ts = '2026-01-02T03:04:10.000Z') => ({
  type: 'assistant', timestamp: ts,
  message: { role: 'assistant', model: 'claude-opus-4-8', content: [{ type: 'thinking', thinking: text }] },
});
const calls = (name, input, ts = '2026-01-02T03:04:30.000Z') => ({
  type: 'assistant', timestamp: ts,
  message: { role: 'assistant', model: 'claude-opus-4-8', content: [{ type: 'tool_use', name, input }] },
});
const returns = (out, ts = '2026-01-02T03:04:35.000Z') => ({
  type: 'user', timestamp: ts, toolUseResult: { stdout: out },
  message: { role: 'user', content: [{ type: 'tool_result', content: out }] },
});

// The three real shapes a "queued_command" attachment takes, per the live-store
// census in isHumanQueuedCommand's comment: a human mid-turn message (origin.kind
// "human", prompt as content blocks — the same shape a real "user" message
// carries), a cross-session message from a peer agent (origin.kind "peer",
// isMeta: true, prompt a plain XML-wrapped string), and a harness task
// notification (commandMode "task-notification"; here in its older form, with no
// origin: cctranscript's isNotificationQueuedCommand has the shape's one home).
const midTurn = (text, ts = '2026-01-02T03:04:12.000Z') => ({
  type: 'attachment', timestamp: ts, cwd: '/home/dev/synthetic-repo',
  attachment: { type: 'queued_command', commandMode: 'prompt', timestamp: ts,
    origin: { kind: 'human' }, prompt: [{ type: 'text', text }] },
});
// A pre-origin-tag mid-turn message: same authorship, no origin field at all —
// the shape seen 2026-07-05 through 2026-09-17 before the tag existed.
const legacyMidTurn = (text, ts = '2026-01-02T03:04:12.000Z') => ({
  type: 'attachment', timestamp: ts, cwd: '/home/dev/synthetic-repo',
  attachment: { type: 'queued_command', commandMode: 'prompt', timestamp: ts,
    prompt: [{ type: 'text', text }] },
});
const peerMsg = (text, ts = '2026-01-02T03:04:13.000Z') => ({
  type: 'attachment', timestamp: ts, cwd: '/home/dev/synthetic-repo',
  attachment: {
    type: 'queued_command', commandMode: 'prompt', isMeta: true, timestamp: ts,
    origin: { kind: 'peer', from: 'uds:/tmp/cc-socks/1.sock', name: 'peer-a1' },
    prompt: `<cross-session-message from="uds:/tmp/cc-socks/1.sock" from-name="peer-a1">\n${text}`,
  },
});
const taskNotif = (ts = '2026-01-02T03:04:14.000Z') => ({
  type: 'attachment', timestamp: ts, cwd: '/home/dev/synthetic-repo',
  attachment: {
    type: 'queued_command', commandMode: 'task-notification', timestamp: ts,
    prompt: '<task-notification>\n<task-id>abc123</task-id>\n<tool-use-id>toolu_01x</tool-use-id>\n</task-notification>',
  },
});

const UUID = (n) => `${String(n).repeat(8)}-0000-4000-8000-000000000000`;

// A throwaway live store: HOME points at it, so os.homedir()/.claude/projects is
// the temp tree. `sessions` is ordered oldest-first and the mtimes are stamped
// to match, so "most recent session first" is deterministic rather than a race.
//
// The stamp is never EARLIER than the log's own last timestamp, because a real
// log's mtime is its last write — and --search leans on exactly that fact for
// its --since skip. A fixture that broke the invariant would fail the tool for a
// property no real store has.
function makeStore(sessions) {
  const home = fs.mkdtempSync(path.join(os.tmpdir(), 'cctranscript-store-'));
  const dir = path.join(home, '.claude', 'projects', '-home-dev-synthetic-repo');
  fs.mkdirSync(dir, { recursive: true });
  let clock = Date.UTC(2026, 0, 2) / 1000;
  for (const [id, entries] of sessions) {
    const f = path.join(dir, `${id}.jsonl`);
    fs.writeFileSync(f, entries.map((o) => JSON.stringify(o)).join('\n') + '\n');
    const last = Math.max(0, ...entries.map((e) => Date.parse(e.timestamp) / 1000 || 0));
    const t = Math.max(clock, last);
    fs.utimesSync(f, t, t);
    clock += 86400;
  }
  return home;
}
// TZ is pinned to UTC so a date bound means the same day on every host: since
// 210/580 (CS5) --since/--until are local days whatever --utc says, so --utc no
// longer pins them. runInEnv sets another zone where a test needs one.
function runInEnv(home, env, ...flags) {
  return execFileSync('node', [SCRIPT, '--repo', 'synthetic-repo', ...flags],
    { encoding: 'utf8', env: { ...process.env, TZ: 'UTC', HOME: home, ...env }, maxBuffer: 96 * 1024 * 1024 });
}
const runIn = (home, ...flags) => runInEnv(home, {}, ...flags);
const searchJson = (home, ...flags) => JSON.parse(runIn(home, '--json', ...flags));
// Exit status + stderr for the argument-error cases.
function failIn(home, ...flags) {
  try { runIn(home, ...flags); return { code: 0, err: '' }; }
  catch (e) { return { code: e.status, err: String(e.stderr) }; }
}

// --- mid-turn messages (queued_command) ----------------------------------
// A message typed while a turn is already in flight never becomes a real
// type:"user" record — it lands as type:"attachment" · attachment.type:
// "queued_command" (board item 210/100). These tests exercise the fix end to
// end: readTurns must surface a human one as its own citable turn, must never
// surface a peer's cross-session message or a harness task notification as if
// the principal typed them, and --search (which shares readTurns) must find
// the former without help from --tools.

function midTurnFile(lines) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'cctranscript-mid-'));
  const file = path.join(dir, 'session.jsonl');
  fs.writeFileSync(file, lines.map((o) => JSON.stringify(o)).join('\n') + '\n');
  return file;
}

test('readTurns: a human mid-turn message becomes its own you-mid turn', () => {
  const file = midTurnFile([
    you('first ask'),
    calls('Bash', { command: 'sleep 1' }),
    midTurn('typed while Claude was still working'),
    claude('here is the answer'),
  ]);
  const { turns } = cc.readTurns(file, { tools: true });
  assert.deepEqual(turns.map((t) => t.role), ['you', 'tool', 'you-mid', 'claude']);
  assert.equal(turns[2].text, 'typed while Claude was still working');
});

test('readTurns: a pre-origin-tag mid-turn message is read the same way', () => {
  // Confirmed against the live store (2026-09-18): every sampled record in this
  // shape (no origin field at all, prompt as content blocks) predates the
  // origin tag but carries plain typed text, never a wrapper — so it counts.
  const file = midTurnFile([you('ask'), legacyMidTurn('older-shaped mid-turn text'), claude('reply')]);
  const { turns } = cc.readTurns(file);
  assert.deepEqual(turns.map((t) => t.role), ['you', 'you-mid', 'claude']);
  assert.equal(turns[1].text, 'older-shaped mid-turn text');
});

test('readTurns: a peer cross-session message is not read, and a task notification is harness, never the principal', () => {
  const file = midTurnFile([
    you('ask'), peerMsg('another session handing off work'), taskNotif(), claude('reply'),
  ]);
  const { turns } = cc.readTurns(file);
  // The peer message appears under no role at all. The task notification is
  // harness text (210/260) — never 'you' or 'you-mid'. This is the defect's
  // Third channel warning turned into a guard: a fix that widens the net must
  // not also widen it onto text the principal never typed.
  assert.deepEqual(turns.map((t) => t.role), ['you', 'harness', 'claude']);
  const allText = turns.map((t) => t.text).join('\n');
  assert.ok(!allText.includes('handing off work'));
  assert.ok(turns.every((t) => t.role !== 'you-mid'));
});

test('numberTurns: a mid-turn message gets its own ref WITHOUT opening a new exchange or bumping N', () => {
  // N/N.M refs are already quoted in committed records — a mid-turn message
  // must never shift one. It earns its own N+K ref (K resets per exchange)
  // and Claude's M keeps counting exactly as if it weren't there.
  const file = midTurnFile([
    you('first ask'), claude('first answer'),
    midTurn('typed mid-turn, still inside exchange 1'), claude('second answer, still 1.2'),
  ]);
  const { turns } = cc.readTurns(file);
  cc.numberTurns(turns);
  assert.deepEqual(turns.map((t) => t.ref), ['1', '1.1', '1+1', '1.2']);
});

test('numberTurns: K resets at each new prompt; multiple mid-turn messages in one exchange count up', () => {
  const file = midTurnFile([
    you('ask one'), midTurn('mid A'), midTurn('mid B'), claude('answer one'),
    you('ask two'), midTurn('mid C'), claude('answer two'),
  ]);
  const { turns } = cc.readTurns(file);
  cc.numberTurns(turns);
  assert.deepEqual(turns.map((t) => t.ref), ['1', '1+1', '1+2', '1.1', '2', '2+1', '2.1']);
});

test('numberTurns: a session\'s existing you/claude refs are byte-identical whether or not it holds mid-turn messages', () => {
  // The load-bearing guarantee the coordinator asked for: reading a channel
  // this tool never used to read must not retroactively change what an
  // existing "exchange 7" / "reply 7.2" citation resolves to.
  const withoutMid = midTurnFile([
    you('first ask'), claude('first answer'),
    you('second ask'), claude('second answer a'), claude('second answer b'),
  ]);
  const baseline = cc.numberTurns(cc.readTurns(withoutMid).turns)
    .filter((t) => t.role === 'you' || t.role === 'claude')
    .map((t) => ({ role: t.role, ref: t.ref, text: t.text }));

  // The identical you/claude turns, with mid-turn messages spliced in wherever
  // Claude could plausibly still have been working — before, between and
  // after replies, in both exchanges.
  const withMid = midTurnFile([
    you('first ask'), midTurn('typed while Claude answered #1'), claude('first answer'),
    you('second ask'), claude('second answer a'), midTurn('typed between the two replies'),
    claude('second answer b'), midTurn('typed after everything else'),
  ]);
  const turns = cc.numberTurns(cc.readTurns(withMid).turns);
  const withMidRefs = turns.filter((t) => t.role === 'you' || t.role === 'claude')
    .map((t) => ({ role: t.role, ref: t.ref, text: t.text }));

  assert.deepEqual(withMidRefs, baseline,
    'every you/claude ref must be identical with mid-turn records present or absent');

  // The mid-turn turns still get their own refs, distinct from every you/claude
  // ref and never colliding with one.
  assert.deepEqual(turns.filter((t) => t.role === 'you-mid').map((t) => t.ref),
    ['1+1', '2+1', '2+2']);
});

test('CLI: --json marks a mid-turn message with its own role, distinct from a turn-opening prompt', () => {
  const file = midTurnFile([you('ask'), midTurn('typed mid-turn'), claude('reply')]);
  const j = JSON.parse(execFileSync('node', [SCRIPT, '--json', file], { encoding: 'utf8' }));
  assert.deepEqual(j.turns.map((t) => t.role), ['you', 'you-mid', 'claude']);
  assert.equal(j.turns[1].text, 'typed mid-turn');
});

test('CLI: the human render labels a mid-turn message apart from a turn-opening prompt', () => {
  const file = midTurnFile([you('opening prompt text'), midTurn('mid-turn text'), claude('reply text')]);
  const out = execFileSync('node', [SCRIPT, '--no-color', file], { encoding: 'utf8' });
  assert.match(out, /Mid-turn/);
  assert.match(out, /\bYou\b/);
  // The label is on the turn that carries the mid-turn text, not on the prompt.
  const lines = out.split('\n');
  const midLine = lines.findIndex((l) => l.includes('Mid-turn'));
  const bodyNear = lines.slice(midLine, midLine + 6).join('\n');
  assert.match(bodyNear, /mid-turn text/);
});

test('search: a mid-turn message is found by default, with no --tools needed', () => {
  const home = makeStore([[UUID(1), [
    you('unrelated'), midTurn('the term wharescan appears only here'), claude('done'),
  ]]]);
  const j = searchJson(home, '--search', 'wharescan');
  assert.equal(j.meta.hits, 1);
  assert.equal(j.sessions[0].hits[0].role, 'you-mid');
  assert.deepEqual(j.meta.layersSearched, ['prompts', 'replies']);   // no widening needed
});

test('search: a peer message never produces a hit, and a task notification only as harness', () => {
  const home = makeStore([[UUID(1), [
    you('ask'), peerMsg('the term shelfscan is peer-only text'), taskNotif(), claude('reply'),
  ]]]);
  assert.equal(searchJson(home, '--search', 'shelfscan').meta.hits, 0);
  const tn = searchJson(home, '--search', 'task-id');
  assert.equal(tn.sessions[0].hits.length, 1);
  assert.equal(tn.sessions[0].hits[0].role, 'harness');
});

test('--list: a session whose only prompt-shaped text is a mid-turn message still shows one', () => {
  // A resumed session can plausibly hold no real type:"user" record ahead of a
  // mid-turn interruption; firstUserPromptText must not come back blank when
  // the only principal-authored text in the log arrived this way.
  const file = midTurnFile([claude('a reply with no prompt in this log'), midTurn('the only typed text here')]);
  const out = JSON.parse(execFileSync('node', [SCRIPT, '--json', '--list', file], { encoding: 'utf8' }));
  assert.equal(out[0].firstPrompt, 'the only typed text here');
});

// --- harness text in type:"user" records (board item 210/250) -------------
// A background task's notification, a record the harness marks isMeta, and an
// injected browser-instruction block all arrive in type:"user" records. They
// used to be read as the principal's prompts and counted as such.

const taskNotifUser = (ts = '2026-01-02T03:04:14.000Z') => ({
  type: 'user', timestamp: ts, cwd: '/home/dev/synthetic-repo',
  message: { role: 'user', content: '<task-notification>\n<task-id>abc123</task-id>\n<summary>Background job "build" finished</summary>\n</task-notification>' },
});
const metaUser = (text, ts = '2026-01-02T03:04:15.000Z') => ({
  type: 'user', isMeta: true, timestamp: ts, cwd: '/home/dev/synthetic-repo',
  message: { role: 'user', content: [{ type: 'text', text }] },
});
const BROWSER_BLOCK = '<browser_instruction>\n# Synthetic browser extension\nUse the tabs tool first.\n</browser_instruction>';

test('classifyUserRecord: a prompt, harness text and nothing are told apart', () => {
  const rec = (content, extra = {}) => ({ type: 'user', message: { role: 'user', content }, ...extra });
  assert.deepEqual(cc.classifyUserRecord(rec('  a plain ask ')), { kind: 'prompt', text: 'a plain ask' });
  assert.equal(cc.classifyUserRecord(rec('   ')), null);
  assert.equal(cc.classifyUserRecord(rec([{ type: 'text', text: '' }])), null);
  // Wholly a harness wrapper → harness, with the raw text kept whole.
  const tn = '<task-notification><summary>done</summary></task-notification>';
  assert.deepEqual(cc.classifyUserRecord(rec(tn)), { kind: 'harness', text: tn });
  assert.equal(cc.classifyUserRecord(rec('<local-command-stdout>ok</local-command-stdout>')).kind, 'harness');
  assert.equal(cc.classifyUserRecord(rec('<system-reminder>x</system-reminder>')).kind, 'harness');
  // isMeta is harness whatever the text says.
  assert.equal(cc.classifyUserRecord(rec('Make sure the roadmap is updated.', { isMeta: true })).kind, 'harness');
  // A browser instruction joined onto a real prompt: still a prompt, block removed.
  assert.deepEqual(cc.classifyUserRecord(rec(`${BROWSER_BLOCK}\nShip it`)), { kind: 'prompt', text: 'Ship it' });
  // ...and a lone one is harness.
  assert.equal(cc.classifyUserRecord(rec(BROWSER_BLOCK)).kind, 'harness');
  // The principal's own slash command stays theirs; so does a prompt that merely
  // quotes a wrapper (only the browser instruction is ever taken out of one).
  assert.equal(cc.classifyUserRecord(rec('<command-name>/clear</command-name>')).kind, 'prompt');
  const quoted = 'why does <system-reminder>x</system-reminder> show up?';
  assert.deepEqual(cc.classifyUserRecord(rec(quoted)), { kind: 'prompt', text: quoted });
});

// --- 160/880: what the classifier assumes, in both directions ---------------
// The assumption-bearing shapes of the 2026-10-17 cold pass (its HC5 rows),
// asserted as the CURRENT behaviour so a change in the harness's shapes, or in
// this classifier, shows up here rather than in a quietly wrong render.

test('classifyUserRecord: the assumption-bearing shapes, as they behave today', () => {
  const rec = (content) => ({ type: 'user', message: { role: 'user', content } });
  const TN = '<task-notification><summary>done</summary></task-notification>';
  const SR = '<system-reminder>a note</system-reminder>';
  // Row 33: a lone pasted wrapper with no other words is harness, however it got there.
  assert.equal(cc.classifyUserRecord(rec(SR)).kind, 'harness');
  // Row 15: a non-browser wrapper riding on a prompt stays in the prompt's text.
  // The census (160/880, HC2) found none injected that way: they are mentions.
  assert.deepEqual(cc.classifyUserRecord(rec(`${TN} then an ask`)), { kind: 'prompt', text: `${TN} then an ask` });
  // Row 45: the same across two text blocks.
  assert.equal(cc.classifyUserRecord(rec([{ type: 'text', text: SR }, { type: 'text', text: 'the ask' }])).kind, 'prompt');
  // Rows 19-25: a malformed wrapper is not recognised, so the record is a prompt.
  for (const bad of ['<TASK-NOTIFICATION>x</TASK-NOTIFICATION>', '<task-notification/>', '<task-notification>unclosed',
    '</task-notification>', '<task-notification-x>x</task-notification-x>']) {
    assert.equal(cc.classifyUserRecord(rec(bad)).kind, 'prompt', bad);
  }
  // Rows 35/36: a quoted system reminder is kept, a quoted browser block is not.
  assert.equal(cc.classifyUserRecord(rec('why does <system-reminder>x</system-reminder> show up?')).text,
    'why does <system-reminder>x</system-reminder> show up?');
  assert.equal(cc.classifyUserRecord(rec('why <browser_instruction>x</browser_instruction> show?')).text, 'why   show?');
});

test('renderCommand: the principal\'s slash command reads as /name args', () => {
  assert.equal(cc.renderCommand('<command-message>foo</command-message>\n<command-name>/foo</command-name>\n<command-args>do the thing</command-args>'),
    '/foo do the thing');
  assert.equal(cc.renderCommand('<command-name>/clear</command-name>\n<command-args></command-args>'), '/clear');
  assert.equal(cc.renderCommand('<command-name>clear</command-name>'), '/clear');
  // Any other text in the record follows the command; a text with no command is untouched.
  assert.equal(cc.renderCommand('<command-name>/x</command-name> plus words'), '/x\nplus words');
  assert.equal(cc.renderCommand('just words'), 'just words');
  assert.equal(cc.renderCommand('<command-name></command-name>'), '<command-name></command-name>');
});

test('a slash command with typed arguments renders as /name args, in the transcript and the --list label', () => {
  const cmd = '<command-message>foo</command-message>\n<command-name>/foo</command-name>\n<command-args>make sure the roadmap is updated</command-args>';
  const file = midTurnFile([{ type: 'user', timestamp: '2026-01-02T03:04:05.000Z', message: { role: 'user', content: cmd } }, claude('ok')]);
  const turn = cc.readTurns(file).turns.find((t) => t.role === 'you');
  assert.equal(turn.text, '/foo make sure the roadmap is updated');
  assert.equal(cc.firstUserPromptText(file), '/foo make sure the roadmap is updated');
});

test('readTurns: a task notification and a meta record are harness, not you', () => {
  const file = midTurnFile([
    you('first ask'), claude('first reply'),
    taskNotifUser(), claude('noted the build finished'),
    metaUser('skill body the harness injected'), claude('using the skill'),
    you('second ask'),
  ]);
  const { turns } = cc.readTurns(file);
  assert.deepEqual(turns.map((t) => t.role),
    ['you', 'claude', 'harness', 'claude', 'harness', 'claude', 'you']);
  assert.match(turns[2].text, /^<task-notification>/);       // whole, unclipped
  assert.equal(turns[4].text, 'skill body the harness injected');
});

test('numberTurns: harness text keeps the exchange number it always had, so no later ref moves', () => {
  const file = midTurnFile([
    you('first ask'), claude('a'), taskNotifUser(), claude('b'), you('second ask'), claude('c'),
  ]);
  const turns = cc.numberTurns(cc.readTurns(file).turns);
  assert.deepEqual(turns.map((t) => t.ref), ['1', '1.1', '2', '2.1', '3', '3.1']);
  assert.deepEqual(turns.map((t) => t.role), ['you', 'claude', 'harness', 'claude', 'you', 'claude']);
});

test('readTurns: a browser instruction joined onto a real prompt is not part of the prompt text', () => {
  const file = midTurnFile([you(`${BROWSER_BLOCK}\nWhat is on the board today?`), claude('reply')]);
  const { turns } = cc.readTurns(file);
  assert.deepEqual(turns.map((t) => t.role), ['you', 'claude']);
  assert.equal(turns[0].text, 'What is on the board today?');
});

test('CLI: --json gives harness text its own role and the full text; the header counts it apart from you', () => {
  const file = midTurnFile([
    you('first ask'), claude('a'), taskNotifUser(), claude('b'), metaUser('meta body'), you('second ask'),
  ]);
  const j = JSON.parse(execFileSync('node', [SCRIPT, '--json', file], { encoding: 'utf8' }));
  assert.deepEqual(j.turns.map((t) => [t.role, t.ref]),
    [['you', '1'], ['claude', '1.1'], ['harness', '2'], ['claude', '2.1'], ['harness', '3'], ['you', '4']]);
  assert.match(j.turns[2].text, /<summary>Background job "build" finished<\/summary>/);
  const out = execFileSync('node', [SCRIPT, '--no-color', file], { encoding: 'utf8' });
  assert.match(out, /2 you · 2 Claude · 0 mid-turn · 2 harness/);
});

test('CLI: the human render shows harness text on the left, labelled and clipped to a line', () => {
  const long = 'x'.repeat(400);
  const file = midTurnFile([you('ask'), metaUser(`first line\nsecond line ${long}`), claude('reply')]);
  const out = execFileSync('node', [SCRIPT, '--no-color', '--width', '80', file], { encoding: 'utf8' });
  const lines = out.split('\n');
  const at = lines.findIndex((l) => l.includes('Harness'));
  assert.ok(at > 0, 'a Harness label is printed');
  assert.match(lines[at], /^ ◦ Harness 2/);                  // left side, hollow icon, its exchange number
  assert.match(lines[at - 1], /◦ 2 ──$/);                     // the numbered rule, in the harness glyph
  assert.match(lines[at + 1], /first line second line/);       // collapsed to one line
  assert.match(lines[at + 1], /…/);
  assert.doesNotMatch(out, new RegExp(long));                  // not the whole 400 characters
});

// --- the same notification arriving as an attachment (board item 210/260) ---
// One role for one event: a task notification reads as harness whether the
// harness wrote it as a user record or as an attachment · queued_command. The
// rest differs on purpose: the attachment has no number, no rule and no ref.

const noteAtt = (id, extra = {}, ts = '2026-01-02T03:04:16.000Z') => ({
  type: 'attachment', timestamp: ts, cwd: '/home/dev/synthetic-repo',
  attachment: {
    type: 'queued_command', commandMode: 'task-notification',
    prompt: `<task-notification>\n<task-id>${id}</task-id>\n<status>completed</status>\n<summary>Synthetic job ${id} finished</summary>\n</task-notification>`,
    ...extra,
  },
});

test('isNotificationQueuedCommand: only a task-notification queued_command, origin absent or its own', () => {
  const qc = (x) => ({ type: 'queued_command', commandMode: 'task-notification', prompt: '<task-notification>x</task-notification>', ...x });
  assert.equal(cc.isNotificationQueuedCommand(qc({})), true);
  assert.equal(cc.isNotificationQueuedCommand(qc({ origin: { kind: 'task-notification', producer: 'session-task' } })), true);
  // Not claimed: a peer's message, a typed prompt, an unknown mode or origin, another attachment type.
  assert.equal(cc.isNotificationQueuedCommand(qc({ commandMode: 'prompt', origin: { kind: 'peer' } })), false);
  assert.equal(cc.isNotificationQueuedCommand(qc({ commandMode: 'prompt', origin: { kind: 'human' } })), false);
  assert.equal(cc.isNotificationQueuedCommand(qc({ origin: { kind: 'robot' } })), false);
  assert.equal(cc.isNotificationQueuedCommand(qc({ commandMode: 'bulletin' })), false);
  assert.equal(cc.isNotificationQueuedCommand({ type: 'total_tokens_reminder', commandMode: 'task-notification' }), false);
  assert.equal(cc.isNotificationQueuedCommand(null), false);
});

test('readTurns: an attachment notification reads as harness, inline, never as you or mid-turn', () => {
  const file = midTurnFile([
    you('first ask'), claude('first reply'),
    noteAtt('aaa', { origin: { kind: 'task-notification', producer: 'session-task' } }),
    claude('noted'),
    noteAtt('bbb'),
  ]);
  const { turns } = cc.readTurns(file);
  assert.deepEqual(turns.map((t) => t.role), ['you', 'claude', 'harness', 'claude', 'harness']);
  assert.equal(turns[2].inline, true);
  assert.match(turns[2].text, /^<task-notification>/);
});

test('numberTurns: an attachment notification opens no exchange, so every existing ref stays put', () => {
  const plain = [you('first ask'), claude('a'), you('second ask'), claude('b')];
  const withNote = [you('first ask'), claude('a'), noteAtt('aaa'), claude('a2'), you('second ask'), noteAtt('bbb'), claude('b')];
  const before = cc.numberTurns(cc.readTurns(midTurnFile(plain)).turns);
  const after = cc.numberTurns(cc.readTurns(midTurnFile(withNote)).turns);
  assert.deepEqual(before.map((t) => t.ref), ['1', '1.1', '2', '2.1']);
  // Notifications carry no ref; the prompts keep 1 and 2, and replies keep counting under their exchange.
  assert.deepEqual(after.map((t) => t.ref), ['1', '1.1', undefined, '1.2', '2', undefined, '2.1']);
  assert.deepEqual(after.filter((t) => t.role === 'you').map((t) => t.ref), ['1', '2']);
  assert.deepEqual(after.filter((t) => t.inline).map((t) => t.encl), ['1', '2']);
});

test('numberTurns: a user-record notification still takes its number beside an attachment one', () => {
  const file = midTurnFile([you('ask'), claude('a'), taskNotifUser(), noteAtt('aaa'), claude('b'), you('next')]);
  const turns = cc.numberTurns(cc.readTurns(file).turns);
  assert.deepEqual(turns.map((t) => t.ref), ['1', '1.1', '2', undefined, '2.1', '3']);
});

test('--list: a peer message and an attachment notification do not become the first prompt', () => {
  const file = midTurnFile([peerMsg('from another agent'), noteAtt('aaa'), you('the real first ask'), claude('r')]);
  const out = JSON.parse(execFileSync('node', [SCRIPT, '--json', '--list', file], { encoding: 'utf8' }));
  assert.equal(out[0].firstPrompt, 'the real first ask');
});

test('CLI: an attachment notification is a grey Harness line without a rule, counted as harness, null ref in --json', () => {
  const file = midTurnFile([you('ask'), claude('a'), noteAtt('aaa'), claude('b')]);
  const j = JSON.parse(execFileSync('node', [SCRIPT, '--json', file], { encoding: 'utf8' }));
  assert.deepEqual(j.turns.map((t) => [t.role, t.ref]), [['you', '1'], ['claude', '1.1'], ['harness', null], ['claude', '1.2']]);
  assert.match(j.turns[2].text, /Synthetic job aaa finished/);
  const out = execFileSync('node', [SCRIPT, '--no-color', '--width', '80', file], { encoding: 'utf8' });
  assert.match(out, /1 you · 2 Claude · 0 mid-turn · 1 harness/);
  const lines = out.split('\n');
  const at = lines.findIndex((l) => l.includes('Harness'));
  assert.ok(at > 0, 'a Harness label is printed');
  assert.match(lines[at], /^ ◦ Harness /);
  assert.equal(lines[at - 1], '');                            // no rule of any kind above it
  assert.equal(out.split('──\n').length - 1, 1);              // one rule in all: the prompt's
});

test('CLI: an attachment notification is clipped to one line in the human view, whole in --json', () => {
  const long = 'x'.repeat(400);
  const file = midTurnFile([you('ask'), noteAtt('aaa', { prompt: `<task-notification>\nfirst\n${long}</task-notification>` }), claude('b')]);
  const out = execFileSync('node', [SCRIPT, '--no-color', '--width', '80', file], { encoding: 'utf8' });
  const lines = out.split('\n');
  const at = lines.findIndex((l) => l.includes('Harness'));
  assert.match(lines[at + 1], /<task-notification> first x+…$/);
  assert.equal(lines[at + 2], '');
  const j = JSON.parse(execFileSync('node', [SCRIPT, '--json', file], { encoding: 'utf8' }));
  assert.ok(j.turns[1].text.includes(long));
});

test('CLI: a queued record that becomes no turn is counted by shape, never silent (160/991 TN6, TN12)', () => {
  const file = midTurnFile([
    you('ask'),
    noteAtt('aaa', { origin: { kind: 'task-notification-v2' } }),
    noteAtt('bbb', { commandMode: 'task-notice' }),
    noteAtt('ccc', { prompt: '  ' }),
    noteAtt('ddd', { commandMode: undefined, origin: { kind: 'coordinator' } }),
    peerMsg('one'), peerMsg('two'),
    midTurn('a real one'), noteAtt('eee'), claude('b'),
  ]);
  const j = JSON.parse(execFileSync('node', [SCRIPT, '--json', file], { encoding: 'utf8' }));
  assert.deepEqual(j.turns.map((t) => t.role), ['you', 'you-mid', 'harness', 'claude']);
  assert.deepEqual(j.queuedNotShown, { total: 6, byShape: {
    'task-notification/task-notification-v2': 1, 'task-notice/no origin': 1,
    'task-notification/no origin': 1, 'no mode/coordinator': 1, 'prompt/peer': 2 } });
  const out = execFileSync('node', [SCRIPT, '--no-color', file], { encoding: 'utf8' });
  assert.match(out, / 1 mid-turn · 1 harness · 6 queued not shown · /);
  assert.doesNotMatch(out, /task-notification-v2|coordinator/);
});

test('search: an attachment notification is found as harness and reported against the exchange it sits in', () => {
  const home = makeStore([[UUID(1), [you('ask'), claude('a'), noteAtt('zzz9'), claude('b')]]]);
  const j = searchJson(home, '--search', 'job zzz9');
  assert.equal(j.meta.hits, 1);
  assert.equal(j.sessions[0].hits[0].role, 'harness');
  assert.equal(j.sessions[0].hits[0].ref, '1');
  assert.equal(j.sessions[0].hits[0].cited, false);
});

test('CLI: the human render strips a joined browser instruction from the prompt it came with', () => {
  const file = midTurnFile([you(`${BROWSER_BLOCK}\nWhat is on the board today?`), claude('reply')]);
  const out = execFileSync('node', [SCRIPT, '--no-color', file], { encoding: 'utf8' });
  assert.match(out, /What is on the board today\?/);
  assert.doesNotMatch(out, /browser_instruction|Synthetic browser extension/);
});

test('--list: a session that opens with a task notification is labelled by its first real prompt', () => {
  const file = midTurnFile([taskNotifUser(), metaUser('meta body'), you(`${BROWSER_BLOCK}\nthe real first ask`), claude('r')]);
  const out = JSON.parse(execFileSync('node', [SCRIPT, '--json', '--list', file], { encoding: 'utf8' }));
  assert.equal(out[0].firstPrompt, 'the real first ask');
});

test('search: harness text is still found, but reported as harness, never as a prompt', () => {
  const home = makeStore([[UUID(1), [
    you('ask'), metaUser('the term cairnscan is only in injected text'), claude('reply'),
  ]]]);
  const j = searchJson(home, '--search', 'cairnscan');
  assert.equal(j.meta.hits, 1);
  assert.equal(j.sessions[0].hits[0].role, 'harness');
  assert.equal(j.sessions[0].hits[0].ref, '2');
});

test('search: a literal term matches metacharacters literally; --regex treats them as a pattern', () => {
  const home = makeStore([
    [UUID(1), [you('the gate lives in tools/floor.py today')]],
    [UUID(2), [you('a stray sibling named tools/floorZpy')]],
    [UUID(3), [you('and the literal string a.b*c[d] as typed')]],
  ]);
  // '.' stays a full stop: the literal finds the real path and nothing else.
  const lit = searchJson(home, '--search', 'tools/floor.py');
  assert.equal(lit.meta.hits, 1);
  assert.equal(lit.sessions.length, 1);
  assert.equal(lit.sessions[0].session, UUID(1));
  // Same string as a pattern: '.' is a wildcard, so the sibling matches too.
  const re = searchJson(home, '--search', 'tools/floor.py', '--regex');
  assert.equal(re.meta.hits, 2);
  assert.notEqual(lit.meta.hits, re.meta.hits, 'literal and --regex must disagree here');
  // And the other direction: '*' and '[' as characters vs as syntax.
  assert.equal(searchJson(home, '--search', 'a.b*c[d]').meta.hits, 1);
  assert.equal(searchJson(home, '--search', 'a.b*c[d]', '--regex').meta.hits, 0);
});

test('search: case-insensitive by default; --case narrows to the exact casing', () => {
  const home = makeStore([
    [UUID(1), [you('moved the branch to a Worktree first')]],
    [UUID(2), [you('one worktree per session')]],
  ]);
  assert.equal(searchJson(home, '--search', 'worktree').meta.sessionsMatched, 2);
  const strict = searchJson(home, '--search', 'worktree', '--case');
  assert.equal(strict.meta.sessionsMatched, 1);
  assert.equal(strict.sessions[0].session, UUID(2));
});

test('search: a macronised term survives the round trip, and is not confused with the bare vowel', () => {
  // The one measured shortcut this design rejects — decoding the log as latin1 —
  // would make this test fail while halving the sweep. UTF-8 throughout.
  const home = makeStore([
    [UUID(1), [you('the tohutō on Māori place names, e.g. Wairarapa')]],
    [UUID(2), [you('a Maori spelling with no macron at all')]],
  ]);
  const hit = searchJson(home, '--search', 'Māori');
  assert.equal(hit.meta.sessionsMatched, 1);
  assert.equal(hit.sessions[0].session, UUID(1));
  assert.match(hit.sessions[0].hits[0].excerpt, /Māori/);
  // Case folding reaches the macronised letter too, not just ASCII.
  assert.equal(searchJson(home, '--search', 'māori').meta.sessionsMatched, 1);
  assert.equal(searchJson(home, '--search', 'tohutō').meta.hits, 1);
});

test('search: a printed N.M ref resolves to the same turn when the session is reopened with default flags', () => {
  const home = makeStore([[UUID(5), [
    you('first ask'), thinks('unnumbered'), claude('first answer'),
    calls('Bash', { command: 'true' }), claude('the answer that mentions leakscan'),
    you('second ask'), claude('second answer'),
  ]]]);
  const j = searchJson(home, '--search', 'leakscan');
  assert.equal(j.sessions[0].hits.length, 1);
  const { ref, cited } = j.sessions[0].hits[0];
  assert.equal(ref, '1.2');
  assert.equal(cited, true);
  // Reopened with NO flags: the same ref, the same text. Gate-invariance is the
  // whole reason a search ref is worth printing.
  const reopened = JSON.parse(runIn(home, '--json', UUID(5)));
  const turn = reopened.turns.find((t) => t.ref === ref);
  assert.ok(turn, `ref ${ref} must exist in the default render`);
  assert.match(turn.text, /leakscan/);
});

test('search: a turn matching three times is one row with a count of 3', () => {
  const home = makeStore([[UUID(6), [
    you('sizescan then sizescan again and sizescan once more'),
  ]]]);
  const j = searchJson(home, '--search', 'sizescan');
  assert.equal(j.sessions[0].hits.length, 1, 'one row per matching turn, not per match');
  assert.equal(j.sessions[0].hits[0].hits, 3);
  assert.equal(j.meta.hits, 3);
  assert.match(runIn(home, '--no-color', '--search', 'sizescan'), /\(3 hits\)/);
});

test('search: an 800 KB prompt yields one bounded single-line excerpt', () => {
  // No layer is safe to print whole: a pasted blob is a prompt, and the largest
  // prompt measured in the live store is 848 KB.
  const filler = 'lorem ipsum dolor sit amet '.repeat(16000);   // ~430 KB each side
  const home = makeStore([[UUID(7), [you(filler + '\nthe NEEDLE is in here\n' + filler)]]]);
  const j = searchJson(home, '--search', 'NEEDLE');
  const ex = j.sessions[0].hits[0].excerpt;
  assert.ok(!ex.includes('\n'), 'the excerpt is a single line');
  assert.ok(ex.length <= 160, `excerpt must stay within its budget, got ${ex.length}`);
  assert.match(ex, /NEEDLE/);
  assert.match(ex, /^…/); assert.match(ex, /…$/);   // truncated on both sides
  // And the human row honours the resolved width.
  for (const line of runIn(home, '--no-color', '--width', '100', '--search', 'NEEDLE').split('\n')) {
    assert.ok(line.length <= 100, `row overran the width: ${line.length}`);
  }
});

test('search: tool layers are unsearched by default, counted anyway, and --tools finds them', () => {
  const home = makeStore([[UUID(8), [
    you('unrelated prompt'),
    calls('Grep', { pattern: 'harvestscan', path: '/home/dev/synthetic-repo' }),
    returns('matched harvestscan in three files'),
    claude('done'),
  ]]]);
  const off = searchJson(home, '--search', 'harvestscan');
  assert.equal(off.meta.hits, 0);
  assert.equal(off.meta.toolOnlySessions, 1, 'the unsearched layer reports as a count, not silence');
  assert.deepEqual(off.meta.layersSearched, ['prompts', 'replies']);
  assert.match(runIn(home, '--no-color', '--search', 'harvestscan'),
    /Tool output not searched: the term is in 1 session's tool calls or results \(add --tools\)/);
  // A stated zero, not an absent line, when the term really isn't there either.
  assert.match(runIn(home, '--no-color', '--search', 'nowhere-at-all'),
    /Tool output not searched: no session holds the term there either/);

  const on = searchJson(home, '--search', 'harvestscan', '--tools');
  assert.equal(on.meta.hits, 2);                       // the call's input and the result
  assert.deepEqual(on.sessions[0].hits.map((h) => h.role), ['tool', 'result']);
  // A tool hit has no citable ref of its own: it cites the exchange it sits in.
  assert.deepEqual(on.sessions[0].hits.map((h) => h.ref), ['1', '1']);
  assert.deepEqual(on.sessions[0].hits.map((h) => h.cited), [false, false]);
  assert.deepEqual(on.meta.layersSearched, ['prompts', 'replies', 'tools']);
});

test('search: --tools reads the whole tool call, not the one-line render summary', () => {
  // toolSummary keeps ONE field for the transcript; a search that read only that
  // would answer "no" for a filename sitting in any of the others.
  const long = 'x'.repeat(400);
  const home = makeStore([[UUID(9), [
    you('go'), calls('Bash', { command: `echo ${long}`, description: 'run publishscan' }),
  ]]]);
  assert.equal(cc.toolSummary('Bash', { command: 'echo hi', description: 'run publishscan' }),
    'Bash  echo hi');                                   // the render's view: one field
  assert.match(cc.toolSearchText('Bash', { command: 'echo hi', description: 'run publishscan' }),
    /publishscan/);                                     // the search's view: all of it
  assert.equal(searchJson(home, '--search', 'publishscan', '--tools').meta.hits, 1);
});

test('search: --think does not widen the search, because the log holds no thinking text', () => {
  const home = makeStore([[UUID(1), [
    you('go'), thinks('a stampscan thought no current log would carry'), claude('done'),
  ]]]);
  for (const flags of [[], ['--think'], ['--full']]) {
    const j = searchJson(home, '--search', 'stampscan', ...flags);
    assert.equal(j.meta.hits, 0, `--think widened the search under ${flags.join(' ') || 'default'}`);
    assert.equal(j.meta.thinkingSearched, false);
    assert.ok(!j.meta.layersSearched.includes('thinking'));
  }
  // And the man page says why, rather than leaving a flag that silently does nothing.
  const page = fs.readFileSync(path.join(__dirname, 'man', 'cctranscript.1'), 'utf8');
  assert.match(page, /cannot widen a search/);
  assert.match(page, /31,800\nthinking blocks exactly/);
  assert.match(page, /carry any text, all of them between 2026-06-05 and 2026-07-04/);
});

test('search: --since/--until filter on each turn\'s own timestamp, not the file mtime', () => {
  // A session that spans the --until bound must return only its in-window hits:
  // mtime is last-activity, so filtering candidates on it alone would drift from
  // ccrepo(1)'s per-message meaning. runIn's TZ=UTC pins the day boundary.
  const home = makeStore([[UUID(2), [
    you('reviewscan on the second', '2026-01-02T12:00:00.000Z'),
    claude('reviewscan again on the fifth', '2026-01-05T12:00:00.000Z'),
  ]]]);
  const all = searchJson(home, '--utc', '--search', 'reviewscan');
  assert.equal(all.meta.hits, 2);
  const early = searchJson(home, '--utc', '--search', 'reviewscan', '--until', '20260103');
  assert.equal(early.meta.hits, 1);
  assert.equal(early.sessions[0].hits[0].ref, '1');
  const late = searchJson(home, '--utc', '--search', 'reviewscan', '--since', '2026-01-04');
  assert.equal(late.meta.hits, 1, 'dashes are tolerated in the date');
  assert.equal(late.sessions[0].hits[0].ref, '1.1');
  // The file was NOT skipped on mtime for --until: its last activity is after
  // the bound, and a long session can start before one and end after it.
  assert.equal(early.meta.sessionsSwept, 1);
  assert.equal(early.meta.skippedOutOfRange, 0);
});

test('search: --since skips a file whose last activity precedes the window, and counts the skip', () => {
  const home = makeStore([
    [UUID(3), [you('linkscan, long ago', '2026-01-02T12:00:00.000Z')]],
    [UUID(4), [you('linkscan, recently', '2026-01-03T12:00:00.000Z')]],
  ]);
  const j = searchJson(home, '--utc', '--search', 'linkscan', '--since', '20260103');
  assert.equal(j.meta.hits, 1);
  assert.equal(j.meta.sessionsSwept, 1);
  assert.equal(j.meta.skippedOutOfRange, 1);   // a pure optimisation, still reported
  assert.match(runIn(home, '--no-color', '--utc', '--search', 'linkscan', '--since', '20260103'),
    /1 session\(s\) skipped: last activity precedes --since/);
});

test('search: --json carries hits, refs and a meta block whose zeros all print', () => {
  const home = makeStore([[UUID(1), [you('pathscan here'), claude('and pathscan there')]]]);
  const j = searchJson(home, '--search', 'pathscan');
  for (const k of ['term', 'regex', 'caseSensitive', 'source', 'layersSearched',
    'thinkingSearched', 'subagentLogsSearched', 'privacy', 'gateBypassed',
    'boundsTimezone', 'since', 'until', 'timezone', 'materialise', 'top',
    'truncatedSessions', 'truncatedRows', 'sessionsInScope', 'sessionsSwept',
    'sessionsParsed', 'sessionsMatched', 'hits', 'skippedEvicted',
    'skippedOutOfRange', 'unreadable', 'toolOnlySessions', 'elapsedMs']) {
    assert.ok(k in j.meta, `meta.${k} must print on every run, zero included`);
  }
  assert.equal(j.meta.skippedEvicted, 0);      // a known zero prints as one
  assert.equal(j.meta.truncatedRows, 0);
  const [s] = j.sessions;
  for (const k of ['session', 'repo', 'cwd', 'lastActivity', 'hits']) assert.ok(k in s);
  for (const k of ['ref', 'cited', 'role', 'timestamp', 'excerpt', 'hits']) assert.ok(k in s.hits[0]);
});

test('search: the whole-file gate is the cost control — a swept file that misses is never parsed', () => {
  // This is the regression guard for the one step the implementation must resist
  // simplifying. Parsing every line of every file costs ~3x the I/O floor for
  // the identical answer, so the guard is structural (how many files were
  // parsed) rather than a wall-clock ratio that would be flaky in CI.
  const sessions = [];
  for (let i = 1; i <= 12; i++) sessions.push([UUID(i % 10) + `-${i}`, [you(`filler ${i}`)]]);
  sessions.push(['aaaaaaaa-0000-4000-8000-00000000000f', [you('the licenscan needle')]]);
  const j = searchJson(makeStore(sessions), '--search', 'licenscan');
  assert.equal(j.meta.sessionsInScope, 13);
  assert.equal(j.meta.sessionsSwept, 13);
  assert.equal(j.meta.sessionsParsed, 1, 'only the file that survived the gate may be parsed');
  assert.equal(j.meta.hits, 1);
});

test('search: --top truncates per level and prints what it hid', () => {
  const home = makeStore([
    [UUID(1), [you('signscan d')]],
    [UUID(2), [you('signscan e')]],
    [UUID(3), [you('signscan a'), claude('signscan b'), claude('signscan c')]],
  ]);
  const j = searchJson(home, '--search', 'signscan', '--top', '2');
  assert.equal(j.sessions.length, 2);
  assert.equal(j.meta.truncatedSessions, 1);
  assert.equal(j.meta.truncatedRows, 1);       // the 3-row session keeps 2
  // The counters above the cut still describe the whole sweep, not the slice.
  assert.equal(j.meta.sessionsMatched, 3);
  assert.match(runIn(home, '--no-color', '--search', 'signscan', '--top', '2'),
    /--top 2: 1 session\(s\) and 1 row\(s\) hidden/);
});

test('search: sessions are most-recent-first, hits chronological within one', () => {
  const home = makeStore([
    [UUID(1), [you('secretscan, older session')]],
    [UUID(2), [you('secretscan, first turn', '2026-01-02T01:00:00.000Z'),
               claude('secretscan, second turn', '2026-01-02T02:00:00.000Z')]],
  ]);
  const j = searchJson(home, '--search', 'secretscan');
  assert.deepEqual(j.sessions.map((s) => s.session), [UUID(2), UUID(1)]);
  assert.deepEqual(j.sessions[0].hits.map((h) => h.ref), ['1', '1.1']);
});

test('search: bad arguments exit 2 with the reason, never a silent empty result', () => {
  const home = makeStore([[UUID(1), [you('anything')]]]);
  const bad = [
    [['--search', '('], ['--regex'], /not a valid regular expression/],
    [['--search', 'x', '--since', 'yesterday'], [], /--since takes a date as YYYYMMDD/],
    [['--search', 'x', '--until', '2026-1-2'], [], /--until takes a date as YYYYMMDD/],
    [['--search', 'x', '--top', '0'], [], /--top must be a positive integer/],
    [['--search', ''], [], /--search needs a term/],
    // 210/580: a trailing --search, and a value flag followed by one of the
    // tool's own flags, are bad arguments too (CS2, CS10).
    [['--search'], [], /--search needs a value; it was the last argument/],
    [['--search', '--json'], [], /--search needs a value, but the next argument is the flag --json/],
    [['--since', '--search', 'x'], [], /--since needs a value, but the next argument is the flag --search/],
    [['--search', 'x', '--top'], [], /--top needs a value; it was the last argument/],
  ];
  for (const [args, extra, re] of bad) {
    const { code, err } = failIn(home, ...args, ...extra);
    assert.equal(code, 2, `expected exit 2 for ${args.join(' ')}`);
    assert.match(err, re);
  }
  // A search that finds nothing is an answer, not a failure.
  assert.equal(failIn(home, '--search', 'definitely-not-present').code, 0);
});

test('search: --list alongside --search is redundant, not contradictory — accepted in silence', () => {
  const home = makeStore([[UUID(1), [you('a floorfleet mention')]]]);
  const shape = (s) => { const j = JSON.parse(s); delete j.meta.elapsedMs; return j; };
  assert.deepEqual(shape(runIn(home, '--json', '--list', '--search', 'floorfleet')),
    shape(runIn(home, '--json', '--search', 'floorfleet')));
});

test('search: a session argument narrows the sweep to that one session', () => {
  const home = makeStore([
    [UUID(1), [you('datescan over here')]],
    [UUID(2), [you('datescan over there')]],
  ]);
  assert.equal(searchJson(home, '--search', 'datescan').meta.sessionsInScope, 2);
  const one = searchJson(home, '--search', 'datescan', UUID(2));
  assert.equal(one.meta.sessionsInScope, 1);
  assert.equal(one.sessions[0].session, UUID(2));
});

test('search: an evicted archive mirror is skipped and counted; --materialise reads it', () => {
  const { dest } = makeArchive();
  const flags = ['--json', '--dest', dest, '--repo', 'synthetic-repo', '--search', 'null check'];
  const evictedEnv = { ...process.env, CCARCHIVE_SIMULATE_DATALESS: ARCHIVE_UUID };
  const skipped = JSON.parse(execFileSync('node', [SCRIPT, ...flags], { encoding: 'utf8', env: evictedEnv }));
  assert.equal(skipped.meta.skippedEvicted, 1);
  assert.equal(skipped.meta.sessionsSwept, 0);
  assert.equal(skipped.meta.hits, 0);
  assert.equal(skipped.sessions.length, 0);
  assert.match(execFileSync('node', [SCRIPT, '--no-color', ...flags.slice(1)], { encoding: 'utf8', env: evictedEnv }),
    /1 mirror\(s\) not searched \(evicted\); --materialise reads them/);

  const forced = JSON.parse(execFileSync('node', [SCRIPT, ...flags, '--materialise'],
    { encoding: 'utf8', env: evictedEnv }));
  assert.equal(forced.meta.materialise, true);
  assert.equal(forced.meta.skippedEvicted, 0);
  assert.equal(forced.meta.sessionsSwept, 1);
  assert.equal(forced.meta.hits, 2);      // the fixture says it in a prompt and a reply
  assert.equal(forced.meta.source, 'archive');
});

test('search: the archive is searched through the gzip, same answer as the live log', () => {
  const { dest } = makeArchive();
  const j = JSON.parse(execFileSync('node',
    [SCRIPT, '--json', '--dest', dest, '--repo', 'synthetic-repo', '--search', 'null check'],
    { encoding: 'utf8' }));
  assert.equal(j.meta.source, 'archive');
  assert.equal(j.meta.hits, 2);
  assert.deepEqual(j.sessions[0].hits.map((h) => h.ref), ['1', '1.1']);
});

// --- search units --------------------------------------------------------

test('escapeRegex neutralises every metacharacter that could change a literal search', () => {
  const re = new RegExp(cc.escapeRegex('a.b*c[d]+e(f)?^$|{g}\\h'));
  assert.ok(re.test('a.b*c[d]+e(f)?^$|{g}\\h'));
  assert.ok(!re.test('axbbcd'));
});

test('rawForms covers the shapes a literal takes inside a raw .jsonl line', () => {
  assert.deepEqual(cc.rawForms('plain'), ['plain']);          // nothing to escape
  assert.ok(cc.rawForms('say "hi"').includes('say \\"hi\\"'));
  assert.ok(cc.rawForms('Māori').includes('M\\u0101ori'));     // the rare escaped spelling
  assert.ok(cc.rawForms('Māori').includes('Māori'));           // and the common raw one
});

test('scanText returns the first match and the total count, and survives an empty match', () => {
  assert.deepEqual(cc.scanText(/ab/, 'xxabyyab'), { count: 2, at: 2, len: 2 });
  assert.deepEqual(cc.scanText(/zz/, 'nothing'), { count: 0, at: -1, len: 0 });
  // A pattern that matches the empty string would never advance without the guard.
  assert.equal(cc.scanText(/a*/, 'baa').count, 3);   // '' at 0, 'aa' at 1, '' at 3
});

test('excerptAround centres on the match, collapses whitespace, and stays inside the budget', () => {
  const long = 'a'.repeat(500) + ' TERM ' + 'b'.repeat(500);
  const ex = cc.excerptAround(long, 501, 4, 40);
  assert.ok(ex.length <= 40, `got ${ex.length}`);
  assert.match(ex, /TERM/);
  assert.equal(ex[0], '…');
  assert.equal(ex[ex.length - 1], '…');
  // Short enough to print whole: no ellipses, whitespace collapsed to one line.
  assert.equal(cc.excerptAround('one\n\ttwo   three', 5, 3, 40), 'one two three');
});

// --- documentation convention (REPO-STANDARD: concise --help + a man page) --

test('--help is a concise digest that points at the man page', () => {
  const help = execFileSync('node', [SCRIPT, '-h'], { encoding: 'utf8' });
  // A one-screen digest: fits a standard 24-row terminal (trimEnd drops the
  // trailing newline console.log adds, so this counts content lines).
  assert.ok(help.trimEnd().split('\n').length <= 24, '--help should stay a one-screen digest');
  assert.match(help, /man cctranscript/, '--help must point at the full manual');
  for (const opt of ['--repo', '--list', '--full']) assert.ok(help.includes(opt));
});

test('a man page ships and is well-formed roff', () => {
  const page = path.join(__dirname, 'man', 'cctranscript.1');
  assert.ok(fs.existsSync(page), 'instruments/man/cctranscript.1 must exist');
  const roff = fs.readFileSync(page, 'utf8');
  assert.match(roff, /^\.TH CCTRANSCRIPT 1 /m, 'a .TH title line');
  for (const sec of ['NAME', 'SYNOPSIS', 'DESCRIPTION', 'OPTIONS', 'EXAMPLES', 'EXIT STATUS', 'SEE ALSO']) {
    assert.match(roff, new RegExp(`^\\.SH ${sec}`, 'm'), `a ${sec} section`);
  }
});

test('drift guard: every flag --help prints appears in the man page (superset relation)', () => {
  const help = execFileSync('node', [SCRIPT, '-h'], { encoding: 'utf8' });
  const page = fs.readFileSync(path.join(__dirname, 'man', 'cctranscript.1'), 'utf8');
  // Roff hyphenates flags as \-\-flag; normalise the page before matching.
  const pageFlat = page.replace(/\\-/g, '-');
  const flags = [...new Set(help.match(/--[\w-]+/g))];
  assert.ok(flags.length >= 8, `expected a real flag list, got ${flags.length}`);
  for (const flag of flags) {
    assert.ok(pageFlat.includes(flag), `man page must document ${flag} (--help is the digest, the page the superset)`);
  }
});

// --- 210/580: the cold-pass findings CS1–CS14 -----------------------------
// Each test below failed against the tool as it stood before 210/580.

const jsonLine = (o) => JSON.stringify(o);
// A live store whose log lines are written as given: the emoji test needs a
// line JSON.stringify would never write (an escaped surrogate pair).
function makeRawStore(sessions) {
  const home = fs.mkdtempSync(path.join(os.tmpdir(), 'cctranscript-raw-'));
  const dir = path.join(home, '.claude', 'projects', '-home-dev-synthetic-repo');
  fs.mkdirSync(dir, { recursive: true });
  for (const [id, lines] of sessions) fs.writeFileSync(path.join(dir, `${id}.jsonl`), lines.join('\n') + '\n');
  return home;
}

test('search --regex: a quote, a whitespace class across a line break, and anchors all hit (CS1)', () => {
  const home = makeStore([
    [UUID(1), [you('he said "alpha" then\nsecond line here')]],
    [UUID(2), [you('nothing relevant at all')]],
  ]);
  const hits = (pat) => searchJson(home, '--regex', '--search', pat).meta.hits;
  assert.equal(hits('"alpha"'), 1, 'a quoted pattern hits the decoded text');
  assert.equal(hits('then\\s+second'), 1, 'a whitespace class spans the line break');
  assert.equal(hits('^second'), 1, '^ binds to the start of a line of the turn');
  assert.equal(hits('here$'), 1, '$ binds to the end of the turn');
  // The old manual's advice, written against the escaped form, does not hit:
  // matches are judged on the text a transcript shows.
  assert.equal(hits('then\\\\nsecond'), 0);
  // Each of those parsed every swept log, and says so.
  const j = searchJson(home, '--regex', '--search', '"alpha"');
  assert.equal(j.meta.gateBypassed, true);
  assert.equal(j.meta.sessionsParsed, 2);
  assert.match(runIn(home, '--no-color', '--regex', '--search', '^second'), /Every swept log was parsed/);
});

test('search --regex: a pattern the gate can trust is still gated (CS1 keeps the cost control)', () => {
  const home = makeStore([
    [UUID(1), [you('the --materialise flag')]],
    [UUID(2), [you('nothing relevant at all')]],
  ]);
  const j = searchJson(home, '--regex', '--search', 'materialis[ez]');
  assert.equal(j.meta.gateBypassed, false);
  assert.equal(j.meta.sessionsParsed, 1);
  assert.equal(j.meta.hits, 1);
  assert.doesNotMatch(runIn(home, '--no-color', '--regex', '--search', 'materialis[ez]'), /Every swept log was parsed/);
  // The manual's way to search for the text of a flag.
  assert.equal(searchJson(home, '--regex', '--search', '\\-\\-materialise').meta.hits, 1);
});

test('regexGateSafe: only patterns that cannot match what the raw text hides', () => {
  for (const p of ['alpha', 'materialis[ez]', 'a\\.b', 'foo|bar', '(?:ab)+c', 'x{2,3}', '[a-z0-9_]+',
    '\\d+-\\w+', '(a)\\1', '\\-\\-json', 'tools/floor', '(?<n>ab)']) {
    assert.equal(cc.regexGateSafe(p), true, `${p} is safe`);
  }
  for (const p of ['"alpha"', 'a\\\\b', 'a\\nb', 'a\\s+b', 'a b', '^x', 'x$', '\\bx', 'a.b', '[^x]',
    '[!-~]', '\\W', '\\x22', '\\u0101', 'Māori', '(?=x)', '(?<!x)y', '[a\\s]']) {
    assert.equal(cc.regexGateSafe(p), false, `${p} is not safe`);
  }
});

test('search: a literal term with a space finds a slash command and its arguments (CS1, the gate class)', () => {
  const home = makeStore([[UUID(1), [you('<command-name>/work</command-name>\n<command-message>work</command-message>\n<command-args>run fast</command-args>')]]]);
  const j = searchJson(home, '--search', '/work run');
  assert.equal(j.meta.hits, 1, 'the probed text reads "/work run fast" though the log never holds it as one string');
  assert.equal(j.sessions[0].hits[0].ref, '1');
});

test('search: --regex and a literal agree on a macron, whatever the log\'s spelling (CS1, CS6)', () => {
  const home = makeRawStore([
    [UUID(1), [jsonLine(you('kia ora Māori'))]],
    [UUID(2), ['{"type":"user","timestamp":"2026-01-02T03:04:05.000Z","cwd":"/home/dev/synthetic-repo","message":{"role":"user","content":"kia ora M\\u0101ori"}}']],
  ]);
  assert.equal(searchJson(home, '--search', 'Māori').meta.sessionsMatched, 2);
  assert.equal(searchJson(home, '--regex', '--search', 'M.ori').meta.sessionsMatched, 2);
});

test('search: an emoji escaped as its surrogate pair is found, as is the raw one (CS6)', () => {
  const home = makeRawStore([
    [UUID(1), [jsonLine(you('launch 🚀 now'))]],
    [UUID(2), ['{"type":"user","timestamp":"2026-01-02T03:04:05.000Z","cwd":"/home/dev/synthetic-repo","message":{"role":"user","content":"launch \\ud83d\\ude80 now"}}']],
  ]);
  assert.equal(searchJson(home, '--search', '🚀').meta.sessionsMatched, 2);
  assert.ok(cc.rawForms('🚀').includes('\\ud83d\\ude80'));
  // And a term needing both escapes at once: a quote and a macron.
  assert.ok(cc.rawForms('"ā"').includes('\\"\\u0101\\"'));
});

test('search: --since/--until are local days whatever --utc says (CS5)', () => {
  // 23:30 UTC on 2 January is 12:30 on 3 January in Auckland.
  const home = makeStore([[UUID(1), [you('boundscan late', '2026-01-02T23:30:00.000Z')]]]);
  const nz = { TZ: 'Pacific/Auckland' };
  const run = (...f) => JSON.parse(runInEnv(home, nz, '--json', '--search', 'boundscan', ...f));
  assert.equal(run('--since', '20260103').meta.hits, 1);
  assert.equal(run('--since', '20260103', '--utc').meta.hits, 1, '--utc must not move the bound');
  assert.equal(run('--until', '20260102', '--utc').meta.hits, 0);
  assert.equal(run('--utc').meta.boundsTimezone, 'local');
});

test('search: the tool-only tally honours the date window (CS7)', () => {
  const home = makeStore([[UUID(1), [
    you('unrelated', '2026-01-01T10:00:00.000Z'),
    calls('Grep', { pattern: 'windowscan' }, '2026-01-01T10:00:30.000Z'),
    you('later and still unrelated', '2026-01-03T10:00:00.000Z'),
  ]]]);
  assert.equal(searchJson(home, '--search', 'windowscan').meta.toolOnlySessions, 1);
  const out = searchJson(home, '--search', 'windowscan', '--since', '20260102');
  assert.equal(out.meta.toolOnlySessions, 0, 'a tool hit outside the window is not one --tools would find');
  assert.equal(searchJson(home, '--search', 'windowscan', '--since', '20260102', '--tools').meta.hits, 0);
});

test('search: a log that records no cwd stays in --repo scope (CS11)', () => {
  const home = makeStore([
    [UUID(1), [you('cwdscan with a cwd')]],
    [UUID(2), [claude('cwdscan in a log that records no cwd')]],
  ]);
  const j = searchJson(home, '--search', 'cwdscan');
  assert.equal(j.meta.sessionsInScope, 2);
  assert.equal(j.meta.sessionsMatched, 2);
});

test('search: an unreadable log stays in --repo scope and is counted, never silently absent (CS11)',
  { skip: process.platform === 'win32' || (process.getuid && process.getuid() === 0) }, () => {
    const home = makeStore([
      [UUID(1), [you('permscan readable')]],
      [UUID(2), [you('permscan locked')]],
    ]);
    const locked = path.join(home, '.claude', 'projects', '-home-dev-synthetic-repo', `${UUID(2)}.jsonl`);
    fs.chmodSync(locked, 0o000);
    try {
      const j = searchJson(home, '--search', 'permscan');
      assert.equal(j.meta.sessionsInScope, 2);
      assert.equal(j.meta.unreadable, 1);
      assert.equal(j.meta.hits, 1);
    } finally { fs.chmodSync(locked, 0o600); }
  });

test('search: the output says it is private transcript content, in every surface (CS3)', () => {
  const home = makeStore([[UUID(1), [you('privscan')]]]);
  assert.match(searchJson(home, '--search', 'privscan').meta.privacy, /private transcript content/);
  const page = fs.readFileSync(path.join(__dirname, 'man', 'cctranscript.1'), 'utf8');
  assert.match(page, /^\.SH PRIVACY$/m);
  assert.match(page, /shapes and counts/);
  const readme = fs.readFileSync(path.join(__dirname, 'README.md'), 'utf8');
  assert.match(readme, /Its output is private transcript content/);
  assert.match(execFileSync('node', [SCRIPT, '-h'], { encoding: 'utf8' }), /private transcript text/);
});

test('the manual names pathological patterns and the subagent boundary (CS12, CS14)', () => {
  const page = fs.readFileSync(path.join(__dirname, 'man', 'cctranscript.1'), 'utf8').replace(/\n/g, ' ');
  assert.match(page, /exponential time/);
  assert.match(page, /Subagent logs are not searched/);
  const home = makeStore([[UUID(1), [you('agentscan')]]]);
  assert.equal(searchJson(home, '--search', 'agentscan').meta.subagentLogsSearched, false);
});

test('valueFlagError: a term that merely starts with a dash is still a term (CS10)', () => {
  assert.equal(cc.valueFlagError(['--search', '-v']), null);
  assert.equal(cc.valueFlagError(['--search', '->']), null);
  assert.match(cc.valueFlagError(['--search', '--tools']), /next argument is the flag --tools/);
  assert.match(cc.valueFlagError(['--repo']), /--repo needs a value/);
});
