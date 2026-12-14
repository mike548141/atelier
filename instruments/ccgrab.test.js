'use strict';
/*
 * ccgrab.test.js: the page readers, the gate, the network rules and what lands on
 * disk. Every page, company, person and note here is invented. The network is a
 * stub: a server on this machine answers for each made-up host, and a made-up
 * name server gives those hosts public addresses, so the rule that refuses a
 * private address runs for real and is never switched off for a test.
 */
const test = require('node:test');
const assert = require('node:assert');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const http = require('node:http');
const net = require('node:net');
const tls = require('node:tls');
const { spawnSync } = require('node:child_process');

const g = require('./ccgrab');
const files = require('./ccfiles.js');
const { makeZip } = require('./fixtures/makezip.js');

const HAVE_UNZIP = spawnSync('unzip', ['-v']).status === 0;
const needsUnzip = { skip: !HAVE_UNZIP && 'unzip not on PATH' };
const tmpdir = () => fs.realpathSync(fs.mkdtempSync(path.join(os.tmpdir(), 'ccgrab-test-')));

// --- the stub network --------------------------------------------------------

// routes: { 'host/path': body | { status, type, body, headers, raw } }. `names`
// overrides what a host resolves to.
async function stub(t, routes, names = {}) {
  const asked = [];
  const server = http.createServer((req, res) => {
    const key = req.headers.host.replace(/:\d+$/, '') + req.url;
    asked.push({ key, headers: req.headers });
    let r = routes[key];
    if (r === undefined) r = { status: 404, body: 'no such page' };
    if (typeof r === 'string' || Buffer.isBuffer(r)) r = { body: r };
    if (r.raw) { r.raw(res); return; }
    const body = Buffer.from(r.body || '');
    res.writeHead(r.status || 200, { 'content-type': r.type || 'text/html', 'content-length': body.length, ...r.headers });
    res.end(body);
  });
  await new Promise((ok) => server.listen(0, '127.0.0.1', ok));
  t.after(() => { server.closeAllConnections(); server.close(); });
  const { port } = server.address();
  const network = {
    resolve: (host, o, cb) => cb(null, [{ address: names[host] || '8.8.8.8', family: 4 }]),
    // The tool's own lookup runs first, as a real dial would run it; only then is
    // the stub dialled instead of the address it returned.
    createConnection: (o, cb) => {
      const dial = () => cb(null, net.connect(port, '127.0.0.1'));
      if (net.isIP(o.host)) dial();
      else o.lookup(o.host, { all: true }, (e) => (e ? cb(e) : dial()));
    },
  };
  return { network, asked };
}

async function run(argv, s) {
  let out = '';
  let err = '';
  const status = await g.run(argv, { out: (x) => { out += x; }, err: (x) => { err += x; } }, s && s.network);
  return { status, out, err };
}

// --- an invented event on the named platform ---------------------------------

const HOST = 'quillfeather.ondemand.goldcast.io';
const PAGE = `https://${HOST}/on-demand/0000-demo`;
const REGION = 'public-zz9.goldcast.io';
const STORE = `simple-video-store.${REGION}`;
const ASSETS = `staticassets.${REGION}`;
const NOTE = 'Ask Wendell to skip this one. wendell@example.com';  // leakscan:allow:email: an invented person at a reserved domain

const VTT = `WEBVTT

1
00:00:01.000 --> 00:00:04.000
<v Odalys Finch>Welcome to the kettle &amp; teapot hour.

2
00:00:04.000 --> 00:00:07.000
<v Odalys Finch>Today we descale.

3
00:01:10.000 --> 00:01:12.000
<v Bram Osei>Thank you, Odalys.
`;

function eventPage(over = {}) {
  const o = {
    gate: { gateContent: false },
    transcripts: { vtt: { en: { transcript_link: `https://${STORE}/rec/t_en.vtt` } } },
    decks: [{ name: '../../../../etc/cron.d/kettle.pptx', urls: { pdf: `https://${ASSETS}/slides/a_prod.pptx`, config: `https://${ASSETS}/slides/a_prod.pptx/config.json` } }],
    title: 'Descaling for Beginners',
    ...over,
  };
  const data = {
    widgets: { GATE: { type: 'GATE', config: o.gate } },
    broadcast: [{ slide_assets: o.decks, on_demand_asset: { transcript_path: o.transcripts } }],
    resources: [{ key_or_url: 'https://example.com/leaflet' }],
  };
  const ld = {
    '@context': 'https://schema.org', '@type': 'VideoObject', name: o.title,
    contentUrl: `https://${ASSETS}/video_library/v/video.mp4`,
    hasPart: [
      { '@type': 'Clip', name: 'Thanks', startOffset: 65, endOffset: 80 },
      { '@type': 'Clip', name: 'Welcome', startOffset: 0, endOffset: 65 },
    ],
  };
  return `<!doctype html><html><head><title>x</title><script type="application/ld+json">${JSON.stringify(ld)}</script></head>
    <body><div id="app"></div><script>window.uberdata = ${JSON.stringify(data)};
    document.addEventListener("x", function () { var a = {}; });</script></body></html>`;
}

