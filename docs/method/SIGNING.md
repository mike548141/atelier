# Signing — provenance for a record worth trusting

*Commits are the record, and the record is load-bearing: children pin atelier
by SHA (ADR 0002), reviews cite commits as evidence, and the repo is public —
a push is publication. But a git identity is an **assertion, not an
authentication**: anyone can commit as anyone with two `git config` lines.
Signing closes that gap mechanically (EVIDENCE §12 — enforce by machine, not
by good intention). Standard decided 2026-07-11 (ADR 0007); **activated
2026-07-12** — all five steps of the ladder are live (a dedicated key
registered, the machine wired, atelier's adoption boundary set at a commit that
verifies on both planes, the fleet retrofitted, CI verification in the floor
workflows, warn-first). Flipping CI from warn to block has not happened.
Written before activation deliberately, so the wiring landed against a stated
standard rather than ad-hoc choices.*

## What a signature honestly claims (read this first)

A signed commit proves: **made with custody of this private key, on a machine
holding it**. It does not prove the principal personally typed the change —
in this house most commits are agent-authored under the owner's git identity,
and the same machine key signs them. That is not a loophole; it is the claim.
Authorship nuance is already carried honestly by the `Co-Authored-By` trailer
(RECORD); the signature adds *custody and tamper-evidence*: this commit came
from a trusted machine and has not been altered since. Stating the claim at
its true strength is the apex applied to cryptography — a signature sold as
"the human wrote this" would be an over-claim.

## Two layers, deliberately split by cost

### Layer 1 — commit/tag signing (the standard: adopt fleet-wide)

Git signs with **SSH keys natively** (`gpg.format ssh`, git ≥ 2.34). No GPG
keyring, no external tooling, nothing breaching the tool-install floor — the
zero-dep house ethos answer. The shape:

- **A dedicated ed25519 signing key**, distinct from the auth key.
  Least-privilege (SECRETS' triad): auth and signing then burn independently —
  a compromised auth key doesn't invalidate the signature trust plane, and
  either can be revoked without touching the other. (GitHub permits reusing
  one key for both; the coupling of blast radii is why we don't.)
- **Machine-level config is the mechanism** — signing is a property of the
  machine + key, not of any one repo:

  ```
  git config --global gpg.format ssh
  git config --global user.signingkey <path-to-signing-key>.pub
  git config --global commit.gpgsign true
  git config --global tag.gpgsign true
  git config --global gpg.ssh.allowedSignersFile <path-to-allowed_signers>
  ```

  `/atelier:repo create` additionally bakes `commit.gpgsign=true` repo-locally **when
  the instance profile's `signing` fact says the machine signs** (default off;
  atelier-style profiles keep it on — VP2, 2026-07-22) — belt-and-braces so a
  signing machine's new repo signs even where global config has drifted.
- **One canonical `allowed_signers` file, tracked in atelier** (repo root).
  Public keys are public — safe in a public repo — and one-fact-one-home
  (EVIDENCE §9) says the trust list has exactly one source: machines point
  their git config at it; child CI resolves it **at the child's existing
  atelier pin (ADR 0002), never floating `main`** — a floated trust list
  would let anyone with write access to atelier's main mint trust for every
  child silently, exactly the auth-plane compromise the dedicated key exists
  to survive. (A new key therefore fails child CI until a visible, reviewed
  pin bump — correct behaviour for a trust root. Stated residual: no
  signature CI defends against full write compromise of the repo holding the
  trust list — the attacker self-attests in one push; branch protection is
  the compensating control.) Entries carry the committer email as principal
  by convention and `valid-after` (plus `valid-before` on retirement),
  subject to **two traps that both silently fail an entry's verification**:
  - **Quote the values** (`valid-after="20260711Z"`): the man page's unquoted
    form fails to parse on the estate's own OpenSSH ("missing start quote").
  - **Suffix the timestamp with `Z` (UTC), and set `valid-after` before the
    earliest signed commit's committer time *in UTC*.** Bare `20260712` is read
    in the *verifier's local timezone*, so a list that passes on a UTC+12
    machine fails in a UTC CI runner with "key is not yet valid" — a commit made
    at 02:13 NZST is 14:13 the previous UTC day, which falls before a
    local-midnight `valid-after`. Anchoring the window in UTC makes the local
    hook and CI agree. (Both traps were caught live — the quote trap in the
    2026-07-12 review, the timezone trap by atelier's own CI dogfood the same
    day, before any child was retrofitted.)

  Because a parse or timezone failure is silent, the CI/hook step carries a
  known-signed-fixture selftest whose quoted, `Z`-suffixed `valid-after` turns
  either regression red. The file is **append-only** — a retired key is
  bounded, never deleted, so old signatures stay verifiable forever (proven
  live 2026-07-12: git passes the commit's committer timestamp as the
  verify-time, so a bounded key keeps verifying its own era).
- **GitHub's "Verified" badge is the convenience plane, not the durable one.**
  It requires the public key uploaded to the account as a *signing* key and
  the committer email verified on the account. GitHub's verification record
  is **persistent**: it does not re-verify or retroactively adjust old
  commits when a key's state changes — removing a key leaves its history
  marked Verified (and SSH signing keys carry no revocation semantics there
  at all). The `allowed_signers` file + `git verify-commit` is the durable
  plane not because the badge decays but because the badge is
  GitHub-controlled and unauditable, while the file is self-hosted,
  versioned, and reviewed.

### Layer 2 — release-artefact signing + SBOM (deferred, stated trigger)

Signing *built artefacts* and emitting an SBOM needs external tooling
(cosign/syft-class), which hits the tool-install floor and breaks the
zero-dep house-tool pattern — a deliberate design call, not an oversight.
**Trigger to revisit:** the first real *release* — a published package or
binary that someone else installs. Lightest route if triggered: GitHub's
native artifact attestations (no local tooling). Until an artefact exists,
there is nothing to sign, and standing up the machinery would be ceremony.

## Verification — signing without checking is ceremony

The same read-≠-complied logic as PROPAGATION: a signature nobody verifies
enforces nothing. And verification is **two-plane by necessity, not choice**
(2026-07-12 review, G1): the house PR flow itself mints commits committed by
GitHub — merge/squash commits signed by GitHub's web-flow **GPG** key, never
by any machine key; two already sit in atelier's own `main` (`a0ef731`,
`4b2cf6f`) — and `git verify-commit` on those needs a GPG keyring this estate
doesn't run. A verify step that swept every commit against `allowed_signers`
would red-flag its own repo on first activation.

