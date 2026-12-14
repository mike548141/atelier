'use strict';
/*
 * ccfiles: putting something another person made onto this disk safely, and
 * reading the words out of it. Not a tool: ccmail, ccgrab and ccarchive load it.
 *
 * It holds one copy of each rule those tools used to hold apiece, or would have:
 * refusing a destination inside a git work tree, names and strings that cannot
 * lie to a terminal, a private write that never follows a planted link and never
 * overwrites, and the text of an Office file.
 */
const { spawnSync } = require('node:child_process');
const fs = require('node:fs');
const path = require('node:path');

const PRIVATE_FILE = 0o600;

// ---------------------------------------------------------------------------
// Names and strings that came from someone else
// ---------------------------------------------------------------------------

// Characters that can make a name lie about itself: the bidirectional controls
// (a right-to-left override shows "gpj.exe" as "exe.jpg") and the C0/C1
// controls (an escape sequence in a name is typed into the operator's terminal
// when the listing is printed).
const UNSAFE_NAME_CHARS = /[\/\\\x00-\x1f\x7f-\x9f\u061c\u200e\u200f\u202a-\u202e\u2066-\u2069]/g;

function printable(name) {
  return String(name || '').replace(UNSAFE_NAME_CHARS, '?');
}

function clipBytes(s, max) {
  const cps = Array.from(s);
  while (cps.length && Buffer.byteLength(cps.join('')) > max) cps.pop();
  return cps.join('');
}

// The same characters in a line of text (a subject, a title). Tabs survive:
// folded mail headers use them.
const UNSAFE_LINE_CHARS = /[\x00-\x08\x0a-\x1f\x7f-\x9f\u061c\u200e\u200f\u202a-\u202e\u2066-\u2069]/g;

function terminalSafe(s) {
  return String(s || '').replace(UNSAFE_LINE_CHARS, ' ');
}

function human(n) {
  if (!n) return '0 B';
  const u = ['B', 'KB', 'MB', 'GB'];
  let i = 0;
  let v = n;
  while (v >= 1024 && i < u.length - 1) { v /= 1024; i++; }
  return `${i === 0 ? v : v.toFixed(1)} ${u[i]}`;
}

// ---------------------------------------------------------------------------
// Where a file may land, and how it is written
// ---------------------------------------------------------------------------

// realpath of a path that may not exist yet: resolve the deepest ancestor that
// does, then re-append the rest. A guard that compares the unresolved string is
// bypassed by any symlink on the way in (review CC5).
function realpathNearest(p) {
  let head = path.resolve(p);
  const tail = [];
  for (;;) {
    try {
      return path.join(fs.realpathSync(head), ...tail.reverse());
    } catch {
      const up = path.dirname(head);
      if (up === head) return path.resolve(p);
      tail.push(path.basename(head));
      head = up;
    }
  }
}

// The git work tree `dir` sits in (its root), or null. A tool that writes other
// people's words refuses such a destination: a repo is one commit from
// publication. `dir` need not exist yet.
function insideGitWorkTree(dir) {
  let d = realpathNearest(dir);
  for (;;) {
    if (fs.existsSync(path.join(d, '.git'))) return d;
    const up = path.dirname(d);
    if (up === d) return null;
    d = up;
  }
}

// Create a file that did not exist, readable by the operator only. 'wx' fails
// on an existing path — a symlink included, even a dangling one — so a link
// planted in the destination cannot redirect the write (review CC5a). A name
// already taken gets a numeric suffix instead of an overwrite (CC6): two
// files called image.png in one fetch are two files. The one exception
// is a plain file already holding exactly these bytes (an earlier run), which is
// reused rather than duplicated. `claimed` holds the names this run has used.
function writePrivate(dir, name, buf, claimed) {
  const ext = path.extname(name);
  const stem = name.slice(0, name.length - ext.length);
  for (let n = 1; n <= 1000; n++) {
    const cand = n === 1 ? name : `${stem}-${n}${ext}`;
    if (claimed.has(cand)) continue;
    const file = path.join(dir, cand);
    let fd;
    try {
      fd = fs.openSync(file, 'wx', PRIVATE_FILE);
    } catch (e) {
      if (e.code !== 'EEXIST') throw e;
      let st;
      try { st = fs.lstatSync(file); } catch { continue; }
      if (st.isFile() && st.size === buf.length && fs.readFileSync(file).equals(buf)) {
        // A re-fetch is a use: renew the file's age so an expiry sweep counts
        // from now (review CCR4). lutimes never follows a link.
        try { const now = new Date(); fs.lutimesSync(file, now, now); } catch { /* best effort */ }
        claimed.add(cand);
        return file;
      }
      continue;
    }
    try { fs.writeFileSync(fd, buf); } finally { fs.closeSync(fd); }
    claimed.add(cand);
    return file;
  }
  throw new Error(`more than 1000 files share the name ${printable(name)}`);
}