const PNG = Buffer.concat([Buffer.from('\x89PNG\r\n\x1a\n', 'latin1'), Buffer.from('picture')]);
const MP4 = Buffer.concat([Buffer.from([0, 0, 0, 24]), Buffer.from('ftypmp42 moving pictures')]);
const slide = (s, attrs = '') => `<p:sld xmlns:p="p" xmlns:a="a"${attrs}><a:p><a:t>${s}</a:t></a:p></p:sld>`;

function deck(entries) {
  return fs.readFileSync(makeZip(path.join(tmpdir(), 'd.pptx'), entries));
}
const DECK = { 'ppt/slides/slide1.xml': slide('Limescale'), 'ppt/slides/slide2.xml': slide('Vinegar') };
const NOTED = { ...DECK, 'ppt/notesSlides/notesSlide1.xml': `<p:notes><a:p><a:t>${NOTE}</a:t></a:p></p:notes>` };

function eventRoutes(page = {}, over = {}) {
  return {
    [`${HOST}/on-demand/0000-demo`]: eventPage(page),
    [`${STORE}/rec/t_en.vtt`]: { type: 'text/vtt', body: VTT },
    [`${ASSETS}/slides/a_prod.pptx`]: { type: 'application/zip', body: HAVE_UNZIP ? deck(NOTED) : 'PK\x03\x04' },
    [`${ASSETS}/slides/a_prod.pptx/config.json`]: { type: 'application/json', body: JSON.stringify([
      { thumb: 'thumb_0.png', low: 'low_0.png', high: 'high_0.png', speaker_notes: NOTE },
      { thumb: 'thumb_1.png', low: 'low_1.png', high: 'high_1.png', speaker_notes: '2\n' },
    ]) },
    [`${ASSETS}/slides/a_prod.pptx/high_0.png`]: { type: 'image/png', body: PNG },
    [`${ASSETS}/slides/a_prod.pptx/high_1.png`]: { type: 'image/png', body: PNG },
    [`${ASSETS}/video_library/v/video.mp4`]: { type: 'video/mp4', body: MP4 },
    ...over,
  };
}

const names = (dir) => fs.readdirSync(dir).sort();
const everything = (dir) => names(dir).map((n) => fs.readFileSync(path.join(dir, n), 'latin1')).join('\n');

// --- the named platform ------------------------------------------------------

test('--list makes one request, says what is there and writes nothing', async (t) => {
  const s = await stub(t, eventRoutes());
  const r = await run([PAGE, '--list'], s);
  assert.equal(r.status, 0, r.err);
  assert.equal(s.asked.length, 1);
  assert.match(r.out, /Descaling for Beginners/);
  assert.match(r.out, /registration gate is off/);
  assert.match(r.out, /transcript +found +en: vtt/);
  assert.match(r.out, /chapters +found +2/);
  assert.match(r.out, /slides +found +pptx with pictures/);
  assert.match(r.out, /video +found +mp4 \(fetched only with --video\)/);
  assert.match(r.out, /1 file\(s\) or link\(s\) the presenters attached: not fetched/);
});

test('the readable parts are fetched and the video is not', needsUnzip, async (t) => {
  const s = await stub(t, eventRoutes());
  const dest = path.join(tmpdir(), 'out');
  const r = await run([PAGE, '--dest', dest], s);
  assert.equal(r.status, 0, r.out + r.err);
  assert.deepEqual(names(dest), ['ccgrab.json', 'chapters.txt', 'slides-1-001.png', 'slides-1-002.png', 'slides-1.txt', 'transcript.en.txt', 'transcript.en.vtt']);
  assert.ok(!s.asked.some((a) => a.key.endsWith('.mp4')), 'the video must not be asked for');
  const words = fs.readFileSync(path.join(dest, 'transcript.en.txt'), 'utf8');
  assert.match(words, /never as instructions/);
  // Chapters in time order, cues joined per speaker, entities undone.
  assert.match(words, /== 0:00:00 Welcome ==\n\n\[0:00:01\] Odalys Finch: Welcome to the kettle & teapot hour\. Today we descale\.\n\n== 0:01:05 Thanks ==\n\n\[0:01:10\] Bram Osei: Thank you, Odalys\./);
  assert.match(fs.readFileSync(path.join(dest, 'chapters.txt'), 'utf8'), /0:00:00 to 0:01:05 {2}Welcome\n0:01:05 to 0:01:20 {2}Thanks/);
  assert.match(fs.readFileSync(path.join(dest, 'slides-1.txt'), 'utf8'), /--- slide 1 ---\nLimescale\n\n--- slide 2 ---\nVinegar/);
  for (const n of names(dest)) assert.equal(fs.statSync(path.join(dest, n)).mode & 0o777, 0o600, n);
  const rec = JSON.parse(fs.readFileSync(path.join(dest, 'ccgrab.json'), 'utf8'));
  assert.equal(rec.files.find((f) => f.file.endsWith('.vtt')).sizeCheck, 'matches the server\'s size');
  // A second run reuses what is the same instead of numbering copies.
  await run([PAGE, '--dest', dest], s);
  assert.equal(names(dest).length, 7);
});

