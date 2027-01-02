# Review — the enforcement half of the doctrine

*`PROPAGATION.md` names the category error: **a doctrine that is read is not a
doctrine that is complied with.** Documents inform; they do not enforce. This is
what enforces — an independent review of the work, before the work is trusted.
The work makes the claim; the review is what earns the right to believe it.*

## Why review, and who reviews

The building model is the worst-placed judge of its own work: it shares every
blind spot that produced the work, and the apex's honesty burden is hardest to
discharge against oneself. So the check is **external** — a separate agent with
fresh context. That is the irreducible core, and it costs nothing an adopter
doesn't already have: **independence, different blind spots, and fresh context**
deliver most of the value even when the reviewer is the *same* model in a new
session. Capability is the multiplier on top, not the precondition: where a more
capable tier exists, deploy it at review — that is where its marginal value per
token is highest — and match reviewer capability to the stakes (see
`ECONOMICS.md`: the reviewer is the cheapest model that does *this* review
well, which for irreversible or structural work is the tier the principal
names — rule 4 below; a mechanical gate — validators, CI — holds the floor for
the routine). The review is not a formality tax on good work; it is the thing that
lets "done" mean *verified* rather than *looks right*.

## Independence is more than fresh context

Fresh context is necessary but not sufficient. A review can be **cold-context yet
warm-questioned**: if the brief carries the framing of the party whose work is
under review, its questions aim where that party was already looking, and the
reviewer — however independent its *context* — inherits those blind spots through
the *ask*.

Two terms, because the rules turn on them. The **author** is the agent (or party)
whose judgement produced the work — the entity whose blind spots are in question,
whatever name the commit metadata carries. The **principal** is the deciding
human the agent serves (00-APEX). Rule 3 presupposes the two are *distinct*.
Where they are not — a solo operator adopting this doctrine for work they wrote
themselves — rule 3 gives nothing (rules 1–2 still deliver): the only remaining
independence is the cold reviewer's findings on the durable record, and an
adopter in that position should know the gap rather than assume the rule
covers it.

The grounding is one case — REACH (2026-07-12): an author-briefed review passed
a doc clean on four pre-seeded questions; an un-briefed adversarial re-run of
the same doc found eight findings, zero overlap, two MAJOR — on the exact
boundary the seeded questions steered around. One case is evidence, not proof,
and this one is confounded (the re-run read post-fix text, was primed to be
adversarial, and two cold reviewers diverge anyway) — what the rules encode is
the *mechanism* it exhibited: **framing leaks through the ask, not just the
context.** Standing test to strengthen or weaken the rules: an author-framed
review of doctrine or structural work earns an un-briefed re-run regardless of
its finding count (count is the wrong credibility test — see *What review is
not*); a pass that is clean *on the seeded questions specifically* is the
strongest trigger. Each such pair is a data point.

So these rules bind on top of fresh context — rules 1–2 whenever the brief is
written by, or on the framing of, the work's author, or carries deferred
material whoever wrote it; rules 3–4 whenever the
work is self-authored doctrine — rule 3 however the review was spawned, rule 4
governing who may spawn it:

