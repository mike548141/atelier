# Cold pass — `ccarchive` encrypts the archive at rest, and the in-process reader every other tool opens it with (`160/2240`, for `210/020`)

**Status: QUEUED 2026-12-20 UTC — briefed, not run. Waiting on the principal's approval of the
review tier (Fable); no pass, no review-tier model and no cold read has been started.**
Briefed 2026-12-20 UTC by a headless brief-writer (this brief-writer, Opus 5.5, transcript
`e558077c`; no session id was set in its environment), started by a fleet health sweep.
**Board:** `docs/roadmap/160-doctrine-review-owed/2240-ccarchive-encryption-at-rest.md`

**Pass type:** code and design cold pass, per `docs/method/REVIEW.md` rule 4 (the pointer's own
words). The subject is first-of-kind crypto in this repo: a format reader written here, a writer
that shells out to `age`, a key set-up, a one-way conversion of an existing archive, and the
read path of every tool that opens the archive.
**Tier:** Fable, the newest version, checked at selection by whoever takes the pass. A session
that cannot run on it stops (rule 4).
**Finding prefix:** `EAR` (no use under `docs/reviews/` or `docs/roadmap/` when this brief was
written); confirm it is still free and say so in the verdict.
**Size of this pass:** large. About 356 lines of `instruments/ccage.js` and 188 of its test, a
700-line change to `instruments/ccarchive`, 136 lines of `instruments/ccstore.js`, small hunks in
`ccrepo` and `cctranscript`, 689 lines of `ccarchive.encryption.test.js`, a 62-line test stand-in
for `age`, two binary fixtures, about 270 lines of man page and a 96-line design section.

**Why it earns a review.** Files written once encrypted open only with these keys and this
format, for as long as the archive is kept, and the archive is the only copy of every session
once Claude Code prunes its own logs. The worst failure is **a conversion or a run that removes
or replaces a plain copy whose encrypted copy cannot be opened later** (a reader or writer bug,
a key that was never what it seemed, a spare key that was never proved per file), so a whole
history is gone and nothing says so until a restore. The second worst is **an archive believed
encrypted that is not**: plaintext left on disk, in a temp file, a kept version, a ledger or a
cloud copy, or a run that quietly writes plain. The tests run on made-up stores on one disk with
keys present, and in CI against a stand-in for `age` built on the same reader; a lost key, a
synced folder that evicts files, a second machine on an older version and a power cut between
rename and index are outside them, and normal use shows none of it until a restore.

## Spawn provenance

- **Author of the work under review:** queue run `4817868d` (Opus 5.5 orchestrator) and the
  Opus 5.5 worker it started for `210/020`, which built `3ceef0da`, `da7c3036`, `85eec443`,
  `95f56c86`, `d2c36bee` and `6cea05bf`; the orchestrator's `cc620409` lands the pointer. Per
  the pointer `160/2240`, which that run authored. Whoever spawns the pass confirms the worker's
  id from the `210/020` claim history before spawning, and bars any session it finds there.
- **Who wrote this brief:** this brief-writer (Opus 5.5), a headless session a fleet health
  sweep started in this repo's worktree. It wrote no part of the delta. **Off-tier for review,
  disclosed: the brief-writer forms no finding and writes no severity**, ran no review, used no
  Fable model, and stops after writing.
- **Barred from running or orchestrating this pass:** this brief-writer (transcript
  `e558077c`); queue run `4817868d`, every worker it started and everything they started or
  instructed; the session that started this brief-writer (below).
- Started by: 5ec7b52c
- **Contact, disclosed (rule 4):** the brief-writer's only instruction came from its launch
  prompt (the item number, the method, landing steps, where the held sibling goes, and the first
  line of the item quoted as the words that make the review owed). It carried no framing of the
  delta beyond that. No author session contacted it.
- **Who reviews:** a fresh Fable session started for this pass alone, by a session that passes
  rule 4's criterion. An off-tier orchestrator may hold the context partition and commit the
  records only if it forms no finding, writes no severity, and is disclosed in the claim, the
  pointer and the verdict, with its spawn prompt, barred-set choice and release message in the
  verdict's provenance (path placeholders in this public repo).
