# Cold pass — `ccarchive` encrypts the archive at rest, and the in-process reader every other tool opens it with (`160/2240`, for `210/020`)

**Status: VERDICT 2026-12-27 UTC — Not ready to use (for encrypting a real archive; sound to
leave switched off): 2 MAJOR, 3 MODERATE, 9 MINOR, 3 NIT (EAR1–EAR17; EAR16 and EAR17 formed at
reconcile). Both acts are below the divider; the findings wait on the principal's rulings
(rule 3) and nothing is applied.** Queued 2026-12-20 UTC; approved for the drain and run on the
review tier (Fable) 2026-12-27 UTC.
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

The held sibling, `atelier--2026-12-20-1623-ccarchive-encryption-at-rest-cold.deferred.md`, was
kept outside the tree and released to the reviewer once its findings were committed; it is now
folded below the verdict, verbatim (*Deferred sibling, folded below the verdict*). The delta's own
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

---

# Verdict, act 1 — the reviewer's own findings (2026-12-27 UTC)

**Verdict so far: Not ready to use** as the way to encrypt a real archive, for the two MAJORs
below (EAR1, EAR2). Left switched off, as it is on every archive today, the delta changes
nothing but one reminder line a run, and that state is sound. Act 2 (the barred items and the
held sibling) is not done; this verdict may move there, and act 2 says so if it does.

**Tally:** 15 findings: 2 MAJOR, 3 MODERATE, 8 MINOR, 2 NIT. Scale used: MAJOR, the work must
not be relied on until it is fixed; MODERATE, a stated guarantee or gate does not hold in a
case shown; MINOR, wrong or missing, bounded harm; NIT, wording or a detail.

## Provenance (rule 4, V7)

- **Reviewer:** a fresh session started for this pass alone. The model it finds itself running
  as: Fable 5.2, model id `claude-fable-5-2` (the review tier; stated by its harness).
- **Spawned by:** the per-pass orchestrator, headless Opus 5.5 session `f96556b5`, started for
  this pass by drain session `6c31d9bd-5900-4cce-9a86-bbf09fc0defb`. Off-tier, disclosed: it holds
  the context partition and commits the records; it formed no finding and wrote no severity. No
  barred session (`e558077c`, `5ec7b52c`, queue run `4817868d` or a worker of it) started or
  instructed this reviewer, by the orchestrator's statement below. No session contacted the
  reviewer during act 1.
- **Review worktree:** `<WORKTREE>`, the drain's worktree for this pass, at HEAD `180f133b`
  (pinned). Read-only to the reviewer except this file. Scratch worlds under `<SCRATCH>`; the
  running log at `<REVIEW_LOG>`, outside the repo.
- **Paths:** every absolute path in the quoted prompt is replaced by its placeholder
  (`<WORKTREE>`, `<REVIEW_LOG>`, `<SCRATCH>`), so the prompt's own definition lines read as
  identities. The prompt is re-wrapped to this file's width; its words are unchanged.
- **The spawn prompt, verbatim** (it carries the barred-set choice):

> You are the cold reviewer for one rule-4 review pass in the public repo `mike548141/atelier`.
>
> Paths (double-quote every path in a shell command; a path may hold a space):
> - <WORKTREE> = <WORKTREE>
> - <BRIEF> = <WORKTREE>/docs/reviews/2026-12-20-1623-ccarchive-encryption-at-rest-cold.md
> - <REVIEW_LOG> = <REVIEW_LOG>
> - <SCRATCH> = <SCRATCH> (create it; your scratch worlds go here)
>
> **Who you are.** The reviewer for board item `atelier:160/2240` (a code and design cold pass
> on `ccarchive`'s encryption at rest). Work in <WORKTREE> with absolute paths and
> `git -C "<WORKTREE>"`; never `cd`. Read <BRIEF> in full first and follow it; use
> `<WORKTREE>/docs/method/REVIEW.md` for the verdict's shape and rules.
>
> **Start-up reading.** Skip the repo's session-log step (`docs/sessions/`), whatever
> `CLAUDE.md`'s read order says: the log is on REVIEW.md rule 2's barred list, and the brief
> says so too. Honour every other bar in the brief's *Deferred reading* section until act 2 is
> released.
>
> **Provenance.** You run on the review tier, Fable (the newest version), checked at selection.
> You were spawned by the per-pass orchestrator, headless Opus 5.5 session f96556b5, which was
> started for this pass by drain session 6c31d9bd-5900-4cce-9a86-bbf09fc0defb. The orchestrator
> holds the context partition, commits the records, forms no finding and writes no severity. You
> were not started or instructed by any barred session: the brief-writer `e558077c`, session
> `5ec7b52c`, queue run `4817868d` or any worker it started. Barred-set choice: the orchestrator
> took the brief's barred list as written; it checked the `210/020` claim history (`bd7cf473`),
> which names a worktree, not the worker's session id, so the worker stays barred by
> description. The principal approved this pass for the drain: Mon 2026-12-28 ~00:10 NZDT
> (2026-12-27 ~11:10 UTC), by typing the review run command with no further words, his standing
> form for ordering the weekly drain. In the verdict's provenance, quote what the orchestrator
> told you: this spawn prompt, the barred-set choice, the act-2 release message and any resume
> message, verbatim (REVIEW.md rule 4). Because the repo is public, replace each absolute path
> with its named placeholder (`<WORKTREE>`, `<REVIEW_LOG>`, `<HELD_COPY>`, `<SCRATCH>`), and say
> in the verdict that you did.
>
> **The model you run as.** State in the verdict's provenance the model you find yourself
> running as. If it is not Fable, stop at once, review nothing, and tell the orchestrator.
>
> **The partition.** The brief's held sibling was removed from the tree on purpose. Never look
> for it in git history, other checkouts, scratchpads or temp directories. It is released to you
> by message after act 1 is committed.
>
> **The review log.** Keep a running log at <REVIEW_LOG>, outside the repo: each check and its
> result, with the exact command or file and line; each candidate finding with its evidence and
> the criterion that decides it; each point checked and not raised. Write enough that a third
> party could re-run the method and reach the same verdict. No secrets and no live captures in
> it. Keep the wording to checks and evidence. A fresh pass starts with no log; if one is
> somehow already there, stop and tell the orchestrator instead of reading it. Until act 2 is
> saved, no other session reads, edits or comments on the log or steers the review, except on
> the principal's order or to stop harm. At the fold the orchestrator appends it verbatim to the
> review and deletes the file. If you are revived, read your own log first.
>
> **What you may write.** The review log, scratch files under <SCRATCH>, and otherwise only
> <BRIEF>: act 1 below a `---` divider, an updated Status line, the file's own column width
> (≤ 100), absolute ISO 8601 dates from `date -u`, NZ English.
>
> **Live systems.** Read-only reads only, as the review needs them (`age --version`, fetching
> the public C2SP/CCTV age vectors read-only into <SCRATCH>). A verb of unsure effect counts as
> a write. No live write of any kind: a check that needs one is NOT RUN, with the reason. Never
> run `ccarchive` or any instrument without the full scratch environment the brief's lens 2
> names (`HOME`, `CLAUDE_CONFIG_DIR`, `CCARCHIVE_DEST`, `CCARCHIVE_KEYFILE`,
> `CCARCHIVE_IDENTITY`, `CCARCHIVE_SCHEDULER_LOG`, all under <SCRATCH>), and run
> `<WORKTREE>/instruments/<x>`, never an installed tool by bare name. Allowlist fields before
> printing anything a provider or key file returns, and leave no captures in scratch when you
> finish (delete <SCRATCH>'s scratch worlds and throwaway keys at the end of each act, except
> the log, which lives at <REVIEW_LOG>).
>
> **Load.** Several passes run at once on this machine. Check `uptime` first. Run every test
> suite under `nice -n 10`, one suite at a time, single process (`--test-concurrency=1`, no
> parallel runners), foreground with a long timeout. Prefer the targeted tests a finding needs
> over a whole extra suite; the brief's re-run lines (including its three-runs-per-mode
> obligation) are still run in full.
>
> **The whole review.** Do every part the brief and REVIEW.md ask for, in full, in both acts:
> each file read whole where the brief says so, each re-run line run, each assumption A1–A10
> probed, each lens worked, V1–V7 run. Nothing is skipped, sampled or cut short to finish
> sooner. A part that truly cannot be done is named NOT DONE beside the verdict, with the
> reason, never left for a reader to infer.
>
> **What you must not do.** Commit or push (the orchestrator commits); open GUI apps; print a
> secret; write to a live system; touch anything outside <WORKTREE>'s brief file, <SCRATCH> and
> <REVIEW_LOG>.
>
> **Public repo.** Refer to orchestrators by session id only. Never write a private repo's name
> or path, a child repo's name, an estate fact, an email address or a home path in the brief
> file.
>
> **How to finish act 1.** When act 1 (findings `EAR1`…, each with evidence and a counselled
> fix, plus your method record) is written below the divider in <BRIEF>, end your reply with the
> verdict you have so far, the tally, the brief path, and the exact line `ACT 1 SAVED`. Then
> wait: the orchestrator commits act 1 and messages you the held copy's path. Act 2 (reconcile
> against the barred items and the sibling, final verdict) ends with the exact line
> `ACT 2 SAVED`.

- **Release and resume messages:** none received in act 1. Act 2 quotes them.
- **Exposure, disclosed.** (1) The session's start-up context held five recent commit subjects:
  this pass's own claim and four of other passes (claims and act-1 commits for `160/1600`,
  `160/1640`, `160/2150`, `160/2170`); none says anything of this subject.
  (2) `/security-review`, invoked on a clean tree, printed ten commit messages of other passes
  in its header, some with verdict tallies (`160/1600`, `160/1890`, `160/1860`, `160/2160`,
  `160/2150`, `160/2170`); none is a commit of this delta, none is about `ccarchive`.
  (3) One `coldsweep` printed two board-index lines of `docs/ROADMAP.md`: the titles of
  `160/2240` and `210/020`, the second reading "Built 2026-12-14 and off; turning it…". Titles
  are not barred. (4) Four other passes' logs sit in the log folder; none was opened. No
  `--include-barred`, no `--path` on a board file, no
  session log, no prior verdict, no delta commit body, no `160` or `210/020` item was read.
  One hand-written `grep -rlE` over `docs/reviews` and `docs/roadmap` printed file names only,
  to check the prefix: `EAR` is used by this brief alone, so it is free.

## Scope as reviewed

The delta's seven commits are ancestors of HEAD `180f133b` (`merge-base --is-ancestor`, exit 0
each). Later commits met on the delta paths (`git log 6cea05bf..HEAD -- <paths>`): `deaa348a`
(the rollback record keyed by the named destination too) and `a4a8bf0c` (a man page line
re-wrapped). Both read body-free with `coldsweep --commit`. `deaa348a` bears on EAR3. The
subject was judged as it stands at HEAD, lines attributed by `git blame` (682 lines of
`ccarchive` are `85eec443`'s, 38 `95f56c86`'s). `instruments/ccclose`'s own lines were left to
`160/2180`.

## The reviewer's own load-bearing assumptions (named before the brief's)

