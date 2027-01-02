// Stdlib-only tests for ccarchive — Node's built-in node:test + node:assert,
// zero third-party dep (mirrors cctranscript's tests and tools/'s "stdlib only"
// floor). Run:  node --test instruments/*.test.js
//
// Two layers:
//   1. Pure-function units — defaultDest, archivePathFor, shouldArchive,
//      humanBytes, listJsonl — required straight from the script (its CLI is
//      guarded by require.main === module, so nothing runs on require).
//   2. A behaviour contract test — spawn the real CLI over a synthetic source
//      tree in a temp dir and assert the mirror: .jsonl → .jsonl.gz round-trips
//      byte-identical, nested subagent logs are captured, non-.jsonl is ignored,
//      a second run is idempotent (0 archived), and the archive is append-only
//      (a source deleted after archival stays kept).

const test = require('node:test');
const assert = require('node:assert');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const zlib = require('node:zlib');
const { execFileSync, spawnSync } = require('node:child_process');

const cc = require('./ccarchive');
const SCRIPT = path.join(__dirname, 'ccarchive');

// Manifest signing mints a key. Point it at a throwaway file so NO test ever
// writes into the real ~/.claude/ccarchive-signing.key (the default). Every
// spawned child inherits this via the environment, so archive runs sign under it.
// Signing-specific tests below override CCARCHIVE_KEYFILE per-run for isolation.
process.env.CCARCHIVE_KEYFILE =
  path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'ccarchive-key-')), 'signing.key');

// SAFETY (210/230): the schedule options drive launchctl / systemctl. Every call goes
// through ccarchive's one runScheduler(), which — with this variable set — records the
// argv it WOULD have run and executes nothing. It is set for the whole test process (and
// so for every spawned child) before any test can run, and the schedule tests below also
// pass a fake HOME, so no test can touch a real scheduler or a real LaunchAgents folder.
const SCHEDULER_SEAM_LOG = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'ccarchive-seam-')), 'scheduler.log');
process.env.CCARCHIVE_SCHEDULER_LOG = SCHEDULER_SEAM_LOG;

// --- pure functions ------------------------------------------------------

test('defaultDest points at the macOS iCloud Drive, from the given home', () => {
  assert.equal(cc.defaultDest('/Users/x'),
    '/Users/x/Library/Mobile Documents/com~apple~CloudDocs/cc-transcripts');
});

test('archivePathFor mirrors the source-relative path under dest with a .gz suffix', () => {
  assert.equal(
    cc.archivePathFor('/dest', '/src', '/src/-repo/abc.jsonl'),
    path.join('/dest', '-repo', 'abc.jsonl.gz'));
  // Nested subagent log keeps its full relative structure.
  assert.equal(
    cc.archivePathFor('/dest', '/src', '/src/-repo/uuid/subagents/agent-1.jsonl'),
    path.join('/dest', '-repo', 'uuid', 'subagents', 'agent-1.jsonl.gz'));
});

test('shouldArchive: missing mirror or a newer source archives; an up-to-date mirror skips', () => {
  assert.equal(cc.shouldArchive(100, null), true);   // no mirror yet
  assert.equal(cc.shouldArchive(200, 100), true);    // source newer
  assert.equal(cc.shouldArchive(100, 100), false);   // same time → skip
  assert.equal(cc.shouldArchive(100, 200), false);   // mirror newer → skip
});

test('humanBytes scales units and drops precision past ten', () => {
  assert.equal(cc.humanBytes(512), '512 B');
  assert.equal(cc.humanBytes(1536), '1.5 KB');
  assert.equal(cc.humanBytes(5 * 1024 * 1024), '5.0 MB');
  assert.equal(cc.humanBytes(48 * 1024 * 1024), '48 MB');
});

// --- iCloud dataless-file awareness (pure) -------------------------------
// The bit-test is pure and exercised against the REAL st_flags value observed
// read-only on a genuinely dataless iCloud file (0x40000060 = SF_DATALESS +
// UF_COMPRESSED). Truly evicting a fixture is impossible on demand (and the tool
// must never evict anything), so real read-behaviour on an evicted file is
// unit-verified only through this classifier plus the simulate-seam tests below.

test('isDatalessFlags reads the SF_DATALESS bit (0x40000060 observed on a real evicted iCloud file)', () => {
  assert.equal(cc.isDatalessFlags(0x40000060), true);   // real value: dataless + compressed
  assert.equal(cc.isDatalessFlags(0x40000000), true);   // bare SF_DATALESS
  assert.equal(cc.isDatalessFlags(0x20), false);        // UF_COMPRESSED only — bytes still local
  assert.equal(cc.isDatalessFlags(0), false);           // ordinary file
  assert.equal(cc.isDatalessFlags(NaN), false);         // unparseable stat → treated as not evicted
});

test('isDataless is false for an ordinary local file and honours the simulate seam', () => {
  assert.equal(cc.isDataless(SCRIPT), false, 'this script is local — flags 0, not evicted');
  process.env.CCARCHIVE_SIMULATE_DATALESS = 'ccarchive';   // substring of SCRIPT's path
  try { assert.equal(cc.isDataless(SCRIPT), true, 'the seam forces the classification for tests'); }
  finally { delete process.env.CCARCHIVE_SIMULATE_DATALESS; }
});

// --- filesystem walk + behaviour contract --------------------------------

// A fresh temp workspace with a source tree; returns { dir, src, dest }.
function makeTree() {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'ccarchive-'));
  const src = path.join(dir, 'projects');
  const dest = path.join(dir, 'archive');
  fs.mkdirSync(path.join(src, '-repo-a', 'uuid1', 'subagents'), { recursive: true });
  fs.mkdirSync(path.join(src, '-repo-b'), { recursive: true });
  fs.writeFileSync(path.join(src, '-repo-a', 'uuid1.jsonl'), '{"turn":1}\n{"turn":2}\n');
  fs.writeFileSync(path.join(src, '-repo-a', 'uuid1', 'subagents', 'agent-x.jsonl'), '{"sub":true}\n');
  fs.writeFileSync(path.join(src, '-repo-b', 'uuid2.jsonl'), '{"other":"session"}\n');
  fs.writeFileSync(path.join(src, '-repo-a', 'notes.txt'), 'not a transcript');
  return { dir, src, dest };
}

// Re-sign a manifest a test edited by hand, as if the tool itself had written it:
// a write-mode run authenticates the index first (HL3) and refuses one it cannot.
// It also takes the next save number and keeps the local record, as a save by the
// tool does, so a hand edit is not read as a rollback (HD1).
function resign(dest, keyFile = process.env.CCARCHIVE_KEYFILE) {
  const key = cc.ensureKey(keyFile);
  const bytes = fs.readFileSync(cc.manifestPath(dest));
  const seq = cc.chainFor(keyFile, dest, key, cc.signatureSeq(cc.loadSig(dest), key, bytes)).seq + 1;
  cc.signManifest(dest, key, bytes, seq);
  cc.writeLastSaved(keyFile, dest, key, seq, bytes);
}

function runJson(src, dest, ...flags) {
  const out = execFileSync('node', [SCRIPT, '--json', '--source', src, '--dest', dest, ...flags],
    { encoding: 'utf8' });
  return JSON.parse(out);
}

test('listJsonl finds every .jsonl at any depth and ignores other files', () => {
  const { src } = makeTree();
  const found = cc.listJsonl(src).map((p) => path.relative(src, p)).sort();
  assert.deepEqual(found, [
    path.join('-repo-a', 'uuid1.jsonl'),
    path.join('-repo-a', 'uuid1', 'subagents', 'agent-x.jsonl'),
    path.join('-repo-b', 'uuid2.jsonl'),
  ].sort());
});

test('listJsonl on a missing source is empty, not an error', () => {
  assert.deepEqual(cc.listJsonl(path.join(os.tmpdir(), 'ccarchive-does-not-exist-xyz')), []);
});

test('contract: mirrors every .jsonl to .jsonl.gz, byte-identical, ignoring non-jsonl', () => {
  const { src, dest } = makeTree();
  const j = runJson(src, dest);
  assert.equal(j.total, 3);
  assert.equal(j.archived, 3);
  assert.equal(j.skipped, 0);

  // The .txt was not mirrored.
  assert.ok(!fs.existsSync(path.join(dest, '-repo-a', 'notes.txt.gz')));

  // Each mirror gunzips back to the exact source bytes.
  for (const rel of ['-repo-a/uuid1.jsonl', '-repo-a/uuid1/subagents/agent-x.jsonl', '-repo-b/uuid2.jsonl']) {
    const gzPath = path.join(dest, rel + '.gz');
    assert.ok(fs.existsSync(gzPath), `${rel}.gz should exist`);
    const back = zlib.gunzipSync(fs.readFileSync(gzPath));
    assert.deepEqual(back, fs.readFileSync(path.join(src, rel)));
  }
});

test('contract: a second run is idempotent — nothing changed, nothing re-archived', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const j2 = runJson(src, dest);
  assert.equal(j2.archived, 0);
  assert.equal(j2.skipped, 3);
});

test('contract: a changed source is re-archived; an unchanged sibling is not', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  // Rewrite one session with a strictly newer mtime.
  const changed = path.join(src, '-repo-b', 'uuid2.jsonl');
  fs.writeFileSync(changed, '{"other":"session"}\n{"turn":"appended"}\n');
  const now = new Date();
  fs.utimesSync(changed, now, new Date(now.getTime() + 5000));

  const j = runJson(src, dest);
  assert.equal(j.archived, 1);
  assert.equal(j.skipped, 2);
  const back = zlib.gunzipSync(fs.readFileSync(path.join(dest, '-repo-b', 'uuid2.jsonl.gz')));
  assert.match(back.toString(), /appended/);
});

test('350/020: the summary line says "unchanged" is by modification time, and a content edit that kept the time shows as exactly that', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const edited = path.join(src, '-repo-b', 'uuid2.jsonl');
  const before = fs.statSync(edited);
  fs.writeFileSync(edited, '{"edited":"same length not needed"}\n');
  fs.utimesSync(edited, before.atime, before.mtime);          // the time did not move
  const r = runCli('--source', src, '--dest', dest);
  assert.equal(r.status, 0, r.stderr);
  assert.match(r.stdout, /0 archived, 3 unchanged by modification time \(not content; --audit compares the bytes\)/);
  // The claim is honest: the edit was not archived, and --audit is the check that sees it.
  const back = zlib.gunzipSync(fs.readFileSync(path.join(dest, '-repo-b', 'uuid2.jsonl.gz')));
  assert.doesNotMatch(back.toString(), /edited/);
  const a = runCli('--audit', '--source', src, '--dest', dest);
  assert.match(a.stdout, /REWRITTEN -repo-b\/uuid2\.jsonl/);
});

test('contract: append-only — a source deleted after archival stays kept', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  fs.rmSync(path.join(src, '-repo-b', 'uuid2.jsonl'));
  const j = runJson(src, dest);          // source gone
  assert.equal(j.total, 2);              // only two sources remain
  // The archived copy of the deleted session is untouched.
  assert.ok(fs.existsSync(path.join(dest, '-repo-b', 'uuid2.jsonl.gz')));
});

test('contract: --dry-run reports would-archive but writes nothing', () => {
  const { src, dest } = makeTree();
  const j = runJson(src, dest, '--dry-run');
  assert.equal(j.archived, 3);
  assert.equal(j.dryRun, true);
  assert.ok(!fs.existsSync(dest), 'dest must not be created on a dry run');
});

test('requiring ccarchive never acts on the host argv (the CLI lives behind the guard)', () => {
  const out = execFileSync('node',
    ['-e', 'require(process.argv[1]); console.log("host-alive")', SCRIPT, '-h'],
    { encoding: 'utf8' });
  assert.equal(out.trim(), 'host-alive');
});

// --- the schedule (210/230) ----------------------------------------------
// --install-schedule / --schedule-status / --uninstall-schedule: a real calendar
// schedule (launchd StartCalendarInterval on macOS, a systemd user timer on Linux),
// never a run at login. Every scheduler call is seamed (SCHEDULER_SEAM_LOG, above) and
// every filesystem effect lands in a throwaway HOME.

const SCHED_DIR = fs.mkdtempSync(path.join(os.tmpdir(), 'ccarchive-sched-'));
let schedCount = 0;

// A fresh fake HOME and a fresh seam log; returns helpers to read what would have run.
function schedEnv() {
  const root = path.join(SCHED_DIR, 'case' + (++schedCount));
  const home = path.join(root, 'home');
  fs.mkdirSync(home, { recursive: true });
  const log = path.join(root, 'scheduler.log');
  return {
    root, home, log,
    argvs: () => (fs.existsSync(log) ? fs.readFileSync(log, 'utf8').trim().split('\n').filter(Boolean).map((l) => JSON.parse(l)) : []),
  };
}

// Run fn with the seam pointing at this case's log (restored after), stdout captured.
function withSeam(env, fn, pretendExit) {
  const saved = { log: process.env.CCARCHIVE_SCHEDULER_LOG, exit: process.env.CCARCHIVE_SCHEDULER_EXIT };
  process.env.CCARCHIVE_SCHEDULER_LOG = env.log;
  if (pretendExit === undefined) delete process.env.CCARCHIVE_SCHEDULER_EXIT; else process.env.CCARCHIVE_SCHEDULER_EXIT = String(pretendExit);
  const write = process.stdout.write;
  let captured = '';
  process.stdout.write = (chunk) => { captured += chunk; return true; };
  try {
    const result = fn();
    return { result, stdout: captured };
  } finally {
    process.stdout.write = write;
    process.env.CCARCHIVE_SCHEDULER_LOG = saved.log;
    if (saved.exit === undefined) delete process.env.CCARCHIVE_SCHEDULER_EXIT; else process.env.CCARCHIVE_SCHEDULER_EXIT = saved.exit;
  }
}

const SCHED_NODE = '/opt/node bin/node';
const SCHED_SCRIPT = '/opt/cc tools/ccarchive';

test('SAFETY: the seam is set for the whole test process, and honoured before any exec', () => {
  assert.ok(process.env.CCARCHIVE_SCHEDULER_LOG, 'the seam variable is set at the top of this file');
  // Behavioural proof: decoy launchctl/systemctl that leave a marker if they ever run,
  // first on a PATH that holds nothing else. With the seam set, nothing may execute.
  const e = schedEnv();
  const bin = path.join(e.root, 'decoy-bin');
  fs.mkdirSync(bin, { recursive: true });
  const marker = path.join(e.root, 'EXECUTED');
  for (const name of ['launchctl', 'systemctl', 'crontab']) {
    fs.writeFileSync(path.join(bin, name), `#!/bin/sh\necho "${name} $@" >> '${marker}'\nexit 0\n`, { mode: 0o755 });
  }
  const savedPath = process.env.PATH;
  process.env.PATH = bin;
  try {
    withSeam(e, () => {
      cc.runScheduler('launchctl', ['bootstrap', 'gui/1', '/x.plist']);
      cc.runScheduler('systemctl', ['--user', 'daemon-reload']);
      cc.installSchedule({ platform: 'darwin', home: e.home, nodePath: SCHED_NODE, scriptPath: SCHED_SCRIPT, uid: 7 });
      cc.installSchedule({ platform: 'linux', home: e.home, nodePath: SCHED_NODE, scriptPath: SCHED_SCRIPT });
      cc.scheduleStatus({ platform: 'darwin', home: e.home });
      cc.uninstallSchedule({ platform: 'linux', home: e.home });
    });
  } finally { process.env.PATH = savedPath; }
  assert.ok(!fs.existsSync(marker), 'a decoy scheduler binary was executed despite the seam');
  assert.ok(e.argvs().length >= 6, 'the argv was recorded instead');
});