- **Machine-key commits** (everything not committed by
  `GitHub <noreply@github.com>`): `git log --show-signature` / <!-- leakscan:allow: GitHub's public web-flow committer address, not personal data -->
  `git verify-commit <ref>`, resolved against the canonical
  `allowed_signers`.
- **GitHub server-side commits:** assert
  `gh api repos/<owner>/<repo>/commits/<sha> --jq .commit.verification.verified`
  is `true`. The committer string alone exempts nothing — anyone can set it;
  the API check is what closes the spoof (live-proven on `a0ef731`:
  `verified: true, reason: valid`). `gh` is already the house tool, so
  zero-dep survives.
- **CI:** a `floor.yml` / `ci.yml` step runs both planes over commits **after
  the adoption boundary** (see below). Two execution facts the step encodes:
  the checkout needs `fetch-depth: 0` (the floor template's default depth-1
  sees no history), and the sweep is `git rev-list <boundary>..HEAD`.

**What a push to atelier's `main` must satisfy, as of 2026-12-20** (`160/820`
BY3). Since 2026-10-16 the `main` ruleset's `required_signatures` rule has no
bypass, so GitHub refuses any push to `main`, the owner's included, whose
commits it cannot verify. Its predicate is weaker than the floor's: a
signature GitHub verifies, from any key an account has registered for
signing, or GitHub's own on a web edit or merge; it does not read
`allowed_signers`. The whose-key plane, `signscan` against `allowed_signers`,
is still warn-first on both of the floor's planes. So the platform blocks an
unsigned push to atelier's `main` today, and the flip below is still the
floor's step. The control's strength and the record of the change are ADR
0008's amendments of 2026-10-16 and 2026-12-20. This is atelier's own `main`
only: a child's platform rules are its own.

What verification asserts, honestly: git checks the signing key is a *member*
of `allowed_signers` — it does **not** bind key to committer identity (any
listed key verifies any committer; proven live). The assurance is
machine-level custody unless CI additionally compares the reported principal
to the committer email — not wired, and the decision is still open.

## The adoption boundary — unsigned history is a fact, not a defect

History is **never rewritten to sign it**: atelier's `main` is append-only,
and a force-push would orphan every child's pin (ADR 0002). Each repo's
boundary is simply its first signed commit; verification gates from there
forward. Pre-boundary unsigned history is stated plainly and left alone —
retro-signing would trade the whole propagation mechanism for a badge.

**The value you write in `SIGN_BOUNDARY` is one commit earlier**: the last
unsigned commit, the parent of the boundary. `signscan` reads the range
`<value>..HEAD`, which leaves the named commit out, so naming the first signed
commit itself would leave that commit unchecked. In atelier the boundary is
`958b1ea` and `ci.yml` holds its parent, `450b10d`.