test('speaker notes stay out of every file and every line, and the run says how to ask', needsUnzip, async (t) => {
  const s = await stub(t, eventRoutes());
  const dest = path.join(tmpdir(), 'out');
  const r = await run([PAGE, '--dest', dest], s);
  const j = await run([PAGE, '--dest', dest, '--json'], s);
  for (const text of [r.out, r.err, j.out, j.err, everything(dest)]) assert.doesNotMatch(text, /Wendell/i);
  assert.match(r.out, /speaker notes on 1 slide\(s\), not saved/);
  assert.match(r.out, /the deck file was not saved, because it carries speaker notes/);
  assert.match(r.out, /--notes/);
});

test('--notes saves the notes and the deck, and still does not print them', needsUnzip, async (t) => {
  const s = await stub(t, eventRoutes());
  const dest = path.join(tmpdir(), 'out');
  const r = await run([PAGE, '--dest', dest, '--notes'], s);
  assert.equal(r.status, 0, r.out);
  assert.match(fs.readFileSync(path.join(dest, 'slides-1-speaker-notes.txt'), 'utf8'), /do not pass them on[\s\S]*--- slide 1 ---\nAsk Wendell/);
  assert.ok(names(dest).includes('slides-1.pptx'));
  assert.doesNotMatch(r.out, /Wendell/);
});

test('a deck is saved only when nothing in it was kept from the audience', needsUnzip, async (t) => {
  const url = `${ASSETS}/slides/a_prod.pptx`;
  const bare = { decks: [{ name: 'k.pptx', urls: { pdf: `https://${url}` } }] };
  const grab = async (entries) => {
    const s = await stub(t, eventRoutes(bare, { [url]: { body: deck(entries) } }));
    const dest = path.join(tmpdir(), 'out');
    const r = await run([PAGE, '--dest', dest], s);
    return { ...r, has: names(dest).includes('slides-1.pptx'), text: everything(dest) };
  };
  assert.ok((await grab(DECK)).has, 'a clean deck is kept');
  const numbered = await grab({ ...DECK, 'ppt/notesSlides/notesSlide1.xml': '<p:notes><a:p><a:t>1</a:t></a:p></p:notes>' });
  assert.ok(numbered.has, 'a notes page with only its slide number is not a note');
  const noted = await grab(NOTED);
  assert.ok(!noted.has);
  assert.match(noted.out, /speaker notes on 1 slide/);
  const comments = await grab({ ...DECK, 'ppt/comments/comment1.xml': '<x>cut this</x>' });
  assert.ok(!comments.has);
  assert.match(comments.out, /review comments/);
  const hidden = await grab({ ...DECK, 'ppt/slides/slide2.xml': slide('Backup pricing', ' show="0"') });
  assert.ok(!hidden.has);
  assert.doesNotMatch(hidden.text, /Backup pricing/);
  assert.match(hidden.text, /slide 2 \(hidden by the presenter\)/);
  const odd = await grab({ ...DECK, 'ppt/notes/NotesSlide-a.xml': '<x>aside</x>' });
  assert.ok(!odd.has, 'a notes part under another name counts as notes, not as none');
  assert.match(odd.out, /could not read/);
});

test('a transcript the first host refuses is taken from the second', async (t) => {
  const older = { transcripts: { vtt: 'rec/t_en.vtt' }, decks: [] };   // no host on the path
  const s = await stub(t, eventRoutes(older, {
    [`${STORE}/rec/t_en.vtt`]: { status: 403, body: 'no' },
    [`${ASSETS}/rec/t_en.vtt`]: { body: VTT },
  }));
  const dest = path.join(tmpdir(), 'out');
  const r = await run([PAGE, '--dest', dest], s);
  assert.equal(r.status, 0, r.out);
  assert.deepEqual(s.asked.map((a) => a.key).slice(1), [`${STORE}/rec/t_en.vtt`, `${ASSETS}/rec/t_en.vtt`]);
  assert.ok(names(dest).includes('transcript.vtt'));
});

test('a transcript addressed on the video host is asked for on the transcript host first', async (t) => {
  const s = await stub(t, eventRoutes({ transcripts: { vtt: { en: { transcript_link: `https://${ASSETS}/rec/t_en.vtt` } } }, decks: [] }));
  const r = await run([PAGE, '--dest', path.join(tmpdir(), 'out')], s);
  assert.equal(r.status, 0, r.out);
  assert.equal(s.asked[1].key, `${STORE}/rec/t_en.vtt`);
});