1. **The author's questions are a floor, never a fence — and the deferral is
   split, not merely labelled.** The author may seed attack questions — it knows
   where the hard trade-offs were — but seeded questions influence by their very
   existence: their topic and tone suggest where "the risk" lives, and a
   reviewer cannot un-read them. So they sit in a **separate file**,
   `docs/reviews/<date>-<HHMM>-<slug>.deferred.md`, which the reviewer opens as
   a deliberate second act once its own findings are durably written (the same
   shape rule 2 gives prior verdicts). The reviewer names the load-bearing
   assumptions *itself* as its first act (lens 1 below), and treats the brief's
   framing, including its account of *what the work is*, as itself attackable
   (a "grounded in X" in a brief is the author's claim to test, not settled
   scope).

   **Why a separate file and not a section below a divider** (Mike, 2026-07-29;
   this rule previously said "a deferred section of the brief, below the
   divider" and called that structural). **Reading is atomic.** A reviewer told
   to read the brief reads the whole file, so a deferred section is consumed by
   the act it is meant to survive, and its *open only after…* label ends up
   inside the thing it warns about — the rule was **unfollowable**, not merely
   unfollowed, because nobody can know where the divider falls without reading
   past it. Live-proven once already, on this doctrine's own surface: the
   2026-07-21 cold pass ran a pending-changes scanner over a dirty brief and
   the scanner fed the deferred section back into the reviewer pre-draft (SL2,
   *Security & privacy* below).

   **What the split buys, stated honestly.** It makes early exposure a
   deliberate act that leaves a trace — in the session transcript, or in the
   reviewer's own disclosure; nothing in the durable record shows an early
   opening unless the reviewer says so, and a hand reviewer leaves no trace
   at all (DF4, 2026-08-02) — instead of the unavoidable default; it
   does not make early exposure impossible. Only a **context partition** does
   that: where a review runs under an orchestrator, the deferred bytes stay
   with the orchestrator and reach the reviewer on receipt of its committed
   findings — the required shape for rule-4 doctrine passes run that way, and
   the one arrangement that may honestly be called structural **only where the
   deferred bytes never sit on a path the reviewer is given**. Held in the
   scratchpad the harness hands every agent, they are one read away, so the
   shape is no partition at all (the 2026-09-25 cold pass on the scratch
   clause, SK1); held anywhere else on a same-user machine they are still a
   path the reviewer can reach, and the honest name is the one below. Where
   the orchestrator holds them is `CONCURRENCY.md` § *Orchestrated queue
   runs* (never the scratchpad, never a reviewer's working directory). Call
   the rest what it is: a strong default with an audit trail. The reviewer's
   own start-up reading is a door too, and it is closed at the reader (rule 2,
   *the reviewer's start-up reading*).

   **Split for the duration, merged at rest.** When the verdict lands, the
   deferred file is folded into the brief below the verdict and deleted, so
   the durable record keeps the one-file property (`EVIDENCE` §9) and the
   ask, the deferral and the answer cannot drift apart. `tools/reviewscan.py`
   holds the mechanical half: a brief carrying a deferred *section* with no
   verdict beneath it reds the floor, which catches the defect at the moment
   the author writes it, before any reviewer is exposed. The guard keys on
   heading vocabulary (`deferred`/`seeded`, anywhere in a heading — widened
   from a prefix anchor by DF1, 2026-08-02): a section renamed to use
   neither word escapes it, so the check covers the canonical shapes, not
   every possible one — the SKILL's template is the vocabulary source.
2. **Barred from prior reviews until its own findings are committed** —
   committed meaning *durably written to its draft*, before any prior verdict
   is opened. An earlier verdict is another channel for the author's framing;
   the reviewer reads it only after that point — to reconcile, never to anchor.
   Rule 1's split applies here for the same reason it applies there: a new
   brief **points at** the prior verdict's file, never quotes or summarises it
   inline, because an inlined quote is read whether or not the reviewer meant
   to open it.
   Verifying a prior review's decisions (its `[fixed]` claims) is
   reconcile-step work, done after that point — not licence to read early.
   **Sweep the tree with `tools/coldsweep.py`, not a hand-written exclusion**
   (the principal's ruling, 2026-08-17). The bar above was breached four times
   by reviewers who were trying to honour it: the exclusion was written as a
   text prefix, the prefix did not match what the search tool emitted, and the
   sweep ran wide open — once handing a reviewer a prior verdict's findings
   before it wrote its own. The fourth (2026-09-25, a cold pass on the scratch
   clause) came after the ruling: a hand-written `grep -v '^\./docs/…'` on
   the reviewer's first sweep, with output that carried no `./` prefix. The
   rule was restated after each instance and the
   instances kept coming, so the exclusion is now the tool's default and the
   wide sweep is `--include-barred`, which prints a banner telling you to
   disclose it. A wide sweep is not forbidden; an **undisclosed** one is.

   **Read a landing commit with `tools/coldsweep.py --commit <sha>`, never with
   plain `git show`.** The commit's message body is barred until phase 2 (it is
   the author's account of the work), and `git show`, in its default format,
   prints the body before the diff: that is the trap. `--commit` prints the
   subject, stat and diff only, leaves rule 2's barred files out, and with no
   `--path` leaves the board store out too (a landing commit usually edits the
   intent record's item and the queue pointer); name a board file with `--path`
   only where it is the delta, and disclose that you read it (`tools/README.md`,
   *coldsweep*; 160/930, applied 2026-11-09).

   **The reviewer's start-up reading skips the session-log step** (Mike's pick
   from options offered on `160/910`, 2026-11-09: *"Fix the reviewer's side"*;
   an answer, not a ruling in his words). The session log is on this rule's
   barred list, yet a repo's read order has every session read its tail before
   any brief, so a cold reviewer meets the author's or brief-writer's words
   before it has read a line of its brief. The fix sits at the reader, where it
   costs one clause in every repo's read order and cannot be forgotten by a
   writer: a cold reviewer **skips the session-log step** (atelier's `CLAUDE.md`
   step 4; step 3 of the child template), whatever its spawn prompt says, and
   its spawn prompt and the brief say so too. The step's other job, noticing a
   session that died or is still live, is not a reviewer's: it works in a tree
   it was handed. The writer-side duty this replaces (every writer names
   deferred material "by file and count only, never by topic") is withdrawn; it
   bound writers by role, and no check could see whether it was kept. A reviewer
   that did read the tail, by an older prompt or by accident, discloses what it
   met, as a 2026-08-17 brief already told its taker to. **Accepted, not
   closed:** the onramp's other reads before the brief (the board index, recent
   commit subjects) are not on the barred list and carry no writer-side duty
   now; a reviewer discloses anything there that reads as the author's account.
   Also accepted, because no step a reader skips reaches them: the cross-session
   channel (rule 4's disclosed contact covers it), the opening prompt a
   queue-run session is told to follow, branch and worktree names in claims, and
   the barred-path list a brief must print to bar anything. Grounded in two
   recorded occurrences at onramp: 2026-08-17 (a brief-writer read the log tail
   before the brief) and 2026-10-18 (a cold reviewer read a brief-writer's close
   entry before the brief, and disclosed it; `320/720`, which steered no
   finding). A third, 2026-08-02, came by another door, now closed by
   `tools/coldsweep.py`: an author's log entry reached a reviewer mid-pass
   through a sweep.
3. **Findings on self-authored *doctrine* are the principal's to decide,
   not the author's.** Doctrine here is defined by **function, not file type**:
   any rule that governs future agent behaviour, whether it lives in prose, an
   ADR, a schema, a validator, a CI gate, or a template or skill that stamps
   behaviour into other repos — encoding a policy as code does not keep the
   escape. The `[rejected: grounds]` escape below stays sound for
   ordinary code, where a wrong rejection is caught mechanically; it is unsound
   where one agent both wrote the rule and judges the challenge to it. There the
   author records the verdict verbatim and applies nothing on its own; it may
   argue its case per finding, labelled as the author's position and kept below
   the reviewer's text — the decision is the principal's, and taken **informed**:
   the author owes the apex's full plain-language account before the
   principal rules, never a bare finding to rubber-stamp (`00-APEX.md`, *The
   principal's authority is absolute; his rulings are conditioned on being
   informed*). An approval given without that account stands as the
   principal's word but is open to challenge — on the briefing, never on his
   authority — and the challenge is raised to him, by re-briefing and asking
   again. Where a finding already has an answer or ruling on the board, the
   ask names it, so he rules with the earlier word in front of him and not as
   if the finding were new (AR8). This definition decides who rules on a
   finding, never whether a pass is owed: that is the bar in *Whether work
   earns a review at all* below. Where the approval is an **always-confirm
   floor stop** rather than a governance ruling, the order is fixed:
   re-brief *before* the irreversible action, never after (`00-APEX.md`,
   the principal's ruling 2026-08-17).
4. **Self-authored doctrine earns a cold *spawn*, not just a cold context**
   (the principal's ruling, 2026-07-15, after the MODEL-ECONOMICS F1
   walk-through; sharpened by this rule's own cold pass, ruled the same day).
   The highest-stakes category is stated plainly: **self-authored doctrine**
   — work that is doctrine by function (rule 3's definition, single-sourced
   there) whose wording the author's own judgement produced. For that
   category the deferral discipline of rules 1–2 is necessary but not
   sufficient: its residual risk is the author's own compliance, and a wrong
   rule propagates to every repo and every future session that inherits it —
   the widest blast radius in the operating model. Whether a change earns a
   pass at all is the bar in *Whether work earns a review at all* below; this
   rule says who spawns the pass once it does. So the spawn test is a
   single criterion: **the review comes from a session the author neither
   started nor instructed.** The principal, a scheduled batch, and a neutral
   working session are *examples that must each pass that test*, not a list
   of exemptions — an author-written brief, queued by the author into a
   batch the author scheduled, fails it whatever the batch is called. The
   author's handoff when such work is finished: answer the bar's three
   questions in the intent record, then queue the review pointer, or widen
   the subject's open one (ROADMAP `⏳`, naming the delta and the intent
   record — a ceiling as well
   as a floor: refs only, no evaluative account, which belongs in the intent
   record where the reviewer's deferral discipline governs when it is read;
   the author runs `pointerscan` on the pointer it writes, since its
   grammar check is warn-only and the author is the one reader who can act
   on the warning for free),
   **in the same commit that lands the work** — landing = queuing, so no
   window exists in which landed doctrine sits unpointed and commits touching
   its surfaces escape the pointer's delta list (AWA2 ruling, 2026-07-23).
   Under an orchestrator the landing is the orchestrator's merge and the run
   is the author (QR2), so the orchestrator writes the pointer there and runs
   `pointerscan` on it, and its workers write none (`CONCURRENCY.md`
   § *Orchestrated queue runs*).
   A pointer written in the landing commit cannot name that commit's own SHA,
   so the author spells the upper bound self-referentially — "up to and
   including the commit that lands this pointer" — and never as a symbolic ref
   (`..HEAD`, `..main`) or with no upper end, which `pointerscan` flags (it warns
   when a delta carries no recognised fixed bound). Where a pointer does name a
   moving bound such as `..HEAD` the taker pins the bound to a fixed SHA in its
   claim and records the pin in the verdict's scope; the one recorded case had
   grown four commits past the landing (`320/420`).
   Where the work lands as *several* commits, "the landing commit" is the one
   that completes it — the pointer goes in the last commit of the series, and
   the window the rule closes is the one between that commit and the next
   session, not the gaps inside a series still in flight (TA9, 2026-07-28:
   a four-commit landing queued its pointer three minutes later, meeting the
   rule's intent while its grammar named no commit). If the series is pushed
   incrementally, the pointer still lands with the commit that finishes it,
   never in a follow-up push — and stop — the
   brief is written by the non-author who takes the item, and any spawner
   passing the criterion may take a `⏳` item (the principal opening a fresh
   session and pointing it at the queue is the worked example). **Tier is
   checked at selection, alongside the criterion: cold review passes run on
   the tier the principal names — currently Fable** (the principal's ruling,
   2026-08-04; the bar survives model generations without a doctrine edit).
   **Within that tier, the newest model there is**, on every route a review runs
   by: the principal's ruling, 2026-12-12, in his words: *"This is a ruling for
   all repos"* · *"Always use the latest version of fable (or better eg when
   Mythos or 7 become available) for all reviews, local, batch, and API unless I
   specify otherwise"*. So no tool, config or prompt carries a default that names
   a review-model version: it resolves the newest at run time, or it takes the
   exact id for each run and refuses without one. The verdict's provenance names
   the exact id that ran. Grounding: one route's runner held a pinned version as
   its default after local reviews had moved to the next, and nothing warned.
   Whether a pass needs the principal's approval is a separate setting, and this
   grants none.
   A session that cannot honour the bar **stops** — it neither takes the
   item on a lower tier nor proceeds hoping the pass will be accepted;
   tier is set by the work's risk, never by what is available
   (`ECONOMICS.md` § *One doctrine, tiered authority*). Grounding: a
   wrong-tier session once took three `⏳` items in one pass and the whole
   pass was rejected on tier grounds, findings unread (2026-07-26) — the
   stop clause is what would have saved it.
   **What the bar binds is the judgement that forms findings, not every hand
   the pass passes through** (the principal's ruling, 2026-08-17). A pass may
   run as reviewer-plus-orchestrator, and then the reviewer — whoever reads the
   delta, answers the lenses, assigns severities and writes the reconcile — is
   on the named tier without exception. An orchestrator that holds the context
   partition, releases the deferred sibling after the findings are durably
   written, and commits the records may be off-tier, because none of that forms
   a finding. Two conditions, and they are not optional: the orchestrator
   **forms no finding and writes no severity**, and the arrangement is
   **disclosed in the claim, in the queue pointer and in the verdict's
   provenance** — before the findings, where a reader meets it rather than
   discovers it. Absent either, the stop clause above applies unchanged. This
   orchestrator is a review pass's. The seat of the same name in a queue run
   judges work at merge and keeps its own tier rule (`ECONOMICS.md` § *The
   orchestrated-run tier split*); a session that holds both meets both.
   The first condition is checkable only if what the orchestrator told the
   reviewer is in the record, so the **reviewer** puts it in the verdict's
   provenance: the spawn prompt, the barred-set choice and the release message,
   verbatim or as an attached file. In a public repo the spawn prompt, the
   release message and any resume message are quoted with each absolute path
   replaced by a named placeholder (`<WORKTREE>`, `<REVIEW_LOG>`,
   `<HELD_COPY>`), and the verdict says it was done. Orchestrator direction is
   process only: paths, tools, the barred set, the deliverable's shape,
   release timing. It never contains a question about the delta, a pointer to
   where the risk lives, or a request to revise a finding (the cold pass on
   the 2026-08-17 ruling round, RR2; applied at the reader, 2026-11-09,
   `160/910`).
   Grounding: a 2026-08-17 run put two passes on Fable reviewers under an Opus
   orchestrator, disclosed it that way, and asked; the ruling accepted the
   passes and directed that the rule be written so the next session reads it
   instead of judging it. The brief
   states its spawn provenance — who spawned the review and the
   author's non-involvement — and the verdict repeats it; a rule-4 pass with
   no provenance trail is unauditable, and unauditable is non-compliant.
   **Contact after the spawn is disclosed contact, recorded by the receiver**
   (2026-08-17, `280/040`). The criterion asks who started or instructed a
   session; it is silent on a session the author merely talks to afterwards,
   and the cross-session channel puts that contact one message away. So
   contact between a delta's author and any session in that delta's review
   chain — brief-writer, reviewer, orchestrator, reconciler — is permitted only
   as disclosed contact: the **receiving** session records it in the review's
   provenance, what was said and what changed as a result. Disclosure is the
   rule because a factual correction and a framing ("you'll want to look at
   X") cannot be told apart from outside without it; the receiver records it
   because the author is the interested party, and a self-report is the
   weaker artefact. Grounding: about two hours after the channel's section
   landed, an author messaged the brief-writer of its own delta's pass with
   one factual note and no instruction; the brief-writer changed nothing and
   disclosed the contact in the brief's provenance on its own initiative,
   which is the evidence the rule is workable.
   Routine, non-doctrine work keeps the warm-spawn-plus-deferral pattern of
   *When to review* below; the ban lands only where it pays.

This is the independence the external-reviewer rule was always reaching for —
the REACH case showed fresh context alone doesn't deliver it.

## What a review actually checks — widest scope, four lenses

**Scope is the whole commitment, never just the artefact in hand** (the
principal's ruling, 2026-07-21). The reviewer's scope is the widest the work
admits: the intent or idea that drives it, the decisions and assumptions that
went into it, the design, the documentation, the code, the test code — a wrong
test verifies nothing (`EVIDENCE.md` §15 says how one is wrong), so tests are
reviewable on the same footing as the code they exercise — and its real-world
behaviour, exercised live where doing so is possible and re-run from the work's
own claims where it is not; a claim that live exercise is impossible states its
grounds, the same discharge shape as every other (see *Re-run every
"live-proven" claim* below). The brief's **non-goals are the only legitimate
narrowing — and the narrowing is itself reviewable**: anything not named out of
scope is in scope, "no source code" is never grounds to shrink a verdict (the
2026-07-15 dismissal — *Review the design* below), and a non-goal that fences
off the very risk the work carries is a finding, not a boundary — in a warm
brief the author writes the non-goals, so rule 1's brief-framing-is-attackable
extends to them explicitly. The lenses organise that scope; they do not bound
it.

Not just "are there bugs". A real review runs all four:

1. **Approach & assumptions** — the most important lens. *Is this the right
   problem, solved the right way?* Attack the load-bearing assumptions by name;
   if one is false, the work is mis-built no matter how clean the code.
2. **Correctness & quality** — does it do what it claims; is it honest about
   what's done vs stubbed; any overclaim, any silent scope-cut.
3. **Completeness / harvest** — what the work *should* have covered and didn't;
   what already exists that it duplicated or ignored.
4. **Security & privacy** — a must on every review, not a specialist add-on
   (the principal's ruling, 2026-07-21). It runs at every altitude the scope
   reaches: at design altitude, what the work exposes, over-collects, or leaks
   by weakness of design — a privacy defect is a design defect before it is
   ever a code one; at code altitude, the likely threat vectors for the work's
   class — injection, cross-site scripting, authentication/authorisation gaps,
   secret handling, unsafe input paths. *Likely* means checked, not recalled:
   the reviewer is free — and expected — to consult open catalogues (OWASP
   Top 10 / ASVS, or the domain's equivalent) to confirm the likely vectors are
   covered rather than trusting memory. At design altitude the same lens carries
   a build-time obligation, not only a reviewer's after-the-fact check:
   **enumerate the design's threats before building it** — who and what could
   attack this surface, what it exposes, what it trusts — as a first-class,
   right-sized design step. That is a lightweight pass, not full STRIDE
   ceremony: name the handful of threats that actually bear on the work's class
   and show the design answers them, at the altitude where a wrong premise still
   costs a paragraph (lens 1; *Review the design, not only the build* below).
   Absent enumeration is the finding, the same shape as a missing `review:`
   line. (Grounded: the 2026-07-22 security-canon gap map — threat modelling was
   held as a review lens but unnamed as a first-class build activity.) And where
   the working harness ships a
   security scanner — Claude Code's `/security-review` is the house instance,
   sanctioned by the principal (2026-07-21) — the reviewer uses it **where it
   can reach the work**, folding its findings in as the mechanical floor
   layered under this lens (*What review is not* below), never a discharge of
   it, its clean pass a claim to weigh like any other. Reach is per review
   shape, and the verdict says which case applied: a pending-diff review aims
   the scanner at the in-scope diff; a landed-delta or design-time review may
   have nothing the scanner can read — there it runs only where it can
   genuinely be aimed at the work, else it is discharged in one explicit line
   with grounds. Two cautions, both live-proven at the rule's first execution
   (the 2026-07-21 cold pass, SL2): a pending-changes scanner scans whatever
   is dirty — on that cold pass, the review *brief*, injecting its deferred
   section into the reviewer pre-draft — so never run it over a brief or
   other deferred material before findings are committed; and where the
   scanner's own exclusions bar the work's file class (markdown
   documentation, for `/security-review`), its clean pass is definitionally
   empty — weigh it as nothing, and say so. One shape defeats the first
   caution, because it takes away the control that caution assumes: an
   orchestrated batch of reviewers sharing one worktree. `/security-review`
   reads the session's pending diff, not a path it is aimed at, and in a
   worktree shared by concurrent sessions "pending" means every session's
   uncommitted work. Two reviewers in one batch (2026-08-15, the SL2 channel
   class), each told to aim it at its own scratch clone, each scanned the
   shared tree and were shown another pass's brief and deferred sibling; a third
   met another pass's material there and ran nothing. So in
   that shape the path argument aims at nothing: run the scanner only where
   the worktree is verifiably clean at the moment of aiming, else discharge it
   in one line with grounds, and disclose any exposure in the verdict. Where
   the work genuinely has no security or privacy surface, the lens discharges
   in one explicit line with grounds — the same shape as
   `review: not warranted`, and for the same reason: omission is the bug, and
   no one can disagree with a blank.

**A confirmed security finding carries two marks beyond the standard
`[fixed]`/`[backlog]`/`[rejected]` tag** (*The lifecycle* step 4 below): a
**severity**, and a **recurrence-prevention step** — the change that stops the
*class* recurring, not only this instance (the SSDF "respond to vulnerabilities"
third leg). Where the finding sits in tooling this repo ships for others to
adopt, it also routes to the private-disclosure path in the repo-root
`SECURITY.md`. This is the security specialisation of the ordinary findings
flow, not a parallel one — a security finding is a review finding first.
(Grounded: the 2026-07-22 security-canon gap map — the credential-exposure
runbook was held; a general security-finding lifecycle was not.)

## Re-run every "live-proven" claim in scope

A recorded proof is a claim like any other, and it can be **stale by the time
it is durable**: a check that ran clean mid-build may be false at the commit that
recorded it — the fixtures moved, the exemption was never added, HEAD advanced,
or the proof only ever held in a hand-run the record then generalised. So a
review does not *read* the work's "live-proven" / "verified" assertions and take
them; it **re-runs them** within its scope and treats a proof that no longer
reproduces as a finding. Grounded twice: the post-method-review batch caught a
scan's "live-proven clean" that was false at its own recording commit (it flagged
its unexempted fixtures at HEAD), and the create-repo sweep caught the same class
again — a stamped, recorded proof that broke when run verbatim. This is lens 2
(does it do what it claims) applied to the record itself, and it feeds the
close-rule below: a proof you have not re-run is not a proof you can close on.
The brief-writer owes the reviewer the same care: it runs every re-run line
**once, from where the brief says to run it**, before writing it down. A line
that fails from the place it names costs the reviewer its first act (grounded in
PF10, a 2026-10-16 brief whose test line failed from the repo root); the
`/atelier:review brief` carries the compressed copy (`160/930`, BF5, applied
2026-11-09). A brief-writer dispatched as a worker under an orchestrator runs
them under its test bound, and hands a full-suite line to the orchestrator to
run before the brief lands (`CONCURRENCY.md` § *Orchestrated queue runs*,
`320/910`).
The negative counterpart is `EVIDENCE.md` §19: a verdict that something
*cannot* work, built from reading alone, is not accepted while a cheap,
disposable test exists (`320/570`).

## The standing checklist — seven checks every review runs unasked

*Approved by the principal 2026-07-23, item by item, from a mining of 330
findings across 47 of atelier's own reviews
([record](../sessions/2026-07-22-1036-invariant-candidates.md)). Each is a
defect class that recurred more than twice.*

Most of these are already doctrine elsewhere; the list does not restate them,
it makes sure no reviewer has to remember them. Run every line on every
review, in the same pass as the brief's own questions — a brief need not list
them. A line with nothing to bite on is discharged
in one line with grounds, the shape lens 4 already uses. Counts and finding
IDs are the record's; the citations it gives for each line live there.

**One list, assembled.** `tools/checklist.py --brief <brief> --commit <sha>`,
run in the repo under review, prints these lines, any that repo adds, and the
brief's own claims and re-run lines as one list; the reviewer works through
that. A repo adds a line under `checklist` in its `.atelier-floor.json`: a rule,
why, the paths it applies to, its exemptions (`tools/README.md`). It may add or
tighten, never loosen: a line whose words contradict a shared one does not
bind, and is itself a finding. With no such block nothing changes. (The record
proposed the two layers and the single pass; the script and the file are the
build's choice, `200/060`, `200/080`.)

- **V1 — No claim stronger than its evidence.** → lens 2; `00-APEX.md`.
  *~30, the largest class: e.g. `post-method B7`, `concurrency-flip CF1`,
  `interruption-resilience IR1`.*
- **V2 — Re-run every recorded "live-proven" or "verified" claim in scope.**
  → *Re-run every "live-proven" claim in scope* above. *~9: e.g.
  `post-method B1`, `create-repo C2`, `signing G1`.*
- **V3 — A changed rule is swept to every mirror site.** → `PRINCIPLES.md` §6,
  which holds the sweep's surface list; `stampscan` watches the marked stamps
  (advisory).
  *~10: e.g. `conventions-utc-at-rest F1` (MAJOR), `review-rule4-cold F3`,
  `review-scope SL1`.*
- **V4 — One fact, one home.** No second source; a copy at the point of use
  is stamped. → `EVIDENCE.md` §9; `PROPAGATION.md` § *One statement, stamped
  copies*. *~9: e.g. `create-repo C3`, `review-rule4-cold F4`,
  `secrets-access SA7`.*
- **V5 — No internal contradiction.** The work agrees with itself and with
  the sibling docs it must reconcile with. A cross-reference is checked for
  the rule it reaches, not only the file it finds: a pointer to a file that
  does not hold the rule passes a file-exists test (`pathscan`) and is still
  dangling, so the verdict's cross-reference line states the rule reached.
  This line is canonical, the fullest statement; *What review is not* below and
  `PROPAGATION.md` § *One statement, stamped copies* each hold a part of it.
  *~18, the second-largest class: e.g. `reach-rereview A4`,
  `review-independence I4`, `concurrency-flip CF2`.*
- **V6 — Security & privacy on every review**, with `/security-review` where
  it can reach the work. → lens 4. *~8: e.g. `create-repo C9`,
  `reach-rereview A2`, `secrets-access SA1`.*
- **V7 — A rule-4 pass states its spawn provenance**, in the brief and again
  in the verdict. → rule 4. Not mechanised: the record's verdict-file field
  is unbuilt. *3: `review-rule4-cold F5`; `F9` and `F4` of the 2026-07-19
  0407 pass.*

## The lifecycle — brief on top, verdict below, one file

Grounded in a private child's and atelier's practice. A review is a **durable
artefact**, not a throwaway chat:

1. **Brief** — before the review runs, write a scoped brief to
   `docs/reviews/<date>-<HHMM>-<slug>.md` (`HHMM` in UTC — `date -u`,
   ADR 2026-07-15): what the work is, the four lenses,
   and the
   **specific assumptions to attack**. Add a `[ ]` pointer in the ROADMAP. The
   brief is *ask on top*. **When the brief is written by, or on the framing of,
   the work's author**, the independence rules bind: seeded questions go in the
   sibling `.deferred.md` file — never below a divider in the brief — opened by
   the reviewer only after its own findings are durably written; a floor, never
   a fence; and the brief's framing is itself attackable (see *Independence is
   more than fresh context*).
2. **Run** — the reviewer reads the repo and the brief and reviews deep, not
   fast. Findings get stable IDs so nothing is lost in synthesis.
3. **Verdict** — the reviewer's output (its method, per-question answers,
   findings with the reasoning behind each, a follow-up checklist) is appended
   to the **same file**, below a `---` divider. *Answer below the ask.* One
   file holds the whole exchange, so the question and its answer can never
   drift apart (EVIDENCE §9). Any
   `.deferred.md` sibling is folded in below the verdict and deleted at this
   step — the split exists to protect the reviewer during the run, and the
   record it leaves behind is one file, as it always was.
   **The verdict word judges the work, never the review**: **Sound**, as it
   stands; **Sound with findings**, sound to rely on, with findings to decide;
   **Not ready to use**, not to be relied on as it stands, in the reviewer's
   judgement, for the MAJORs it names. A review that returns any of the three
   has done its job, the last above all. A review *fails* only when it ends with
   no verdict, which is a drain pass's `RESULT: FAILED`. So a report to the
   principal says the review finished and what it found ("finished: 2 major
   issues, not ready to use"), and never "the review failed". New verdicts use
   these words from 2026-12-13, the principal's pick from options offered. The
   words before them were PASS, PASS-WITH-FINDINGS and FAIL, in that order:
   older records keep theirs, and a brief written before then may still ask for
   them. (The
   principal, 2026-12-13, `320/1140`: *"To me a review has not "failed" if it
   found major issues - that is its purpose to find risks, issues and
   improvements. To say a review failed would mean something like it failed to
   produce a verdict or something"*.)
4. **Decision** — each finding is tagged **[fixed]** (done this session),
   **[backlog]** (a named ROADMAP slice), or **[rejected: grounds]** — the
   builder/owner may disagree with a finding, but the disagreement and its
   grounds are recorded in the verdict file, never resolved by silently dropping
   it (the same rule the layer-override discipline applies to doctrine
   conflicts). Each finding is also named an **issue** or a **risk**, which
   decides whether it is fixed before the work is next used (*When a finding is
   fixed before use* below). **The one carve-out:** findings on doctrine the
   *author itself* wrote (doctrine by function — rule 3 above) are decided by the
   principal, not the author; the author may record its counsel per finding,
   labelled as such, and applies nothing until the principal decides. Where such
   a finding is a parent/child doctrine conflict, this and `PROPAGATION.md`'s
   resolved-upward rule are the same act seen from governance and from layering:
   the principal decides, and the resolution lands in the parent. Once
   decided, fixes consolidate onto one ROADMAP follow-ups item; then tick
   the ROADMAP pointer and write the session's file in `docs/sessions/`.
5. **Close** — a finding is only closed when its fix is itself verified, with a
   live proof where one exists. "Addressed the review" without exercising the fix
   is the apex violation the review existed to catch. When a review file's
   state changes, update its dated `Status:` line, and keep its `board:` line
   pointing at the item that holds the live ledger.

**A verdict is only as trustworthy as the method behind it** (the principal's
ruling, 2026-11-15 UTC, in his words: *"a review must have irrefutable integrity
to promote trust in the reviwers verdict. So its reasoning and methdology are as
important as its verdicts. Within the realms that calude will allow noting the
model extraction limitations"*). A reader who cannot see how a verdict was
reached can only take it on faith, and review exists so that nothing is taken on
faith. So every verdict carries an open record of the work:

- **Its method:** what it examined, in what order, for which of the brief's
  checks and lenses, and what it left out and why.
- **Every check:** the exact command, or file and line, and what it returned.
- **Every finding and every non-finding:** the evidence, and the rule or
  criterion that decides it. A non-finding is worth what its check could have
  caught (`EVIDENCE.md` §18), and evidence stays apart from judgement (§5).

The test is that a third party could re-run the method and reach the same
verdict. The list and the test come from the example he pasted that day, a
drain's summary of its reviewers' logs; the rest of this passage is the repo's
working-out, not his words. The record is the open account of the work, written
as the reviewer goes: checks and evidence, not a transcript of thought. This
passage defines it, and a prompt that asks for one compresses this. It binds a
Not ready to use as much as a Sound: a MAJOR finding with no visible
evidence is no more trustworthy than a clean verdict with no trail (*What review
is not*). A verdict without that record is incomplete, however right its
findings turn out to be. Where the model or the harness will not let part of the
record be written, that is a limit to manage, never a reason to drop the record
or the review (`AUTONOMY.md` § *A limit the tooling imposes is managed, never
fatal*). Grounded in the weekly Fable drain (2026-11-15), whose reviewers keep
this record as a running log that is appended to the review verbatim when the
pass ends.

**Applying decisions to doctrine — and when the cycle stops.** Applying
decided findings to doctrine text is itself a doctrine edit and earns a
cold pass (ceremony-to-risk below). Prefer an applier that authored neither the
doctrine nor the verdicts — a neutral hand can harmonise a stale recommendation
with the principal's decision without defending either. And where the doctrine
is self-authored in rule 4's sense, the application inherits that status — the
applier's judgement produced the new wording — so while the cycle is open the
applier does not spawn the application review either: it queues the `⏳`
pointer for a non-author to take — in the application commit itself, per
rule 4's landing = queuing. For that review, rule 4's criterion tests
the *delta's* author — the applier — at minimum, and prior authors in the
chain where practical. The terminal application — one applying the rulings of
a pass that closes the cycle under the close rule below — closes without a
queued pointer. An application review
cannot fully honour rule 2 — the delta it reviews carries the prior verdicts'
decision stamps — so its sequence is: review the edited doctrine at HEAD and
commit findings *first*, open the verdict-file hunks after; the residual
exposure is named, not denied. And the cycle terminates (law of diminishing
returns — the principal's ruling, 2026-07-13): it **closes when a pass returns
no MAJOR finding** — what remains is decided into the backlog, and that
application does not spawn another full ceremony. The escape valve if it *isn't*
converging: when the MAJOR count is not falling from pass to pass, do not keep
cranking — stop and ask the principal for direction. The same stop binds the
fixes of any pass, code included, and counts only the MAJORs that a finding's
class fixes before use, so a pass whose MAJORs are all plain risks closes the
cycle too (*When a finding is fixed before use, and when fixes earn a re-check*
below).

**A pass that is not accepted is withdrawn, never deleted** (the principal's
ruling, 2026-07-26, promoted to doctrine 2026-08-05). The general case covers a
pass rejected on its content, rejected on how it was run (wrong tier, broken
scope, contaminated spawn), or abandoned half-finished: the pass *happened*,
and this repo does not rewrite history — so its outputs are preserved verbatim
under a withdrawal banner naming who rejected it, when, and on what ground,
and quarantined out of the live verdict store so no reader meets an unaccepted
verdict beside accepted ones. Three consequences bind: the item's `⏳` stands
(a withdrawn file answers nothing); the withdrawn pass is never handed to the
redo's reviewer as reading — its framing is the contamination rule 2 exists to
prevent, so the accepted reviewer may open it only after their own verdict is
written and committed; and **findings die with the pass** — nothing a
withdrawn pass queued carries forward, because a real defect will be found
independently by the accepted pass, and that independence is the point of the
redo. The worked mechanics live in `docs/reviews/withdrawn/README.md`.

**A verdict, or a decision record, accepted in part closes on the half that was
ruled; the half deferred becomes its own pointer** (`160/190`, from a private
sibling's cold pass, RC10, 2026-08-15; this is the repo's reading of the gap,
not a ruling in the principal's words). Where the principal rules some of a
record's questions and deliberately defers others, the close test above applies
to the ruled half only. The record says it was **accepted in part**: which
questions were decided, which were deferred, and his words on the deferral (in a
public repo, only what is fit to publish). The ruled half is decided,
applied and closed by the usual steps, and is not held open for a deferral that
has no date. The deferred half is not dropped — dropping it is the silent
omission this doctrine forbids — so it gets its own pointer (a `⏳` where it is
doctrine, per rule 4; a board item otherwise) carrying the deferral, and a pass
on it opens a fresh cycle when he takes it up. How a decision record shows the
state is in `RECORD.md`, beside the ADR lifecycle.

**A degraded pass is never silently accepted: a full re-run is what the
principal generally chooses, and a top-up is his exception** (`320/760`, handed
up from a private child). His words, 2026-10-28, choosing a top-up that time:
*"as a one off we will do the short live-only top-up covering just the missing
checks, but I would generally choose full laptop re-run to be safe. Include in
each one an ask of the cold reviewer to decide if the "top-up" is good enough or
I should be doing a "full re-run""*. The rest of this paragraph is the repo's
reading, not a ruling. The withdrawal rule above
covers a pass that is *not accepted*. A pass that ran on the named tier but
could not make a check its brief treated as load-bearing, for want of a
network, a keychain or a connector, is **degraded**: its findings stand and
its evidence is short. Where the principal chooses to close the gap without a
full re-run, the repair is a **top-up**: a fresh cold pass scoped to the
missing checks only. It differs from a withdrawn pass's redo in the one respect
that matters: it **must read the earlier verdict first**, to say of each
earlier finding whether the live evidence confirms, changes or refutes it, so
rule 2's bar cannot hold and the departure is disclosed, never worked round.
Three duties follow. The top-up names the anchoring on the earlier verdict as
a residual risk. It states what it scoped out. And it answers, with reasons,
**whether the top-up suffices or a full re-run is owed**: a judgement for the
reviewer to give and the principal to take, never the author's, the same
asymmetry as rule 3. **Who may orchestrate it:** rule 4's orchestrator clause
relaxes the tier, not the spawn criterion. A session that built the degraded
pass's harness, or wrote the triage that called the pass degraded, is the
author of exactly what the top-up's last question judges, so by the same
reasoning it may not start or instruct the top-up; an orchestrator that did
neither is not barred on this ground.

## Whether work earns a review at all — calibrate to risk

The lifecycle above is the *full* ceremony; **not all work earns it.** The
trigger is **commitment, not artefact** — the question is never what form the
work took, but *what will come to rest on it once it is trusted*. A design others
will build to, a decision that forecloses alternatives, a diff that ships: each
is a commitment, each is reviewable on the same footing. Asked while holding a
paragraph, a plan, or a patch, the question still parses — which is the point,
and why it is phrased this way (see *Review the design* below for the framing
defect this replaced).

Match the gate to the cost of being wrong (`ECONOMICS.md` — "match the
ceremony to the risk"): first-of-kind or structural work, a silent-failure mode,
doctrine text that adds or changes a rule, and irreversible or public actions
earn the independent fresh-context review; work whose tests and dogfooding
exercise it end-to-end over *already-reviewed* machinery is **self-verifying** —
there the mechanical floor *is* the review, and a brief→verdict cycle is
overhead, not safety. Under-review a risky commitment and the defect ships;
over-review a safe one and the ceremony crowds out the work. Same "layers, not
alternatives" split as *What review is not* below, applied one level up — to
the decision to review at all.

**The bar, checked before a pass is queued.** The principal commissioned it on
2026-11-24, in his words: *"We need to set a clearer bar or definition that work
must meet before a fable review is ordered, I am seeing work that simply should
not qualify and I dont know if that is a weak doctrine or sessions ignoring the
doctrine"*. The list above names kinds of work; it never said how a session
tells, as it lands a change, whether its own change is one. So before it queues
a pass, the author answers three questions in the work's intent record (the
pointer stays refs only, rule 4, and names that record):

1. **Commitment:** what will rest on this once it is trusted — a rule others
   follow, a gate that blocks, a privacy or permission boundary, an
   irreversible action.
2. **Worst failure:** the single worst way it can be wrong.
3. **Why the floor misses it:** why the tests, the floor and normal use would
   not surface that failure — it fails silent, it reads untrusted input, it
   narrows a grant or a detection in a way no test reds on (judged both ways
   it can be wrong, below), it changes what binds. "Every child runs
   it" is reach, not an answer: reach spreads a loud failure to more places,
   where the floor still catches it.

Each answer goes on a line of its own in the record, labelled `Commitment:`,
`Worst failure:` and `Why the floor misses it:` (a list bullet and bold are
fine; an answer may wrap), because that is the shape `pointerscan` reads: a
new pointer whose linked record has no such line, or no `review: not warranted`
line, is flagged. The gate checks that an answer is there, not that it is a
good one.

**No answer to the third, no pass.** The record carries `review: not warranted
— <grounds>` instead, naming what catches the failure. Queuing now needs written
grounds, as declining always did (*Review the design* below), so neither is the
path of least resistance.

**Answered once, before any brief, and written on the item.** The answer is one
`**Review bar:**` note on the board item, written by `tools/reviewbar.py record`:
owed, borderline, ordered (with the principal's words) or not owed (with what
catches the failure). Whoever queues the work writes it; where an item says a
review is owed and holds no note, the review plan reads the work and writes one
before anything else is spent on it. From then on the note **is** the answer.
The brief-writer, the drain and every later session read it and do not judge
again. Two things reopen it: the subject changed since, or the principal says
so. A second reading of the same facts is neither. With no note there is no
brief and no pass: `ccfleet` refuses to start a brief-writer, and an adopter's
queue offers no such brief to a drain. The words "review owed" or "re-check
owed" on an item are a lead to answer, never an answer.

It covers **every** review, a re-check of fixes included. A re-check needs both
the section below (the pass being fixed returned a MAJOR fixed before use) and
an answer to the third question about **the fix itself**: a fix that is a
wording correction, or whose own failure is loud in a test, is on the list that
follows and gets no pass, whatever the finding's severity was. A pass that runs
uses the note up, so the re-check after it needs a note of its own.

The principal's words, 2026-11-24, commissioning the bar: work must meet it
*"before a fable review is ordered"*. And on 2027-01-02, when 34 brief-writers
had been lined up and 10 paid for before anyone asked: *"Why are you not
checking if it meets the bar of needing a review before spending all my time and
money writing a brief and running a review. I have ruled on this multiple times
before"* · *"It needs to be fixed properly so it actually works in future,
everytime I run briefs and reviews I get mixed answers on if it meets the bar
for a review"*. The note, who writes it and what reopens it are the repo's
design for those words (`460/110`).

**Never a pass of its own,** whatever file it touches: a wording or factual
correction that adds or changes no rule; a sync of a copy to a source already
reviewed or queued; a fix whose failure is loud (a sort, a format, an output
shape, a tightening that reds on misuse) to an already-reviewed tool its tests
cover. Each carries `not warranted`, or joins the subject's open pass where one
is unrun.

**A narrowing is judged both ways it can be wrong.** A change that narrows a
grant, a detection or what a guard accepts fits both lists above: question 3
names "it narrows a grant or a detection", and the never list names "a
tightening that reds on misuse". Its kind does not decide which list it is on;
its failures do. The author names both ways it can be wrong, in the worst
failure answer, and asks of each whether a test, the floor or normal use reds
on it:

- **Too tight:** it refuses what it should allow — a job lacks a permission it
  needs, a guard refuses a valid case. Loud when a test or the floor takes that
  path, or normal use does at its next run (a CI job that runs on every push);
  silent when only a rarely taken path shows it (a job that runs only at
  release, a branch no test reaches).
- **Not holding:** it allows what it claims to stop — a grant still wider than
  intended, a case the guard should now refuse that still passes, or, for a
  narrowed detection, a true case it used to catch and now misses. Loud only
  when a test reds on that case. Otherwise silent: the work still passes but no
  longer checks what it says it does, and a wider grant than intended is a
  security hole (*When a finding is fixed before use, and when fixes earn a
  re-check* below). A test that only finds the narrowed form in place does not
  red on it where the narrowing can be undone elsewhere while the form stays.

Both loud: the never list's, with no pass of its own. Either silent: that is
the answer to question 3, and a pass is owed, or the change joins the subject's
open pass. Grounding: `460/040`'s dequeue round (2026-11-27) could not decide
`160/1760`, least-privilege tokens in the CI templates, from the two lists
(`460/070`). Under this test the too-tight way is loud (a child's CI runs on
every pull request) and the not-holding way is silent (the test pins the
workflow-level block, and a job's own `permissions:` can widen it), so the pass
stays owed.
The house already tests a tightening this way: `tools/test_leakscan.py` pins a
narrowed rule in both directions, "because a tightening is the one kind of
change that can quietly become a hole".

**Rule 3 decides who rules on findings, not whether a pass is owed.** Rule 3
calls a validator, a gate, a template or a skill doctrine by function so that its
author cannot rule on a challenge to it. Read as a trigger, it made every tool
change a rule-4 pass and left the self-verifying exemption nothing to exempt.
Whether a pass is owed is this section's test; rule 4 says who spawns the pass
once it is.

**One open pass per subject.** Where a tool, an instrument or a method file
already has a queued pass with no brief yet, a later change to it widens that
pointer's delta (paths and bound) in the landing commit instead of opening a
second pointer, so a pass reviews the subject as it stands, not each commit to
it. Two exceptions open a new pointer, which names the open one: the open pass
is briefed (a brief pins its delta), or the principal has approved it on terms
of its own or orders a pass of its own for the new change.

**The principal's order outranks the test.** A pass he orders is owed whatever
the answers; the item records his words as its grounds. A session may offer him
a pass the test does not owe, and says so when it does.

**A borderline result counts as owed.** Where the answers cannot settle it,
the pass is owed: it runs, or the change joins the subject's open pass. That
covers a third answer that may or may not hold, and a narrowing whose ways of
being wrong the session cannot call loud or silent. Only a clear fail is
recorded as `review: not warranted` or sent back as not owed: a third answer
that names what catches the failure, a change on the never list, a narrowing
loud both ways, or a re-check that the next section does not owe. A borderline
note names the answer that could not be settled. An older item may carry a `Not
owed, for the principal` line instead of a note; it reads as not owed until he
rules. The
principal's words, 2026-11-30 NZDT (2026-11-29 UTC), of a brief checked against
this bar as "borderline but leans fail": *"if its borderline between it meets
the bar to need a review or not, then run the review"*. Joining the open pass
was put to him, and his pick on 2026-12-05 was *"Keep it (Recommended)"*, an
answer. The rest is the repo's reading: what a clear fail is, the narrowing, and
applying words said of a written brief to an author's own check. Grounding: that
check, left to itself, leaned towards not owed (`460/090`).

Grounding: `460/010` step 1 (2026-11-25) sorted the 42 passes then queued in
atelier's `160` section against the text as it stood. 35 met it, three of them
only because a correction counted as "doctrine text"; 4 failed it; for 3 the
text could not say. 13 gave no grounds; all four that failed gave reach; one
instrument had 8 passes, one per landing, and one run queued 14 in a day. The
cause was mostly the text, not sessions ignoring it.

## When a finding is fixed before use, and when fixes earn a re-check

The principal's words on 2026-11-26, of a chain of passes on the same drain
code: *"I worry that we are stuck in a loop of review - fix --review -- fix
without proof of actual failures i.e. risks rather than issues"*; and of that
chain's latest pass, *"I have already ruled that we are not waiting for this
review to complete before we use the code at the next drain"*. Of a leftover
finding the same day, his answer: *"Put it on the board to work on as a low
priority until it is evidenced as an issue"*. Earlier, on 2026-07-13, he ruled
the stop that *Applying decisions to doctrine* above records (in the session's
words, not his): the cycle closes when a pass returns no MAJOR, and when the
MAJOR count stops falling from pass to pass, stop and ask him. That stop was
written for applying findings to doctrine only. This section carries his words
to every fix, code included; asked whether the stop should bind code fixes too,
his pick on 2026-11-26 was *"Apply to code too (Recommended)"*.

**An issue is fixed before the work is next used; a risk waits for evidence.**
A finding is an **issue** when its failure is shown happening: a command, a
test that reds, or a live instance, produced by the reviewer or by whoever
weighs the finding. Otherwise it is a **risk**.

- An issue is fixed, and the fix proven (lifecycle step 5), before the work is
  next used.
- A risk becomes a board item at low priority that names the evidence which
  would raise it, and the work is used meanwhile (the `210/660` item is the
  worked shape). It is fixed when that evidence arrives.
- Some risks are fixed before use all the same, because waiting for evidence
  would mean waiting for the harm. These went beyond his words, so they were
  put to him as options, and the list is his picks of 2026-11-26 (answers, not
  his own wording): *"Keep both (Recommended)"* for the first two, then *"Harm
  that grows with use (Rec.)"*, *"Security holes, named (Rec.)"* and *"Harm to
  others (Rec.)"* (`460/050`).
  - **Irreversible:** a first occurrence that is itself the harm — a
    publication, a leaked secret, money spent, data deleted, anything the
    always-confirm floor stops.
  - **Silent:** a failure normal use never shows, such as a check that reads
    green while not checking.
  - **Grows with use:** harm that can be undone, but at a cost that rises each
    time the work runs — records written in a wrong shape, a rule or template
    copied into every child repo, an interface others start to build on.
  - **A security hole:** a wider grant than intended, a way round a login or a
    check. An attacker would supply the evidence first, so "no breach yet" is
    not the absence of proof.
  - **Harm to others:** where being wrong lands on someone outside the
    principal and his agents — a client's document, another person's data.

  Each still needs a demonstration wherever one is possible: a test or a
  constructed case that shows the failure happening, which makes it an issue
  (his pick, *"Yes, where possible (Rec.)"*). Where the demonstration would
  itself cause the harm, a real leak for one, reasoning shown in the decision
  stands in. Without either, it is a risk like any other, so "it could be one
  of these" never becomes a reason to fix everything before use.

Severity alone does not decide it: a MAJOR with no proof is a risk like any
other, unless it is one of those kinds. The decision (lifecycle step 4)
names each finding's class beside its tag. Where rule 3 puts the decision with
the principal, the ask names each finding's class and recommends from this rule,
and he decides.

**A re-check of fixes is owed only when the pass being fixed returned a MAJOR
that this section fixes before use:** an issue, or one of the five kinds of
risk above, as the decision on that pass classes it (lifecycle step 4). The
principal's words on 2026-11-27, releasing a re-check that had been put to him
in terms of MAJORs alone: *"Release it as per your recommended option - but to
clarify we now have a better definition than just "are there any major
findings""*. So a MAJOR is no longer enough on its own: a pass whose MAJORs are
all plain risks earns no re-check, whatever is fixed. The fixes of a pass with
no such MAJOR close by lifecycle step 5, each fix exercised, with no further
pass. The fix must also meet the bar itself (*Answered once* above). So a note
that says "re-check owed" of every repair is wrong on most of them (`320/1290`).
Where a re-check is owed, it is one pass, scoped to the fixes, on the
subject's one open pointer. The chain stops at the first pass that returns no
such MAJOR; if their count is not falling from one pass to the next, stop and
ask the principal. That is the 2026-07-13 stop, kept for code as he picked,
with this section's classes deciding which MAJORs count. A re-check gates no
use unless he says it does.

Keeping MAJOR beside the class, rather than letting any fixed issue earn a
re-check whatever its severity, is the repo's reading of his words, not his
own: it keeps both his 2026-07-13 stop and his release of that re-check true
(the grounding below). It is put to him to confirm (`460/080`).

Grounding: the drain code's chain (`ccfleet`, `modelguard` and the review
skills). Its first pass, on 2026-11-20, failed with 2 MAJOR (`FL`). The re-check
of those fixes returned 0 MAJOR (`RK`), which under this rule closes the chain.
Three more passes ran on fixes after it (`DV`, `PK` and their re-check `DP`, 0
MAJOR each) and a fourth was queued (`160/1870`). He released that fourth on
2026-11-27 (`460/040`). `DP` had returned issues, shown by probe (`DP1`, a
guard passing launches it denied before the fix), but no MAJOR, so under this
reading no re-check was owed; had any fixed issue earned one, it would have
been.

## Review the design, not only the build — the earliest review is the cheapest

*The principal's ruling, 2026-07-18: "Fable reviewers are just as much, if not
more so, to test our thinking, assumptions, decisions and architecture. Not
just code… reviewing things before we build them helps us reduce rework and
improve the quality of the things we do build."*

Everything above answers *whether* and *how* a review runs. This answers
**when in the lifecycle** — and it is a distinct claim, because review is an
**input to building, not only a gate after it**. A wrong premise caught at
design time costs a paragraph; the same premise caught after the build costs
the build, and every decision that was stacked on it. Lens 1 is already named
the most important lens — this is the corollary nobody had written down: lens 1
has the most to bite on *before* the code exists, when changing the answer is
still free.

So a **captured feature, a ratified design, or a structural decision earns a
review in its own right** — a review is not something work qualifies for by
containing code. Doctrine, ADRs, roadmap direction, an architecture note, a
decision recorded in a session log: all reviewable, all cheapest to review at
the moment they are written.

**Why this needed writing at all — the framing was the trap.** Every prior
formulation here was phrased around *a change*, and that grammar quietly
presupposes the work already exists: a reader holding a design rather than a
diff found every sentence shaped for the diff, and concluded the answer was no.
The rule was never wrong — its framing encoded a late-review default that its own
lens 1 contradicts. **The correction belongs upstream, not here.** The trigger
above now keys on commitment rather than artefact, so a design-holder is inside
the grammar at the point of asking; this section no longer has to rescue a reader
the previous wording had already turned away. When a written rule keeps being
broken, suspect its framing before its enforcement — restating it louder assumes
non-compliance, where checking the grammar asks whether the rule was ever
findable from where the reader stood. (Mike, 2026-07-19. Canonical statement:
`PROPAGATION.md` § *When a rule keeps breaking*, rung 1 — this paragraph is
the grounded instance it cites, kept here with the incident; a stamped
pointer, not a second source. RL2, 2026-08-02.)

**Enforcement is structural where a machine can reach it, conventional where it
can't — stated per surface, because the written rule demonstrably did not
hold.** Since 2026-07-21 the artefact exists (closing 2026-07-19 cold-pass F6):
the ADR template and decisions README carry the `review:` field, and
`tools/reviewscan.py` reds a new decision record that omits the line — there the
omission is caught mechanically. Roadmap sections carry the same convention by
template prose only: a lint on roadmap headings would fire on prose and be
trained away (the 0820 record's grounds for deferring it), so for those records
the remedy below remains a written rule, honestly named. Grounded in two
incidents, the second decisive: 2026-07-15, a reviewer dismissed a
committed-direction expansion as *"zero source code, so nothing my verdict
should have covered"* — the rule already said otherwise. Then 2026-07-18 (a
private child, a model-datasheet catalogue), a building session declined to
queue a review on the same "no code" grounds **while the correct rule sat in
three places it had access to** — the repo's own review policy, this file, and
that session's memory of the 2026-07-15 correction. Writing it a fourth time is
the category error `PROPAGATION.md` names: *a doctrine that is read is not a
doctrine that is complied with.*

The failure mode is not ignorance, it is **invisibility** — *declining* a
review is an omission, and an omission reads identically to nobody having
considered it. So the remedy is to make the decline an act:

> Where a repo records design or direction durably (a roadmap section, an ADR,
> a doctrine change), **each such record carries a review line** — a queued
> pointer whose intent record answers the bar's three questions (*Whether work
> earns a review at all*), or an explicit `review: not warranted — <grounds>`.
> **Omission is the bug.** A reviewer, or the principal, can then disagree with
> a stated judgement; neither can disagree with a blank.

Calibration still applies — this widens *what* is reviewable and *when*, never
the ceremony. Most design records will honestly carry "not warranted", and that
is the rule working: the cost is one line and a moment's thought, paid at the
point the thought is cheapest. Under-review a premise and the build inherits
it; over-ceremony a routine note and the practice crowds out the work.

## When to review — inline or batched

Both are sanctioned for routine work; pick per cost and how blocking the
result is (`ECONOMICS.md`). For self-authored doctrine the pick is not
the building model's to make: rule 4 puts the spawn in a non-author's hands,
whichever path the economics favour:

- **Inline background agent** — when economics allow, the building session spawns
  the review as a background agent and verifies as it goes, no context switch.
  (This is how the atelier foundation review ran.) The spawn prompt *is* a brief,
  and the spawning session is usually the work's author with its framing at its
  warmest — so the independence rules bind it in full: seeded questions
  deferred to the sibling `.deferred.md` file, opened only after the
  reviewer's own findings are durably written, never a fence. This path is
  also where rule 1's **context partition** is cheapest to actually run: the
  spawning session holds the deferred material and hands it over on receipt of
  the agent's findings, so the bytes never enter the reviewer's context early
  at all. One carve-out: **self-authored doctrine cannot take
  this path at all** — rule 4 requires its review be spawned by a non-author.
- **Batched queue** — when they don't, queue the briefs and run them together
  later. The carve-out reaches here too: an author-queued, author-scheduled
  batch is still an author spawn and fails rule 4's criterion — rule-4 work
  enters the queue as a `⏳` pointer for a non-author to take, never as an
  author-written brief.

Either way the review stays **pre-scoped and short — short in what is handed
over, never in scope or process**: "scoped" bounds the *subject* handed to the
reviewer, and within that subject the scope mandate above governs everything
examined. It is still spend — so it lives inside `ECONOMICS.md`'s marginal-cost
self-check.

**An owed review waits for the next drain, by default.** The principal's words,
2026-11-26, verbatim:

> I want to calrify that all reviews go into the queue for the next drain by
> default - that drain being the one which I run when I get to the end of the
> calude budget time period.
> Some reviews I may approve to run sooner than that but all reviews that are
> required are in the drain queue by default unless I specify otherwise

So a pass the bar says is owed (*Whether work earns a review at all*) is in the
queue for the drain he runs at the end of the budget period from the moment its
pointer lands, with no approval asked. A session does not ask him when an owed
pass should run. It asks only to propose running one sooner, saying why (a
deadline, or work that should not be used before the pass), and the pass runs
early only on his word. A pass the bar does not owe is not queued on its own
initiative; offering him one is the exception the bar names. Grounding: the
session that wrote the bar asked him when its own pass should run, and this
was his answer.

**Budget decides how many reviews run and when, never how a review is run**
(the principal's commission, 2026-10-04, `430/010`: the wording and the
definition and the pause below; of the guards in code, only `ccfleet`'s is built).
Several sessions were
offering to thin brief and review work to save money, and he said, verbatim:

> Remember that review work / sessions are never allowed to down grade
> the integrity or quality of the review process to meet a budget.
> Quality is more important than cost.
> If we run out of budget then we will resume the work when the budget
> replenishes

`ECONOMICS.md` § *Know the marginal cost of the running model* already holds
this for the reviewer's tier: the cap never moves work down-tier, and at the cap
the choice is delay or pay. This is the same rule for the review's shape, depth
and brief. Risk (*Whether
work earns a review at all*) decides whether a review is owed and of what kind;
once owed, no budget shrinks it. So a cheaper-per-pass offer, such as one
reviewer shared across several queued passes, a leaner brief or a skipped
re-run, is a downgrade, and the session facing an empty allowance stops at a
safe point and records the pause rather than closing the pass; it resumes when
the budget replenishes. What counts as the whole process at each scale is
defined next, after how a pause is recorded; what a guard can enforce remains
partly owed (`430/010`).

**A pass the allowance cuts off is recorded as paused, not failed and not
finished.** Stopping has to be the easy route, or the thin review becomes it.
Four things make a pause safe to pick up, and each is done at the time, since
the limit gives no warning:

- **The reviewer writes as it goes**, into its own log and then the brief, so
  what it had found survives the cut.
- **The claim, the worktree and the log stay.** The item gets one dated line:
  paused, at which act, and which reviewer holds it. No verdict is written, and
  nothing found so far is reported as the pass's result.
- **The same reviewer carries on**, from its own transcript and log, once the
  allowance is back and the principal has said to finish what was started. A
  fresh reviewer, or a lesser model, is a new pass and not a resume.
- **A pass that had formed nothing is released instead**: both its claims come
  off, the board line says why, and it goes back in the queue whole.

This is what the review drain already does; `skills/review/run.md` § *Mode 2*
holds the commands and the edge cases.

**The whole process, at both scales: what a downgrade is measured against.**
The same commission asked for the rule to reach "how to write a brief and the
review process in macro and micro". This list adds no requirement of its own.
Each line points at the rule that already makes it binding, and a review owes
every line that applies to its shape. Dropping, thinning or merging any of them
to fit an allowance is the downgrade the paragraph above forbids. The list is an
index to what this file requires of a review, not its bound: a duty it leaves
out, such as the close (step 5) or the newest model of the tier (rule 4), binds
as much.

*Macro: the pass.*

- **A reviewer with fresh context**, never the session that built the work
  (*Why review, and who reviews*). For self-authored doctrine, it comes from a
  session the author neither started nor instructed (rule 4).
- **On the tier the principal names**, checked at selection. A session that
  cannot honour the tier stops (rule 4; `ECONOMICS.md` § *Know the marginal
  cost of the running model*).
- **The brief and its deferred sibling, split.** Seeded questions and other
  deferred material sit in the `.deferred.md` sibling, never below a divider,
  and under an orchestrator they stay behind the context partition (rule 1).
- **Both phases, in order.** The reviewer's own findings are durably written
  first. Only then does it open the deferred sibling and any prior verdict, to
  reconcile, never to anchor (rules 1 and 2).
- **Deep, not fast** (*The lifecycle*, step 2): a pass can meet every line here
  and still be shallow.
- **The whole commitment as scope, all four lenses, and the standing checklist
  V1 to V7**, each run; a checklist line or the security lens with nothing to
  bite on is discharged in one line with grounds (*What a review actually
  checks*; *The standing checklist*).
- **Every line on the brief's re-run list, re-run by the reviewer**, and every
  other recorded proof in scope (*Re-run every "live-proven" claim in scope*;
  V2).
- **A verdict with its method record, in the same file as the brief**, its
  findings decided by the hand rule 3 names for self-authored doctrine, and by
  step 4's for the rest (*The lifecycle*, steps 3 and 4,
  and the principal's ruling of 2026-11-15 beneath them).

*Micro: the brief.* The `/atelier:review brief` action's § *Writing the
brief* is the list a brief-writer works from. The requirements it compresses are these:

- **The subject, pointed at exactly**, with the body-free command for reading a
  landing commit and one `--also-exclude` on the sweep command for every path
  the deferred reading bars (rule 2; the skill's item 1, SK9).
- **The check that the reviewer's tree holds the delta**, `git merge-base
  --is-ancestor`, run before any reading (the skill's item 1, DK8).
- **The instruction to skip the session-log step**, in the brief and in the
  spawn prompt (rule 2, *the reviewer's start-up reading*).
- **Why the work earns a review**, naming its worst failure mode (the skill's
  item 2).
- **What the work is, its scope, the four lenses, and non-goals as the only
  narrowing** (*The lifecycle* step 1; *What a review actually checks*).
- **The load-bearing assumptions to attack**, as falsifiable claims (*The
  lifecycle* step 1; the skill's item 4).
- **The re-run list**, each line run once by the brief-writer from where the
  brief says to run it (*Re-run every "live-proven" claim in scope*).
- **Any prior verdict by pointer**, never quoted or summarised (rule 2).
- **For a rule-4 pass, its spawn provenance** (rule 4; V7).
- **The `Board:` and `Status:` header lines** (the skill's item 6;
  `reviewscan` warns on a missing one and never blocks).

**What the list does not settle.** One reviewer per pass is the house's
practice, and `/atelier:review run` spawns one reviewer per pass, but no rule
above states it for its own sake. Shared to save budget, a reviewer is a
downgrade by the paragraph above. Whether one reviewer per pass binds with
budget out of the picture is for the rule-4 pass on this wording to test and
the principal to rule on.

## What review is not

- **Not a rubber stamp.** A verdict earns trust by *showing its work* (the
  method record the lifecycle's verdict step requires) — the
  load-bearing assumptions named and attacked, the live proofs re-run, the
  sibling docs checked — never by its finding count. A clean verdict with that
  trail is a real result; a clean verdict without it is the suspect one.
  Counting findings is the wrong test in both directions: a busy review can
  still miss the majors (the author-briefed REACH pass found five and missed
  two), and distrusting clean verdicts just pressures reviewers to manufacture
  findings. Briefs say "review deep, not fast" for a reason.
- **Not a substitute for the mechanical floor.** Validators and CI catch the
  regressions cheaply and on every change; the capable-model review is for the
  judgement a validator can't make. They are layers, not alternatives.
- **Not the document's job.** Writing the standard down (all of `method/`) is
  necessary and not sufficient. This practice is the other half. Ship both or
  you've shipped the costume, not the doctrine.