## Commits made by hosted sessions — accepted once, handed back from now on

A hosted (cloud) agent session commits under the vendor's own committer
identity and signs with the vendor's key, not the house key. Found 2026-11-23
(board `115/520`): 28 such commits on atelier's `main`, dated 2026-10-17 and
2026-10-18, fail the machine plane ("No principal matched"), and one unsigned
merge of 2026-09-16 (`0a949b4b`) fails beside them. Under warn-first they are
warnings; the flip would turn them red, and history is never re-signed (see
the adoption boundary above).

**The vendor key is not trusted, deliberately.** It is one published key that
signs every customer's hosted-session commits (the same fingerprint was found
on three unrelated owners' public repos), held for a shared vendor identity
rather than the principal. Adding it to `allowed_signers` would make *anyone's*
hosted-session commit read as the house's. So `allowed_signers` is unchanged.

**The principal's ruling** (2026-11-23, put to him with that measurement), his
pick: *"Accept + cloud hands back"*, whose option text read *"Same, and cloud
sessions never land changes on main themselves; your own sessions land them"*
(the "same" being: accept the 28 as past history and do not trust the vendor
key). Two rules follow:

- **The past is an accepted exception, by name.** `.signscanaccept` at the repo
  root lists each of the 29 commits by its **full** object id, under a stated
  reason. `signscan --accepted <file>` reads it: a listed commit that fails is
  reported and counted as *accepted*, apart from good and bad, and does not
  block; any commit not listed, including a new one by the same identity,
  still fails. There are no ranges and no committer-wide entries (a full id
  hashes the commit's committer, time, tree and parents, so it binds one commit
  and nothing else; an abbreviation is refused). A malformed list (an unreasoned
  entry, a short id, a second field, a duplicate) exits 2 even under `--warn`.
  The list cannot excuse its own newest commit, since a commit cannot contain
  its own id, so it only grows through a commit that verifies on one of the
  two planes. atelier's `ci.yml` passes it at the tested commit, as it passes
  the trust list.
- **From now on, a hosted session hands its work back.** It pushes a branch or
  opens a PR and stops; it never commits to `main` itself. A local session,
  whose machine holds the house key, lands the change by committing it under
  its own signature (a cherry-pick or squash it signs), or through a GitHub
  squash, which the server plane verifies. A merge that keeps the hosted
  session's own commits would carry their failing signatures into `main`, so
  it is not a landing. No new entry is added to `.signscanaccept` for work made
  after the ruling.

## Key handling — where SECRETS' boundary falls

The signing key is **identity-layer, person-level**: per SECRETS' scope
boundary the *durable* copy lives in the operator's personal vault, outside
the estate's cheap-burn store. Custody stated at true strength (2026-07-12
review, G5): signing runs on every commit, so every committing machine holds
a working copy (or an agent session) readable by the agent process — a
standing machine credential, tracked as such per SECRETS, passphrase-in-agent
as the mitigation. The failure modes stay mild — the reason this layer is
cheap to run:

- **Exposure** — remove the key from GitHub (this stops *future* badge
  minting only: existing badges persist, including any the attacker minted
  before removal — the local plane is the only recourse for those), mint a
  replacement, append the new entry to `allowed_signers` and bound the old
  with `valid-before`. Honest limit: bounding is **retirement hygiene, not
  revocation** — the verify-time is the commit's own committer timestamp,
  which a signer controls, so a holder of the retired key can backdate into
  its window and verify locally; GitHub's plane (key registration checked at
  push time) is the complement, and the two cover each other.
- **Loss** — mint and register a new key; nothing becomes unreadable, and
  local verification of old commits is untouched (`allowed_signers` still
  holds the retired public key). Unlike the store master key, a lost signing
  key costs minutes, not access.

## Activation ladder (status: fully active 2026-07-12 — warn-first, two children deferred)