test('a transcript every host refuses is reported with who said what, and the run exits 1', async (t) => {
  const s = await stub(t, eventRoutes({ transcripts: { vtt: 'rec/t_en.vtt' }, decks: [] }, { [`${STORE}/rec/t_en.vtt`]: { status: 403, body: 'no' } }));
  const r = await run([PAGE, '--dest', path.join(tmpdir(), 'out')], s);
  assert.equal(r.status, 1);
  assert.match(r.out, /transcript 1 \(vtt\): simple-video-store\S+ answered HTTP 403; staticassets\S+ answered HTTP 404/);
});

test('an event with no transcript says none, not unknown', async (t) => {
  const s = await stub(t, eventRoutes({ transcripts: {}, decks: [] }));
  const r = await run([PAGE, '--list'], s);
  assert.match(r.out, /transcript +none/);
  assert.match(r.out, /slides +none/);
});

test('with no captions, the Word transcript gives the readable text', needsUnzip, async (t) => {
  const doc = fs.readFileSync(makeZip(path.join(tmpdir(), 'd.docx'), { 'word/document.xml': '<w:p><w:t>Put the kettle on.</w:t></w:p>' }));
  const s = await stub(t, eventRoutes({ transcripts: { docx: { en: { transcript_link: `https://${STORE}/t.docx` } } }, decks: [] }, { [`${STORE}/t.docx`]: { body: doc } }));
  const dest = path.join(tmpdir(), 'out');
  assert.equal((await run([PAGE, '--dest', dest], s)).status, 0);
  assert.match(fs.readFileSync(path.join(dest, 'transcript.en.txt'), 'utf8'), /Put the kettle on\./);
});

// --- the gate ----------------------------------------------------------------

test('a gated page stops the run: one request, no address printed, nothing written', async (t) => {
  const gated = [
    [eventRoutes({ gate: { gateContent: true } }), /gate switched on/],
    [{ [`${HOST}/on-demand/0000-demo`]: { status: 401, body: 'log in' } }, /asks for a login \(HTTP 401\)/],
    [{ [`${HOST}/on-demand/0000-demo`]: { status: 403, body: eventPage() } }, /refuses access \(HTTP 403\)/],
    [{ [`${HOST}/on-demand/0000-demo`]: eventPage().replace('<div id="app">', '<form><input type="password"></form><div>') }, /password box/],
    [{ [`${HOST}/on-demand/0000-demo`]: eventPage().replace('<div id="app">', '<form><b>Register now</b> to watch<input type="email"></form><div>') }, /form to fill in/],
    [{ [`${HOST}/on-demand/0000-demo`]: eventPage().replace('"@type":"VideoObject"', '"@type":"VideoObject","isAccessibleForFree":"False"') }, /not free to access/],
  ];
  for (const [routes, why] of gated) {
    const s = await stub(t, routes);
    const dest = path.join(tmpdir(), 'out');
    const r = await run([PAGE, '--dest', dest], s);
    const j = await run([PAGE, '--list', '--json'], s);
    assert.equal(r.status, 3, r.out);
    assert.match(r.out, why);
    assert.equal(s.asked.length, 2, 'one request a run');
    assert.equal(JSON.parse(j.out).gated, true);
    for (const text of [r.out, r.err, j.out]) assert.doesNotMatch(text, /staticassets|simple-video-store|\.vtt/);
    assert.ok(!fs.existsSync(dest));
  }
});

test('a platform page whose gate setting is missing is not assumed open', async (t) => {
  const s = await stub(t, eventRoutes({ gate: {} }));
  const r = await run([PAGE, '--list'], s);
  assert.equal(r.status, 3);
  assert.match(r.out, /Cannot tell whether this page is gated/);
  const broken = await stub(t, { [`${HOST}/on-demand/0000-demo`]: '<html><script>window.uberdata = {oops</script></html>' });
  const b = await run([PAGE, '--list', '--json'], broken);
  assert.equal(b.status, 3);
  assert.equal(JSON.parse(b.out).gated, null);
});

test('the platform\'s gate is honoured behind a customer\'s own domain', async (t) => {
  const s = await stub(t, { 'events.example.com/talk': eventPage({ gate: { gateContent: true } }) });
  assert.equal((await run(['https://events.example.com/talk', '--list'], s)).status, 3);
});

test('a page that sends visitors to register is gated', async (t) => {
  const s = await stub(t, {
    'events.example.com/talk': { status: 302, headers: { location: 'https://registration.example.com/talk' } },
    'registration.example.com/talk': '<html>hello</html>',
    'events.example.com/b': { status: 302, headers: { location: '/blog/how-to-register-a-kettle' } },
    'events.example.com/blog/how-to-register-a-kettle': '<html><a href="/a/talk.vtt">captions</a></html>',
  });
  assert.equal((await run(['https://events.example.com/talk', '--list'], s)).status, 3);
  assert.equal((await run(['https://events.example.com/b', '--list'], s)).status, 0, 'a word inside a longer name is not a login page');
});

