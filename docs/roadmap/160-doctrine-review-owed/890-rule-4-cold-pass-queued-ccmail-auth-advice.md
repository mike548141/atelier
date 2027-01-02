- [ ] 🛑 **Rule-4 cold pass queued: ccmail stops sending the operator to
      `--auth` (`210/270`).** A hand-up from a private child, landed here by
      the 2026-10-17 review run, which authored none of it and does not take
      it; the filing session wrote the change and queued the review as owed.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4. *Delta,
      scoped to paths:* `instruments/ccmail`, `instruments/ccmail.test.js`
      and `instruments/man/ccmail.1`, the commit that landed PR #108 on
      `main` on 2026-10-17; and, widened at claim (AW6 — a later commit
      on a queued delta's surface joins the list), `c7f5b73`, the
      one-line wrap of `instruments/man/ccmail.1` landed on `main` on
      2026-10-17 by the review run that landed the PR.
      *Intent record:*
      [`../210-instruments-open-features/270-ccmail-sent-the-operator-to-a-setup-he-did-not-need.md`](../210-instruments-open-features/270-ccmail-sent-the-operator-to-a-setup-he-did-not-need.md)
      (the filing session's account; the child's own record stays private).
      **Brief WRITTEN 2026-10-17, review NOT run** —
      `docs/reviews/2026-10-17-1010-ccmail-auth-advice-cold.md` with a
      `.deferred.md` sibling. Written by an Opus brief-writer that authored none
      of the delta (dispatched by the Mike-opened Fable review session, wt
      atelier-review-1017, which landed the delta but did not author it), on
      Mike's 2026-10-16 answer that a fresh Opus session writes these briefs;
      its exposure is disclosed in the brief. The pass stays queued for a
      further criterion-passing cold Fable session.
      `[~]` **CLAIMED 2026-10-17 2319 UTC for the review run** (a cloud
      session with no worktree: the container's one checkout, branch
      `claude/review-work-briefs-adj6ad`, landed on `main` by PR before any
      pass runs; brief `2026-10-17-1010-ccmail-auth-advice-cold.md`, written
      2026-10-17 by a non-author Opus brief-writer under a different session)
      by a Mike-opened `claude-fable-5-1` cloud session ("As a cold session
      please do any review work, any work that is fable dependent, and write
      briefs for any reviews that need them") that authored none of the delta
      and none of the brief, and was not started or instructed by either; it
      opened on `claude-opus-5` and Mike switched it to `claude-fable-5-1`
      before any claim or pass. Shape, disclosed per rule 4:
      reviewer-plus-orchestrator, both seats Fable — this session holds the
      `.deferred.md` sibling outside the checkout and outside the harness
      scratchpad, and commits the records; a fresh Fable subagent it spawns
      forms every finding and severity. The sibling, the intent record and
      prior verdicts stay unopened by the reviewer until its phase-1 findings
      are committed. Provenance and exposure go in the verdict.
      - [ ] 🛑 **The pass RAN 2026-10-18 UTC and the cycle stays OPEN — a MAJOR
            stands.** The rule-4 Fable cold pass (taker: a fresh
            `claude-fable-5-1` subagent under a `claude-fable-5-1` cloud
            orchestrator — the shape disclosed in the claim above; the sibling,
            the intent record and prior verdicts opened only after the phase-1
            findings were committed, `ad920ce`) returned PASS-WITH-FINDINGS —
            1 MAJOR · 4 MODERATE · 4 minor · 6 note →
            [`2026-10-17-1010-ccmail-auth-advice-cold.md`](../../reviews/2026-10-17-1010-ccmail-auth-advice-cold.md)
            (sibling folded in and deleted). MA1 (MAJOR): the "not needed"
            wording and the `optional` field gate on delegation being
            configured rather than live, so in every lapsed, failing or refused
            state the tool tells the operator the fallback is not needed at the
            moment it is dark — contradicting ADR 0006's recorded re-ruling,
            the tool's header, the man page and the README. Among the
            MODERATEs: the end-to-end test executes the machine's real `gcloud`
            under its own isolation claim (MA3), and the change landed by
            direct push after PR #108's own CI failed the man-page lint (MA4) —
            so this pointer's "the commit that landed PR #108" reads as
            re-authored content, PR #108 closed unmerged (MA10). MA14 (note)
            and MA15 (minor) formed at reconcile. Findings are the principal's
            to decide (rule 3); nothing was applied.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): MA2 — each failure of route
        1 names the remedy for that failure, `gcloud auth login` only for a lapsed or
        refused login, and a dead network is a failed route, not a crash. MA3 — a set
        `CCMAIL_GCLOUD` is the only copy used, and the tests run a stand-in with no
        `CLOUDSDK_*` passed on. MA5 and MA9 — SYNOPSIS, OPTIONS and EXAMPLES say what
        `--auth` does now, its check without a terminal included, and a test holds every
        `--help` flag to both sections. MA6 — both README sites and a changelog entry. MA7 —
        the `--status --json` object is documented once and `optional` is on every route.
        MA8 — `--fallback` without `--auth` is refused. MA11 — the untested rows have tests.
        MA13 — one home for the predicate. MA14 — neutral wording, no count. When "not
        needed" is said is unchanged: that is the choice in MA1. No re-check owed: the
        pass's MAJOR, `MA1`, is not fixed, and only its fix can earn one (`320/1290`).
      - MA10, a correction to this record: the content of PR #108 reached `main` as a
        separately authored direct push, and the PR itself was closed unmerged. "The commit
        that landed PR #108" above means that push.