- ⚠️ **Brief-writer's exposure, disclosed** (author-account material met before writing): its
  launch prompt; `CLAUDE.md`; the review skill's `brief.md`; **the items `160/2240` and
  `210/020` whole, including the build's three bar answers, its account of what was built and
  its list of what is left**; `210/030` and `210/240` (the principal's answer and charter,
  quoted below); `grep` hits for `CB` lines in `160/1240` and for `ccarchive` in `420/060` (none);
  **the message body of `deaa348a`** (a later `160/1240` repair to `ccarchive`, not this delta),
  read through plain `git show`; the delta read body-free (`git show --format=` and `--stat
  --format=%s`, and `coldsweep --commit`); `ccarchive.encryption.design.md` §§ 12–15; the man
  page's ENCRYPTION section; the 2026-12-20 queued brief
  `2026-12-20-1558-adopt-the-way-in-for-a-stranger-cold.md` (no verdict yet) for house form; the
  failing log of the latest CI run on `main`; live runs of the re-run lines below, and three
  repeat runs of one encryption test. It opened no verdict file. Its harness also loaded
  user-level instruction files holding private context this brief does not carry. Everything
  evaluative it formed is in the held sibling.

## The acceptance test

The standard, in the principal's words, is his charter for the tool (`210/240`, 2026-10-05):
*"We encrypt the archive data for confidentially, especially since all sorts of things can end
up in the transcripts content"*, beside *"We sign the data in the archive for integrity"*,
*"Storage types handled like iCloud that may take data off the device and leave a file stub"*
and *"We do it all in a way that makes it efficient and effective to use the archive with other
tools like ccrepo and cctranscript"*. The crypto source is 💬 his **answer** to options (not a
ruling), recorded in `210/030`: *"Write with 'age', read in-house (Recommended)"*. Judge also
against:

- `instruments/ccarchive.encryption.design.md` §§ 1–14, the decided design (2026-07-26), and
  above all § 12, *What DONE looks like*: eleven conditions, each written as a test that can
  fail. § 15 is the build's own account and is delta, not standard.
- `docs/method/SECRETS.md` (key handling, never printing a secret) and `docs/method/STORAGE.md`
  where they bear on an identity file and an archive at rest.
- `REVIEW.md` rule 4 as a whole. V1: no claim in § 15, the man pages, `instruments/README.md` or
  the changelog stronger than what the code and tests show.

## What the work is

The pointer names its delta as the paths `instruments/ccage.js`, `instruments/ccage.test.js`,
`instruments/fixtures/age/`, `.leakscanbinaries`, `instruments/ccarchive`,
`instruments/ccarchive.encryption.test.js`, `instruments/ccarchive.encryption.design.md` § 15,
`instruments/man/ccarchive.1`, `instruments/ccstore.js`, `instruments/ccstore.test.js`,
`instruments/ccrepo`, `instruments/cctranscript`, their two man pages, `instruments/README.md`,
`tools/test_one_module.py` and `CHANGELOG.md`, over "the commits that build `210/020`, up to and
including the commit that lands this pointer", and leaves `instruments/ccclose`'s own lines to
`160/2180`. Resolved by the brief-writer:

- **`3ceef0da`** — `instruments: read the archive's encrypted files in-process`: `ccage.js`, its
  test, the two `.age` fixtures, `.leakscanbinaries`, `tools/test_one_module.py`.
