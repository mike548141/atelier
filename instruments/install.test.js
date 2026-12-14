'use strict';
// instruments/install: the ccpdf step (review CCR3), and choosing, refusing and
// removing links (board 480/010). The script is copied into a scratch tree with a
// stub `ccpdf/setup`, and run against a scratch prefix, so nothing here builds
// anything or touches the real ~/.local/bin.

const test = require('node:test');
const assert = require('node:assert');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { spawnSync } = require('node:child_process');

const INSTALL = path.join(__dirname, 'install');

function scratch() {
  const root = fs.realpathSync(fs.mkdtempSync(path.join(os.tmpdir(), 'install-test-')));
  const tree = path.join(root, 'instruments');
  fs.mkdirSync(path.join(tree, 'ccpdf'), { recursive: true });
  fs.copyFileSync(INSTALL, path.join(tree, 'install'));
  fs.chmodSync(path.join(tree, 'install'), 0o755);
  fs.writeFileSync(path.join(tree, 'ccpdf', 'pdfrender.swift'), '// source\n');
  const log = path.join(root, 'setup.log');
  fs.writeFileSync(path.join(tree, 'ccpdf', 'setup'), `#!/usr/bin/env bash\necho ran >> "${log}"\n`);
  fs.chmodSync(path.join(tree, 'ccpdf', 'setup'), 0o755);
  const bin = path.join(root, 'bin');
  fs.mkdirSync(bin);
  return { root, tree, log, bin, src: path.join(tree, 'ccpdf', 'pdfrender.swift') };
}

function run(s, extra = {}, args = []) {
  const env = {
    ...process.env, HOME: path.join(s.root, 'home'), XDG_BIN_HOME: s.bin,
    XDG_DATA_HOME: path.join(s.root, 'data'), CLAUDE_CONFIG_DIR: path.join(s.root, 'claude'), ...extra,
  };
  return spawnSync('bash', [path.join(s.tree, 'install'), ...args], { encoding: 'utf8', env });
}

const ran = (s) => fs.existsSync(s.log) && fs.readFileSync(s.log, 'utf8').trim().split('\n').length;
const setTimes = (p, ago) => { const t = new Date(Date.now() - ago); fs.utimesSync(p, t, t); };

test('install rebuilds an installed PDFKit renderer when its source is newer', () => {
  const s = scratch();
  const exe = path.join(s.bin, 'pdftoppm');
  fs.writeFileSync(exe, '#!/bin/sh\n# /System/Library/Frameworks/PDFKit.framework/PDFKit\n', { mode: 0o755 });
  setTimes(exe, 3600 * 1000);                       // built an hour ago, source just now
  const r = run(s);
  assert.equal(r.status, 0, r.stderr);
  assert.match(r.stdout, /renderer is older than its source/);
  assert.equal(ran(s), 1);
});

test('install leaves a current renderer alone', () => {
  const s = scratch();
  const exe = path.join(s.bin, 'pdftoppm');
  fs.writeFileSync(exe, 'PDFKit.framework\n', { mode: 0o755 });
  setTimes(s.src, 3600 * 1000);                     // source older than the binary
  const r = run(s);
  assert.equal(r.status, 0, r.stderr);
  assert.match(r.stdout, /renderer is current/);
  assert.equal(ran(s), false);
});

test('install never makes a first install, and says how', () => {
  const s = scratch();
  const r = run(s);
  assert.equal(r.status, 0, r.stderr);
  assert.match(r.stderr, /ccpdf is not installed/);
  assert.equal(ran(s), false);
  assert.ok(!fs.existsSync(path.join(s.bin, 'pdftoppm')));
});

