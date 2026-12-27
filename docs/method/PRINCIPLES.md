# Design principles — the doctrine every piece of work is measured against

The design doctrine for all technical work — designs are measured against it
before any build exists. Work that violates one of these
**without a stated, deliberate reason is a defect, not a style choice.** They
overlap on purpose — grouped so the overlaps reinforce rather than repeat — and
each carries a *generalised case* so it stays actionable, not abstract. (A
principle stripped of its cases is theatre; the cases are what make it teachable.)

**The apex (§0) sits above all of this** — honesty is absolute, adaptation is
continuous. It is canonical in [`00-APEX.md`](00-APEX.md) and is
**not** on the precedence ladder below: it is never traded against a design
goal; it bounds the whole ladder. What follows resolves collisions *among* the
design principles §1–9. §10 and §11 are not rungs on it: they ask what strength
is for and how an option is judged, before the ladder applies.

*Estate/product-specific bearings and the decided review case-law live in the
child repo that produced them (e.g. `ros`); this file is the general statement
they point up to. Children point up; the parent never points down for truth.*

## 1. Resilience — degrade, don't collapse

Keep the core job running when a part fails, is slow, or is unreachable. Partial
service beats total failure.

- **Graceful degradation.** Maintain reduced/partial function instead of failing
  whole. *Case:* a batch operation that refused the *entire* run when one target
  failed — so a single unreachable node blocked maintaining every healthy one —
  is the motivating anti-pattern. The fix: the ones that can proceed do; the ones
  that can't are skipped and reported loudly.
- **Fault isolation / bulkhead.** Compartmentalise so a failure in one partition
  can't cascade — per-unit error isolation, separate sessions, a bad input for
  one item never sinks the others.
- **Circuit breaker.** Detect a failing/hanging dependency, stop calling it fast,
  return a fallback rather than blocking. A wedged dependency is skipped on a
  timeout, never waited on indefinitely.
- **Fail-safe by design.** The state a component lands in *on failure* is the
  safe one — wipe-to-known-good, quarantine the unknown, default destructive
  actions to deny.
- **Fail-fast on bad input.** Reject corrupt/invalid data at the edge, before it
  propagates — strict schema, canonicalising validators, so a typo fails locally
  and never silently downstream. *The tension worth naming:* fail-fast on **our**
  bad data at the edge; degrade gracefully on a **remote peer's** failure. Both,
  at the right layer.
- **Design the unhappy path too.** Every feature specifies what happens when the
  dependency is offline, the field missing, the write rejected, the secret won't
  decrypt — not just the happy path. Half the value of an approach review is
  catching a happy-path-only build.
- **Build the way back before the way forward.** Every destructive action carries
  its restore path, designed *first* (not fail-safe's "where do we land" but
  carrying the rope on the way in). A destructive verb with no stated way back is
  not finished. (See [`DATA-PROTECTION.md`](DATA-PROTECTION.md); serves
  precedence rule 1.)
