/*
 * ccmail tests — node:test/node:assert, no npm.
 *
 * What is tested here is everything that does not need Google: the MIME part
 * walk, the selector grammar, filename safety, the git-work-tree guard, and the
 * Office extractors. The network surface (token refresh, the two Gmail calls)
 * is deliberately not mocked — a mock of an API this thin proves only that the
 * mock was written to match the code, and the real proof is a live run, which
 * the man page's own EXAMPLES are.
 *
 * The Office extractors get real containers: the helper below writes a genuine
 * ZIP (stored, uncompressed) so `unzip` reads the fixture exactly as it reads a
 * file that came off a mail server. A fixture that only satisfied our own
 * parser would prove nothing about the format.
 */
'use strict';

const test = require('node:test');
const assert = require('node:assert');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { spawnSync } = require('node:child_process');

const cc = require('./ccmail');

const HAVE_UNZIP = spawnSync('unzip', ['-v']).status === 0;

const { makeZip } = require('./fixtures/makezip.js');

function tmpdir() {
  return fs.mkdtempSync(path.join(os.tmpdir(), 'ccmail-test-'));
}

// --- the MIME part walk ------------------------------------------------------

const MESSAGE = {
  payload: {
    mimeType: 'multipart/mixed',
    headers: [
      { name: 'Subject', value: 'Machinery valuations' },
      { name: 'From', value: 'a sender' },
    ],
    parts: [
      { partId: '0', mimeType: 'text/plain', filename: '', body: { size: 400, data: 'aGk=' } },
      { partId: '1', mimeType: 'text/html', filename: '', body: { size: 900, data: 'aGk=' } },
      { partId: '2', mimeType: 'application/pdf', filename: 'Dozer Valuation.pdf', body: { size: 120000, attachmentId: 'A1' } },
      { partId: '3', mimeType: 'image/jpeg', filename: '', body: { size: 4000, attachmentId: 'A2' } },
    ],
  },
};

test('attachmentsOf keeps files and drops the message body', () => {
  const got = cc.attachmentsOf(MESSAGE);
  assert.equal(got.length, 2);
  assert.equal(got[0].filename, 'Dozer Valuation.pdf');
  assert.equal(got[0].attachmentId, 'A1');
});

test('attachmentsOf keeps an unnamed inline image rather than dropping it', () => {
  const got = cc.attachmentsOf(MESSAGE);
  const unnamed = got.find((a) => a.filename === null);
  assert.ok(unnamed, 'the unnamed image/jpeg part should survive');
  assert.equal(unnamed.attachmentId, 'A2');
});

test('attachmentsOf descends into nested multiparts', () => {
  const nested = {
    payload: {
      mimeType: 'multipart/mixed',
      parts: [{
        mimeType: 'multipart/alternative',
        parts: [
          { mimeType: 'text/plain', filename: '', body: { size: 1 } },
          { mimeType: 'application/pdf', filename: 'deep.pdf', body: { size: 2, attachmentId: 'D' } },
        ],
      }],
    },
  };
  const got = cc.attachmentsOf(nested);
  assert.deepEqual(got.map((a) => a.filename), ['deep.pdf']);
});

test('header reads case-insensitively and misses cleanly', () => {
  assert.equal(cc.header(MESSAGE, 'subject'), 'Machinery valuations');
  assert.equal(cc.header(MESSAGE, 'Reply-To'), '');
});

// --- the selector grammar ----------------------------------------------------

const ITEMS = [
  { filename: 'Dozer Valuation.pdf' },
  { filename: 'Hino Valuation.pdf' },
  { filename: 'notes.txt' },
  { filename: null },
];

test('select defaults to everything', () => {
  assert.equal(cc.select(ITEMS, 'all').length, 4);
  assert.equal(cc.select(ITEMS, null).length, 4);
});

test('select takes a 1-based index', () => {
  assert.deepEqual(cc.select(ITEMS, '2').map((a) => a.filename), ['Hino Valuation.pdf']);
});

test('select matches a substring case-blind', () => {
  assert.deepEqual(cc.select(ITEMS, 'hino').map((a) => a.filename), ['Hino Valuation.pdf']);
  assert.equal(cc.select(ITEMS, 'valuation').length, 2);
});

test('select globs on the filename', () => {
  assert.deepEqual(cc.select(ITEMS, '*.txt').map((a) => a.filename), ['notes.txt']);
});

test('select mixes forms and never repeats a hit', () => {
  const got = cc.select(ITEMS, '1,dozer,notes');
  assert.deepEqual(got.map((a) => a.filename), ['Dozer Valuation.pdf', 'notes.txt']);
});

test('select returns nothing rather than guessing on a miss', () => {
  assert.equal(cc.select(ITEMS, 'invoice').length, 0);
});

// --- filename safety ---------------------------------------------------------

test('safeName strips path separators so an attachment cannot escape its dir', () => {
  // Separators become underscores, and the leading dots go too — so the result
  // is neither a traversal nor a hidden file the operator would not see in ls.
  const got = cc.safeName('../../etc/passwd', 0, 'text/plain');
  assert.equal(got, '_.._etc_passwd');
  assert.ok(!got.includes('/'));
  assert.ok(!got.startsWith('.'));
  assert.ok(!cc.safeName('a/b/c.pdf', 0, 'application/pdf').includes('/'));
  assert.ok(!cc.safeName('..\\..\\win.ini', 0, 'text/plain').includes('\\'));
});

test('safeName invents a name when the sender left none', () => {
  assert.equal(cc.safeName(null, 2, 'application/pdf'), 'attachment-3.pdf');
  assert.equal(cc.safeName('', 0, 'image/jpeg'), 'attachment-1.jpg');
  assert.equal(cc.safeName('', 0, 'application/x-weird'), 'attachment-1.bin');
});

test('safeName truncates a very long name but keeps its extension', () => {
  const long = 'x'.repeat(400) + '.pdf';
  const got = cc.safeName(long, 0, 'application/pdf');
  assert.ok(got.length <= 180);
  assert.ok(got.endsWith('.pdf'));
});

// --- the repo guard ----------------------------------------------------------

test('insideGitWorkTree finds the enclosing repo, and nothing outside one', () => {
  const root = tmpdir();
  const deep = path.join(root, 'a', 'b');
  fs.mkdirSync(deep, { recursive: true });
  assert.equal(cc.insideGitWorkTree(deep), null);
  fs.mkdirSync(path.join(root, '.git'));
  // Compared with the resolved root: on macOS the temp dir is itself reached
  // through a symlink, and the guard answers in resolved terms.
  assert.equal(cc.insideGitWorkTree(deep), fs.realpathSync(root));
});

test('insideGitWorkTree resolves symlinks, so a --dest reached through one is caught', () => {
  // Review CC5b: the guard compared the string it was given, so a link outside
  // the repo that points into it walked straight past.
  const base = tmpdir();
  const repo = path.join(base, 'repo');
  fs.mkdirSync(path.join(repo, '.git'), { recursive: true });
  fs.mkdirSync(path.join(repo, 'inner'));
  const link = path.join(base, 'innocent-looking');
  fs.symlinkSync(path.join(repo, 'inner'), link);
  assert.equal(cc.insideGitWorkTree(link), fs.realpathSync(repo));
  // A not-yet-created child of the link resolves through it too.
  assert.equal(cc.insideGitWorkTree(path.join(link, 'new', 'deeper')), fs.realpathSync(repo));
});

// --- XML text recovery -------------------------------------------------------

test('xmlText turns block tags into line breaks before stripping the rest', () => {
  const xml = '<w:p><w:r><w:t>one</w:t></w:r></w:p><w:p><w:r><w:t>two</w:t></w:r></w:p>';
  assert.equal(cc.xmlText(xml, ['w:p']), 'one\ntwo');
});

test('xmlText decodes entities, and ampersand last so it cannot double-decode', () => {
  assert.equal(cc.xmlText('<t>a &amp;lt; b</t>', []), 'a &lt; b');
  assert.equal(cc.xmlText('<t>Tom &amp; Jerry &quot;x&quot;</t>', []), 'Tom & Jerry "x"');
});

// --- Office extraction, against real ZIP containers --------------------------

test('extractOffice reads a .docx body', { skip: !HAVE_UNZIP && 'unzip not on PATH' }, () => {
  const f = makeZip(path.join(tmpdir(), 'letter.docx'), {
    '[Content_Types].xml': '<Types/>',
    'word/document.xml':
      '<w:document><w:body>' +
      '<w:p><w:r><w:t>Dear Ryan</w:t></w:r></w:p>' +
      '<w:p><w:r><w:t>The valuation is $68,400.</w:t></w:r></w:p>' +
      '</w:body></w:document>',
  });
  const r = cc.extractOffice(f, 'docx');
  assert.ok(r.ok, r.why);
  assert.match(r.text, /Dear Ryan/);
  assert.match(r.text, /\$68,400\./);
  assert.equal(r.text.split('\n').filter(Boolean).length, 2);
});

