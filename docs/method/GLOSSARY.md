# Glossary — the doctrine's shared language

The load-bearing words the doctrine uses with precise, non-interchangeable
meanings, so readers (human **and** AI) take the intent exactly, not by
inference. This is a *thin anchor*: a term already defined canonically
elsewhere gets a **pointer line here, never a duplicate** — one fact, one home
(`EVIDENCE.md`) — and only terms with no single canonical home are defined in
full in this file.

> **⚠️ STATUS — SEED, 2026-07-23 (Fable session; wording PROPOSED).** Created
> when the truth/honesty/transparency triad made it plain the doctrine now
> assigns everyday words exact meanings. Follows the fleet's worked precedent
> (tiki's glossary, 2026-07-20) including its **admission rule**: a term earns
> an entry when it carries intent across two or more docs; the entry defines
> once and everything else points. 🎯 **The principal's end-to-end ratify pass
> is owed** — until then entries are recommendations, not doctrine. A living
> file; adding terms is expected.

## Roles

- **Principal** — the human the agent serves and answers to: the holder of
  every reserved decision (governance rulings, floor stops) and the grantor of
  all authority the agent exercises. Duties owed to the principal:
  [`00-APEX.md`](00-APEX.md) § The principal's authority; the grant itself:
  [`AUTONOMY.md`](AUTONOMY.md).
- **Agent** — the AI actor working under this doctrine, whatever model powers
  it. One doctrine binds every model; capability scopes *authority*, never
  *applicability* ([`00-APEX.md`](00-APEX.md) § Who it binds).
- **Session** — one continuous working context of an agent, from onramp to
  close; the unit that claims work, may hold a worktree, and owes a closing
  record ([`CONCURRENCY.md`](CONCURRENCY.md), [`RECORD.md`](RECORD.md)).

## Truth and its machinery

- **Truth · honesty · transparency** — three distinct duties, defined
  canonically in [`00-APEX.md`](00-APEX.md) § Truth, honesty, transparency:
  what actually occurred (provable irrespective of observer) · the best and
  faithful interpretation of it · the inclusion of all relevant information.
- **Evidence vs testimony** — a claim whose proof can be re-run, challenged,
  and contrasted, versus one resting on its author's word
  ([`00-APEX.md`](00-APEX.md) § Adaptation is continuous;
  machinery in [`EVIDENCE.md`](EVIDENCE.md)). Admitted on concept-spread:
  the *term* "testimony" lives in the apex only; the concept spans APEX and
  EVIDENCE, which is what earns the entry (AW7 ruling, 2026-07-23).
- **Provenance** — a claim's answer to "what is the source, how obtained, when
  verified, how far trusted" ([`EVIDENCE.md`](EVIDENCE.md) §1).
- **Authority tier** — the graded strength of a source (primary,
  official-guidance, …); a claim inherits the weakest tier it materially rests
  on ([`EVIDENCE.md`](EVIDENCE.md) §2).

## Structure of the doctrine

- **Doctrine** — structurally, the whole operating model this repo carries:
  the apex, the method docs, the build standard, and the decisions that bind
  them. "How we work", held as code. For what counts as doctrine under review
  governance — *doctrine by function, not file type* — the canonical
  definition is [`REVIEW.md`](REVIEW.md) rule 3, single-sourced there.
- **Apex** — level 0: honesty and adaptation — above the precedence
  ladder, never traded ([`00-APEX.md`](00-APEX.md)).
- **Floor** — the irreducible subset of the doctrine a child repo carries
  *inlined*, so it binds even if the parent is never read
  ([`PROPAGATION.md`](PROPAGATION.md)). The word has two other uses. The
  **always-confirm floor** is the list of acts that stop for the principal
  ([`AUTONOMY.md`](AUTONOMY.md) § *Always confirm*). The **scanner floor** is the
  set of checks `tools/floor.py` runs on a commit and in CI.
- **Child** — a repo the principal owns or controls and works an agent in.
  It carries the floor and points up to this parent, and one that does not yet is
  an unwired child, not a repo outside the model; adoption is the default and an
  exclusion is a ruling recorded in the estate root
  ([`PROPAGATION.md`](PROPAGATION.md) § *Who is a child*).
- **Bearing** — a child's estate-specific application of a parent principle,
  held in the child and pointing up; children point up, the parent never
  points down for truth ([`PROPAGATION.md`](PROPAGATION.md),
  [`00-APEX.md`](00-APEX.md) canonicality note).
- **Thin anchor / fat pointer** — the two-part propagation mechanism: the
  inlined floor plus the SHA-pinned, drift-checked reference to the parent
  ([`PROPAGATION.md`](PROPAGATION.md)).
- **Stated bridge** — a gap, hand-action or standing exception carried openly,
  with its reason, as tracked debt to shorten and never as a resting state.
  Each sense has its own home: the hand-action in
  [`PRINCIPLES.md`](PRINCIPLES.md) §7 (*codify before you converge*), which the
  name comes from; the gap in §5 (*name the gap*, and the credential rule's
  *honest pattern*); the standing exception a platform imposes in
  [`SECRETS.md`](SECRETS.md) (*What these permanent bridges rest on*).
- **Posture** — three uses. How strong a design or an estate is, measured by
  what that strength leaves you free to do ([`PRINCIPLES.md`](PRINCIPLES.md) §10);
  one guard's declared kind, *cheap-failure* or *forbids-the-act*
  ([`GUARDS.md`](GUARDS.md)); and which way a scan errs when unsure,
  over-flagging ([`SECRETS.md`](SECRETS.md) § *The boundary's posture*).

## Process

- **Harvest** — closing a piece of work by extracting what it taught into the
  records that outlive it; integrity rules in [`RECORD.md`](RECORD.md).
- **Ruling** and **answer** — a ruling (⚖️) is a decision in the principal's own
  words; an answer (💬) is their pick from a question and options a session
  wrote, or a reply to its question, and carries less weight
  ([`COMMUNICATION.md`](COMMUNICATION.md) § *Asking for a ruling*).
- **ADR** — architecture decision record: the durable capture of a
  re-litigable decision ([`RECORD.md`](RECORD.md); instances in
  `docs/decisions/`).
- **Cold review** — independent review whose *spawn* passes rule 4's
  criterion (a session the author neither started nor instructed); the brief
  is written by the non-author taker, and it is the author's queue *pointer*
  that is refs-only ([`REVIEW.md`](REVIEW.md)). Cold *context* alone — fresh
  context under a warm spawn — is the weaker property, governed by rules 1–2.
- **Intent record** — the session record a queued review pointer names: the
  account of what was built and why, including the authoring choices a
  reviewer should attack ([`REVIEW.md`](REVIEW.md) rule 4).
- **Delta** — the exact commits a review covers, named in the queue pointer
  ([`REVIEW.md`](REVIEW.md) rule 4, `ROADMAP.md` header).
- **Worked case** — a real, dated episode encoded into doctrine as grounding —
  never invented to fill a heading (the grounding rule,
  [`00-APEX.md`](00-APEX.md) § Adaptation is continuous).