- **Say what being interrupted looks like, before starting.** The way back
  above covers an operation that is *wrong*; one long enough to be interrupted
  fails differently, by stopping at a state that is neither the before nor the
  after and may *look like* the after. So one that the session, the connection
  or the operator could leave before it finishes, and whose half-done state
  would pass for finished or cost real work to redo, gets three answers in
  advance. **Does it survive the operator going away?** Detached, supervised or
  restartable, checked against what the host actually offers: a foreground
  process over SSH is none of those, and the right answer can differ with who is
  driving. **Can it resume without redoing the work, and can an interruption
  leave something that looks finished but is not?** The first is efficiency; the
  second is correctness (a half-copied file sitting at its real name). **How is
  completion proven, not assumed?** A verification pass that runs whether or not
  the operation reported success, because the interesting case reported nothing
  at all. Verification must not be asked to carry the whole load: it catches the
  truncation, but not creating it is the better design. The test is not "is this
  reversible" but "what does half of this look like, and would I be able to
  tell?" The same shape covers a bulk API job, a multi-hour build, a batch of
  writes to a third party and an agent loop that outlives its session, whose
  detail is `CONCURRENCY.md` § *Surviving an interrupted session* and
  `AUTONOMY.md` § *A limit the tooling imposes is managed, never fatal*. Below
  that line it is not a checklist: a short operation's interruption is usually
  obvious and harmless, and a rule that fires on every command gets skipped.
  (Mike's commission, 2026-08-22: roadmap 340/010. Where the line sits is the
  house's reading, not his words.)
- **Design the way out before the way in.** Before adopting an external
  dependency — a library, a service, a platform — first establish how you keep
  working *without* it: a fallback, an export/migration path, a swappable seam,
  or the ability to run degraded. Adopt only once that exit exists. A dependency
  you can't leave owns you, and the exit is cheapest to build at adoption time —
  near-impossible to retrofit mid-outage. The runtime faces of this are the
  circuit breaker and graceful degradation above; this is the *design-time*
  commitment that earns them. (Zero-dependency tooling is the limit case — the
  exit is never needing the door; cf. [`REACH.md`](REACH.md) escalate-cheapest-
  first and never mint access you can't withdraw.)

## 2. Structure — simple, decoupled, one source of truth

- **KISS.** Prefer the simple design over the clever one; when two designs work,
  ship the smaller. Don't add accidental complexity to an already-complex system.
- **DRY.** One authoritative home for each fact and each piece of logic.
  Duplicated truth is a future divergence bug (this is [`EVIDENCE.md`](EVIDENCE.md)
  §9 and [`PROPAGATION.md`](PROPAGATION.md)'s one-source rule, at the design layer).
- **Loose coupling / modular architecture.** Components talk through narrow,
  explicit contracts, not shared internals. *Case:* the federation pattern — each
  domain is its own tool behind a thin orchestrator, joined by a structured-output
  + exit-code seam, not merged into a monolith.
- **Unix philosophy.** Do one thing well; compose small sharp tools; emit
  structured output designed to feed the next (unknown) program. Each verb is one
  job; `--json`/exit codes make the tool a citizen of a larger pipeline. The
  spirit: modularity, composition, transparency, least surprise.
- **Human-readable output carries a machine-readable twin.** The Unix bullet
  above as a hard rule, stated because it's cheap at build time and expensive to
  retrofit: any tool we build that prints for a human — a CLI verb, a scanner, a
  report — must *also* offer the same result machine-readable (`--json` plus
  honest exit codes; §6 *Observable by design* is the same rule at the
  system-behaviour layer). Every tool is a future pipeline citizen whether or
  not today's caller is a person. Scope: tools whose output can feed another
  program; an inherently interactive surface (a web app's UI) is out of scope,
  though the service behind it still earns an API — the test is *if a human
  reads the output, twin it; if a human operates a live surface, the service
  beneath it earns the API*. Omitting the machine surface is the choice that
  needs a stated reason, never the default.
- **API first — the UI is one client among many.** The twin rule above at the
  service layer, and it binds **where we design the service**: the API
  contract is designed first and is the single source of truth; the product's
  capabilities — the data and the business logic — land behind that API
  *before* any surface is built on them, and every surface (web app, CLI,
  automation, another product) rides the same contract. A web front end holds
  presentation only. A capability reachable only by clicking is a capability
  the pipeline, the agent, and the next integration cannot reach. *Scope:*
  this governs services we are in a position to design — a capability that
  serves, or will serve, more than one surface, or that is itself a service; a
  single-surface CLI tool already satisfies it through the machine twin above
  (its `--json` and exit codes are the contract), no separate API layer
  required. **Consuming a third-party system is out of scope:** there the
  provider has already made the design decision, and we use whichever
  interfaces it offers the job requires — the API where it serves, another
  provided channel where it doesn't. *Case:* `tiki` drives RouterOS through
  its REST API for steady-state convergence, and over SSH/SFTP where REST
  doesn't serve — the pre-apply snapshot, on-device key generation for PKI,
  the rescue upload — each a stated, reasoned choice, not drift. Producing our
  own services API-first is adopted standing practice (decided 2026-07-14;
  scope sharpened to producer-side by the principal, 2026-07-14 applied-batch
  cold pass F1), with the estate's planned orchestration layer as its first
  intended case.
- **One responsive web app, mobile-first.** When the human surface is a web
  app, build it as a *single* responsive app: designed for the smallest screen
  first — which forces the core content forward and keeps it fast — and scaled
  up by CSS for larger devices. One responsive artefact already serves every
  form factor, so a separate *web* mobile edition adds no capability and
  duplicates every product truth: DRY violated at the presentation layer, two
  surfaces diverging from the day they fork. A *native* app is different in
  kind — a distinct client medium bringing capabilities the web surface cannot
  (offline, push, device sensors), riding the API-first contract like any
  other client. The ban is on forking the web surface, never on adding
  clients. A desktop-only layout that breaks on the phone actually in the
  operator's hand fails the same test from the other side. Adopted as standing
  practice (decided 2026-07-14); no shipped worked case in the fleet yet — the
  first web surface built here becomes the case.
- **A commodity sub-feature sits behind a swappable seam.** Many commodity
  capabilities a build needs — a PKI CA, a secret store, a web server, a
  hypervisor — exist as mature full-featured products. Building the minimal
  in-house version is legitimate *when it earns its keep* (it keeps "works out
  of the box" true, with zero external dependencies), but it goes behind a
  loosely coupled, pluggable seam so a real product can replace it without
  touching the core. The in-house component is a *default implementation of an
  interface*, never a load-bearing wall the architecture hardens around. When
  nothing needs the out-of-the-box default — the deployment already runs the
  mature product — adopt that product outright rather than build (KISS,
  precedence 5–6); and where the commodity is security-critical (a CA, a secret
  store), the minimal in-house build is held to §5 (security by design), not
  waved through as cheap. *Case:* `tiki`'s PKI CA — a built-in CA so
  certificate issuance works out of the box, specified from the outset as
  swappable for an external CA behind a pluggable backend seam (direction set
  2026-07-12; the seam's first slice shipped 2026-07-14, its own review owed).

## 3. Interaction model — events over polling

Prefer events and triggers; avoid polling, timers, and schedules. The latter
have a place, but only on a clear, stated need — a poll loop is a standing cost
*and* a staleness window. Convergence rides a triggered action, not a blind
sweep; recovery fires on an event. When a timer **is** the right tool, say why
(and bound the staleness — see the timer-vs-event situation test). *Case:*
configuration converges on a deliberately-triggered apply, never a cron sweep;
the wipe-to-known-good recovery path fires on a physical button event, not a
watchdog poll.

## 4. State & concurrency

- **Stateless and asynchronous by default**, unless there's a clear case against.
  Keep no authoritative state of your own where the world already holds it: derive
  desired truth from the source, treat the live system as the actual truth, and
  re-derive each run. Introduce persistent state only where the value is real and
  the staleness is managed.
- **Idempotent and convergent by default.** A verb declares desired state and
  converges toward it; running it twice is safe and the second run is a no-op.
  This is the property that makes automation safe at all — a verb that is not
  re-run-safe must say so **loudly** and is not automatable. (Serves rule 1.)
  *Case:* a plan/apply engine that diffs desired against live and pushes only
  the delta; its removal verb diffs clean against an already-swept target, so
  a retried run cannot double-fire.

## 5. Security, privacy, cost — by design, not bolted on

- **Privacy, security, and financial efficiency are design inputs from the first
  line**, not later hardening passes. Secrets never land inline; personal
  data held only for a recorded purpose; cost is a written policy, not an
  afterthought. Enumerating a design's threats belongs in this first-line work —
  name what could attack a surface before building it, right-sized
  ([`REVIEW.md`](REVIEW.md), the security lens at design altitude; a
  lightweight pass, not full STRIDE ceremony).
- **Secure by default — a new surface opens closed.** Any new surface — a config
  key, a service, a feature flag, a port, a permission, an exposed path —
  **defaults to closed or minimal**, and *opening* it needs a stated, deliberate
  reason: the same "stated bridge" grammar §7 gives a hand-action and the
  precedence order gives every exception. This generalises the deny-by-default
  cases scattered across the doctrine — fail-safe lands on *deny* (§1), the
  credential defaults below take the least scope, Zero Trust below grants *no*
  trust on network location alone — into one posture: the default state is the
  safe, minimal one, and every widening is an explicit act carrying its reason. A
  surface that opens by default and must be *closed* by hand is the anti-pattern;
  the silent-open default is where insecure configuration hides. (Grounded: the
  2026-07-22 security-canon gap map — the deny-by-default pieces were held for
  access and failure states, the general secure-default posture was not.)
- **Reproducible, least, just-in-time, short-lived credentials.** Secrets and
  privileges are the smallest set the task needs (least privilege), granted at
  the moment of use (just-in-time), and expiring (short-lived). The standing,
  broad, forever credential is the anti-pattern. Two classes:
  - **Internal** (both ends are ours) — the shared secret rotates mechanically at
    will; losing it costs a rotation, not knowledge.
  - **External** (third-party APIs) — carry the *code* that regenerates the
    credential on demand behind a one-off human approval; never a hand-kept
    irreplaceable token.

  *Honest pattern:* real systems often start with standing credentials — those
  are reproducible but neither JIT nor short-lived. The triad is the *direction*;
  each standing credential is a tracked debt to shorten, not a resting state.
  (Serves rule 1: a short-lived least credential has a small blast radius.)
  *Case:* an automation user on a platform that offers no per-session grant
  stays standing — reproducible and policy-tiered as the first least-privilege
  step, with its standing-and-forever nature recorded as the tracked debt
  rather than silently accepted. Where such a credential is used only
  irregularly or rarely, the next rung is **no credential at rest**: delete it
  between uses and make its rebuild cheap, automated and tested
  ([`SECRETS.md`](SECRETS.md) § *The credential triad*; a one-case claim).
- **Zero Trust — the NIST SP 800-207 tenets, right-sized.** No asset is inherently
  trusted; verify explicitly; least privilege; assume breach; network location
  alone grants no trust. NIST's own caveat is that not every tenet is achievable
  in pure form — so implement the achievable and **name the gap** rather than
  claim the posture. A location control (fencing to an internal range) is kept as
  defence-in-depth, never *as* the trust decision. *A control stricter than its
  threat trains bypass* — Zero Trust is the target; each unmet tenet is a stated,
  tracked debt, not a silent miss. (See [`AUTONOMY.md`](AUTONOMY.md),
  [`DATA-PROTECTION.md`](DATA-PROTECTION.md).)
- **Hashes: SHA-2 or stronger, never MD5 or SHA-1 for what we emit.** Any hash
  or checksum the estate writes (a verification pass, a manifest, a cache key, a
  fingerprint) uses the SHA-2 family or stronger: SHA-256/512, SHA-3, BLAKE2/3.
  MD5 and SHA-1 never serve anything that must resist tampering, and are out by
  default elsewhere too: that MD5 is adequate against accidental corruption is
  true and beside the point, because a weak primitive written into one script
  gets copied into a context where collision resistance matters, and the copy
  carries no memory of the reasoning that excused it. SHA-256 costs approximately
  nothing. A digest cut short is only as strong as the part kept, a bare hash of
  any strength does not prove who wrote the value (a key or a signature does),
  and a password needs a password hash. *The scope is what we emit.* Outside it
  is any value whose algorithm someone else fixed, or that is already written:
  an upstream vendor's published MD5, git's own object ids, a format or protocol
  that mandates its checksum (PNG's CRC-32), a name an earlier version of a tool
  wrote, and a document quoting a historical digest. Check a download against
  the strongest digest or signature its source offers; where that is only an
  MD5, it is evidence against corruption and none against tampering. It sits
  here, not in [`CONVENTIONS.md`](CONVENTIONS.md): that doc declares the *frame*
  a value is read against, this is a build-time security choice. No scanner: a
  sweep of the child repos on 2026-11-20 found 6 true breaks in 1,600 matching
  lines. *The class it belongs to:* where the principal holds a standing
  preference about a primitive (compression, encoding, key size, cipher suite,
  RNG source), do not pick one silently on adequacy grounds; take the stated
  one, or ask. The stated ones live in this section and, for encoding, in
  `CONVENTIONS.md`. (Mike's commission, 2026-08-22, *"sha2 or better that is"*:
  roadmap 330/010. The exemptions and the class are the house's reading, not his
  words.)
- **Compare in full: never weaken the primitive you chose.** When you write a
  check that decides something, compare the whole value, never a digest cut to
  a prefix, a sample standing for the set, or size and time standing for
  content. Shorten for display only, and after the comparison. **Where the
  failure would be irreversible (a deletion, an overwrite, a publication), the
  check is exact**, and long odds are not an answer: a probability is a model,
  and the check owes evidence. A residual that cannot be removed is printed in
  the check's own output, where the person deciding reads it, never reasoned
  about privately; so a check that must be cheaper names what it compared
  ("size and time match", not "unchanged"). *The scope is self-inflicted
  weakening:* SHA-256 is itself probabilistic, and using all of it is enough.
  No scanner: whether a shortened value reaches a comparison takes a reader.
  (Mike, 2026-08-23, on a data-integrity check that compared the first 16 hex
  characters of a SHA-256 and was then defended by odds: *"assumptions like '64
  bits is still far past accidental collision on manifests this size' are not
  acceptable when we are talking about potential for data loss… I need you to
  understand that I consider that unacceptable in all future endeavours."* His
  words are about data loss; the wider rule is the repo's reading: roadmap
  350/010.)

## 6. Legibility — observable, provenanced

The enforcement arm of "tell the truth": a principle whose violation is invisible
isn't a principle, and a system that outlives any one session's understanding
must carry its own evidence.

- **Observable by design.** Every action reports what it did *and* what it did
  not do; **silent success is as much a defect as silent failure.** Structured
  output + exit codes on every verb; a bounded sweep says what it dropped ("no
  silent caps"); a partial result must announce that it's partial.
- **Every fact carries provenance; every claim carries its test.** Facts are
  dated and attributed; claims state what would prove them wrong and when that
  check runs. *The cautionary case:* a "proven" comment committed shortly after
  its proof was quietly voided — an undated, untested claim is a future lie. When
  a learning is refined, sweep the stale claims in the *same* commit. **The
  sweep's surface list is the whole repo, stated here because two sweeps have
  now treated "in-repo restatements" as `docs/` only** (the second miss left
  the session-onramp skill teaching a superseded apex — ZL1, ruled
  2026-08-04): the doctrine surface (`docs/`), the **plugin surfaces**
  (`skills/`), the templates (`docs/build/templates/`), and —
  via the propagation lane, at each child's next pin bump — children's
  inlined floor blocks. A restatement surface not on this list is added to
  it, not swept by memory. (This is
  [`EVIDENCE.md`](EVIDENCE.md) at the system-behaviour layer.)

## 7. Reproducibility — infrastructure is code

Last of the original seven — positions here are stable so §N citations hold —
but logically first: the axiom the rest serves. Every
piece of infrastructure is reproducible from code — it exists because the source
says so, and can be rebuilt from source + secrets alone. Nothing exists that
can't be regenerated.

- **No snowflakes.** A setting that lives only in a running system's head —
  hand-config nobody codified — is a latent outage: when the box dies, the
  knowledge dies with it.
- **The code is the source of truth; the live system is a cache.** Desired state
  lives in version control; the live system is a convergence target, never the
  master. The acid test: you could lose every node and rebuild from the repo +
  the secret store.
- **The secret store is not exempt.** "Rebuild from repo + secret store" is not
  the floor — the store *itself* is reproducible: throw it away and regenerate.
  No hand-kept irreplaceable token anywhere; even a secret is *code + a repeatable
  procedure*. (Mechanism in §5.)
- **Codify before you converge; a hand-action is only a stated bridge.** A live
  fix may precede its codification, but only as a **logged, temporary** bridge
  carrying a follow-up to bring it into code — or as a documented permanent
  exception where codifying is genuinely unsafe (e.g. an action that would sever
  the agent's own access mid-run). Never as steady state. (Serves rule 1: a
  reproducible system is a recoverable one; and rule 2: undated hand-state is a
  future lie.) *Case:* recurring hand-surgery on live systems — removing a
  retired record's leftover state by hand — was recognised as exactly the
  infrastructure not yet reproducible from code; the fix was to build the
  codified removal verb and treat each interim hand-run as a tracked debt, not
  a workflow to keep.

## 8. Leverage — invest now to stop paying later

*Added after the original seven: where §1–7 say how to build well, this says how
much to build, and when. The "productive laziness" principle — minimising total
work **over time** is the virtue, and it usually means spending **more** at this
moment, not less. The lazy-in-the-moment choice (the one-off hand-fix, the
copy-paste, the quick patch) is often the expensive one, because the work is paid
again every time it recurs. Laziness done right is leverage: pay once to stop
paying.*

- **Design out the work.** The best work is work that never has to be done again.
  A design decision that eliminates a whole *class* of future effort beats one
  that handles each instance well. *Case:* the "thin anchor, fat pointer"
  propagation ([`PROPAGATION.md`](PROPAGATION.md)) — a child links to the doctrine
  instead of copying it, so no re-sync work exists when the doctrine moves;
  one-source (§2 DRY) is this principle applied to facts. Prefer the architecture
  that makes a future problem *impossible* over the one that only makes it
  *manageable*. *Security case:* the zero-dep house ethos (`tools/README.md`) is
  a **supply-chain control** by this principle — depending on nothing designs out
  the whole class of dependency-vulnerability screening, rather than importing an
  SCA pipeline to manage it. The residual it cannot zero — the CI actions the
  build still consumes (now SHA-pinned), the trusted toolchain, a future release
  artefact's SBOM — is named and bounded in `tools/README.md`, not pretended
  away. (Grounded: the 2026-07-22 security-canon gap map.)
- **Build the reliable tool once; reuse it forever.** When a task will recur,
  doing the hard work now to build a sharp, tested, reusable tool pays back on
  every run — and it buys more than time: a machine gives *consistent, robust*
  outputs where a hand-repeat drifts and errs. *Case:* the scan triad (built once,
  gating every commit in every repo identically) and the codified removal verb
  that replaced recurring hand-surgery (§7). The tool the agent builds is itself a
  source the apex governs ([`EVIDENCE.md`](EVIDENCE.md) §14): "build the tool"
  means build it *tested and honest*, not a fragile script that just moves the
  cost to debugging it later.
- **Solve once, reuse the building block, at both scopes.** Mike's principle
  (2026-07-25, captured in paraphrase): solve a problem once, then compose from
  the blocks you already have; never re-solve a solved problem. Inside one repo
  the bullet above and one-source (§2 DRY, [`EVIDENCE.md`](EVIDENCE.md) §9)
  already hold it: one implementation of a capability, many consumers, as when
  a network tool handles its wire protocol in one module every use case calls.
  The wider reach is across repos, where the block is also intelligence and
  case-law. A problem solved in one repo's domain becomes a block for the others
  by three flows, all in [`PROPAGATION.md`](PROPAGATION.md): up (§ *Pointing
  up*), down (§ *The mechanism*) and lateral (§ *The same route between any two
  repos*). Code and knowledge obey the same law: factor the reusable thing, then
  consume it, whether it is a function or a doctrine. That makes atelier the
  fleet's shared library for knowledge, as that module is within its tool. The
  grounding is uneven and stated: the up and down flows are practised, atelier
  itself being extracted mostly from one child; the lateral route is the
  youngest, written 2026-11-08.

**The discipline — not a licence to gold-plate.** The payback comes from *real*
recurrence or a *real* avoided class of work, never an imagined future need. The
strong case is *observed* recurrence — it has already recurred; a predicted
recurrence is a claim like any other and carries its test (§6).
Over-building a general tool for a task that happens once is the same waste facing
the other way (KISS, §2; keep-it-cheap, precedence rule 6). Match the investment
to how often the work will actually recur — and it never buys a shortcut through
§0–§2: an "efficient" tool that lies about its result costs more trust than any
time it saved.

## 9. Data modelling — every fact carries its time dimension

*Added 2026-08-08 (Mike). §1–8 govern the code and the system; this one governs
the **data the system holds about the world**, which the other eight reach only
at the system-evidence layer (§6). The gap was structural: code gets a time
dimension for free — git records when every line was created, changed and
removed — so the habit of
asking "when?" never has to be learned for code. Data has no git. Nothing
supplies the missing dimension later, and nobody notices it is missing until the
first question that needs it cannot be answered.*

**The rule: data — application, system or user — carries the time dimension its
domain implies.** Not a uniform stamp bolted on every table: the *shape* of the
dimension is context-dependent, and modelling it is part of designing the data,
alongside its fields and its keys.

- **Two clocks, kept apart.** *World time* is when the thing was true out there;
  *record time* is when we learned it, wrote it, or last confirmed it. They are
  different facts and they diverge — you find out on Tuesday about something that
  happened in March. (Record time is itself a family: when we learned it, when
  we wrote it and when we last confirmed it can each differ, and staleness needs
  the last-confirmed one. It is sized by the same question test below, not
  assumed to be three columns.) Collapse them into one column and two whole
  question classes
  become unanswerable: "was this true on date X?" (world) and "what did we
  believe on date X, and how stale is it now?" (record). Most datasets need both;
  the ones that genuinely need only one should say which, and why.
- **A stored result carries how it came to be true, not only when.** A field
  holding a *conclusion* — `verified`, `approved`, a price, a status — is an
  assertion, and an assertion with no derivation is both unfalsifiable and
  un-ageable: nothing distinguishes a fact the owner confirmed directly from one
  a scraper inferred and never rechecked, and the two render identically. Store
  the result, and alongside it **when it was established and by what method** —
  by whom, too, where that matters. This is [`EVIDENCE.md`](EVIDENCE.md) §3
  (acquisition method sets error risk) applied at the data layer, and it is what
  makes staleness *computable* rather than felt: a refresh policy can only exist
  if each value knows its own age and how expensively it was obtained. (Mike,
  2026-08-09 — the generalised case below is the shape that prompted it: a bare
  nullable "verified" flag, carrying neither date nor method.)
- **Confidence is worked out from the source, not stored as a number.** "How
  far do we trust this?" is answered from what the record already holds: the
  method that established the fact, who or what supplied it, and its age (the
  bullet above). Store those, and compute confidence when it is asked for, by a
  policy that names how it weighs each method and can justify the weights. A bare
  per-fact score is a claim stronger than its evidence: nobody can defend the
  number, and it goes stale without anyone touching it. The one narrow exception
  is where a single method itself varies (a scraper that is sometimes exact and
  sometimes a guess): there a rough rank, a few named levels and never a number,
  may be stored, because the method alone cannot recover it. Using confidence as
  a bar for whether an inferred fact is admitted at all is a rule about *use*,
  and lives in the policy that applies it, not in a column. (Mike, 2026-11-09,
  choosing from options a session offered: *"Work it out from the source"*. An
  answer, not a ruling in his own words; the owning repo's fix is its own under
  the scope clause below.)
- **Model the lifecycle, not a boolean.** An entity's states are transitions with
  dates, not flags. `closed: true` throws away *when*, cannot represent a
  reopening, and silently rewrites history the moment it flips. A dated
  transition survives all three. The generalised case: **wherever a flag answers
  "is it?", ask whether the real question is "since when, and what before
  that?"** — if it is, the flag is already lossy.
- **A hard delete destroys the dimension outright.** Removing the row removes
  every date attached to it, including the fact that it ever existed. Prefer a
  dated end-state; where a delete is genuinely required (a privacy erasure), it
  is a deliberate, recorded act under precedence rule 1 and
  [`DATA-PROTECTION.md`](DATA-PROTECTION.md), not the default way a thing stops
  being current.
- **Open intervals are legitimate; "unknown" is not "none".** "Started, no end
  yet" is a normal, representable state. So is "we have never established this
  date". A single null standing for both is a lie the next reader cannot detect —
  it reads as "no", and the honest answer was "we don't know" (§0 honesty, at the
  schema layer).
- **How much dimension — the test is the question, not the ceremony.** Full
  bitemporal history is the heavyweight end and most data does not earn it. Ask
  what will be asked of this later — *was it true then · what changed since · how
  stale is this · what did we believe at the time* — and carry the minimum that
  answers those. Carrying less is the defect this principle exists to name;
  carrying more than the questions justify is §2 KISS violated in the other
  direction. **For personal data it is a §5 privacy defect as well:** record-time
  trails and by-whom fields joined to identities are themselves personal data,
  and a retention limit can make the lawful answer *less* dimension than the
  questions would justify. Prefer-a-dated-end-state is a default, not a licence
  to keep what must not be kept.

*Generalised case:* a curated venue guide in this fleet holds records that carry
one nullable "verified" field and a content-pipeline status — and no world time
at all. The dataset therefore cannot say when a venue opened, when it entered the
guide, or distinguish *closed for a refit* from *gone for good*; every one of
those is a question the domain obviously asks. Nothing is wrong with any single
record. The dimension was simply never modelled, and no amount of later care
recovers dates nobody wrote down. **Named as the first retrofit case, not a
closed one** — the gap is live at the time of writing.

**Scope — this binds retrofits as well as new designs** (Mike ruled 2026-08-09).
A dataset that predates the principle is not grandfathered. The obligation is not
that lost dates be backfilled — usually they cannot be, and inventing them would
breach §0 — but that the dimension is **added now, so the clock starts now**, with
the unrecoverable stretch recorded honestly instead of left implicit. The
asymmetry decided it: every day a dataset runs without the dimension is another
day of history nobody can reconstruct later, so deferring a retrofit is not
cost-free waiting, it is ongoing loss. **The fix is owned by the repo that owns
the data**, never by this one — atelier's part ends at the principle and the
propagation pointer that carries it.

**Where the neighbouring rules sit.** This principle says the dimension must
*exist*; [`CONVENTIONS.md`](CONVENTIONS.md) says how each stamp is *written*
once it does (UTC at rest, ISO 8601, labelled deviations) — existence and frame
are different questions, and neither substitutes for the other. Its nearest
neighbour in this file is §6: §6 dates and attributes the system's own facts and
claims, and §9 is the same instinct for the data the system holds. The *state vs
stateless* situation test below ("undated state is a future lie") is this
principle's instance for derived snapshots. [`RECORD.md`](RECORD.md) is the same
instinct already applied to our own record — append-only log, absolute dating
everywhere — which is why the record can be read cold years later and most
application data cannot.

---

## 10. Posture — strength is what you are free to do

Principles §1–9 ask how a thing should be built. This one asks what
being strong is *for*, and answers: **freedom of action.** A posture is measured
by what it lets you do, never by what it forbids.

**Mike's own statement of it (2026-08-17), because the four cases are the
principle:**

> Having a strong security posture means things like we are not scared to connect
> to home wifi networks, hot spot of mobile devices or to allow byod devices to
> connect to our wired and wireless network. Because we are strong enough that
> those are not a threat. We can take out devices wherever we need to and allow
> other on our network. We will know if something goes wrong and address it
>
> Same methodology as secrets must be easy to rotate so exposure isn't an issue.
> Even the form of an exposed secret tells them nothing
>
> And of data protection it's about being able to restore and be confident all
> the data is back in the same state as if nothing happened. Same for dr plans,
> you action them knowing they will work so there is no resistance to using dr
> when you need too

Four cases, one idea: **engineer for the failure being cheap, not for the failure
being impossible.**

- **Recoverability is what licenses action.** Confidence that you can restore,
  rotate, rebuild or eject is what makes the risky-looking act ordinary. The
  work goes into the way back, and the freedom is the return on it. *Case:* a
  secret whose rotation is one command is a secret whose exposure is an
  inconvenience; the same secret with a manual, half-documented rotation path is
  a crisis, at identical exposure. The difference is entirely in the recovery.
- **A control that makes you reluctant to act is failing — even while nothing
  has gone wrong.** This is the diagnostic half, and it is the half that finds
  things, because the cost is paid in *things not done* and therefore never
  appears in an incident record. *Cases:* the disaster-recovery plan nobody
  invokes, the credential nobody rotates, the network nobody will put a device
  on. Each looks like a clean bill of health and is a live failure.
- **Prefer the exposure that tells them nothing.** Where a thing may leak, shape
  it so the leak carries no advantage — a token whose form reveals no structure,
  a store whose contents are opaque to whoever holds the key to the wrong half.
  This is the design-time twin of easy rotation: one makes the exposure cheap to
  undo, the other makes it cheap to have happened.
- **Prove the recovery by exercising it.** A restore path is a claim, and the
  apex bars a claim stronger than its evidence — so an unexercised restore is an
  assumption wearing a mechanism's clothes. Exercise converts it. *Case:* the
  reason "we could restore" and "we have restored" read identically in every
  record we hold is that nothing distinguishes them but the exercise.

🚩 **The precondition, and it carries the whole section.** *"We will know if
something goes wrong and address it"* is doing the load-bearing work above, and
it is the leg with the least mechanism behind it. Rotation-ease is provable by
rotating and restore-confidence by restoring; **detection has no equally cheap
proof**, which makes it the one most likely to be assumed. A posture asserted
without it is the decorative-guard shape at estate scale — the confidence reads
identical either way (`GUARDS.md`). So: claim the freedom that the detection and
the recovery you have actually exercised will support, and no more.

**Where the neighbouring rules sit.** §1's *build the way back before the way
forward* and *design the way out before the way in* are this principle's
build-time instances — they say carry the rope; this says what the rope is for.
§5 sizes controls to threats; this asks whether the threat can be made cheap
enough that the control is not the interesting part. The individual cases live
where they already live and point up here rather than restating it:
[`SECRETS.md`](SECRETS.md) (rotation), [`DATA-PROTECTION.md`](DATA-PROTECTION.md)
(restore, and the exercise that proves it), and [`GUARDS.md`](GUARDS.md),
where this became a **requirement on every guard** by Mike's ruling of the same
day rather than a stance held near them — carried with its two limits: a test
arriving after the work is grounds to declare, never to unwire, and declaring
"forbids the act" is not a failure grade. (The device-joining case in the
quote has no home doc yet; the `ACCESS.md` pointer that once claimed it was
dropped as wrong on the principal's ruling, 2026-08-23.)

## 11. Evaluation — reason from first principles, not by analogy

*The other principles say how to build and what strength is for. This one says
how an option is judged before anything is built, and above all how one is
turned down.*

**The rule.** Boil the question down to the parts you know are true, and build
the answer up from there. What it replaces is reasoning by analogy or
convention: others went a different way, the market never adopted it, it has
always cost this much. Those are evidence to weigh, never verdicts to inherit.
(Mike's meaning, aligned 2026-07-25 when he agreed this belongs in atelier,
captured in paraphrase on board item `160/150`.)

**The teaching case** is the principal's own, held in a session's paraphrase
(`160/150`): an external illustration, not re-measured here. SpaceX broke a
rocket down to the cost of its raw materials, found that came to about 2% of the
finished price, concluded the rest was industry markup rather than physics, and
built and reused from the fundamentals. The price was a convention. The
materials and the physics were the fundamentals.

**The rigour, and the failure mode, live in *you know are true*.** The method
is only as sound as the sorting at its base: telling a real fundamental from a
convention smuggled in as one. From inside the argument a smuggled convention
looks exactly like a fundamental. *It costs too much*, *nobody sells a part for
it*, *that isn't how it's done*: an evaluation resting on any of these is
reasoning by analogy in first principles' clothes. So ask of every base claim
what kind of barrier it is. A law of physics or mathematics is a fundamental. A
price, a market's choice, the products on sale today or a toolchain's current
limit is a state of the world, and states move.

The failure runs the other way too. First principles is not a licence to
ignore evidence, or to press on because the idea is believed in. It raises the
bar for a rejection; it does not remove the bar, and it does not lift the
evidence duty. A claimed fundamental is a claim ([`EVIDENCE.md`](EVIDENCE.md)
§1), and *impossible* is the strongest claim there is: "it cannot work" from
reading alone is not accepted while a cheap test exists (`EVIDENCE.md` §19).

**The practice: grade a rejection, never just state it.** Grounded in a private
child at an early research stage, designing across hardware and firmware where
there is little convention to copy. That frontier is what forced the method to
mature there first. Its rule: before an option is rejected, it is graded by the
kind of barrier actually in the way, and the grade is written down.

| Grade | The barrier | What it licenses |
|---|---|---|
| **Impossible** | A law of physics or mathematics | A terminal rejection. Cite the law. |
| **Forbidden** | A named invariant: a privacy, security or safety line the owner set | A terminal rejection. Cite the invariant: this is a prevention, chosen on purpose (§10). Reopening it means the principal changes the invariant, never a cost or technology input. |
| **Improbable** | Possible, but the odds or economics are poor on today's inputs | Not now. Name the input that would change the answer. |
| **Not-yet-known-how** | Nobody can do it yet, at the stated scope | Not now. Watch the field, and name what would move it. |
| **Done-but-elsewhere** | Solved, in a different context | A presumption to adopt or adapt, not a "not now" (§8: never re-solve a solved problem). |

Four parts of the practice came from the child's own cold review and use, each
a correction the first version needed:

- **Every grade carries its scope.** A grade without one overclaims. A part with
  no peripheral for a function makes that function impossible *on that part*,
  not impossible. The scopes in use: the universe (a law), this part (a named
  component fact), this toolchain (a named library or platform limit), and this
  market today (a named regulatory or economic state). The grade with its scope
  is what a later session checks before treating a "no" as durable.
- **Cost is a bar, not a verdict, and market non-adoption is weak evidence.** A
  thing the market has not adopted may be early, badly packaged, blocked by a
  patent, or never tried by anyone with the right context. The grade governs
  the record, not the spend: an `Improbable` grade with a cheap reopening input
  is not an approval to spend against it. Whether to spend stays with the
  always-confirm floor ([`AUTONOMY.md`](AUTONOMY.md)).
- **A graded rejection is registered, and a not-now one is watched.** Each
  `Forbidden`, `Improbable` or `Not-yet-known-how` rejection gets a row in one
  register, naming the option, its grade and its reopening input, added in the
  same change that grades it. For `Forbidden` that input is only the principal
  changing the invariant, so there is nothing to watch. Without the register,
  *watch the field* names nobody who watches.
- **The decision template asks for the grade.** A record's rejected options
  with no grade make an incomplete record, and the child's decision template
  and review checklist both say so. atelier's own template
  (`docs/decisions/template.md`) does not ask yet; that is owed.

(Grounded: the child's decision record, 2026-07-25, cold-reviewed 2026-07-27
and amended 2026-09-27 on the principal's rulings. The `Forbidden` grade, the
scope, the register and the grade-versus-spend line all came from that review.
It found one more thing worth carrying: two of the child's earlier "never"
verdicts had not been re-graded when the rule landed, though the rule said they
would be. A rule that re-grades past verdicts has to do the sweep, not announce
it.)

---

## Trade-offs: precedence and situation tests

The principles *will* collide. Two tools resolve a collision: a precedence order
for what overrules what, and situation tests for which principle even applies.
Every ruling below generalises a real decided case — precedent, not theory. A new
collision that fits none of these gets **decided, recorded** (in the code comment
at the site, the roadmap item, and — if it generalises — a new line here), and
becomes precedent.

### Precedence — when two principles want different designs

Higher overrules lower; a lower principle is optimised only within shapes the
higher ones already accept. **§0 is not on this ladder** — honesty and
adaptation are never traded against a design principle.

1. **Protect the system and its data.** Never leave a node, network, or dataset
   in a dangerous/unrecoverable state; destructive actions verify first.
2. **Tell the truth.** Never act on data known to be untrustworthy, and never
   emit a claim stronger than its evidence. A wrong action or a false "certain"
   is worse than no action — a false positive spends trust the tool never gets
   back.
3. **Keep the core job running.** Degrade, isolate, skip-loudly — partial service
   beats total failure, but never by violating 1 or 2 (an untrustworthy plan is
   *skipped*, not applied half-read).
4. **Hold the security posture — right-sized.** Least privilege and explicit
   verification, scaled to the actual threat (see gate sizing).
5. **Keep it simple and consistent.** KISS/DRY/least-surprise break ties among
   designs that pass 1–4. Consistency of mechanism usually beats a local
   optimisation of one case.
6. **Keep it cheap.** Tokens, watts, dollars, runtime — optimised last, never by
   weakening the above.

### Situation tests — which principle applies here?

- **Whose failure is it?** *Our* data/logic/config → **fail-fast** at the edge. A
  *remote peer's* failure → **degrade + isolate** (skip it, loudly). *Precedent:*
  one unreachable node must not block healthy ones, but a unit whose *own* plan is
  partial is refused. Same fault, different owner, opposite principle.
- **Is the action reversible?** Read-only/reversible → be permissive, degrade
  freely, run ungated. Destructive/irreversible → fail-safe: gates, confirms,
  re-checks at execute, restore contracts. *Precedent:* observe/plan run anywhere;
  destructive verbs gate and re-check. (Mirrors [`AUTONOMY.md`](AUTONOMY.md)'s
  recoverable-vs-floor line.) A long one answers §1's three questions about
  interruption either way.
- **Claim or action?** An *action* on uncertain data is refused (rule 2). A
  *claim* on uncertain data is allowed but must carry honest confidence and a
  discriminator that survives the alternative explanations — and prefer the
  conservative miss over the false claim. *Precedent:* a discovery step that says
  "possible" and skips what it can't prove; a diagnosis that must not read a
  floored-but-fine input as "broken, certain, replace it".
- **Gate sizing.** Match a control to its threat, not stricter. Over-restriction
  erodes itself: a guard that blocks legitimate routine work trains the operator
  to loosen it, defeating its purpose. *Precedent:* a safety gate re-classed to a
  *looser* tier once it was clear the stricter one blocked exactly the routine
  work the tool existed to do.
- **Prevention, or cheap failure?** Gate sizing above asks how strict a control
  should be; this asks the prior question — whether the failure can be made cheap
  enough that the control stops being the interesting part (§10). Both answers
  are legitimate and they cost differently: prevention buys safety by *removing
  freedom of action*, cheap failure buys the same safety and *returns* the
  freedom, at the price of building the recovery. Prefer cheap failure where the
  recovery is buildable; keep prevention where it is not, and **say which one
  you chose** — an undeclared choice is the defect, not either answer.
  *Precedent:* Mike's 2026-08-17 ruling made this a requirement on every guard
  in the estate, not merely a design preference (`GUARDS.md`).
- **Special case vs uniform mechanism.** When one field/path seems to want
  different semantics from its siblings, keep the mechanism uniform and make the
  special need **loud** (a lint, a report, a stated invariant). Divergent
  semantics are a least-surprise defect that surfaces years later. Escalate to a
  true special case only when the **threat model changes**, and record the trigger.
- **Mitigation under uncertainty.** While a fix's own justification is unproven,
  hold the **narrowest live-proven scope** — extending an unproven mitigation
  extends unproven behaviour.
- **Timer vs event.** Default to the event/trigger. A poll/timer needs a stated
  need *and* a stated staleness bound (e.g. "refuses if the snapshot is older than
  24h"), so the cost and the window are both deliberate.
- **Widen in rings.** A change rolls out bench → one production node → fleet,
  observing between rings. Ask "what ring is this in, and what did the last ring
  show?" before widening. A change that skips a ring needs a stated reason (e.g.
  the delta is identical everywhere and ring 1 proved it).
- **State vs stateless.** Re-derive by default. Introduce persistent state only
  when the value is real *and* the staleness is managed (dated snapshots, age
  checks) — undated state is a future lie (rule 2). This is §9 applied to derived
  state; §9 carries the general form for data the system holds about the world.
- **Codified or hand-done?** Every change lands in code first and converges. An
  out-of-band/hand action is allowed only when codifying it is unsafe
  (self-lockout) or as a **logged bridge** carrying a follow-up to codify it —
  never as steady state.
- **Standing or ephemeral credential?** Default to least + just-in-time +
  short-lived (§5). A standing credential needs a stated reason — usually the
  platform offers no JIT grant — and is a tracked debt, not a resting state.
  Used only rarely? Ask whether it need exist between uses at all (§5).
- **One-off or recurring?** A task that genuinely happens once → do it directly;
  don't build a tool for it (KISS). A task that recurs, or whose manual repetition
  drifts and errs → invest now in the reusable tool or the work-avoiding design;
  the up-front cost pays back and buys consistency (§8). *Precedent:* recurring
  hand-surgery on live state was made a codified verb; a one-shot migration stayed
  a throwaway script. The wrong call in *either* direction is waste — a tool for a
  never-repeated job, or a hand-repeat of a job done weekly.

*A stated deliberate exception is fine; a silent violation is the defect. When a
collision is resolved, the ruling lives in three places: the code comment at the
site, the roadmap item, and — if it generalises — a new precedent line here.*