test('SAFETY: runScheduler is the only spawn site, and it checks the seam first', () => {
  const text = fs.readFileSync(SCRIPT, 'utf8');
  // The scheduler binaries are named in code only as arguments to runScheduler / c.run.
  const spawns = text.match(/\bspawnSync\(/g) || [];
  assert.equal(spawns.length, 1, 'exactly one spawnSync call site (the one inside runScheduler)');
  const body = text.slice(text.indexOf('function runScheduler('), text.indexOf('// "HH:MM", 24-hour'));
  assert.ok(body.indexOf('CCARCHIVE_SCHEDULER_LOG') !== -1 && body.indexOf('CCARCHIVE_SCHEDULER_LOG') < body.indexOf('spawnSync('),
    'the seam is checked before the spawn');
  const outside = text.replace(body, '');
  assert.doesNotMatch(outside.replace(/\/\/.*$/gm, '').replace(/`[^`]*`/g, ''),
    /(?:execFileSync|execSync|spawn|exec)\(\s*['"](?:launchctl|systemctl|crontab)['"]/,
    'no other call site runs a scheduler binary');
  assert.doesNotMatch(outside.replace(/\/\/.*$/gm, ''), /(?:execFileSync|execSync|spawnSync|spawn|exec)\(\s*(?:cmd|command)\b/,
    'no other call site runs a variable command');
});

test('runScheduler with the seam: records argv as JSON lines, executes nothing, pretends the chosen exit', () => {
  const e = schedEnv();
  const a = withSeam(e, () => cc.runScheduler('launchctl', ['print', 'gui/1/x y']));
  assert.equal(a.result.status, 0);
  assert.equal(a.result.seam, true);
  const b = withSeam(e, () => cc.runScheduler('systemctl', ['--user', 'is-enabled', 'ccarchive.timer']), 3);
  assert.equal(b.result.status, 3);
  assert.deepEqual(e.argvs(), [['launchctl', 'print', 'gui/1/x y'], ['systemctl', '--user', 'is-enabled', 'ccarchive.timer']]);
});

test('parseScheduleTime: strict HH:MM, 24-hour, two digits', () => {
  assert.deepEqual(cc.parseScheduleTime('03:00'), { hour: 3, minute: 0 });
  assert.deepEqual(cc.parseScheduleTime('23:59'), { hour: 23, minute: 59 });
  assert.deepEqual(cc.parseScheduleTime('00:00'), { hour: 0, minute: 0 });
  for (const bad of ['24:00', '12:60', '3:00', '03:0', '0300', '03:00:00', '', 'noon', '-1:00', '03.00', ' 03:00']) {
    assert.equal(cc.parseScheduleTime(bad), null, JSON.stringify(bad));
  }
});

test('xmlEscape covers & < > " and \'', () => {
  assert.equal(cc.xmlEscape(`a&b<c>"d"'e'`), 'a&amp;b&lt;c&gt;&quot;d&quot;&apos;e&apos;');
});

test('launchdPlist: a calendar schedule — Hour/Minute present; RunAtLoad, StartInterval, KeepAlive absent', () => {
  const xml = cc.launchdPlist({ label: 'com.ccarchive.archive', nodePath: '/usr/bin/node', scriptPath: '/x/ccarchive',
    extraArgs: [], hour: 3, minute: 5, logPath: '/home/u/Library/Logs/ccarchive.log' });
  assert.match(xml, /<key>StartCalendarInterval<\/key>\s*<dict>\s*<key>Hour<\/key>\s*<integer>3<\/integer>\s*<key>Minute<\/key>\s*<integer>5<\/integer>\s*<\/dict>/);
  assert.doesNotMatch(xml, /RunAtLoad|StartInterval|KeepAlive/);
  assert.match(xml, /<key>Label<\/key>\s*<string>com\.ccarchive\.archive<\/string>/);
  assert.match(xml, /<array>\s*<string>\/usr\/bin\/node<\/string>\s*<string>\/x\/ccarchive<\/string>\s*<\/array>/, 'no --dest unless given');
  assert.match(xml, /<key>StandardOutPath<\/key>\s*<string>\/home\/u\/Library\/Logs\/ccarchive\.log<\/string>/);
  assert.match(xml, /<key>StandardErrorPath<\/key>\s*<string>\/home\/u\/Library\/Logs\/ccarchive\.log<\/string>/);
});

test('launchdPlist escapes every value (paths with & < > quotes cannot break the XML)', () => {
  const xml = cc.launchdPlist({ label: 'l&l', nodePath: '/n<ode>', scriptPath: '/s "q" & \'a\'',
    extraArgs: ['--dest', '/d&e/<x>'], hour: 0, minute: 0, logPath: '/l&g' });
  assert.match(xml, /<string>\/n&lt;ode&gt;<\/string>/);
  assert.match(xml, /<string>\/s &quot;q&quot; &amp; &apos;a&apos;<\/string>/);
  assert.match(xml, /<string>\/d&amp;e\/&lt;x&gt;<\/string>/);
  assert.match(xml, /<string>l&amp;l<\/string>/);
  assert.match(xml, /<string>\/l&amp;g<\/string>/);
  assert.doesNotMatch(xml.replace(/<[^>]+>/g, ''), /[<>]/, 'no raw angle bracket survives in text content');
});

test('systemd units: Type=oneshot service with a quoted absolute ExecStart; timer with OnCalendar and no catch-up at login', () => {
  const svc = cc.systemdService({ nodePath: SCHED_NODE, scriptPath: SCHED_SCRIPT, extraArgs: ['--dest', '/a b/c'] });
  assert.match(svc, /^\[Service\]$/m);
  assert.match(svc, /^Type=oneshot$/m);
  assert.match(svc, /^ExecStart="\/opt\/node bin\/node" "\/opt\/cc tools\/ccarchive" "--dest" "\/a b\/c"$/m);
  const timer = cc.systemdTimer({ hour: 3, minute: 5 });
  assert.match(timer, /^OnCalendar=\*-\*-\* 03:05:00$/m);
  // A user's timers start at login, and Persistent=true fires a missed slot there and then.
  assert.doesNotMatch(timer, /Persistent/);
  assert.match(timer, /^Unit=ccarchive\.service$/m);
  assert.match(timer, /^WantedBy=timers\.target$/m);
});

test('systemdWord escapes quote, backslash, % and $', () => {
  assert.equal(cc.systemdWord('a"b\\c%d$e'), '"a\\"b\\\\c%%d$$e"');
});

test('cronLine quotes awkward paths and escapes %', () => {
  assert.equal(cc.cronLine({ nodePath: '/usr/bin/node', scriptPath: '/x/ccarchive', hour: 3, minute: 0 }),
    '0 3 * * * /usr/bin/node /x/ccarchive');
  assert.equal(cc.cronLine({ nodePath: '/n', scriptPath: '/s p/c', extraArgs: ['--dest', '/d%e'], hour: 16, minute: 45 }),
    "45 16 * * * /n '/s p/c' --dest '/d\\%e'");
});

test('macOS install: writes the calendar plist, then bootstraps it (argv through the seam); never runs an archive', () => {
  const e = schedEnv();
  const { result, stdout } = withSeam(e, () => cc.installSchedule({
    platform: 'darwin', home: e.home, nodePath: SCHED_NODE, scriptPath: SCHED_SCRIPT, uid: 501, at: '04:30' }));
  assert.equal(result, 0);
  const { plistPath, logPath } = cc.schedulePaths(e.home);
  assert.deepEqual(e.argvs(), [['launchctl', 'bootstrap', 'gui/501', plistPath]], 'a first install only bootstraps');
  const xml = fs.readFileSync(plistPath, 'utf8');
  assert.match(xml, /<key>Hour<\/key>\s*<integer>4<\/integer>\s*<key>Minute<\/key>\s*<integer>30<\/integer>/);
  assert.doesNotMatch(xml, /RunAtLoad|StartInterval|KeepAlive/);
  assert.ok(!xml.includes('--dest'), 'no --dest was given, none is baked in');
  assert.ok(fs.existsSync(path.dirname(logPath)), 'the log folder exists');
  assert.ok(!fs.existsSync(logPath), 'installing runs nothing, so nothing was logged');
  assert.match(stdout, /daily at 04:30 local time \(and not at login\)/);
  assert.deepEqual(fs.readdirSync(path.dirname(plistPath)), ['com.ccarchive.archive.plist'], 'no temp file left behind');
});

test('macOS install: the default time is 03:00, and a given --dest is baked in absolute', () => {
  const e = schedEnv();
  withSeam(e, () => cc.installSchedule({ platform: 'darwin', home: e.home, nodePath: SCHED_NODE, scriptPath: SCHED_SCRIPT,
    uid: 1, dest: 'rel/dest' }));
  const xml = fs.readFileSync(cc.schedulePaths(e.home).plistPath, 'utf8');
  assert.match(xml, /<key>Hour<\/key>\s*<integer>3<\/integer>\s*<key>Minute<\/key>\s*<integer>0<\/integer>/);
  assert.match(xml, new RegExp(`<string>--dest</string>\\s*<string>${path.resolve('rel/dest').replace(/[.*+?^${}()|[\]\\\/]/g, '\\$&')}</string>`));
});

test('macOS re-install replaces cleanly: bootout the old one first, then bootstrap the new', () => {
  const e = schedEnv();
  const o = { platform: 'darwin', home: e.home, nodePath: SCHED_NODE, scriptPath: SCHED_SCRIPT, uid: 501 };
  withSeam(e, () => cc.installSchedule({ ...o, at: '03:00' }));
  withSeam(e, () => cc.installSchedule({ ...o, at: '05:15' }));
  const { plistPath } = cc.schedulePaths(e.home);
  assert.deepEqual(e.argvs(), [
    ['launchctl', 'bootstrap', 'gui/501', plistPath],
    ['launchctl', 'bootout', 'gui/501/com.ccarchive.archive'],
    ['launchctl', 'bootstrap', 'gui/501', plistPath],
  ]);
  assert.match(fs.readFileSync(plistPath, 'utf8'), /<integer>5<\/integer>\s*<key>Minute<\/key>\s*<integer>15<\/integer>/);
});

test('macOS install: if launchctl refuses, nothing is left installed and the run exits 2', () => {
  const e = schedEnv();
  assert.throws(() => withSeam(e, () => cc.installSchedule({
    platform: 'darwin', home: e.home, nodePath: SCHED_NODE, scriptPath: SCHED_SCRIPT, uid: 1 }), 5),
  (err) => err instanceof cc.CcError && /could not load/.test(err.message));
  assert.ok(!fs.existsSync(cc.schedulePaths(e.home).plistPath));
});

test('HD6: a failed re-install puts the schedule that was there back, and says whether it is loaded', () => {
  for (const platform of ['darwin', 'linux']) {
    for (const loadsAgain of [true, false]) {
      const e = schedEnv();
      const o = { platform, home: e.home, nodePath: SCHED_NODE, scriptPath: SCHED_SCRIPT, uid: 1 };
      withSeam(e, () => cc.installSchedule({ ...o, at: '03:00' }));
      const p = cc.schedulePaths(e.home);
      const files = platform === 'darwin' ? [p.plistPath] : [p.servicePath, p.timerPath];
      const was = files.map((f) => fs.readFileSync(f, 'utf8'));
      let starts = 0;
      const run = (cmd, args) => ({ stdout: '', status: args.includes('bootstrap') || args.includes('enable')
        ? (++starts === 1 || !loadsAgain ? 5 : 0) : 0 });
      assert.throws(() => withSeam(e, () => cc.installSchedule({ ...o, at: '05:15', run })),
        (err) => err instanceof cc.CcError && /nothing was installed/.test(err.message) &&
          (loadsAgain ? /is back and loaded/ : /could NOT be loaded again/).test(err.message));
      assert.deepEqual(files.map((f) => fs.readFileSync(f, 'utf8')), was, `${platform}: the old files are back`);
      assert.equal(starts, 2);
    }
  }
});

test('HD14: a path with a line break is refused where the schedule is read line by line; the seam says it is one', () => {
  for (const platform of ['linux', 'freebsd']) {
    const e = schedEnv();
    assert.throws(() => withSeam(e, () => cc.installSchedule({ platform, home: e.home, nodePath: SCHED_NODE,
      scriptPath: '/a\nb/ccarchive' })), /holds a line break/);
    assert.ok(!fs.existsSync(cc.schedulePaths(e.home).unitDir));
  }
  const e = schedEnv();
  const { stdout } = withSeam(e, () => cc.installSchedule({ platform: 'darwin', home: e.home, nodePath: SCHED_NODE, scriptPath: SCHED_SCRIPT, uid: 1 }));
  assert.match(stdout, /test seam active: no real scheduler was asked/);
});

const OLD_STYLE_PLIST = `<?xml version="1.0" encoding="UTF-8"?>
<plist version="1.0"><dict>
<key>Label</key><string>com.ccarchive.archive</string>
<key>ProgramArguments</key><array><string>/n</string><string>/s</string></array>
<key>StartInterval</key><integer>86400</integer>
<key>RunAtLoad</key><true/>
</dict></plist>
`;

test('macOS uninstall removes an OLD-style (RunAtLoad/StartInterval) plist and says so', () => {
  const e = schedEnv();
  const { plistPath } = cc.schedulePaths(e.home);
  fs.mkdirSync(path.dirname(plistPath), { recursive: true });
  fs.writeFileSync(plistPath, OLD_STYLE_PLIST);
  const { result, stdout } = withSeam(e, () => cc.uninstallSchedule({ platform: 'darwin', home: e.home, uid: 501 }));
  assert.equal(result, 0);
  assert.ok(!fs.existsSync(plistPath));
  assert.deepEqual(e.argvs(), [['launchctl', 'bootout', 'gui/501/com.ccarchive.archive']]);
  assert.match(stdout, /older login-style agent/);
});

test('macOS install over an OLD-style plist replaces it with a calendar one and says so', () => {
  const e = schedEnv();
  const { plistPath } = cc.schedulePaths(e.home);
  fs.mkdirSync(path.dirname(plistPath), { recursive: true });
  fs.writeFileSync(plistPath, OLD_STYLE_PLIST);
  const { stdout } = withSeam(e, () => cc.installSchedule({ platform: 'darwin', home: e.home, nodePath: SCHED_NODE,
    scriptPath: SCHED_SCRIPT, uid: 501 }));
  assert.doesNotMatch(fs.readFileSync(plistPath, 'utf8'), /RunAtLoad|StartInterval/);
  assert.match(stdout, /replaced an older login-style agent/);
  assert.equal(e.argvs()[0][1], 'bootout', 'the old agent was unloaded first');
});

test('macOS uninstall with nothing installed says so and asks the scheduler nothing', () => {
  const e = schedEnv();
  const { result, stdout } = withSeam(e, () => cc.uninstallSchedule({ platform: 'darwin', home: e.home, uid: 1 }));
  assert.equal(result, 0);
  assert.match(stdout, /No schedule installed/);
  assert.deepEqual(e.argvs(), []);
});

test('macOS status: absent file, calendar file (time + loaded), old-style file (flagged) — read-only', () => {
  const e = schedEnv();
  const o = { platform: 'darwin', home: e.home, uid: 501 };
  let r = withSeam(e, () => cc.scheduleStatus(o));
  assert.match(r.stdout, /file:\s+absent/);
  assert.deepEqual(e.argvs(), [], 'no file, no question put to launchd');
  withSeam(e, () => cc.installSchedule({ ...o, nodePath: SCHED_NODE, scriptPath: SCHED_SCRIPT, at: '02:45' }));
  fs.writeFileSync(e.log, '');
  r = withSeam(e, () => cc.scheduleStatus(o));
  assert.match(r.stdout, /daily calendar schedule/);
  assert.match(r.stdout, /time:\s+02:45 local/);
  assert.match(r.stdout, /loaded: yes/);
  assert.deepEqual(e.argvs(), [['launchctl', 'print', 'gui/501/com.ccarchive.archive']]);
  r = withSeam(e, () => cc.scheduleStatus(o), 1);
  assert.match(r.stdout, /loaded: no/);
  fs.writeFileSync(cc.schedulePaths(e.home).plistPath, OLD_STYLE_PLIST);
  r = withSeam(e, () => cc.scheduleStatus(o));
  assert.match(r.stdout, /OLD login-style agent/);
  assert.equal(fs.readFileSync(cc.schedulePaths(e.home).plistPath, 'utf8'), OLD_STYLE_PLIST, 'status changed nothing');
});

test('Linux install: writes service + timer, then daemon-reload and enable --now (argv through the seam)', () => {
  const e = schedEnv();
  const { result, stdout } = withSeam(e, () => cc.installSchedule({
    platform: 'linux', home: e.home, nodePath: SCHED_NODE, scriptPath: SCHED_SCRIPT, at: '01:20' }));
  assert.equal(result, 0);
  assert.deepEqual(e.argvs(), [
    ['systemctl', '--user', 'show-environment'],
    ['systemctl', '--user', 'daemon-reload'],
    ['systemctl', '--user', 'enable', '--now', 'ccarchive.timer'],
  ]);
  const { timerPath, servicePath } = cc.schedulePaths(e.home);
  assert.equal(timerPath, path.join(e.home, '.config', 'systemd', 'user', 'ccarchive.timer'));
  assert.match(fs.readFileSync(timerPath, 'utf8'), /^OnCalendar=\*-\*-\* 01:20:00$/m);
  assert.doesNotMatch(fs.readFileSync(timerPath, 'utf8'), /Persistent/);
  assert.match(fs.readFileSync(servicePath, 'utf8'), /^Type=oneshot$/m);
  assert.match(stdout, /and not at login\)/);
  assert.match(stdout, /waits for the next day's/);
  assert.match(stdout, /loginctl enable-linger\); this did not enable it/);
  assert.ok(!e.argvs().some((a) => a.includes('enable-linger') || a[0] === 'loginctl'), 'lingering is never enabled');
});

test('Linux re-install disables the old timer first; uninstall disables, deletes both files, reloads', () => {
  const e = schedEnv();
  const o = { platform: 'linux', home: e.home, nodePath: SCHED_NODE, scriptPath: SCHED_SCRIPT };
  withSeam(e, () => cc.installSchedule(o));
  fs.writeFileSync(e.log, '');
  withSeam(e, () => cc.installSchedule({ ...o, at: '06:00' }));
  assert.deepEqual(e.argvs().slice(0, 2), [['systemctl', '--user', 'show-environment'],
    ['systemctl', '--user', 'disable', '--now', 'ccarchive.timer']]);
  fs.writeFileSync(e.log, '');
  const { result, stdout } = withSeam(e, () => cc.uninstallSchedule(o));
  assert.equal(result, 0);
  assert.deepEqual(e.argvs(), [['systemctl', '--user', 'disable', '--now', 'ccarchive.timer'],
    ['systemctl', '--user', 'daemon-reload']]);
  const { timerPath, servicePath } = cc.schedulePaths(e.home);
  assert.ok(!fs.existsSync(timerPath) && !fs.existsSync(servicePath));
  assert.match(stdout, /Removed schedule ccarchive\.timer/);
  const again = withSeam(e, () => cc.uninstallSchedule(o));
  assert.match(again.stdout, /No schedule installed/);
});

test('Linux uninstall exits 1 and says what to check when systemd will not confirm', () => {
  const e = schedEnv();
  const o = { platform: 'linux', home: e.home, nodePath: SCHED_NODE, scriptPath: SCHED_SCRIPT };
  withSeam(e, () => cc.installSchedule(o));
  const { result, stdout } = withSeam(e, () => cc.uninstallSchedule(o), 1);
  assert.equal(result, 1);
  assert.match(stdout, /systemd did not confirm/);
  assert.ok(!fs.existsSync(cc.schedulePaths(e.home).timerPath), 'the files are still removed');
});

test('Linux status reads time, enabled and active through the seam', () => {
  const e = schedEnv();
  const o = { platform: 'linux', home: e.home, nodePath: SCHED_NODE, scriptPath: SCHED_SCRIPT, at: '07:10' };
  let r = withSeam(e, () => cc.scheduleStatus(o));
  assert.match(r.stdout, /files:\s+absent/);
  assert.deepEqual(e.argvs(), []);
  withSeam(e, () => cc.installSchedule(o));
  fs.writeFileSync(e.log, '');
  r = withSeam(e, () => cc.scheduleStatus(o));
  assert.match(r.stdout, /time:\s+07:10 local/);
  assert.match(r.stdout, /enabled: yes/);
  assert.match(r.stdout, /active:\s+yes/);
  assert.deepEqual(e.argvs(), [['systemctl', '--user', 'is-enabled', 'ccarchive.timer'],
    ['systemctl', '--user', 'is-active', 'ccarchive.timer']]);
  r = withSeam(e, () => cc.scheduleStatus(o), 1);
  assert.match(r.stdout, /enabled: no/);
});

test('Linux with no working systemctl --user: refuses (CcError, exit 2), prints a crontab line, writes nothing', () => {
  const e = schedEnv();
  const logged = [];
  const run = (cmd, args) => { logged.push([cmd, ...args]); return { status: null, stdout: '', error: new Error('ENOENT') }; };
  const { stdout } = withSeam(e, () => {
    assert.throws(() => cc.installSchedule({ platform: 'linux', home: e.home, nodePath: '/usr/bin/node',
      scriptPath: '/x/ccarchive', at: '16:45', dest: '/my archive', run }),
    (err) => err instanceof cc.CcError && /refused/.test(err.message));
  });
  assert.match(stdout, /^  45 16 \* \* \* \/usr\/bin\/node \/x\/ccarchive --dest '\/my archive'$/m);
  assert.deepEqual(logged, [['systemctl', '--user', 'show-environment']], 'only the availability probe ran');
  assert.ok(!fs.existsSync(path.join(e.home, '.config')), 'nothing was written');
});

test('Linux: if systemctl refuses to enable, the unit files are removed again', () => {
  const e = schedEnv();
  const run = (cmd, args) => ({ status: args.includes('enable') ? 1 : 0, stdout: '' });
  assert.throws(() => withSeam(e, () => cc.installSchedule({ platform: 'linux', home: e.home, nodePath: SCHED_NODE,
    scriptPath: SCHED_SCRIPT, run })), (err) => err instanceof cc.CcError && /could not enable/.test(err.message));
  assert.ok(!fs.existsSync(cc.schedulePaths(e.home).timerPath));
  assert.ok(!fs.existsSync(cc.schedulePaths(e.home).servicePath));
});

test('an unsupported platform is refused (exit 2) for all three flags; nothing is written or run', () => {
  for (const platform of ['win32', 'freebsd']) {
    for (const fn of [cc.installSchedule, cc.scheduleStatus, cc.uninstallSchedule]) {
      const e = schedEnv();
      withSeam(e, () => {
        assert.throws(() => fn({ platform, home: e.home, nodePath: SCHED_NODE, scriptPath: SCHED_SCRIPT }),
          (err) => err instanceof cc.CcError && err.code === 'ESCHEDULE' && new RegExp(platform).test(err.message));
      });
      assert.deepEqual(e.argvs(), []);
      assert.deepEqual(fs.readdirSync(e.home), [], 'nothing written');
    }
  }
});

test('installSchedule validates --at before touching anything', () => {
  const e = schedEnv();
  withSeam(e, () => {
    assert.throws(() => cc.installSchedule({ platform: 'darwin', home: e.home, at: '25:61' }),
      (err) => err.code === 'EUSAGE' && /HH:MM/.test(err.message));
  });
  assert.deepEqual(e.argvs(), []);
  assert.deepEqual(fs.readdirSync(e.home), []);
});

// -- the command line: argument rules, and a spawned CLI with a fake HOME + the seam --

test('parseArgs: schedule flags are accepted; --at needs --install-schedule and a valid time', () => {
  assert.doesNotThrow(() => cc.parseArgs(['--install-schedule']));
  assert.doesNotThrow(() => cc.parseArgs(['--install-schedule', '--at', '04:30', '--dest', '/d']));
  assert.doesNotThrow(() => cc.parseArgs(['--schedule-status']));
  assert.doesNotThrow(() => cc.parseArgs(['--uninstall-schedule']));
  const refuse = (args, re) => assert.throws(() => cc.parseArgs(args), (e) => e.code === 'EUSAGE' && re.test(e.message), args.join(' '));
  refuse(['--install-schedule', '--at', '25:00'], /HH:MM/);
  refuse(['--install-schedule', '--at', '3pm'], /HH:MM/);
  refuse(['--install-schedule', '--at'], /needs a time/);
  refuse(['--at', '03:00'], /only goes with --install-schedule/);
  refuse(['--schedule-status', '--at', '03:00'], /does not go with/);
  refuse(['--install-schedule', '--uninstall-schedule'], /cannot be combined/);
  refuse(['--schedule-status', '--uninstall-schedule'], /cannot be combined/);
});

test('parseArgs: a schedule flag never rides along with an archive or other mode', () => {
  for (const other of ['--restore', '--verify', '--audit', '--rekey', '--force', '--dry-run', '--clear-lock', '--json', '--source']) {
    const args = ['--install-schedule', other, ...(other === '--source' ? ['/s'] : [])];
    assert.throws(() => cc.parseArgs(args), (e) => e.code === 'EUSAGE' && /does not go with --install-schedule/.test(e.message), other);
  }
  assert.throws(() => cc.parseArgs(['--schedule-status', '--dest', '/d']), (e) => e.code === 'EUSAGE');
  assert.throws(() => cc.parseArgs(['--nope']), (e) => e.code === 'EUSAGE', 'genuinely unknown flags are still refused');
});

test('CLI: the schedule flags run through the seam in a fake HOME; the old removal refusal is gone', { skip: !['darwin', 'linux'].includes(process.platform) }, () => {
  const e = schedEnv();
  const env = { ...process.env, HOME: e.home, CCARCHIVE_SCHEDULER_LOG: e.log };
  const run = (...args) => spawnSync('node', [SCRIPT, ...args], { encoding: 'utf8', env });
  const bad = run('--install-schedule', '--at', '99:99');
  assert.equal(bad.status, 2);
  assert.match(bad.stderr, /HH:MM/);
  assert.doesNotMatch(bad.stderr, /was removed/);
  assert.doesNotMatch(bad.stderr, /\n\s+at /, 'one clean line, no stack trace');
  assert.deepEqual(e.argvs(), []);
  const inst = run('--install-schedule', '--at', '03:30');
  assert.equal(inst.status, 0, inst.stderr);
  assert.match(inst.stdout, /03:30/);
  assert.ok(e.argvs().length > 0, 'the scheduler was asked (through the seam)');
  assert.ok(e.argvs().every((a) => ['launchctl', 'systemctl'].includes(a[0])));
  const st = run('--schedule-status');
  assert.equal(st.status, 0, st.stderr);
  assert.match(st.stdout, /03:30 local/);
  assert.match(st.stdout, /test seam active/);
  const un = run('--uninstall-schedule');
  assert.equal(un.status, 0, un.stderr);
  assert.match(un.stdout, /Removed schedule/);
  assert.equal(run('--uninstall-schedule').status, 0, 'a second uninstall is a quiet no-op');
  assert.doesNotMatch(run('-h', '--install-schedule').stderr, /./, 'help still wins');
});

test('CLI: a schedule flag with an archive option exits 2 and archives nothing', () => {
  const { dir, src, dest } = makeTree();
  const e = schedEnv();
  const env = { ...process.env, HOME: e.home, CCARCHIVE_SCHEDULER_LOG: e.log };
  const r = spawnSync('node', [SCRIPT, '--install-schedule', '--source', src, '--dest', dest, '--force'], { encoding: 'utf8', env });
  assert.equal(r.status, 2);
  assert.ok(!fs.existsSync(dest), 'no archive run happened');
  assert.deepEqual(e.argvs(), []);
  void dir;
});

test('--help lists the schedule options briefly; the man page documents them, SCHEDULING and DESIGN', () => {
  const help = execFileSync('node', [SCRIPT, '-h'], { encoding: 'utf8' });
  assert.match(help, /--install-schedule \[--at HH:MM\] \| --schedule-status \| --uninstall-schedule/);
  const page = fs.readFileSync(path.join(__dirname, 'man', 'ccarchive.1'), 'utf8').replace(/\\-/g, '-');
  for (const needle of ['.SH SCHEDULING', '.SH DESIGN', 'StartCalendarInterval', 'Persistent=', 'OnCalendar',
    'loginctl enable-linger', 'Allow in the Background', 'CCARCHIVE_SCHEDULER_LOG', 'launchctl bootout']) {
    assert.ok(page.includes(needle), `man page mentions ${needle}`);
  }
  assert.match(page, /not yet built/, 'DESIGN says encryption is planned, not built');
});

// --- integrity: sha256 manifest + verify ---------------------------------

function runCli(...args) {
  const r = spawnSync('node', [SCRIPT, ...args], { encoding: 'utf8' });
  return { status: r.status, stdout: r.stdout, stderr: r.stderr };
}

test('sha256 is the known-answer hash of its input', () => {
  assert.equal(cc.sha256(Buffer.from('')),
    'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855');
  assert.equal(cc.sha256(Buffer.from('abc')),
    'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad');
});

test('contract: a run records a sha256 manifest matching the raw source bytes', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const manifest = cc.loadManifest(dest);
  const rels = ['-repo-a/uuid1.jsonl', '-repo-a/uuid1/subagents/agent-x.jsonl', '-repo-b/uuid2.jsonl'];
  for (const rel of rels) {
    assert.ok(manifest[rel], `manifest should record ${rel}`);
    assert.equal(manifest[rel].sha256, cc.sha256(fs.readFileSync(path.join(src, rel))));
  }
});

test('contract: --verify passes on an intact archive (exit 0)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const r = runCli('--verify', '--dest', dest);
  assert.equal(r.status, 0);
  assert.match(r.stdout, /every archived transcript matches/);
});

test('contract: --verify detects a mutated archive file (exit 1, names it)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  // Tamper: replace a .gz with a gzip of different content.
  const gzPath = path.join(dest, '-repo-b', 'uuid2.jsonl.gz');
  fs.writeFileSync(gzPath, zlib.gzipSync(Buffer.from('{"tampered":true}\n')));
  const r = runCli('--verify', '--dest', dest, '--json');
  assert.equal(r.status, 1);
  const out = JSON.parse(r.stdout);
  assert.deepEqual(out.mismatch, ['-repo-b/uuid2.jsonl']);
  assert.equal(out.missing.length, 0);
});

test('contract: --verify reports a deleted archive file as missing (exit 1)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  fs.rmSync(path.join(dest, '-repo-b', 'uuid2.jsonl.gz'));
  const r = runCli('--verify', '--dest', dest, '--json');
  assert.equal(r.status, 1);
  const out = JSON.parse(r.stdout);
  assert.deepEqual(out.missing, ['-repo-b/uuid2.jsonl']);
});

test('manifest tracks the archive, not live sources: a pruned source keeps its entry', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const before = cc.loadManifest(dest)['-repo-b/uuid2.jsonl'].sha256;
  // Source pruned by Claude Code cleanup; .gz stays (append-only).
  fs.rmSync(path.join(src, '-repo-b', 'uuid2.jsonl'));
  runJson(src, dest);
  const after = cc.loadManifest(dest)['-repo-b/uuid2.jsonl'];
  assert.ok(after, 'pruned-source entry must survive');
  assert.equal(after.sha256, before);
  assert.equal(runCli('--verify', '--dest', dest).status, 0);  // still verifies
});

test('saveManifest is atomic (temp+rename) and writes deterministic key order', () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'ccarchive-mf-'));
  cc.saveManifest(dir, { 'z.jsonl': { sha256: '1' }, 'a.jsonl': { sha256: '2' } });
  const text = fs.readFileSync(cc.manifestPath(dir), 'utf8');
  assert.ok(text.indexOf('a.jsonl') < text.indexOf('z.jsonl'), 'keys sorted for stable diffs');
  assert.ok(!fs.existsSync(cc.manifestPath(dir) + '.tmp'), 'temp file renamed away');
  assert.deepEqual(cc.loadManifest(dir), { 'a.jsonl': { sha256: '2' }, 'z.jsonl': { sha256: '1' } });
  assert.deepEqual(fs.readdirSync(dir), ['manifest.json'], 'no temp file left in the directory');
});

// --- documentation convention (REPO-STANDARD: concise --help + a man page) --

test('--help is a concise digest that points at the man page', () => {
  const help = execFileSync('node', [SCRIPT, '-h'], { encoding: 'utf8' });
  assert.ok(help.split('\n').length <= 22, '--help should stay a one-screen digest');
  assert.match(help, /man ccarchive/, '--help must point at the full manual');
  for (const opt of ['--dest', '--verify', '--restore']) assert.ok(help.includes(opt));
});

test('a man page ships and is well-formed roff', () => {
  const page = path.join(__dirname, 'man', 'ccarchive.1');
  assert.ok(fs.existsSync(page), 'instruments/man/ccarchive.1 must exist');
  const roff = fs.readFileSync(page, 'utf8');
  assert.match(roff, /^\.TH CCARCHIVE 1 /m, 'a .TH title line');
  for (const sec of ['NAME', 'SYNOPSIS', 'DESCRIPTION', 'OPTIONS', 'EXAMPLES', 'SEE ALSO']) {
    assert.match(roff, new RegExp(`^\\.SH ${sec}`, 'm'), `a ${sec} section`);
  }
});

// --- the ruled review findings, pinned (F1–F4, 2026-07-17) ----------------

test('classifyChange: a pure append is tested against the signed entry alone — prefix hash, no mirror read', () => {
  const orig = Buffer.from('{"a":1}\n{"b":2}\n');
  const entry = { sha256: cc.sha256(orig), rawBytes: orig.length };
  assert.equal(cc.classifyChange(orig, entry), 'append', 'unchanged is a zero-byte append');
  assert.equal(cc.classifyChange(Buffer.concat([orig, Buffer.from('{"c":3}\n')]), entry), 'append');
  assert.equal(cc.classifyChange(orig.subarray(0, 5), entry), 'shrunk');
  assert.equal(cc.classifyChange(Buffer.from('{"a":9}\n{"b":2}\n'), entry), 'rewritten', 'same size, changed bytes');
  assert.equal(cc.classifyChange(Buffer.from('{"a":9}\n{"b":2}\n{"c":3}\n'), entry), 'rewritten', 'longer, but not an append');
  assert.equal(cc.classifyChange(orig, undefined), 'unknown');
  assert.equal(cc.classifyChange(orig, { fromArchive: true }), 'unknown', 'no length or hash to test against');
});

test('contract: a shrunken transcript is an anomaly (exit 1): the mirror is untouched, the live version kept aside; --force makes it current and keeps the old one', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const srcFile = path.join(src, '-repo-b', 'uuid2.jsonl');
  const gzFile = path.join(dest, '-repo-b', 'uuid2.jsonl.gz');
  const before = fs.readFileSync(gzFile);
  fs.writeFileSync(srcFile, '{}\n');                      // truncated: smaller than recorded
  const future = (Date.now() + 5000) / 1000;
  fs.utimesSync(srcFile, future, future);                 // newer mtime → would overwrite
  const res = spawnSync('node', [SCRIPT, '--json', '--source', src, '--dest', dest],
    { encoding: 'utf8' });
  assert.equal(res.status, 1, 'an anomaly must exit non-zero');
  const report = JSON.parse(res.stdout);
  assert.deepEqual(report.anomalies.map((a) => [a.rel, a.kind, a.state]),
    [[path.join('-repo-b', 'uuid2.jsonl'), 'shrunk', 'kept-aside']]);
  assert.ok(fs.readFileSync(gzFile).equals(before), 'the archived copy must be untouched');
  assert.equal(zlib.gunzipSync(fs.readFileSync(path.join(dest, report.anomalies[0].keptAs + '.gz'))).toString(), '{}\n',
    'the changed live version is kept aside');
  // --force is the operator's deliberate resolution: the live version becomes the
  // main mirror and the previous one is kept as a dated version, never discarded.
  const forced = runJson(src, dest, '--force');
  assert.equal(forced.archived, 1);
  assert.equal(zlib.gunzipSync(fs.readFileSync(gzFile)).toString(), '{}\n');
  assert.equal(forced.versionsKept.length, 1);
  assert.ok(fs.readFileSync(path.join(dest, forced.versionsKept[0].keptAs + '.gz')).equals(before),
    'the previous mirror survives byte for byte');
  assert.equal(runCli('--verify', '--dest', dest).status, 0);
});

test('insideGitWorkTree detects a .git ancestor at any depth', () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'ccarchive-git-'));
  fs.mkdirSync(path.join(dir, 'repo', '.git', 'objects'), { recursive: true });
  fs.mkdirSync(path.join(dir, 'repo', 'deep', 'inside'), { recursive: true });
  assert.equal(cc.insideGitWorkTree(path.join(dir, 'repo', 'deep', 'inside')), true);
  assert.equal(cc.insideGitWorkTree(dir), false);
});

test('contract: a dest inside a git work tree is refused; --allow-repo-dest proceeds', () => {
  const { dir, src } = makeTree();
  const repoDest = path.join(dir, 'fakerepo', 'archive');
  fs.mkdirSync(path.join(dir, 'fakerepo', '.git'), { recursive: true });
  const res = spawnSync('node', [SCRIPT, '--json', '--source', src, '--dest', repoDest],
    { encoding: 'utf8' });
  assert.equal(res.status, 1);
  assert.match(res.stderr, /refusing to archive into a git work tree/);
  assert.ok(!fs.existsSync(repoDest), 'nothing may be written behind the refusal');
  const allowed = runJson(src, repoDest, '--allow-repo-dest');
  assert.equal(allowed.archived, 3);
});

test('contract: an empty source against a non-empty archive exits 1, not silent success', () => {
  const { dir, src, dest } = makeTree();
  runJson(src, dest);
  fs.renameSync(src, path.join(dir, 'projects-moved'));   // layout drift
  const res = spawnSync('node', [SCRIPT, '--json', '--source', src, '--dest', dest],
    { encoding: 'utf8' });
  assert.equal(res.status, 1);
  assert.match(res.stderr, /yielded no transcripts/);
});

test('contract: --verify fails on an unmanifested (injected) archive file and names it', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  fs.writeFileSync(path.join(dest, '-repo-b', 'injected.jsonl.gz'), zlib.gzipSync('{"x":1}\n'));
  const res = spawnSync('node', [SCRIPT, '--verify', '--dest', dest], { encoding: 'utf8' });
  assert.equal(res.status, 1, 'an injected file must fail the verify');
  assert.match(res.stdout, /UNMANIFESTED.*injected\.jsonl/);
});

test('contract: --verify surfaces fromArchive entries distinctly (archive attesting itself)', () => {
  // Runs no longer create fromArchive entries (an unvouched mirror with no live copy
  // is set aside, never adopted), but an index written by an earlier version still
  // carries them: build one by hand, signed, and check --verify still counts it.
  const { src, dest } = makeTree();
  runJson(src, dest);
  const mf = cc.loadManifest(dest);
  const rel = '-repo-b/uuid2.jsonl';
  mf[rel] = { sha256: mf[rel].sha256, archivedAt: 'legacy', fromArchive: true };
  cc.saveManifest(dest, mf);
  resign(dest);
  const res = spawnSync('node', [SCRIPT, '--verify', '--json', '--dest', dest],
    { encoding: 'utf8' });
  assert.equal(res.status, 0);
  assert.equal(JSON.parse(res.stdout).fromArchive, 1);
});

// --- iCloud dataless awareness: --verify / --audit skip + --materialise --
// Fixtures can never be truly evicted, so behaviour is driven through the
// CCARCHIVE_SIMULATE_DATALESS seam (comma-separated path substrings the CLI
// treats as dataless). The tamper trick proves the SKIP means no read: a .gz
// corrupted to mismatch its manifest hash would fail a real --verify, so an
// exit-0 with it in `evicted` (not `mismatch`) can only mean it was never read.
function runCliSim(sim, ...args) {
  const r = spawnSync('node', [SCRIPT, ...args],
    { encoding: 'utf8', env: { ...process.env, CCARCHIVE_SIMULATE_DATALESS: sim } });
  return { status: r.status, stdout: r.stdout, stderr: r.stderr };
}

test('contract: --verify skips a dataless archive file (evicted, not read → exit 0 despite a tamper)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const rel = path.join('-repo-b', 'uuid2.jsonl');
  // Corrupt the .gz so a REAL read would MISMATCH — the skip is what keeps it green.
  fs.writeFileSync(path.join(dest, rel + '.gz'), zlib.gzipSync(Buffer.from('{"tampered":true}\n')));
  const r = runCliSim('uuid2', '--verify', '--json', '--dest', dest);
  assert.equal(r.status, 0, 'an evicted file is intact-in-cloud, not a verify failure');
  const out = JSON.parse(r.stdout);
  assert.deepEqual(out.evicted, [rel]);
  assert.equal(out.mismatch.length, 0, 'skipped, not read — so the tamper is not seen');
  assert.equal(out.ok, 2, 'the two non-evicted files still verify');
});

test('contract: --verify --materialise reads the dataless file (faults it back), catching the tamper (exit 1)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const rel = path.join('-repo-b', 'uuid2.jsonl');
  fs.writeFileSync(path.join(dest, rel + '.gz'), zlib.gzipSync(Buffer.from('{"tampered":true}\n')));
  const r = runCliSim('uuid2', '--verify', '--materialise', '--json', '--dest', dest);
  assert.equal(r.status, 1, 'materialise reads it, so the tamper is caught');
  const out = JSON.parse(r.stdout);
  assert.deepEqual(out.mismatch, [rel]);
  assert.equal(out.evicted.length, 0);
});

test('contract: --verify human output names the evicted skip without claiming it was verified', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const r = runCliSim('uuid2', '--verify', '--dest', dest);
  assert.equal(r.status, 0);
  assert.match(r.stdout, /1 evicted/);
  assert.match(r.stdout, /every checked transcript matches/);  // NOT "every archived"
});

// --- audit: the live store vs the archive --------------------------------
// --verify checks the archive against its manifest; --audit checks the live
// store against the archive. Pure categorisation first, then behaviour.

test('auditCategorize buckets synced / changed / renamed / new / pruned by sha256', () => {
  const manifest = {
    'a.jsonl': { sha256: 'AA' },   // unchanged live
    'b.jsonl': { sha256: 'BB' },   // live differs → changed
    'c.jsonl': { sha256: 'CC' },   // live gone, content reappears at c2 → renamed
    'd.jsonl': { sha256: 'DD' },   // live gone, content unseen → pruned
  };
  const live = [
    { rel: 'a.jsonl', sha256: 'AA' },
    { rel: 'b.jsonl', sha256: 'BX' },
    { rel: 'c2.jsonl', sha256: 'CC' },   // c's content under a new path
    { rel: 'e.jsonl', sha256: 'EE' },    // wholly new
  ];
  const r = cc.auditCategorize(manifest, live);
  assert.deepEqual(r.synced, ['a.jsonl']);
  assert.deepEqual(r.changed, ['b.jsonl']);
  assert.deepEqual(r.renamed, [{ from: 'c.jsonl', to: 'c2.jsonl', ambiguous: false }]);
  assert.deepEqual(r.added, ['e.jsonl']);
  assert.deepEqual(r.pruned, ['d.jsonl']);
});

test('auditCategorize: a content match whose archived path is still live is a copy (new), not a rename', () => {
  const manifest = { 'a.jsonl': { sha256: 'AA' } };
  const live = [{ rel: 'a.jsonl', sha256: 'AA' }, { rel: 'copy.jsonl', sha256: 'AA' }];
  const r = cc.auditCategorize(manifest, live);
  assert.deepEqual(r.synced, ['a.jsonl']);
  assert.deepEqual(r.renamed, []);         // a.jsonl is present, so copy is not a move
  assert.deepEqual(r.added, ['copy.jsonl']);
});

test('classifyDivergence: a pure append is grown; a prefix loss is shrunk; anything else rewritten', () => {
  const base = Buffer.from('{"turn":1}\n{"turn":2}\n');
  assert.equal(cc.classifyDivergence(base, Buffer.concat([base, Buffer.from('{"turn":3}\n')])), 'grown');
  assert.equal(cc.classifyDivergence(base, base.subarray(0, 10)), 'shrunk');
  assert.equal(cc.classifyDivergence(base, Buffer.from('{"rewritten":true}\n')), 'rewritten');
  // Same length, different bytes → rewritten (the equal-content case never reaches here).
  assert.equal(cc.classifyDivergence(Buffer.from('aaaa'), Buffer.from('aaab')), 'rewritten');
});

test('contract: --audit on a store matching its archive is clean (exit 0, all synced)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const r = runCli('--audit', '--source', src, '--dest', dest, '--json');
  assert.equal(r.status, 0);
  const out = JSON.parse(r.stdout);
  assert.equal(out.synced, 3);
  assert.equal(out.mutated.length, 0);
  assert.equal(out.renamed.length, 0);
});

test('contract: --audit flags a rewritten live transcript as mutated (exit 1)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  // Rewrite a live file to different content of the same-ish length (not a growth).
  fs.writeFileSync(path.join(src, '-repo-b', 'uuid2.jsonl'), '{"rewritten":"whole"}\n');
  const r = runCli('--audit', '--source', src, '--dest', dest, '--json');
  assert.equal(r.status, 1);
  const out = JSON.parse(r.stdout);
  assert.equal(out.mutated.length, 1);
  assert.equal(out.mutated[0].rel, path.join('-repo-b', 'uuid2.jsonl'));
  assert.equal(out.mutated[0].reason, 'rewritten');
});

test('contract: --audit treats a pure append as grown, not drift (exit 0)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const f = path.join(src, '-repo-b', 'uuid2.jsonl');
  fs.appendFileSync(f, '{"turn":"appended"}\n');   // archived bytes stay a prefix
  const r = runCli('--audit', '--source', src, '--dest', dest, '--json');
  assert.equal(r.status, 0, 'a growth between archive runs is normal, not drift');
  const out = JSON.parse(r.stdout);
  assert.equal(out.grown, 1);
  assert.equal(out.mutated.length, 0);
});

test('contract: --audit flags a truncated live transcript as shrunk (exit 1)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const f = path.join(src, '-repo-a', 'uuid1.jsonl');   // was two turns
  fs.writeFileSync(f, '{"turn":1}\n');                   // a prefix of the archived bytes
  const r = runCli('--audit', '--source', src, '--dest', dest, '--json');
  assert.equal(r.status, 1);
  const out = JSON.parse(r.stdout);
  assert.equal(out.mutated.length, 1);
  assert.equal(out.mutated[0].reason, 'shrunk');
});

test('contract: --audit detects a renamed live transcript (exit 1, names old → new)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  // Move a live session to a new path without re-archiving it.
  fs.renameSync(path.join(src, '-repo-b', 'uuid2.jsonl'), path.join(src, '-repo-b', 'renamed.jsonl'));
  const r = runCli('--audit', '--source', src, '--dest', dest, '--json');
  assert.equal(r.status, 1);
  const out = JSON.parse(r.stdout);
  assert.equal(out.renamed.length, 1);
  assert.equal(out.renamed[0].from, path.join('-repo-b', 'uuid2.jsonl'));
  assert.equal(out.renamed[0].to, path.join('-repo-b', 'renamed.jsonl'));
});

test('contract: --audit counts a pruned source as expected, not drift (exit 0)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  fs.rmSync(path.join(src, '-repo-b', 'uuid2.jsonl'));   // Claude Code cleanup
  const r = runCli('--audit', '--source', src, '--dest', dest, '--json');
  assert.equal(r.status, 0);
  const out = JSON.parse(r.stdout);
  assert.equal(out.pruned, 1);
  assert.equal(out.mutated.length, 0);
  assert.equal(out.renamed.length, 0);
});

test('contract: --audit counts an unarchived live file as new, not drift (exit 0)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  fs.writeFileSync(path.join(src, '-repo-b', 'fresh.jsonl'), '{"brand":"new"}\n');
  const r = runCli('--audit', '--source', src, '--dest', dest, '--json');
  assert.equal(r.status, 0);
  const out = JSON.parse(r.stdout);
  assert.equal(out.added, 1);
  assert.equal(out.mutated.length, 0);
});

test('contract: --audit human output names drift and exits 1', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  fs.writeFileSync(path.join(src, '-repo-b', 'uuid2.jsonl'), '{"rewritten":"whole"}\n');
  const r = runCli('--audit', '--source', src, '--dest', dest);
  assert.equal(r.status, 1);
  assert.match(r.stdout, /REWRITTEN.*uuid2\.jsonl/);
});

test('contract: --audit leaves a changed file undetermined when its archive copy is dataless (exit 0)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  fs.writeFileSync(path.join(src, '-repo-b', 'uuid2.jsonl'), '{"rewritten":"whole"}\n');  // would be mutated
  const r = runCliSim('uuid2', '--audit', '--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 0, 'an undetermined (evicted archive copy) file is not proven drift');
  const out = JSON.parse(r.stdout);
  assert.equal(out.mutated.length, 0, 'not classified — the archived bytes were not faulted back');
  assert.deepEqual(out.evicted.map((e) => e.rel), [path.join('-repo-b', 'uuid2.jsonl')]);
});

test('contract: --audit --materialise reads the dataless archive copy and flags the mutation (exit 1)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  fs.writeFileSync(path.join(src, '-repo-b', 'uuid2.jsonl'), '{"rewritten":"whole"}\n');
  const r = runCliSim('uuid2', '--audit', '--materialise', '--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 1);
  const out = JSON.parse(r.stdout);
  assert.equal(out.mutated.length, 1);
  assert.equal(out.evicted.length, 0);
});

test('drift guard: every flag --help prints appears in the man page (superset relation)', () => {
  const help = execFileSync('node', [SCRIPT, '-h'], { encoding: 'utf8' });
  const page = fs.readFileSync(path.join(__dirname, 'man', 'ccarchive.1'), 'utf8');
  // Roff hyphenates flags as \-\-flag; normalise the page before matching.
  const pageFlat = page.replace(/\\-/g, '-');
  const flags = [...new Set(help.match(/--[\w-]+/g))];
  assert.ok(flags.length >= 8, `expected a real flag list, got ${flags.length}`);
  for (const flag of flags) {
    assert.ok(pageFlat.includes(flag), `man page must document ${flag} (--help is the digest, the page the superset)`);
  }
});

// --- restore: archive → live store ---------------------------------------
// The inverse of --audit. Pure decision helpers first, then the two shapes
// (full / delta) driven over a fixture tree: bucket by bucket, plus the two
// safety rails — the newer-live refusal and the grown-bucket exclusion.

function runRestore(src, dest, ...flags) {
  const r = spawnSync('node', [SCRIPT, '--restore', '--json', '--source', src, '--dest', dest, ...flags],
    { encoding: 'utf8' });
  return { status: r.status, report: r.stdout ? JSON.parse(r.stdout) : null, stderr: r.stderr };
}

// The archived copy's stamped mtime (ms) — the reference the newer-live rule uses.
function gzMtimeMs(dest, rel) {
  return fs.statSync(path.join(dest, rel + '.gz')).mtimeMs;
}

test('classifyRestore: no live file is a plain restore (missing)', () => {
  const a = Buffer.from('{"turn":1}\n');
  assert.deepEqual(cc.classifyRestore(a, null, 1000, null, false), { action: 'restore', reason: 'missing' });
});

test('classifyRestore: an identical live file is skipped, never rewritten', () => {
  const a = Buffer.from('{"turn":1}\n');
  assert.deepEqual(cc.classifyRestore(a, Buffer.from('{"turn":1}\n'), 1000, 9999, false),
    { action: 'skip', reason: 'identical' });   // newer mtime is irrelevant when bytes match
});

test('classifyRestore: a live file the archive is a prefix of is ahead (grown) — skipped, not a target', () => {
  const a = Buffer.from('{"turn":1}\n');
  const live = Buffer.from('{"turn":1}\n{"turn":2}\n');   // archive is a strict prefix
  assert.deepEqual(cc.classifyRestore(a, live, 1000, 500, false), { action: 'skip', reason: 'ahead' });
});

test('classifyRestore: a diverged, newer live file is refused unless forced', () => {
  const a = Buffer.from('{"turn":1}\n{"turn":2}\n');
  const live = Buffer.from('{"rewritten":true}\n');
  assert.deepEqual(cc.classifyRestore(a, live, 1000, 5000, false), { action: 'refuse', reason: 'newer' });
  assert.deepEqual(cc.classifyRestore(a, live, 1000, 5000, true), { action: 'restore', reason: 'forced-newer' });
});

test('classifyRestore: a diverged, not-newer live file restores (the archive is at least as recent)', () => {
  const a = Buffer.from('{"turn":1}\n{"turn":2}\n');
  assert.deepEqual(cc.classifyRestore(a, Buffer.from('{"rewritten":true}\n'), 5000, 1000, false),
    { action: 'restore', reason: 'rewritten' });
  assert.deepEqual(cc.classifyRestore(a, a.subarray(0, 5), 5000, 1000, false),
    { action: 'restore', reason: 'shrunk' });
});

test('isInsideRoot: a target under the root passes; an equal or escaping path fails', () => {
  assert.equal(cc.isInsideRoot('/src', '/src/-repo/a.jsonl'), true);
  assert.equal(cc.isInsideRoot('/src', '/src'), false);              // the root itself is not a target
  assert.equal(cc.isInsideRoot('/src', '/src/../evil.jsonl'), false); // zip-slip escape
  assert.equal(cc.isInsideRoot('/src', '/elsewhere/x.jsonl'), false);
});

test('contract: --restore with no manifest exits 1 (nothing to restore from)', () => {
  const { dir } = makeTree();
  const emptyDest = path.join(dir, 'empty-archive');
  const r = runRestore(path.join(dir, 'projects'), emptyDest);
  assert.equal(r.status, 1);
  assert.match(r.stderr, /nothing to restore/);
});

test('contract: full --restore rebuilds a wiped live store, byte-identical, and re-audits clean', () => {
  const { dir, src, dest } = makeTree();
  runJson(src, dest);                                   // archive all three
  const originals = {};
  for (const rel of ['-repo-a/uuid1.jsonl', '-repo-a/uuid1/subagents/agent-x.jsonl', '-repo-b/uuid2.jsonl']) {
    originals[rel] = fs.readFileSync(path.join(src, rel));
  }
  fs.rmSync(src, { recursive: true });                  // the whole live store is lost
  assert.ok(!fs.existsSync(src));

  const r = runRestore(src, dest);
  assert.equal(r.status, 0);
  assert.equal(r.report.mode, 'full');
  assert.equal(r.report.restored.length, 3);
  for (const [rel, bytes] of Object.entries(originals)) {
    assert.deepEqual(fs.readFileSync(path.join(src, rel)), bytes, `${rel} restored byte-identical`);
  }
  // The rebuilt store now matches the archive.
  assert.equal(runCli('--audit', '--source', src, '--dest', dest, '--json').status, 0);
});

test('contract: full --restore is idempotent — a second run skips every identical file (exit 0)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const r = runRestore(src, dest);                      // store already matches archive
  assert.equal(r.status, 0);
  assert.equal(r.report.restored.length, 0);
  assert.equal(r.report.skipped.filter((s) => s.reason === 'identical').length, 3);
});

test('contract: delta --restore repairs a mutated live file, leaving synced siblings alone', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const rel = path.join('-repo-b', 'uuid2.jsonl');
  const f = path.join(src, rel);
  const archived = zlib.gunzipSync(fs.readFileSync(path.join(dest, rel + '.gz')));
  fs.writeFileSync(f, '{"rewritten":"whole"}\n');       // mutated (not a growth)
  const past = gzMtimeMs(dest, rel) / 1000 - 10;        // older than the archive → not in-flight
  fs.utimesSync(f, past, past);

  const r = runRestore(src, dest, '--delta');
  assert.equal(r.status, 0);
  assert.equal(r.report.mode, 'delta');
  assert.equal(r.report.considered, 1);                 // only the mutated file is a target
  assert.equal(r.report.restored.length, 1);
  assert.equal(r.report.restored[0].rel, rel);
  assert.equal(r.report.restored[0].reason, 'rewritten');
  assert.deepEqual(fs.readFileSync(f), archived, 'the mutated file is back to the archived bytes');
});

test('contract: delta --restore rehydrates a pruned (deleted) live file', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const rel = path.join('-repo-b', 'uuid2.jsonl');
  const archived = zlib.gunzipSync(fs.readFileSync(path.join(dest, rel + '.gz')));
  fs.rmSync(path.join(src, rel));                        // Claude Code cleanup / accidental delete

  const r = runRestore(src, dest, '--delta');
  assert.equal(r.status, 0);
  assert.equal(r.report.restored.length, 1);
  assert.equal(r.report.restored[0].reason, 'missing');
  assert.deepEqual(fs.readFileSync(path.join(src, rel)), archived);
});

test('contract: delta --restore re-materialises a renamed OLD path and leaves the live rename untouched', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const from = path.join('-repo-b', 'uuid2.jsonl');
  const to = path.join('-repo-b', 'renamed.jsonl');
  const archived = zlib.gunzipSync(fs.readFileSync(path.join(dest, from + '.gz')));
  fs.renameSync(path.join(src, from), path.join(src, to));   // move without re-archiving

  const r = runRestore(src, dest, '--delta');
  assert.equal(r.status, 0);
  assert.equal(r.report.restored.length, 1);
  assert.equal(r.report.restored[0].rel, from, 'restores the archived (old) path');
  // Old path re-materialised from the archive…
  assert.deepEqual(fs.readFileSync(path.join(src, from)), archived);
  // …and the live renamed copy at the new path is left exactly as it was.
  assert.deepEqual(fs.readFileSync(path.join(src, to)), archived);
});

test('contract: the grown bucket is never a restore target — full skips it (ahead), delta ignores it', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const rel = path.join('-repo-b', 'uuid2.jsonl');
  const f = path.join(src, rel);
  fs.appendFileSync(f, '{"turn":"appended-in-flight"}\n');   // archived bytes stay a prefix → grown
  const grownBytes = fs.readFileSync(f);

  // Full restore must NOT clobber it — the live tail would be lost.
  const full = runRestore(src, dest);
  assert.equal(full.status, 0);
  assert.equal(full.report.restored.find((x) => x.rel === rel), undefined, 'grown file is not restored');
  assert.ok(full.report.skipped.some((s) => s.rel === rel && s.reason === 'ahead'));
  assert.deepEqual(fs.readFileSync(f), grownBytes, 'the in-flight append survives a full restore');

  // Delta restore does not even consider it (it is not audit drift).
  const delta = runRestore(src, dest, '--delta');
  assert.equal(delta.status, 0);
  assert.equal(delta.report.considered, 0);
  assert.deepEqual(fs.readFileSync(f), grownBytes);
});

test('contract: a mutated live file NEWER than the archive is refused (exit 1), untouched; --force overwrites', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const rel = path.join('-repo-b', 'uuid2.jsonl');
  const f = path.join(src, rel);
  const archived = zlib.gunzipSync(fs.readFileSync(path.join(dest, rel + '.gz')));
  fs.writeFileSync(f, '{"maybe":"in-flight rewrite"}\n');    // diverged, not a growth
  const future = gzMtimeMs(dest, rel) / 1000 + 10;           // newer than the archive
  fs.utimesSync(f, future, future);
  const mutatedBytes = fs.readFileSync(f);

  const refused = runRestore(src, dest, '--delta');
  assert.equal(refused.status, 1, 'a newer live file must not be silently overwritten');
  assert.equal(refused.report.refused.length, 1);
  assert.equal(refused.report.refused[0].rel, rel);
  assert.equal(refused.report.refused[0].reason, 'newer');
  assert.deepEqual(fs.readFileSync(f), mutatedBytes, 'the live file is left intact behind the refusal');

  // The human report also names the refusal on a non-zero exit.
  const human = runCli('--restore', '--delta', '--source', src, '--dest', dest);
  assert.equal(human.status, 1);
  assert.match(human.stdout, /REFUSED.*uuid2\.jsonl/);
  assert.match(human.stdout, /newer than the archived copy/);

  // --force is the deliberate override.
  const forced = runRestore(src, dest, '--delta', '--force');
  assert.equal(forced.status, 0);
  assert.equal(forced.report.restored.length, 1);
  assert.equal(forced.report.restored[0].reason, 'forced-newer');
  assert.deepEqual(fs.readFileSync(f), archived);
});

test('contract: --restore --dry-run previews the plan and writes nothing', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const rel = path.join('-repo-b', 'uuid2.jsonl');
  fs.rmSync(path.join(src, rel));                            // a pruned file to rehydrate
  const r = runRestore(src, dest, '--delta', '--dry-run');
  assert.equal(r.status, 0);
  assert.equal(r.report.dryRun, true);
  assert.equal(r.report.restored.length, 1);                // reported…
  assert.ok(!fs.existsSync(path.join(src, rel)), '…but nothing written on a dry run');
});

test('contract: restore refuses a manifest key that would escape the live root (exit 1, writes nothing outside)', () => {
  const { dir } = makeTree();
  const src = path.join(dir, 'restore-target');
  const dest = path.join(dir, 'evil-archive');
  fs.mkdirSync(src, { recursive: true });
  // A hand-built manifest whose key climbs out of the source tree (zip-slip).
  cc.saveManifest(dest, { '../escaped.jsonl': { sha256: 'x', rawBytes: 1 } });
  resign(dest);                                              // signed, so only the path guard is under test
  const escapee = path.join(dir, 'escaped.jsonl');
  assert.ok(!fs.existsSync(escapee));

  const r = runRestore(src, dest);
  assert.equal(r.status, 1);
  assert.equal(r.report.errors.length, 1);
  assert.equal(r.report.errors[0].reason, 'escapes-root');
  assert.ok(!fs.existsSync(escapee), 'no write may land outside the live root');
});

test('contract: restore reports a manifest entry whose .gz is gone as an error (exit 1)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const rel = path.join('-repo-b', 'uuid2.jsonl');
  fs.rmSync(path.join(src, rel));                            // pruned live…
  fs.rmSync(path.join(dest, rel + '.gz'));                   // …and the archive copy is also gone
  const r = runRestore(src, dest, '--delta');
  assert.equal(r.status, 1);
  assert.equal(r.report.errors.length, 1);
  assert.equal(r.report.errors[0].reason, 'no-archive');
});

// --- manifest signing: tamper-evidence (HMAC-SHA256) ---------------------
// The sha256 manifest catches accidental corruption but not a tamperer who
// rewrites a .gz AND the manifest to match. Signing closes that: a detached
// HMAC over the manifest bytes, keyed off the archive volume. Pure verdict units
// first, then the write→verify→tamper behaviour, then failure semantics and
// rotation. Every spawn runs under a throwaway CCARCHIVE_KEYFILE (top of file);
// tests needing key isolation override it per-run.
const crypto = require('node:crypto');

// A run under a specific signing-key file (isolates no-key / wrong-key / rekey).
function runCliKey(keyFile, ...args) {
  const r = spawnSync('node', [SCRIPT, ...args],
    { encoding: 'utf8', env: { ...process.env, CCARCHIVE_KEYFILE: keyFile } });
  return { status: r.status, stdout: r.stdout, stderr: r.stderr };
}
function freshKeyFile() {
  return path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'ccarchive-k-')), 'k.key');
}

test('keyId is a stable 12-hex fingerprint; distinct keys fingerprint distinctly', () => {
  const k = crypto.randomBytes(32);
  assert.match(cc.keyId(k), /^[0-9a-f]{12}$/);
  assert.equal(cc.keyId(k), cc.keyId(Buffer.from(k)));            // deterministic
  assert.notEqual(cc.keyId(k), cc.keyId(crypto.randomBytes(32))); // key-dependent
});

test('macEqual is a constant-time hex compare that rejects malformed / short input', () => {
  const a = crypto.createHmac('sha256', 'k').update('x').digest('hex');
  assert.equal(cc.macEqual(a, a), true);
  assert.equal(cc.macEqual(a, a.slice(0, -2) + '00'), false);
  assert.equal(cc.macEqual(a, 'deadbeef'), false);   // length mismatch
  assert.equal(cc.macEqual(a, 'nothex!!'), false);   // unparseable
  assert.equal(cc.macEqual('', ''), false);          // empty is never a match
});

test('verifySignature: verified / tampered / key-mismatch / unsigned / no-key', () => {
  const key = crypto.randomBytes(32);
  const bytes = Buffer.from('{"a.jsonl":{"sha256":"1"}}\n');
  const good = { algorithm: 'HMAC-SHA256', keyId: cc.keyId(key), mac: cc.computeMac(key, bytes) };

  assert.equal(cc.verifySignature(bytes, good, key).state, 'verified');
  // Manifest bytes changed after signing → same key, MAC no longer matches.
  assert.equal(cc.verifySignature(Buffer.from('{"a.jsonl":{"sha256":"2"}}\n'), good, key).state, 'tampered');
  // A signature made by a different key.
  const other = crypto.randomBytes(32);
  const foreign = { algorithm: 'HMAC-SHA256', keyId: cc.keyId(other), mac: cc.computeMac(other, bytes) };
  assert.equal(cc.verifySignature(bytes, foreign, key).state, 'key-mismatch');
  // No signature at all, but a key present → migratable.
  assert.equal(cc.verifySignature(bytes, null, key).state, 'unsigned');
  // No key → unverifiable, whether or not a sig is present.
  assert.equal(cc.verifySignature(bytes, good, null).state, 'no-key');
  assert.equal(cc.verifySignature(bytes, null, null).state, 'no-key');
});

test('contract: an archive run signs the manifest (sidecar written) and --verify reports it verified', () => {
  const { src, dest } = makeTree();
  const j = runJson(src, dest);
  assert.equal(j.signed, true);
  const sig = JSON.parse(fs.readFileSync(path.join(dest, 'manifest.json.sig'), 'utf8'));
  assert.equal(sig.algorithm, 'HMAC-SHA256');
  assert.match(sig.mac, /^[0-9a-f]{64}$/);
  // The MAC is over the exact manifest bytes.
  const key = cc.loadKey(process.env.CCARCHIVE_KEYFILE);
  assert.equal(sig.mac, cc.computeMac(key, fs.readFileSync(path.join(dest, 'manifest.json'))));

  const r = runCli('--verify', '--dest', dest, '--json');
  assert.equal(r.status, 0);
  assert.equal(JSON.parse(r.stdout).signature.state, 'verified');

  const human = runCli('--verify', '--dest', dest);
  assert.match(human.stdout, /manifest signature verified/);
});

test('contract: editing any manifest byte (no hash change) is caught by the signature alone (exit 1)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  // Flip a non-hash field: the .gz still matches its recorded sha256, so the hash
  // pass is untouched — only the signature can catch this.
  const mf = cc.loadManifest(dest);
  mf['-repo-b/uuid2.jsonl'].archivedAt = '1999-01-01T00:00:00.000Z';
  cc.saveManifest(dest, mf);                                 // rewrites bytes, does NOT re-sign
  const r = runCli('--verify', '--dest', dest, '--json');
  assert.equal(r.status, 1);
  const out = JSON.parse(r.stdout);
  assert.equal(out.signature.state, 'tampered');
  assert.equal(out.mismatch.length, 0, 'the hash check still passes — the signature is what fails');
});

test('contract: the closed caveat — a rewritten .gz AND a matching manifest hash is still caught (exit 1)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const rel = '-repo-b/uuid2.jsonl';
  // A sophisticated tamperer: forge the transcript AND update the manifest hash so
  // the sha256 check would pass. Before signing, --verify passed here (the caveat).
  const forged = Buffer.from('{"forged":"history"}\n');
  fs.writeFileSync(path.join(dest, rel + '.gz'), zlib.gzipSync(forged));
  const mf = cc.loadManifest(dest);
  mf[rel].sha256 = cc.sha256(forged);                        // hash now matches the forgery
  mf[rel].rawBytes = forged.length;                          // and so does the length beside it (HD7)
  cc.saveManifest(dest, mf);                                 // …but the tamperer can't re-sign
  const r = runCli('--verify', '--dest', dest, '--json');
  assert.equal(r.status, 1, 'the signature catches what the hash cannot');
  const out = JSON.parse(r.stdout);
  assert.equal(out.mismatch.length, 0, 'hash agrees with the forged .gz — the OLD gap');
  assert.equal(out.signature.state, 'tampered', 'the manifest no longer matches its signature');
});

test('contract: --verify with no key is UNVERIFIABLE, not green — never silently passes (exit 1)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);                                        // signed under the shared test key
  const absent = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'ccarchive-nokey-')), 'missing.key');
  const r = runCliKey(absent, '--verify', '--dest', dest, '--json');
  assert.equal(r.status, 1, 'an unverifiable signature must not exit 0');
  assert.equal(JSON.parse(r.stdout).signature.state, 'no-key');
  assert.ok(!fs.existsSync(absent), '--verify must NOT mint a key (that would defeat the check)');
});

test('contract: a missing signature on a key-present archive prompts migration, not green (exit 1)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  fs.rmSync(path.join(dest, 'manifest.json.sig'));           // legacy / removed signature
  const r = runCli('--verify', '--dest', dest, '--json');
  assert.equal(r.status, 1);
  assert.equal(JSON.parse(r.stdout).signature.state, 'unsigned');
  assert.match(runCli('--verify', '--dest', dest).stdout, /NOT signed/);
});

test('contract: an unsigned manifest is refused by an ordinary run; --rekey is the deliberate migration (HL3)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  fs.rmSync(path.join(dest, 'manifest.json.sig'));           // a pre-signing archive, or a removed signature
  assert.equal(runCli('--verify', '--dest', dest, '--json').status, 1);   // unsigned → fails
  const before = fs.readFileSync(cc.manifestPath(dest));
  const refused = runCli('--json', '--source', src, '--dest', dest);
  assert.equal(refused.status, 2, 'an unauthenticated index is never re-signed by an ordinary run');
  assert.equal(JSON.parse(refused.stdout).state, 'unsigned');
  assert.ok(!fs.existsSync(path.join(dest, 'manifest.json.sig')), 'no signature was written');
  assert.deepEqual(fs.readFileSync(cc.manifestPath(dest)), before);
  // The operator, satisfied, migrates it deliberately; runs then proceed.
  assert.equal(runCli('--rekey', '--dest', dest).status, 2, 'rekey will not re-sign what it could not verify (HD3)');
  assert.equal(runCli('--rekey', '--accept-unverified', '--dest', dest).status, 0);
  assert.equal(runCli('--source', src, '--dest', dest).status, 0);
  const r = runCli('--verify', '--dest', dest, '--json');
  assert.equal(r.status, 0);
  assert.equal(JSON.parse(r.stdout).signature.state, 'verified');
});

test('contract: a signature from a different key is flagged key-mismatch (exit 1)', () => {
  const { src, dest } = makeTree();
  const keyA = freshKeyFile();
  runCliKey(keyA, '--json', '--source', src, '--dest', dest);   // signed by key A
  const keyB = freshKeyFile();
  cc.mintKey(keyB);                                             // a real, different key
  const r = runCliKey(keyB, '--verify', '--dest', dest, '--json');   // verified with key B
  assert.equal(r.status, 1);
  assert.equal(JSON.parse(r.stdout).signature.state, 'key-mismatch');
});

test('contract: --rekey rolls the key and re-signs; the old key no longer verifies, the new one does', () => {
  const { src, dest } = makeTree();
  const key = freshKeyFile();
  runCliKey(key, '--json', '--source', src, '--dest', dest);
  const before = fs.readFileSync(key, 'utf8');
  const oldSigMac = JSON.parse(fs.readFileSync(path.join(dest, 'manifest.json.sig'), 'utf8')).mac;

  const rk = runCliKey(key, '--rekey', '--dest', dest, '--json');
  assert.equal(rk.status, 0);
  const out = JSON.parse(rk.stdout);
  assert.equal(out.rekeyed, true);
  assert.equal(out.manifestSigned, true);
  assert.notEqual(fs.readFileSync(key, 'utf8'), before, 'the key file was replaced');
  const newSigMac = JSON.parse(fs.readFileSync(path.join(dest, 'manifest.json.sig'), 'utf8')).mac;
  assert.notEqual(newSigMac, oldSigMac, 'the manifest was re-signed under the new key');

  // The rolled-in key verifies the re-signed manifest.
  assert.equal(runCliKey(key, '--verify', '--dest', dest, '--json').status, 0);
});

test('contract: --rekey with no manifest yet still mints a ready key (exit 0)', () => {
  const dest = fs.mkdtempSync(path.join(os.tmpdir(), 'ccarchive-rk-'));
  const key = freshKeyFile();
  const rk = runCliKey(key, '--rekey', '--dest', dest, '--json');
  assert.equal(rk.status, 0);
  assert.equal(JSON.parse(rk.stdout).manifestSigned, false);
  assert.ok(fs.existsSync(key), 'the key is minted even without a manifest to sign');
});

test('HD10, HD14: a run closes a signing key other accounts could read; a key that is not all hex is refused, once named', () => {
  const { src, dest } = makeTree();
  const key = freshKeyFile();
  fs.writeFileSync(key, 'ab'.repeat(32) + '\n');
  fs.chmodSync(key, 0o644);
  const v = runCliKey(key, '--dry-run', '--source', src, '--dest', dest);
  assert.equal(fs.statSync(key).mode & 0o777, 0o644, 'a dry run changes nothing');
  assert.equal(v.status, 0);
  const r = runCliKey(key, '--source', src, '--dest', dest);
  assert.equal(r.status, 0);
  assert.equal(fs.statSync(key).mode & 0o777, 0o600);
  assert.match(r.stderr, /could open the signing key .*mode 0644\); it is now 0600/);
  assert.equal(runCliKey(key, '--source', src, '--dest', dest).stderr.includes('signing key'), false, 'said once');
  fs.writeFileSync(key, 'abcdzz' + 'ab'.repeat(29));             // Buffer.from would read two bytes
  const bad = runCliKey(key, '--verify', '--dest', dest);
  assert.equal(bad.status, 2);
  assert.match(bad.stderr, /^ccarchive: the signing key at .* is empty or not hex/);
});

test('HD7: a small file that unpacks to hundreds of MB is not unpacked to be judged', () => {
  const { src, dest } = makeTree();
  const key = freshKeyFile();
  assert.equal(runCliKey(key, '--source', src, '--dest', dest).status, 0);
  const bomb = zlib.gzipSync(Buffer.alloc(256 * 1024 * 1024));
  assert.ok(bomb.length < 1024 * 1024);
  fs.writeFileSync(path.join(dest, '-repo-b', 'planted.jsonl.gz'), bomb);        // no entry, no live copy
  fs.writeFileSync(path.join(dest, REL_B + '.gz'), bomb);                        // over an indexed mirror
  // Peak memory of the child itself, read as it exits.
  const probe = path.join(path.dirname(key), 'peak.js');
  fs.writeFileSync(probe, "process.on('exit', () => require('fs').writeFileSync(process.env.PEAK_OUT, String(process.resourceUsage().maxRSS)));");
  const peak = (...args) => {
    const at = path.join(path.dirname(key), 'peak.txt');
    const r = spawnSync('node', ['-r', probe, SCRIPT, ...args], { encoding: 'utf8', env: { ...process.env, CCARCHIVE_KEYFILE: key, PEAK_OUT: at } });
    return { ...r, mb: Number(fs.readFileSync(at, 'utf8')) / 1024 };
  };
  const v = peak('--verify', '--json', '--dest', dest);
  assert.deepEqual(JSON.parse(v.stdout).mismatch, [REL_B], 'longer than the record is a mismatch, as it was');
  const r = peak('--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 1);
  assert.deepEqual(JSON.parse(r.stdout).setAside.map((s) => [s.rel, s.reason]).sort(), [
    [REL_B, 'disagrees-with-entry-differs-from-live'], [path.join('-repo-b', 'planted.jsonl'), 'no-entry-no-live-copy']].sort());
  // A bare node is about 45 MB; the planted text alone is 256.
  for (const x of [v, r]) assert.ok(x.mb < 230, `peak ${x.mb} MB`);
  // The longest text that is still right is read: the record's own length, exactly.
  const m = cc.loadManifest(dest)[REL_B];
  assert.equal(cc.readMirror(path.join(dest, REL_B + '.gz'), m.rawBytes).ok, true);
  assert.equal(cc.readMirror(path.join(dest, REL_B + '.gz'), m.rawBytes - 1).kind, 'oversize');
  assert.equal(cc.expectedMax({ sha256: 'x' }, 5), 2 ** 31 - 1, 'an entry with no recorded length is never cut short');
  assert.equal(cc.expectedMax({ rawBytes: 3 }, 5), 5);
  assert.equal(cc.expectedMax(null, null, [{ rawBytes: 7 }, { rawBytes: 9 }]), 9);
  assert.equal(cc.expectedMax(null, null, [{ rawBytes: 7 }, {}]), 2 ** 31 - 1);
  assert.equal(cc.expectedMax(null, null, [{ rawBytes: -1 }]), 2 ** 31 - 1, 'a kept version of an entry with no length');
  assert.equal(cc.expectedMax(null, null), 64 * 1024 * 1024);
});

test('HD8: a file name cannot print a line of its own in a report', () => {
  const { src, dest } = makeTree();
  const evil = '-repo-b\n  ✓ every archived transcript matches its recorded sha256.\x1b[2K';
  fs.mkdirSync(path.join(src, evil));
  fs.writeFileSync(path.join(src, evil, 'u.jsonl'), '{"a":1}\n{"b":2}\n');
  const args = ['--source', src, '--dest', dest];
  assert.equal(runCli(...args).status, 0);
  const later = new Date(Date.now() + 5000);
  fs.writeFileSync(path.join(src, evil, 'u.jsonl'), '{"z":9}\n');
  fs.utimesSync(path.join(src, evil, 'u.jsonl'), later, later);
  const run = runCli(...args);
  assert.equal(run.status, 1);
  fs.writeFileSync(path.join(dest, evil, 'u.jsonl.gz'), 'not gzip');
  for (const out of [run.stdout, runCli('--verify', '--dest', dest).stdout, runCli('--audit', ...args).stdout]) {
    assert.match(out, /-repo-b\\n  ✓ every archived/, 'the name is shown, escaped');
    assert.doesNotMatch(out, /^  ✓ every archived transcript matches/m);
    assert.doesNotMatch(out, /\x1b/);
  }
});

test('HD12: a refusal before the run starts still gives --json an object', () => {
  const { dir, src, dest } = makeTree();
  assert.equal(runCli('--source', src, '--dest', dest).status, 0);
  const empty = path.join(dir, 'moved');
  fs.mkdirSync(empty);
  const repo = path.join(dir, 'repo');
  fs.mkdirSync(path.join(repo, '.git'), { recursive: true });
  for (const [code, args] of [
    ['ENOSOURCE', ['--source', empty, '--dest', dest]],
    ['EREPODEST', ['--source', src, '--dest', path.join(repo, 'archive')]],
    ['ENOMANIFEST', ['--restore', '--source', src, '--dest', path.join(dir, 'nothing')]],
  ]) {
    const r = runCli('--json', ...args);
    assert.equal(r.status, 1, code);
    const j = JSON.parse(r.stdout);
    assert.equal(j.code, code);
    assert.ok(r.stderr.endsWith(`ccarchive: ${j.error}\n`), r.stderr);
  }
});

test('HD15: the version line says when a kept version is of a transcript --force replaced', () => {
  const { src, dest } = makeTree();
  assert.equal(runCli('--source', src, '--dest', dest).status, 0);
  const later = new Date(Date.now() + 5000);
  const live = path.join(src, REL_B);
  fs.writeFileSync(live, '{"rewritten":true}\n');
  fs.utimesSync(live, later, later);
  const { stdout } = runCli('--force', '--source', src, '--dest', dest);
  assert.match(stdout, /1 version kept: transcripts or other append-only records replaced by --force —/);
  assert.doesNotMatch(stdout, /living documents/);
});

test('the signing key is minted mode 0600 (readable only by its owner)', () => {
  const { src, dest } = makeTree();
  const key = freshKeyFile();
  runCliKey(key, '--json', '--source', src, '--dest', dest);
  assert.equal(fs.statSync(key).mode & 0o777, 0o600);
});

test('defaultKeyFile is under ~/.claude and CCARCHIVE_KEYFILE overrides it', () => {
  assert.equal(cc.defaultKeyFile('/Users/x'), '/Users/x/.claude/ccarchive-signing.key');
  const saved = process.env.CCARCHIVE_KEYFILE;
  try {
    process.env.CCARCHIVE_KEYFILE = '/tmp/override.key';
    assert.equal(cc.resolveKeyPath('/Users/x'), '/tmp/override.key');
    delete process.env.CCARCHIVE_KEYFILE;
    assert.equal(cc.resolveKeyPath('/Users/x'), '/Users/x/.claude/ccarchive-signing.key');
  } finally { process.env.CCARCHIVE_KEYFILE = saved; }
});

// --- widened capture: tool-result sidecars, memory, top-level history -----
// ccarchive keys everything on the source-relative path + ".gz", so a non-.jsonl
// file is first-class the moment the walk allowlists it. These tests cover the
// three new classes end to end (capture → verify → audit → restore), the
// documented exclusions, the external history.jsonl reach-up, and backwards
// compatibility with an archive written before the classes existed.

// A wider fixture than makeTree(): a transcript, a subagent log with its
// metadata sidecar, both tool-result sidecar shapes (modern tool-results/ and
// legacy toolu_), two memory .md files, an excluded WebFetch PDF, an excluded
// .meta.json OUTSIDE subagents/ (the scoping decision, exercised end to end),
// and the top-level history.jsonl that lives ONE LEVEL ABOVE projects/.
// Every byte here is synthetic: no real session, agent id or path appears.
function makeWideTree() {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'ccarchive-wide-'));
  const src = path.join(dir, 'projects');
  const dest = path.join(dir, 'archive');
  const uuidDir = path.join(src, '-repo-a', 'uuid1');
  fs.mkdirSync(path.join(uuidDir, 'tool-results'), { recursive: true });
  fs.mkdirSync(path.join(uuidDir, 'subagents'), { recursive: true });
  fs.mkdirSync(path.join(src, '-repo-a', 'memory'), { recursive: true });
  fs.writeFileSync(path.join(src, '-repo-a', 'uuid1.jsonl'), '{"turn":1}\n');
  fs.writeFileSync(path.join(uuidDir, 'subagents', 'agent-a1.jsonl'), '{"sub":true}\n');
  fs.writeFileSync(path.join(uuidDir, 'subagents', 'agent-a1.meta.json'),
    JSON.stringify({ agentType: 'general-purpose', description: 'a synthetic agent',
      toolUseId: 'toolu_synthetic', spawnDepth: 1, model: 'a-model' }) + '\n');
  fs.writeFileSync(path.join(uuidDir, 'tool-results', 'big-output.txt'), 'LARGE TOOL OUTPUT PAYLOAD\n');
  fs.writeFileSync(path.join(uuidDir, 'toolu_01ABC.json'), '{"legacy":"sidecar"}\n');
  fs.writeFileSync(path.join(src, '-repo-a', 'memory', 'MEMORY.md'), '# index\n- entry\n');
  fs.writeFileSync(path.join(src, '-repo-a', 'memory', 'entry.md'), 'some learned context\n');
  fs.writeFileSync(path.join(src, '-repo-a', 'webfetch-abc.pdf'), '%PDF-1.4 fake\n');   // excluded
  fs.writeFileSync(path.join(src, '-repo-a', 'stray.meta.json'), '{"outside":"subagents"}\n'); // excluded
  fs.writeFileSync(path.join(dir, 'history.jsonl'), '{"prompt":"hi"}\n');               // above projects/
  return { dir, src, dest };
}

test('captureClass allowlists transcripts, subagent metadata, tool-result sidecars and memory; excludes the rest', () => {
  assert.equal(cc.captureClass(path.join('-repo', 'uuid.jsonl')), 'transcript');
  assert.equal(cc.captureClass(path.join('-repo', 'uuid', 'subagents', 'a.jsonl')), 'transcript');
  assert.equal(cc.captureClass(path.join('-repo', 'uuid', 'subagents', 'a.meta.json')), 'subagent-meta');
  assert.equal(cc.captureClass(path.join('-repo', 'uuid', 'tool-results', 'big.txt')), 'tool-result');
  assert.equal(cc.captureClass(path.join('-repo', 'uuid', 'tool-results', 'big.json')), 'tool-result');
  assert.equal(cc.captureClass(path.join('-repo', 'uuid', 'toolu_01ABC.txt')), 'tool-result');
  assert.equal(cc.captureClass(path.join('-repo', 'memory', 'MEMORY.md')), 'memory');
  assert.equal(cc.captureClass(path.join('-repo', 'memory', 'entry.md')), 'memory');
  // Excluded by allowlist — an unrecognised file is not swept in.
  assert.equal(cc.captureClass(path.join('-repo', 'webfetch-abc.pdf')), null);
  assert.equal(cc.captureClass(path.join('-repo', 'notes.txt')), null);
  assert.equal(cc.captureClass(path.join('-repo', 'README.md')), null);   // .md NOT under memory/
});

// The recorded judgement: the subagent-meta class is matched by name but SCOPED
// to a subagents/ directory, so an unseen .meta.json elsewhere stays excluded by
// default like any other unrecognised file. Pinned as a test because the two
// readings are indistinguishable on today's store (every real sidecar sits under
// subagents/) and only a test keeps the narrower one from drifting wider.
test('captureClass scopes the subagent .meta.json to a subagents/ directory, not *.meta.json anywhere', () => {
  assert.equal(cc.captureClass(path.join('-repo', 'uuid', 'subagents', 'agent-a1.meta.json')), 'subagent-meta');
  // Nested deeper under subagents/ still counts — the check is on the path, not a fixed depth.
  assert.equal(cc.captureClass(path.join('-repo', 'uuid', 'subagents', 'nested', 'a.meta.json')), 'subagent-meta');
  // Outside subagents/, a .meta.json is NOT captured, at any level.
  assert.equal(cc.captureClass(path.join('-repo', 'stray.meta.json')), null);
  assert.equal(cc.captureClass(path.join('-repo', 'uuid', 'stray.meta.json')), null);
  assert.equal(cc.captureClass(path.join('-repo', 'uuid', 'tool-results', 'x.meta.json')), 'tool-result');
  // A subagents/ file that is neither a log nor a .meta.json is still excluded.
  assert.equal(cc.captureClass(path.join('-repo', 'uuid', 'subagents', 'scratch.txt')), null);
});

test('listCaptured mirrors the allowlist across a wide tree and skips the WebFetch PDF', () => {
  const { src } = makeWideTree();
  const found = cc.listCaptured(src).map((p) => path.relative(src, p)).sort();
  assert.deepEqual(found, [
    path.join('-repo-a', 'memory', 'MEMORY.md'),
    path.join('-repo-a', 'memory', 'entry.md'),
    path.join('-repo-a', 'uuid1.jsonl'),
    path.join('-repo-a', 'uuid1', 'subagents', 'agent-a1.jsonl'),
    path.join('-repo-a', 'uuid1', 'subagents', 'agent-a1.meta.json'),
    path.join('-repo-a', 'uuid1', 'tool-results', 'big-output.txt'),
    path.join('-repo-a', 'uuid1', 'toolu_01ABC.json'),
  ].sort());
});

test('history.jsonl is reached one level above the source root and keyed under _external/', () => {
  assert.equal(cc.historySource(path.join('/x', '.claude', 'projects')),
    path.join('/x', '.claude', 'history.jsonl'));
  assert.deepEqual(cc.externalSources(path.join('/x', '.claude', 'projects')),
    [{ abs: path.join('/x', '.claude', 'history.jsonl'), rel: path.join('_external', 'history.jsonl') }]);
  // CCARCHIVE_HISTORY overrides the reach-up for testing/relocation.
  process.env.CCARCHIVE_HISTORY = '/tmp/h.jsonl';
  try { assert.equal(cc.historySource(path.join('/x', '.claude', 'projects')), '/tmp/h.jsonl'); }
  finally { delete process.env.CCARCHIVE_HISTORY; }
});

test('liveAbsFor redirects an external rel above the source root, mirrors ordinary rels under it', () => {
  const src = path.join('/x', '.claude', 'projects');
  assert.equal(cc.liveAbsFor(src, path.join('_external', 'history.jsonl')),
    path.join('/x', '.claude', 'history.jsonl'));
  assert.equal(cc.liveAbsFor(src, path.join('-repo', 'uuid.jsonl')),
    path.join(src, '-repo', 'uuid.jsonl'));
});

test('contract: a wide run captures sidecars, memory and history byte-identical, and verifies', () => {
  const { src, dest, dir } = makeWideTree();
  const j = runJson(src, dest);
  assert.equal(j.total, 8, '7 under-root captures + the external history.jsonl');
  assert.equal(j.archived, 8);
  // The excluded WebFetch PDF is not mirrored — nor is a .meta.json outside subagents/.
  assert.ok(!fs.existsSync(path.join(dest, '-repo-a', 'webfetch-abc.pdf.gz')));
  assert.ok(!fs.existsSync(path.join(dest, '-repo-a', 'stray.meta.json.gz')),
    'a .meta.json outside subagents/ is not captured (the class is scoped)');
  // Each captured class gunzips back to the exact source bytes.
  const checks = [
    [path.join(dest, '-repo-a', 'uuid1', 'subagents', 'agent-a1.meta.json.gz'),
      path.join(src, '-repo-a', 'uuid1', 'subagents', 'agent-a1.meta.json')],
    [path.join(dest, '-repo-a', 'uuid1', 'tool-results', 'big-output.txt.gz'),
      path.join(src, '-repo-a', 'uuid1', 'tool-results', 'big-output.txt')],
    [path.join(dest, '-repo-a', 'uuid1', 'toolu_01ABC.json.gz'),
      path.join(src, '-repo-a', 'uuid1', 'toolu_01ABC.json')],
    [path.join(dest, '-repo-a', 'memory', 'MEMORY.md.gz'),
      path.join(src, '-repo-a', 'memory', 'MEMORY.md')],
    [path.join(dest, '_external', 'history.jsonl.gz'), path.join(dir, 'history.jsonl')],
  ];
  for (const [gz, srcFile] of checks) {
    assert.ok(fs.existsSync(gz), `${gz} should exist`);
    assert.deepEqual(zlib.gunzipSync(fs.readFileSync(gz)), fs.readFileSync(srcFile));
  }
  // The external history is first-class in the manifest under its reserved rel…
  const mf = cc.loadManifest(dest);
  assert.ok(mf[path.join('_external', 'history.jsonl')], 'history.jsonl is a manifest entry');
  // …and the signature covers the new entries exactly like the old ones.
  const r = runCli('--verify', '--dest', dest, '--json');
  assert.equal(r.status, 0);
  assert.equal(JSON.parse(r.stdout).signature.state, 'verified');
});

test('contract: --verify catches a tampered external history .gz (first-class in the manifest)', () => {
  const { src, dest } = makeWideTree();
  runJson(src, dest);
  const rel = path.join('_external', 'history.jsonl');
  fs.writeFileSync(path.join(dest, rel + '.gz'), zlib.gzipSync(Buffer.from('{"tampered":1}\n')));
  const r = runCli('--verify', '--dest', dest, '--json');
  assert.equal(r.status, 1);
  assert.deepEqual(JSON.parse(r.stdout).mismatch, [rel]);
});

test('contract: --audit on a wide store matching its archive is clean, every class synced', () => {
  const { src, dest } = makeWideTree();
  runJson(src, dest);
  const r = runCli('--audit', '--source', src, '--dest', dest, '--json');
  assert.equal(r.status, 0);
  const out = JSON.parse(r.stdout);
  assert.equal(out.synced, 8, 'all seven under-root captures plus history are in sync');
  assert.equal(out.mutated.length, 0);
  assert.equal(out.renamed.length, 0);
});

test('contract: --audit flags a mutated tool-result sidecar and delta --restore repairs it', () => {
  const { src, dest } = makeWideTree();
  runJson(src, dest);
  const rel = path.join('-repo-a', 'uuid1', 'tool-results', 'big-output.txt');
  const f = path.join(src, rel);
  const archived = zlib.gunzipSync(fs.readFileSync(path.join(dest, rel + '.gz')));
  fs.writeFileSync(f, 'TAMPERED PAYLOAD\n');                 // rewritten, not a growth
  const past = gzMtimeMs(dest, rel) / 1000 - 10;             // older than the archive → repairable
  fs.utimesSync(f, past, past);

  const a = runCli('--audit', '--source', src, '--dest', dest, '--json');
  assert.equal(a.status, 1);
  const out = JSON.parse(a.stdout);
  assert.equal(out.mutated.length, 1);
  assert.equal(out.mutated[0].rel, rel);

  const rr = runRestore(src, dest, '--delta');
  assert.equal(rr.status, 0);
  assert.equal(rr.report.restored.length, 1);
  assert.deepEqual(fs.readFileSync(f), archived, 'the sidecar is back to the archived bytes');
});

test('contract: full --restore rebuilds sidecars, memory and the external history to their real homes', () => {
  const { src, dest, dir } = makeWideTree();
  runJson(src, dest);
  const rels = [
    path.join('-repo-a', 'uuid1.jsonl'),
    path.join('-repo-a', 'uuid1', 'subagents', 'agent-a1.jsonl'),
    path.join('-repo-a', 'uuid1', 'subagents', 'agent-a1.meta.json'),
    path.join('-repo-a', 'uuid1', 'tool-results', 'big-output.txt'),
    path.join('-repo-a', 'uuid1', 'toolu_01ABC.json'),
    path.join('-repo-a', 'memory', 'MEMORY.md'),
    path.join('-repo-a', 'memory', 'entry.md'),
  ];
  const originals = {};
  for (const rel of rels) originals[rel] = fs.readFileSync(path.join(src, rel));
  const historyBytes = fs.readFileSync(path.join(dir, 'history.jsonl'));

  fs.rmSync(src, { recursive: true });                       // whole live store lost
  fs.rmSync(path.join(dir, 'history.jsonl'));                 // and the external file too

  const r = runRestore(src, dest);
  assert.equal(r.status, 0);
  assert.equal(r.report.restored.length, 8);
  for (const [rel, bytes] of Object.entries(originals)) {
    assert.deepEqual(fs.readFileSync(path.join(src, rel)), bytes, `${rel} restored byte-identical`);
  }
  // The external history restores ABOVE the source root, never under projects/_external/.
  assert.ok(!fs.existsSync(path.join(src, '_external', 'history.jsonl')),
    'an external capture is not written back under the projects root');
  assert.deepEqual(fs.readFileSync(path.join(dir, 'history.jsonl')), historyBytes);
  // The rebuilt store re-audits clean.
  assert.equal(runCli('--audit', '--source', src, '--dest', dest, '--json').status, 0);
});

test('contract: a shrunk memory note is a normal edit — the previous mirror is kept as a dated version, the new one is current, exit 0', () => {
  const { src, dest } = makeWideTree();
  runJson(src, dest);
  const rel = path.join('-repo-a', 'memory', 'MEMORY.md');
  const f = path.join(src, rel);
  const before = fs.readFileSync(path.join(dest, rel + '.gz'));
  fs.writeFileSync(f, '#\n');                                 // smaller than the recorded size
  const future = (Date.now() + 5000) / 1000;
  fs.utimesSync(f, future, future);                          // newer mtime
  const res = spawnSync('node', [SCRIPT, '--json', '--source', src, '--dest', dest], { encoding: 'utf8' });
  assert.equal(res.status, 0, 'a living document that shrinks no longer holds the run red (210/010)');
  const j = JSON.parse(res.stdout);
  assert.equal(j.archived, 1);
  assert.deepEqual(j.anomalies, []);
  assert.deepEqual(j.versionsKept.map((v) => [v.rel, v.reason]), [[rel, 'shrunk']]);
  assert.equal(zlib.gunzipSync(fs.readFileSync(path.join(dest, rel + '.gz'))).toString(), '#\n');
  assert.ok(fs.readFileSync(path.join(dest, j.versionsKept[0].keptAs + '.gz')).equals(before));
});

test('contract: a subagent .meta.json is manifested, tamper-detected and restored beside its log', () => {
  const { src, dest } = makeWideTree();
  const rel = path.join('-repo-a', 'uuid1', 'subagents', 'agent-a1.meta.json');
  runJson(src, dest);

  // Manifest/integrity inclusion is structural — the manifest keys on <rel> for
  // every class alike — so the sidecar carries its own sha256 and raw size.
  const mf = cc.loadManifest(dest);
  assert.ok(mf[rel], 'the sidecar is a first-class manifest entry');
  assert.equal(mf[rel].sha256, cc.sha256(fs.readFileSync(path.join(src, rel))));
  assert.equal(mf[rel].rawBytes, fs.statSync(path.join(src, rel)).size);
  assert.equal(runCli('--verify', '--dest', dest, '--json').status, 0);

  // A mutated archive copy is caught, exactly like a transcript's.
  fs.writeFileSync(path.join(dest, rel + '.gz'), zlib.gzipSync(Buffer.from('{"tampered":1}\n')));
  const v = runCli('--verify', '--dest', dest, '--json');
  assert.equal(v.status, 1);
  assert.deepEqual(JSON.parse(v.stdout).mismatch, [rel]);

  // Restore mapping: an ordinary (non-external) rel, so it comes back beside its
  // log under subagents/ — never flattened, never under a reserved prefix.
  const { src: src2, dest: dest2 } = makeWideTree();
  runJson(src2, dest2);
  const original = fs.readFileSync(path.join(src2, rel));
  fs.rmSync(path.join(src2, rel));
  const r = runRestore(src2, dest2, '--delta');
  assert.equal(r.status, 0);
  assert.ok(r.report.restored.some((x) => x.rel === rel), 'the pruned sidecar is a delta-restore target');
  assert.deepEqual(fs.readFileSync(path.join(src2, rel)), original, 'restored byte-identical, in place');
});

// A ~160-byte JSON document that Claude Code can legitimately rewrite. A first
// capture of it is never a change, and a rewrite — smaller, as here — is an edit to a
// living document, not an anomaly: the previous version is kept, the run goes green.
test('contract: a subagent .meta.json rewritten smaller keeps the previous version and exits 0', () => {
  const { src, dest } = makeWideTree();
  const rel = path.join('-repo-a', 'uuid1', 'subagents', 'agent-a1.meta.json');
  const f = path.join(src, rel);

  const first = runJson(src, dest);
  assert.deepEqual(first.versionsKept, [], 'a first capture keeps nothing');
  const before = fs.readFileSync(path.join(dest, rel + '.gz'));

  fs.writeFileSync(f, JSON.stringify({ agentType: 'general-purpose', toolUseId: 'toolu_synthetic' }) + '\n');
  assert.ok(fs.statSync(f).size < first.files.find((x) => x.rel === rel).rawBytes);
  const future = (Date.now() + 5000) / 1000;
  fs.utimesSync(f, future, future);
  const res = spawnSync('node', [SCRIPT, '--json', '--source', src, '--dest', dest], { encoding: 'utf8' });
  assert.equal(res.status, 0, 'a living document is edited, not corrupted');
  const j = JSON.parse(res.stdout);
  assert.deepEqual(j.versionsKept.map((v) => v.rel), [rel]);
  assert.ok(j.files.some((x) => x.rel === rel && x.action === 'archived'));
  assert.ok(fs.readFileSync(path.join(dest, j.versionsKept[0].keptAs + '.gz')).equals(before));
  assert.equal(runCli('--verify', '--dest', dest, '--json').status, 0);
});

// Roadmap claim under test (the "backfill is free" item): archiveOnce walks the
// WHOLE live tree every run and shouldArchive returns true whenever no mirror
// exists, so a newly-allowlisted class needs no backfill pass, no flag and no
// new code — the next ordinary run takes every such file still on disk, however
// old it is. Emulated by a sidecar that appears in the live tree with a long-past
// mtime after the archive was already written: indistinguishable, to the tool,
// from one that predated the capture class.
test('backfill: an ordinary run takes a never-archived sidecar however old its mtime, with no flag', () => {
  const { src, dest } = makeWideTree();
  const rel = path.join('-repo-a', 'uuid1', 'subagents', 'agent-a1.meta.json');
  const bytes = fs.readFileSync(path.join(src, rel));
  fs.rmSync(path.join(src, rel));

  const first = runJson(src, dest);                  // an archive with no sidecar in it
  assert.ok(!fs.existsSync(path.join(dest, rel + '.gz')));
  assert.ok(!cc.loadManifest(dest)[rel]);

  // The sidecar is (back) on disk, last written a year ago — stale by any mtime
  // reading, yet unarchived: destMtimeMs === null is what decides.
  fs.writeFileSync(path.join(src, rel), bytes);
  const yearAgo = (Date.now() - 365 * 24 * 3600 * 1000) / 1000;
  fs.utimesSync(path.join(src, rel), yearAgo, yearAgo);

  const second = runJson(src, dest);                 // no --force, no new flag
  assert.equal(second.archived, 1, 'exactly the unarchived sidecar');
  assert.equal(second.skipped, first.archived, 'everything already archived is left alone');
  assert.ok(second.files.some((x) => x.rel === rel && x.action === 'archived'));
  assert.deepEqual(zlib.gunzipSync(fs.readFileSync(path.join(dest, rel + '.gz'))), bytes);
  assert.ok(cc.loadManifest(dest)[rel], 'and it lands in the manifest on the same run');
  assert.equal(runCli('--verify', '--dest', dest, '--json').status, 0);
});

test('compat: an old (jsonl-only) archive still verifies; new-class live files audit as new, not drift', () => {
  const { src, dest } = makeTree();          // the original fixture: no sidecars/memory/history
  runJson(src, dest);                        // an archive written before the widened capture
  assert.equal(runCli('--verify', '--dest', dest, '--json').status, 0);

  // The upgraded tool now sees new-class files appear beside the transcripts.
  fs.mkdirSync(path.join(src, '-repo-a', 'uuid1', 'tool-results'), { recursive: true });
  fs.writeFileSync(path.join(src, '-repo-a', 'uuid1', 'tool-results', 'out.txt'), 'payload\n');
  fs.mkdirSync(path.join(src, '-repo-a', 'memory'), { recursive: true });
  fs.writeFileSync(path.join(src, '-repo-a', 'memory', 'MEMORY.md'), '# mem\n');

  // They are additive: `new`, never drift against an old archive — verify stays clean.
  const a = runCli('--audit', '--source', src, '--dest', dest, '--json');
  assert.equal(a.status, 0, 'new-class files are additive, not drift');
  assert.equal(JSON.parse(a.stdout).added, 2);
  assert.equal(runCli('--verify', '--dest', dest, '--json').status, 0);

  // The next ordinary run captures them, and the archive still verifies.
  const j = runJson(src, dest);
  assert.equal(j.archived, 2, 'the two new-class files are archived; the three transcripts are unchanged');
  assert.equal(runCli('--verify', '--dest', dest, '--json').status, 0);
});

// --- manifest durability (210/170) ------------------------------------------
// A run that dies part way must not leave mirrors ahead of the manifest beyond what
// the intent journal can put back. The skip-path heal FROM THE SOURCE that this
// section first pinned was pulled (MC1): an entry lagging its mirror is repaired only
// from the signed journal (see part B), and a source is never what the index is
// rebuilt from.

function runEnv(env, ...args) {
  return spawnSync('node', [SCRIPT, ...args], { encoding: 'utf8', env: { ...process.env, ...env } });
}

// Every mirror under dest has a manifest entry whose hash is the gunzipped bytes.
function assertManifestCoversMirrors(dest) {
  const manifest = cc.loadManifest(dest);
  const rels = cc.listArchivedRels(dest);
  for (const rel of rels) {
    assert.ok(manifest[rel], `manifest must cover ${rel}`);
    const raw = zlib.gunzipSync(fs.readFileSync(path.join(dest, rel + '.gz')));
    assert.equal(manifest[rel].sha256, cc.sha256(raw));
    assert.equal(manifest[rel].rawBytes, raw.length);
  }
  return rels;
}

test('a run that dies after K mirrors leaves the manifest covering them, and still signed', () => {
  const { src, dest } = makeTree();
  const r = runEnv({ CCARCHIVE_TEST_FAIL_AFTER: '2' }, '--json', '--source', src, '--dest', dest);
  assert.notEqual(r.status, 0, 'the simulated death must surface as a failure');
  assert.match(r.stderr, /simulated death/);
  const rels = assertManifestCoversMirrors(dest);
  assert.equal(rels.length, 2, 'exactly the mirrors written before the death');
  assert.equal(runCli('--verify', '--dest', dest).status, 0, 'manifest and signature agree');
  // The next ordinary run completes the rest and the archive is whole.
  runJson(src, dest);
  assert.equal(assertManifestCoversMirrors(dest).length, 3);
  assert.equal(runCli('--verify', '--dest', dest).status, 0);
});

test('checkpointing every mirror also leaves a covered, signed manifest after a death', () => {
  const { src, dest } = makeTree();
  const r = runEnv({ CCARCHIVE_CHECKPOINT_EVERY: '1', CCARCHIVE_TEST_FAIL_AFTER: '3' },
    '--json', '--source', src, '--dest', dest);
  assert.notEqual(r.status, 0);
  assert.equal(assertManifestCoversMirrors(dest).length, 3);
  assert.equal(runCli('--verify', '--dest', dest).status, 0);
});

// Make the manifest lag the mirror, as a killed run leaves it: rawBytes and
// sha256 describe a shorter prefix, re-signed so only the lag is under test.
function makeStale(src, dest, rel) {
  const manifest = cc.loadManifest(dest);
  const prefix = fs.readFileSync(path.join(src, rel)).subarray(0, 4);
  manifest[rel] = { sha256: cc.sha256(prefix), rawBytes: prefix.length, archivedAt: 'old' };
  cc.saveManifest(dest, manifest);
  resign(dest);
}

test('HL11: a source replaced by an older, shorter copy is never recorded as the truth against an intact mirror', () => {
  // The named shape: the mirror holds the full original, the entry lags it, and the
  // live file is now an older, shorter copy (a restore from backup) with a newer
  // mtime. The old heal-from-source would have rebased the entry on the live bytes.
  const { src, dest } = makeTree();
  runJson(src, dest);
  const original = gunzipAt(path.join(dest, REL_B + '.gz'));
  makeStale(src, dest, REL_B);
  const live = path.join(src, REL_B);
  touchLater(live, original.subarray(0, 8));                // older and shorter, newer mtime
  const r = runCli('--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 1, 'a person must look: the mirror and the live file disagree');
  const j = JSON.parse(r.stdout);
  // The intact bytes survive, byte for byte, somewhere a person can find them.
  assert.equal(j.setAside.length, 1);
  assert.deepEqual(gunzipAt(path.join(dest, j.setAside[0].movedTo)), original);
  // And the index never claims the shorter source as the truth about the original.
  const mf = cc.loadManifest(dest);
  assert.notEqual(mf[REL_B].sha256, cc.sha256(original), 'not re-based on the original either');
  assert.equal(mf[REL_B].sha256, cc.sha256(original.subarray(0, 8)), 'it is the live copy, archived as a new mirror');
  assert.equal(runCli('--verify', '--dest', dest).status, 0);
});

test('a lagging entry whose mirror is identical to the live copy is repaired from the MIRROR (adoption), never from the source', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  makeStale(src, dest, REL_B);
  const j = runJson(src, dest);
  assert.deepEqual(j.adopted.map((a) => [a.rel, a.reason]), [[REL_B, 'stale-entry']]);
  const e = cc.loadManifest(dest)[REL_B];
  assert.equal(e.sha256, cc.sha256(gunzipAt(path.join(dest, REL_B + '.gz'))));
  assert.equal(runCli('--verify', '--dest', dest).status, 0);
});

test('an ordinary run leaves an equal-size skipped entry untouched', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const rel = path.join('-repo-b', 'uuid2.jsonl');
  const manifest = cc.loadManifest(dest);
  manifest[rel].archivedAt = 'marker';
  cc.saveManifest(dest, manifest);
  resign(dest);
  runJson(src, dest);
  assert.equal(cc.loadManifest(dest)[rel].archivedAt, 'marker');
});

// --- hardening, part A (210/190, 210/200; HL4/5/7/8/9/10, MC2/5/6/9) -------
// Atomic mirror writes, one-bad-file-never-aborts, a clean top-level failure,
// restore-checks-before-writing, read-only modes that move nothing.

const asRoot = typeof process.getuid === 'function' && process.getuid() === 0;
const REL_B = path.join('-repo-b', 'uuid2.jsonl');
const REL_A = path.join('-repo-a', 'uuid1.jsonl');

function listDir(dir) { return fs.readdirSync(dir).sort(); }

// Rewrite a source with new bytes and a clearly newer mtime, so the next run
// re-archives it.
function touchNewer(file, text) {
  fs.writeFileSync(file, text);
  const t = new Date(Date.now() + 60_000);
  fs.utimesSync(file, t, t);
}

test('writeFileAtomic writes via a temp, stamps the mtime, replaces the target and leaves no temp', () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'ccarchive-aw-'));
  const target = path.join(dir, 'x.gz');
  fs.writeFileSync(target, 'old');
  cc.writeFileAtomic(target, Buffer.from('new bytes'), { atimeSec: 1_700_000_000, mtimeSec: 1_700_000_123 });
  assert.equal(fs.readFileSync(target, 'utf8'), 'new bytes');
  assert.equal(Math.round(fs.statSync(target).mtimeMs / 1000), 1_700_000_123);
  assert.deepEqual(listDir(dir), ['x.gz'], 'no temp left behind');
});

test('writeFileAtomic cleans its temp up when the write fails, and the target survives', () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'ccarchive-aw-'));
  const target = path.join(dir, 'taken');
  fs.mkdirSync(target);                       // a directory cannot be renamed over by a file
  assert.throws(() => cc.writeFileAtomic(target, Buffer.from('x')), (e) => !(e instanceof TypeError));
  assert.deepEqual(listDir(dir), ['taken'], 'the failed write left no temp');
});

test('contract: a mirror is replaced, never opened in place (a hard link to the old inode keeps the old bytes)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const mirror = path.join(dest, REL_B + '.gz');
  const keep = path.join(dest, 'kept-old-inode');
  fs.linkSync(mirror, keep);
  const oldBytes = fs.readFileSync(keep);
  touchNewer(path.join(src, REL_B), '{"other":"session"}\n{"grown":true}\n');
  assert.equal(runJson(src, dest).archived, 1);
  assert.deepEqual(fs.readFileSync(keep), oldBytes, 'an in-place write would have changed both names');
  assert.equal(zlib.gunzipSync(fs.readFileSync(mirror)).toString(), '{"other":"session"}\n{"grown":true}\n');
  assert.notEqual(fs.statSync(mirror).ino, fs.statSync(keep).ino);
  assert.equal(runCli('--verify', '--dest', dest).status, 0);
});

test('contract: a symlink planted at a mirror path is replaced, never written through (HL9)', () => {
  const { dir, src, dest } = makeTree();
  runJson(src, dest);
  const victim = path.join(dir, 'victim.txt');
  fs.writeFileSync(victim, 'do not touch');
  const mirror = path.join(dest, REL_B + '.gz');
  fs.rmSync(mirror);
  fs.symlinkSync(victim, mirror);
  const j = runJson(src, dest);
  assert.equal(j.archived, 1, 'the link is not a mirror, so the session is archived again');
  assert.equal(fs.readFileSync(victim, 'utf8'), 'do not touch', 'nothing was written through the link');
  assert.ok(!fs.lstatSync(mirror).isSymbolicLink(), 'the link itself was replaced by a regular file');
  assert.equal(runCli('--verify', '--dest', dest).status, 0);
});

test('contract: a symlinked directory inside the archive is refused and named, not written through', () => {
  const { dir, src, dest } = makeTree();
  runJson(src, dest);
  const outside = path.join(dir, 'outside');
  fs.mkdirSync(outside);
  fs.rmSync(path.join(dest, '-repo-b'), { recursive: true });
  fs.symlinkSync(outside, path.join(dest, '-repo-b'));
  const r = runCli('--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 1, 'a refused write fails the run at the end');
  const j = JSON.parse(r.stdout);
  assert.deepEqual(j.unwritable.map((u) => u.rel), [REL_B]);
  assert.deepEqual(fs.readdirSync(outside), [], 'nothing landed outside the archive');
  assert.equal(j.archived, 0);
});

test('contract: a pre-planted manifest temp symlink is not followed (MC9)', () => {
  const { dir, src, dest } = makeTree();
  fs.mkdirSync(dest);
  const victim = path.join(dir, 'victim.txt');
  fs.writeFileSync(victim, 'do not touch');
  fs.symlinkSync(victim, path.join(dest, 'manifest.json.tmp'));
  assert.equal(runCli('--json', '--source', src, '--dest', dest).status, 0);
  assert.equal(fs.readFileSync(victim, 'utf8'), 'do not touch');
  assert.equal(runCli('--verify', '--dest', dest).status, 0);
});

test('contract: a dead run\'s leftover temp is ignored by verify and audit, then removed by the next run', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const dead = path.join(dest, '-repo-b', '.uuid2.jsonl.gz.99999999.deadbeef.tmp');
  const alive = path.join(dest, '-repo-b', `.uuid2.jsonl.gz.${process.pid}.cafef00d.tmp`);
  fs.writeFileSync(dead, 'half a gzip');
  fs.writeFileSync(alive, 'another run is writing this');
  const v = runCli('--verify', '--json', '--dest', dest);
  assert.equal(v.status, 0, 'a temp is not an unmanifested mirror');
  assert.deepEqual(JSON.parse(v.stdout).unmanifested, []);
  assert.equal(runCli('--audit', '--source', src, '--dest', dest).status, 0);
  assert.ok(fs.existsSync(dead), 'read-only modes remove nothing');
  const j = runJson(src, dest);
  assert.equal(j.staleTempsRemoved, 1);
  assert.ok(!fs.existsSync(dead), 'the dead run\'s temp is swept');
  assert.ok(fs.existsSync(alive), 'a temp whose process is still running is never touched');
});

test('--dry-run sweeps nothing', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const dead = path.join(dest, '-repo-b', '.uuid2.jsonl.gz.99999999.deadbeef.tmp');
  fs.writeFileSync(dead, 'x');
  runJson(src, dest, '--dry-run');
  assert.ok(fs.existsSync(dead));
});

// --- 210/200: an evicted (dataless) mirror never aborts a run ---------------
// Field log: every failure was `Unknown system error -11 ... open '<mirror>.gz'`
// from fs.writeFileSync — the in-place rewrite of a mirror whose bytes iCloud had
// evicted. A fixture cannot be genuinely evicted, so a mirror made unopenable
// (mode 000) under the dataless-simulation seam stands in: any open of it fails.

test('contract: re-archiving a session whose mirror is evicted does not open the mirror (210/200)', { skip: asRoot }, () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const mirror = path.join(dest, REL_B + '.gz');
  touchNewer(path.join(src, REL_B), '{"other":"session"}\n{"grown":true}\n');
  fs.chmodSync(mirror, 0o000);
  const r = spawnSync('node', [SCRIPT, '--json', '--source', src, '--dest', dest],
    { encoding: 'utf8', env: { ...process.env, CCARCHIVE_SIMULATE_DATALESS: 'uuid2' } });
  assert.equal(r.status, 0, `the run must finish: ${r.stderr}`);
  assert.equal(JSON.parse(r.stdout).archived, 1);
  assert.equal(zlib.gunzipSync(fs.readFileSync(mirror)).toString(), '{"other":"session"}\n{"grown":true}\n');
  assert.equal(runCli('--verify', '--dest', dest).status, 0);
});

test('contract: the run\'s tail backfill reports an evicted unmanifested mirror as not checked, and carries on', { skip: asRoot }, () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  fs.rmSync(path.join(src, REL_B));            // pruned source: only the mirror is left
  const manifest = cc.loadManifest(dest);
  delete manifest[REL_B];
  cc.saveManifest(dest, manifest);
  resign(dest);
  fs.chmodSync(path.join(dest, REL_B + '.gz'), 0o000);
  const r = spawnSync('node', [SCRIPT, '--json', '--source', src, '--dest', dest],
    { encoding: 'utf8', env: { ...process.env, CCARCHIVE_SIMULATE_DATALESS: 'uuid2' } });
  assert.equal(r.status, 0, 'an evicted mirror is not a failure');
  assert.deepEqual(JSON.parse(r.stdout).offloaded, [REL_B]);
  const human = spawnSync('node', [SCRIPT, '--source', src, '--dest', dest],
    { encoding: 'utf8', env: { ...process.env, CCARCHIVE_SIMULATE_DATALESS: 'uuid2' } });
  assert.match(human.stdout, /1 mirror not checked \(offloaded/);
});

test('isOffloadError recognises the EDEADLK shape Node reports on Darwin; readMirror classifies every failure', { skip: asRoot }, () => {
  assert.equal(cc.isOffloadError({ code: 'EDEADLK' }), true);
  assert.equal(cc.isOffloadError({ errno: -11, code: 'Unknown system error -11' }), process.platform === 'darwin');
  assert.equal(cc.isOffloadError({ code: 'ENOENT', errno: -2 }), false);
  assert.equal(cc.isOffloadError(null), false);

  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'ccarchive-rm-'));
  const good = path.join(dir, 'good.gz');
  fs.writeFileSync(good, zlib.gzipSync(Buffer.from('hello')));
  assert.deepEqual(cc.readMirror(good), { ok: true, buf: Buffer.from('hello') });
  assert.equal(cc.readMirror(path.join(dir, 'absent.gz')).kind, 'missing');
  fs.writeFileSync(path.join(dir, 'plain.gz'), 'not gzip at all');
  assert.equal(cc.readMirror(path.join(dir, 'plain.gz')).kind, 'corrupt');
  fs.writeFileSync(path.join(dir, 'cut.gz'), zlib.gzipSync(Buffer.from('hello world, a longer body')).subarray(0, 12));
  assert.equal(cc.readMirror(path.join(dir, 'cut.gz')).kind, 'corrupt');
  fs.writeFileSync(path.join(dir, 'locked.gz'), 'x');
  fs.chmodSync(path.join(dir, 'locked.gz'), 0o000);
  assert.equal(cc.readMirror(path.join(dir, 'locked.gz')).kind, 'unreadable');
});

test('contract: an unreadable manifest is a clean fatal error, never "corrupt → set aside and start fresh"', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const mp = path.join(dest, 'manifest.json');
  fs.rmSync(mp);
  fs.mkdirSync(mp);                            // exists but cannot be read as a file (EISDIR)
  const r = runCli('--source', src, '--dest', dest);
  assert.equal(r.status, 2);
  assert.match(r.stderr, /manifest\.json .* could not be read/);
  assert.ok(fs.statSync(mp).isDirectory(), 'the manifest path was not moved aside');
  assert.deepEqual(listDir(dest).filter((n) => n.includes('corrupt')), []);
});

// --- HL8: one bad source never aborts the run -------------------------------

test('contract: an unreadable source file is skipped, named (plain + json), and the run exits 1 at the end', { skip: asRoot }, () => {
  const { src, dest } = makeTree();
  const bad = path.join(src, REL_A);
  fs.chmodSync(bad, 0o000);
  try {
    const r = runCli('--json', '--source', src, '--dest', dest);
    assert.equal(r.status, 1);
    const j = JSON.parse(r.stdout);
    assert.deepEqual(j.unreadable.map((u) => [u.rel, u.stage]), [[REL_A, 'read']]);
    assert.equal(j.archived, 2, 'the files around it are still archived');
    assert.equal(runCli('--verify', '--dest', dest).status, 0, 'and the manifest was saved and signed');
    const h = runCli('--source', src, '--dest', dest);
    assert.equal(h.status, 1);
    assert.match(h.stdout, /✗ UNREADABLE -repo-a\/uuid1\.jsonl/);
  } finally { fs.chmodSync(bad, 0o644); }
});

test('contract: an unreadable source directory is skipped and named, and everything else is archived', { skip: asRoot }, () => {
  const { src, dest } = makeTree();
  fs.mkdirSync(path.join(src, '-repo-c'));
  fs.writeFileSync(path.join(src, '-repo-c', 'locked.jsonl'), '{"x":1}\n');
  fs.chmodSync(path.join(src, '-repo-c'), 0o000);
  try {
    const r = runCli('--json', '--source', src, '--dest', dest);
    assert.equal(r.status, 1);
    const j = JSON.parse(r.stdout);
    assert.deepEqual(j.unreadable.map((u) => [u.rel, u.stage]), [['-repo-c', 'walk']]);
    assert.equal(j.archived, 3);
  } finally { fs.chmodSync(path.join(src, '-repo-c'), 0o755); }
});

test('contract: a source that cannot be statted (gone between walk and read, or no search permission) is skipped, not fatal', { skip: asRoot }, () => {
  const { src, dest } = makeTree();
  fs.mkdirSync(path.join(src, '-repo-d'));
  fs.writeFileSync(path.join(src, '-repo-d', 'a.jsonl'), '{"x":1}\n');
  fs.chmodSync(path.join(src, '-repo-d'), 0o444);   // listable, but its entries cannot be statted
  try {
    const r = runCli('--json', '--source', src, '--dest', dest);
    assert.equal(r.status, 1);
    const j = JSON.parse(r.stdout);
    assert.deepEqual(j.unreadable.map((u) => [u.rel, u.stage]), [[path.join('-repo-d', 'a.jsonl'), 'stat']]);
    assert.equal(j.archived, 3);
  } finally { fs.chmodSync(path.join(src, '-repo-d'), 0o755); }
});

test('contract: --audit skips and names an unreadable live file instead of crashing (exit 1)', { skip: asRoot }, () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const bad = path.join(src, REL_A);
  fs.chmodSync(bad, 0o000);
  try {
    const r = runCli('--audit', '--json', '--source', src, '--dest', dest);
    assert.equal(r.status, 1);
    assert.deepEqual(JSON.parse(r.stdout).unreadable.map((u) => u.rel), [REL_A]);
  } finally { fs.chmodSync(bad, 0o644); }
});

// --- HL5: an undecompressable mirror is named, never a stack trace ----------

function corruptMirror(dest, rel, how) {
  const p = path.join(dest, rel + '.gz');
  const good = fs.readFileSync(p);
  if (how === 'truncated') fs.writeFileSync(p, good.subarray(0, Math.floor(good.length / 2)));
  else if (how === 'plain') fs.writeFileSync(p, 'this is not gzip');
  else { const bad = Buffer.from(good); bad[bad.length - 6] ^= 0xff; fs.writeFileSync(p, bad); }   // flipped CRC byte
}

for (const how of ['truncated', 'plain', 'flipped']) {
  test(`contract: --verify names a ${how} mirror as CORRUPT, checks the rest, exits 1 (no stack trace)`, () => {
    const { src, dest } = makeTree();
    runJson(src, dest);
    corruptMirror(dest, REL_B, how);
    const r = runCli('--verify', '--json', '--dest', dest);
    assert.equal(r.status, 1);
    const j = JSON.parse(r.stdout);
    assert.deepEqual(j.corrupt.map((c) => c.rel), [REL_B]);
    assert.equal(j.ok, 2, 'the other mirrors were still checked');
    const h = runCli('--verify', '--dest', dest);
    assert.match(h.stdout, /✗ CORRUPT -repo-b\/uuid2\.jsonl/);
    assert.doesNotMatch(h.stderr, /\n\s+at /);
  });
}

test('contract: --restore names an undecompressable mirror, restores the rest, exits 1', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  corruptMirror(dest, REL_B, 'plain');
  fs.rmSync(path.join(src, REL_A));
  fs.rmSync(path.join(src, REL_B));
  const r = runRestore(src, dest);
  assert.equal(r.status, 1);
  assert.deepEqual(r.report.errors.map((e) => [e.rel, e.reason]), [[REL_B, 'corrupt-archive']]);
  assert.ok(fs.existsSync(path.join(src, REL_A)), 'the intact mirror was still restored');
  const h = spawnSync('node', [SCRIPT, '--restore', '--source', src, '--dest', dest], { encoding: 'utf8' });
  assert.match(h.stdout, /✗ ERROR -repo-b\/uuid2\.jsonl .*will not decompress/);
});

test('contract: delta --restore and --audit survive an undecompressable mirror', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  corruptMirror(dest, REL_B, 'truncated');
  touchNewer(path.join(src, REL_B), '{"changed":true}\n');
  const a = runCli('--audit', '--json', '--source', src, '--dest', dest);
  assert.equal(a.status, 1);
  assert.deepEqual(JSON.parse(a.stdout).mutated.map((m) => [m.rel, m.reason]), [[REL_B, 'archive-corrupt']]);
  const r = runRestore(src, dest, '--delta', '--dry-run');
  assert.equal(r.status, 1);
  assert.deepEqual(r.report.errors.map((e) => e.reason), ['corrupt-archive']);
});

test('contract: an unmanifested, undecompressable mirror with no live copy is set aside, the run still saves, exits 1', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  fs.rmSync(path.join(src, REL_B));            // pruned: only the mirror remains
  const manifest = cc.loadManifest(dest);
  delete manifest[REL_B];
  cc.saveManifest(dest, manifest);
  resign(dest);
  corruptMirror(dest, REL_B, 'plain');
  const bad = fs.readFileSync(path.join(dest, REL_B + '.gz'));
  touchNewer(path.join(src, REL_A), '{"turn":1}\n{"turn":2}\n{"turn":3}\n');   // a real mirror written this run
  const r = runCli('--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 1);
  const j = JSON.parse(r.stdout);
  assert.deepEqual(j.setAside.map((c) => [c.rel, c.reason]), [[REL_B, 'corrupt']]);
  assert.deepEqual(fs.readFileSync(path.join(dest, j.setAside[0].movedTo)), bad, 'moved, byte for byte, not deleted');
  assert.equal(j.archived, 1);
  assert.ok(cc.loadManifest(dest)[REL_A].rawBytes > 20, 'the mirror written this run reached the manifest');
  assert.ok(!cc.loadManifest(dest)[REL_B], 'the bad mirror was never adopted');
  assert.equal(runCli('--verify', '--dest', dest).status, 0, 'what was set aside is not part of the archive');
});

// --- MC5: one top-level catch -----------------------------------------------

test('contract: a fatal error is one clean stderr line and exit 2; under --json a structured error object', () => {
  const { dir, src } = makeTree();
  const notADir = path.join(dir, 'a-file');
  fs.writeFileSync(notADir, 'x');
  const r = runCli('--source', src, '--dest', notADir);
  assert.equal(r.status, 2);
  assert.equal(r.stderr.trim().split('\n').length, 1, 'one line, no stack');
  assert.match(r.stderr, /^ccarchive: /);
  assert.equal(r.stdout, '');
  const j = runCli('--json', '--source', src, '--dest', notADir);
  assert.equal(j.status, 2);
  const out = JSON.parse(j.stdout);
  assert.equal(typeof out.error, 'string');
  assert.ok('code' in out);
});

test('contract: the simulated mid-run death exits 2 with one clean line, not a stack trace', () => {
  const { src, dest } = makeTree();
  const r = runEnv({ CCARCHIVE_TEST_FAIL_AFTER: '1' }, '--source', src, '--dest', dest);
  assert.equal(r.status, 2);
  assert.doesNotMatch(r.stderr, /\n\s+at /);
});

// --- HL7: restore checks the bytes before it writes -------------------------

test('contract: restore refuses an archived copy that fails its recorded sha256 and writes nothing (HL7)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const live = path.join(src, REL_B);
  const good = fs.readFileSync(live);
  // Rot: the mirror is valid gzip but no longer the captured bytes.
  fs.writeFileSync(path.join(dest, REL_B + '.gz'), zlib.gzipSync(Buffer.from('bad')));
  const old = new Date(Date.now() - 3_600_000);
  fs.writeFileSync(live, '{"edited":"live"}\n');       // diverged, and older than the mirror: a restore target
  fs.utimesSync(live, old, old);
  for (const flags of [[], ['--force'], ['--dry-run']]) {
    const r = runRestore(src, dest, ...flags);
    assert.equal(r.status, 1, `flags ${flags}`);
    assert.deepEqual(r.report.refused.map((x) => [x.rel, x.reason]), [[REL_B, 'hash-mismatch']]);
    assert.equal(r.report.restored.filter((x) => x.rel === REL_B).length, 0);
    assert.equal(fs.readFileSync(live, 'utf8'), '{"edited":"live"}\n', 'the live file was not overwritten');
  }
  assert.notDeepEqual(good, fs.readFileSync(live));
  const h = spawnSync('node', [SCRIPT, '--restore', '--source', src, '--dest', dest], { encoding: 'utf8' });
  assert.match(h.stdout, /✗ REFUSED -repo-b\/uuid2\.jsonl — the archived copy no longer matches/);
});

test('contract: restore of an entry with no recorded sha256 is refused as unverified unless --force', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const manifest = cc.loadManifest(dest);
  delete manifest[REL_B].sha256;
  cc.saveManifest(dest, manifest);
  resign(dest);
  const original = fs.readFileSync(path.join(src, REL_B));
  fs.rmSync(path.join(src, REL_B));
  const r = runRestore(src, dest);
  assert.equal(r.status, 1);
  assert.deepEqual(r.report.refused.map((x) => [x.rel, x.reason]), [[REL_B, 'unverified']]);
  assert.ok(!fs.existsSync(path.join(src, REL_B)));
  const f = runRestore(src, dest, '--force');
  assert.equal(f.status, 0);
  assert.equal(f.report.restored.find((x) => x.rel === REL_B).unverified, true);
  assert.deepEqual(fs.readFileSync(path.join(src, REL_B)), original);
});

test('contract: restore writes by rename and leaves no temp file in the live store', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  fs.rmSync(path.join(src, REL_B));
  assert.equal(runRestore(src, dest).status, 0);
  assert.deepEqual(listDir(path.join(src, '-repo-b')), ['uuid2.jsonl']);
});

// --- HL10: read-only modes move nothing; a set-aside is never overwritten ---

test('contract: --verify, --audit, --restore (and --dry-run) never move an unparseable manifest', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const mp = path.join(dest, 'manifest.json');
  fs.writeFileSync(mp, '{ this is not json');
  const before = fs.readFileSync(mp);
  const files = listDir(dest);
  // --verify and --audit read it and stop (EMANIFEST); --restore and a dry run
  // authenticate it first, and garbage never carries a valid signature (EUNTRUSTED).
  for (const [args, code] of [[['--verify'], 'EMANIFEST'], [['--audit'], 'EMANIFEST'], [['--restore'], 'EUNTRUSTED'],
    [['--restore', '--dry-run'], 'EUNTRUSTED'], [['--restore', '--delta'], 'EUNTRUSTED'], [['--dry-run'], 'EUNTRUSTED']]) {
    const r = runCli(...args, '--json', '--source', src, '--dest', dest);
    assert.equal(r.status, 2, args.join(' '));
    assert.equal(JSON.parse(r.stdout).code, code, args.join(' '));
    assert.deepEqual(fs.readFileSync(mp), before, `${args.join(' ')} left the manifest byte-identical`);
    assert.deepEqual(listDir(dest), files, `${args.join(' ')} created and moved nothing`);
  }
});

test('contract: a write-mode run sets an unparseable manifest aside under a timestamped name, never overwriting an earlier one', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const mp = path.join(dest, 'manifest.json');
  // Garbage never verifies, so an ordinary run refuses it (HL3) and moves nothing;
  // only after the operator's deliberate --rekey does a run set it aside.
  fs.writeFileSync(mp, 'first corruption');
  assert.equal(runCli('--source', src, '--dest', dest).status, 2);
  assert.ok(!listDir(dest).some((n) => n.startsWith('manifest.json.corrupt-')), 'a refused run moves nothing');
  assert.equal(runCli('--rekey', '--accept-unverified', '--dest', dest).status, 0);
  runJson(src, dest);
  fs.writeFileSync(mp, 'second corruption');
  assert.equal(runCli('--rekey', '--accept-unverified', '--dest', dest).status, 0);
  runJson(src, dest);
  const kept = listDir(dest).filter((n) => n.startsWith('manifest.json.corrupt-'));
  assert.equal(kept.length, 2, 'both casualties are kept');
  assert.deepEqual(kept.map((n) => fs.readFileSync(path.join(dest, n), 'utf8')).sort(),
    ['first corruption', 'second corruption']);
  assert.ok(!listDir(dest).includes('manifest.json.corrupt'), 'the old fixed name is gone');
});

// --- MC6: the repo-dest guard resolves symlinks ------------------------------

test('contract: a dest that is a symlink into a git work tree is refused (MC6)', () => {
  const { dir, src } = makeTree();
  const tree = path.join(dir, 'worktree');
  fs.mkdirSync(path.join(tree, '.git'), { recursive: true });
  fs.mkdirSync(path.join(tree, 'out'));
  const link = path.join(dir, 'innocent-looking');
  fs.symlinkSync(path.join(tree, 'out'), link);
  assert.equal(cc.insideGitWorkTree(link), true);
  assert.equal(cc.insideGitWorkTree(path.join(link, 'not-yet-created')), true, 'a not-yet-existing dest resolves via its nearest real ancestor');
  const r = runCli('--source', src, '--dest', link);
  assert.equal(r.status, 1);
  assert.match(r.stderr, /refusing to archive into a git work tree/);
  assert.deepEqual(fs.readdirSync(path.join(tree, 'out')), []);
  assert.equal(runCli('--source', src, '--dest', link, '--allow-repo-dest').status, 0);
});

// --- hardening, part B: the archive's trust model ---------------------------
// HL3 (authenticate before any write), the intent journal (a run that died part
// way is repaired only from what it recorded it was writing), the adoption rule
// for anything else the signed index does not vouch for (HL1, HL6), the shrink
// guard fed only vouched entries (HL2: S5, S2c, S10), the lock against
// overlapping runs (HL14), and unknown options refused.

const os_ = os;
function lockFileFor(key, dest) { return cc.lockPath(key, dest); }
function writeLock(key, dest, holder) {
  const lp = lockFileFor(key, dest);
  fs.mkdirSync(path.dirname(lp), { recursive: true });
  fs.writeFileSync(lp, JSON.stringify(holder, null, 2) + '\n', { mode: 0o600 });
  return lp;
}
function liveHolder(over = {}) {
  const now = new Date().toISOString();
  return { pid: process.pid, host: os_.hostname(), startId: cc.processStartId(process.pid),
    startedAt: now, heartbeat: now, mode: 'archive', ...over };
}
// A pid that has certainly exited: a child we ran to completion.
function deadPid() { return spawnSync('node', ['-e', '']).pid; }
// Rewrite a source with new bytes and an mtime well clear of any earlier stamp.
function touchLater(file, bytes, secs = 120) {
  fs.writeFileSync(file, bytes);
  const t = new Date(Date.now() + secs * 1000);
  fs.utimesSync(file, t, t);
}
function gunzipAt(p) { return zlib.gunzipSync(fs.readFileSync(p)); }

// -- unknown options --

test('contract: an unknown option is refused (exit 2, named) before anything is written — a typo never runs an archive', () => {
  const { src, dest } = makeTree();
  for (const bad of ['--dry-runn', '--materialize', 'stray-positional', '--dest=elsewhere']) {
    const r = runCli('--json', '--source', src, '--dest', dest, bad);
    assert.equal(r.status, 2, bad);
    assert.equal(JSON.parse(r.stdout).code, 'EUSAGE');
    assert.ok(r.stderr.includes(JSON.stringify(bad)), `the refusal names ${bad}`);
    assert.ok(!fs.existsSync(dest), `${bad}: nothing was archived`);
  }
  const noValue = runCli('--source', src, '--dest');
  assert.equal(noValue.status, 2);
  assert.match(noValue.stderr, /--dest needs a directory/);
  assert.equal(runCli('--source', src, '--dest', dest, '--dry-run').status, 0, 'the real flag still works');
});

test('parseArgs accepts every documented option and refuses the rest', () => {
  assert.doesNotThrow(() => cc.parseArgs(['--dest', 'd', '--source', 's', '--dry-run', '--force', '--json',
    '--verify', '--materialise', '--audit', '--restore', '--delta', '--rekey', '--lock-status', '--clear-lock',
    '--allow-repo-dest']));
  assert.throws(() => cc.parseArgs(['--nope']), (e) => e.code === 'EUSAGE');
  assert.throws(() => cc.parseArgs(['--source']), (e) => e.code === 'EUSAGE');
});

// -- HL3: authenticate before any write --

test('contract: a tampered index stops an ordinary run, --restore and a dry run (exit 2) — nothing re-signed or written (HL3)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  // The closed-caveat shape: a forged mirror AND a manifest hash edited to match.
  const forged = Buffer.from('{"forged":"history"}\n');
  fs.writeFileSync(path.join(dest, REL_B + '.gz'), zlib.gzipSync(forged));
  const mf = cc.loadManifest(dest);
  mf[REL_B].sha256 = cc.sha256(forged);
  cc.saveManifest(dest, mf);
  const sigFile = path.join(dest, 'manifest.json.sig');
  const before = { m: fs.readFileSync(cc.manifestPath(dest)), s: fs.readFileSync(sigFile) };
  const mirrorA = fs.readFileSync(path.join(dest, REL_A + '.gz'));
  touchLater(path.join(src, REL_A), '{"turn":1}\n{"turn":2}\n{"turn":3}\n');   // real work waiting

  const r = runCli('--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 2);
  const j = JSON.parse(r.stdout);
  assert.equal(j.code, 'EUNTRUSTED');
  assert.equal(j.state, 'tampered');
  assert.match(r.stderr, /signature state: tampered/);
  assert.match(r.stderr, /ccarchive --rekey/);
  assert.deepEqual(fs.readFileSync(cc.manifestPath(dest)), before.m, 'manifest untouched');
  assert.deepEqual(fs.readFileSync(sigFile), before.s, 'never re-signed');
  assert.deepEqual(fs.readFileSync(path.join(dest, REL_A + '.gz')), mirrorA, 'nothing archived behind the refusal');
  for (const args of [['--restore'], ['--restore', '--dry-run'], ['--dry-run']]) {
    const x = runCli(...args, '--json', '--source', src, '--dest', dest);
    assert.equal(x.status, 2, args.join(' '));
    assert.equal(JSON.parse(x.stdout).state, 'tampered');
  }
  const v = runCli('--verify', '--json', '--dest', dest);
  assert.equal(v.status, 1);
  assert.equal(JSON.parse(v.stdout).signature.state, 'tampered', 'the evidence survives the run');
});

test('contract: a missing key while a signed index exists is refused — no key is minted, nothing re-signed (HL3)', () => {
  const { src, dest } = makeTree();
  const key = freshKeyFile();
  runCliKey(key, '--json', '--source', src, '--dest', dest);
  fs.rmSync(key);
  const sig = fs.readFileSync(path.join(dest, 'manifest.json.sig'));
  const r = runCliKey(key, '--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 2);
  assert.equal(JSON.parse(r.stdout).state, 'no-key');
  assert.ok(!fs.existsSync(key), 'a new key would re-sign an index nobody checked');
  assert.deepEqual(fs.readFileSync(path.join(dest, 'manifest.json.sig')), sig);
});

test('contract: an index signed by another key is refused; a fresh archive proceeds and signs (HL3)', () => {
  const { src, dest } = makeTree();
  const keyA = freshKeyFile();
  runCliKey(keyA, '--json', '--source', src, '--dest', dest);
  const keyB = freshKeyFile();
  cc.mintKey(keyB);
  const r = runCliKey(keyB, '--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 2);
  assert.equal(JSON.parse(r.stdout).state, 'key-mismatch');
  const { src: src2, dest: dest2 } = makeTree();
  const keyC = freshKeyFile();
  const fresh = runCliKey(keyC, '--json', '--source', src2, '--dest', dest2);
  assert.equal(fresh.status, 0, 'no manifest and no signature: a new archive');
  assert.equal(JSON.parse(fresh.stdout).signed, true);
  assert.ok(fs.existsSync(keyC), 'its key is minted on first use');
});

test('contract: a removed manifest with its signature left is refused; --rekey moves the orphan signature aside', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  fs.rmSync(cc.manifestPath(dest));
  const r = runCli('--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 2);
  assert.equal(JSON.parse(r.stdout).state, 'orphan-signature');
  const rk = runCli('--rekey', '--accept-unverified', '--json', '--dest', dest);
  assert.equal(rk.status, 0);
  assert.match(JSON.parse(rk.stdout).orphanSignatureMovedTo, /^manifest\.json\.sig\.orphan-/);
  // Now a new archive over the old mirrors: each is adopted only because it is
  // byte-identical to its live copy.
  const j = runJson(src, dest);
  assert.equal(j.adopted.length, 3);
  assert.deepEqual(j.setAside, []);
  assert.equal(runCli('--verify', '--dest', dest).status, 0);
});

// -- the intent journal --

test('contract: a run killed after a mirror lands, before its index entry, is repaired from its intent journal', () => {
  const { src, dest } = makeTree();
  const key = freshKeyFile();
  const r = runEnv({ CCARCHIVE_KEYFILE: key, CCARCHIVE_TEST_FAIL_AFTER: '2', CCARCHIVE_TEST_FAIL_HOW: 'kill' },
    '--json', '--source', src, '--dest', dest);
  assert.equal(r.signal, 'SIGKILL', 'a hard kill: no catch-path save ran');
  const written = cc.listArchivedRels(dest).sort();
  assert.equal(written.length, 2);
  assert.ok(!fs.existsSync(cc.manifestPath(dest)), 'the index never heard of them');
  const jp = cc.journalPath(key, dest);
  assert.ok(fs.existsSync(jp), 'the journal is beside the key, off the archive');
  assert.ok(!jp.startsWith(dest));
  assert.equal(fs.statSync(jp).mode & 0o777, 0o600);
  assert.equal(fs.statSync(path.dirname(jp)).mode & 0o777, 0o700);
  assert.equal(fs.readFileSync(jp, 'utf8').trim().split('\n').length, 2, 'one fsynced record per mirror, written first');
  const lp = cc.lockPath(key, dest);
  assert.ok(fs.existsSync(lp), 'the killed run left its lock behind');

  const n = runEnv({ CCARCHIVE_KEYFILE: key }, '--json', '--source', src, '--dest', dest);
  assert.equal(n.status, 0, n.stderr);
  const j = JSON.parse(n.stdout);
  assert.deepEqual(j.repaired.slice().sort(), written, 'exactly the mirrors the dead run recorded');
  assert.deepEqual(j.adopted, [], 'repaired from the journal, not merely adopted by comparison');
  assert.deepEqual(j.setAside, []);
  assert.match(n.stderr, /cleared a stuck lock/);
  assert.ok(j.staleLockCleared, 'and it says so under --json too');
  assert.ok(!fs.existsSync(jp), 'a run that finishes removes its journal');
  assert.ok(!fs.existsSync(lp), 'and releases its lock');
  const m = cc.loadManifest(dest);
  for (const rel of cc.listArchivedRels(dest)) assert.equal(m[rel].sha256, cc.sha256(gunzipAt(path.join(dest, rel + '.gz'))));
  assert.equal(runCliKey(key, '--verify', '--dest', dest).status, 0);
});

test('contract: a journal record that fails its signature check is never used; the mirror it names is set aside (exit 1)', () => {
  const { src, dest } = makeTree();
  const key = freshKeyFile();
  runEnv({ CCARCHIVE_KEYFILE: key, CCARCHIVE_TEST_FAIL_AFTER: '1', CCARCHIVE_TEST_FAIL_HOW: 'kill' },
    '--json', '--source', src, '--dest', dest);
  const [rel] = cc.listArchivedRels(dest);
  // A tamperer swaps the mirror and edits the journal record to vouch for the swap.
  const forged = Buffer.from('{"forged":"history"}\n');
  fs.writeFileSync(path.join(dest, rel + '.gz'), zlib.gzipSync(forged));
  const jp = cc.journalPath(key, dest);
  const rec = JSON.parse(fs.readFileSync(jp, 'utf8').trim());
  rec.sha256 = cc.sha256(forged);
  rec.rawBytes = forged.length;
  fs.writeFileSync(jp, JSON.stringify(rec) + '\n');
  const n = runEnv({ CCARCHIVE_KEYFILE: key }, '--json', '--source', src, '--dest', dest);
  assert.equal(n.status, 1);
  const j = JSON.parse(n.stdout);
  assert.equal(j.journal.rejected, 1);
  assert.deepEqual(j.repaired, []);
  assert.deepEqual(j.setAside.map((s) => [s.rel, s.reason]), [[rel, 'no-entry-differs-from-live']]);
  assert.deepEqual(gunzipAt(path.join(dest, j.setAside[0].movedTo)), forged, 'kept, not deleted');
  assert.notEqual(cc.loadManifest(dest)[rel].sha256, cc.sha256(forged), 'the forgery is not in the index');
  assert.equal(runCliKey(key, '--verify', '--dest', dest).status, 0);
});

test('contract: a journal record for an evicted mirror stays pending, "not checked (offloaded)", until a run can check it', { skip: asRoot }, () => {
  const { src, dest } = makeTree();
  const key = freshKeyFile();
  runEnv({ CCARCHIVE_KEYFILE: key, CCARCHIVE_TEST_FAIL_AFTER: '1', CCARCHIVE_TEST_FAIL_HOW: 'kill' },
    '--json', '--source', src, '--dest', dest);
  const [rel] = cc.listArchivedRels(dest);
  const gz = path.join(dest, rel + '.gz');
  fs.chmodSync(gz, 0o000);                     // any read would fail: proves it is not read
  const n = runEnv({ CCARCHIVE_KEYFILE: key, CCARCHIVE_SIMULATE_DATALESS: path.basename(rel) },
    '--json', '--source', src, '--dest', dest);
  assert.equal(n.status, 0, n.stderr);
  const j = JSON.parse(n.stdout);
  assert.equal(j.journal.pending, 1);
  assert.ok(j.offloaded.includes(rel));
  assert.deepEqual(j.repaired, []);
  assert.deepEqual(j.setAside, [], 'an evicted mirror is never moved unchecked');
  const jp = cc.journalPath(key, dest);
  assert.equal(cc.readJournal(jp, cc.loadKey(key)).records.length, 1, 'the record is kept, re-signed, for later');
  fs.chmodSync(gz, 0o644);
  const later = runEnv({ CCARCHIVE_KEYFILE: key }, '--json', '--source', src, '--dest', dest);
  assert.equal(later.status, 0);
  assert.deepEqual(JSON.parse(later.stdout).repaired, [rel]);
  assert.ok(!fs.existsSync(jp));
});

test('readJournal: signed records pass; an edited record is rejected; a torn final line is ignored', () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'ccarchive-j-'));
  const jp = path.join(dir, 'x.journal');
  const key = crypto.randomBytes(32);
  const rec = { rel: 'a/b.jsonl', sha256: 'f'.repeat(64), rawBytes: 10, run: '1-ab', at: 'T' };
  cc.appendJournal(jp, key, rec);
  cc.appendJournal(jp, key, { ...rec, rel: 'a/c.jsonl' });
  assert.equal(fs.statSync(jp).mode & 0o777, 0o600);
  assert.deepEqual(cc.readJournal(jp, key).records.map((r) => r.rel), ['a/b.jsonl', 'a/c.jsonl']);
  const lines = fs.readFileSync(jp, 'utf8').split('\n');
  const edited = JSON.parse(lines[1]);
  edited.rawBytes = 11;
  fs.writeFileSync(jp, lines[0] + '\n' + JSON.stringify(edited) + '\n{"rel":"half');
  const j = cc.readJournal(jp, key);
  assert.deepEqual(j.records.map((r) => r.rel), ['a/b.jsonl']);
  assert.equal(j.rejected, 1);
  assert.equal(j.torn, true);
  assert.equal(cc.readJournal(jp, crypto.randomBytes(32)).records.length, 0, 'another key vouches for nothing');
  assert.equal(cc.readJournal(path.join(dir, 'absent'), key), null);
});

// -- the adoption rule (HL1, HL6) --

test('contract: a mirror with no index entry that is identical to the live copy is adopted (exit 0)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const mf = cc.loadManifest(dest);
  delete mf[REL_B];
  cc.saveManifest(dest, mf);
  resign(dest);
  const j = runJson(src, dest);
  assert.deepEqual(j.adopted.map((a) => [a.rel, a.reason]), [[REL_B, 'no-entry']]);
  const e = cc.loadManifest(dest)[REL_B];
  assert.equal(e.sha256, cc.sha256(fs.readFileSync(path.join(src, REL_B))));
  assert.equal(typeof e.gzBytes, 'number', 'and it now carries the cheap check');
  assert.equal(runCli('--verify', '--dest', dest).status, 0);
});

test('contract: S2b — a mirror with no entry and an older, shorter live copy is set aside intact, never re-based on the source (HL1)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const original = gunzipAt(path.join(dest, REL_B + '.gz'));
  const mf = cc.loadManifest(dest);
  delete mf[REL_B];
  cc.saveManifest(dest, mf);
  resign(dest);
  const live = path.join(src, REL_B);
  fs.writeFileSync(live, '{"o":1}\n');                       // restored from an older backup
  const old = new Date(Date.now() - 3_600_000);
  fs.utimesSync(live, old, old);
  const r = runCli('--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 1, 'set aside: a person must look');
  const j = JSON.parse(r.stdout);
  assert.deepEqual(j.setAside.map((s) => [s.rel, s.reason]), [[REL_B, 'no-entry-differs-from-live']]);
  assert.match(j.setAside[0].movedTo, /^_untrusted\/\d{8}T\d{6}Z\/-repo-b\/uuid2\.jsonl\.gz$/);
  assert.deepEqual(gunzipAt(path.join(dest, j.setAside[0].movedTo)), original, 'the intact copy is kept byte for byte');
  assert.equal(gunzipAt(path.join(dest, REL_B + '.gz')).toString(), '{"o":1}\n', 'the live copy archived in its place');
  const h = runCli('--source', src, '--dest', dest);
  assert.equal(h.status, 0, 'the next run has nothing left to set aside');
  assert.equal(runCli('--verify', '--dest', dest).status, 0, '_untrusted/ is not part of the archive');
});

test('contract: S2c — a mirror with no entry is never overwritten by a truncated, newer source (HL2)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const original = gunzipAt(path.join(dest, REL_B + '.gz'));
  const mf = cc.loadManifest(dest);
  delete mf[REL_B];
  cc.saveManifest(dest, mf);
  resign(dest);
  touchLater(path.join(src, REL_B), '{"o"');                 // truncated, newer
  const r = runCli('--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 1);
  const j = JSON.parse(r.stdout);
  assert.deepEqual(j.setAside.map((s) => s.rel), [REL_B]);
  assert.deepEqual(gunzipAt(path.join(dest, j.setAside[0].movedTo)), original);
  const human = runCli('--source', src, '--dest', dest, '--dry-run');
  assert.equal(human.status, 0);
});

test('contract: an injected archive file with no live copy is set aside, never adopted as "fromArchive" (HL1)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const injected = path.join('-repo-b', 'injected.jsonl');
  fs.writeFileSync(path.join(dest, injected + '.gz'), zlib.gzipSync('{"x":1}\n'));
  const r = runCli('--source', src, '--dest', dest);
  assert.equal(r.status, 1);
  assert.match(r.stdout, /✗ SET ASIDE -repo-b\/injected\.jsonl → _untrusted\/.* no entry for it, and there is no live copy/);
  assert.ok(!cc.loadManifest(dest)[injected], 'never adopted');
  assert.ok(!fs.existsSync(path.join(dest, injected + '.gz')));
  const v = runCli('--verify', '--json', '--dest', dest);
  assert.equal(v.status, 0);
  assert.equal(JSON.parse(v.stdout).untrusted, 1, 'counted, not forgotten');
  assert.equal(runRestore(src, dest).report.considered, 3, 'restore never considers it');
});

test('contract: a swapped mirror whose stat disagrees with its signed entry is set aside; the live copy is re-archived (HL6)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const forged = zlib.gzipSync('{"swapped":"in","by":"someone else"}\n');
  fs.writeFileSync(path.join(dest, REL_B + '.gz'), forged);
  const r = runCli('--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 1);
  const j = JSON.parse(r.stdout);
  assert.deepEqual(j.setAside.map((s) => [s.rel, s.reason]), [[REL_B, 'disagrees-with-entry-differs-from-live']]);
  assert.deepEqual(fs.readFileSync(path.join(dest, j.setAside[0].movedTo)), forged);
  assert.deepEqual(gunzipAt(path.join(dest, REL_B + '.gz')), fs.readFileSync(path.join(src, REL_B)));
  assert.equal(runCli('--verify', '--dest', dest).status, 0);
});

test('contract: a mirror whose stat changed but whose bytes still match the signed hash is only refreshed (exit 0)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const gz = path.join(dest, REL_B + '.gz');
  const t = new Date(Date.now() + 86_400_000);
  fs.utimesSync(gz, t, t);                                   // e.g. a sync tool re-stamped it
  const j = runJson(src, dest);
  assert.equal(j.metadataRefreshed, 1);
  assert.equal(j.archived, 0, 'nothing rewritten');
  assert.deepEqual(j.setAside, []);
  assert.equal(cc.loadManifest(dest)[REL_B].gzMtimeMs, fs.statSync(gz).mtimeMs);
});

test('contract: an unvouched mirror that is evicted is never read or moved; a changed live copy waits (exit 1)', { skip: asRoot }, () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const mf = cc.loadManifest(dest);
  delete mf[REL_B];
  cc.saveManifest(dest, mf);
  resign(dest);
  const gz = path.join(dest, REL_B + '.gz');
  fs.chmodSync(gz, 0o000);
  try {
    const quiet = runCliSim('uuid2', '--json', '--source', src, '--dest', dest);
    assert.equal(quiet.status, 0, 'nothing waiting: not checked is not a failure');
    assert.ok(JSON.parse(quiet.stdout).offloaded.includes(REL_B));
    touchLater(path.join(src, REL_B), '{"other":"session","grown":true}\n');
    const r = runCliSim('uuid2', '--json', '--source', src, '--dest', dest);
    assert.equal(r.status, 1);
    assert.deepEqual(JSON.parse(r.stdout).deferred.map((d) => [d.rel, d.reason]), [[REL_B, 'unvouched-offloaded']]);
    assert.ok(fs.existsSync(gz), 'left exactly where it was');
    const h = runCliSim('uuid2', '--source', src, '--dest', dest);
    assert.match(h.stdout, /NOT ARCHIVED -repo-b\/uuid2\.jsonl .*offloaded.*Open it in Finder/);
  } finally { fs.chmodSync(gz, 0o644); }
});

test('contract: an ordinary run with nothing changed reads no mirror — the signed index is enough', { skip: asRoot }, () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const mirrors = cc.listArchivedRels(dest).map((rel) => path.join(dest, rel + '.gz'));
  for (const m of mirrors) fs.chmodSync(m, 0o000);           // a read of any would fail loudly
  try {
    const j = runJson(src, dest);
    assert.equal(j.skipped, 3);
    assert.deepEqual(j.unreadable, []);
    assert.deepEqual(j.setAside, []);
  } finally { for (const m of mirrors) fs.chmodSync(m, 0o644); }
});

test('contract: a source path under the reserved _untrusted/ is never archived', () => {
  const { src, dest } = makeTree();
  fs.mkdirSync(path.join(src, '_untrusted'));
  fs.writeFileSync(path.join(src, '_untrusted', 'x.jsonl'), '{"x":1}\n');
  const r = runCli('--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 1);
  assert.deepEqual(JSON.parse(r.stdout).unwritable.map((u) => u.rel), [path.join('_untrusted', 'x.jsonl')]);
});

// -- HL2: the shrink guard only ever reads a vouched entry --

test('contract: S5 — an entry lagging its mirror after a hard kill no longer disarms the append check (HL2)', () => {
  const { src, dest } = makeTree();
  const key = freshKeyFile();
  runCliKey(key, '--json', '--source', src, '--dest', dest);
  const live = path.join(src, REL_B);
  const grown = Buffer.from('{"other":"session"}\n{"more":"turns","and":"more turns"}\n');
  touchLater(live, grown, 120);
  const k = runEnv({ CCARCHIVE_KEYFILE: key, CCARCHIVE_TEST_FAIL_AFTER: '1', CCARCHIVE_TEST_FAIL_HOW: 'kill' },
    '--json', '--source', src, '--dest', dest);
  assert.equal(k.signal, 'SIGKILL');
  assert.ok(cc.loadManifest(dest)[REL_B].rawBytes < grown.length, 'the entry lags the mirror');
  touchLater(live, grown.subarray(0, 30), 240);              // truncated to a size in between
  const r = runEnv({ CCARCHIVE_KEYFILE: key }, '--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 1);
  const j = JSON.parse(r.stdout);
  assert.deepEqual(j.repaired, [REL_B], 'the lag is repaired from the journal first');
  assert.deepEqual(j.anomalies.map((a) => a.rel), [REL_B], 'so the check sees the real length and reports the shrink');
  assert.deepEqual(gunzipAt(path.join(dest, REL_B + '.gz')), grown, 'the intact mirror is untouched');
  assert.equal(runCliKey(key, '--verify', '--dest', dest).status, 0);
});

test('contract: S10 — an entry with no recorded size takes its reference from the checked mirror; a truncation is an anomaly (HL2)', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const original = gunzipAt(path.join(dest, REL_B + '.gz'));
  const mf = cc.loadManifest(dest);
  mf[REL_B] = { sha256: mf[REL_B].sha256, archivedAt: 'legacy', fromArchive: true };   // no rawBytes, no stat fields
  cc.saveManifest(dest, mf);
  resign(dest);
  touchLater(path.join(src, REL_B), '{"o"');
  const r = runCli('--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 1);
  assert.deepEqual(JSON.parse(r.stdout).anomalies.map((a) => a.rel), [REL_B]);
  assert.deepEqual(gunzipAt(path.join(dest, REL_B + '.gz')), original);
  assert.equal(cc.loadManifest(dest)[REL_B].rawBytes, original.length, 'the reference is now recorded');
});

test('contract: S10, evicted — with no recorded size and the mirror offloaded, the overwrite waits instead of running unguarded', { skip: asRoot }, () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const mf = cc.loadManifest(dest);
  mf[REL_B] = { sha256: mf[REL_B].sha256, archivedAt: 'legacy', fromArchive: true };
  cc.saveManifest(dest, mf);
  resign(dest);
  const gz = path.join(dest, REL_B + '.gz');
  const before = fs.readFileSync(gz);
  touchLater(path.join(src, REL_B), '{"o"');
  fs.chmodSync(gz, 0o000);
  try {
    const r = runCliSim('uuid2', '--json', '--source', src, '--dest', dest);
    assert.equal(r.status, 1);
    assert.deepEqual(JSON.parse(r.stdout).deferred.map((d) => [d.rel, d.reason]), [[REL_B, 'no-size-offloaded']]);
  } finally { fs.chmodSync(gz, 0o644); }
  assert.deepEqual(fs.readFileSync(gz), before, 'not overwritten');
});

// -- the lock (HL14) --

test('contract: a run refuses while another live run holds the lock; read-only modes and dry runs are not blocked', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const key = process.env.CCARCHIVE_KEYFILE;
  const lp = writeLock(key, dest, liveHolder());             // this test process: alive, same start identity
  try {
    const r = runCli('--json', '--source', src, '--dest', dest);
    assert.equal(r.status, 2);
    assert.equal(JSON.parse(r.stdout).code, 'ELOCKED');
    assert.match(r.stderr, new RegExp(`pid ${process.pid}`));
    for (const args of [['--restore'], ['--rekey']]) {
      assert.equal(runCli(...args, '--json', '--source', src, '--dest', dest).status, 2, args.join(' '));
    }
    assert.equal(runCli('--verify', '--dest', dest).status, 0);
    assert.equal(runCli('--audit', '--source', src, '--dest', dest).status, 0);
    assert.equal(runCli('--dry-run', '--source', src, '--dest', dest).status, 0);
    assert.equal(runCli('--restore', '--dry-run', '--source', src, '--dest', dest).status, 0);
    const s = runCli('--lock-status', '--json', '--dest', dest);
    assert.equal(s.status, 0);
    assert.equal(JSON.parse(s.stdout).state, 'held');
    const c = runCli('--clear-lock', '--dest', dest);
    assert.equal(c.status, 2, 'a live holder is never cleared');
    assert.match(c.stderr, /held by a live run/);
    assert.ok(fs.existsSync(lp));
  } finally { fs.rmSync(lp, { force: true }); }
  assert.equal(runCli('--source', src, '--dest', dest).status, 0, 'free again');
});

test('contract: --lock-status reports a stuck lock (holder not running) and --clear-lock clears it', () => {
  const { dest } = makeTree();
  const key = process.env.CCARCHIVE_KEYFILE;
  assert.equal(JSON.parse(runCli('--lock-status', '--json', '--dest', dest).stdout).state, 'free');
  const lp = writeLock(key, dest, liveHolder({ pid: deadPid(), startId: 'a start that is over' }));
  const s = runCli('--lock-status', '--dest', dest);
  assert.equal(s.status, 1);
  assert.match(s.stdout, /STUCK: holder not running — pid \d+ is not running/);
  const c = runCli('--clear-lock', '--json', '--dest', dest);
  assert.equal(c.status, 0);
  assert.equal(JSON.parse(c.stdout).cleared, true);
  assert.ok(!fs.existsSync(lp));
});

test('contract: a reused pid is not mistaken for the holder — a run clears that stuck lock itself and says so', () => {
  const { src, dest } = makeTree();
  const key = process.env.CCARCHIVE_KEYFILE;
  // Our own (running) pid, but recorded with a different process start: the holder
  // died and the system gave its pid to another process.
  writeLock(key, dest, liveHolder({ startId: 'Thu Jan  1 00:00:00 1970' }));
  const s = runCli('--lock-status', '--json', '--dest', dest);
  assert.equal(s.status, 1);
  assert.equal(JSON.parse(s.stdout).state, 'stuck');
  assert.match(JSON.parse(s.stdout).why, /belongs to another process/);
  const r = runCli('--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 0, r.stderr);
  assert.match(r.stderr, /cleared a stuck lock .* belongs to another process/);
  assert.ok(JSON.parse(r.stdout).staleLockCleared);
  assert.ok(!fs.existsSync(cc.lockPath(key, dest)), 'and released its own at the end');
});

test('contract: a lock taken on another host cannot be judged from here: reported, and --clear-lock refuses', () => {
  const { dest } = makeTree();
  const key = process.env.CCARCHIVE_KEYFILE;
  const lp = writeLock(key, dest, liveHolder({ host: 'some-other-host.invalid' }));
  try {
    const s = runCli('--lock-status', '--json', '--dest', dest);
    assert.equal(s.status, 1);
    assert.equal(JSON.parse(s.stdout).state, 'foreign');
    const c = runCli('--clear-lock', '--dest', dest);
    assert.equal(c.status, 2);
    assert.match(c.stderr, /another host/);
    assert.ok(fs.existsSync(lp));
  } finally { fs.rmSync(lp, { force: true }); }
});

test('HD5: a dead lock of this machine under another host name is stuck, not foreign', { skip: process.platform !== 'darwin' }, () => {
  const { src, dest } = makeTree();
  const key = process.env.CCARCHIVE_KEYFILE;
  assert.match(cc.machineId(), /^[0-9a-f]{16}$/);
  const mine = { host: 'some-other-name.invalid', machine: cc.machineId() };
  writeLock(key, dest, liveHolder({ ...mine, pid: deadPid(), startId: 'a start that is over' }));
  assert.equal(JSON.parse(runCli('--lock-status', '--json', '--dest', dest).stdout).state, 'stuck');
  assert.equal(runCli('--source', src, '--dest', dest).status, 0, 'a run clears it and goes on');
  // Still running: held, whatever the machine is called now.
  assert.equal(cc.lockState(liveHolder(mine)).state, 'held');
  // Another machine's id is another machine.
  assert.equal(cc.lockState(liveHolder({ host: 'some-other-name.invalid', machine: '0'.repeat(16), pid: deadPid() })).state, 'foreign');
});

test('acquireLock writes a whole 0600 lock; the heartbeat refreshes only a lock still ours; release removes it', () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'ccarchive-lk-'));
  const key = path.join(dir, 'k.key');
  const dest = path.join(dir, 'archive');
  const lock = cc.acquireLock(key, dest, 'archive');
  const lp = cc.lockPath(key, dest);
  assert.equal(fs.statSync(lp).mode & 0o777, 0o600);
  const held = cc.readLock(lp);
  assert.equal(held.pid, process.pid);
  assert.equal(held.startId, cc.processStartId(process.pid));
  assert.equal(cc.lockState(held).state, 'held');
  assert.throws(() => cc.acquireLock(key, dest, 'archive'), (e) => e.code === 'ELOCKED', 'exclusive');
  cc.heartbeatLock(lock);
  assert.ok(cc.readLock(lp).heartbeat >= held.startedAt);
  fs.writeFileSync(lp, JSON.stringify({ ...held, pid: held.pid + 1, startedAt: 'someone else' }));
  assert.throws(() => cc.heartbeatLock(lock), (e) => e.code === 'ELOCKLOST');
  cc.releaseLock(lock);
  assert.ok(fs.existsSync(lp), 'a lock that is no longer ours is never removed');
  fs.rmSync(lp);
  const again = cc.acquireLock(key, dest, 'archive');
  cc.releaseLock(again);
  assert.ok(!fs.existsSync(lp));
});

// --- hardening, part C: two kinds of data, kept-aside copies, counts ----------
// The owner's model (210/210, quoted there): append-only records (transcripts,
// subagent logs, prompt history, tool-result sidecars) change only by growth at the
// end; living documents (memory notes, subagent .meta.json) are edited over time.
// Pure growth is tested against the signed entry, never by reading the mirror.

const REL_TOOL = path.join('-repo-a', 'uuid1', 'tool-results', 'big-output.txt');
const REL_MEM = path.join('-repo-a', 'memory', 'MEMORY.md');
const REL_META = path.join('-repo-a', 'uuid1', 'subagents', 'agent-a1.meta.json');
const REL_HIST = path.join('_external', 'history.jsonl');
const REL_SUB = path.join('-repo-a', 'uuid1', 'subagents', 'agent-a1.jsonl');
const REL_WIDE_SESSION = path.join('-repo-a', 'uuid1.jsonl');

function keptFiles(dest, area) {
  return cc.walkFiles(path.join(dest, area)).map((p) => path.relative(dest, p)).sort();
}
// Strip the mirror size/time from every entry, as an index written before they existed.
function makeLegacy(dest) {
  const mf = cc.loadManifest(dest);
  for (const k of Object.keys(mf)) { delete mf[k].gzBytes; delete mf[k].gzMtimeMs; }
  cc.saveManifest(dest, mf);
  resign(dest);
  return Object.keys(mf).length;
}

test('the two kinds of data: one table maps every captured class', () => {
  assert.equal(cc.dataKind(REL_B), 'append-only');
  assert.equal(cc.dataKind(REL_SUB), 'append-only', 'a subagent log is a transcript');
  assert.equal(cc.dataKind(REL_TOOL), 'append-only');
  assert.equal(cc.dataKind(REL_HIST), 'append-only', 'the external prompt history');
  assert.equal(cc.dataKind(REL_MEM), 'living');
  assert.equal(cc.dataKind(REL_META), 'living');
  assert.equal(cc.dataKind(path.join('-repo', 'something-unknown.bin')), 'append-only', 'the strict reading when unsure');
});

test('countKind: a session is a top-level <project>/<uuid>.jsonl only; anything nested is a subagent transcript', () => {
  assert.equal(cc.countKind(REL_WIDE_SESSION), 'session');
  assert.equal(cc.countKind(REL_SUB), 'subagentTranscript');
  assert.equal(cc.countKind(path.join('-repo-a', 'uuid1', 'nested', 'deeper.jsonl')), 'subagentTranscript');
  assert.equal(cc.countKind(REL_HIST), 'history');
  assert.equal(cc.countKind(REL_TOOL), 'toolResult');
  assert.equal(cc.countKind(REL_META), 'subagentMeta');
  assert.equal(cc.countKind(REL_MEM), 'memory');
  assert.equal(cc.countKind(path.join('-repo', 'notes.txt')), null);
});

// -- append-only records: an anomaly is kept aside, the mirror is never overwritten --

test('contract: a transcript rewritten IN PLACE at the same size no longer replaces the mirror (S4c retired): kept aside, exit 1', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const gz = path.join(dest, REL_B + '.gz');
  const before = fs.readFileSync(gz);
  const live = path.join(src, REL_B);
  const orig = fs.readFileSync(live);
  const rewritten = Buffer.from(orig.toString().replace('session', 'sessiom'));   // same length, one byte changed
  assert.equal(rewritten.length, orig.length);
  touchLater(live, rewritten);
  const r = runCli('--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 1);
  const j = JSON.parse(r.stdout);
  assert.equal(j.archived, 0, 'nothing was written over the mirror');
  assert.deepEqual(j.anomalies.map((a) => [a.rel, a.kind, a.state]), [[REL_B, 'rewritten', 'kept-aside']]);
  assert.ok(fs.readFileSync(gz).equals(before), 'the mirror is byte for byte what it was');
  assert.match(j.anomalies[0].keptAs, /^_anomalies\/\d{8}T\d{6}Z(-\d+)?\/-repo-b\/uuid2\.jsonl$/);
  assert.deepEqual(gunzipAt(path.join(dest, j.anomalies[0].keptAs + '.gz')), rewritten, 'the changed live version is kept');
  // Recorded in the signed manifest, and checked by --verify like any archived file.
  const mf = cc.loadManifest(dest);
  assert.equal(mf[j.anomalies[0].keptAs].sha256, cc.sha256(rewritten));
  assert.equal(mf[REL_B].sha256, cc.sha256(orig), 'the mirror\'s own entry is untouched');
  const v = runCli('--verify', '--json', '--dest', dest);
  assert.equal(v.status, 0);
  assert.deepEqual(JSON.parse(v.stdout).kept, { versions: 0, anomalies: 1 });
});

test('contract: the same unchanged anomaly is reported "still differs", exit 1, and is NOT copied again; a new version is kept once', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const live = path.join(src, REL_B);
  touchLater(live, '{"o":1}\n');
  const first = JSON.parse(runCli('--json', '--source', src, '--dest', dest).stdout);
  assert.equal(first.anomalies[0].state, 'kept-aside');
  const copies = keptFiles(dest, '_anomalies');
  assert.equal(copies.length, 1);
  const again = runCli('--json', '--source', src, '--dest', dest);
  assert.equal(again.status, 1, 'still needs a person');
  const j = JSON.parse(again.stdout);
  assert.deepEqual(j.anomalies.map((a) => [a.rel, a.state, a.keptAs]), [[REL_B, 'still-differs', first.anomalies[0].keptAs]]);
  assert.deepEqual(keptFiles(dest, '_anomalies'), copies, 'no second copy of the same live bytes');
  const human = runCli('--source', src, '--dest', dest).stdout;
  assert.match(human, /STILL DIFFERS -repo-b\/uuid2\.jsonl — .* kept aside \d{4}-\d{2}-\d{2} as _anomalies\//);
  assert.match(human, /ccarchive --force makes it the archive's copy/);
  // A different live version is a different anomaly: kept too, the first never removed.
  touchLater(live, '{"o":2,"p":3}\n', 240);
  const third = JSON.parse(runCli('--json', '--source', src, '--dest', dest).stdout);
  assert.equal(third.anomalies[0].state, 'kept-aside');
  assert.equal(keptFiles(dest, '_anomalies').length, 2);
  assert.ok(keptFiles(dest, '_anomalies').includes(`${first.anomalies[0].keptAs}.gz`), 'the earlier copy is still there');
});

test('contract: a genuine append — even long after the last write — is growth: normal replacement, no version, no anomaly', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const live = path.join(src, REL_B);
  fs.appendFileSync(live, '{"resumed":"a paused session picked up again"}\n');
  const t = new Date(Date.now() + 120_000);
  fs.utimesSync(live, t, t);
  const j = runJson(src, dest);
  assert.equal(j.archived, 1);
  assert.deepEqual([j.anomalies, j.versionsKept], [[], []]);
  assert.equal(gunzipAt(path.join(dest, REL_B + '.gz')).toString(), fs.readFileSync(live, 'utf8'));
  assert.ok(!fs.existsSync(path.join(dest, '_anomalies')) && !fs.existsSync(path.join(dest, '_versions')));
});

test('contract: a tool-result sidecar and the prompt history are append-only too — a rewrite is an anomaly', () => {
  const { dir, src, dest } = makeWideTree();
  runJson(src, dest);
  touchLater(path.join(src, REL_TOOL), 'LARGE TOOL OUTPUT PAYLOAD (edited)\n');
  touchLater(path.join(dir, 'history.jsonl'), '{"prompt":"HI"}\n');
  const r = runCli('--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 1);
  assert.deepEqual(JSON.parse(r.stdout).anomalies.map((a) => a.rel).sort(), [REL_HIST, REL_TOOL].sort());
});

test('contract: --dry-run reports an anomaly (exit 1) and writes nothing', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  touchLater(path.join(src, REL_B), '{"o":1}\n');
  const before = cc.listArchivedRels(dest).length;
  const r = runCli('--json', '--dry-run', '--source', src, '--dest', dest);
  assert.equal(r.status, 1);
  assert.deepEqual(JSON.parse(r.stdout).anomalies.map((a) => [a.rel, a.state]), [[REL_B, 'would-keep-aside']]);
  assert.ok(!fs.existsSync(path.join(dest, '_anomalies')), 'nothing was written');
  assert.equal(cc.listArchivedRels(dest).length, before);
});

test('contract: kept-aside areas are excluded from every walk, restore and the audit totals', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  touchLater(path.join(src, REL_B), '{"o":1}\n');
  runCli('--source', src, '--dest', dest);                        // keeps an anomaly
  assert.deepEqual(cc.listArchivedRels(dest).sort(), [REL_A, REL_B, path.join('-repo-a', 'uuid1', 'subagents', 'agent-x.jsonl')].sort());
  const rr = runRestore(src, dest);
  assert.equal(rr.report.considered, 3, 'restore never considers a kept copy');
  const a = JSON.parse(runCli('--audit', '--json', '--source', src, '--dest', dest).stdout);
  assert.equal(a.archived, 3);
  assert.equal(a.mutated.length, 1, 'the live rewrite is still flagged as drift');
});

test('contract: a source path under a reserved area (_anomalies/, _versions/) is never archived', () => {
  const { src, dest } = makeTree();
  for (const d of ['_anomalies', '_versions']) {
    fs.mkdirSync(path.join(src, d), { recursive: true });
    fs.writeFileSync(path.join(src, d, 'x.jsonl'), '{"x":1}\n');
  }
  const r = runCli('--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 1);
  assert.deepEqual(JSON.parse(r.stdout).unwritable.map((u) => u.rel).sort(),
    [path.join('_anomalies', 'x.jsonl'), path.join('_versions', 'x.jsonl')]);
});

// -- living documents: the previous mirror is kept as a dated version --

test('contract: a memory note edited other than by appending keeps the previous mirror as a version (renamed, byte-identical), exit 0', () => {
  const { src, dest } = makeWideTree();
  runJson(src, dest);
  const before = fs.readFileSync(path.join(dest, REL_MEM + '.gz'));
  touchLater(path.join(src, REL_MEM), '# index\n- entry (reworded, and longer than it was before)\n');
  const r = runCli('--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 0, 'expected behaviour for a living document, not a failure');
  const j = JSON.parse(r.stdout);
  assert.deepEqual(j.versionsKept.map((v) => [v.rel, v.reason]), [[REL_MEM, 'rewritten']]);
  assert.match(j.versionsKept[0].keptAs, /^_versions\/\d{8}T\d{6}Z(-\d+)?\/-repo-a\/memory\/MEMORY\.md$/);
  assert.ok(fs.readFileSync(path.join(dest, j.versionsKept[0].keptAs + '.gz')).equals(before),
    'the previous mirror, byte for byte (renamed, never rewritten)');
  assert.match(gunzipAt(path.join(dest, REL_MEM + '.gz')).toString(), /reworded/, 'the new mirror is current');
  const mf = cc.loadManifest(dest);
  assert.equal(mf[REL_MEM].sha256, cc.sha256(fs.readFileSync(path.join(src, REL_MEM))));
  assert.ok(mf[j.versionsKept[0].keptAs], 'recorded in the signed manifest');
  const v = runCli('--verify', '--json', '--dest', dest);
  assert.equal(v.status, 0);
  assert.deepEqual(JSON.parse(v.stdout).kept, { versions: 1, anomalies: 0 });
  assert.match(runCli('--source', src, '--dest', dest, '--dry-run').stdout, /unchanged/);
});

test('contract: a living document that only grew is a normal replacement — no version kept', () => {
  const { src, dest } = makeWideTree();
  runJson(src, dest);
  fs.appendFileSync(path.join(src, REL_MEM), '- another entry\n');
  const t = new Date(Date.now() + 120_000);
  fs.utimesSync(path.join(src, REL_MEM), t, t);
  const j = runJson(src, dest);
  assert.equal(j.archived, 1);
  assert.deepEqual(j.versionsKept, []);
  assert.ok(!fs.existsSync(path.join(dest, '_versions')));
});

test('contract: successive edits keep every version; a kept version is never overwritten, even within one second', () => {
  const { src, dest } = makeWideTree();
  runJson(src, dest);
  const kept = [];
  for (const text of ['v2 — new text\n', 'v3 — different again\n', 'v4 x\n']) {
    touchLater(path.join(src, REL_MEM), text, 120 * (kept.length + 1));
    kept.push(...runJson(src, dest).versionsKept.map((v) => v.keptAs));
  }
  assert.equal(new Set(kept).size, 3, 'three distinct kept paths');
  assert.deepEqual(kept.map((k) => gunzipAt(path.join(dest, k + '.gz')).toString()),
    ['# index\n- entry\n', 'v2 — new text\n', 'v3 — different again\n'], 'each earlier state is intact');
  assert.equal(runCli('--verify', '--dest', dest).status, 0);
});

test('contract: keeping a version never reads the mirror — an offloaded mirror is renamed, not opened', { skip: asRoot }, () => {
  const { src, dest } = makeWideTree();
  runJson(src, dest);
  const gz = path.join(dest, REL_MEM + '.gz');
  const before = fs.readFileSync(gz);
  touchLater(path.join(src, REL_MEM), 'edited, and a different length\n');
  fs.chmodSync(gz, 0o000);                                       // any open of it fails loudly
  let kept = null;
  try {
    const r = runCliSim('memory', '--json', '--source', src, '--dest', dest);
    assert.equal(r.status, 0, r.stderr);
    kept = JSON.parse(r.stdout).versionsKept[0].keptAs;
  } finally {
    const moved = keptFiles(dest, '_versions')[0];
    if (moved) fs.chmodSync(path.join(dest, moved), 0o644);
    else fs.chmodSync(gz, 0o644);
  }
  assert.ok(fs.readFileSync(path.join(dest, kept + '.gz')).equals(before));
});

test('contract: --restore returns the current version only and never touches the kept ones', () => {
  const { src, dest } = makeWideTree();
  runJson(src, dest);
  touchLater(path.join(src, REL_MEM), 'second version\n');
  const j = runJson(src, dest);
  assert.equal(j.versionsKept.length, 1);
  const keptBefore = keptFiles(dest, '_versions');
  fs.rmSync(path.join(src, REL_MEM));
  const rr = runRestore(src, dest, '--delta');
  assert.equal(rr.status, 0);
  assert.equal(fs.readFileSync(path.join(src, REL_MEM), 'utf8'), 'second version\n');
  assert.deepEqual(keptFiles(dest, '_versions'), keptBefore);
  assert.ok(!rr.report.restored.some((x) => x.rel.startsWith('_versions')));
});

test('contract: --verify checks a kept version against its signed hash — a damaged one fails the verify', () => {
  const { src, dest } = makeWideTree();
  runJson(src, dest);
  touchLater(path.join(src, REL_MEM), 'second version\n');
  const kept = runJson(src, dest).versionsKept[0].keptAs;
  fs.writeFileSync(path.join(dest, kept + '.gz'), zlib.gzipSync(Buffer.from('tampered\n')));
  const v = runCli('--verify', '--json', '--dest', dest);
  assert.equal(v.status, 1);
  assert.deepEqual(JSON.parse(v.stdout).mismatch, [kept]);
});

test('contract: a run killed after a version was renamed but before the index was saved is repaired from the journal', () => {
  const { src, dest } = makeWideTree();
  const key = freshKeyFile();
  runCliKey(key, '--json', '--source', src, '--dest', dest);
  const before = fs.readFileSync(path.join(dest, REL_MEM + '.gz'));
  touchLater(path.join(src, REL_MEM), 'edited then killed\n');
  const k = runEnv({ CCARCHIVE_KEYFILE: key, CCARCHIVE_TEST_FAIL_AFTER: '1', CCARCHIVE_TEST_FAIL_HOW: 'kill' },
    '--json', '--source', src, '--dest', dest);
  assert.equal(k.signal, 'SIGKILL');
  const keptRel = keptFiles(dest, '_versions')[0];
  assert.ok(keptRel, 'the version was renamed into place before the kill');
  assert.ok(!cc.loadManifest(dest)[keptRel.slice(0, -3)], 'but the saved index does not list it yet');
  const r = runEnv({ CCARCHIVE_KEYFILE: key }, '--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 0, r.stderr);
  assert.ok(JSON.parse(r.stdout).repaired.includes(keptRel.slice(0, -3)));
  assert.ok(cc.loadManifest(dest)[keptRel.slice(0, -3)], 'now recorded in the signed index');
  assert.ok(fs.readFileSync(path.join(dest, keptRel)).equals(before));
  assert.equal(runCliKey(key, '--verify', '--dest', dest).status, 0);
});

test('contract: --audit counts an edited living document as revised (not drift) and delta --restore leaves it alone', () => {
  const { src, dest } = makeWideTree();
  runJson(src, dest);
  touchLater(path.join(src, REL_MEM), 'second version\n');
  const a = runCli('--audit', '--json', '--source', src, '--dest', dest);
  assert.equal(a.status, 0, 'a living document edited since the last run is not drift');
  const rep = JSON.parse(a.stdout);
  assert.equal(rep.revised, 1);
  assert.deepEqual(rep.mutated, []);
  const rr = runRestore(src, dest, '--delta');
  assert.equal(rr.report.considered, 0);
  assert.equal(fs.readFileSync(path.join(src, REL_MEM), 'utf8'), 'second version\n');
});

// -- --force: the deliberate resolution of an anomaly --

test('contract: --force on an anomaly makes the live version current and keeps the previous mirror as a version; the kept anomaly copy stays', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const before = fs.readFileSync(path.join(dest, REL_B + '.gz'));
  touchLater(path.join(src, REL_B), '{"o":1}\n');
  const a = JSON.parse(runCli('--json', '--source', src, '--dest', dest).stdout);
  const f = runCli('--json', '--force', '--source', src, '--dest', dest);
  assert.equal(f.status, 0, 'forced: resolved');
  const j = JSON.parse(f.stdout);
  assert.equal(gunzipAt(path.join(dest, REL_B + '.gz')).toString(), '{"o":1}\n');
  assert.ok(fs.readFileSync(path.join(dest, j.versionsKept[0].keptAs + '.gz')).equals(before));
  assert.ok(fs.existsSync(path.join(dest, a.anomalies[0].keptAs + '.gz')), 'the anomaly copy is never discarded');
  assert.equal(runCli('--verify', '--dest', dest).status, 0);
  assert.equal(runCli('--source', src, '--dest', dest).status, 0, 'and the next ordinary run is clean');
});

// -- legacy entries: cheap metadata gained by one bounded read --

test('contract: legacy entries (no mirror size/time) are checked once on an ordinary run and then vouched by a stat alone', { skip: asRoot }, () => {
  const { src, dest } = makeWideTree();
  runJson(src, dest);
  const n = makeLegacy(dest);
  const j = runJson(src, dest);
  assert.equal(j.legacyChecked, n);
  assert.equal(j.legacyRemaining, 0);
  assert.equal(j.metadataRefreshed, 0, 'counted as legacy checks, not refreshes');
  assert.deepEqual([j.setAside, j.adopted, j.anomalies], [[], [], []]);
  const mf = cc.loadManifest(dest);
  for (const k of Object.keys(mf)) assert.equal(typeof mf[k].gzBytes, 'number', `${k} carries the cheap check now`);
  const mirrors = cc.listArchivedRels(dest).map((rel) => path.join(dest, rel + '.gz'));
  for (const m of mirrors) fs.chmodSync(m, 0o000);
  try {
    const again = runJson(src, dest);
    assert.deepEqual([again.legacyChecked, again.legacyRemaining, again.unreadable], [0, 0, []], 'nothing is read now');
  } finally { for (const m of mirrors) fs.chmodSync(m, 0o644); }
});

test('contract: the legacy catch-up is bounded per run, always progresses, and reports "N checked, M remain"', () => {
  const { src, dest } = makeWideTree();
  runJson(src, dest);
  const n = makeLegacy(dest);
  const env = { CCARCHIVE_LEGACY_BUDGET_MS: '0' };            // a zero budget: one entry a run
  const j1 = JSON.parse(runEnv(env, '--json', '--source', src, '--dest', dest).stdout);
  assert.deepEqual([j1.legacyChecked, j1.legacyRemaining], [1, n - 1]);
  assert.match(runEnv(env, '--source', src, '--dest', dest).stdout, /1 older index entry checked, \d+ remain/);
  let left = JSON.parse(runEnv(env, '--json', '--source', src, '--dest', dest).stdout).legacyRemaining;
  for (let i = 0; i < n && left > 0; i++) {
    const j = JSON.parse(runEnv(env, '--json', '--source', src, '--dest', dest).stdout);
    assert.ok(j.legacyRemaining < left, 'every run makes progress');
    left = j.legacyRemaining;
  }
  assert.equal(left, 0, 'any archive converges');
  assert.equal(runCli('--verify', '--dest', dest).status, 0);
});

test('contract: a legacy entry whose mirror does not match its signed hash goes through the adoption rule', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  makeLegacy(dest);
  fs.writeFileSync(path.join(dest, REL_B + '.gz'), zlib.gzipSync('{"swapped":"in"}\n'));
  const r = runCli('--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 1);
  const j = JSON.parse(r.stdout);
  assert.deepEqual(j.setAside.map((s) => [s.rel, s.reason]), [[REL_B, 'disagrees-with-entry-differs-from-live']]);
  assert.deepEqual(gunzipAt(path.join(dest, REL_B + '.gz')), fs.readFileSync(path.join(src, REL_B)));
  assert.equal(runCli('--verify', '--dest', dest).status, 0);
});

test('contract: an offloaded legacy mirror is never read; the others are checked and the run stays green', { skip: asRoot }, () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const n = makeLegacy(dest);
  const gz = path.join(dest, REL_B + '.gz');
  fs.chmodSync(gz, 0o000);
  try {
    const r = runCliSim('uuid2', '--json', '--source', src, '--dest', dest);
    assert.equal(r.status, 0, r.stderr);
    const j = JSON.parse(r.stdout);
    assert.deepEqual([j.legacyChecked, j.legacyRemaining, j.legacyOffloaded], [n - 1, 1, 1]);
    assert.deepEqual(j.unreadable, []);
    assert.match(runCliSim('uuid2', '--source', src, '--dest', dest).stdout, /1 remain \(1 offloaded, never read to check\)/);
  } finally { fs.chmodSync(gz, 0o644); }
});

test('datalessPaths honours the simulation seam', () => {
  process.env.CCARCHIVE_SIMULATE_DATALESS = 'aaa';
  try { assert.deepEqual([...cc.datalessPaths(['/x/aaa.gz', '/x/bbb.gz'])], ['/x/aaa.gz']); }
  finally { delete process.env.CCARCHIVE_SIMULATE_DATALESS; }
});

test('legacyBudgetMs: a documented default, overridable, junk ignored', () => {
  const was = process.env.CCARCHIVE_LEGACY_BUDGET_MS;
  try {
    delete process.env.CCARCHIVE_LEGACY_BUDGET_MS;
    assert.equal(cc.legacyBudgetMs(), 20000);
    process.env.CCARCHIVE_LEGACY_BUDGET_MS = '0';
    assert.equal(cc.legacyBudgetMs(), 0);
    process.env.CCARCHIVE_LEGACY_BUDGET_MS = 'soon';
    assert.equal(cc.legacyBudgetMs(), 20000);
  } finally { if (was === undefined) delete process.env.CCARCHIVE_LEGACY_BUDGET_MS; else process.env.CCARCHIVE_LEGACY_BUDGET_MS = was; }
});

// -- counts: files, sessions, subagent transcripts, per kind; stable field set --

test('contract: the run report carries sessions, subagent transcripts and a per-kind breakdown beside the file total', () => {
  const { src, dest } = makeWideTree();
  const j = runJson(src, dest);
  assert.equal(j.total, 8, 'the file total is kept');
  assert.equal(j.sessions, 1);
  assert.equal(j.subagentTranscripts, 1);
  assert.deepEqual(j.kinds, {
    session: { files: 1, archived: 1 }, subagentTranscript: { files: 1, archived: 1 },
    history: { files: 1, archived: 1 }, toolResult: { files: 2, archived: 2 },
    subagentMeta: { files: 1, archived: 1 }, memory: { files: 2, archived: 2 },
  });
  assert.equal(j.inArchive.files, 8);
  assert.equal(j.inArchive.sessions, 1);
  assert.equal(j.inArchive.subagentTranscripts, 1);
  const human = runCli('--source', src, '--dest', dest).stdout;
  assert.match(human, /8 files \(1 session, 1 subagent transcript\) · 0 archived, 8 unchanged by modification time \(not content; --audit compares the bytes\)/);
  assert.match(human, /by kind: 1 session, 1 subagent transcript, 1 prompt history, 2 tool results, 1 subagent metadata file, 2 memory notes/);
  assert.match(human, /the archive holds 8 files: 1 session, 1 subagent transcript/);
});

test('contract: the report field set is identical on every run — a first run, an idle run and a dry run — and known zeros are printed', () => {
  const { src, dest } = makeTree();
  const shape = (o) => Object.keys(o).sort();
  const first = runJson(src, dest);
  const idle = runJson(src, dest);
  const dry = runJson(src, dest, '--dry-run');
  assert.deepEqual(shape(idle), shape(first));
  assert.deepEqual(shape(dry), shape(first).filter((k) => !['manifestEntries', 'signed', 'keyId'].includes(k)));
  for (const k of ['corrupt', 'legacyChecked', 'legacyRemaining', 'legacyOffloaded', 'metadataRefreshed', 'staleTempsRemoved']) {
    assert.equal(idle[k], 0, `${k} is a printed zero`);
  }
  assert.deepEqual([idle.anomalies, idle.versionsKept], [[], []]);
  assert.deepEqual(idle.kinds.toolResult, { files: 0, archived: 0 });
  assert.equal(idle.sessions, 2);
  assert.equal(idle.subagentTranscripts, 1);
});

test('contract: a corrupt mirror is set aside AND counted — the run report restores a corrupt count', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  fs.rmSync(path.join(src, REL_B));                              // pruned source: nothing to compare to
  fs.writeFileSync(path.join(dest, REL_B + '.gz'), Buffer.from('not gzip at all'));
  const r = runCli('--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 1);
  const j = JSON.parse(r.stdout);
  assert.equal(j.corrupt, 1);
  assert.deepEqual(j.setAside.map((s) => s.reason), ['corrupt']);
});

// -- --audit reads a signature-checked index --

test('contract: --audit reports the signature state and does not present a tampered index as clean', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const clean = runCli('--audit', '--json', '--source', src, '--dest', dest);
  assert.equal(clean.status, 0);
  assert.equal(JSON.parse(clean.stdout).signature.state, 'verified');
  assert.match(runCli('--audit', '--source', src, '--dest', dest).stdout, /manifest signature verified/);
  // Edit the index without re-signing it (a forged entry removed): every live file is "new" now.
  const mf = cc.loadManifest(dest);
  delete mf[REL_B];
  cc.saveManifest(dest, mf);
  const r = runCli('--audit', '--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 1, 'never exit 0 against an unverified index');
  assert.equal(JSON.parse(r.stdout).signature.state, 'tampered');
  const human = runCli('--audit', '--source', src, '--dest', dest).stdout;
  assert.match(human, /signature MISMATCH/);
  assert.match(human, /not an all-clear/);
  assert.doesNotMatch(human, /the live store matches the archive/);
});

test('contract: --audit with no key here says unverifiable and does not exit 0', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  const r = runCliKey(freshKeyFile(), '--audit', '--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 1);
  assert.equal(JSON.parse(r.stdout).signature.state, 'no-key');
});

// -- MC4: the manifest/signature window --

test('contract: a kill between replacing the manifest and its signature leaves a pair that still verifies (MC4)', () => {
  const { src, dest } = makeTree();
  const key = freshKeyFile();
  runCliKey(key, '--json', '--source', src, '--dest', dest);
  const keyBuf = cc.loadKey(key);
  // Do exactly what saveManifestSigned does, stopping after the manifest rename.
  const mf = cc.loadManifest(dest);
  mf[REL_B].archivedAt = 'edited by the run that was killed';
  const bytes = Buffer.from(JSON.stringify(Object.fromEntries(Object.keys(mf).sort().map((k) => [k, mf[k]])), null, 2) + '\n');
  fs.writeFileSync(cc.sigNextPath(dest), JSON.stringify({ algorithm: 'HMAC-SHA256', keyId: cc.keyId(keyBuf), mac: cc.computeMac(keyBuf, bytes), seq: 2, seqMac: cc.seqMacFor(keyBuf, 2, bytes) }));
  fs.writeFileSync(cc.manifestPath(dest), bytes);
  assert.equal(cc.verifySignature(bytes, cc.loadSig(dest), keyBuf).state, 'tampered', 'the old signature alone no longer matches');
  const v = runCliKey(key, '--verify', '--dest', dest);
  assert.equal(v.status, 0, v.stdout);
  assert.match(v.stdout, /killed between replacing the manifest and its signature/);
  const r = runCliKey(key, '--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 0, 'a run is not refused as tampered');
  assert.ok(!fs.existsSync(cc.sigNextPath(dest)), 'the next run finishes the swap');
  assert.equal(cc.verifySignature(fs.readFileSync(cc.manifestPath(dest)), cc.loadSig(dest), keyBuf).state, 'verified');
});

test('MC4/HD4: a stop at any rename of a save leaves an index that verifies', () => {
  const { src, dest } = makeTree();
  const key = freshKeyFile();
  runCliKey(key, '--json', '--source', src, '--dest', dest);
  const keyBuf = cc.loadKey(key);
  const real = fs.renameSync;
  let stops = 0;
  for (let at = 1; ; at++) {
    const mf = cc.loadManifest(dest);
    mf[REL_B].archivedAt = `edited by the save stopped at rename ${at}`;
    const seq = cc.signatureSeq(cc.loadSig(dest), keyBuf, fs.readFileSync(cc.manifestPath(dest)));
    let n = 0;
    fs.renameSync = (...a) => { if (++n === at) throw new Error('stopped here'); return real(...a); };
    let stopped = false;
    try { cc.saveManifestSigned(dest, mf, keyBuf, { keyPath: key, seq: seq || at }); } catch (e) {
      assert.match(e.message, /stopped here/);
      stopped = true;
    } finally { fs.renameSync = real; }
    assert.equal(cc.checkManifestSignature(dest, fs.readFileSync(cc.manifestPath(dest)), keyBuf).state, 'verified', `rename ${at}`);
    if (!stopped) break;
    stops++;
  }
  assert.ok(stops >= 3, 'the pending signature, the manifest and the signature are three renames');
});

test('contract: a pending signature that does not match the manifest is not accepted', () => {
  const { src, dest } = makeTree();
  const key = freshKeyFile();
  runCliKey(key, '--json', '--source', src, '--dest', dest);
  const keyBuf = cc.loadKey(key);
  const other = Buffer.from('{}\n');
  fs.writeFileSync(cc.sigNextPath(dest), JSON.stringify({ algorithm: 'HMAC-SHA256', keyId: cc.keyId(keyBuf), mac: cc.computeMac(keyBuf, other) }));
  fs.appendFileSync(cc.manifestPath(dest), ' ');                  // a real tamper, with a stale .next beside it
  const r = runCliKey(key, '--source', src, '--dest', dest);
  assert.equal(r.status, 2);
  assert.match(r.stderr, /changed after it was signed/);
});

test('contract: an ordinary run leaves no pending signature behind', () => {
  const { src, dest } = makeTree();
  runJson(src, dest);
  assert.ok(!fs.existsSync(cc.sigNextPath(dest)));
});

// -- MC3: a checkpoint test the checkpoint can fail --

test('MC3: a hard kill leaves the index at most one checkpoint interval behind — it fails without the in-loop checkpoint', () => {
  // The seam kills the process the instant the 5th mirror lands, before its entry:
  // the hard-kill shape no catch-path save can help. With a checkpoint every 2
  // mirrors the saved index covers mirrors 1-4 and lags by exactly the one in
  // flight; delete the in-loop save and it covers none.
  const { src, dest } = makeWideTree();
  const key = freshKeyFile();
  const k = runEnv({ CCARCHIVE_KEYFILE: key, CCARCHIVE_CHECKPOINT_EVERY: '2', CCARCHIVE_TEST_FAIL_AFTER: '5',
    CCARCHIVE_TEST_FAIL_HOW: 'kill' }, '--json', '--source', src, '--dest', dest);
  assert.equal(k.signal, 'SIGKILL');
  const mirrors = cc.listArchivedRels(dest).length;
  const entries = Object.keys(cc.loadManifest(dest)).length;
  assert.equal(mirrors, 5);
  assert.equal(entries, 4, 'checkpointed after mirrors 2 and 4');
  assert.ok(mirrors - entries <= 2, 'never further behind than the checkpoint interval');
  assert.equal(runCliKey(key, '--verify', '--dest', dest).status, 1, 'and the lag is visible to --verify until the next run');
  const next = JSON.parse(runEnv({ CCARCHIVE_KEYFILE: key }, '--json', '--source', src, '--dest', dest).stdout);
  assert.equal(next.repaired.length, 1, 'the one in flight is put back from the journal');
  assert.equal(runCliKey(key, '--verify', '--dest', dest).status, 0);
});

// -- documentation drift (HL12, HL13, MC7) --

const MAN = fs.readFileSync(path.join(__dirname, 'man', 'ccarchive.1'), 'utf8');
function manSection(name) {
  const m = new RegExp(`^\\.SH ${name}\\n([\\s\\S]*?)(?=^\\.SH |$(?![\\s\\S]))`, 'm').exec(MAN);
  return m ? m[1] : '';
}

test('drift guard: every CCARCHIVE_* variable the script reads is documented in the man page ENVIRONMENT section', () => {
  const src = fs.readFileSync(SCRIPT, 'utf8');
  const used = new Set([...src.matchAll(/process\.env\.(CCARCHIVE_[A-Z_]+)/g)].map((m) => m[1]));
  assert.ok(used.size >= 8, `expected the script's variables, found ${[...used].join(', ')}`);
  const env = manSection('ENVIRONMENT').replace(/\\-/g, '-').replace(/\\f[BIRP]/g, '');
  assert.ok(env.length > 200, 'the page has an ENVIRONMENT section');
  for (const v of used) assert.ok(env.includes(v), `${v} is documented in ENVIRONMENT`);
});

test('drift guard: the man page states the session count definition and both kinds of data', () => {
  const capture = manSection('CAPTURE').replace(/\\-/g, '-').replace(/\\f[BIRP]/g, '');
  assert.match(capture, /top-level/);
  assert.match(capture, /append-only records/i);
  assert.match(capture, /living documents/i);
  for (const rel of ['memory', 'meta.json', 'sessions']) assert.ok(capture.includes(rel), rel);
});

test('drift guard: the man page EXIT STATUS names every reason an ordinary run exits 1', () => {
  const exit = manSection('EXIT STATUS').replace(/\\-/g, '-').replace(/\\f[BIRP]/g, '');
  for (const reason of ['anomal', 'layout-drift', 'git work tree', '_untrusted', 'NOT ARCHIVED', 'journal', 'nothing to restore']) {
    assert.ok(exit.includes(reason), `EXIT STATUS mentions ${reason}`);
  }
});

test('drift guard: ONE BAD FILE does not list --restore as read-only', () => {
  const bad = manSection('ONE BAD FILE').replace(/\\-/g, '-').replace(/\\f[BIRP]/g, '');
  const i = bad.indexOf('Read-only modes');
  assert.ok(i >= 0);
  const list = bad.slice(i, bad.indexOf(')', i));
  assert.match(list, /verify/);
  assert.doesNotMatch(list, /restore/, 'restore writes live files; it is not in the read-only list');
  assert.match(bad.slice(bad.indexOf(')', i)), /restore.*is\s+not one of them/s);
});

// -- HD1–HD3: the rollback check, and a roll that verifies first --
//
// SAFETY: every test here runs under its own throwaway signing key (freshKeyFile),
// so the local record of the last save lands in that key's own state directory under
// the OS temp dir, and every archive is a temp dir. Nothing touches the real archive,
// the real key or the real state directory.

// Archive once, keep a copy of the pair, add a session, archive again. Returns the
// pair as it stood after the FIRST run (the one a rollback would put back).
function twoSaves() {
  const { src, dest } = makeTree();
  const key = freshKeyFile();
  assert.equal(runCliKey(key, '--json', '--source', src, '--dest', dest).status, 0);
  const older = {
    m: fs.readFileSync(cc.manifestPath(dest)),
    s: fs.readFileSync(path.join(dest, 'manifest.json.sig')),
  };
  fs.writeFileSync(path.join(src, '-repo-b', 'uuid3.jsonl'), '{"later":"session"}\n');
  assert.equal(runCliKey(key, '--json', '--source', src, '--dest', dest).status, 0);
  return { src, dest, key, older };
}
const putBack = (dest, older) => {
  fs.writeFileSync(cc.manifestPath(dest), older.m);
  fs.writeFileSync(path.join(dest, 'manifest.json.sig'), older.s);
};
const sigOf = (dest) => JSON.parse(fs.readFileSync(path.join(dest, 'manifest.json.sig'), 'utf8'));

test('HD1: each save numbers itself in the signature (bound to the manifest) and the machine keeps a 0600 local record', () => {
  const { dest, key } = twoSaves();
  const sig = sigOf(dest);
  assert.equal(sig.seq, 2, 'two saves, so the second is #2');
  assert.equal(cc.signatureSeq(sig, cc.loadKey(key), fs.readFileSync(cc.manifestPath(dest))), 2);
  const rec = cc.readLastSaved(key, dest, cc.loadKey(key));
  assert.equal(rec.seq, 2);
  assert.equal(rec.sha256, cc.sha256(fs.readFileSync(cc.manifestPath(dest))));
  assert.equal(fs.statSync(cc.lastSavedPath(key, dest)).mode & 0o777, 0o600);
  assert.ok(cc.lastSavedPath(key, dest).startsWith(path.dirname(key)), 'beside the key, never on the volume');
  // A number is never believed unless its MAC matches these manifest bytes.
  const forged = { ...sig, seq: 99 };
  assert.equal(cc.signatureSeq(forged, cc.loadKey(key), fs.readFileSync(cc.manifestPath(dest))), null);
  assert.equal(runCliKey(key, '--verify', '--dest', dest).status, 0, 'a normal archive is not flagged');
});

test('HD1: a rolled-back manifest and signature pair is refused by runs and flagged by --verify and --audit, with what to check', () => {
  const { src, dest, key, older } = twoSaves();
  putBack(dest, older);                                  // the older pair verifies on its own
  fs.rmSync(path.join(dest, '-repo-b', 'uuid3.jsonl.gz'));   // and the pruned session is gone
  const v = runCliKey(key, '--verify', '--dest', dest, '--json');
  assert.equal(v.status, 1);
  const sig = JSON.parse(v.stdout).signature;
  assert.equal(sig.state, 'rolled-back');
  assert.equal(sig.why, 'older');
  assert.equal(sig.volumeSeq, 1);
  assert.equal(sig.localSeq, 2);
  const human = runCliKey(key, '--verify', '--dest', dest).stdout;
  assert.match(human, /ROLLED BACK/);
  assert.match(human, /sync fault/, 'a sync fault can raise this, and the message says so');
  assert.match(human, /iCloud Drive has finished syncing/, 'and says what to check first');
  assert.match(human, /ccarchive --accept-rollback/);
  const a = runCliKey(key, '--audit', '--source', src, '--dest', dest, '--json');
  assert.equal(a.status, 1, 'an audit against a rolled-back index is not an all-clear');
  assert.equal(JSON.parse(a.stdout).signature.state, 'rolled-back');
  const before = { m: fs.readFileSync(cc.manifestPath(dest)), s: fs.readFileSync(path.join(dest, 'manifest.json.sig')) };
  for (const args of [[], ['--dry-run'], ['--restore'], ['--restore', '--dry-run']]) {
    const r = runCliKey(key, ...args, '--json', '--source', src, '--dest', dest);
    assert.equal(r.status, 2, args.join(' ') || 'an ordinary run');
    const j = JSON.parse(r.stdout);
    assert.equal(j.code, 'EUNTRUSTED');
    assert.equal(j.state, 'rolled-back');
    assert.match(j.error, /iCloud Drive has finished syncing/);
  }
  assert.deepEqual(fs.readFileSync(cc.manifestPath(dest)), before.m, 'nothing re-signed or rewritten');
  assert.deepEqual(fs.readFileSync(path.join(dest, 'manifest.json.sig')), before.s);
  assert.equal(cc.readLastSaved(key, dest, cc.loadKey(key)).seq, 2, 'the local record is never lowered by a refusal');
});

test('HD1: --rekey will not clear a rollback unasked; --accept-unverified does, naming the state, and runs then proceed', () => {
  const { src, dest, key, older } = twoSaves();
  putBack(dest, older);
  fs.rmSync(path.join(dest, '-repo-b', 'uuid3.jsonl.gz'));   // the pruned session the rollback erased
  const refused = runCliKey(key, '--rekey', '--dest', dest, '--json');
  assert.equal(refused.status, 2);
  assert.equal(JSON.parse(refused.stdout).state, 'rolled-back');
  assert.deepEqual(fs.readFileSync(cc.manifestPath(dest)), older.m, 'a refused roll changes nothing');
  const ok = runCliKey(key, '--rekey', '--accept-unverified', '--dest', dest, '--json');
  assert.equal(ok.status, 0);
  const out = JSON.parse(ok.stdout);
  assert.equal(out.previousState, 'rolled-back');
  assert.equal(out.clearedUnverified, true);
  assert.equal(runCliKey(key, '--verify', '--dest', dest).status, 0, 'the accepted index is the new baseline');
  assert.equal(runCliKey(key, '--json', '--source', src, '--dest', dest).status, 0);
  assert.ok(sigOf(dest).seq > 2, 'the save number carried on past the record, never back to 1');
});

test('CB4: --accept-rollback clears a rollback and leaves the key, so a second archive keeps its own check', () => {
  // Two archives under one key, both rolled back.
  const { src, dest, key, older } = twoSaves();
  const other = makeTree();
  const save = () => assert.equal(runCliKey(key, '--json', '--source', other.src, '--dest', other.dest).status, 0);
  save();
  const olderOther = { m: fs.readFileSync(cc.manifestPath(other.dest)), s: fs.readFileSync(path.join(other.dest, 'manifest.json.sig')) };
  fs.writeFileSync(path.join(other.src, '-repo-b', 'uuid3.jsonl'), '{"later":"session"}\n');
  save();
  putBack(dest, older);
  fs.rmSync(path.join(dest, '-repo-b', 'uuid3.jsonl.gz'));
  putBack(other.dest, olderOther);
  const keyBefore = fs.readFileSync(key, 'utf8');
  const stateOf = (d) => JSON.parse(runCliKey(key, '--verify', '--dest', d, '--json').stdout).signature.state;
  const ok = runCliKey(key, '--accept-rollback', '--dest', dest, '--json');
  assert.equal(ok.status, 0, ok.stderr);
  const j = JSON.parse(ok.stdout);
  assert.deepEqual([j.was, j.volumeSeq, j.localSeq, j.seq], ['older', 1, 2, 3], 'saved past the record');
  assert.equal(fs.readFileSync(key, 'utf8'), keyBefore, 'the key is the same key');
  assert.equal(stateOf(dest), 'verified');
  assert.equal(stateOf(other.dest), 'rolled-back', 'the other archive still says what happened to it');
  assert.equal(runCliKey(key, '--json', '--source', src, '--dest', dest).status, 0, 'and runs go on');
  putBack(dest, older);
  assert.equal(stateOf(dest), 'rolled-back', 'the accepted copy cannot itself be put back');
});

test('CB25: a clear by hand is kept in the local record, across saves and rolls, and --verify says so', () => {
  const { src, dest, key, older } = twoSaves();
  const accepted = () => JSON.parse(runCliKey(key, '--verify', '--dest', dest, '--json').stdout).accepted;
  assert.deepEqual(accepted(), [], 'a known zero');
  putBack(dest, older);
  assert.equal(runCliKey(key, '--accept-rollback', '--dest', dest).status, 0);
  fs.writeFileSync(path.join(src, '-repo-b', 'uuid5.jsonl'), '{"later":"yet"}\n');
  assert.equal(runCliKey(key, '--json', '--source', src, '--dest', dest).status, 0);
  assert.deepEqual(accepted().map((c) => [c.state, c.by, c.seq]), [['rolled-back', '--accept-rollback', 3]]);
  fs.appendFileSync(cc.manifestPath(dest), ' ');
  assert.equal(runCliKey(key, '--rekey', '--accept-unverified', '--dest', dest).status, 0);
  assert.equal(runCliKey(key, '--rekey', '--dest', dest).status, 0, 'an ordinary roll keeps the list and adds nothing');
  assert.deepEqual(accepted().map((c) => c.state), ['rolled-back', 'tampered']);
  const v = runCliKey(key, '--verify', '--dest', dest);
  assert.equal(v.status, 0, 'it is told, not failed');
  assert.match(v.stdout, /accepted by hand on \d{4}-\d{2}-\d{2}, when its state was tampered \(--rekey --accept-unverified\)/);
  // An edited list is dropped, and the rollback record beside it still counts.
  for (const f of cc.lastSavedPaths(key, dest)) {
    const r = JSON.parse(fs.readFileSync(f, 'utf8'));
    r.cleared[0].state = 'nothing';
    fs.writeFileSync(f, JSON.stringify(r));
  }
  assert.deepEqual(accepted(), []);
  assert.ok(cc.readLastSaved(key, dest, cc.loadKey(key)));
  // With the index gone too, the clear is still on record, and the next run starts at #1.
  fs.rmSync(cc.manifestPath(dest));
  assert.equal(runCliKey(key, '--rekey', '--accept-unverified', '--dest', dest).status, 0);
  assert.deepEqual(accepted().map((c) => c.state), ['orphan-signature']);
});

test('CB15: a run that starts the local record again says so, and a new archive does not', () => {
  const { src, dest, key } = twoSaves();
  const run = (s = src, d = dest) => runCliKey(key, '--json', '--source', s, '--dest', d).stderr;
  assert.doesNotMatch(run(), /local record/);
  for (const f of cc.lastSavedPaths(key, dest)) fs.rmSync(f);
  // CB14: a dry run writes no record, whatever is missing.
  assert.equal(runCliKey(key, '--dry-run', '--source', src, '--dest', dest).status, 0);
  assert.ok(cc.lastSavedPaths(key, dest).every((f) => !fs.existsSync(f)), 'a dry run kept no record');
  assert.match(run(), /there is no local record .* starts again from save #2/);
  assert.doesNotMatch(run(), /local record/, 'once');
  for (const f of cc.lastSavedPaths(key, dest)) fs.writeFileSync(f, 'not a record');
  assert.match(run(), /cannot be checked \(damaged/);
  const fresh = makeTree();
  assert.doesNotMatch(run(fresh.src, fresh.dest), /local record/);
});

test('CB14: a save number is bound to its own manifest, so a newer one cannot be moved onto an older pair', () => {
  const { dest, key, older } = twoSaves();
  const newer = sigOf(dest);
  // The volume is ahead of the record, the one state in which a borrowed number would pass.
  cc.writeLastSaved(key, dest, cc.loadKey(key), 1, Buffer.from('another save #1'));
  putBack(dest, older);
  fs.writeFileSync(path.join(dest, 'manifest.json.sig'), JSON.stringify({ ...sigOf(dest), seq: newer.seq, seqMac: newer.seqMac }));
  const sig = JSON.parse(runCliKey(key, '--verify', '--dest', dest, '--json').stdout).signature;
  assert.deepEqual([sig.state, sig.why], ['rolled-back', 'unnumbered']);
});

test('CB4: --accept-rollback clears nothing but a rollback, and rides with nothing', () => {
  const { src, dest, key, older } = twoSaves();
  const before = fs.readFileSync(path.join(dest, 'manifest.json.sig'), 'utf8');
  const fine = runCliKey(key, '--accept-rollback', '--dest', dest, '--json');
  assert.equal(fine.status, 2);
  assert.match(JSON.parse(fine.stdout).error, /signature state: verified/);
  fs.appendFileSync(cc.manifestPath(dest), ' ');
  const bad = runCliKey(key, '--accept-rollback', '--dest', dest);
  assert.equal(bad.status, 2);
  assert.match(bad.stderr, /signature state: tampered/);
  assert.equal(fs.readFileSync(path.join(dest, 'manifest.json.sig'), 'utf8'), before, 'nothing was re-signed');
  // An older manifest edited by hand is tampered, not a rollback to accept.
  putBack(dest, older);
  fs.appendFileSync(cc.manifestPath(dest), ' ');
  assert.equal(runCliKey(key, '--accept-rollback', '--dest', dest).status, 2);
  for (const extra of ['--rekey', '--dry-run', '--force', '--verify']) {
    assert.throws(() => cc.parseArgs(['--accept-rollback', extra]), /does not go with --accept-rollback/);
  }
  cc.parseArgs(['--accept-rollback', '--dest', 'x', '--json']);
  // With index and signature both gone: a new empty index, numbered past the record.
  fs.rmSync(cc.manifestPath(dest));
  fs.rmSync(path.join(dest, 'manifest.json.sig'));
  const gone = JSON.parse(runCliKey(key, '--accept-rollback', '--dest', dest, '--json').stdout);
  assert.deepEqual([gone.was, gone.seq], ['missing', 3]);
  assert.equal(runCliKey(key, '--json', '--source', src, '--dest', dest).status, 0, 'and runs go on');
});

test('CB2: what is left on the volume decides the verdict the same way in --verify, --audit and a run', () => {
  // manifest, signature, mirrors: kept (1) or gone (0), after two saves.
  const want = { '111': 'verified', '110': 'verified', '101': 'unsigned', '100': 'unsigned',
    '011': 'orphan-signature', '010': 'orphan-signature', '001': 'rolled-back', '000': 'rolled-back' };
  for (const [shape, state] of Object.entries(want)) {
    const { src, dest, key } = twoSaves();
    if (shape[0] === '0') fs.rmSync(cc.manifestPath(dest));
    if (shape[1] === '0') fs.rmSync(path.join(dest, 'manifest.json.sig'));
    if (shape[2] === '0') for (const d of ['-repo-a', '-repo-b']) fs.rmSync(path.join(dest, d), { recursive: true });
    const v = runCliKey(key, '--verify', '--dest', dest, '--json');
    assert.equal(JSON.parse(v.stdout).signature.state, state, `verify ${shape}`);
    assert.equal(v.status, shape === '111' ? 0 : 1, `verify ${shape}`);
    const a = runCliKey(key, '--audit', '--source', src, '--dest', dest, '--json');
    assert.equal(JSON.parse(a.stdout).signature.state, state, `audit ${shape}`);
    assert.equal(a.status, state === 'verified' ? 0 : 1, `audit ${shape}`);
    const r = runCliKey(key, '--json', '--source', src, '--dest', dest);
    if (state === 'verified') assert.notEqual(r.status, 2, `run ${shape}`);
    else assert.deepEqual([r.status, JSON.parse(r.stdout).state], [2, state], `run ${shape}`);
    if (state === 'orphan-signature') {
      assert.match(runCliKey(key, '--verify', '--dest', dest).stdout, /GONE while its signature is still there/);
    }
  }
});

test('HD1: same save number over a different index, an unnumbered signature, and a vanished index are all rollbacks', () => {
  // Different index at the same number: a second machine's fork.
  let t = twoSaves();
  const mf = cc.loadManifest(t.dest);
  const key = cc.loadKey(t.key);
  const bytes = Buffer.from(cc.manifestText ? cc.manifestText({}) : '{}\n');
  fs.writeFileSync(cc.manifestPath(t.dest), bytes);
  cc.signManifest(t.dest, key, bytes, 2);
  assert.ok(Object.keys(mf).length > 0);
  let sig = JSON.parse(runCliKey(t.key, '--verify', '--dest', t.dest, '--json').stdout).signature;
  assert.equal(sig.state, 'rolled-back');
  assert.equal(sig.why, 'differs');
  // A pair signed without a number (from before this check) is behind a record that has one.
  t = twoSaves();
  cc.signManifest(t.dest, cc.loadKey(t.key), fs.readFileSync(cc.manifestPath(t.dest)));
  sig = JSON.parse(runCliKey(t.key, '--verify', '--dest', t.dest, '--json').stdout).signature;
  assert.equal(sig.state, 'rolled-back');
  assert.equal(sig.why, 'unnumbered');
  // A hand-raised number does not pass: its MAC does not match.
  t = twoSaves();
  putBack(t.dest, t.older);
  const forged = { ...sigOf(t.dest), seq: 50 };
  fs.writeFileSync(path.join(t.dest, 'manifest.json.sig'), JSON.stringify(forged));
  sig = JSON.parse(runCliKey(t.key, '--verify', '--dest', t.dest, '--json').stdout).signature;
  assert.equal(sig.state, 'rolled-back', 'a forged save number is never believed');
  // Index and signature both removed, though this machine saved one.
  t = twoSaves();
  fs.rmSync(cc.manifestPath(t.dest));
  fs.rmSync(path.join(t.dest, 'manifest.json.sig'));
  sig = JSON.parse(runCliKey(t.key, '--verify', '--dest', t.dest, '--json').stdout).signature;
  assert.equal(sig.state, 'rolled-back');
  assert.equal(sig.why, 'missing');
  const r = runCliKey(t.key, '--json', '--source', t.src, '--dest', t.dest);
  assert.equal(r.status, 2, 'a run does not quietly start a new archive over an erased index');
  assert.equal(fs.existsSync(cc.manifestPath(t.dest)), false);
});

test('HD1: a volume AHEAD of the record, no record, a damaged record and a legacy archive are not rollbacks', () => {
  // Ahead: the record is older than the volume (another machine saved, or this one died first).
  let t = twoSaves();
  const key = cc.loadKey(t.key);
  cc.writeLastSaved(t.key, t.dest, key, 1, t.older.m);
  assert.equal(runCliKey(t.key, '--verify', '--dest', t.dest).status, 0);
  assert.equal(runCliKey(t.key, '--json', '--source', t.src, '--dest', t.dest).status, 0);
  assert.equal(cc.readLastSaved(t.key, t.dest, key).seq, 2, 'the record catches up to the volume');
  // No record (a new machine, or an archive from before this check): adopted, never refused.
  t = twoSaves();
  for (const f of cc.lastSavedPaths(t.key, t.dest)) fs.rmSync(f);
  assert.equal(runCliKey(t.key, '--verify', '--dest', t.dest).status, 0);
  assert.equal(runCliKey(t.key, '--json', '--source', t.src, '--dest', t.dest).status, 0);
  assert.equal(cc.readLastSaved(t.key, t.dest, cc.loadKey(t.key)).seq, 2, 'and a record is started again from the verified volume');
  // A damaged record cannot be checked, so it is replaced rather than blocking runs for ever.
  t = twoSaves();
  for (const f of cc.lastSavedPaths(t.key, t.dest)) fs.writeFileSync(f, '{"seq": 9, "sha256": "x", "at": "x", "mac": "00"}\n');
  assert.equal(runCliKey(t.key, '--verify', '--dest', t.dest).status, 0);
  assert.equal(runCliKey(t.key, '--json', '--source', t.src, '--dest', t.dest).status, 0);
  assert.equal(cc.readLastSaved(t.key, t.dest, cc.loadKey(t.key)).seq, 2);
  // A legacy archive (signed, no number, no record) migrates by an ordinary run.
  const { src, dest } = makeTree();
  const lk = freshKeyFile();
  assert.equal(runCliKey(lk, '--json', '--source', src, '--dest', dest).status, 0);
  cc.signManifest(dest, cc.loadKey(lk), fs.readFileSync(cc.manifestPath(dest)));
  for (const f of cc.lastSavedPaths(lk, dest)) fs.rmSync(f);
  assert.equal(runCliKey(lk, '--verify', '--dest', dest).status, 0);
  assert.equal(runCliKey(lk, '--json', '--source', src, '--dest', dest).status, 0);
  assert.equal(runCliKey(lk, '--verify', '--dest', dest).status, 0);
});

test('CB1: a rollback behind a re-pointed destination (folder renamed, link left at the old name) is still a rollback', () => {
  const { src, dest, key, older } = twoSaves();
  // Working only inside the volume: rename the archive folder, put the older pair back
  // in it, erase the later session's mirror, and leave a link at the old name.
  const moved = `${dest}-moved`;
  fs.renameSync(dest, moved);
  putBack(moved, older);
  fs.rmSync(path.join(moved, '-repo-b', 'uuid3.jsonl.gz'));
  fs.symlinkSync(moved, dest);
  assert.notEqual(fs.realpathSync(dest), path.resolve(dest), 'the named path now resolves elsewhere');
  const v = runCliKey(key, '--verify', '--dest', dest, '--json');
  assert.equal(v.status, 1, 'a re-pointed rollback is not verified');
  const sig = JSON.parse(v.stdout).signature;
  assert.equal(sig.state, 'rolled-back');
  assert.equal(sig.why, 'older');
  const a = runCliKey(key, '--audit', '--source', src, '--dest', dest, '--json');
  assert.equal(a.status, 1);
  assert.equal(JSON.parse(a.stdout).signature.state, 'rolled-back');
  const r = runCliKey(key, '--json', '--source', src, '--dest', dest);
  assert.equal(r.status, 2, 'an ordinary run refuses it, and starts no second record');
  assert.equal(JSON.parse(r.stdout).state, 'rolled-back');
  assert.deepEqual(fs.readFileSync(cc.manifestPath(moved)), older.m, 'nothing re-signed or rewritten');
});

test('CB1: one save keeps the record under both the named and the resolved destination, and two spellings share it', () => {
  const { src, dest } = makeTree();
  const key = freshKeyFile();
  const link = `${dest}-link`;
  fs.mkdirSync(dest, { recursive: true });
  fs.symlinkSync(dest, link);
  assert.equal(runCliKey(key, '--json', '--source', src, '--dest', link).status, 0);
  const paths = cc.lastSavedPaths(key, link);
  assert.equal(paths.length, 2, 'a linked spelling has two keys');
  for (const f of paths) assert.equal(fs.statSync(f).mode & 0o777, 0o600);
  // The direct spelling reads the same record through its resolved key.
  assert.equal(cc.readLastSaved(key, dest, cc.loadKey(key)).seq, 1);
  // A good record under either key is enough: the higher save number is believed.
  fs.rmSync(paths[0]);
  assert.equal(cc.readLastSaved(key, link, cc.loadKey(key)).seq, 1);
});

test('HD1: a new archive at a new path is unaffected by another archive\'s record', () => {
  const t = twoSaves();
  const { src, dest: other } = makeTree();
  assert.equal(runCliKey(t.key, '--json', '--source', src, '--dest', other).status, 0);
  assert.equal(sigOf(other).seq, 1);
});

test('HD3: --rekey checks the index under the old key first and refuses one that does not verify; nothing is minted or changed', () => {
  const { src, dest } = makeTree();
  const key = freshKeyFile();
  runCliKey(key, '--json', '--source', src, '--dest', dest);
  // A manifest edited by one byte (tampered).
  const mp = cc.manifestPath(dest);
  fs.writeFileSync(mp, fs.readFileSync(mp, 'utf8').replace('"sha256": "', '"sha256": "0'));
  const keyBefore = fs.readFileSync(key, 'utf8');
  const sigBefore = fs.readFileSync(path.join(dest, 'manifest.json.sig'));
  const r = runCliKey(key, '--rekey', '--dest', dest, '--json');
  assert.equal(r.status, 2);
  const j = JSON.parse(r.stdout);
  assert.equal(j.code, 'EUNTRUSTED');
  assert.equal(j.state, 'tampered');
  assert.match(j.error, /--accept-unverified/);
  assert.equal(fs.readFileSync(key, 'utf8'), keyBefore, 'the key was not rolled');
  assert.deepEqual(fs.readFileSync(path.join(dest, 'manifest.json.sig')), sigBefore, 'the index was not re-signed');
  assert.equal(runCliKey(key, '--verify', '--dest', dest, '--json').status, 1, 'the evidence is still there');
  // With the word, it clears, names what it cleared, and says so in both report shapes.
  const human = runCliKey(key, '--rekey', '--accept-unverified', '--dest', dest);
  assert.equal(human.status, 0);
  assert.match(human.stdout, /NOT verified before this: its state was tampered/);
  const key2 = freshKeyFile();
  const d2 = makeTree();
  runCliKey(key2, '--json', '--source', d2.src, '--dest', d2.dest);
  fs.writeFileSync(cc.manifestPath(d2.dest), fs.readFileSync(cc.manifestPath(d2.dest), 'utf8').replace('"sha256": "', '"sha256": "0'));
  const jj = JSON.parse(runCliKey(key2, '--rekey', '--accept-unverified', '--dest', d2.dest, '--json').stdout);
  assert.equal(jj.previousState, 'tampered');
  assert.equal(jj.clearedUnverified, true);
});

test('HD3: --rekey with the old key gone (unverifiable) refuses too, and a verified index rolls as before, saying it verified', () => {
  const { src, dest } = makeTree();
  const key = freshKeyFile();
  runCliKey(key, '--json', '--source', src, '--dest', dest);
  const okRoll = runCliKey(key, '--rekey', '--dest', dest);
  assert.equal(okRoll.status, 0);
  assert.match(okRoll.stdout, /verified under the old key before it was re-signed/);
  fs.rmSync(key);                                           // a lost key: the index cannot be checked
  const r = runCliKey(key, '--rekey', '--dest', dest, '--json');
  assert.equal(r.status, 2);
  assert.equal(JSON.parse(r.stdout).state, 'no-key');
  assert.equal(fs.existsSync(key), false, 'no key was minted over an index nobody checked');
  assert.equal(runCliKey(key, '--rekey', '--accept-unverified', '--dest', dest).status, 0);
});

test('HD2: with two archives under one key, a roll for one leaves the other signed by the old key, and no roll brings both across', () => {
  const a = makeTree();
  const b = makeTree();
  const key = freshKeyFile();
  runCliKey(key, '--json', '--source', a.src, '--dest', a.dest);
  runCliKey(key, '--json', '--source', b.src, '--dest', b.dest);
  assert.equal(runCliKey(key, '--verify', '--dest', b.dest).status, 0, 'verify first, as the page says');
  assert.equal(runCliKey(key, '--rekey', '--dest', a.dest).status, 0);
  const vb = JSON.parse(runCliKey(key, '--verify', '--dest', b.dest, '--json').stdout);
  assert.equal(vb.signature.state, 'key-mismatch');
  assert.equal(runCliKey(key, '--rekey', '--dest', b.dest).status, 2, 'an unflagged second roll is refused, not laundered');
  assert.equal(runCliKey(key, '--rekey', '--accept-unverified', '--dest', b.dest).status, 0);
  assert.equal(runCliKey(key, '--verify', '--dest', b.dest).status, 0);
  assert.equal(runCliKey(key, '--verify', '--dest', a.dest).status, 1, 'the first archive is now the one left behind');
  assert.match(fs.readFileSync(path.join(__dirname, 'man', 'ccarchive.1'), 'utf8'), /No sequence/,
    'the page says so (HD2: named in SIGNING, Rotation)');
});

test('HD1: --accept-unverified is a known option, and the man page and --help say what the rollback check does', () => {
  assert.doesNotThrow(() => cc.parseArgs(['--rekey', '--accept-unverified']));
  const man = fs.readFileSync(path.join(__dirname, 'man', 'ccarchive.1'), 'utf8');
  assert.match(man, /rolled\\-back/);
  assert.match(man, /ccarchive\\-state\/<id>\.last/);
  assert.match(cc.rollbackSentence({ why: 'older', localSeq: 5, volumeSeq: 3, savedAt: '2026-11-09T00:00:00Z' }), /sync fault/);
});