- **`da7c3036`** — `instruments: read encrypted archive mirrors in every reader`: `ccstore.js`,
  `ccrepo`, `cctranscript` (and four lines of `ccclose`, which are `160/2180`'s).
- **`85eec443`** — `ccarchive: encrypt the archive at rest, once it is set up`.
- **`95f56c86`** — `ccarchive: test the encryption end to end, and fix what that found`: the
  end-to-end test, `fixtures/age/stand-in.js`, and fixes in `ccarchive`, `ccage.test.js` and
  `ccstore.test.js`.
- **`d2c36bee`** — `docs: say how to encrypt the archive, and what was built`: design § 15, the
  man pages, `instruments/README.md`, the changelog, one line of `cctranscript`. Its board file
  is barred until phase 2 (below).
- **`cc620409`** — `board: release 210/020 and queue its cold pass (160/2240)`: board files
  only; nothing in it is delta.
- **`6cea05bf`** — `ccarchive: let the encryption tests find the stand-in in their own process`:
  two lines of the end-to-end test, landed after the pointer. **Read as in scope by this brief**:
  it is on a delta path and finishes the build's test.

First confirm your tree holds the delta, then read it body-free:

```
for c in 3ceef0da da7c3036 85eec443 95f56c86 d2c36bee cc620409 6cea05bf; do
  git merge-base --is-ancestor $c HEAD; echo "$c exit=$?"; done
for c in 3ceef0da da7c3036 85eec443 95f56c86 d2c36bee 6cea05bf; do
  python3 tools/coldsweep.py --root . --commit $c; done
```

Plain `git show` is barred: it prints the message body before the diff, and reading is atomic
(rule 1). `coldsweep` leaves the board files of `d2c36bee` and `cc620409` out by default; do not
name them with `--path` before phase 2.

**Later commits on the delta paths.** `git log --oneline 6cea05bf..HEAD -- instruments/ccage.js
instruments/ccage.test.js instruments/fixtures/age instruments/ccarchive
instruments/ccarchive.encryption.test.js instruments/ccarchive.encryption.design.md
instruments/man/ccarchive.1 instruments/ccstore.js instruments/ccstore.test.js instruments/ccrepo
instruments/cctranscript` listed, at `fd2aa3fa` (the HEAD this brief was written at), one commit:
`deaa348a` (`ccarchive: keep the rollback record under the named destination too`, a repair
under another item that touches `ccarchive`, its test and man page). Other sessions were
repairing review findings in this repo when this brief was written, so list again at your HEAD.
Judge the subject as it stands there: read the files whole, attribute every line you judge (`git
blame`), and say in your scope line which later commits you met. A later commit that changes,
undoes or contradicts a line this delta wrote, or a claim § 15 makes, is in scope; read its diff
body-free with `coldsweep --commit`.

**Read whole, at your HEAD, as the subject:** `instruments/ccage.js`, `instruments/ccage.test.js`,
`instruments/fixtures/age/stand-in.js`, `instruments/ccarchive.encryption.test.js`,
`instruments/ccstore.js`, design § 15 and the man page's ENCRYPTION section; in `ccarchive`,
everything the delta added or changed (`git blame` to find it; start at `policyOf`,
`agreedPolicy`, `runPosture`, `encryptSetup`, `encryptOff`, `convertArchive`, `verifyArchive`,
the write path, the intent journal and `sweepSecondCopies`). Read as context: the age v1 format
specification (`age-encryption.org/v1`, the C2SP text) and the design §§ 1–14.

## The claims the delta makes

Extracted from the delta, not evaluated here. They are the author's claims to test, not settled
scope. Name your own load-bearing assumptions first (lens 1).

1. **Off until set up.** An archive never set up is written exactly as before, plus one line on
   standard error per run and one in `--verify`. Nothing makes a key unasked.
2. **Set-up proves before it switches on.** `--encrypt-setup` refuses one key unless
   `--no-break-glass`; makes or reuses a 0600 identity; encrypts a multi-part sample with the
   real `age` to every recipient and opens it with each identity alone, with `ccage.js` and with
   `age`, before anything is turned on; never shows a key; refuses to keep an identity in the
   archive or a git work tree; makes no new key when files are already encrypted to a missing
   one; says when a recipient was given only as a public half and so was not proved.
3. **The writer holds no secret.** A run needs only the recipients, so a scheduled run works with
   the identity absent; no transcript text reaches the disk, because the gzip goes to `age`
   through a pipe and only ciphertext reaches the temp file.
4. **Never falls back to plain.** With `age` missing or failing a run exits 2 and writes nothing
   in plaintext; `--plaintext` is refused on an encrypted archive; `--encrypt-off` is the
   opt-out.
5. **Recipients come from the signed index only.** `RECIPIENTS` is for people; a private note on
   the machine that set it up refuses any run whose index disagrees with it (a fresh index, an
   older one put back, a key added, a posture dropped), even after `--rekey
   --accept-unverified`.
6. **Integrity stays keyless.** The index records the sha256 of each file's encrypted bytes
   beside that of its text; `--verify`, `--audit` and `restore --delta` need no identity;
   `--verify --deep` opens every file and catches a false file encrypted by someone with the
   public key; an older file or a whole older archive put back is caught though it decrypts.
7. **Conversion is safe and resumable.** `--encrypt-archive` previews; `--apply` checks each
   file against its signed record, encrypts, reads back, opens to the same bytes, saves the
   index naming the new file, and only then removes the plain copy; a failing file is named and
   left; a stop at any file leaves an archive that opens and a run that goes on; `_untrusted/` is
   converted byte for byte; evicted files are left unless `--materialise`; exit 1 while anything
   is plain; `--decrypt-archive` round-trips to the same files.
8. **The hardening's surfaces are all kept** (`_versions/`, `_anomalies/`, `_untrusted/`, the
   intent journal, atomic rename, index sizes and times, the HMAC, the rollback record,
   `--rekey`, evicted mirrors), each by the rule in § 15's table, each with a test.