// ---------------------------------------------------------------------------
// Office extraction — a zip of XML is not readable until it is unzipped
// ---------------------------------------------------------------------------

const OFFICE = {
  'application/vnd.openxmlformats-officedocument.wordprocessingml.document': 'docx',
  'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet': 'xlsx',
  'application/vnd.openxmlformats-officedocument.presentationml.presentation': 'pptx',
};

function officeKind(file, mimeType) {
  if (OFFICE[mimeType]) return OFFICE[mimeType];
  const ext = path.extname(file).toLowerCase().slice(1);
  return ['docx', 'xlsx', 'pptx'].includes(ext) ? ext : null;
}

// An encrypted container makes unzip ask the terminal for a password, which
// would hang a session with nothing printed: every call is bounded.
const UNZIP_MS = 60 * 1000;

function haveUnzip() { return spawnSync('unzip', ['-v'], { encoding: 'utf8' }).status === 0; }

function unzipEntry(file, entry) {
  const r = spawnSync('unzip', ['-p', file, entry], {
    encoding: 'utf8', maxBuffer: 256 * 1024 * 1024, timeout: UNZIP_MS,
  });
  return r.status === 0 ? r.stdout : null;
}

function unzipList(file) {
  // The default 1 MB stdout buffer is enough for almost any deck, and a deck
  // that exceeded it would come back with status != 0 and be read here as "no
  // slides" — an empty extraction reported as an empty document. Raised so the
  // listing is complete or the failure is real.
  const r = spawnSync('unzip', ['-Z1', file], { encoding: 'utf8', maxBuffer: 32 * 1024 * 1024, timeout: UNZIP_MS });
  return r.status === 0 ? r.stdout.split('\n').filter(Boolean) : [];
}

// A numeric character reference, decimal or hex. Out-of-range values stay as
// written rather than throwing on a hostile document.
function codePoint(n, original) {
  return Number.isInteger(n) && n >= 0 && n <= 0x10ffff && !(n >= 0xd800 && n <= 0xdfff)
    ? String.fromCodePoint(n) : original;
}