test('install does not rebuild a link or a pdftoppm that is not the PDFKit renderer', () => {
  const link = scratch();
  const target = path.join(link.root, 'poppler-pdftoppm');
  fs.writeFileSync(target, 'PDFKit.framework\n', { mode: 0o755 });
  fs.symlinkSync(target, path.join(link.bin, 'pdftoppm'));
  assert.match(run(link).stderr, /is a link/);
  assert.equal(ran(link), false);

  const poppler = scratch();
  const exe = path.join(poppler.bin, 'pdftoppm');
  fs.writeFileSync(exe, '\x7fELF poppler\n', { mode: 0o755 });
  setTimes(exe, 3600 * 1000);
  assert.match(run(poppler).stderr, /not the PDFKit renderer/);
  assert.equal(ran(poppler), false);
});

test('a failing rebuild is a warning, not a failed install', () => {
  const s = scratch();
  fs.writeFileSync(path.join(s.tree, 'ccpdf', 'setup'), '#!/usr/bin/env bash\nexit 1\n', { mode: 0o755 });
  const exe = path.join(s.bin, 'pdftoppm');
  fs.writeFileSync(exe, 'PDFKit.framework\n', { mode: 0o755 });
  setTimes(exe, 3600 * 1000);
  const r = run(s);
  assert.equal(r.status, 0, r.stderr);
  assert.match(r.stderr, /rebuild failed/);
});

test('install links an instrument and its page, and never the modules it loads', () => {
  const s = scratch();
  fs.mkdirSync(path.join(s.tree, 'man'));
  for (const f of ['ccgrab', 'ccfiles.js', path.join('man', 'ccgrab.1')]) {
    fs.copyFileSync(path.join(__dirname, f), path.join(s.tree, f));      // keeps the mode, which is what decides
  }
  const r = run(s);
  assert.equal(r.status, 0, r.stderr);
  assert.ok(fs.lstatSync(path.join(s.bin, 'ccgrab')).isSymbolicLink());
  assert.ok(fs.lstatSync(path.join(s.root, 'data', 'man', 'man1', 'ccgrab.1')).isSymbolicLink());
  assert.ok(!fs.existsSync(path.join(s.bin, 'ccfiles.js')));
  // Through the link, it still finds the module beside the real file.
  const help = spawnSync(path.join(s.bin, 'ccgrab'), ['--help'], { encoding: 'utf8' });
  assert.equal(help.status, 0, help.stderr);
  assert.match(help.stdout, /ccgrab <url>/);
});

// Three made-up instruments, two with a page, and the menu folder.
function withTools() {
  const s = scratch();
  fs.mkdirSync(path.join(s.tree, 'man'));
  fs.mkdirSync(path.join(s.tree, 'atelier-menu'));
  for (const t of ['aa', 'bb', 'cc']) fs.writeFileSync(path.join(s.tree, t), '#!/bin/sh\n', { mode: 0o755 });
  for (const t of ['aa', 'bb']) fs.writeFileSync(path.join(s.tree, 'man', `${t}.1`), '.TH X 1\n');
  s.man = path.join(s.root, 'data', 'man', 'man1');
  s.skill = path.join(s.root, 'claude', 'skills', 'atelier');
  return s;
}
const ls = (d) => (fs.existsSync(d) ? fs.readdirSync(d).sort() : []);
const isLink = (p) => { try { return fs.lstatSync(p).isSymbolicLink(); } catch { return false; } };

test('install with names links only those, each with its page', () => {
  const s = withTools();
  const r = run(s, {}, ['aa', 'cc']);
  assert.equal(r.status, 0, r.stderr);
  assert.deepEqual(ls(s.bin), ['aa', 'cc']);
  assert.deepEqual(ls(s.man), ['aa.1']);
  assert.equal(isLink(s.skill), false);
  assert.equal(run(s, {}, ['atelier-menu']).status, 0);
  assert.equal(isLink(s.skill), true);
  assert.deepEqual(ls(s.bin), ['aa', 'cc'], 'a later choice takes nothing away');
});