9. **The reader is strict.** `ccage.js` opens age v1 binary files with X25519 recipients only,
   refuses by throwing on any malformed header, wrong MAC, chunk out of place, missing last
   chunk or trailing bytes, and never returns partial plaintext; `decryptPrefix` returns only
   whole, authenticated parts; 66 of the public C2SP/CCTV vectors that apply were run once,
   every good one opened and every bad one refused (two under a different error class).
10. **Readers agree and never under-report.** `ccrepo` (table, CSV) and `cctranscript` give
    byte-identical output over an encrypted archive with no `age` installed; `ccrepo --json`
    gains `meta.encryptedUnread`; every archive reader prints how many encrypted files it could
    not read, and a session read while the key was away is not remembered as empty.
11. **Both spellings at once.** A name present as `.gz` and `.gz.age` is listed once: the newer,
    or the plain one when the times are equal.
12. **Getting it back.** The restore drill passes with the break-glass key alone, and the
    commands in `HOW-TO-DECRYPT.txt` open the archive with no `ccarchive`.
13. **Measured.** The overhead table in § 15 (about 14 ms a file more on a first run, unchanged
    runs untouched, `--verify` faster).
14. **Tested where `age` is absent.** CI runs the end-to-end test against `stand-in.js`, and
    `ccage.test.js` holds the stand-in to the real `age` where that is installed.

## Load-bearing assumptions to attack

Damage each with a probe or confirm it by re-driving; do not reason about it.

- **A1.** `ccage.js` accepts exactly the X25519 age v1 files the reference `age` accepts and
  refuses every one it refuses: re-run the CCTV vectors (fetch read-only into your scratchpad),
  explain the two different-class refusals, and fuzz the header and chunk parser against `age
  -d` on the same inputs.
- **A2.** No plaintext transcript byte reaches any disk on an encrypted archive: not the dest
  tree, a temp file, `_versions/`, `_anomalies/`, the intent journal, a lock or note file,
  `ccrepo`'s ledger or any cache, nor any output a scheduled run logs; including when `age`
  dies mid-pipe and when the run is killed at each step. Grep a scratch dest and `HOME` for a
  marker string after each probe.
- **A3.** Every plain copy a conversion or a run removes has an encrypted copy that opens with
  each key a restore may depend on, the break-glass key alone included, not only the key on this
  machine; and no sequence of runs, conversions and kills removes a copy whose replacement is
  absent, unreadable or not the recorded bytes.
- **A4.** A writer to the archive folder (the adversary the man page names) cannot make a run
  or a reader accept bytes the signed index does not vouch for through the encrypted path: a
  plain `.gz` planted beside a `.gz.age`, newer or with an equal time; a `.gz.age` made with the
  public recipients; an edited `RECIPIENTS` or `HOW-TO-DECRYPT.txt`; a changed `policy`. Say
  which of these the readers (`ccrepo`, `cctranscript`, `ccclose`) are meant to resist and which
  only `--verify` is, and whether the man page says so truly.