function xmlText(xml, blockTags) {
  if (!xml) return '';
  let s = xml;
  // Turn the tags that mean "new block" into newlines before stripping the
  // rest, or every paragraph in the document runs into one line.
  for (const t of blockTags) {
    s = s.replace(new RegExp(`</${t}>`, 'g'), '\n');
  }
  // `[^<>]`, not `[^>]`: a run of '<' with no '>' would otherwise be read again
  // from every one of them.
  s = s.replace(/<[^<>]+>/g, '');
  s = s.replace(/&lt;/g, '<').replace(/&gt;/g, '>')
       .replace(/&quot;/g, '"').replace(/&apos;/g, "'")
       .replace(/&#(\d+);/g, (_, d) => codePoint(Number(d), _))
       .replace(/&#x([0-9a-fA-F]+);/g, (_, h) => codePoint(parseInt(h, 16), _))
       .replace(/&amp;/g, '&');
  return s.replace(/[ \t]+\n/g, '\n').replace(/\n{3,}/g, '\n\n').trim();
}

// The parts of a deck with a given name, in number order ("slide10" after "slide2").
function deckParts(list, re) {
  return list.filter((e) => re.test(e)).sort((a, b) => Number(a.match(/\d+/)[0]) - Number(b.match(/\d+/)[0]));
}
const slideText = (xml) => xmlText(xml, ['a:p', 'a:br']);

// A deck's slides, in file order: their words, and whether the presenter hid the
// slide (it was then never shown).
function pptxSlides(file, list = unzipList(file)) {
  return deckParts(list, /^ppt\/slides\/slide\d+\.xml$/).map((e, i) => {
    const xml = unzipEntry(file, e);
    return { n: i + 1, text: slideText(xml), read: xml !== null, hidden: /<p:sld\b[^<>]*\bshow="(?:0|false)"/.test(xml || '') };
  });
}

// What a deck carries that its audience never saw: the speaker notes, and whether
// it holds review comments. `unread` counts the notes parts that could not be
// opened or are not named as expected: a caller deciding whether the file is safe
// to keep must treat them as notes, not as their absence.
function pptxPrivate(file, list = unzipList(file)) {
  const named = /^ppt\/notesSlides\/notesSlide\d+\.xml$/;
  const pages = deckParts(list, named).map((e, i) => ({ n: i + 1, xml: unzipEntry(file, e) }));
  const odd = list.filter((e) => /notesslide[^/]*\.xml$/i.test(e) && !named.test(e)).length;
  return {
    notes: pages.map((p) => ({ n: p.n, text: slideText(p.xml) }))
      .filter((x) => /[^\d\s]/.test(x.text)),     // a notes page always holds its slide number
    unread: odd + pages.filter((p) => p.xml === null).length,
    comments: list.some((e) => /(?:^|\/)comments\/./i.test(e)),
  };
}

function extractOffice(file, kind) {
  if (!haveUnzip()) {
    return { ok: false, why: 'unzip is not on PATH, so the container cannot be opened' };
  }
  if (kind === 'docx') {
    const text = xmlText(unzipEntry(file, 'word/document.xml'), ['w:p', 'w:br', 'w:tr']);
    return text ? { ok: true, text } : { ok: false, why: 'no readable document body found' };
  }
  if (kind === 'pptx') {
    const parts = pptxSlides(file).map((s) => `--- slide ${s.n} ---\n${s.text}`);
    return parts.length ? { ok: true, text: parts.join('\n\n') } : { ok: false, why: 'no slides found' };
  }
  if (kind === 'xlsx') return extractXlsx(file);
  return { ok: false, why: `no extractor for ${kind}` };
}

function extractXlsx(file) {
  // Cell values in an .xlsx are mostly indices into one shared string table, so
  // the table has to be read before any sheet makes sense.
  const sharedXml = unzipEntry(file, 'xl/sharedStrings.xml') || '';
  const shared = [];
  for (const m of sharedXml.matchAll(/<si>([\s\S]*?)<\/si>/g)) {
    shared.push(xmlText(m[1], []).replace(/\n/g, ' ').trim());
  }
  const sheetNames = new Map();
  const wb = unzipEntry(file, 'xl/workbook.xml') || '';
  let n = 1;
  for (const m of wb.matchAll(/<sheet\b[^>]*name="([^"]*)"/g)) sheetNames.set(n++, m[1]);

  const sheets = unzipList(file)
    .filter((e) => /^xl\/worksheets\/sheet\d+\.xml$/.test(e))
    .sort((a, b) => Number(a.match(/\d+/)[0]) - Number(b.match(/\d+/)[0]));

  const out = [];
  for (const [i, s] of sheets.entries()) {
    const xml = unzipEntry(file, s);
    if (!xml) continue;
    const rows = [];
    for (const rm of xml.matchAll(/<row\b[^>]*>([\s\S]*?)<\/row>/g)) {
      const cells = [];
      for (const cm of rm[1].matchAll(/<c\b([^>]*)>([\s\S]*?)<\/c>/g)) {
        const attrs = cm[1];
        const inner = cm[2];
        const type = (attrs.match(/\bt="([^"]*)"/) || [])[1];
        const vRaw = (inner.match(/<v>([\s\S]*?)<\/v>/) || [])[1];
        let value = '';
        if (type === 's' && vRaw !== undefined) value = shared[Number(vRaw)] ?? '';
        else if (type === 'inlineStr') value = xmlText(inner, []).replace(/\n/g, ' ').trim();
        else if (vRaw !== undefined) value = vRaw;
        cells.push(value);
      }
      while (cells.length && cells[cells.length - 1] === '') cells.pop();
      if (cells.length) rows.push(cells.join('\t'));
    }
    if (rows.length) {
      out.push(`--- sheet: ${sheetNames.get(i + 1) || `sheet${i + 1}`} ---\n${rows.join('\n')}`);
    }
  }
  return out.length ? { ok: true, text: out.join('\n\n') } : { ok: false, why: 'no cell data found' };
}

module.exports = {
  UNSAFE_NAME_CHARS, UNSAFE_LINE_CHARS, printable, terminalSafe, clipBytes, human,
  realpathNearest, insideGitWorkTree, writePrivate,
  officeKind, extractOffice, extractXlsx, xmlText, haveUnzip, unzipList, pptxSlides, pptxPrivate,
};