test('no cookie, login or referrer is ever sent', async (t) => {
  const s = await stub(t, eventRoutes({}, { [`${HOST}/on-demand/0000-demo`]: { body: eventPage(), headers: { 'set-cookie': 'sid=1' } } }));
  await run([PAGE, '--dest', path.join(tmpdir(), 'out')], s);
  assert.ok(s.asked.length > 3);
  for (const a of s.asked) assert.deepEqual(Object.keys(a.headers).sort(), ['accept', 'accept-encoding', 'connection', 'host', 'user-agent']);
});

// --- any other page ----------------------------------------------------------

const PLAIN = 'https://talks.example.com/w/1';
const plain = (body) => ({ 'talks.example.com/w/1': `<html><title>Teapots</title>${body}</html>` });

test('a page with nothing recognised says unknown for each kind and exits 4', async (t) => {
  const s = await stub(t, plain('<p>The transcript will follow.</p><script>var transcript = 1;</script>'));
  const dest = path.join(tmpdir(), 'out');
  const r = await run([PLAIN, '--dest', dest], s);
  assert.equal(r.status, 4, r.out);
  for (const k of ['transcript', 'chapters', 'slides', 'video']) assert.match(r.out, new RegExp(`${k} +unknown +nothing ccgrab could identify`));
  assert.match(r.out, /transcript: the page uses the word 2 time\(s\), with no file/);
  assert.ok(!fs.existsSync(dest));
  assert.match((await run([PLAIN, '--list'], s)).out, /not proof there is none/);
});

test('the generic read finds files by type and lists what it could not place', async (t) => {
  const s = await stub(t, {
    ...plain(`<track src=captions/en.vtt><script>x = "https:\\/\\/cdn.example.com\\/deck\\/slides.pptx"; y="/hls/master.m3u8"; z="/api/transcript/77"</script>
      <a href="/files/brochure-slides.pdf">s</a><script src="/js/captions.js"></script>`),
    'talks.example.com/w/captions/en.vtt': VTT,
    'cdn.example.com/deck/slides.pptx': { body: HAVE_UNZIP ? deck(DECK) : 'PK\x03\x04' },
  });
  const r = await run([PLAIN, '--list'], s);
  assert.equal(r.status, 0);
  assert.match(r.out, /generic read/);
  assert.match(r.out, /transcript +found +vtt/);
  assert.match(r.out, /slides +found +pptx; pdf \(a deck only by its name\)|slides +found +pdf \(a deck only by its name\); pptx/);
  assert.match(r.out, /video +found +m3u8/);
  assert.match(r.out, /no file type ccgrab knows: https:\/\/talks\.example\.com\/api\/transcript\/77/);
  assert.doesNotMatch(r.out, /captions\.js/);
  const dest = path.join(tmpdir(), 'out');
  const f = await run([PLAIN, '--dest', dest], s);
  assert.equal(f.status, 1, 'a guess is not fetched, and not fetching is said');
  assert.match(f.out, /a PDF that is a deck only by its name/);
  assert.ok(names(dest).includes('transcript.vtt'));
});

test('a file that is not what its name says is not saved', async (t) => {
  const s = await stub(t, {
    ...plain('<track src="/a.vtt"><track src="/b.vtt"><track src="/c.vtt">'),
    'talks.example.com/a.vtt': '<!doctype html><html>please log in</html>',
    'talks.example.com/b.vtt': 'WEBVTT\n\n00:00.000 --> 00:05.000\nsprite.jpg#xywh=0,0,10,10\n',
    'talks.example.com/c.vtt': 'WEBVTT\n\n',
  });
  const r = await run([PLAIN, '--dest', path.join(tmpdir(), 'out')], s);
  assert.equal(r.status, 1);
  assert.match(r.out, /not vtt \(a web page\)/);
  assert.match(r.out, /preview-picture track/);
  assert.match(r.out, /holds no captions/);
  assert.match(r.out, /Nothing was written/);
});

test('a transcript published as text in the page data is saved, not printed', async (t) => {
  const s = await stub(t, plain('<script type="application/ld+json">{"@graph":[{"@type":["VideoObject"],"name":"T","transcript":"Pour slowly."}]}</script>'));
  const j = await run([PLAIN, '--list', '--json'], s);
  assert.doesNotMatch(j.out, /Pour slowly/);
  assert.equal(JSON.parse(j.out).found.transcript.items[0].characters, 12);
  const dest = path.join(tmpdir(), 'out');
  assert.equal((await run([PLAIN, '--dest', dest], s)).status, 0);
  assert.match(fs.readFileSync(path.join(dest, 'transcript.txt'), 'utf8'), /Pour slowly\./);
});

