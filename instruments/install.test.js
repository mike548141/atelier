'use strict';
// instruments/install: the ccpdf step (review CCR3). The script is copied into a
// scratch tree with a stub `ccpdf/setup`, and run against a scratch prefix, so
// nothing here builds anything or touches the real ~/.local/bin.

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

function run(s, extra = {}) {
  const env = {
    ...process.env, HOME: path.join(s.root, 'home'), XDG_BIN_HOME: s.bin,
    XDG_DATA_HOME: path.join(s.root, 'data'), CLAUDE_CONFIG_DIR: path.join(s.root, 'claude'), ...extra,
  };
  return spawnSync('bash', [path.join(s.tree, 'install')], { encoding: 'utf8', env });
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