test('extractOffice reads .xlsx cells through the shared string table', { skip: !HAVE_UNZIP && 'unzip not on PATH' }, () => {
  const f = makeZip(path.join(tmpdir(), 'book.xlsx'), {
    'xl/workbook.xml': '<workbook><sheets><sheet name="Valuations" sheetId="1"/></sheets></workbook>',
    'xl/sharedStrings.xml':
      '<sst><si><t>Item</t></si><si><t>Value</t></si><si><t>Dual Dozer</t></si></sst>',
    'xl/worksheets/sheet1.xml':
      '<worksheet><sheetData>' +
      '<row r="1"><c r="A1" t="s"><v>0</v></c><c r="B1" t="s"><v>1</v></c></row>' +
      '<row r="2"><c r="A2" t="s"><v>2</v></c><c r="B2"><v>28500</v></c></row>' +
      '</sheetData></worksheet>',
  });
  const r = cc.extractOffice(f, 'xlsx');
  assert.ok(r.ok, r.why);
  assert.match(r.text, /--- sheet: Valuations ---/);
  assert.match(r.text, /Item\tValue/);
  assert.match(r.text, /Dual Dozer\t28500/);
});

test('extractOffice reads .pptx slides in numeric, not lexical, order', { skip: !HAVE_UNZIP && 'unzip not on PATH' }, () => {
  const slide = (s) => `<p:sld><p:cSld><a:p><a:r><a:t>${s}</a:t></a:r></a:p></p:cSld></p:sld>`;
  const entries = { 'ppt/slides/slide1.xml': slide('first'), 'ppt/slides/slide2.xml': slide('second') };
  for (let i = 3; i <= 11; i++) entries[`ppt/slides/slide${i}.xml`] = slide(`n${i}`);
  const f = makeZip(path.join(tmpdir(), 'deck.pptx'), entries);
  const r = cc.extractOffice(f, 'pptx');
  assert.ok(r.ok, r.why);
  assert.ok(r.text.indexOf('first') < r.text.indexOf('second'));
  // slide10 must not sort between slide1 and slide2.
  assert.ok(r.text.indexOf('second') < r.text.indexOf('n10'));
});

test('extractOffice says why rather than returning empty text', { skip: !HAVE_UNZIP && 'unzip not on PATH' }, () => {
  const f = makeZip(path.join(tmpdir(), 'empty.docx'), { 'other.xml': '<x/>' });
  const r = cc.extractOffice(f, 'docx');
  assert.equal(r.ok, false);
  assert.match(r.why, /no readable document body/);
});

test('officeKind reads the MIME type first and the extension second', () => {
  assert.equal(cc.officeKind('x.bin',
    'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'), 'xlsx');
  assert.equal(cc.officeKind('report.DOCX', 'application/octet-stream'), 'docx');
  assert.equal(cc.officeKind('scan.pdf', 'application/pdf'), null);
});

// --- query building ----------------------------------------------------------

test('buildUrl repeats a list parameter instead of comma-joining it', () => {
  // Gmail wants metadataHeaders=Subject&metadataHeaders=From. A comma-joined
  // single value asks for one header literally named "Subject,From" and comes
  // back with no headers at all rather than an error — a silent empty subject.
  const u = cc.buildUrl('/messages/abc', {
    format: 'metadata',
    metadataHeaders: ['Subject', 'From', 'Date'],
  });
  assert.deepEqual(u.searchParams.getAll('metadataHeaders'), ['Subject', 'From', 'Date']);
  assert.equal(u.searchParams.get('format'), 'metadata');
  assert.ok(!u.search.includes('Subject%2CFrom'));
});

test('buildUrl drops absent parameters rather than sending empty ones', () => {
  const u = cc.buildUrl('/messages', { q: 'has:attachment', maxResults: undefined, pageToken: null });
  assert.equal(u.searchParams.get('q'), 'has:attachment');
  assert.equal(u.searchParams.has('maxResults'), false);
  assert.equal(u.searchParams.has('pageToken'), false);
});

test('buildUrl escapes a query rather than splicing it into the URL', () => {
  const u = cc.buildUrl('/messages', { q: 'from:a b OR subject:"x&y"' });
  assert.equal(u.searchParams.get('q'), 'from:a b OR subject:"x&y"');
});

// --- formatting --------------------------------------------------------------

test('human keeps whole bytes exact and scales the rest', () => {
  assert.equal(cc.human(0), '0 B');
  assert.equal(cc.human(512), '512 B');
  assert.equal(cc.human(2048), '2.0 KB');
  assert.equal(cc.human(2 * 1024 * 1024), '2.0 MB');
});

// --- config and route selection ----------------------------------------------

test('loadConfig tolerates a missing file and a malformed one', () => {
  const dir = tmpdir();
  const missing = path.join(dir, 'nope.json');
  process.env.CCMAIL_CONFIG = missing;
  assert.deepEqual(cc.loadConfig(), {});

  const bad = path.join(dir, 'bad.json');
  fs.writeFileSync(bad, '{not json');
  process.env.CCMAIL_CONFIG = bad;
  // Malformed config must not be fatal: it would otherwise take away a working
  // fallback route over a typo in an optional file.
  assert.deepEqual(cc.loadConfig(), {});

  const good = path.join(dir, 'good.json');
  fs.writeFileSync(good, JSON.stringify({ delegate: { serviceAccount: 'a', subject: 'b' } }));
  process.env.CCMAIL_CONFIG = good;
  assert.equal(cc.loadConfig().delegate.subject, 'b');
  delete process.env.CCMAIL_CONFIG;
});

test('delegationConfigured needs both the service account and the subject', () => {
  assert.equal(cc.delegationConfigured({}), false);
  assert.equal(cc.delegationConfigured({ delegate: { serviceAccount: 'test-service-account' } }), false);
  assert.equal(cc.delegationConfigured({ delegate: { subject: 'test-mailbox' } }), false);
  assert.equal(cc.delegationConfigured({ delegate: { serviceAccount: 'test-service-account', subject: 'test-mailbox' } }), true);
});

test('an empty keychain never sends a delegation operator to --auth', () => {
  const d = cc.keychainAbsentDetail(true, true);
  assert.doesNotMatch(d, /--auth/);
  assert.match(d, /not needed/);
});

test('an empty keychain still offers --auth where there is no delegation', () => {
  assert.match(cc.keychainAbsentDetail(false, true), /fix: ccmail --auth/);
  assert.equal(cc.keychainAbsentDetail(false, false), 'unavailable off macOS');
  assert.equal(cc.keychainAbsentDetail(true, false), 'unavailable off macOS');
});

// A scratch home with delegation configured and a stand-in for the cloud CLI, so no
// test can run the machine's own. The stand-in logs each call and does what `gcloud`
// says; nothing of the caller's environment that a real CLI would read is passed on,
// and the network is a preloaded stand-in too: `google` answers each request in turn
// ({ status, body }), and one past the end fails as a dead network does.
function delegatedHome({ gcloud = 'exit 1', google = [], ...extra } = {}) {
  const home = fs.realpathSync(tmpdir());
  const cfg = path.join(home, 'ccmail.json');
  fs.writeFileSync(cfg, JSON.stringify({ delegate: { serviceAccount: 'test-service-account', subject: 'test-mailbox' } }));
  const bin = path.join(home, 'stub-gcloud');
  const calls = path.join(home, 'calls');
  fs.writeFileSync(bin, `#!/bin/sh\necho "$@" >> '${calls}'\n${gcloud}\n`, { mode: 0o755 });
  const net = path.join(home, 'net.js');
  fs.writeFileSync(net, `const answers = ${JSON.stringify(google)};
    require('node:https').request = (opts, cb) => {
      const { EventEmitter } = require('node:events');
      const req = new EventEmitter();
      Object.assign(req, { setTimeout() {}, write() {}, destroy() {}, end() {
        const a = answers.shift();
        if (!a) return process.nextTick(() => req.emit('error', new Error('getaddrinfo ENOTFOUND ' + opts.hostname)));
        const res = Object.assign(new EventEmitter(), { statusCode: a.status });
        cb(res); res.emit('data', Buffer.from(JSON.stringify(a.body))); res.emit('end');
      } });
      return req;
    };`);
  const env = cleanEnv(home, { CCMAIL_CONFIG: cfg, CCMAIL_GCLOUD: bin, ...extra });
  for (const k of Object.keys(env)) if (k.startsWith('CLOUDSDK_')) delete env[k];
  return {
    run: (...args) => spawnSync(process.execPath, ['-r', net, TOOL, ...args], { encoding: 'utf8', input: '', env }),
    calls: () => (fs.existsSync(calls) ? fs.readFileSync(calls, 'utf8').trim().split('\n') : []),
  };
}
const TOKEN = 'echo invented-token';
const LAPSED = 'echo "Reauthentication required" >&2; exit 1';

