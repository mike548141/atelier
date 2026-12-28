# REPO-STANDARD — the shape every project repo takes

The repo-craft standard: the one shape a software project repo takes, and why.
`method/` is estate-wide and mostly non-code; this is specifically about
**software project repos** — what files exist, where the product lives, what CI
is honest, and how a repo is born or brought up to standard.

This layer owns **repo shape**. It does *not* re-state the cross-cutting
doctrine — where `method/` already owns a rule, this points up rather than
copying it (a second copy drifts). The pointers are load-bearing, not
decoration: read them when they fire.

## The default that binds: product in a subfolder

Where a repo has a **deployable/product artefact**, it lives in a subfolder
(`site/`, `src/`, `pkg/`, …), never mixed with repo scaffolding at the root. The
root holds only meta: README, `docs/`, licence, CI, tools. This keeps *what
ships* cleanly separable from *how the repo is run* — you can point a build, a
publish step, or a reviewer at the product folder without dragging the
scaffolding, and the scaffolding can grow without polluting the artefact.
(Learned the hard way; the static-site exemplar arrived at `site/`
independently.)

It is a strong default, not an invariant — the sizing table below carries the
two honest exceptions (an infra repo *is* its config tree; a docs repo's content
may live at root). Departing anywhere else needs a stated reason, per
`method/PRINCIPLES.md`'s stated-exception rule.

## Size the standard to the repo type

**Not every element fits every repo.** Decide the type first, then apply the
matching set. Ask only if genuinely ambiguous — the type is usually obvious from
what the repo is for.

| Type | Product goes in | Honest CI | Type-specific extras |
|---|---|---|---|
| Static / web site | `site/` | stdlib link-check | NOTICE if it bundles third-party code |
| Package / library / CLI | `src/` or `pkg/` | lint + type-check + test matrix | man page if it exposes a CLI |
| Infra / config | the config tree as-is | lint the config if a linter exists; **if none does, a stated no-gate note, never a silent absence** | secrets policy if it holds any |
| Docs / reference | content at root or `content/` | link-check (optional) | — |

Sizing is a judgement, not a menu: a five-file static site does not need an ADR
directory on day one, and an infra repo's "CI" may honestly be a config linter
and nothing more — but "nothing at all" is only honest when it is *written
down* (the honest-CI rule below: an uncovered gap is documented, not silent).
Apply what earns its place; stub the rest with a note (below).

## The standard file set