1. **[done 2026-07-12]** **Principal registers a signing key** — generate the
   dedicated key, upload to GitHub as a signing key, name it to the agent. The
   badge additionally needs the committer email verified on the account (it
   already is here; stated for adopters). A new trust surface on his identity
   infra: **his act, never the agent's initiative** (AUTONOMY floor). Optional
   at this step: GitHub vigilant mode (flags unsigned commits "Unverified" —
   including his own pre-boundary history; his call — **left off for now** so
   the pre-retrofit fleet doesn't read red).
2. **[done 2026-07-12]** Agent wires the machine: global git config + the
   canonical `allowed_signers` in atelier (quoted-timestamp entries — see
   above). Adoption boundary is atelier `958b1ea`; proven on both planes
   (`git verify-commit` → good, `gh api …verification.verified` → true). The
   passphrase-protected key is loaded via `ssh-add --apple-use-keychain` so
   signing runs unattended (passphrase-in-agent, per Key handling above).
3. **[done 2026-07-12]** `/atelier:repo create` bakes the repo-local
   `commit.gpgsign=true` into its git-config step (and REPO-STANDARD's new-repo
   process states the same). *(Since 2026-07-22 the bake is gated on the
   instance profile's `signing` fact — VP2; entry kept as history.)*
4. **[done 2026-07-12]** Retrofit the fleet's existing repos; record each
   boundary. The boundary's home resolved as designed: **`SIGN_BOUNDARY` in the
   child's own `floor.yml`**, read by `git rev-list <boundary>..HEAD`. All **10
   children carrying the house floor** retrofit (pin bumped to a signing-aware
   atelier SHA + the floor signing steps + their pre-signing HEAD as boundary);
   7 verified green, 3 (two private children and `rpi`) red on **pre-existing
   scanner debt that predates signing** — they fail at the scanner stage before
   the signing steps run, owner's debt to clear. **Deferred: `faves` and one
   private child** run bespoke `ci.yml`, not the house floor — signing-CI for
   them waits on a separate floor-adoption pass (they still *sign* every commit;
   only their CI *verification* is deferred).
5. **[done 2026-07-12]** CI verification in the floor workflows — both planes
   (machine-key via `tools/signscan.py` + GitHub API), `fetch-depth: 0`, trust
   list at the child's pin (`git show <pin>:allowed_signers`), the
   known-signed-fixture selftest. **Warn-first** (Mike's steer): reports, does
   not block, until the fleet settles; flip instructions live in both workflows.

Vigilant mode stays off until the fleet is fully green (else pre-boundary
history reads "Unverified"); flipping CI from warn to block is the remaining
deliberate step, Mike's call once the pre-existing scanner debt is cleared.

### Answering "would the flip pass?" — `tools/signfleet.py`

Warn-first has a blind spot that cost this estate a wrong belief for six days.
Because `signscan` runs `--warn` everywhere, **no child's floor can fail on
signing** — so a green floor is not evidence that a child signs, only that the
step cannot fail. And on a child whose earlier scanners fail, the signature steps
never execute at all: the job skips the rest. Greens and reds were both mute.

On 2026-07-12 that produced a recorded claim that flipping "wouldn't newly-red"
any child, reasoning from the fact that none of the *scanner-red* children failed
on signing. The reasoning could not carry the claim, and re-probing on 2026-07-19
found **two children that would newly-red — both of them green at the time**.

`signfleet` closes the gap: it runs `signscan` in **blocking** mode against every
discovered child, each resolved the way that child's own CI resolves it — trust
list from atelier's `allowed_signers` **at the child's pin** (never floating
main, per ADR 0002), boundary from the child's own `SIGN_BOUNDARY`. It is
read-only and answers exactly one question: *would the flip pass, today?*

```sh
python3 tools/signfleet.py            # fleet report
python3 tools/signfleet.py --check    # exit 1 if any child would fail
python3 tools/signfleet.py --json     # machine-readable
```

It is a **local** tool, like `pins` — it reads sibling repos on this machine, so
it cannot run in CI, and its test suite is where it is proven. Two honest limits
carried in its docstring: it verifies the **machine plane only** (server-minted
merge/squash commits are reported `deferred`, exactly as `signscan` reports them,
and need the `gh api` plane), and a pass means *today, at this HEAD* — the next
unsigned commit changes the answer. **Run it before the flip, not after.**

## Operational notes (known issues)

- **"couldn't load key" / "incorrect passphrase" on commit.** The signing key is
  passphrase-protected; if it isn't loaded in the ssh-agent, `git commit` fails
  to sign with that cryptic error and writes no commit. **Fix — load it once per
  login:** `ssh-add --apple-use-keychain ~/.ssh/id_ed25519_signing` (drop the
  `--apple-use-keychain` flag off macOS). The flag caches the passphrase in the
  OS keychain so it survives reboots; you should rarely need to re-run it. The
  pre-commit hook now runs a silent test-sign and prints this same remedy the
  moment signing looks unready, so the failure is caught before the scanners'
  work is wasted, not after.

## What lives elsewhere

The key itself, its passphrase, and its vault location — personal, never in
any repo (SECRETS). The per-repo wiring mechanics are in
`build/REPO-STANDARD.md` (step 3) and in the floor workflows (steps 4–5); this
doc stays the *why* and the standard's shape.