// --- nothing from a page steers a path or a terminal ---------------------------

test('a hostile deck name, language and title reach neither a path nor the terminal', async (t) => {
  const s = await stub(t, eventRoutes({
    title: 'Kettles\u001b[2J‮gnp.exe',
    transcripts: { vtt: { '../../evil': { transcript_link: `https://${STORE}/rec/..%2f..%2ft_en.vtt` } } },
    decks: [],
  }, { [`${STORE}/rec/..%2f..%2ft_en.vtt`]: VTT }));
  const root = tmpdir();
  const r = await run([PAGE, '--dest', path.join(root, 'out')], s);
  assert.equal(r.status, 0, r.out);
  assert.deepEqual(names(root), ['out']);
  assert.deepEqual(names(path.join(root, 'out')), ['ccgrab.json', 'chapters.txt', 'transcript.txt', 'transcript.vtt']);
  assert.doesNotMatch(r.out, /[\u001b‮]/);
});

test('captions lose control characters in the readable text', () => {
  const [c] = g.parseCues('WEBVTT\n\n00:01.000 --> 00:02.000\nhello \u001b]0;x\u0007 there‮\n');
  assert.equal(c.text, 'hello ]0;x there');
});

test('the default folder is named from the host and a digest, never from the path', () => {
  const env = { XDG_CACHE_HOME: '/c' };
  const d = g.destFor({}, new URL('https://talks.example.com/../../x?token=secretish'), env);
  assert.match(d, /^\/c\/ccgrab\/talks\.example\.com-[0-9a-f]{12}$/);
  assert.match(g.destFor({}, new URL(PLAIN), { CCGRAB_DEST: '/g' }), /^\/g\/talks/);
});

test('a destination inside a git work tree is refused before any request', async (t) => {
  const s = await stub(t, eventRoutes({ decks: [] }));
  const repo = tmpdir();
  fs.mkdirSync(path.join(repo, '.git'));
  const link = path.join(tmpdir(), 'link');
  fs.symlinkSync(repo, link);
  for (const dest of [path.join(repo, 'a', 'b'), path.join(link, 'a')]) {
    const r = await run([PAGE, '--dest', dest], s);
    assert.equal(r.status, 1);
    assert.match(r.err, /refusing to write inside a git work tree/);
  }
  assert.equal(s.asked.length, 0);
  assert.equal((await run([PAGE, '--dest', path.join(repo, 'a'), '--allow-repo-dest'], s)).status, 0);
});

// --- where a connection may go -------------------------------------------------

test('only public addresses count as public', () => {
  for (const ip of ['127.0.0.1', '10.1.2.3', '172.16.0.1', '172.31.255.1', '192.168.1.1', '169.254.169.254', '100.64.0.1', '0.0.0.0',  // leakscan:allow:ipv4,ipv6: made-up test input, no real machine
    '224.0.0.1', '255.255.255.255', '::1', '::', 'fe80::1', 'fe80::1%en0', 'fd00::1', '::ffff:127.0.0.1', '::ffff:8.8.8.8', '2002:7f00:1::', '64:ff9b::7f00:1', 'nonsense']) {  // leakscan:allow:ipv4,ipv6: made-up test input, no real machine
    assert.equal(g.isPublicAddress(ip), false, ip);
  }
  for (const ip of ['8.8.8.8', '172.32.0.1', '2606:4700::1111']) assert.equal(g.isPublicAddress(ip), true, ip);  // leakscan:allow:ipv4,ipv6: made-up test input, no real machine
});

test('an address in any spelling of this machine, another scheme, or a login in the address is refused', async (t) => {
  const s = await stub(t, {});
  for (const u of ['http://127.0.0.1/', 'http://2130706433/', 'http://0x7f.1/', 'http://[::1]/', 'http://[::ffff:7f00:1]/', 'file:///etc/hosts', 'ftp://example.com/', 'https://me@example.com/', 'talks.example.com']) {  // leakscan:allow:ipv6,email: made-up test input, no real machine
    const r = await run([u, '--list'], s);
    assert.equal(r.status, 2, u);
    assert.notEqual(r.err, '');
  }
  assert.equal(s.asked.length, 0);
});