test('--auth with delegation configured asks for nothing, and names the fix for what went wrong', () => {
  const refused = { status: 403, body: { error: { message: 'Permission denied' } } };
  const signed = { status: 200, body: { signedJwt: 'invented' } };
  const rows = [
    ['a lapsed login', { gcloud: LAPSED }, /login has lapsed/, /^ {2}gcloud auth login$/m],
    ['a CLI that crashes', { gcloud: 'echo boom >&2; exit 3' }, /gcloud failed: boom/, /check that .*stub-gcloud runs/],
    ['a named CLI that is not there', { CCMAIL_GCLOUD: '/nonexistent/gcloud' }, /CCMAIL_GCLOUD names \/nonexistent\/gcloud, which does not exist/, /correct CCMAIL_GCLOUD/],
    ['a refused signature', { gcloud: TOKEN, google: [refused] }, /could not sign .*Permission denied/, /delegate\.serviceAccount .*Token Creator/],
    ['a token Google does not take', { gcloud: TOKEN, google: [{ status: 401, body: {} }] }, /could not sign/, /^ {2}gcloud auth login$/m],
    ['an identity not registered', { gcloud: TOKEN, google: [signed, { status: 401, body: { error: 'unauthorized_client' } }] }, /not registered/, /Admin console/],
    ['a wrong mailbox', { gcloud: TOKEN, google: [signed, { status: 400, body: { error: 'invalid_grant' } }] }, /exchange failed: invalid_grant/, /delegate\.subject/],
    ['no network', { gcloud: TOKEN }, /Google could not be reached \(getaddrinfo/, /check the network/],
  ];
  for (const [name, opts, why, fix] of rows) {
    const home = delegatedHome(opts);
    const r = home.run('--auth');
    assert.equal(r.status, 1, name);
    assert.match(r.stderr, why, name);
    assert.match(r.stderr, fix, name);
    // Only a login that lapsed is repaired by logging in.
    assert.equal(/gcloud auth login/.test(r.stderr), String(fix).includes('gcloud auth login'), name);
    assert.doesNotMatch(r.stdout + r.stderr, /Client ID/, name);
    // --status gives the same reason and the same remedy, and does not crash.
    const s = home.run('--status');
    assert.equal(s.status, 1, name);
    assert.match(s.stdout, why, name);
    assert.match(s.stdout, new RegExp(fix.source.replace(/^\^ \{2\}|\$$/g, '')), name);
  }
});

test('a named CLI that is missing is never replaced by another copy', () => {
  const home = delegatedHome({ CCMAIL_GCLOUD: '/nonexistent/gcloud' });
  // One at a usual place, which the old order fell through to.
  assert.match(home.run('--status').stdout, /which does not exist/);
  assert.deepEqual(home.calls(), []);
});

test('--auth --fallback skips the delegation check; without --auth it is refused', () => {
  const home = delegatedHome({ gcloud: LAPSED });
  const r = home.run('--auth', '--fallback');
  assert.equal(r.status, 1);
  assert.match(r.stderr, /--auth needs a terminal/);
  assert.deepEqual(home.calls(), [], 'the cloud CLI was not asked');
  for (const args of [['--fallback'], ['--status', '--fallback'], ['0123456789abcdef', '--fallback']]) {
    const bad = home.run(...args);
    assert.equal(bad.status, 1, args.join(' '));
    assert.match(bad.stderr, /--fallback only goes with --auth/);
    assert.equal(bad.stdout, '');
  }
  assert.deepEqual(home.calls(), []);
});

test('--status --json: `optional` is on every route, and the empty fallback is drawn as such', () => {
  const home = delegatedHome({ gcloud: LAPSED });
  const j = JSON.parse(home.run('--status', '--json').stdout);
  assert.deepEqual(j.routes.map((r) => [r.route, r.live, typeof r.optional]),
    [['delegation', false, 'boolean'], ['keychain', false, 'boolean']]);
  assert.equal(j.routes[0].optional, false);
  if (process.platform === 'darwin') return;       // `security` is off PATH here: a read error, not an empty store
  assert.equal(j.routes[1].optional, true);
  assert.match(home.run('--status').stdout, /➖ keychain/);
});

test('--status on a Mac with nothing in the Keychain draws the fallback as optional', { skip: process.platform !== 'darwin' }, () => {
  const bin = tmpdir();
  fs.writeFileSync(path.join(bin, 'security'), '#!/bin/sh\nexit 44\n', { mode: 0o755 });
  const home = delegatedHome({ gcloud: LAPSED, PATH: bin });
  assert.equal(JSON.parse(home.run('--status', '--json').stdout).routes[1].optional, true);
  assert.match(home.run('--status').stdout, /➖ keychain/);
});

test('when both routes fail for want of a network, both are named', () => {
  const bin = tmpdir();
  fs.writeFileSync(path.join(bin, 'security'),
    `#!/bin/sh\necho '{"account":"test-mailbox","client_id":"i","client_secret":"s","refresh_token":"r"}'\n`, { mode: 0o755 });
  const r = delegatedHome({ gcloud: TOKEN, PATH: bin }).run('0123456789abcdef');
  assert.equal(r.status, 1);
  assert.match(r.stderr, /no way in to the mailbox/);
  assert.match(r.stderr, /delegation — Google could not be reached/);
  assert.match(r.stderr, process.platform === 'darwin' ? /stored grant — Google could not be reached/ : /stored grant — /);
});

test('a man page ships and is well-formed roff', () => {
  assert.match(manPage(), /^\.TH CCMAIL 1 /m);
  for (const sec of ['NAME', 'SYNOPSIS', 'DESCRIPTION', 'OPTIONS', 'EXAMPLES', 'EXIT STATUS', 'SEE ALSO']) {
    assert.match(manPage(), new RegExp(`^\\.SH ${sec}`, 'm'), `a ${sec} section`);
  }
});

test('drift guard: every flag --help prints is in the SYNOPSIS and has its own OPTIONS entry', () => {
  const help = spawnSync(process.execPath, [TOOL, '--help'], { encoding: 'utf8', env: cleanEnv(tmpdir()) }).stdout;
  const flags = [...new Set(help.match(/--[a-z][\w-]*/g))];
  assert.ok(flags.length >= 11, `expected a real flag list, got ${flags.length}`);
  const section = (name) => manPage().replace(/\\-/g, '-').split(/^\.SH /m).find((s) => s.startsWith(name));
  const entries = section('OPTIONS').split(/^\.TP\n/m).slice(1).map((e) => e.split('\n')[0]);
  for (const flag of flags) {
    const word = new RegExp(`${flag}(?![\\w-])`);
    assert.match(section('SYNOPSIS'), word, `${flag} in SYNOPSIS`);
    assert.ok(entries.some((e) => word.test(e)), `${flag} has an OPTIONS entry`);
  }
});

const manPage = () => fs.readFileSync(path.join(__dirname, 'man', 'ccmail.1'), 'utf8');

// ===========================================================================
// Review CC2/CC5/CC6/CC7/CC8/CC11 — the cache, the write path, the parser
// ===========================================================================

const DAY = 24 * 60 * 60 * 1000;
const TOOL = path.join(__dirname, 'ccmail');

// Set a path's atime/mtime without following a link, `days` days before now.
function age(p, days) {
  const t = new Date(Date.now() - days * DAY);
  fs.lutimesSync(p, t, t);
}

// A message folder in a cache root, with one file, at the given modes and age.
function seedFolder(root, id, { days = 0, dirMode = 0o755, fileMode = 0o644, name = 'a.pdf' } = {}) {
  const dir = path.join(root, id);
  fs.mkdirSync(dir, { recursive: true });
  const f = path.join(dir, name);
  fs.writeFileSync(f, 'mail');
  fs.chmodSync(f, fileMode);
  fs.chmodSync(dir, dirMode);
  age(f, days);
  age(dir, days);
  return { dir, file: f };
}

const mode = (p) => fs.lstatSync(p).mode & 0o777;

// A real Gmail message id is sixteen hex characters, and so is the only folder
// name the sweep will touch (review CCR1). Pads a short tag to that shape.
const id16 = (tag) => tag.padStart(16, '0');

// An environment for spawning the tool with nothing of the developer's own in
// it: a scratch HOME, and neither XDG_CACHE_HOME nor CCMAIL_DEST (review CCR8:
// inheriting either could point a test's sweep at a real cache).
function cleanEnv(home, extra = {}) {
  const env = { ...process.env, HOME: home, PATH: '/nonexistent', CCMAIL_CONFIG: path.join(home, 'none.json'), ...extra };
  delete env.XDG_CACHE_HOME;
  delete env.CCMAIL_DEST;
  return { ...env, ...extra };
}

// A cache root as ccmail itself leaves one: made by it, so it carries the marker
// the sweep looks for. `marked: false` is a directory ccmail did not make.
function cacheRoot({ marked = true } = {}) {
  const root = path.join(fs.realpathSync(tmpdir()), 'ccmail');
  fs.mkdirSync(root, { mode: 0o755 });
  fs.chmodSync(root, 0o755);
  if (marked) fs.writeFileSync(path.join(root, cc.CACHE_MARKER), 'ccmail cache: test\n');
  return root;
}

// --- CC2: private cache ------------------------------------------------------

test('cacheHygiene makes a world-readable cache private, root and contents', () => {
  const root = cacheRoot();
  const a = seedFolder(root, id16('aaaa1111'));
  const rep = cc.cacheHygiene(root);
  assert.equal(mode(root), 0o700);
  assert.equal(mode(a.dir), 0o700);
  assert.equal(mode(a.file), 0o600);
  assert.equal(rep.tightened, 3);
  assert.match(cc.hygieneLine(rep), /made 3 path\(s\) private/);
  // A second run has nothing to do, and says nothing.
  assert.equal(cc.hygieneLine(cc.cacheHygiene(root)), '');
});

test('cacheHygiene deletes message folders older than 30 days and keeps the rest', () => {
  const root = cacheRoot();
  const old = seedFolder(root, id16('dead0001'), { days: 31 });
  const fresh = seedFolder(root, id16('f00d0002'), { days: 29 });
  // A folder whose directory is old but which holds a recently written file is
  // live: a re-fetch renews it.
  const renewed = seedFolder(root, id16('cafe0003'), { days: 40 });
  fs.writeFileSync(path.join(renewed.dir, 'new.pdf'), 'x');
  const rep = cc.cacheHygiene(root);
  assert.deepEqual(rep.removed, [id16('dead0001')]);
  assert.ok(!fs.existsSync(old.dir));
  assert.ok(fs.existsSync(fresh.dir));
  assert.ok(fs.existsSync(renewed.dir));
  assert.match(cc.hygieneLine(rep), /removed 1 message folder\(s\) not written or re-fetched for 30\+ days/);
});

test('cacheHygiene honours an injected clock and window', () => {
  const root = cacheRoot();
  const f = seedFolder(root, id16('beef0004'), { days: 2 });
  assert.deepEqual(cc.cacheHygiene(root, { days: 1 }).removed, [id16('beef0004')]);
  assert.ok(!fs.existsSync(f.dir));
});

// --- the sweep deletes files: every limit on its reach is pinned -------------

test('the sweep never follows a symlink entry out of the cache', () => {
  const root = cacheRoot();
  const outside = tmpdir();
  fs.writeFileSync(path.join(outside, 'precious.txt'), 'keep');
  const link = path.join(root, id16('dead0005'));           // a hex name, old, a link
  fs.symlinkSync(outside, link);
  age(link, 90);
  const rep = cc.cacheHygiene(root);
  assert.ok(fs.existsSync(path.join(outside, 'precious.txt')), 'the target was deleted');
  assert.ok(fs.lstatSync(link).isSymbolicLink(), 'the link itself was removed');
  assert.deepEqual(rep.removed, []);
  assert.match(cc.hygieneLine(rep), new RegExp(`left alone: ${id16('dead0005')} \\(a symlink\\)`));
});

test('deleting an expired folder removes a symlink inside it, not what it points at', () => {
  const root = cacheRoot();
  const outside = tmpdir();
  fs.writeFileSync(path.join(outside, 'precious.txt'), 'keep');
  const old = seedFolder(root, id16('dead0006'), { days: 60 });
  const inner = path.join(old.dir, 'looks-like-an-attachment');
  fs.symlinkSync(outside, inner);
  age(inner, 60);
  age(old.dir, 60);              // adding the link touched the directory
  const rep = cc.cacheHygiene(root);
  assert.deepEqual(rep.removed, [id16('dead0006')]);
  assert.ok(!fs.existsSync(old.dir));
  assert.equal(fs.readFileSync(path.join(outside, 'precious.txt'), 'utf8'), 'keep');
});

test('tightening never chmods through a symlink to something outside the cache', () => {
  const root = cacheRoot();
  const outside = tmpdir();
  const victim = path.join(outside, 'victim.txt');
  fs.writeFileSync(victim, 'x');
  fs.chmodSync(victim, 0o644);
  const a = seedFolder(root, id16('aaaa0007'));
  fs.symlinkSync(victim, path.join(a.dir, 'link'));
  cc.cacheHygiene(root);
  assert.equal(mode(victim), 0o644);
});

test('the sweep only touches message-id folders, never a stray name or a loose file', () => {
  const root = cacheRoot();
  const stray = seedFolder(root, 'Documents', { days: 400 });     // not hex: not ours
  const loose = path.join(root, id16('dead0008'));                      // hex but a file
  fs.writeFileSync(loose, 'x');
  age(loose, 400);
  const traversal = seedFolder(root, 'dead00-09', { days: 400 }); // hex-ish, not hex
  // Hex, but not a sixteen-character Gmail id: an operator's own `2024` or `cafe`
  // is not ours to delete (review CCR1).
  const shortHex = ['2024', '1', 'cafe', 'deadbeef', '0123456789abcde', '0123456789abcdef0'].map(
    (n) => seedFolder(root, n, { days: 400 }));
  const rep = cc.cacheHygiene(root);
  assert.deepEqual(rep.removed, []);
  assert.ok(fs.existsSync(stray.dir) && fs.existsSync(loose) && fs.existsSync(traversal.dir));
  for (const f of shortHex) assert.ok(fs.existsSync(f.dir), `${f.dir} was deleted`);
  assert.equal(mode(shortHex[0].dir), 0o755, 'a name that is not a message id was chmodded');
  // ... and a stray folder keeps its modes: only ccmail's own are tightened.
  assert.equal(mode(stray.dir), 0o755);
});

test('the sweep refuses a cache root that is a symlink, and deletes nothing through it', () => {
  const real = cacheRoot();
  const old = seedFolder(real, id16('dead000a'), { days: 90 });
  const link = path.join(fs.realpathSync(tmpdir()), 'ccmail-link');
  fs.symlinkSync(real, link);
  const rep = cc.cacheHygiene(link);
  assert.match(rep.refused, /symlink/);
  assert.ok(fs.existsSync(old.dir));
  assert.match(cc.hygieneLine(rep), /not tidied/);
});

test('the sweep refuses the home directory and a git work tree as a cache root', () => {
  const home = fs.realpathSync(tmpdir());
  const saved = process.env.HOME;
  process.env.HOME = home;
  try {
    const old = seedFolder(home, id16('dead000b'), { days: 90 });
    assert.match(cc.cacheHygiene(home).refused, /home directory/);
    assert.ok(fs.existsSync(old.dir));
  } finally {
    process.env.HOME = saved;
  }
  const repo = fs.realpathSync(tmpdir());
  fs.mkdirSync(path.join(repo, '.git'));
  const inRepo = path.join(repo, 'cache');
  fs.mkdirSync(inRepo);
  const old2 = seedFolder(inRepo, id16('dead000c'), { days: 90 });
  assert.match(cc.cacheHygiene(inRepo).refused, /git work tree/);
  assert.ok(fs.existsSync(old2.dir));
});

test('a missing cache is not an error and creates nothing', () => {
  const missing = path.join(tmpdir(), 'never-made');
  const rep = cc.cacheHygiene(missing);
  assert.equal(rep.refused, null);
  assert.equal(cc.hygieneLine(rep), '');
  assert.ok(!fs.existsSync(missing));
});

test('every working run tidies the real default cache path, and reports it once', () => {
  // The whole tool, in a scratch HOME: an old folder goes, a loose one is
  // tightened, and the run then stops at the door (no route) with the cache
  // line already printed. PATH is empty so nothing reaches a real Keychain.
  const home = fs.realpathSync(tmpdir());
  const root = path.join(home, '.cache', 'ccmail');
  fs.mkdirSync(root, { recursive: true });
  const old = seedFolder(root, id16('dead000d'), { days: 45 });
  const live = seedFolder(root, id16('f00d000e'), { days: 1 });
  const env = cleanEnv(home);
  const r = spawnSync(process.execPath, [TOOL, id16('f00d000e')], { encoding: 'utf8', env });
  assert.equal(r.status, 1);
  assert.match(r.stderr, /cache {2}made \d+ path\(s\) private; removed 1 message folder/);
  assert.match(r.stderr, /no way in to the mailbox/);
  assert.ok(!fs.existsSync(old.dir));
  assert.equal(mode(live.dir), 0o700);
  assert.equal(mode(live.file), 0o600);
});

// --- CCR1: the sweep runs only in a cache ccmail made itself ------------------

test('CCR1 probe: a CCMAIL_DEST directory is never swept, tightened or marked', () => {
  // The reviewer's probe, as a test. An operator's own folder, set as CCMAIL_DEST,
  // held folders named `2024`, `1`, `cafe`, `deadbeef` and `Invoices`, all 40 days
  // old; `--status` deleted four and made the directory 0700.
  const home = fs.realpathSync(tmpdir());
  const dest = path.join(home, 'operator-downloads');
  fs.mkdirSync(dest, { mode: 0o755 });
  fs.chmodSync(dest, 0o755);
  const names = ['2024', '1', 'cafe', 'deadbeef', 'Invoices', id16('dead0020')];
  const folders = names.map((n) => seedFolder(dest, n, { days: 40 }));
  const before = fs.readdirSync(dest).sort();
  for (const marked of [false, true]) {
    // Even a directory that carries ccmail's own marker is not swept when the
    // environment named it: the marker is a second lock, not the first.
    if (marked) fs.writeFileSync(path.join(dest, cc.CACHE_MARKER), 'ccmail cache: copied in\n');
    const r = spawnSync(process.execPath, [TOOL, '--status'], {
      encoding: 'utf8', env: cleanEnv(home, { CCMAIL_DEST: dest }),
    });
    assert.equal(r.status, 1, 'no route in the scratch home, so it stops at the door');
    assert.doesNotMatch(r.stderr, /removed|made \d+ path|not tidied/, r.stderr);
    for (const f of folders) assert.ok(fs.existsSync(f.dir), `${f.dir} was deleted (marked=${marked})`);
    assert.equal(mode(dest), 0o755, 'the operator\'s directory was chmodded');
    assert.equal(mode(folders[0].dir), 0o755, 'a folder in it was chmodded');
    assert.deepEqual(fs.readdirSync(dest).filter((n) => n !== cc.CACHE_MARKER).sort(), before);
  }
  assert.equal(cc.sweepRoot(), cc.sweepRoot());          // pure
});

test('--status says a CCMAIL_DEST directory is never swept', () => {
  const home = fs.realpathSync(tmpdir());
  const dest = path.join(home, 'somewhere');
  const r = spawnSync(process.execPath, [TOOL, '--status', '--json'], {
    encoding: 'utf8', env: cleanEnv(home, { CCMAIL_DEST: dest }),
  });
  // No route: the JSON is printed before the exit, with the swept flag false.
  const j = JSON.parse(r.stdout);
  assert.equal(j.swept, false);
  assert.equal(j.dest, dest);
  assert.ok(!fs.existsSync(dest), '--status created the directory');
});

test('positive control: the same sweep still removes an old folder in ccmail\'s own cache', () => {
  // XDG_CACHE_HOME/ccmail is the built-in cache. The run made it, so it carries
  // the marker; an old message folder goes, a new one stays, and a stray name
  // beside them is left alone.
  const home = fs.realpathSync(tmpdir());
  const xdg = path.join(home, 'xdg');
  const root = path.join(xdg, 'ccmail');
  fs.mkdirSync(root, { recursive: true });
  fs.writeFileSync(path.join(root, cc.CACHE_MARKER), 'ccmail cache: made by an earlier run\n');
  const old = seedFolder(root, id16('dead0021'), { days: 40 });
  const fresh = seedFolder(root, id16('dead0022'), { days: 2 });
  const stray = seedFolder(root, '2024', { days: 40 });
  const r = spawnSync(process.execPath, [TOOL, '--status'], {
    encoding: 'utf8', env: cleanEnv(home, { XDG_CACHE_HOME: xdg }),
  });
  assert.match(r.stderr, /removed 1 message folder/);
  assert.ok(!fs.existsSync(old.dir), 'the expired folder survived: the control is dead');
  assert.ok(fs.existsSync(fresh.dir));
  assert.ok(fs.existsSync(stray.dir));
});

test('a directory ccmail did not make is left exactly as found, even at the built-in path', () => {
  const root = cacheRoot({ marked: false });
  const mine = seedFolder(root, id16('dead0023'), { days: 90 });
  const theirs = seedFolder(root, 'Invoices', { days: 90 });    // something ccmail never makes
  for (const adopt of [false, true]) {
    const rep = cc.cacheHygiene(root, { adopt });
    assert.match(rep.refused, /did not make this directory/);
    assert.match(cc.hygieneLine(rep), /not tidied/);
    assert.ok(fs.existsSync(mine.dir) && fs.existsSync(theirs.dir));
    assert.equal(mode(root), 0o755, 'an unowned root was chmodded');
    assert.ok(!fs.existsSync(path.join(root, cc.CACHE_MARKER)), 'an unowned root was marked');
  }
});

test('a root made before the marker existed is adopted only when it holds nothing but message folders', () => {
  const old = cacheRoot({ marked: false });
  const a = seedFolder(old, id16('dead0024'), { days: 90 });
  const b = seedFolder(old, id16('dead0025'), { days: 1 });
  // Without adoption (the library default) it is not ccmail's.
  assert.match(cc.cacheHygiene(old).refused, /did not make/);
  assert.ok(fs.existsSync(a.dir));
  // With it, the marker is written and the sweep proceeds.
  const rep = cc.cacheHygiene(old, { adopt: true });
  assert.equal(rep.refused, null);
  assert.deepEqual(rep.removed, [id16('dead0024')]);
  assert.ok(fs.existsSync(b.dir));
  assert.ok(cc.hasCacheMarker(old));
  // One foreign name anywhere in it and it is never adopted.
  const mixed = cacheRoot({ marked: false });
  const c = seedFolder(mixed, id16('dead0026'), { days: 90 });
  fs.writeFileSync(path.join(mixed, 'notes.txt'), 'mine');
  assert.match(cc.cacheHygiene(mixed, { adopt: true }).refused, /did not make/);
  assert.ok(fs.existsSync(c.dir));
  // A loose file with a message-id name is foreign too.
  const loose = cacheRoot({ marked: false });
  fs.writeFileSync(path.join(loose, id16('dead0027')), 'x');
  assert.match(cc.cacheHygiene(loose, { adopt: true }).refused, /did not make/);
});

test('the marker only counts as a regular file carrying ccmail\'s own text', () => {
  const root = cacheRoot({ marked: false });
  assert.equal(cc.hasCacheMarker(root), false);
  const elsewhere = path.join(tmpdir(), 'marker');
  fs.writeFileSync(elsewhere, 'ccmail cache: elsewhere\n');
  fs.symlinkSync(elsewhere, path.join(root, cc.CACHE_MARKER));      // a link is not a marker
  assert.equal(cc.hasCacheMarker(root), false);
  fs.unlinkSync(path.join(root, cc.CACHE_MARKER));
  fs.writeFileSync(path.join(root, cc.CACHE_MARKER), 'something else');
  assert.equal(cc.hasCacheMarker(root), false);
  const old = seedFolder(root, id16('dead0028'), { days: 90 });
  assert.match(cc.cacheHygiene(root).refused, /did not make/);
  assert.ok(fs.existsSync(old.dir));
});

test('the sweep root is the built-in cache only: never CCMAIL_DEST, never a relative path', () => {
  const keep = { d: process.env.CCMAIL_DEST, x: process.env.XDG_CACHE_HOME, h: process.env.HOME };
  try {
    const home = fs.realpathSync(tmpdir());
    process.env.HOME = home;
    delete process.env.CCMAIL_DEST;
    delete process.env.XDG_CACHE_HOME;
    assert.equal(cc.sweepRoot(), path.join(home, '.cache', 'ccmail'));
    process.env.XDG_CACHE_HOME = path.join(home, 'xdg');
    assert.equal(cc.sweepRoot(), path.join(home, 'xdg', 'ccmail'));
    process.env.XDG_CACHE_HOME = 'relative/cache';
    assert.equal(cc.sweepRoot(), null, 'a relative root depends on the working directory');
    process.env.XDG_CACHE_HOME = path.join(home, 'xdg');
    process.env.CCMAIL_DEST = path.join(home, 'chosen');
    assert.equal(cc.sweepRoot(), null);
    assert.equal(cc.defaultDest(), path.join(home, 'chosen'));
  } finally {
    for (const [k, v] of [['CCMAIL_DEST', keep.d], ['XDG_CACHE_HOME', keep.x], ['HOME', keep.h]]) {
      if (v === undefined) delete process.env[k]; else process.env[k] = v;
    }
  }
});

test('claimOwnCache makes and marks the built-in cache, and does nothing for a --dest or CCMAIL_DEST', () => {
  const keep = { d: process.env.CCMAIL_DEST, x: process.env.XDG_CACHE_HOME };
  try {
    const home = fs.realpathSync(tmpdir());
    delete process.env.CCMAIL_DEST;
    process.env.XDG_CACHE_HOME = path.join(home, 'xdg');
    cc.claimOwnCache({ dest: path.join(home, 'x') });
    assert.ok(!fs.existsSync(path.join(home, 'xdg')), 'a --dest still made the built-in cache');
    cc.claimOwnCache({});
    const root = path.join(home, 'xdg', 'ccmail');
    assert.ok(cc.hasCacheMarker(root));
    assert.equal(mode(root), 0o700);
    // An existing directory is never marked by this: only the adoption rule can.
    const other = path.join(home, 'xdg2');
    fs.mkdirSync(path.join(other, 'ccmail'), { recursive: true });
    process.env.XDG_CACHE_HOME = other;
    cc.claimOwnCache({});
    assert.ok(!cc.hasCacheMarker(path.join(other, 'ccmail')));
    process.env.CCMAIL_DEST = path.join(home, 'chosen');
    process.env.XDG_CACHE_HOME = path.join(home, 'xdg3');
    cc.claimOwnCache({});
    assert.ok(!fs.existsSync(path.join(home, 'xdg3')));
  } finally {
    for (const [k, v] of [['CCMAIL_DEST', keep.d], ['XDG_CACHE_HOME', keep.x]]) {
      if (v === undefined) delete process.env[k]; else process.env[k] = v;
    }
  }
});

test('the filesystem root and the home directory are refused as a cache root, and so is nothing else', () => {
  // `/` cannot be made a real root in a test, so the decision is a pure function
  // and is pinned directly (review CCR8c).
  assert.match(cc.rootRefusal('/', '/Users/someone'), /home directory or the filesystem root/);
  assert.match(cc.rootRefusal('/Users/someone', '/Users/someone'), /home directory or the filesystem root/);
  assert.equal(cc.rootRefusal('/Users/someone/.cache/ccmail', '/Users/someone'), null);
});

test('SWEEP_ID_RE is exactly a sixteen-character lowercase hex name', () => {
  for (const ok of ['0123456789abcdef', 'ffffffffffffffff']) assert.ok(cc.SWEEP_ID_RE.test(ok), ok);
  for (const bad of ['2024', '1', 'cafe', 'deadbeef', '0123456789abcde', '0123456789abcdef0',
    '0123456789ABCDEF', '0123456789abcdeg', '0123456789abcde\n', '../0123456789abc', '']) {
    assert.ok(!cc.SWEEP_ID_RE.test(bad), JSON.stringify(bad));
  }
});

// --- CCR4: a re-fetch renews the folder ---------------------------------------

test('CCR4: a re-fetch that reuses an identical file renews the folder, so the sweep keeps it', () => {
  const root = cacheRoot();
  const f = seedFolder(root, id16('dead0030'), { days: 29 });
  const buf = fs.readFileSync(f.file);
  // The identical re-fetch: same name, same bytes. It writes nothing new.
  const got = cc.writePrivate(f.dir, 'a.pdf', buf, new Set());
  assert.equal(got, f.file);
  assert.ok(Date.now() - fs.statSync(f.file).mtimeMs < 60 * 1000, 'the reused file was not renewed');
  // Two days later it is 31 days after the first write, and must still be here.
  const rep = cc.cacheHygiene(root, { now: Date.now() + 2 * DAY });
  assert.deepEqual(rep.removed, []);
  assert.ok(fs.existsSync(f.dir));
  // ... whereas an untouched sibling of the same age is not.
  const idle = seedFolder(root, id16('dead0031'), { days: 29 });
  assert.deepEqual(cc.cacheHygiene(root, { now: Date.now() + 2 * DAY }).removed, [id16('dead0031')]);
  assert.ok(!fs.existsSync(idle.dir));
});

// --- CCR5: a sender's strings never reach the terminal raw ---------------------

test('CCR5: subject, from and date are scrubbed of escapes and bidirectional overrides when listed', () => {
  const hostile = 'Re: \x1b[2J\x1b]0;owned\x07 pay ‮gpj.exe⁩ now\r\nSecond line';
  const row = { id: '0123456789abcdef', subject: hostile, from: `x\x1b[31m <a@b>`, date: 'Mon\x00, 1 Jan' };
  const text = cc.searchRowText(row) + cc.listHeadText({ subject: hostile, from: row.from, date: row.date });
  assert.doesNotMatch(text, /[\x00-\x09\x0b-\x1f\x7f-\x9f‪-‮⁦-⁩]/, JSON.stringify(text));
  assert.match(text, /Re: /);
  assert.match(text, /\(no subject\)|Second line/);
  // An empty subject still reads as such.
  assert.match(cc.searchRowText({ ...row, subject: '' }), /\(no subject\)/);
  // A slash in a subject is not a path separator here, so it is not mangled.
  assert.match(cc.searchRowText({ ...row, subject: 'a/b' }), /a\/b/);
});

// --- the mailbox is only ever read --------------------------------------------

// What the operator reserved (2026-11-22): nothing in ccmail may delete, trash or
// modify mail in the mailbox. Three independent checks, each one that fails if the
// code grew a write: the credential's scope, the only HTTP method the Gmail
// helper can send, and the set of Gmail endpoints the source ever names. The
// last is a source-level tripwire (it reads the file, as a grep would), and says
// so; the first two run the code.

test('the only Gmail scope asked for, anywhere, is gmail.readonly', () => {
  assert.equal(require('node:fs').readFileSync(TOOL, 'utf8').match(/googleapis\.com\/auth\/[\w.]+/g).join('|'),
    'googleapis.com/auth/gmail.readonly');
  const u = cc.buildConsentUrl('id', 'http://127.0.0.1:1', 'st', 'ch');
  assert.equal(u.searchParams.get('scope'), 'https://www.googleapis.com/auth/gmail.readonly');
});

test('the Gmail helper sends GET and nothing else, to the mailbox read endpoints', async () => {
  const https = require('node:https');
  const { EventEmitter } = require('node:events');
  const seen = [];
  const real = https.request;
  https.request = (opts, cb) => {
    seen.push({ method: opts.method, host: opts.hostname, path: opts.path, hasBody: false });
    const req = new EventEmitter();
    req.setTimeout = () => {};
    req.write = () => { seen[seen.length - 1].hasBody = true; };
    req.destroy = () => {};
    req.end = () => {
      const res = new EventEmitter();
      res.statusCode = 200;
      cb(res);
      res.emit('data', Buffer.from('{}'));
      res.emit('end');
    };
    return req;
  };
  try {
    await cc.api('tok', '/profile');
    await cc.api('tok', '/messages', { q: 'has:attachment', maxResults: 5 });
    await cc.api('tok', '/messages/0123456789abcdef', { format: 'full' });
    await cc.api('tok', '/messages/0123456789abcdef/attachments/abc');
  } finally {
    https.request = real;
  }
  assert.equal(seen.length, 4);
  for (const c of seen) {
    assert.equal(c.method, 'GET');
    assert.equal(c.hasBody, false);
    assert.equal(c.host, 'gmail.googleapis.com');
    assert.match(c.path, /^\/gmail\/v1\/users\/me\/(profile|messages)(\/[0-9a-f]{16}(\/attachments\/\w+)?)?(\?|$)/);
  }
});

test('source tripwire: ccmail names no Gmail write endpoint and POSTs only to the two token services', () => {
  const src = fs.readFileSync(TOOL, 'utf8');
  // Every call of the Gmail helper names a read endpoint: the profile, a message
  // list, a message, or one of its attachments.
  const paths = [...src.matchAll(/\bapi\(\s*token,\s*([`'][^`']*[`'])/g)].map((m) => m[1]);
  assert.ok(paths.length >= 5, `found only ${paths.length} api() calls: the pattern has drifted`);
  for (const p of paths) {
    assert.match(p, /^[`']\/(profile|messages)(\/\$\{[^}]+\}(\/attachments\/\$\{[^}]+\})?)?[`']$/, p);
  }
  // The only other requests are the token exchange, the identity's JWT signing
  // and the profile read made at consent; the only non-GET method is POST, and
  // only to the first two.
  const methods = [...src.matchAll(/method:\s*'([A-Z]+)'/g)].map((m) => m[1]);
  assert.ok(methods.length >= 3 && methods.every((m) => m === 'POST'), methods.join(','));
  const posts = [...src.matchAll(/request\(([^\n]*?),\s*\{\s*\n?\s*method: 'POST'/g)].map((m) => m[1]);
  assert.equal(posts.length, methods.length);
  for (const p of posts) assert.match(p, /^(TOKEN_URL|IAM_SIGN_JWT\.replace\()/, p);
  // No call is made to the endpoints that change mail.
  assert.doesNotMatch(src, /\/(trash|untrash|modify|batchModify|batchDelete|send|insert|import|drafts|watch)\b['"`/]/);
  assert.doesNotMatch(src, /method:\s*'(DELETE|PUT|PATCH)'/);
});

// --- CC2/CC5/CC6: the write path ---------------------------------------------

function withUmask(m, fn) {
  const saved = process.umask(m);
  try { return fn(); } finally { process.umask(saved); }
}

const b64 = (s) => Buffer.from(s).toString('base64url');
const part = (filename, extra = {}) => ({
  filename, mimeType: 'application/pdf', size: 1, attachmentId: 'A', inlineData: null, ...extra,
});

async function put(dest, items, data, opts = {}) {
  const fetchData = async (a) => data.get(a);
  return cc.writeAttachments(dest, items, items, fetchData, opts);
}

test('new attachment files are 0600 and new directories 0700, whatever the umask', async () => {
  const dest = path.join(fs.realpathSync(tmpdir()), 'a', 'b', 'msg');
  const a = part('x.pdf');
  await withUmask(0o000, async () => {
    const { written } = await put(dest, [a], new Map([[a, b64('pdf')]]));
    assert.equal(mode(written[0].file), 0o600);
  });
  assert.equal(mode(dest), 0o700);
  assert.equal(mode(path.dirname(dest)), 0o700);
});

test('an existing --dest keeps its own mode', async () => {
  const dest = fs.realpathSync(tmpdir());
  fs.chmodSync(dest, 0o755);
  const a = part('x.pdf');
  await put(dest, [a], new Map([[a, b64('pdf')]]));
  assert.equal(mode(dest), 0o755);
});

test('the .txt sidecar is private too', { skip: !HAVE_UNZIP && 'unzip not on PATH' }, async () => {
  const dir = tmpdir();
  const docx = makeZip(path.join(dir, 'src.docx'), {
    'word/document.xml': '<w:document><w:p><w:t>hello</w:t></w:p></w:document>',
  });
  const a = part('letter.docx', { mimeType: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document' });
  const dest = path.join(dir, 'out');
  const { written } = await put(dest, [a], new Map([[a, fs.readFileSync(docx).toString('base64url')]]), { text: true });
  assert.ok(written[0].text, 'no sidecar written');
  assert.equal(mode(written[0].text), 0o600);
});

test('two attachments with one name become two files, not one overwritten', async () => {
  const dest = path.join(tmpdir(), 'msg');
  const a = part('image.png');
  const b = part('image.png');
  const { written } = await put(dest, [a, b], new Map([[a, b64('first')], [b, b64('second')]]));
  assert.equal(written.length, 2);
  assert.notEqual(written[0].file, written[1].file);
  assert.equal(fs.readFileSync(written[0].file, 'utf8'), 'first');
  assert.equal(fs.readFileSync(written[1].file, 'utf8'), 'second');
});

test('names that sanitise to one another do not collide either', async () => {
  const dest = path.join(tmpdir(), 'msg');
  const a = part('a/b.pdf');
  const b = part('a\\b.pdf');
  const { written } = await put(dest, [a, b], new Map([[a, b64('1')], [b, b64('2')]]));
  assert.notEqual(written[0].file, written[1].file);
});

test('re-running a fetch reuses identical files and suffixes different ones', async () => {
  const dest = path.join(tmpdir(), 'msg');
  const a = part('x.pdf');
  const first = await put(dest, [a], new Map([[a, b64('same')]]));
  const again = await put(dest, [a], new Map([[a, b64('same')]]));
  assert.equal(again.written[0].file, first.written[0].file);
  assert.equal(fs.readdirSync(dest).length, 1);
  const changed = await put(dest, [a], new Map([[a, b64('different')]]));
  assert.notEqual(changed.written[0].file, first.written[0].file);
  assert.equal(fs.readFileSync(first.written[0].file, 'utf8'), 'same');
});

test('a symlink planted at the destination name is not written through', async () => {
  // Review CC5a: in a shared directory such as /tmp the classic attack is a
  // pre-placed link named like the attachment.
  const dest = path.join(tmpdir(), 'msg');
  fs.mkdirSync(dest);
  const victim = path.join(tmpdir(), 'victim.txt');
  fs.writeFileSync(victim, 'untouched');
  fs.symlinkSync(victim, path.join(dest, 'x.pdf'));
  fs.symlinkSync(path.join(dest, 'nowhere'), path.join(dest, 'y.pdf'));   // dangling
  const a = part('x.pdf');
  const b = part('y.pdf');
  const { written } = await put(dest, [a, b], new Map([[a, b64('payload')], [b, b64('payload2')]]));
  assert.equal(fs.readFileSync(victim, 'utf8'), 'untouched');
  assert.ok(!fs.existsSync(path.join(dest, 'nowhere')));
  assert.equal(written.length, 2);
  for (const w of written) assert.ok(!fs.lstatSync(w.file).isSymbolicLink());
});

test('one failing attachment is reported and the rest are still written', async () => {
  const dest = path.join(tmpdir(), 'msg');
  const a = part('one.pdf');
  const b = part('two.pdf');
  const c = part('three.pdf');
  const fetchData = async (x) => {
    if (x === b) throw new Error('Gmail API error: boom');
    return b64(x.filename);
  };
  const { written, failed } = await cc.writeAttachments(dest, [a, b, c], [a, b, c], fetchData);
  assert.deepEqual(written.map((w) => path.basename(w.file)), ['one.pdf', 'three.pdf']);
  assert.equal(failed.length, 1);
  assert.match(failed[0].why, /boom/);
});

test('a part with neither an id nor data is skipped, never fetched as "null"', async () => {
  // Review CC11 (probe H): cmdGet used to ask for /attachments/null and die.
  const dest = path.join(tmpdir(), 'msg');
  const a = part('ghost.pdf', { attachmentId: null, inlineData: null });
  let asked = 0;
  const { written, failed } = await cc.writeAttachments(dest, [a], [a], async (x) => {
    asked++;
    return x.inlineData || (x.attachmentId ? 'AAAA' : null);
  });
  assert.equal(asked, 1);
  assert.equal(written.length, 0);
  assert.equal(failed[0].why, 'no data');
});

test('an extension longer than the name limit no longer aborts the batch', async () => {
  // Review CC6 (probe C): ENAMETOOLONG on the extension, mid-batch.
  const dest = path.join(tmpdir(), 'msg');
  const a = part('report.' + 'x'.repeat(300));
  const b = part('😀'.repeat(150) + '.pdf');                      // 600 bytes of name
  const c = part('plain.pdf');
  const { written, failed } = await put(dest, [a, b, c], new Map([[a, b64('1')], [b, b64('2')], [c, b64('3')]]));
  assert.equal(failed.length, 0, JSON.stringify(failed));
  assert.equal(written.length, 3);
  for (const w of written) assert.ok(Buffer.byteLength(path.basename(w.file)) <= 255);
});

// --- CC6/CC11: names ---------------------------------------------------------

test('safeName removes bidirectional overrides and control characters', () => {
  const got = cc.safeName('invoice‮gpj.exe', 0, 'image/jpeg');
  assert.doesNotMatch(got, /[‪-‮⁦-⁩‎‏]/);
  assert.doesNotMatch(cc.safeName('a\u001b[2Jb.pdf', 0, 'application/pdf'), /[\x00-\x1f]/);
  assert.doesNotMatch(cc.printable('x‮y\u001b[31m'), /[‮\x1b]/);
});

test('safeName caps bytes as well as characters, and caps the extension', () => {
  const emoji = cc.safeName('😀'.repeat(150) + '.pdf', 0, 'application/pdf');
  assert.ok(Buffer.byteLength(emoji) <= 200, `${Buffer.byteLength(emoji)} bytes`);
  assert.ok(emoji.endsWith('.pdf'));
  const longExt = cc.safeName('a.' + 'x'.repeat(400), 0, 'application/pdf');
  assert.ok(Buffer.byteLength(longExt) <= 200);
});

// --- CC5c: the message id ----------------------------------------------------

test('a message id that is not hex is refused before any network call or path join', () => {
  const home = fs.realpathSync(tmpdir());
  const env = { ...process.env, HOME: home, PATH: '/nonexistent', CCMAIL_CONFIG: path.join(home, 'none.json') };
  for (const bad of ['../../escape', 'A1B2', 'abc/def', '..']) {
    for (const args of [[bad, '--get', 'all'], [bad]]) {
      const r = spawnSync(process.execPath, [TOOL, ...args], { encoding: 'utf8', env });
      assert.equal(r.status, 1, `${args.join(' ')}`);
      assert.match(r.stderr, /is not a Gmail message id/, args.join(' '));
      assert.doesNotMatch(r.stderr, /no way in/, 'it got as far as the resolver');
    }
  }
});

// --- CC7: the argument parser and the selector -------------------------------

test('--get never swallows the next flag as its selector', () => {
  const home = fs.realpathSync(tmpdir());
  const env = { ...process.env, HOME: home, PATH: '/nonexistent', CCMAIL_CONFIG: path.join(home, 'none.json') };
  for (const args of [['abc123', '--get'], ['abc123', '--get', '--text']]) {
    const r = spawnSync(process.execPath, [TOOL, ...args], { encoding: 'utf8', env });
    assert.equal(r.status, 1);
    assert.match(r.stderr, /--get needs a value/);
  }
});

test('selectDetailed names the tokens that matched nothing, so a partial miss is not silent', () => {
  const items = [{ filename: 'a.pdf' }, { filename: 'b.xlsx' }];
  assert.deepEqual(cc.selectDetailed(items, '1,99').missed, ['99']);
  assert.equal(cc.selectDetailed(items, '1,99').chosen.length, 1);
  assert.deepEqual(cc.selectDetailed(items, '*.pdf,nothing').missed, ['nothing']);
  assert.deepEqual(cc.selectDetailed(items, 'all').missed, []);
  // A token that hits something already chosen is a hit, not a miss.
  assert.deepEqual(cc.selectDetailed(items, '1,a').missed, []);
});

// --- CC8: the consent URL and callback ---------------------------------------

test('the consent URL carries state and an S256 PKCE challenge', () => {
  const { verifier, challenge } = cc.pkcePair();
  const u = cc.buildConsentUrl('client-id', 'http://127.0.0.1:1234', 'st4te', challenge);
  assert.equal(u.searchParams.get('state'), 'st4te');
  assert.equal(u.searchParams.get('code_challenge'), challenge);
  assert.equal(u.searchParams.get('code_challenge_method'), 'S256');
  assert.equal(u.searchParams.get('scope'), 'https://www.googleapis.com/auth/gmail.readonly');
  // The challenge is the verifier's SHA-256, base64url, unpadded — what Google checks.
  assert.equal(challenge, require('node:crypto').createHash('sha256').update(verifier).digest('base64url'));
  assert.ok(verifier.length >= 43 && verifier.length <= 128);
  assert.notEqual(cc.pkcePair().verifier, verifier);
});

test('a callback without our state is ignored, and one with it is accepted', () => {
  assert.equal(cc.consentCallback('/?code=evil', 'st4te').ignore, true);
  assert.equal(cc.consentCallback('/?code=evil&state=other', 'st4te').ignore, true);
  assert.equal(cc.consentCallback('/favicon.ico', 'st4te').ignore, true);
  const ok = cc.consentCallback('/?code=good&state=st4te', 'st4te');
  assert.equal(ok.ignore, false);
  assert.equal(ok.code, 'good');
  assert.equal(cc.consentCallback('/?error=access_denied&state=st4te', 'st4te').err, 'access_denied');
});

// --- CC11: smaller gaps ------------------------------------------------------

test('xmlText decodes hex character references and leaves a hostile one as written', () => {
  assert.equal(cc.xmlText('<a>caf&#xE9; &#233; &#x1F600;</a>', []), 'café é 😀');
  assert.equal(cc.xmlText('<a>&#x110000; &#xD800;</a>', []), '&#x110000; &#xD800;');
});

test('a Keychain read that fails is an error, only "no such item" is absence', () => {
  assert.deepEqual(cc.classifyKeychainRead({ status: 44, stdout: '', stderr: '' }), { creds: null, error: null });
  assert.match(cc.classifyKeychainRead({ status: 36, stdout: '', stderr: 'user interaction is not allowed' }).error, /exited 36/);
  assert.match(cc.classifyKeychainRead({ status: null, error: new Error('ENOENT') }).error, /could not run security/);
  assert.match(cc.classifyKeychainRead({ status: 0, stdout: '{nope', stderr: '' }).error, /not valid JSON/);
  assert.deepEqual(cc.classifyKeychainRead({ status: 0, stdout: '{"account":"x"}\n', stderr: '' }),
    { creds: { account: 'x' }, error: null });
});

test('the cache retention is 30 days', () => {
  assert.equal(cc.CACHE_DAYS, 30);
});

// --- transport headers: a route measured without the mail ---------------------

test('the headers read asks Gmail for metadata only, and never for the subject or body', () => {
  const req = cc.transportRequest();
  assert.strictEqual(req.format, 'metadata');
  const names = req.metadataHeaders.map((h) => h.toLowerCase());
  assert.ok(names.includes('received') && names.includes('dkim-signature'));
  assert.ok(!names.includes('subject'), 'a route measurement has no use for the subject');
  const u = cc.buildUrl('/messages/abc', req);
  assert.strictEqual(u.searchParams.get('format'), 'metadata');
  assert.ok(!u.searchParams.getAll('metadataHeaders').map((s) => s.toLowerCase()).includes('subject'));
});

test('transportText keeps every Received hop in order and drops headers it was not asked for', () => {
  const m = {
    id: 'abc123',
    internalDate: '1767225600000',
    payload: { headers: [
      { name: 'Received', value: 'from b by c with ESMTPS (version=TLS1_3 cipher=TLS_AES_256_GCM_SHA384)' },
      { name: 'Subject', value: 'should never be written' },
      { name: 'Received', value: 'from a by b' },
      { name: 'DKIM-Signature', value: 'v=1; d=example.test; s=sel' },
    ] },
  };
  const text = cc.transportText(m);
  assert.ok(!text.includes('should never be written'));
  const hops = text.split('\n').filter((l) => l.startsWith('Received:'));
  assert.deepStrictEqual(hops, ['Received: from b by c with ESMTPS (version=TLS1_3 cipher=TLS_AES_256_GCM_SHA384)',
    'Received: from a by b']);
  assert.ok(text.includes('DKIM-Signature: v=1; d=example.test; s=sel'));
});

test('the headers read also names the sending system and the content type, and still never the subject', () => {
  const names = cc.transportRequest().metadataHeaders.map((h) => h.toLowerCase());
  for (const h of ['message-id', 'x-mailer', 'user-agent', 'content-type', 'x-protective-marking']) {
    assert.ok(names.includes(h), `${h} is asked for`);
  }
  assert.ok(!names.includes('subject') && !names.includes('thread-topic'));
});

test('transportText records the message size and labels as comment lines', () => {
  const m = { id: 'x', sizeEstimate: 4321, labelIds: ['INBOX', 'CATEGORY_UPDATES', 'bad label\n'], payload: { headers: [] } };
  const text = cc.transportText(m);
  assert.ok(text.includes('# sizeEstimate 4321\n'));
  assert.ok(text.includes('# labels INBOX,CATEGORY_UPDATES,badlabel\n'));
  const bare = cc.transportText({ id: 'y', payload: { headers: [] } });
  assert.ok(bare.includes('# sizeEstimate \n') && bare.includes('# labels \n'));
});

test('transportText neutralises control and bidirectional characters a sender planted', () => {
  const m = { id: 'x', payload: { headers: [{ name: 'Received', value: 'from a\x1b[31m by b‮ evil\r\nX: y' }] } };
  const line = cc.transportText(m).split('\n').find((l) => l.startsWith('Received:'));
  assert.ok(!/[\x1b\r‮]/.test(line));
  assert.ok(!cc.transportText(m).includes('\nX: y'), 'a planted line break cannot forge a second header');
});