- **A5.** The identity is 0600 from the moment it exists, is never written over (check the
  installed `age-keygen -o` against an existing file), is never printed or quoted in an error,
  and cannot land in the archive or a git work tree through a symlink, a relative path or
  `$CCARCHIVE_KEYFILE`; and `$CCARCHIVE_IDENTITY`, `$CCARCHIVE_AGE`, the note's recorded binary
  and `PATH` order cannot point a scheduled run at a binary or a key its operator did not set up.
- **A6.** The posture fails closed: every disagreement between index and note is refused, and a
  machine with no note (one that did not run set-up, which keeps a note on its first run) cannot
  be made to adopt an altered posture or an added recipient as its note.
- **A7.** A stop at any instant (kill, power cut between rename and index save, a full disk)
  during a run, a set-up or a conversion leaves an archive that opens with the keys and a
  journal the next run repairs with no key, and loses no file.
- **A8.** An older `ccarchive` (the one before `85eec443`) meeting an encrypted archive neither
  deletes, overwrites nor sets aside the `.gz.age` files, and what it does is what the man page
  warns of. Probe it: run `git show 3ceef0da^:instruments/ccarchive` from your scratchpad against
  a scratch encrypted archive.
- **A9.** The tests red when the code is wrong: mutate scratch copies of `ccage.js` (a nonce, the
  last-chunk flag, the MAC range), of `seal` and of `convertArchive` (remove before the index is
  saved, skip the read-back) and see the suite fail in both its modes, real `age` and
  `CCARCHIVE_TEST_STANDIN=1`; say what the CI mode can and cannot catch, given that the stand-in
  is built on the reader it is meant to check, and that the `needsAge` tests skip where `age` is
  absent.
- **A10.** The reader-parity and never-fewer claims hold on archives that are part plain and part
  encrypted, with some files locked and some damaged, and the `ccrepo` ledger does not carry a
  locked file's absence forward once the key is back.

## Scope

The widest the work admits: intent, decisions, assumptions, design, docs, code, test code and
live behaviour. The lenses organise it; they do not bound it. Anything not named a non-goal is
in scope, and a non-goal that fences off the risk is a finding.

**Non-goals:** turning encryption on for the real archive, converting it and the restore drill
on it (the operator's own steps; judge only whether the docs give them truly and completely);
doctrine placement (design § 13, left undecided; judge whether its absence is stated honestly);
`instruments/ccclose`'s own lines (`160/2180`); the earlier hardening of `ccarchive` (`160/1240`,
`160/2200`) except where this delta changes, relies on or contradicts it; the design's § 14
exclusions (the live store, file-name hiding, the index left in the clear), beyond whether the
man page states each.

## The four lenses

1. **Approach & assumptions.** Is C′ (write with `age`, read in-house) sound as built, given that
   the in-house half is now also what CI tests the writer with? Is "off until set up" a sound
   reading of the design's "secure by default", and is the plaintext warning loud enough to carry
   it? Is a per-machine private note the right guard against an index that changes the posture,
   and what does it cost a second machine? Is per-file `age` with the index in the clear the
   right granularity against the adversaries the man page names (a reader of the folder or its
   cloud account; a writer to the volume)?
2. **Correctness & quality.** Re-drive claims 1–14 and § 12's eleven conditions, each in a
   scratch world: `HOME`, `CLAUDE_CONFIG_DIR`, `CCARCHIVE_DEST`, `CCARCHIVE_KEYFILE`,
   `CCARCHIVE_IDENTITY` and `CCARCHIVE_SCHEDULER_LOG` all under your scratchpad. Probe the edges:
   a file of exactly 64 KiB and of 0 bytes; an identity file with comments, CRLF or two keys; a
   break-glass path on a file system without modes; a run with `age` on `PATH` but not where the
   note says; equal-mtime twins; a conversion killed at each step (`CCARCHIVE_TEST_FAIL_AFTER`).