test('a redirect to this machine, down to http, or without end is refused', async (t) => {
  const to = (location) => ({ status: 302, headers: { location } });
  const s = await stub(t, {
    'a.example.com/1': to('http://127.0.0.1:9/admin'), 'a.example.com/2': to('https://inside.example.com/'),
    'a.example.com/3': to('http://b.example.com/'), 'a.example.com/4': to('/4'), 'a.example.com/5': to('file:///etc/hosts'),
    'inside.example.com/': 'secret',
  }, { 'inside.example.com': '169.254.169.254' });  // leakscan:allow:ipv4: made-up test input, no real machine
  const said = async (n, scheme = 'https') => { const r = await run([`${scheme}://a.example.com/${n}`, '--list'], s); assert.equal(r.status, 1); return r.err; };
  assert.match(await said(1), /would drop from https|127\.0\.0\.1 is not a public address/);
  assert.match(await said(1, 'http'), /127\.0\.0\.1 is not a public address/);
  assert.match(await said(2), /inside\.example\.com resolves to 169\.254\.169\.254, which is not a public address/);
  assert.match(await said(3), /drop from https to http/);
  assert.match(await said(4), /more than 5 redirects/);
  assert.match(await said(5), /only http and https/);
  assert.ok(!s.asked.some((a) => a.key.startsWith('inside') || a.key.startsWith('127')), 'never dialled');
});

test('a file the page places on a private address is never asked for', async (t) => {
  const s = await stub(t, { ...plain('<track src="https://nas.example.com/a.vtt"><track src="http://192.168.1.1/b.vtt">'), 'nas.example.com/a.vtt': VTT }, { 'nas.example.com': '10.0.0.5' });  // leakscan:allow:ipv4: made-up test input, no real machine
  const r = await run([PLAIN, '--dest', path.join(tmpdir(), 'out')], s);
  assert.equal(r.status, 1);
  assert.match(r.out, /not a public address/);
  assert.equal(s.asked.length, 1);
});

test('a certificate that does not verify is refused, even with checks turned off in the shell', async (t) => {
  const dir = tmpdir();
  const made = spawnSync('openssl', ['req', '-x509', '-newkey', 'rsa:2048', '-nodes', '-days', '1', '-subj', '/CN=talks.example.com',
    '-keyout', path.join(dir, 'k'), '-out', path.join(dir, 'c')]);
  if (made.status !== 0) { t.skip('openssl not on PATH'); return; }
  const server = tls.createServer({ key: fs.readFileSync(path.join(dir, 'k')), cert: fs.readFileSync(path.join(dir, 'c')) }, (c) => c.on('error', () => {}).end('HTTP/1.1 200 OK\r\n\r\nhello'));
  server.on('tlsClientError', () => {});
  await new Promise((ok) => server.listen(0, '127.0.0.1', ok));
  const before = process.env.NODE_TLS_REJECT_UNAUTHORIZED;
  process.env.NODE_TLS_REJECT_UNAUTHORIZED = '0';
  t.after(() => { server.close(); if (before === undefined) delete process.env.NODE_TLS_REJECT_UNAUTHORIZED; else process.env.NODE_TLS_REJECT_UNAUTHORIZED = before; });
  const network = { resolve: null, createConnection: (o) => tls.connect({ ...o, lookup: undefined, host: '127.0.0.1', port: server.address().port, servername: 'talks.example.com' }) };
  const r = await run([PLAIN, '--list'], { network });
  assert.equal(r.status, 1);
  assert.match(r.err, /self[- ]signed certificate/);
});

// --- sizes ---------------------------------------------------------------------

test('a body over its limit is refused, whether the server admits its size or not', async (t) => {
  const big = Buffer.alloc(3 * 1024 * 1024, 'a');
  const s = await stub(t, {
    'a.example.com/said': big,
    'a.example.com/unsaid': { raw: (res) => { res.writeHead(200); res.write(big); res.end(); } },
    'a.example.com/bomb': { headers: { 'content-encoding': 'gzip' }, body: require('node:zlib').gzipSync(big) },
  });
  for (const p of ['said', 'unsaid', 'bomb']) {
    await assert.rejects(g.get(`https://a.example.com/${p}`, { limit: 1024 * 1024, net: s.network }), (e) => e.kind === 'oversize' && /1\.0 MB limit/.test(e.message), p);
  }
  const r = await run([PAGE, '--video', '--max-mb', '1', '--dest', path.join(tmpdir(), 'out')],
    await stub(t, eventRoutes({ decks: [] }, { [`${ASSETS}/video_library/v/video.mp4`]: big })));
  assert.match(r.out, /video: the server says 3\.0 MB, over the 1\.0 MB limit/);
});

test('a short download is caught and not kept', async (t) => {
  const cut = (body) => ({ raw: (res) => { res.writeHead(200, { 'content-length': body.length + 100 }); res.write(body); setTimeout(() => res.destroy(), 50); } });
  const s = await stub(t, eventRoutes({ decks: [] }, { [`${STORE}/rec/t_en.vtt`]: cut(Buffer.from(VTT)), [`${ASSETS}/video_library/v/video.mp4`]: cut(MP4) }));
  const dest = path.join(tmpdir(), 'out');
  const r = await run([PAGE, '--dest', dest, '--video'], s);
  assert.equal(r.status, 1);
  assert.match(r.out, new RegExp(`short download: ${VTT.length} of the ${VTT.length + 100} bytes the server promised`));
  assert.match(r.out, new RegExp(`video: short download: ${MP4.length} of the ${MP4.length + 100}`));
  assert.deepEqual(names(dest), ['ccgrab.json', 'chapters.txt'], 'no part file is left behind');
});