- **R1.** The reader opens what the reference opens and nothing it refuses (the brief's A1).
- **R2.** This delta adds the first code in `ccarchive` that removes a file from the archive
  (`dropReplaced`). Every removal is preceded by proof that what replaces the file is the
  recorded bytes. Attacked: EAR2, EAR11.
- **R3.** Every writer that ever reaches an encrypted archive knows it is encrypted. Attacked:
  EAR1.
- **R4.** The private state that guards the posture is found whenever the index is in doubt.
  Attacked: EAR3, EAR6.
- **R5.** What the tool tells the operator about the posture ("0 plaintext", exit 0) is true of
  the folder, not only of the index. Attacked: EAR7.
- **R6.** A green suite means the claims hold, and a red one means they do not. Attacked: EAR4,
  EAR11, EAR12.
- **R7.** The secrets never leave their two files (the brief's A5). Attacked: EAR8.
- **R8.** Everything a person is told to do at restore time is as trustworthy as the archive.
  Attacked: EAR9.

## Findings

Each carries its evidence (the probe is in the method record and the log), the criterion that
decides it, its class under *When a finding is fixed before use*, and a counselled fix. Nothing
here is applied by the pass; every finding is the principal's to decide (rule 3). Probes ran in
scratch worlds with the real `age` v1.3.1; every key was a throwaway.

### EAR1 — MAJOR — an older `ccarchive` puts the live store back in plaintext

**Class: issue** (shown by probe), and a security hole in kind: confidentiality lost with no
attacker needed. **Fixed before use.**

- **Evidence (A8).** The tool as it was before the delta (`git archive 3ceef0da^` of
  `ccarchive`, `ccstore.js`, `ccfiles.js`, into scratch), run against a scratch archive that was
  set up and written encrypted (6 `.gz.age` files, `policy` age), with nothing changed in the
  live store: exit 0, empty stderr, "6 archived". The archive then held 6 plain `.gz` files
  beside the 6 encrypted ones, every one readable; the index was re-signed with no
  `cipherSha256` on any entry. The `.gz.age` files were untouched, which is the half of A8 that
  holds. The current tool's next run: exit 1, and it moved all six **encrypted** files to
  `_untrusted/` as `second-copy` and kept the six **plain** ones as the archive's copies
  (report: encrypted 0, plaintext 6). Its run after that: exit 0, nothing archived, still
  "0 files encrypted, 6 files still PLAINTEXT"; `--verify` exit 0.
- **What the docs say.** Man page, ENCRYPTION, *Turning it on*; § 15 *Still open*; the
  changelog: an older `ccarchive` "would put plain copies beside them", so update every machine
  first. True of the first half. Nothing says the encrypted copies are then the ones set aside,
  that the plain ones become the copies of record, or that the steady state after it is exit 0.
- **Why it is not only the operator's duty.** The older tool holds the same signing key, so the
  index it writes verifies; nothing in an encrypted archive makes it stop. The trigger needs no
  second machine: `--install-schedule` records the path of the script it was run from
  (`scheduleContext`, `fs.realpathSync(__filename)`), so a schedule installed from one checkout
  and a set-up run from a newer one is enough, and the next scheduled run is the older tool.
  It says nothing. The result is every live session in the synced folder in plaintext, which a
  cloud service keeps for weeks after deletion (the man page's own note).
- **Criterion.** The charter: *"We encrypt the archive data for confidentially"*; the brief's
  second-worst failure, an archive believed encrypted that is not; V1 (the warning is weaker
  than what happens).
- **Counselled fix.** Make an encrypted archive refuse an older writer by construction, not by
  a sentence: from set-up on, sign the index in a form the earlier versions report as not
  verified (they then exit 2 and write nothing), and have this version accept both forms. Have
  a run that finds entries re-spelt to plain under an `age` policy, with `.gz.age` twins beside
  them, say what happened in plain words and exit 2 before it demotes anything. Have
  `--encrypt-setup` look at an installed schedule and refuse, or warn, when it points at a
  different script. State the whole consequence in the man page.
- **Recurrence prevention.** A format-version gate in the signed index, read first by every
  version from now on, so the next change of on-disk meaning cannot be written over by a tool
  that predates it; and a test that runs the previous release's `ccarchive` against a fixture
  archive of the current format.

### EAR2 — MAJOR — a run removes a plain copy beside a damaged encrypted one

**Class: issue** (shown by probe), irreversible in kind (a file deleted). **Fixed before use.**

- **Evidence (A3b).** Plain archive; keep a copy of `S2.jsonl.gz`; set up;
  `--encrypt-archive --apply`. Flip one byte of `S2.jsonl.gz.age`, keeping its size and time (bit
  rot, or a sync fault). Put the plain copy back beside it, as an operator answering a
  `--verify` MISMATCH from a backup would. An ordinary run: exit 0, six report lines, the last
  "✓ encryption on (2 recipients): 6 files encrypted, 0 plaintext", empty stderr, nothing set
  aside, and the plain copy is gone. `--verify` then reports S2 mismatched. The one copy of that
  session that opened was removed, and no line says a file was removed.
- **Where.** `sweepSecondCopies` (`instruments/ccarchive` lines 2382–2390): a second copy is
  removed when the entry carries `replaces`, the file the entry names exists (`lexists`), and
  the second copy's text hashes to `replaces`. The named file's own bytes are never compared
  with the entry's `cipherSha256`, though that needs no key. `replaces` stays on a converted
  entry for good, so the licence to delete never lapses. The run's own vouching passes the
  damaged file on its size and time alone, as designed.
- **Claims it contradicts.** Changelog: it "removes a plain copy only once the encrypted one
  has opened to the same bytes and the signed index names it"; the README says the same; the
  test titled "a plain copy is never removed unless it is the recorded file and its encrypted
  copy has been opened" covers the conversion's own path only. The tool's contract (its header,
  the man page): it never deletes from the archive.
- **Criterion.** The brief's worst failure, and A3's last clause: no sequence removes a copy
  whose replacement is "not the recorded bytes". V1.
- **Likelihood, stated.** It needs two things at once: a damaged encrypted file and its plain
  twin present. That pair is rare by accident and is exactly what a recovery from backup, a
  sync conflict or a restored folder produces, which is when the plain copy matters most.
- **Counselled fix.** Before a second copy is removed, hash the file the entry names and
  require `cipherSha256` (or, for a plain named file, the recorded text hash) to match; if it
  does not, remove nothing, keep both, name both in the report and exit 1. Say in the report
  whenever a leftover is removed. Drop `replaces` from an entry once its leftover is known gone.
- **Recurrence prevention.** One function is the only place the tool unlinks an archive file,
  and it takes the proof (the verified hash of the survivor) as an argument; a test plants the
  pair above and requires the plain copy to survive (none exists today: EAR11, mutant M8).

### EAR3 — MODERATE — moving the folder behind a link switches the private note off

**Class: issue** (shown by probe); a security hole in kind (a way round a check). Severity
moderate: it needs a writer to the volume and the operator's own `--rekey --accept-unverified`.

- **Evidence (A6).** Plain archive, its signed pair kept; set up; a run. Put the older,
  pre-encryption pair back. With the folder untouched: run exit 2 (rolled back);
  `--rekey --accept-unverified` exit 0; the next run exit 2, "this machine set this archive's
  encryption … its index now says something else", nothing written. Claim 5 holds. With the
  archive folder renamed and a symlink left at its old name, the same steps: rolled back,
  accepted, and the next run prints "this archive is NOT encrypted" and writes the new text
  in **plaintext**.
- **Where.** `encryptionNotePath` → `destId` → `realpathNearest` (lines 2117, 1222). `deaa348a`
  gave the rollback record a second key, the destination as named, for this very move (the
  comment at lines 869–875 describes it); the note this delta added was left on the resolved
  path alone. A legitimate move of the folder orphans the note the same way, silently.
- **Claim it contradicts.** Claim 5 and § 15: the note refuses a dropped posture "even after
  `--rekey --accept-unverified`". The refusal text for a rollback itself offers that command.
- **Counselled fix.** Key the note as `lastSavedPaths` keys the record (named and resolved,
  read both, refuse if either disagrees). Better, add a signal no move can lose: a run that
  finds an identity file on this machine while the index says the archive is not encrypted
  refuses until `--encrypt-setup` or `--encrypt-off` is run. That also answers EAR6.
- **Recurrence prevention.** One helper that names every private per-destination file (note,
  record, journal, lock), so a key rule is changed once; a test that renames the folder behind
  a link for each of them.

### EAR4 — MODERATE — the test for reader parity compares a wall-clock time, and reds on it

**Class: issue** (shown: 15 of 25 local runs, and once in CI on `main`).

- **Evidence.** Test "3: ccrepo and cctranscript give the same answer, to the byte …"
  (`ccarchive.encryption.test.js` line 638) failed in 2 of 3 runs with the real `age` and 1 of 3
  with the stand-in, in this worktree, unmodified. A scratch copy patched only to dump both
  outputs showed one differing line each time, the last line of
  `cctranscript --from-archive --search`: "… 2 of 2 sessions swept in 0.0 s" against "… in
  0.1 s". Across the mutation runs whose change cannot touch it, it failed 10 of 16 more times.
  CI runs the file on every push (`ci.yml` line 115); run 50655238321 on `main` (2026-12-20)
  failed on exactly this test.
- **Why it matters.** It is the test for § 12 condition 3. A gate that reds at random is read
  as noise, and a true parity regression in `--search` would be waved through as the flake. The
  encrypted read is the slower one, so the bias is always the same way.
- **Counselled fix.** Compare with the duration removed (or have `cctranscript` print the sweep
  time on standard error, where the other asks already tolerate a difference). Then claim 10's
  "byte-identical" is true as written.

### EAR5 — MODERATE — "encrypted by default" was built as plaintext until asked

**Class: risk** (silent in kind: normal use never shows it). A design departure for the
principal to rule; § 15 states it openly as "the build's reading".

- **What the design says.** Its head: the archive is stored "**encrypted by default**, with an
  **explicit, loud opt-out** to store plaintext"; § 10: "the opt-out must be an act".
- **What was built.** Nothing is encrypted until `--encrypt-setup`. An archive never set up is
  written in plaintext with exit 0 and one line on standard error a run. The reason given, that
  the tool must not make a key nobody was told about, is sound. The consequence is not the
  design's: doing nothing is the opt-out, it is not an act, and for a scheduled run the one
  line goes to a log file that nothing reads. ASVS 6.1.1 to 6.1.3 (data encrypted at rest) are
  met only after set-up and conversion.
- **Counselled fix, for his ruling.** Keep "never a key unasked", and make undecided not a
  resting state: a run on an archive with no recorded posture exits non-zero (after doing its
  work, as it does for anything that "needs a person") until the operator has either set
  encryption up or recorded the opt-out with `--encrypt-off`. Or rule that the build's reading
  stands, and have the design's head say so.

### EAR6 — MINOR — a machine with no note takes any index that verifies

**Class: issue** (shown by probe); a security hole in kind, bounded by a narrow window.

- **Evidence (A6b).** A second machine holding the signing key and no state folder, meeting the
  older pre-encryption pair on its first real run: exit 1, one line "NOT encrypted", new text
  written in plaintext. The note is written on a machine's first run, so there is nothing to
  disagree with before it.
- **Criterion.** A6. The man page says "This machine also keeps a private note", which is true
  and does not say that a machine without one is unguarded.
- **Counselled fix.** The identity-file signal in EAR3; and tell the operator to run
  `--encrypt-setup` on each machine that writes (it reuses the identity, proves it, and keeps
  the note), in the man page's *Turning it on*.

### EAR7 — MINOR — the posture line does not see a plain file the index does not name

**Class: issue** (shown by probe).

- **Evidence (A3c).** A plain `<uuid>.jsonl.gz` in a project folder, not in the index, through
  `--encrypt-archive --apply`: exit 0 and "✓ encryption on (2 recipients): 6 files encrypted,
  0 plaintext", with the file still there and readable. `--verify` fails on it as
  UNMANIFESTED, and its posture line also reads "0 plaintext".
- **Where.** `postureCounts` and `unindexedReserved` (lines 2135–2150) count the index's
  entries and unindexed files under the three reserved folders only.
- **Claim it contradicts.** Man page: the conversion "exits 1 while anything is left in
  plaintext"; the code comment at line 2511.
- **Counselled fix.** Count every plain mirror under the destination that is not the file its
  entry names (the walk `listArchivedFiles` already does), in the posture and in the
  conversion's exit status.

### EAR8 — MINOR — a secret key given to `--recipient` is printed back

**Class: issue** (shown by probe); security, low severity (the value was already typed on a
command line).

- **Evidence (A5).** `--encrypt-setup --recipient <a throwaway AGE-SECRET-KEY-…>`: exit 2, and
  the refusal quotes the whole value on standard error; with `--json` it is on standard output
  too (line 2276, `JSON.stringify(bad)`). The two halves of a key pair sit on adjacent lines of
  an identity file, so the mistake is an easy one.
- **Claims it contradicts.** Man page: "It never shows a key"; `ccage.js`'s header: no message
  quotes a line of an identity.
- **Counselled fix.** Never echo a rejected `--recipient` value: name it by position. Where it
  begins `AGE-SECRET-KEY-`, say that a secret key was given, that it is now in the shell's
  history, and that it should be replaced.
- **Recurrence prevention.** A test that feeds each key-taking option a secret and greps every
  output for it, beside the one that already greps the reports.

### EAR9 — MINOR — the recovery instructions in the archive are never checked

**Class: risk** (security: an attacker would supply the evidence first).

- **Evidence (A4).** `HOW-TO-DECRYPT.txt` replaced by a hostile command line and `RECIPIENTS`
  by another key: a run exit 0, `--verify` exit 0, `--verify --deep` exit 0, neither file named
  in any output, both left as edited. Only `--encrypt-setup` rewrites them (a run writes them
  only when missing).
- **Why it matters.** The man page sends a person to that file for the commands to run with the
  identity in hand, at the moment the tool is absent. The writer to the folder that the man
  page names as the adversary can write those commands. `RECIPIENTS` "is for people" too: a
  person re-encrypting by hand would use it.
- **Counselled fix.** Both files are generated from the signed policy, so `--verify` can
  compare them byte for byte with what it would write and fail on a difference, and a run can
  put them back. Say in the man page that its own commands are the ones to trust.

### EAR10 — MINOR — a planted plain twin is what every reader shows, silently

**Class: issue** (shown by probe); integrity of what a reader shows. The readers never checked
the index for a plain archive either; what the delta adds is the rule that picks the twin.

- **Evidence (A4).** A plain `.gz` with other text beside `S2.jsonl.gz.age`, at an equal time
  or a newer one: `cctranscript --from-archive` shows the planted text, exit 0, empty stderr;
  `ccrepo` says nothing. `--verify` fails on it and an ordinary run sets it aside.
- **Where.** `oneMirrorEach` and `findSessionLog` in `ccstore.js`; the comment at lines 69–71
  takes it that "with equal times the bytes are the same".
- **Counselled fix.** When both spellings of a name are present a reader says so in one line,
  as it does for a file it could not open. State in the three readers' man pages that they do
  not check the index and that `ccarchive --verify` does. That answers A4 in full: the readers
  resist none of its four cases; a run and `--verify` resist the twin and the planted
  `.gz.age`; the signature (and the note) resist a changed `policy`; nothing resists the edited
  notes (EAR9).

### EAR11 — MINOR — no test reds when a plain copy is removed too early, or removed unchecked

**Class: issue** (shown: three mutants survive both modes); silent in kind (a suite that reads
green while not checking the claim).

- **Evidence (A9).** In a scratch copy: **M5**, `persist()` drops the plain copies before the
  index is saved; **M5b**, the plain copy is unlinked the moment the encrypted one lands, before
  its entry exists; **M8**, `sweepSecondCopies` removes a second copy without `isReplaced`. Each
  passed `ccage.test.js` and the end-to-end file with the real `age` and with the stand-in
  (apart from EAR4's flake). The kill hook sits before `persist`, so no test stops inside it.
- **Claim it contradicts.** § 15: each kept surface "has a test"; claim 7's order of steps.
- **Counselled fix.** A kill seam inside `persist` between the save and the removal, with a
  test that requires every recorded text to open at that instant with the journal absent; the
  test EAR2 asks for.

### EAR12 — MINOR — CI never runs the real `age`

**Class: risk** (silent in kind).

- **Evidence.** With no `age` findable, `ccage.test.js` reports two tests "SKIPPED, NOT PASSED"
  and exits 0: the only two that hold the stand-in's writer, `seal` and `age-keygen` to the real
  program. On CI the end-to-end writer is `stand-in.js`'s own `build()`, read back by the
  reader it stands in for. The committed fixtures hold the reader to the real `age` for the
  first two parts of one file. So CI catches a wrong reader (M1 to M3 red there) and catches
  nothing about the real program: its flags, its output against `seal`'s check, its key file's
  mode, its refusal to overwrite. Those are tested only where a developer has `age`.
- **Counselled fix.** Install `age` in the CI job at a pinned version with a checked digest,
  and let the stand-in run stay beside it as the no-dependency case. Or record plainly, in
  § 15 and the test's header, that the real-program half is a local check.

### EAR13 — MINOR — the man page says "not yet built", and a test requires it to

**Class: issue** (V3, V5).

- **Evidence.** `man/ccarchive.1` DESIGN, lines 109–111: "Encrypted for confidentiality:
  planned, **not yet built**. Today the archive is readable by anyone who can read the
  destination." Its ENCRYPTION section says the opposite. `instruments/ccarchive.test.js` line
  676 asserts the page matches `/not yet built/`, so correcting the page reds that suite. The
  DESCRIPTION still says each file becomes `<name>.gz` and can be searched with `zgrep`.
  Design § 12 condition 11 says "`--help` states the posture"; `--help` lists the options, and
  the test numbered 11 checks only that `--encrypt-setup` appears.
- **Counselled fix.** Rewrite the DESIGN bullet and the DESCRIPTION for both spellings, change
  the pinned assertion with it, and either drop "states the posture" from what § 15 implies is
  met or add it to § 15's table of departures.

### EAR14 — NIT — `--encrypt-setup --json` prints a count where the list should be

`recipients` is set to the list and then overwritten by `...counts`, whose `recipients` is a
count (lines 2315–2316). Shown: `typeof recipients` is `number`. Fix before anything reads the
field: rename one of them.

### EAR15 — NIT — the reader is stricter than the reference; a comment says otherwise

Of 2,552 fuzzed inputs none was opened by `ccage.js` and refused by `age`. Four hand-built files
that `age` 1.3.1 opens are refused: a passphrase stanza beside ours, and a malformed X25519
stanza placed after ours. `ccage.js`'s header (lines 15–17) says a file carrying a passphrase
stanza beside ours "is read by that stanza"; line 220 and the test refuse it. The reader also
takes a lower-case identity line that `age` refuses (set-up's proof stops it). And the
stand-in's diagnostic says `age` "is not installed here" when the stand-in was asked for by
its variable. Fix the comment and the wording; A1's "exactly" should read "never more than".

## Routing of the security-class findings

EAR1, EAR2, EAR3, EAR6, EAR8, EAR9 and EAR10 are security findings in a tool this repo ships.
`SECURITY.md`'s scope names `tools/` and the templates, not `instruments/`; none of these is
reachable remotely, and § 15 says no live archive has been set up. Whether they route to the
private-disclosure path as well is put to the principal with them.

## The brief's assumptions, each probed

| | Result | Evidence |
|---|---|---|
| A1 | Holds in the safe direction; "exactly" is not exact | 66 CCTV vectors: 14 good opened, 52 bad refused, two under another class (`stream_no_nonce`, `stream_short_nonce`: the vector files the missing payload nonce under the header, `ccage.js` under the contents); `age -d` agreed on all 66. Fuzz of 2,552 inputs against `age -d`: none opened here and refused there; four refused here and opened there (EAR15) |
| A2 | Holds | Every way a run writes, `age` killed mid-pipe or lying, 14 random kills, the readers with the ledger on: no file outside the live store held the marker, raw or gunzipped. Not true after an older tool has run (EAR1) or of an unindexed plain file (EAR7) |
| A3 | First half holds; last clause fails | `age -d -i <spare alone>` opened all 8 converted files. A run removes a copy whose replacement is not the recorded bytes: EAR2. A scheduled run cannot prove per file that what it wrote opens, by design (it holds no key) |
| A4 | Readers resist none; a run and `--verify` resist two of four | EAR9, EAR10; a changed `policy` is stopped by the signature (the suite's test, re-run) |
| A5 | Holds but for one message | Modes 600 from first sight through 10 killed set-ups; never written over; symlink, relative and work-tree paths refused; the note's binary beats `PATH`, `$CCARCHIVE_AGE` beats the note. A secret given to `--recipient` is quoted: EAR8 |
| A6 | Fails in two cases | EAR3 (the folder moved behind a link), EAR6 (a machine with no note) |
| A7 | Holds for kills | Run, both conversions and set-up killed at random instants: nothing lost, nothing in plaintext, index verified, repaired with no key. Full disk and a real power cut NOT RUN (below) |
| A8 | Half holds | The older tool leaves the `.gz.age` files alone. What follows is more than the man page warns of: EAR1 |
| A9 | Six of nine mutants red in both modes; three never | EAR11; what the CI mode cannot catch: EAR12 |
| A10 | Holds | Part plain, part encrypted, one locked, one damaged: counts and gap lines right in `ccrepo` and `cctranscript`; the ledger forgets a locked file's absence once the key is back |

## The delta's claims, each re-driven

| Claim | Result |
|---|---|
| 1 Off until set up | Holds (the suite's test; stderr line seen). Whether that is the right default: EAR5 |
| 2 Set-up proves first | Holds, but for "never shows a key" (EAR8) and the JSON list (EAR14) |
| 3 The writer holds no secret | Holds (run with the identity moved away; A2) |
| 4 Never falls back to plain | Holds for this version's own runs (mutant M7 reds). An older version is not stopped (EAR1) |
| 5 Recipients from the signed index; the note refuses | Holds with the folder in place; fails once it is moved behind a link (EAR3); no guard on a machine with no note (EAR6) |
| 6 Integrity stays keyless | Holds. `restore --delta` picks its targets with no key and then needs one to restore, as its test says |
| 7 Conversion safe and resumable | The conversion's own path holds under kills. "exit 1 while anything is plain" fails for an unindexed file (EAR7); the order of removal has no test (EAR11); the later sweep removes unchecked (EAR2) |
| 8 The hardening's surfaces kept, each with a test | Kept. "each with a test" is too strong (EAR11). The note was not given the rollback record's second key (EAR3) |
| 9 The reader is strict | Holds; the vector count and the two classes reproduce exactly |
| 10 Readers agree and never under-report | Holds apart from the timing line (EAR4) |
| 11 Both spellings listed once | Holds as built; what it lets a writer do: EAR10 |
| 12 Getting it back | Holds (the suite's two tests; A3a with the binary alone) |
| 13 Measured | Shape reproduces on 150 made-up logs at load 17: one spawn a file (about 28 ms here against § 15's 14), unchanged runs 0.2 to 0.4 s either way, `--verify` faster encrypted (1.1 to 1.5 s against 1.7 to 2.1 s), size 6.96 against 7.01 MB |
| 14 Tested where `age` is absent | True of the reader and of this tool's handling. Not of the real program (EAR12) |

**Design § 12's eleven conditions:** 1, 2, 4, 5, 6, 7, 8, 9, 10 met as tested and re-driven. 3
met apart from a duration inside the compared output (EAR4) and the declared `--json` field.
11: the ENCRYPTION section exists; `--help` does not state a posture; the floor is not reliably
green while EAR4 stands.

## The four lenses

1. **Approach and assumptions.** C′ is sound as built: the half written here can only refuse,
   and the fuzz found no input it opens that the reference refuses. Its weak point is not the
   crypto but the test arrangement (EAR12) and everything around the crypto: version skew
   (EAR1), deletion (EAR2), where the guard's state is kept (EAR3, EAR6). "Off until set up":
   EAR5. A per-machine note is a fair guard for the machine that set up and costs a second
   machine its first run (EAR6); a signal tied to the identity file would serve both. Per-file
   `age` with the index in the clear is the right grain against a reader of the folder; against
   a writer it relies on the signed index, which the readers do not consult (EAR10).
2. **Correctness and quality.** The tables above. Edges driven: sources of 0 bytes, of gzip
   exactly 64 KiB and exactly 128 KiB (run, `--verify --deep`, `age -d`, both readers, restore:
   all right); identity files with comments and two keys, CRLF, no final newline (accepted), a
   lower-case key (refused by the proof); `age` on `PATH` but not where the note says (found);
   equal-time twins (EAR10); conversions killed at fixed and random points. A break-glass path
   on a file system without modes: NOT RUN (below).
3. **Completeness.** Every reader of the archive goes through `ccstore.js`; the two Python
   callers read the live store only. The surfaces that state how encryption works agree with
   one another except the man page's own DESIGN and DESCRIPTION (EAR13). Missing for a second
   machine or a key change: the step in EAR6; § 15 already says there is no one-step re-key.
4. **Security and privacy.** Threat model as the man page states it (a reader of the folder or
   its cloud account; a writer to the volume; key loss) against what the code resists: the
   reader of the folder is stopped once files are encrypted and no older tool runs (EAR1); the
   writer is stopped by runs and `--verify`, not by readers or the notes (EAR9, EAR10), and can
   switch the posture guard off with the operator's help (EAR3); key loss is met by the second
   key, proved at set-up and by the drill. Checked against OWASP ASVS 4.0.3 chapters V6 and V8,
   fetched for the purpose: 6.2.1, 6.2.6, 6.2.7, 6.2.8, 6.3.1, 8.1.2, 8.3.7 met; 6.2.2 met by
   the writer and departed from, with mitigation, by a reader written here; 6.4.1 and 6.4.2
   (a vault; key material not exposed to the application) not met by decision, stated in § 4b
   and § 15; 6.1.1 to 6.1.3 met only after set-up and conversion (EAR5); 8.1.5 documented, not
   yet done on a real archive (§ 15 says so); 8.3.6 not done. Code altitude, read by hand over
   the whole files: no shell in any spawn, recipients checked before they reach an argument,
   every path to a removal or a restore built from a signed key or a walk, the header MAC
   compared in constant time, no partial plaintext returned, errors name files and never quote
   an identity line (EAR8 is the one that quotes an argument). `/security-review` was aimed by
   reproducing the code delta as a pending diff in a scratch clone, but it reads the session's
   own tree, which was clean: it scanned an empty diff, and its pass is weighed as nothing.

## The standing checklist

- **V1.** Claims stronger than their evidence: "removes a plain copy only once the encrypted
  one has opened" (EAR2); "exits 1 while anything is left in plaintext" (EAR7); "even after
  `--rekey --accept-unverified`" (EAR3); "It never shows a key" (EAR8); "Each has a test"
  (EAR11); "byte-identical" (EAR4); the older-version warning (EAR1).
- **V2.** Every re-run line run, the end-to-end file three times in each mode, every tally
  below; the vectors re-run; the measurements re-taken; the fixtures' digests checked against
  `.leakscanbinaries` (they match).
- **V3.** The man page's DESIGN and DESCRIPTION were not swept (EAR13).
- **V4.** One home each: recipients in the signed index, with `RECIPIENTS` a copy that says it
  is one; the reader in `ccage.js`; the two spellings in `ccstore.js`. No second source found.
- **V5.** EAR13; the comment in EAR15. Cross-references reached: the man page's pointers to
  ENCRYPTION, SIGNING and TRUST each reach the rule they name; § 15's pointer to the man page
  reaches the section.
- **V6.** Lens 4, above.
- **V7.** In the brief, and above.

## Method record

Order: the brief and `REVIEW.md` whole; HEAD pinned and the delta confirmed; each delta commit
body-free; the subject files whole (`ccage.js`, its test, `stand-in.js`, `ccstore.js`, all 3,693
lines of `ccarchive`, the end-to-end test, the design §§ 1–15, the man page's ENCRYPTION section
and every other line of it that mentions encryption); own assumptions named; the re-run lines;
A1; three batches of probes; the mutations; harvest, catalogue and scanner; the measurements.
Each check's command and result is in the running log, appended at the fold. In short:

| Check | Command or file | Result |
|---|---|---|
| Delta in tree | `git merge-base --is-ancestor <c> HEAD` ×7 | exit 0 each |
| Reader tests | `node --test instruments/ccage.test.js` | 13/13, 0 skipped |
| End-to-end, real `age` | the brief's line, ×3 | 31/32 FAIL, 31/32 FAIL, 32/32 (test 3: EAR4) |
| End-to-end, stand-in | `CCARCHIVE_TEST_STANDIN=1`, ×3 | 31/32 FAIL, 32/32, 32/32 (test 3) |
| Sibling suites | `ccstore`, `ccrepo`, `cctranscript`, `ccarchive` test files | 21/21, 102/102, 122/122, 236/236 |
| Checklist | `tools/checklist.py --brief … --commit …` | exit 0; worked through |
| Vectors | C2SP/CCTV at `b88c4b20`, 147 files, own runner | 66 apply; 14 + 52 as expected; 2 other class |
| Fuzz | 2,552 inputs against `age -d` | 0 unsafe disagreements, 4 safe |
| Probes | scratch worlds, full scratch environment | A2 to A10 as tabled; EAR1–EAR3, EAR6–EAR10 |
| Mutations | 9 mutants × 4 runs in a scratch copy | 6 red in both modes; M5, M5b, M8 never |
| CI | `ci.yml`; `gh run list` and `gh run view --log-failed`, read-only | test 3 failed run 50655238321 |
| Catalogue | ASVS 4.0.3 V6, V8, fetched read-only | lens 4 |
| Scanner | `/security-review` on a clean tree | empty diff; weighed as nothing |
| Measure | 150 logs, two worlds each way | claim 13's row |

**Checked and not raised.** The ledger `ccrepo-rollup.json` holds no transcript text or working
directory and § 15 already names it. The index's unsalted sha256 of each file's text lets a
holder of the folder confirm a guessed content; the man page says the index is not hidden, and
the brief makes that a non-goal beyond the statement. A hostile `.gz.age` that inflates hugely
would exhaust a reader, as a plain `.gz` always could. An identity given as a dangling symlink
into the archive is stopped by `age-keygen`'s exclusive create, not by the tool's own check;
nothing lands. The conversion's renames are not followed by a directory sync, as in the
hardening before it. `CCARCHIVE_TEST_FAIL_AFTER` is a kill seam in shipped code that only ever
kills the tool itself. A scheduled run cannot notice that no identity for its recipients exists
any longer anywhere; the readers' gap line is what would show it.

**NOT RUN, and why.** `ccarchive` against the real store, archive or default destination, and
`--encrypt-setup`, the conversions and `--encrypt-off` anywhere but scratch: barred by the
brief; they would have shown the real archive's counts and nothing about the code. `--install-
schedule`: barred; EAR1's schedule leg is read from `scheduleContext`, not run. A full disk: it
needs a small volume mounted for the purpose, a system-level change outside the scratchpad; it
would have shown whether a failed write and a failed save together still leave a repairable
journal. A real power cut: not possible here; the kills cover the same file states except
unsynced directory entries. A break-glass file on a file system without modes: no such volume
without mounting one; the code path only skips a mode check. Anything touching a keychain: the
build uses none.

**NOT DONE in act 1:** the reconcile (the barred items, the held sibling), which is act 2.

## Verdict so far

**Not ready to use** for encrypting a real archive, for EAR1 and EAR2: an older copy of the
tool can undo the encryption without a word, and a run can delete the one readable copy of a
session whose encrypted file is damaged. Both are shown by probe, both are of a kind fixed
before use, and the fixes are small. The crypto itself held: the reader refused everything the
reference refuses, nothing in plaintext reached a disk in any probe of this version, and no kill
lost a file. Left switched off, the delta is safe to keep in the tree.

Tally: **2 MAJOR** (EAR1, EAR2), **3 MODERATE** (EAR3, EAR4, EAR5), **8 MINOR** (EAR6–EAR13),
**2 NIT** (EAR14, EAR15). Issues, each shown: EAR1–EAR4, EAR6–EAR8, EAR10, EAR11, EAR13, EAR14.
Risks: EAR5 (silent), EAR9 (security), EAR12 (silent); EAR15 is wording. Fixed before use on the
reviewer's reading: EAR1, EAR2, and the security holes EAR3 and EAR6 before a second machine or
an untrusted volume is involved; EAR4 before the suite is trusted as a gate.

---

# Verdict, act 2 — reconcile and final verdict (2026-12-27 UTC)

**Final verdict: Not ready to use** as the way to encrypt a real archive, for EAR1 and EAR2.
Nothing opened in act 2 moved an act-1 finding or its severity. The reconcile formed two more
findings, EAR16 (MINOR) and EAR17 (NIT), and three additions to act-1 counsel, each marked.
Act 1 above stands as committed (`2cfcc7c9`), unrevised.

**Final tally:** 17 findings: **2 MAJOR** (EAR1, EAR2), **3 MODERATE** (EAR3, EAR4, EAR5),
**9 MINOR** (EAR6–EAR13, EAR16), **3 NIT** (EAR14, EAR15, EAR17).

## Provenance, act 2

- Same reviewer, same session, same model (`claude-fable-5-2`); same orchestrator (`f96556b5`).
  No other session contacted the reviewer. The worktree's HEAD moved to `2cfcc7c9` when act 1
  landed; `git diff 180f133b 2cfcc7c9 -- instruments tools CHANGELOG.md` is empty, so the
  subject did not change between the acts.
- **The release message, verbatim**, the absolute path replaced by its placeholder and the text
  re-wrapped:

> Act 2 is released: act 1 is committed and landed on the mainline as 2cfcc7c9 (reviews: act 1
> of the 160/2240 cold pass).
> <HELD_COPY> = <HELD_COPY>
> You may now read that one file, the held sibling, and open the items and records the brief's
> *Deferred reading* section barred until phase 2. Do not edit or move the held copy; the
> orchestrator folds it below the verdict after you finish. Do the act 2 reconcile the brief's
> Process step 3 asks for, in full: for each question the sibling seeds, say whether your
> findings already answer it, and add any finding it surfaces, marked as formed at reconcile.
> Then write the final verdict (Sound / Sound with findings / Not ready to use), each finding's
> class, the tally, and the provenance, all in <BRIEF>, and keep your review log at <REVIEW_LOG>
> current. Do not fold the sibling's text in yourself; the orchestrator does that. Put this
> release message into the verdict's provenance verbatim, with each absolute path replaced by
> its named placeholder (<HELD_COPY>, <WORKTREE>, <REVIEW_LOG>, <SCRATCH>). Clear the scratch
> worlds and throwaway keys under <SCRATCH> when you finish. End your reply with the exact line
> ACT 2 SAVED.

- No resume message was received in either act.
- **Checked before any barred read:** `git cat-file -t 2cfcc7c9` is a commit, and the brief in
  it is act 1 byte for byte (`git diff 2cfcc7c9 -- <BRIEF>`, 0 lines).
- **Opened in act 2, in this order:** the pointer `160/2240`; `210/020` whole, with the build's
  three bar answers; the message bodies of the seven delta commits and of `deaa348a`; the held
  sibling (87 lines, whole); the heads of `160/1240`, `160/2180`, `160/2200`; findings CB1–CB4
  and the finding index of the earlier verdict on the rollback check
  (`2026-11-14-0052-floor-bars-copy-report-rollback-membership-cold.md`); the lines of the
  hardening verdict (`2026-10-16-1550-ccarchive-hardening-cold.md`) that mention encryption, an
  older version, a second machine or the resolved path; the heads of `210/030` and `210/240`;
  the direction lines of `990/1540`; the two session files that name this build or this brief.
  The other earlier `ccarchive` verdicts were not opened: their file names show subjects this
  delta does not touch (the preserve ADR, the pool speed-up, the pulled heal, the archive cut).
- **A correction to the log:** one time stamp in the running log was written without reading
  the clock; the log says which, and carries the true one.

## Reconcile against the held sibling

**Its runs.** The brief-writer's tallies agree with act 1's wherever both ran, and it met the
same unstable test 3 (stand-in 31 of 32 once; alone with the real `age`, 7 of 7 failed) without
tracing it. EAR4 is the trace: one line of `cctranscript --search` carries the sweep's duration,
"0.0 s" against "0.1 s". Its own field-by-field compare saw no difference in two runs because
the two durations happened to round alike; the test fails whenever they do not. It is timing,
not the working directory and not `deepEqual`. Its note that the instrument step does not run in
CI while an earlier step is red is outside the delta and bears on EAR4 and EAR12: on those days
this file gated nothing.

**Its nine seeded questions.**

1. *Per-file proof uses only this machine's key.* Confirmed, and not answered by act 1, whose A3
   row rested on the spare opening eight files a sound `age` had written. **Formed at reconcile:
   EAR16**, below.
2. *Readers prefer a plain twin.* Answered by EAR10: yes, with no warning, at an equal or a
   newer time; the man pages are silent on it. `ccclose` was not probed (its lines are
   `160/2180`'s); it finds a session through the same `findSessionLog`.
3. *Which `age` runs.* Answered in act 1's A5 row and the log: the note's recorded binary beats
   `PATH`; a note naming a binary that is gone falls through to `PATH` and the fixed folders
   without a word; nothing re-checks the recorded binary's owner or mode at run time. Not
   raised: whoever can place a binary in those folders can already read the live store, and
   `seal` refuses output that is not the right shape and length.
4. *The CI stand-in is built on the reader.* Answered by EAR12 and the mutation table: CI proves
   the reader against two committed files the real `age` made and against hand-built wrong
   files, and proves this tool's handling of a writer; it proves nothing about the real
   program.
5. *The note and the two-spelling weakness.* Answered by EAR3, found independently and shown.
   **Added at reconcile:** § 15's table says the rollback record is "Unchanged"; since
   `deaa348a` it is kept under two ids, so that row is stale (V5), and the note beside it in the
   same row is the surface that was left behind.
6. *A machine with no note, and an added recipient.* Answered by EAR6 in kind. **Added at
   reconcile:** an added recipient cannot be forged, because the index is signed; what can be
   replayed is an older signed index, and that includes one naming an earlier set of
   recipients, so a key the operator has since dropped comes back on a machine with no note (or
   with its note orphaned, EAR3). The identity-file signal counselled under EAR3 does not cover
   that case; keying the note both ways and running set-up on each machine do.
7. *`age-keygen -o` and an existing file.* Confirmed by probe in act 2: the installed
   `age-keygen` exits 1 on an existing file and leaves it unchanged, and makes a new file mode
   600 under umask 000. A file that appears between the existence check and the write is
   therefore refused, not replaced. Holds.
8. *Plaintext left behind, named by the build.* Not answered by act 1. **Formed at reconcile:
   EAR17**, below.
9. *The item's own worst failure and its four named gaps.* A lost key: met by the second key,
   the set-up proof and the drill; EAR16 is what remains. A synced folder that evicts files:
   exercised only through the simulate seam, here and in the suite; no probe ran on a real
   synced folder (NOT RUN, as the brief rules), and EAR2's counsel gains a clause for it, below.
   A second machine on the older version: EAR1, shown. A power cut between rename and index:
   the kill at that instant holds (A7); a real power cut was NOT RUN.

## Reconcile against the barred items and the earlier verdicts

- **The pointer and `210/020`.** The delta named by the pointer is the delta reviewed. The bar
  answer's worst failure names the conversion; the removal that fails is the later sweep (EAR2).
- **The commit bodies.** `95f56c86` says "the index is now saved before a leftover copy is
  removed, always": true of the code, and no test reds when it is not (EAR11, mutants M5 and
  M5b). The same body says every condition the design set has a test; condition 11's "`--help`
  states the posture" has none (EAR13). `6cea05bf` records that `main` went red at `cc620409`
  where no `age` was installed, which is EAR12's ground seen from the other side.
- **CB1 (`160/1240`), and EAR3.** CB1 was the same move against the rollback record, rated
  MAJOR there because it needed no act of the operator's. EAR3 needs his
  `--rekey --accept-unverified`, so MODERATE stands. CB4 of that pass bears on it: the key roll
  is the only clear the tool offers for a rollback, a sync fault included, so the act EAR3
  needs is the documented one.
- **CB3, and EAR1.** CB3's counsel, not yet built, is to tag the signed message. A tagged
  signature is a form the earlier versions cannot verify, so one change could answer CB3 and
  give EAR1 its gate. **Added at reconcile** to EAR1's counsel.
- **`990/1540`, and EAR5.** The record of the direction reads "a loud opt-out, never a silent
  default". That is the session's wording, not a quotation, and it is the reading EAR5 takes.
- **The hardening verdict.** It set encryption aside as a non-goal, "planned, not built"; the
  man page line that said so is the one EAR13 finds still standing.

## Findings formed at reconcile

### EAR16 — MINOR — the conversion proves each file with this machine's key only

**Formed at reconcile** (seeded question 1). **Class: issue** by a constructed case; irreversible
and silent in kind. Minor because it needs a writer that misbehaves in one particular way.

- **Evidence.** Set-up with a spare; then `--encrypt-archive --apply` under an `age` that wraps
  each file for this machine's key and for a stranger's, not for the spare (the same number of
  stanzas, so `seal`'s check passes): exit 0, "6 file(s) encrypted, each proved to open to the
  same bytes before its old copy was removed", no plain copy left. The local key opens all six;
  the spare opens none. `--verify --deep` with the local key: exit 0. The same with
  `CCARCHIVE_IDENTITY=<the spare>`: exit 1, "LOCKED 6 encrypted files".
- **What it means.** The spare is proved once, on a sample, at set-up. Whether it opens any
  given file is never checked before that file's plain copy goes, and cannot be without the
  spare's identity. The check exists and works (`--verify --deep` under the spare); nothing
  runs it, asks for it or orders it before the conversion.
- **Criterion.** A3: every removed plain copy has an encrypted copy that opens with "each key a
  restore may depend on, the break-glass key alone included".
- **Counselled fix.** Have the conversion's preview and the man page's *What is already there*
  say that each file is proved with the identity on this machine, and give the one command that
  proves the spare over everything already encrypted, to be run before `--apply` and again
  after it. `210/020`'s own list has that order (the drill, then the conversion); the man page
  does not.

### EAR17 — NIT — what stays readable after conversion is said in the man page and the design only

**Formed at reconcile** (seeded question 8). **Class: risk.**

The man page says once (line 1102) that a synced folder may keep the removed plain copies for
weeks; § 15 says that `ccrepo`'s ledger holds token counts and folder names in plaintext on this
machine, and the man page does not mention the ledger at all. The conversion's report and the
posture line ("✓ encryption on …, 0 plaintext") carry neither. Act 1 checked the ledger and
found no transcript text in it. Counsel: one line in the `--apply` report when plain copies were
removed from a destination, pointing at the service's deleted files; one sentence in the man
page's *What changes* naming the ledger among what is not hidden.

## Additions to act-1 counsel, formed at reconcile

- **EAR1:** the gate can be the tagged signature CB3 already asks for (above).
- **EAR2:** the named file may be evicted. The check counselled there must not download it:
  where the named file is not on this disk, remove nothing and report the pair as not checked.
- **EAR3:** correct § 15's "Unchanged" row when the note is keyed both ways.

## Final verdict, each finding's class, and what follows

**Not ready to use** for encrypting a real archive. **Sound to leave in the tree switched
off**, which is where it is.

| | Severity | Class | Fixed before use? (the reviewer's reading; his to rule) |
|---|---|---|---|
| EAR1 | MAJOR | issue; security hole in kind | yes |
| EAR2 | MAJOR | issue; irreversible in kind | yes |
| EAR3 | MODERATE | issue; security hole in kind | yes, as a security hole |
| EAR4 | MODERATE | issue | yes, before the suite is relied on as a gate |
| EAR5 | MODERATE | risk; silent in kind | a ruling on the default, not a fix |
| EAR6 | MINOR | issue; security hole in kind | before a second machine writes |
| EAR7 | MINOR | issue | yes |
| EAR8 | MINOR | issue; security | yes |
| EAR9 | MINOR | risk; security | his call; cheap |
| EAR10 | MINOR | issue | his call |
| EAR11 | MINOR | issue; silent in kind | with EAR2's fix |
| EAR12 | MINOR | risk; silent in kind | his call |
| EAR13 | MINOR | issue | yes |
| EAR14 | NIT | issue; grows with use | before anything reads the field |
| EAR15 | NIT | wording | at leisure |
| EAR16 | MINOR | issue; irreversible and silent in kind | before a real conversion |
| EAR17 | NIT | risk | at leisure |

**A re-check of fixes is owed** on the house rule: this pass returned MAJORs of a kind fixed
before use (EAR1, EAR2). One pass, scoped to the fixes.

**Follow-up checklist.**

- [ ] EAR1: a gate older writers cannot pass; a plain-words stop in this version; the schedule
      check at set-up; the man page; a test with the previous release.
- [ ] EAR2: verify the named file before any removal, evicted files left alone; say what was
      removed; the planted-pair test.
- [ ] EAR3, EAR6: the note keyed both ways; the identity-file signal; set-up on each machine.
- [ ] EAR4: take the duration out of the compared output.
- [ ] EAR5: the principal's ruling on the default.
- [ ] EAR7: count every plain mirror the index does not name.
- [ ] EAR8: never echo a rejected key argument.
- [ ] EAR9, EAR10: check the two notes in `--verify`; a reader's line for two spellings.
- [ ] EAR11, EAR12: the kill seam inside `persist`; the real `age` in CI, or the limit stated.
- [ ] EAR13, EAR14, EAR15, EAR17: the man page, the pinned assertion, the JSON field, the
      comment, the two caveats.
- [ ] EAR16: the spare's proof before and after a conversion, in the preview and the man page.

**NOT DONE:** nothing the brief or `REVIEW.md` asks for was left out of either act. The checks
that could not be run are named NOT RUN in act 1 with their reasons (the real archive, a
schedule, a full disk, a real power cut, a file system without modes). One more is named here:
a real synced folder. Eviction was exercised through the simulate seam only, because no probe
may touch a real synced destination; it would have shown whether a truly evicted file behaves
as the seam says.

## Deferred sibling, folded below the verdict (orchestrator, 2026-12-27)

The text below is the brief's `.deferred.md` sibling, verbatim, as the brief-writer wrote it. The
orchestrator (headless session `f96556b5`, started by drain session
`6c31d9bd-5900-4cce-9a86-bbf09fc0defb`; off-tier, forms no finding) held it user-local, outside
the repo and every worktree, while the pass ran; it was never committed. It was released to the
reviewer only after act 1 was committed and landed (`2cfcc7c9`), and is folded here at the close
so the questions and facts the reconcile answers sit beside it. Nothing in it is a finding; the
verdict and reconcile above are the reviewer's.

# Held back — cold pass on `ccarchive` encryption at rest (`160/2240`)

Sibling of `docs/reviews/2026-12-20-1623-ccarchive-encryption-at-rest-cold.md`. Released to the
reviewer only after its phase-1 findings are committed. Written by the brief-writer (Opus 5.5,
transcript `e558077c`), started by `5ec7b52c`. Off-tier: these are a brief-writer's notes and
seeded questions, not findings and not severities.

## 1. The brief-writer's runs (2026-12-20 UTC, HEAD `fd2aa3fa`, worktree root unless noted)

Node v24.18.0, `age` v1.3.1 at `~/.local/bin`, Python 3.14.6; load average about 10 on 12 cores.

| Line | Result |
|---|---|
| `ccage.test.js` | 13 tests, 13 pass, 0 skipped (real `age` present, so the `needsAge` tests ran) |
| `ccarchive.encryption.test.js` (real `age`) | 32 tests, 32 pass, ~57 s |
| same, `CCARCHIVE_TEST_STANDIN=1` | **32 tests, 31 pass, 1 fail**: `3: ccrepo and cctranscript give the same answer, to the byte, over an encrypted archive, with no age on the machine` (a deepEqual of the plain and encrypted outputs), ~94 s |
| `ccstore.test.js` | 21 / 21 |
| `ccrepo.test.js` | 102 / 102 |
| `cctranscript.test.js` | 122 / 122 |
| `ccarchive.test.js` | 236 / 236, ~109 s |
| `checklist.py` with the seven commits | exit 0; the brief's A1–A10 picked up |

**Test 3 is not stable on this machine.** Re-run alone with `--test-name-pattern='^3: ccrepo'`:
stand-in mode 2 of 2 passed; real-`age` mode from the worktree root **failed 7 of 7**; the same
from `instruments/` as the working directory passed once; inside the full file with real `age`
it passed. A scratch copy of the test with the assertion replaced by a field-by-field string
compare (every field of every one of the six asks: status, stdout, stderr) printed **no
difference** in two runs (cwd scratch, cwd worktree root), yet the original assertion failed in
the same conditions. Not traced. Questions: what differs (the assertion output was truncated
inside the `ccrepo` table); is it load, timing (mtimes, `Date`), the working directory, or
`deepEqual` on something the string compare normalises; and does claim 3 (byte-identical
output) hold, or does the test only hold it sometimes?

**CI at the time of writing.** `main` was red from 2026-12-20 ~11:44 UTC onward in the *tool
test suite* step (`test_session_close_single_source` and an anchors test), unrelated to this
delta; the last green run was at `84ded72b` (2026-12-20 11:44 UTC), which ran the instrument
suite, so the stand-in mode of test 3 passed in CI there. While the tool suite is red, the
instrument suite step does not run in CI.

## 2. Seeded questions (the brief-writer's reading; each for the reviewer to confirm or damage)

1. **Per-file proof uses only this machine's key.** In `convertArchive`, `ids` is
   `age.loadIdentities()` (the default identity path), and `opens()` decrypts the new copy with
   those ids before the plain copy goes. The break-glass key is proved once, on a sample, at
   set-up. Is a file whose stanza for the spare key is bad (a misbehaving `age`, a recipient list
   that changed between set-up and conversion) caught anywhere before its plain copy is removed?
   `seal` checks the X25519 stanza count and the length, not which recipients.
2. **Readers prefer a plain twin.** `ccstore.oneMirrorEach` keeps the newer of `.gz` and
   `.gz.age`, and the plain one at equal times; `findSessionLog` takes the newest by mtime.
   Readers do not consult the signed index. Can a writer to the folder plant a newer plain `.gz`
   beside a `.gz.age` and have `ccrepo`/`cctranscript`/`ccclose` read it with no warning? Is that
   inside the man page's stated trust model or outside it?
3. **Which `age` runs.** `findAge` tries `$CCARCHIVE_AGE`, then the binary recorded in the note,
   then each `PATH` entry, then fixed folders. Is the note's recorded path checked again at run
   time (owner, mode), and could an earlier `PATH` entry or a stale note path give a scheduled run
   a different binary than set-up proved?
4. **The CI stand-in is built on the reader.** `fixtures/age/stand-in.js` encrypts with
   `node:crypto` and the reader's own `bech32Encode`; in CI the reader then opens what the
   stand-in made. The `needsAge` tests that hold the two to the real `age` skip in CI. What,
   exactly, does CI prove about the reader and about `seal`?
5. **§ 15 says the rollback record is "Unchanged"**, but `deaa348a` (a later repair under
   `160/1240`) now keeps it under two ids. Does the encryption's private note
   (`<destId>.encryption`) have the same two-spelling weakness that repair fixed for the rollback
   record (a destination re-pointed through a link on the volume, so `destId` changes and no note
   is found, and the run adopts whatever the index now says as a fresh note)?
6. **A machine with no note writes one on its first run** (`runPosture`: "A machine that has not
   kept the note … keeps it now"). Combined with question 5, is there a path where an attacker's
   changed `policy` (an added recipient) is adopted silently?
7. **`age-keygen -o` and an existing file.** `mintIdentity` relies on `age-keygen` refusing to
   write over an existing file; set-up only mints when no file is there (`identityFor`). Confirm
   the installed `age-keygen` behaviour, and whether there is a window between the existence check
   and the write.
8. **Plaintext left behind, named by the build.** § 15 *Still open* names `ccrepo`'s ledger
   (`~/.claude/ccrepo-rollup.json`) as holding token counts and folder names in the clear; the
   man page says a synced folder may keep plain copies for weeks after conversion. Are both said
   wherever a person decides to rely on the archive being encrypted (`--verify`'s posture line,
   the conversion's report)?
9. **The item's own worst failure** (from the build's bar answers, barred until now): *"the
   conversion removes a plain copy whose encrypted one cannot be opened later, and the only
   record of those sessions is gone for good"*, and the floor misses it because *"the tests run
   on made-up stores on one disk with keys present; a lost key, a synced folder that evicts
   files, a second machine on the older version and a power cut between rename and index are
   not in them"*. Do the reviewer's findings address each of the four named gaps?

## 3. What is not held back

Nothing else. Every claim, standard and assumption the brief-writer extracted is in the brief.

## Review log (reviewer, verbatim; private while the pass ran, opened at the fold)

The reviewer's running log, appended verbatim by the orchestrator at the fold; no form-only fix
was needed. The file it was kept in, outside the repo, is deleted.

# Review log — atelier:160/2240, cold pass on ccarchive encryption at rest

Reviewer: Fable 5.2 (model id claude-fable-5-2, as the harness states it). Paths are written with
placeholders: <WORKTREE>, <SCRATCH>, <REVIEW_LOG>.

## Start-up (2026-12-27 UTC)

- 16:12Z `uptime`: load averages 8.83 10.16 12.75. Suites run under `nice -n 10`, one at a time.
- No log for this pass existed at <REVIEW_LOG> before this file was created (`ls` of the log
  directory showed four other passes' logs, none for 160/2240; none opened).
- Read <BRIEF> whole (407 lines) and `docs/method/REVIEW.md` whole (1140 lines).
- Skipped the session-log step of the repo's read order (rule 2).
- `git -C <WORKTREE> rev-parse HEAD` -> 180f133be3f3e0367dda89162963e00c49b92628 (pinned).
- `git merge-base --is-ancestor <c> HEAD` for 3ceef0da da7c3036 85eec443 95f56c86 d2c36bee
  cc620409 6cea05bf: all exit=0.
- Tools: node v24.18.0, age v1.3.1 (`age --version`), Python 3.14.6.

## Reading (act 1)

- Later commits on the brief's delta paths, `git log --oneline 6cea05bf..HEAD -- <the eleven paths>`:
  `deaa348a` (named by the brief) and `a4a8bf0c` (`ccarchive: rewrap a man page line the CI lint
  refuses`, man page only). Both read body-free with `coldsweep --commit`.
- Each delta commit read body-free: `python3 tools/coldsweep.py --root <WORKTREE> --commit <c>` for
  3ceef0da da7c3036 85eec443 95f56c86 d2c36bee 6cea05bf (all exit 0; board files left out by the
  tool's default; no `--path`, no `--include-barred`).
- Read whole at HEAD: `instruments/ccage.js` (356 lines), `instruments/ccage.test.js` (188),
  `instruments/fixtures/age/stand-in.js` (62), `instruments/ccstore.js` (481),
  `instruments/ccarchive` (all 3693 lines, not only the delta's), `instruments/ccarchive.encryption.test.js`
  (689), `instruments/ccarchive.encryption.design.md` (588, §§ 1-15), man page ENCRYPTION section
  (`man/ccarchive.1` lines 1001-1130) plus its SYNOPSIS, DESIGN, OPTIONS, ENVIRONMENT, FILES,
  EXAMPLES and EXIT STATUS encryption lines.
- `git blame -s HEAD -- instruments/ccarchive`: 682 lines 85eec443, 38 lines 95f56c86, 32 lines
  deaa348a; the rest pre-delta hardening.

## Re-run lines (act 1)

- `nice -n 10 node --test --test-concurrency=1 instruments/ccage.test.js` -> 13 tests, 13 pass,
  0 skipped (age present, so the two `needsAge` tests ran).
- End-to-end file, real age (`the real one: ~/.local/bin/age`), three runs in the worktree:
  run 1: 32 tests, 31 pass, 1 FAIL, exit 1; run 2: 31 pass, 1 FAIL, exit 1; run 3: 32 pass, exit 0.
  The failing test both times: `3: ccrepo and cctranscript give the same answer, to the byte ...`
  (test file line 638).
- Cause found by running a scratch copy of `instruments/` with that test patched to dump both
  outputs on a mismatch (3 more runs: pass, FAIL, FAIL). Both dumps differ in one line only, the
  last line of `cctranscript --from-archive --search "ask 1" --all` stdout:
  plain `... 2 of 2 sessions swept in 0.0 s`, encrypted `... swept in 0.1 s`. A wall-clock
  duration is inside the output the test compares byte for byte. Candidate finding (test defect;
  the DONE-condition-3 test reds on timing, 4 of 6 runs here at load ~10).
- End-to-end file, `CCARCHIVE_TEST_STANDIN=1`, three runs: run 1: 31 pass, 1 FAIL (the same test 3),
  exit 1; run 2: 32 pass, exit 0; run 3: 32 pass, exit 0. Durations 110-142 s. Its diagnostic
  reads "THE STAND-IN, because the age program is not installed here" though age is installed and
  the stand-in was asked for by the variable (wording only).
- No `NOT CHECKED HERE` diagnostic in any of the six runs: the missing-age half of the
  "age missing or failing" test did run on this machine (age is not in a folder the tool always
  looks in under the test's made-up HOME).
- `instruments/ccstore.test.js` 21/21 exit 0; `ccrepo.test.js` 102/102 exit 0;
  `cctranscript.test.js` 122/122 exit 0; `ccarchive.test.js` 236/236 exit 0 (154 s).
- `python3 tools/checklist.py --root . --brief <BRIEF> --commit ...` exit 0: 7 shared lines, 0 local,
  4 sections from the brief. Worked through below.

## A1 — the reader against the reference (act 1)

- CCTV vectors: `git clone --depth 1 https://github.com/C2SP/CCTV` into <SCRATCH>/cctv (a read),
  at b88c4b206254; `age/testdata` holds 147 vectors. Runner <SCRATCH>/harness/p-cctv.js parses
  each vector's header, inflates `compressed: zlib`, and runs `ccage.decrypt` and
  `age -d -i` (v1.3.1) on the same bytes.
  Result: 66 apply (X25519 identity, binary, no passphrase); skipped 37 armoured, 25 passphrase,
  18 whose identity is not X25519, 1 with no identity. Of the 66: 14 expect success, all opened
  with the vector's payload sha256; 52 expect failure, all refused, each with an AgeError.
  Two refused under another class: `stream_no_nonce` and `stream_short_nonce` (vector: header
  failure; ccage: EAGEPAYLOAD "it ends before the contents begin": the reader treats the 16-byte
  payload nonce as contents, the vector as header). `age -d` agreed with ccage on all 66. None of
  the 81 skipped vectors opened with a throwaway key. Claim 9's "66 ... two under a different
  error class" reproduces exactly.
- Differential fuzz, <SCRATCH>/harness/p-fuzz.js, 2552 inputs, each run through `ccage.decrypt`
  and `age -d -i` and compared on open/refuse and on output bytes: 2128 header mutants of a file
  the real age made for two recipients (every one of its 266 header bytes: two bit flips, a
  delete, five one-byte inserts), 36 hand-built headers with a true MAC, 386 payload cuts, flips
  and additions on a three-part file. Result: no input that ccage opened and age refused; no
  differing output; no throw that was not an AgeError. Four inputs age OPENED and ccage refused
  (EAGEHEADER): a scrypt stanza beside ours (in front, and after), and a malformed X25519 stanza
  placed AFTER ours (two arguments; a 33-byte body). All four are hand-built; `age` writes none.
  So A1's "exactly" is false in the safe direction only. Candidate NIT: ccage.js's header comment
  (lines 15-17) says a file carrying a passphrase stanza beside ours "is read by that stanza";
  the code (line 220) and the test (ccage.test.js line 76) refuse it.

## Probes, batch 1 (<SCRATCH>/harness/world.js + p-batch1.js; every instrument run under a scratch
## HOME, CLAUDE_CONFIG_DIR, CCARCHIVE_DEST, CCARCHIVE_KEYFILE, CCARCHIVE_IDENTITY,
## CCARCHIVE_SCHEDULER_LOG and TMPDIR; real age v1.3.1 by symlink in the world's own bin)

- A2a: set-up, run, then a shortened note (version), a rewritten transcript (anomaly), a grown
  log; run exit 1 (the anomaly). Every mirror ends .gz.age; files outside the live store that
  hold the marker raw or after gunzip: none (whole world walked: archive, tmp, state, sched log).
- A2d: `ccrepo --from-archive` with its ledger on, `cctranscript --search` and `--list`: no file
  holds the marker afterwards. The ledger (`.claude/ccrepo-rollup.json`, 65 KB, mode 644) holds
  no marker and no working-directory path. NOT RAISED.
- A2b: an age that is killed after 1000 bytes, one that writes 300 bytes of a real file, one that
  echoes its input: each run exit 2, 0 mirrors, 0 temp files left, no marker anywhere. NOT RAISED.
- A3a: plain archive with a version and an anomaly, set-up, `--encrypt-archive --apply` exit 0,
  8 files; `age -d -i <spare alone>` (the binary, not ccage) opens all 8. Holds.
- A3b (ISSUE, shown): convert; flip one byte of S2.gz.age keeping its size and time; put the
  original S2.gz back beside it with its old time (as from a backup). Ordinary run: exit 0,
  setAside [], nothing under _untrusted/, and S2.gz is GONE. `--verify` then: 1 mismatched (S2).
  The only copy of S2 that opened was removed without a word. Path: sweepSecondCopies
  (ccarchive line 2384-2386) removes a second copy when the entry has `replaces`, the named file
  merely exists (lexists) and the second copy's text hashes to `replaces`; the named file's own
  bytes are never checked.
- A3c (ISSUE, shown): a plain `<uuid>.jsonl.gz` the index does not name, in a project folder,
  through `--encrypt-archive --apply`: exit 0 and "✓ encryption on (2 recipients): 6 files
  encrypted, 0 plaintext", with the plain file still there holding the marker. `--verify`: exit 1
  UNMANIFESTED, yet its posture line also reads "0 plaintext". postureCounts counts the index's
  entries and unindexed files under the three reserved folders only (lines 2135-2150).
- A4: a plain twin planted beside S2.gz.age, with other text: at an equal time and at a newer
  time `cctranscript --from-archive 22222222 --full` shows the planted text, exit 0, empty stderr;
  `ccrepo` exit 0, no warning. At an older time the encrypted one is read. `--verify` exit 1
  (UNMANIFESTED ...jsonl.gz); an ordinary run exit 1 and sets it aside (second-copy).
  So: readers do not resist it; a run and --verify do.
- A4: HOW-TO-DECRYPT.txt replaced by a hostile command line and RECIPIENTS by another key: run
  exit 0, `--verify` exit 0, `--verify --deep` exit 0, neither file named in any output, both
  still as edited. Only `--encrypt-setup` rewrites them. Candidate finding.
- A5 (ISSUE, shown): `--encrypt-setup --recipient <a throwaway SECRET key>`: exit 2 and the
  refusal quotes the whole value back on stderr; with `--json` also on stdout
  (ccarchive line 2276, `JSON.stringify(bad)`).
- A5: identity as a dangling symlink into the archive: exit 2, "age-keygen could not make an
  identity" (the tool's own in-archive check did not fire; age-keygen's exclusive create did);
  under a folder symlinked to the archive: refused "inside the archive"; a relative
  --break-glass path climbing into the archive: refused; under a symlink into a git work tree:
  refused. No identity existed in the archive or the repo afterwards. NOT RAISED.
- A5: identity file with comments and two keys: set-up exit 0; CRLF: exit 0; no final newline:
  exit 0; a lower-case key: exit 2 "did not open with ..." (ccage reads it, age does not, so the
  proof stops it). No output held a key. NOT RAISED beyond the note under A1.
- Seen in passing: `--encrypt-setup --json` prints `recipients` as a number: `...counts` is
  spread after `recipients` (line 2315-2316) and postureCounts has a `recipients` count.

## Probes, batch 2 (p-batch2.js)

- A8 (ISSUE, shown): `git archive 3ceef0da^ instruments/ccarchive instruments/ccstore.js
  instruments/ccfiles.js | tar -x` into <SCRATCH>/old (tree export, no message), run against a
  scratch archive that was set up and written encrypted (6 .gz.age, policy age).
  OLD `--verify`: exit 1, "7 in manifest, 0 verified, 7 missing" (it counts `policy` as a file).
  OLD run with nothing changed in the live store: exit 0, empty stderr, "6 archived"; the archive
  now holds 6 plain .gz BESIDE the 6 .gz.age; the marker is readable in 6 archive files; the index
  is re-signed with 0 of 7 entries carrying cipherSha256; `policy` is kept. The .gz.age files are
  untouched byte for byte (that half of A8 holds).
  NEW run next: exit 1; it moves all six ENCRYPTED files to _untrusted/ as `second-copy` and keeps
  the six PLAIN ones as the archive's copies; report: policy age, encrypted 0, plaintext 6.
  NEW run again: exit 0, archived 0, plaintext 6. NEW `--verify`: exit 0, "⚠ encryption on
  (2 recipients): 0 files encrypted, 6 files still PLAINTEXT".
  Man page (ENCRYPTION, Turning it on) says only: an older ccarchive "would put plain copies
  beside them". Nothing in the tool stops the older one; nothing says the encrypted copies are
  then the ones set aside.
- A6 (ISSUE, shown): plain archive, keep its signed pair; set up; grow; run. Put the older pair
  back and grow S2.
  Folder untouched: run exit 2 (rolled back); `--rekey --accept-unverified` exit 0; next run
  exit 2 "this machine set this archive's encryption ... its index now says something else";
  nothing written in plaintext. Claim 5 holds here.
  Folder renamed and a symlink left at its old name, same steps: run exit 2 (rolled back: the
  rollback record is keyed by the named path since deaa348a); `--rekey --accept-unverified` exit 0;
  next run: "this archive is NOT encrypted; set it up with ..." and S2's new text is in the
  archive in PLAINTEXT. The note is keyed by the resolved path alone (encryptionNotePath ->
  destId -> realpathNearest, lines 2117 and 1222), so it is not found.
- A6b (risk, shown): a second machine (the signing key copied, no state folder) meeting the older
  pre-encryption pair on its first real run: exit 1, one stderr line "NOT encrypted", new text
  written in PLAINTEXT. With the true index a dry run is clean. The note guards only a machine
  that already has one.
- Binary choice: the note holds encryption, recipients, since, ageBin; mode 600 in a 700 folder; no
  secret. Note names a missing age, age on PATH: run exit 0. Another `age` first on PATH while
  the note names the set-up one: the PATH one did not run. `$CCARCHIVE_AGE` naming it: it ran.
  Set-up takes the first on PATH and records it. As the man page's ENVIRONMENT says. NOT RAISED.
- Edges: sources of 0 bytes, of gzip exactly 65536 bytes (payload 65552 after the nonce), of gzip
  exactly 131072 (payload 131104) and a small one: run exit 0, `--verify --deep` exit 0 4/4,
  `age -d` opens each, `cctranscript --list` and `ccrepo` exit 0 with no gap line, `--restore`
  to a fresh folder gives the same bytes for all four. NOT RAISED.

## Probes, batch 3 (p-batch3.js)

- A7, an ordinary run SIGKILLed at 14 random instants (150-1950 ms; 7 landed mid-run) over 45
  sessions and 6 notes, with growth and shortened notes added between tries, checkpoint every 7:
  after every stop, files holding plaintext 0, mirrors that do not open 0, index state always
  verified. Finishing run with NO identity on the machine: exit 0, nothing set aside, no journal
  record rejected. Then `--verify --deep` exit 0 and every live file's archived copy opens to
  the live bytes. Holds.
- A7, `--encrypt-archive --apply` killed at 12 random instants (59 files incl. versions, an
  anomaly, an _untrusted stray; 3 landed mid-conversion) and `--decrypt-archive --apply`
  (58 files, 6 landed), an ordinary run in the middle of each: index entries with no copy that
  opens to the recorded text, summed over every stop: 0; index verified after every stop;
  finishing exits 0, verify exits 0, no file left in the old spelling, no temp left. Holds.
- A7, `--encrypt-setup --break-glass` killed at 10 random instants (5 landed): each identity file,
  once made, kept the same bytes through every later try (never written over), mode 600 every
  time seen; index verified throughout; afterwards lock free, set-up exit 0, run exit 0,
  `--verify --deep` exit 0. Holds.
- A7 NOT RUN: a full disk (needs a small volume mounted for the purpose, a system-level change
  outside the scratchpad) and a real power cut. The kill hook and the random kills cover the same
  file states as a power cut except unsynced directory entries; reasoned, not shown.
- A10, an archive of one encrypted (S1), one plain (S2), one encrypted planted (3333), one
  encrypted to a key nobody holds (4444), one damaged (5555): `ccrepo --json`
  meta.encryptedUnread {locked 1, damaged 1}; table and stderr carry the gap line; three sessions
  in rows. `cctranscript --list --all` lists all five ids and prints the gap line on stderr;
  `--search` prints it and "2 log(s) could not be read"; asking for 4444 or 5555 alone: exit 1,
  empty stdout, "Cannot read ...". Ledger: key away -> locked 4; key back -> locked 1 damaged 1
  and different rows; a warm rerun gives the same rows and the same unread counts. Holds.

## A9 — do the tests red when the code is wrong (<SCRATCH>/harness/mutate.sh)

Each mutant is one exact text replacement in a fresh scratch copy of `instruments/`, then four
runs: `ccage.test.js` with age present; `ccage.test.js` with HOME empty and PATH /usr/bin:/bin
(no age findable: 2 tests SKIPPED, as on CI); the end-to-end file with the real age; the
end-to-end file with CCARCHIVE_TEST_STANDIN=1. "flake" = test 3 (the timing line above) alone.

| mutant | ccage, age | ccage, no age | e2e real | e2e stand-in |
|---|---|---|---|---|
| M1 chunk counter one byte off (`writeUIntBE(i, 4, 6)`) | 4 fail | 3 fail | 29 fail | 29 fail |
| M2 a missing last part accepted (retry with the not-last nonce) | 2 fail | 1 fail | flake only | flake only |
| M3 header MAC never compared | 3 fail | 2 fail | flake only | pass |
| M4 seal's stanza-count and length check removed | 1 fail | 1 fail | pass | pass |
| M5 persist(): plain copies dropped BEFORE the index is saved | pass | pass | pass | flake only |
| M5b plain copy unlinked the moment the encrypted one lands, before entry and save | pass | pass | flake only | flake only |
| M6 the read-back and open check skipped | pass | pass | 1 fail (a plain copy is never removed ...) | that test + flake |
| M7 age missing -> write plain | pass | pass | "with age missing or failing" + flake | the same |
| M8 sweepSecondCopies removes a second copy without isReplaced | pass | pass | pass | flake only |

- Caught in the CI mode too: M1, M2, M3, M4 (by ccage.test.js, on the committed real-age
  fixtures and the hand-built files), M6, M7.
- NOT caught in either mode: M5, M5b, M8. Nothing reds when a conversion removes the plain copy
  before the index naming the new one is saved, or when a second copy is removed without checking
  what it holds. Candidate finding (test gap on claim 7's ordering and on the sweep).
- M7's catching test skips its missing-age half (a diagnostic, not a skip mark) where age sits in
  /opt/homebrew/bin, /usr/local/bin or /usr/bin; it ran here and runs on CI.
- What the CI mode cannot catch: anything about the real age program itself (its flags, its
  output shape against seal's check, age-keygen's exclusive create and mode), because there the
  writer is `stand-in.js`'s own `build()` and its reader is ccage.js; the two `needsAge` tests in
  ccage.test.js are the only place the stand-in's writer is held to the real age, and they are
  skipped there. The committed fixtures hold the READER to the real age for part 0 and part 1 of
  a two-part file only.
- Test 3 failed in 10 of the 16 mutant end-to-end runs whose mutation cannot touch it, on top of
  5 of the 9 unmutated runs.

## Harvest, docs, catalogue, scanner (act 1)

- Readers of the archive outside ccstore.js: `grep -rnE "jsonl\.gz|CCARCHIVE_DEST|cc-transcripts|\.gz'|gunzip|\.age\b" instruments tools skills`
  minus the delta's own files: ccrepo, cctranscript and ccclose reach the archive only through
  `store.` calls (findSessionLog, lineReader, readLogText, gunzipHeadEx, subagentLogs);
  `ccstore.py` (ccfleet, cclimitwatch) reads the live store only (projects/*/*.jsonl). NOT RAISED.
- Gap line printed by: ccrepo (lines 1680, 1787, 2029), cctranscript (1589), ccclose (4694, 4704).
- CI: `.github/workflows/ci.yml` line 115 runs `node --test instruments/*.test.js`, so the
  end-to-end file and its timing-sensitive test 3 run on every push. Read-only
  `gh run list --workflow ci.yml --branch main --status failure --limit 8` then
  `gh run view <id> --log-failed`: run 50655238321 (2026-12-20, commit 5d04aead) failed with
  "not ok 42 - 3: ccrepo and cctranscript give the same answer, to the byte ..."; the other seven
  failed runs carry no top-level `not ok` for this file.
- Fixtures: sha256 of `instruments/fixtures/age/one.jsonl.gz.age` and `two-keys-two-chunks.age`
  match their `.leakscanbinaries` lines (e838fad6..., 4554d6ce...).
- Man page `ccarchive.1` DESIGN section, lines 109-111 (blame 72e0093e, before the delta):
  "Encrypted for confidentiality: planned, not yet built. Today the archive is readable by anyone
  who can read the destination." The ENCRYPTION section 890 lines below says it is built.
  `instruments/ccarchive.test.js` line 676 (blame 72e0093e) asserts the page matches
  /not yet built/, so correcting the page reds that suite. DESCRIPTION (lines 79-91) still says
  every file becomes `<name>.gz` and can be searched with zgrep. Candidate finding (V3, V5).
- `coldsweep` (with the brief's two `--also-exclude`) for "not yet built|not built yet|...|ADP|
  encryption at rest": 24 hits over 953 files, 1196 excluded as barred. It printed two board-index
  lines of `docs/ROADMAP.md` (titles of 160/2240 and 210/020, the second reading "Built
  2026-12-14 and off; turning it…"): titles only, disclosed.
- `ccarchive --help`: one line lists the encryption options; it does not state a posture (design
  § 12.11 says "--help states the posture"; the test named 11 checks only that `--encrypt-setup`
  appears). Folded into the docs finding as a note.
- SECRETS.md: § Exposure (line 324) and the output-side rule (367-371); STORAGE.md line 70-71
  (at rest encrypted, sops + age). The delta's own claims on printing: man page "It never shows a
  key"; ccage.js header "No message here ever quotes a line of it".
- OWASP ASVS 4.0.3, fetched read-only from the project's repository (V6 Stored Cryptography, V8
  Data Protection), read against the delta: 6.2.1 fail securely (holds: A1, A2b); 6.2.2 proven
  libraries not custom crypto (writer: age; reader: node:crypto primitives under a parser written
  here, decrypt only, held to the reference by 66 vectors and the fuzz); 6.2.6 nonces (the
  writer's, age's); 6.2.7 authenticated (AEAD, header MAC, signed index); 6.2.8 constant-time
  compares (timingSafeEqual at ccage.js 237 and ccarchive macEqual); 6.3.1 randoms (crypto.randomBytes
  for temp names and the proof sample); 6.4.1/6.4.2 key vault, key not exposed to the application
  (NOT met by design: a 0600 file read by the tool, said in § 4b and § 15); 6.1.x data encrypted at
  rest (met only after set-up AND conversion: off by default); 8.1.2 temporary copies (temps hold
  ciphertext; stale ones swept); 8.1.5 test restoration (documented drill; "Still open" on a real
  archive); 8.3.6 memory overwrite (not done; same machine holds the plaintext source); 8.3.7
  confidentiality and integrity (yes).
- `/security-review`: a scratch clone at 3ceef0da^ with `git diff --binary 3ceef0da^ 6cea05bf --
  <code paths>` applied as a pending diff (13 files, +2236 -150). The skill was invoked while
  `git status --short` of <WORKTREE> printed 0 lines. It reads the session's own tree, not a path:
  its header said "working tree clean", FILES MODIFIED empty, DIFF CONTENT empty. So it scanned
  nothing and its pass is weighed as nothing. EXPOSURE, disclosed: its header printed ten recent
  commit messages from the session's repository (claims, act-1 commits and folds of other
  passes: 160/1600, 160/1890, 160/1860, 160/2160, 160/2150, 160/2170, with their verdict tallies).
  None is a commit of this delta, none is about ccarchive, none names a finding's content. No
  sub-agent was started. The code-altitude read was done by hand over the whole files instead
  (spawn arguments, path joins from signed keys only, AEAD use, error text, modes, symlinks).
- Re-measure (p-measure.js), 150 made-up logs, 93 MB raw, 7.0 MB packed, load average ~17, two
  worlds each: first run plain 7.8 / 8.1 s, encrypted 12.1 / 12.9 s (about 28 ms a file more);
  unchanged run 0.2-0.4 s either way; `--verify` plain 1.7-2.1 s, encrypted 1.1-1.5 s; `--deep`
  1.9-2.0 s; size 6.96 vs 7.01 MB. § 15's shape reproduces (one spawn a file; verify faster;
  unchanged runs untouched); the per-file figure here is twice § 15's 14 ms, on a busier machine.
- A3b repeated to read the report: exit 0, six lines, the last "✓ encryption on (2 recipients):
  6 files encrypted, 0 plaintext", empty stderr, the plain copy gone. No line says a file was
  removed.
- `--encrypt-setup --json`: `typeof recipients` is number (the list is overwritten by the count).
- Finding prefix: `grep -rlE '\bEAR[0-9]+\b' docs/reviews docs/roadmap` (file names only) -> one
  file, this brief itself (its own "EAR1"). The prefix is free.

## Act 1 written (2026-12-27T17:40Z)

- Candidate findings settled as EAR1-EAR15: 2 MAJOR (EAR1 older tool un-encrypts, A8; EAR2 sweep
  removes a plain copy beside a damaged encrypted file, A3b), 3 MODERATE (EAR3 note keyed by
  resolved path, A6; EAR4 timing in the parity test; EAR5 opt-in default, lens 1), 8 MINOR
  (EAR6 machine with no note; EAR7 posture blind to unindexed plain; EAR8 secret echoed; EAR9
  notes unchecked; EAR10 planted twin in readers; EAR11 mutants M5, M5b, M8 survive; EAR12 CI
  without real age; EAR13 man page "not yet built" pinned by a test), 2 NIT (EAR14 JSON
  recipients; EAR15 reader edges and a comment).
- Criteria used: the charter's words quoted in the brief; the brief's two worst failures; design
  § 12; the delta's own claims 1-14 (V1); REVIEW.md's issue/risk classes.
- Verdict so far: Not ready to use (for encrypting a real archive), for EAR1 and EAR2.
- Act 1 appended to <BRIEF> below a `---` divider (lines 411 on), Status line updated. After the
  last edit: leakscan, secretscan, datescan, linkscan, pathscan, reviewscan each clean on the
  file; no prose line below the divider over 100 columns; `git status --short` shows the brief
  alone as modified.
- Scratch cleaned: worlds, throwaway keys, the scratch copies and clones, the fetched vectors and
  catalogue pages, run outputs and drafts removed; only <SCRATCH>/harness (scripts, no key)
  kept for act 2.
- Waiting for the orchestrator's release message. Nothing barred has been opened.

## Act 2 (2026-12-27 UTC)

- Release message received from the orchestrator: act 1 committed as 2cfcc7c9; the held copy's
  path given as <HELD_COPY>. Checked before any barred read: `git cat-file -t 2cfcc7c9`, and that
  the brief in that commit equals the brief as act 1 left it (below).
- Correction to this log: the stamp "17:40Z" on the "Act 1 written" heading above was not read
  from `date -u`; the clock read 17:29Z when the release message arrived, so act 1 was written
  shortly before that.
- `git cat-file -t 2cfcc7c9` -> commit; `git diff 2cfcc7c9 -- <BRIEF>` -> 0 lines (the committed
  brief is act 1 as written); the worktree's HEAD is now 2cfcc7c9.
- Opened, in this order, only after that check: the pointer `160/2240` (whole); `210/020`
  (whole, with the build's three bar answers); the message bodies of 3ceef0da, da7c3036,
  85eec443, 95f56c86, d2c36bee, cc620409, 6cea05bf and deaa348a (`git log -1 --format=%s%n%b`);
  the held sibling at <HELD_COPY> (87 lines, whole); the heads of `160/1240`, `160/2180`,
  `160/2200`; in the earlier verdict `2026-11-14-0052-...-rollback-membership-cold.md` findings
  CB1-CB4 (lines 485-546) and its finding index; in `2026-10-16-1550-ccarchive-hardening-cold.md`
  only the lines matching encrypt|older|second machine|resolved path|destId|realpath (grep);
  `210/030` head, `210/240` lines 1-30, `990/1540` direction lines (grep); the session files
  `2026-12-14-1011-...` (grep for 210/020) and `2026-12-20-1612-brief-160-2240-...` (lines 1-40).
- What they added: 95f56c86's body claims "the index is now saved before a leftover copy is
  removed, always" (no test pins it: EAR11); deaa348a's body confirms the rollback record's
  two-key repair and what was not built from CB1's counsel; CB1 was MAJOR (no operator act
  needed), which EAR3 needs; CB4 (the only clear for rolled-back is the key roll) makes the
  operator's `--rekey --accept-unverified` in EAR3 the documented path; CB3's held fix (a tagged
  MAC) would also give EAR1 its gate; `990/1540` records the direction as "a loud opt-out, never
  a silent default" (EAR5); the sibling's runs (test 3 unstable, untraced) match EAR4, traced.
- Act 2 probes (<SCRATCH>/harness/p-act2.js):
  Q1: conversion under an `age` that wraps for this machine's key and a stranger, not the spare
  (same stanza count): exit 0, "6 file(s) encrypted, each proved to open ...", 0 plain copies
  left, local key opens 6, the spare opens 0. `--verify --deep` with the local key exit 0; with
  CCARCHIVE_IDENTITY=<spare> exit 1, "LOCKED 6". Finding formed at reconcile (EAR16).
  Q7: the installed `age-keygen -o <existing file>`: exit 1, file unchanged; on a new file under
  umask 000: mode 600. Holds.
- Q8 check: `grep -n -i "rollup|ledger" instruments/man/ccarchive.1` -> no line; the cloud-history
  caveat is man page line 1102 only; the conversion's report and the posture line carry neither.
  Finding formed at reconcile (EAR17, NIT).

## Act 2 written (2026-12-27 UTC, after 17:32Z by `date -u`)

- Reconcile: the sibling's nine questions answered one by one in <BRIEF>. Already answered by
  act 1: Q2 (EAR10), Q3 (A5 row; not raised), Q4 (EAR12), Q5 (EAR3), Q6 (EAR6), Q9 (EAR1, A7).
  Confirmed by a new probe: Q7. Formed at reconcile: EAR16 (Q1, MINOR), EAR17 (Q8, NIT).
  Additions to act-1 counsel, marked as formed at reconcile: EAR1 (the tagged signature CB3
  asks for can be the gate), EAR2 (an evicted named file is not downloaded: remove nothing),
  EAR3 (§ 15's "Unchanged" row is stale since deaa348a).
- No act-1 finding or severity was changed. EAR3 kept at MODERATE against CB1's MAJOR, on the
  criterion that EAR3 needs the operator's `--rekey --accept-unverified` and CB1 needed nothing.
- Final verdict: Not ready to use (for encrypting a real archive; sound to leave switched off).
  Final tally: 17 findings: 2 MAJOR (EAR1, EAR2), 3 MODERATE (EAR3-EAR5), 9 MINOR (EAR6-EAR13,
  EAR16), 3 NIT (EAR14, EAR15, EAR17). Classes are tabled in <BRIEF>.
- <BRIEF>: act 2 appended below a second `---` divider; Status line set to the verdict. The
  held copy was read, not edited or moved; its text was not folded in (the orchestrator's step).
  After the last edit: leakscan, secretscan, datescan, pathscan clean on the file; no prose line
  over 100 columns below the first divider; `git status --short` shows the brief alone.
- Named NOT RUN in act 2 as well: a real synced folder (eviction exercised through the simulate
  seam only).
- Scratch: worlds, throwaway keys and drafts removed; <SCRATCH>/harness (the probe scripts, no
  key, no capture) left for whoever re-runs the method.