3. **Completeness / harvest.** Every surface that states how encryption works (design § 15, the
   man pages of `ccarchive`, `ccrepo` and `cctranscript`, `instruments/README.md`, `--help`, the
   changelog, `HOW-TO-DECRYPT.txt`, `RECIPIENTS`) agrees with the others and with the code (V3,
   V4). Every reader of the archive in the repo goes through `ccstore.js` (search for `.jsonl.gz`
   and `CCARCHIVE_DEST` outside it). Whether anything a restore, a key change or a second machine
   needs is missing.
4. **Security & privacy**, mandatory: at design altitude, the threat model the man page states
   against what the code resists (confidentiality from a folder or cloud reader; integrity
   against a volume writer; key loss), checked against an open catalogue (OWASP ASVS, its
   stored-cryptography and data-protection chapters), not recalled. At code altitude: the AEAD
   use (nonce,
   key derivation, MAC range, constant-time compare), parsing of hostile files, process spawning
   and argument handling for `age` and `age-keygen`, file modes and symlinks, and what errors
   print. Aim `/security-review` at the delta by reproducing it in a scratch clone (`git diff
   3ceef0da^ 6cea05bf -- <the delta paths>` applied to a branch at `3ceef0da^`), as *House rules*
   says; weigh a clean pass over the markdown as nothing.

Run the standing checklist V1–V7 unasked (`REVIEW.md` § *The standing checklist*).

## Re-run obligation

Re-run, do not read. The brief-writer ran each line once, on 2026-12-20 UTC, at HEAD `fd2aa3fa`,
from the worktree root, under `nice`, with Node v24.18.0, `age` v1.3.1 and Python 3.14.6 on
`PATH`; its results are in the held sibling. Read exit codes explicitly. Check `uptime` first (the
load average was about 10 on 12 cores when these ran); run one heavy process at a time, with a
long timeout (the end-to-end file took about a minute with the real `age`, longer with the
stand-in). **Run the end-to-end file at least three times in each mode** and report every tally,
not only the last.

```
nice -n 10 node --test --test-concurrency=1 instruments/ccage.test.js; echo "exit=$?"
nice -n 10 node --test --test-concurrency=1 instruments/ccarchive.encryption.test.js; echo "exit=$?"
CCARCHIVE_TEST_STANDIN=1 nice -n 10 node --test --test-concurrency=1 \
  instruments/ccarchive.encryption.test.js; echo "exit=$?"
nice -n 10 node --test --test-concurrency=1 instruments/ccstore.test.js; echo "exit=$?"
nice -n 10 node --test --test-concurrency=1 instruments/ccrepo.test.js; echo "exit=$?"
nice -n 10 node --test --test-concurrency=1 instruments/cctranscript.test.js; echo "exit=$?"
nice -n 10 node --test --test-concurrency=1 instruments/ccarchive.test.js; echo "exit=$?"
python3 tools/checklist.py --root . \
  --brief docs/reviews/2026-12-20-1623-ccarchive-encryption-at-rest-cold.md \
  --commit 3ceef0da --commit da7c3036 --commit 85eec443 --commit 95f56c86 \
  --commit d2c36bee --commit cc620409 --commit 6cea05bf; echo "exit=$?"
```

The last line is the reviewer's checklist: work through what it prints.

**Live, read-only:** `age --version`; fetching the C2SP/CCTV age vectors from their public
repository into your scratchpad (a read; nothing is sent but the request). **Re-measure** a
subset of § 15's table on a made-up corpus in your scratchpad, or say why not. **NOT RUN, and
not to be run:** `ccarchive` with any flag against the real `~/.claude`, the real archive or its
default destination; `--encrypt-setup`, `--encrypt-archive`, `--decrypt-archive` or
`--encrypt-off` anywhere but a scratch world; `--install-schedule`; anything that writes to the
real keychain. Say in the verdict what each would have shown and why it was not run.

## House rules for this run

- **Live systems:** read-only. A check that needs a write is marked NOT RUN, with why. No push,
  no write to GitHub, no write to any child.