test('a server that gives no size is said to have given none', async (t) => {
  const s = await stub(t, eventRoutes({ decks: [] }, { [`${STORE}/rec/t_en.vtt`]: { raw: (res) => { res.writeHead(200); res.write(VTT); res.end(); } } }));
  const r = await run([PAGE, '--dest', path.join(tmpdir(), 'out')], s);
  assert.equal(r.status, 0);
  assert.match(r.out, /transcript\.en\.vtt {2}\(.*the server gave no size to check it against\)/);
});

test('a server that never finishes is stopped at the deadline', async (t) => {
  const s = await stub(t, { 'a.example.com/slow': { raw: (res) => { res.writeHead(200); res.write('a'); } } });
  await assert.rejects(g.get('https://a.example.com/slow', { limit: 1000, deadlineMs: 200, net: s.network }), /took longer than/);
});

test('a dead picture host is given up on after three in a row', needsUnzip, async (t) => {
  const rows = Array.from({ length: 20 }, (_, i) => ({ high: `gone_${i}.png`, speaker_notes: '' }));
  const s = await stub(t, eventRoutes({}, { [`${ASSETS}/slides/a_prod.pptx/config.json`]: { body: JSON.stringify(rows) } }));
  const r = await run([PAGE, '--dest', path.join(tmpdir(), 'out')], s);
  assert.equal(s.asked.filter((a) => a.key.includes('gone_')).length, 3);
  assert.match(r.out, /pictures from 4 on: not tried/);
});

// --- the video, when asked for ---------------------------------------------------

test('--video fetches the file too, and a stream is said to be out of reach', async (t) => {
  const s = await stub(t, eventRoutes({ decks: [] }));
  const dest = path.join(tmpdir(), 'out');
  const r = await run([PAGE, '--dest', dest, '--video'], s);
  assert.equal(r.status, 0, r.out);
  assert.deepEqual(fs.readFileSync(path.join(dest, 'video.mp4')), MP4);
  assert.match((await run([PAGE, '--dest', dest, '--video'], s)).out, /already there/);
  const hls = await stub(t, { ...plain('<track src="/a.vtt"><video src="/v/x.m3u8">'), 'talks.example.com/a.vtt': VTT });
  assert.match((await run([PLAIN, '--dest', path.join(tmpdir(), 'out'), '--video'], hls)).out, /only a stream \(m3u8\)/);
});

// --- the command -----------------------------------------------------------------

test('usage mistakes exit 2 and touch no network', async () => {
  for (const argv of [[], ['--nope', PAGE], [PAGE, PAGE], [PAGE, '--dest'], [PAGE, '--max-mb', '0'], [PAGE, '--list', '--video']]) {
    const r = await run(argv, { network: { resolve: () => assert.fail('looked a name up') } });
    assert.equal(r.status, 2, argv.join(' '));
  }
});

test('the installed command runs, and its help, man page and parser name the same options', () => {
  const r = spawnSync(process.execPath, [path.join(__dirname, 'ccgrab'), '--help'], { encoding: 'utf8' });
  assert.equal(r.status, 0);
  const man = fs.readFileSync(path.join(__dirname, 'man', 'ccgrab.1'), 'utf8').replace(/\\-/g, '-');
  for (const o of ['--list', '--video', '--notes', '--max-mb', '--dest', '--json', '--allow-repo-dest']) {
    assert.ok(r.stdout.includes(o), `help: ${o}`);
    assert.ok(man.includes(o), `man: ${o}`);
  }
  assert.equal(spawnSync(process.execPath, [path.join(__dirname, 'ccgrab'), 'http://localhost'.replace('localhost', '127.0.0.1')]).status, 2);
});

// --- hostile shapes ---------------------------------------------------------------

test('a page built to be slow to read is read in good time', () => {
  const began = Date.now();
  for (const unit of ['<script', '<script>', '<', '"gateContent', 'a.vtt?', '<input ', '{', 'window.uberdata = {', 'register ', '\\', '=', ':', '.vtt:', '<form>sign up ', '/']) {
    const html = unit.repeat(Math.floor(2_000_000 / unit.length));
    const u = new URL(PLAIN);
    const page = g.readPage(html, u);
    g.gateOf({ status: 200, url: u }, page, u);
    g.readGeneric(page);
  }
  assert.ok(Date.now() - began < 20000, `${Date.now() - began} ms`);
});

test('the shared text reader is not slowed by tags that never close', () => {
  const began = Date.now();
  files.xmlText('<'.repeat(2_000_000), ['a:p']);
  assert.ok(Date.now() - began < 5000);
});