test('install refuses a name or an option it does not know, and changes nothing', () => {
  for (const args of [['nope'], ['aa', 'nope'], ['--uninstall'], ['ccpdf'], ['install'], ['../aa']]) {
    const s = withTools();
    const r = run(s, {}, args);
    assert.equal(r.status, 64, args.join(' '));
    assert.match(r.stderr, /nothing was changed/);
    assert.deepEqual(ls(s.bin), []);
    assert.equal(fs.existsSync(s.man), false);
  }
  const s = withTools();
  const h = run(s, {}, ['--help']);
  assert.equal(h.status, 0);
  assert.match(h.stdout, /install --remove/);
  assert.deepEqual(ls(s.bin), []);
});

test('install leaves a working link to somewhere else, and replaces a dead one', () => {
  const s = withTools();
  const other = path.join(s.root, 'other-aa');
  fs.writeFileSync(other, '#!/bin/sh\n', { mode: 0o755 });
  fs.symlinkSync(other, path.join(s.bin, 'aa'));
  fs.symlinkSync(path.join(s.root, 'moved', 'bb'), path.join(s.bin, 'bb'));
  const r = run(s);
  assert.equal(r.status, 0, r.stderr);
  assert.match(r.stderr, /skip {2}aa .*already links to/);
  assert.equal(fs.readlinkSync(path.join(s.bin, 'aa')), other);
  assert.equal(fs.readlinkSync(path.join(s.bin, 'bb')), path.join(s.tree, 'bb'));
});

test('install --remove takes out every link into this folder and nothing else', () => {
  const s = withTools();
  const other = path.join(s.root, 'other');
  fs.writeFileSync(other, 'x');
  fs.writeFileSync(path.join(s.bin, 'mine'), 'x');
  fs.symlinkSync(other, path.join(s.bin, 'theirs'));
  fs.symlinkSync(path.join(s.root, 'gone'), path.join(s.bin, 'dangling'));
  assert.equal(run(s).status, 0);
  assert.equal(ls(s.bin).length, 6);
  const r = run(s, {}, ['--remove']);
  assert.equal(r.status, 0, r.stderr);
  assert.deepEqual(ls(s.bin), ['dangling', 'mine', 'theirs']);
  assert.deepEqual(ls(s.man), []);
  assert.equal(isLink(s.skill), false);
  assert.ok(fs.existsSync(path.join(s.tree, 'aa')), 'the instrument itself stays');
  const again = run(s, {}, ['--remove']);
  assert.equal(again.status, 0, again.stderr);
  assert.match(again.stdout, /0 link\(s\) removed/);
});

test('install --remove with names takes only those, a retired one included', () => {
  const s = withTools();
  run(s);
  fs.symlinkSync(path.join(s.tree, 'retired'), path.join(s.bin, 'retired'));
  const r = run(s, {}, ['--remove', 'aa', 'retired']);
  assert.equal(r.status, 0, r.stderr);
  assert.deepEqual(ls(s.bin), ['bb', 'cc']);
  assert.deepEqual(ls(s.man), ['bb.1']);
  assert.equal(isLink(s.skill), true);
});

test('install --remove knows its links when the clone was reached through a linked folder', () => {
  const s = withTools();
  const alias = path.join(s.root, 'alias');
  fs.symlinkSync(s.tree, alias);
  assert.equal(run({ ...s, tree: alias }).status, 0);
  assert.equal(fs.readlinkSync(path.join(s.bin, 'aa')), path.join(alias, 'aa'));
  run(s, {}, ['--remove']);
  assert.deepEqual(ls(s.bin), []);
});

test('install --remove leaves the built ccpdf renderer and says how to remove it', () => {
  const s = withTools();
  const exe = path.join(s.bin, 'pdftoppm');
  fs.writeFileSync(exe, 'PDFKit.framework\n', { mode: 0o755 });
  const r = run(s, {}, ['--remove']);
  assert.match(r.stderr, /still there: rm/);
  assert.ok(fs.existsSync(exe));
  assert.equal(ran(s), false);
});
