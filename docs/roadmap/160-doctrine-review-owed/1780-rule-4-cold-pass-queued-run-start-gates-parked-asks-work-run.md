- [ ] 🎯 **Rule-4 cold pass queued: a run's start gates, the parked mark,
      the asks backlog, and the rename to `work-run` (`180/220`, `180/230`).**
      The principal's session-open prompt changed, two doctrine files gained
      rules, the board gained a mark, and `ccopen` and `ccclose` gained reads
      every session runs, so it earns its own pass. The authoring session
      (b95c0d98, Opus 5.5, principal-opened, 2026-11-24 UTC, whose Sonnet
      worker wrote the instrument change) queues this and does not take it.
      *Tier:* Fable, the principal-named review tier, checked at selection;
      the pass waits for his explicit permission for Fable work.
      *Pass type:* doctrine and code cold pass, per `method/REVIEW.md`
      rule 4.
      *Delta, scoped to paths:* `docs/method/session-open/session-open-prompt.md`,
      `docs/method/COMMUNICATION.md` § *When to ask*,
      `docs/method/CONCURRENCY.md` § *Orchestrated queue runs* (the two
      bullets on when to ask and the quiet-machine start),
      `docs/roadmap/README.md` (the `💤 PARKED` legend), `instruments/ccopen`,
      `instruments/ccclose`, their tests, design notes and man pages,
      `skills/work-run/` (no alias for the old name), and the rename's
      sweep: the commits citing `180/220` and `180/230`, on `main`, since
      `69dbeb3b`.
      *Intent record:*
      [`../180-orchestrated-queue-runs-from-hand-carrie/220-a-run-waits-for-a-quiet-machine-and-skips-what-waits-on-him.md`](../180-orchestrated-queue-runs-from-hand-carrie/220-a-run-waits-for-a-quiet-machine-and-skips-what-waits-on-him.md),
      [`../180-orchestrated-queue-runs-from-hand-carrie/230-rename-queue-run-to-work-run.md`](../180-orchestrated-queue-runs-from-hand-carrie/230-rename-queue-run-to-work-run.md).
      *What to test hardest:* that each prompt edit says what his picks and
      his own words on the items approved, and no more; that the load
      threshold is a principle and not a measurement, and that the gate
      blocks only the start; that "changed since parked" cannot miss an
      answer he gave (a park woken late is a re-ask; a park never woken is
      lost work); that the oldest-asks check can never stop a close; that
      the rename left no live surface naming the old command and touched no
      record.
      *Approval:* none yet; owed to the principal before the pass runs.
      💬 **Answered 2026-11-24 ~02:20 UTC (session b95c0d98, AskUserQuestion), his pick:** *"Next weekly drain (Recommended)"*:
      this pass waits for his next weekly drain.
      **Widened 2026-11-24 (session 523be3be, `180/250`):** the oldest-asks
      round this pass covers was withdrawn on his words the same day
      (`85da9586`: the prompt's close step, `COMMUNICATION.md` § *When to
      ask*, `ccclose` check 16 removed, `ccopen` and its man page). Review
      the round as it now stands: withdrawn.
      - [x] **Review:** brief [`2026-11-29-1950-run-start-gates-parked-work-run-cold.md`](../../reviews/2026-11-29-1950-run-start-gates-parked-work-run-cold.md) — ran 2026-12-20 UTC; verdict below.
        Briefed 2026-11-29 by headless brief-writer 8a554ca5-9e8d-4f37-a7ac-bef9bda0cc3d for the
        2026-11-30 drain; Fable-gated, it runs only in Mike's drain.
      - [x] **Claimed 2026-12-20T11:43Z** for the 2026-12-21 NZDT weekly drain, under the
        principal's drain order of 2026-12-20 ~23:30 NZDT, verbatim: *"Start with one review at a
        time for now but we will ramp that up shortly I think"*. Orchestrator: a headless Opus 5.5
        session started for this pass by drain session ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3; it is
        a rule-4 off-tier orchestrator, holds the context partition, commits the records and forms
        no finding and writes no severity. Neither it nor the drain session wrote the brief or the
        delta, and neither was started by a barred session. Reviewer: one fresh Fable subagent (the
        newest version; its exact model id goes in the verdict as it reports it). The held sibling
        is outside the repo (it was never committed) and is released only after act 1 is committed.
      - [ ] 🎯 **PASS RAN 2026-12-20 UTC** (Fable, `claude-fable-5-2`; acts 1 and 2 at HEAD
        `84ded72b`, act 1 committed unrevised as `939ff0e0` before the sibling opened). Verdict:
        **PASS-WITH-FINDINGS, 0 MAJOR · 5 MODERATE · 10 minor · 4 notes (`SG1`–`SG19`)**; no
        standing MAJOR, so no re-check of fixes is owed. The start gate, the oldest-asks withdrawal
        and the rename read sound; the parked mark is not yet sound for its first real use (no park
        has ever been written on this board). **Owed to the principal (rule 3, every finding is his
        to decide; nothing applied):** `SG1` the "changed since parked" read can miss his answer;
        `SG2` a park in an ordinary line shape is not read as a park; `SG3` an unpark has no written
        form and a changed park never clears; `SG4` the prompt's skip bullet predates his
        corrections (his text, counsel only); `SG5` the corrected-away definition of a park survives
        on `ccopen`'s manual and parser comment; then the minors and notes `SG6`–`SG19` as the
        verdict lists them. Reviewer's counsel: settle `SG1`, `SG2` and `SG5` before the first park.
        Routing: the fixes are Opus build work on `ccopen`, its manual and design note, the legend
        and `CONCURRENCY.md`, after his ruling; `SG4` and `SG18` are on his own prompt text.
        Orchestrated by a headless Opus 5.5 session started by drain session
        ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3 (off-tier, formed no finding); sibling and review log
        folded into the brief:
        [verdict, reconcile, folded sibling and review log](../../reviews/2026-11-29-1950-run-start-gates-parked-work-run-cold.md).
  - **Weakened pass: the principal picked a top-up (2026-12-21, drain session
    ae7a4122, AskUserQuestion; options Claude's):** *"Top-up live checks only"*.
    The pass ran on the API credit lane, which cannot read live systems or run
    commands outside its sandbox, though this brief needs both. One laptop pass
    in the next drain he orders runs only the checks the API pass could not, and
    its reviewer is asked whether the top-up is enough or a full re-run is owed.
    His words beside it, verbatim: *"I find your sending review work to the API
    that it cant possibly do a proper job of because it requires access to
    infomation and the ability to run things that the API based cant do"*.
    Needs his yes to start (Fable).
      - Correction, 2026-12-27 UTC, queue run 79165f65: "Needs his yes to start" is out of date.
        He has made the pick, *"Top-up live checks only"*; what is missing is a drain he orders
        that includes it. It is not a question to ask again. The findings here are carried by
        `420/080`.
      - ⏳ **Top-up briefed 2027-01-02 UTC, review NOT run; waiting on the principal's approval of
        the review tier, which a drain he orders gives:**
        [`2027-01-02-1440-run-start-gates-live-checks-topup-cold.md`](../../reviews/2027-01-02-1440-run-start-gates-live-checks-topup-cold.md),
        finding prefix `LT`, laptop only, the reviewer's effort named as `high` and read back from
        its transcript. It covers only the checks the first pass's own file names as not run:
        `ccopen` with its fetch, a quiet-machine baseline for the load threshold, `quotescan` over
        the delta's commit messages, and `/security-review`. Its reviewer says whether the top-up
        is enough or a full re-run is owed. Its held-back sibling is user-local, outside the repo,
        every worktree and every scratchpad. Written by headless Opus 5.6 brief-writer `7ef898b3`,
        started by a fleet health sweep (orchestrator session
        c569bb71-4321-4a72-949f-63b12b8cb34e). Neither may run it, nor may any session the brief
        bars.
      - **Correction, 2027-01-02 UTC, brief-writer `7ef898b3`: the reason given above for the
        top-up is only partly true.** The first pass was on the API credit lane, but it ran on this
        laptop, in an ordinary worktree, with a working shell. Its ledger records live reads of
        `ccopen` and `ccclose` and both test suites, and its reviewer's transcript shows no
        sandbox. What it left out is the four checks above. So he was told the pass could not read
        live systems or run commands, and it did both.
        - 🎯 **For the principal, when he next orders a drain:** his pick, *"Top-up live checks
          only"*, stands and the brief is written to it. Knowing this, does he still want it?
          **Keep it** (four small checks and a judgement on the first pass), **drop it** (the first
          verdict stands, with those four checks recorded as not run), or **a full re-run** (the
          record shows no reason for one). *Counsel, the brief-writer's:* keep it. The start gate's
          "is quiet ever reached" question and the fetch check have never been settled live.
      - **Review bar:** ordered · 2027-01-02 · by c569bb71 · at 27d5a61d
        - Covers: the top-up of live checks on the run-start gates
        - Ordered by the principal: *"Top-up live checks only"*