- 🛑 **Never run `ccarchive` without the scratch environment.** With no `CCARCHIVE_DEST` and
  `HOME` it reads the real session store and writes the real archive. Every probe sets the six
  variables in lens 2, and `CCARCHIVE_SCHEDULER_LOG`, to paths under your scratchpad, deleted
  when you finish. Run `instruments/<x>` from your worktree, never an installed tool by bare name.
- **Never print a secret** or any personal data. Identities you make are throwaway, made in the
  scratch world, never quoted in the verdict.
- Name your own review worktree in the verdict. It is read-only to you except for THIS file.
  Other sessions may be live on this machine: touch nothing outside your worktree and scratchpad.
  Child repos are read-only and reported by count only, never by name or path.
- One heavy process at a time, foreground, with a long timeout.
- `/security-review` reads the session's pending diff, not this delta. Aim it at the code by
  reproducing the diff in a scratch clone, or discharge it by grounds and do the code-altitude
  read by hand, never with this brief or its sibling dirty.
- This pass is pending while you run it: anything you write to the session log, the pointer or a
  commit subject before phase 2 names the sibling by file only.
- Absolute ISO 8601 dates from `date -u`; prose wrapped at ≤ 100 columns; NZ English. This repo
  is PUBLIC: quote no secret, email address, private repo name or path, and name no child.
- Rule 3: the findings are the principal's to decide; nothing is applied by the pass.
- Review deep, not fast: a finding needs a probe or a re-driven claim behind it.

**Reviewer's start-up reading:** skip the session-log step of the repo's read order; the log is
on rule 2's barred list.

## Deferred reading — do not open before your findings are durably written
<!-- reviewscan:allow:deferral: this section BARS reading and carries no deferred content; the deferred material lives in the held sibling under the rule-1 split, released only after the reviewer's phase-1 findings are committed -->

Rule 2 bars until phase 2: `docs/sessions/`, `docs/roadmap/990-done-before-the-split/`, every
prior verdict in `docs/reviews/` (the earlier `ccarchive` passes included), every delta commit's
message body (and that of `deaa348a`), every item under `docs/roadmap/160-doctrine-review-owed/`
beyond its title (this pass's pointer, `160/1240`, `160/2180` and `160/2200` included), and
`docs/roadmap/210-instruments-open-features/020-ccarchive-encryption-at-rest-build-not-started.md`
beyond its first line: it carries the build's account, its bar answers and its list of what is
left. Of `210/030` and `210/240`, read only the principal's words quoted above.

The held sibling, `atelier--2026-12-20-1623-ccarchive-encryption-at-rest-cold.deferred.md`, is
kept outside the tree and released to you once your findings are committed. The delta's own
comments, docstrings, man text, design § 15 and changelog lines carry the author's account of
why; they are the delta, and reading the delta is never barred.

Sweep with `coldsweep`, never a hand-written exclusion:

```
python3 tools/coldsweep.py --root <your-worktree> \
  --also-exclude docs/roadmap/160-doctrine-review-owed \
  --also-exclude docs/roadmap/210-instruments-open-features/020-ccarchive-encryption-at-rest-build-not-started.md \
  "gz\.age|ccage|encryptedGap|CCARCHIVE_IDENTITY|encrypt-setup"
```

`--include-barred` only with disclosure in the verdict.

## Process

1. Confirm the delta is in your tree (`merge-base`, above), pin your HEAD, reproduce the floor and
   the re-run lines.
2. Phase 1: name your load-bearing assumptions, work the four lenses and V1–V7, and write your
   findings, numbered `EAR1`… , each with its evidence and a counselled fix, below a divider in
   this file. Commit them. That commit is the point after which deferred material may be read.
3. Phase 2: open the barred items, then the released sibling. Reconcile: say for each seeded
   question whether your findings already answer it, and add any finding it surfaces as formed at
   reconcile. Fold the sibling below the verdict, verbatim.
4. Close with **Sound**, **Sound with findings** or **Not ready to use** (`REVIEW.md` § *The
   lifecycle* step 3), naming each finding's class (issue, or which kind of risk) as § *When a
   finding is fixed before use* asks. Record your method beside the findings: what you examined,
   in what order, for which check, each with its exact command or file and line and its result,
   and what you left out and why. The findings are the principal's to decide (rule 3).