Seed from `build/templates/` (they live alongside this standard, one source
the skill and the published methodology share), then **fill every
placeholder with real, grounded content**. A lorem-ipsum ARCHITECTURE is
worse than no ARCHITECTURE — it reads as truth and isn't. If you cannot
ground a doc yet (you don't understand the project), write the stub with a
visible `<!-- TODO -->` and *say so*, rather than inventing. This is the apex
applied to repo docs: a claim no stronger than its evidence — see
`method/EVIDENCE.md`.

**Root:**

- **README.md** — public-facing: what it is, *why*, a structure table, run/setup,
  develop, licence.
- **CLAUDE.md** — the AI session onramp. Session-start read order
  (ARCHITECTURE → ROADMAP → the newest few session files), hard constraints,
  layout, the dev
  loop. For any repo that inherits house doctrine this also carries the standard
  doctrine block (inlined safety floor + SHA-pinned pointer + drift check) — its
  canonical text and wiring live in `method/PROPAGATION.md`, not here.
- **CONTRIBUTING.md** — dev setup, what makes a good change, and the two record
  disciplines (comments say *why*; log the session; ADR the re-litigable
  decisions) — those disciplines are `method/RECORD.md`; CONTRIBUTING points a
  human contributor at them in repo-local terms.
- **CHANGELOG.md** — Keep-a-Changelog shape, newest first; everything under
  _Unreleased_ until there is a reason to tag. The SHA is the version
  (`decisions/` records why); the CHANGELOG is the human-readable index.
- **LICENSE** — one permissive default, chosen per repo. The house default is
  Apache-2.0 (`decisions/0004`). Set the copyright line to the right holder.
- **NOTICE** — only if the repo bundles third-party code; list each component and
  its licence.
- **SECURITY.md** — a private-disclosure policy, seeded **only once the repo is
  public or about to be** — a private repo has no external reporter, so like
  LICENSE and the licenscan gate this is a publish-time artefact, not a birth
  file. Scope it to what the repo *ships*; state the response expectation
  honestly (a solo-maintained repo says best-effort, no guaranteed timeline) and
  claim no bug bounty that does not exist — the apex forbids a claim stronger
  than its evidence. It points reporters at GitHub Private Vulnerability
  Reporting — and **enabling PVR in the repo's settings is part of the same
  seeding act, verified with
  `gh api repos/<owner>/<repo>/private-vulnerability-reporting` →
  `enabled: true`** (a policy
  that routes through a disabled switch is a broken control — SC1,
  2026-07-23). PVR is one of the platform settings the pre-flip gate reads;
  the others, and what to do about them, are in `method/AUTONOMY.md`
  (§ Always confirm). The finding severity + recurrence-prevention practice it
  names is `method/REVIEW.md`'s security lens. Seed from `templates/SECURITY.md`; atelier's
  own root `SECURITY.md` is the worked example. (Grounded: the 2026-07-22
  security-canon gap map.)
- **.gitignore** — always ignores OS litter and **both** Claude settings files
  (`.claude/settings.json`, `.claude/settings.local.json`); add language litter <!-- pathscan:allow: both files are gitignored by design — never on disk in a fresh checkout -->
  per type (`__pycache__/`, `node_modules/`, `.venv/`).
- **.claude/settings.json** — the permission allowlist: the commands a session
  runs **unprompted**. **Not committed** (Mike ruled 2026-07-29, after `rpi`'s
  post-flip cold pass found the published list). Publishing it maps an agent's
  unattended reach for anyone who can open an issue or a PR — a
  *reconnaissance* exposure, not a secrets one, which is exactly why the
  content scanners all report it clean. Seed a clone from
  `templates/claude/settings.json` and let it stay untracked. The rule is
  **uniform, not visibility-conditional** — a rule that binds only on public
  repos becomes silently wrong the day a private repo flips, and every repo
  here is a candidate to flip. Named cost: the allowlist is no longer a shared
  reviewable record of what runs unprompted, and a fresh clone re-prompts until
  it is seeded.
- **.github/workflows/ci.yml** — a *real* correctness gate sized to the repo.
  **Honest CI** is the rule: it must actually gate correctness, and where it
  *cannot* cover something (does the page look right? does the radio associate?),
  say so in a comment and leave that as a documented human step. A green check
  that proves nothing is a phantom-success — the exact failure mode `method/`
  names an instrument must never have.
- **.github/workflows/floor.yml** — the *scanner* floor, for any repo that
  inherits house doctrine: the CI backstop to the pre-commit scan hook (which
  only guards the clone it's installed in). The template is a thin caller of
  atelier's reusable `floor.yml`, which checks atelier out and runs the scanner
  registry (`tools/floor.py`) against the tree on every push + PR — one source,
  no vendored copy, no drift (ADR 0008). The template names no scanner: the
  current roster and what each gates is `tools/README.md`'s to state, and a new
  check reaches every repo on its next push with no edit here. What the repo
  itself decides — its licence assertion, which checks run advisory or disabled
  — lives in `.atelier-floor.json`, below. Distinct from `ci.yml` (which gates
  *correctness*); this gates *publish-safety*.
- **.atelier-floor.json** — what the repo decides about that floor, and the only
  place it decides it: where its records live, the licence it asserts, its
  `visibility` (`"public"` or `"private"`, checked against GitHub in CI:
  declared private but public is the one red, a loud one; undeclared only
  warns), which
  checks run advisory or disabled (with a reason), and — under `local` — checks
  the repo **adds** for itself, each of which may carry a `declares` object
  saying what it answers to (reported, never blocking). One key is read by a
  scanner directly rather
  than by `floor.py`: `roots.pathscan` declares extra resolution roots for a
  repo whose layout `pathscan`'s three base anchors can't reach — a
  `src/<pkg>/` package source root, say — each with a mandatory `why`
  (`tools/pathscan.py`'s own module docstring, DECLARED RESOLUTION ROOTS,
  is the schema's home; 320/010). One key is read by both: `impact.secretscan`
  names, by key name, a credential this repo holds and says what it opens
  (`estate`, `repo` or `local`; not declared is `repo`). A finding on a line that
  names an `estate` key blocks where it would otherwise only be reported. It
  raises and never lowers, so it takes no `why`. A repo that does not declare
  itself private may use class words only, and a bad declaration blocks
  (`tools/README.md` § *Impact*; `020/140`). The layering mirrors doctrine exactly
  (`method/PROPAGATION.md`): a shared floor, a local append, and the child may
  narrow but never contradict (a dated advisory's `kind`, `mandate` or
  `default`, says whether a later date narrows or contradicts: `method/GUARDS.md`
  § *Who may move a deferment's date*). So a rule that is genuinely this repo's — a
  tripwire whose blocklist could never live in a shared repo, say — gets a home
  that keeps the repo *inside* propagation, instead of the bespoke hook that
  takes it out. A local check may not take a fleet check's name, and one whose
  script is missing blocks rather than passing quietly. The test of where a rule
  belongs is not how specific it feels: if another repo would want it, it goes
  upstream to atelier's registry, where every repo gets it. A rule that needs a
  reviewer's judgement, not a script, has the same seam under `checklist`: the
  shared floor is the standing checklist (`method/REVIEW.md`), the block appends
  the repo's own lines, each with a `why`, and one that takes a shared line's
  number is a config error (`tools/README.md`, `checklist.py`).

**docs/** (present to the degree the type earns — see sizing):

- **ARCHITECTURE.md** — compact current-truth: the stack and *why* it's that way.
  It compresses away the deliberation; the ADRs keep it.
- **roadmap/ and ROADMAP.md** — the board, one file per item
  (`roadmap/<NNN>-<section>/<NNN>-<slug>.md`, each section with its own
  `README.md`, and `roadmap/README.md` carrying the legend). `ROADMAP.md` is
  the **generated index**, read every session: never hand-edited, rebuilt with
  `python3 "${ATELIER_TOOLS:-$(git config hooks.atelierTools)}"/board.py
  --rebuild` and checked by the floor's `board` check. A done item stays in its
  own file as `[x]`; there is no archive file. The template ships the store
  form, one starter section and its index, so a new repo is born in
  conformance (`010/240`). A repo still on the retired one-file board is
  converted by the health sweep (`skills/fleet/sweep.md`, healthy item 6), not by
  hand-editing it into shape; a frozen `ROADMAP-DONE.md` is cut into its
  store by `tools/archivecut.py`.
- **sessions/** — the session log: one file per session,
  `<date>-<HHMM>-<slug>.md` named for its start in UTC, and the folder is the
  index (no file lists it). Its `README.md` explains the folder. Read the
  newest few at session start; write the session's own file before finishing.
  This is `method/RECORD.md`'s mechanism — the repo just hosts it. A repo
  still keeping the retired one-file index (`SESSIONS.md`, with any
  `SESSIONS-ARCHIVE.md`) has it retired into the folder by
  `tools/archivecut.py --cut` (`010/270`), never by hand.
- **ECONOMICS.md** — the repo's model/token policy. General shape (which
  model builds, which reviews, session hygiene) is `method/ECONOMICS.md`;
  the repo file carries only what's repo-local, or points up entirely.
- **decisions/** — ADRs named `<YYYY-MM-DD>-<HHMM>-<slug>.md` (`HHMM` in UTC —
  `date -u`, ADR 2026-07-15; coordination-free, per `method/CONCURRENCY.md`;
  files named under retired schemes keep their names). Write one when a decision
  **rejected a plausible alternative** or **rests on hard-won evidence**; skip it
  for reversible choices (a code comment covers those). The when-to-ADR rule is
  `method/RECORD.md`.
- **reviews/** — peer-review briefs: scope + the load-bearing assumptions to
  challenge + the real-world check. The brief-on-top / verdict-below lifecycle
  and the independent-reviewer principle are `method/REVIEW.md`.
- **PERSONAL-DATA.md** — the repo's one list of personal-data exceptions, present
  only where it holds one. What an entry says and who grants it are under
  *Personal data* below; the shape `tools/pdlistscan.py` reads is
  atelier's own copy: a `## PD<n> — <title>` heading per entry, then
  `- **Data:**`, `- **Why held:**`, `- **Granted by:**` and
  `- **May stand in:**` bullets, strings and paths in backticks.

## Repo-craft conventions

- **Comments say _why_, not _what_** — platform quirks, non-obvious constraints,
  the reason a thing is the way it is. Restating the code in prose is noise.
  (The general form is `method/RECORD.md`; it lands here as a code-review bar.)
- **One module per need: code is never repeated.** Mike, 2026-12-05: *"We must
  not reinvent code like that each time, that particualr need must have one
  module of code that all the other tool re-use. Then that module can be
  re-used, strengthened, and we get a maximum return from it."* Before writing
  code for a need, search for what already meets it, and extend that. A second
  copy found later is a defect for the board, like any other. A copy can be
  right (a hook that must run when a shared file is broken): then it says why
  where it stands, and a test holds the two to the same answers. atelier's own
  check is `tools/test_one_module.py`: the needs, their homes and each allowed
  copy with its reason.
- **Personal data is held only for a purpose, and every exception is
  recorded.** Asked whether this rule covered only repos bound for sharing or
  every repo, Mike rejected both boundaries (2026-10-03). His words, which
  replaced the shareable-only rule: *"This is the wrong boundary, for example
  my github username (mike548141) would be considered personally identifable
  inforamtion (PII) as well. It is about the purpose that we collect, use, and
  hold information for. In general all repo's should avoid holding PII but
  there will be exceptions like my github account. Private repos will have
  more exceptions than a public repo because its necessary for the context of
  the work I ordered and there are controls in palce to protect it."* So:
  - **The default, in every repo.** Avoid PII: the names, contact details and
    addresses of real people; health, family and financial detail; and any
    identifier that points at one person, such as an account name. Estate
    detail (hostnames, topology, machine-local paths, client names) is not
    PII, but the same default and the same recording apply to it, and a
    public repo holds none.
  - **The purpose test.** An exception stands only if the work the repo was
    ordered for cannot be done or understood without that very datum, and the
    record names the work. A purpose that a placeholder, a role or an invented
    example would serve equally fails. "Useful", "harmless" and "public
    elsewhere" are not purposes.
  - **Who grants one.** In a public repo only the principal grants an
    exception, in his own words, and the list is closed until he adds to it. A
    session that thinks one is needed stops and asks him; it never adds an
    entry itself. In a private repo the principal's order for the work is the
    grant: a session records what the work needs, marks it as its own call and
    not a ruling, and asks when unsure.
  - **Where it is recorded.** One list per repo, `docs/PERSONAL-DATA.md`. Each
    entry gives the data, why it is held, how it was granted (his words, his
    call, or a session's own choice) and the narrowest set of files it may
    stand in. A repo with no such file must hold none. atelier's own is
    the worked example, and a test keeps it matching the tree. An allow-marker
    on a line an entry covers is written as `method/GUARDS.md` § *Granularity*
    asks, at the narrowest scope and with its reason; that a marker needs an
    entry is this rule's, not that file's. The
    draft exception register (`decisions/2026-10-03-0641-the-exception-register.md`)
    is where the per-exception record is heading.
  - **Found unrecorded.** An exception with no entry is a breach to fix, not a
    line to document around: remove it, or ask the principal for a grant. In
    a public repo history keeps what a push published (`method/RECORD.md`), so
    tell him.
  - **When a private repo widens.** Read its list first. Each entry the new
    audience would see needs the principal's word again, and history holds
    what HEAD no longer shows. Widening stays a floor action
    (`method/AUTONOMY.md`).
  - **What the scans do and do not do.** The leak and secret scans catch the
    *shape* of personal data (an email, an address, a value under a label like
    date of birth, and the literal terms in a machine-local list) and refuse it
    unless a marker with a reason is on the line. They cannot read purpose,
    and a person described in paraphrase passes. A marker records that someone
    judged a line; it is not a grant, and in a public repo it needs one.
- **Grounded, not invented** — see the file-set note; it applies to every doc,
  every commit message, every ROADMAP claim.
- **Private-first** — new repos default private; widening audience is a floor
  action (`method/AUTONOMY.md`). The default's live homes are step 5 of
  *Process — a new repo* below and the profile's `remote.visibility`
  (`skills/repo/instance.yaml.example`).
- **Don't standardise a third-party repo.** Check the remote's owner before
  touching anything; a repo under someone else's org is not yours to reshape.
- **An installed CLI ships both `--help` and a man page — different jobs, not
  two copies of one.** Scope: a tool the repo **installs onto an operator's
  machine** (published to `PATH`, used away from the repo) documents itself in
  two registers; a repo-internal script that runs in place — hooks, CI steps,
  checks invoked from the repo root — owes a good `--help` only. This is the
  sizing table's man-page row given its boundary, and it is why atelier's own
  `tools/` scanners carry no pages: they run in place, in this repo and in
  children's hooks, never installed onto a machine.
  - **`--help` — the digest.** Concise and scannable, fits a screen: a one-line
    synopsis, the options as a flat list, and at most a closing line or two
    saying what the tool does and where the manual is (`… full manual:
    man <tool>`). It serves the user who already knows the tool and wants a
    reminder — it is *not* where rationale or worked examples belong.
  - **`man <tool>(1)` — the full reference.** Plain language: what the tool is and
    *why*, every option explained, and the sections a digest can't carry —
    `FILES`, `EXAMPLES`, `EXIT STATUS`, `NOTES`, `SEE ALSO`. It serves the user
    learning the tool or needing depth.

  The man page is the superset; `--help` is its digest. The one thing both must
  carry is the options list, so that duplication is where drift lives: keep
  prose detail in **one** place (the page), and where the repo has tests, pin
  the superset relation mechanically — assert every flag `--help` prints
  appears in the page (eight of atelier's eleven paged instruments do: `ccapple`,
  `ccarchive`, `ccci`, `ccclose`, `ccfleet`, `cclimitwatch`, `ccrepo`,
  `cctranscript`).
  Ship pages as roff
  under a `man/` dir and have the installer publish them to
  `~/.local/share/man/man1` — auto-found on macOS/BSD `man` and man-db Linux,
  which derive the manpath from `PATH`; a hard-set `MANPATH` environment
  variable overrides that derivation, the one common gotcha. Worked example:
  atelier's `instruments/` (`man/ccarchive.1` + a one-screen `--help`).

## Process — a new repo

1. Create the directory and `git init`; set the git identity (instance-local)
   and, **when the instance profile's `signing` fact says the machine signs**
   (default off), bake repo-local `commit.gpgsign=true` — belt-and-braces so a
   signing machine's repo signs even
   where global config drifted; signing itself is a machine property (SIGNING.md).
2. Seed the file set from `templates/`, sized to the type; put the product in its
   subfolder.
3. Fill placeholders with grounded content; stub-and-flag what you can't ground.
   Then **regenerate the board index** (`board.py --rebuild`, command above):
   the starter item and section title are now yours, and the index is generated
   from them, never hand-edited.
4. Write the first session file and, if the repo inherits house doctrine, stamp
   the CLAUDE.md doctrine block at the current atelier SHA
   (`method/PROPAGATION.md`).
5. Commit. Create the remote **private** by default. The authority to create
   it is the principal's ask itself, when they asked for a repo with a remote.
   It is not "push is recoverable", which covers only the push. If the ask did
   not clearly include a remote (standardising an existing repo, or a local
   experiment), confirm before creating one. *Publishing* (public, or a wider
   audience) is always a floor action (`skills/repo/create.md` step 7 says the
   same).
6. Set **delete-branch-on-merge** on the new remote (`gh repo edit
   --delete-branch-on-merge`) — the landed half of CONCURRENCY's "every branch
   ends put away", made automatic at birth so merged branches never linger.

## Process — standardise an existing repo

1. **Audit** against the file set: what's present, what's missing, what's wrong.
2. Apply the **safe mechanical** bits uniformly — `.gitignore` hygiene, and
   `git rm --cached` any committed OS litter **or either `.claude/`
   settings file** (a repo standardised before 2026-07-29 will still be
   tracking the allowlist — this step previously said to *commit* it, until
   the 2026-08-02 cold pass caught the sentence outliving the ruling, PS1).
   These are low-risk and uniform.
3. For **content docs** (ARCHITECTURE / ADRs): write only what you can
   ground in the actual project. Otherwise stub-and-flag. **Don't churn blindly**
   — a plausible-but-wrong doc is a regression, not progress.
   **The board is a record store, not a content doc.** Before you seed or
   rebuild one, look at what is on disk and take the first case that fits:
   - **One-file board:** a `docs/ROADMAP.md` whose first line is not the
     `<!-- GENERATED by` marker, with or without a `docs/roadmap/` beside it;
     or, where there is no `docs/roadmap/`, a `ROADMAP.md` at the repo root.
     Copy nothing from the template and do not run `board.py --rebuild`, even
     where the `board` check asks for it, until every entry is in an item
     file. The rebuild writes an index of `docs/roadmap/` alone over the file,
     and an entry with no item file is gone while every check reads green.
     The board is **not rewritten here**, and its items are not re-typed: it
     goes to the store conversion (`skills/fleet/sweep.md`, healthy item 6).
   - **Store form already:** a `docs/roadmap/`, or a `docs/ROADMAP.md` that
     opens with the marker. Copy nothing from the template: an existing
     board's items are never overwritten by it.
   - **No board:** none of the above on disk. Seed the store form from the template
     (its `README.md`, one starter section), then run `board.py --rebuild`.

   A frozen `ROADMAP-DONE.md`, or a one-file session log (`SESSIONS.md`,
   `SESSIONS-ARCHIVE.md`), goes to `tools/archivecut.py`.
4. Commit (recoverable — proceed); offer the push if the repo is operated as a
   remote.

## What lives elsewhere (the instance/delivery split)

This standard is the readable, forkable **source**. The concrete machinery is
two hops away, on purpose:

- **Delivery vehicle** — `/atelier:repo create` applies this standard as a
  guided action. It carries the instance-local specifics a shareable doc must not
  (exemplar repo names, git identity, the `gh` account, the workspace path,
  house-convention locale, the default copyright holder). It *inherits from this
  doctrine* rather than re-encoding it, and it **stamps the standard doctrine
  block + SHA pin** (`method/PROPAGATION.md`) into every new repo's CLAUDE.md —
  so no delivery path leaves a repo born wisdom-empty.
- **Templates** — the seed files, in `build/templates/`, alongside this standard:
  the skill and the published methodology share one source. The skill seeds from
  here (renaming `gitignore`→`.gitignore`, `claude/`→`.claude/`,
  `workflows/`→`.github/workflows/`) and fills the placeholders. The CLAUDE.md
  template carries a *stamped copy* of the doctrine block whose canonical text is
  `method/PROPAGATION.md` — a pin bump reviews that wording.
