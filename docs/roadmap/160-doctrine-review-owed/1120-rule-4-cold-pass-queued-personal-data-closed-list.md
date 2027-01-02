- [ ] 🎯 **Rule-4 cold pass queued: personal data in a public repo is one
      closed list only the principal adds to (`160/630`, PI1 and PI2
      applied).** The authoring session (a
      principal-opened Opus 5.5 queue run, session 722ac2e2, 2026-11-09, in
      its ruling round, which dispatched the worker that wrote it) queues
      this and does not take it.
      *Tier:* Fable, the principal-named review tier, checked at selection;
      the pass waits for his explicit permission for Fable work.
      *Pass type:* doctrine and code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `docs/PERSONAL-DATA.md`,
      `tools/test_personal_data.py`, `docs/build/REPO-STANDARD.md`,
      `CLAUDE.md`, `docs/build/templates/CLAUDE.md`,
      `docs/build/templates/CONTRIBUTING.md`, `docs/method/PRINCIPLES.md`,
      `README.md`, `commands/`, `skills/create-repo/SKILL.md`, `tools/`
      wording, `CHANGELOG.md` — the commit that applies `160/630`, on `main`,
      2026-11-09.
      *Questions worth the pass's time:* whether the test can be satisfied
      while personal data stands unlisted; whether the private-repo grant
      wording follows his 2026-10-03 words.
      *Intent record:*
      [`630-rule-4-cold-pass-queued-pii-by-purpose.md`](630-rule-4-cold-pass-queued-pii-by-purpose.md).
      *Brief:*
      `docs/reviews/2026-11-09-0153-personal-data-closed-list-cold.md`,
      written 2026-11-09 UTC by session `d16dc612`, a headless Opus 5.5
      brief-writer started by `74f2b8cd` (neither may run it); its
      held-back sibling holds one pointer block, 3 questions and 1 fact.
      *Size:* medium. The pass waits for his approval of Fable.
      🔒 CLAIMED 2026-11-16T07:42Z by headless orchestrator session (Opus 5.5, a rule-4 off-tier
      orchestrator: it holds the context partition, forms no finding and writes no
      severity), started by drain session 1e053526 (Opus 5.5) under the principal's API-credit
      drain order of 2026-11-16, verbatim: *"I want to use things other than my weekly budget
      to clear as many fable reviews as possible like using fable drain. I thought we could
      start by using up all the API credits I have."* That order is the approval of Fable this
      item waits for. Reviewer: a fresh Fable 5.1 session, tier checked at selection; not
      started or instructed by any barred session (722ac2e2 and its workers, d16dc612,
      74f2b8cd). Sibling held out of the tree until act 1 is committed.
      ✅ PASS RAN 2026-11-16 UTC (Fable 5.1 reviewer; act 1 `e5b187a1`, fold below it).
      Verdict: **FAIL — 1 MAJOR · 3 MODERATE · 3 minor · 0 note** (`PCL1`–`PCL7`). Review,
      sibling and review log:
      `docs/reviews/2026-11-09-0153-personal-data-closed-list-cold.md`.
      🛑 *Standing MAJOR:* `PCL1`, the list grants four of its five entries (PD2–PD5) by a
      "his call" form the rule itself forbids, resting on a decision record with none of his
      words, so a session can still grant what only he may.
      🎯 *Owed to the principal (rule 3; every finding is his, nothing applied).* One bulk
      question, the reviewer's counsel as the recommendation:
      - `PCL1` MAJOR: the four entries in plain words, put to him for a grant in his own
        words. Recommend: grant or strike each; drop the "his call" form, or confine it to
        entries he names as grandfathered.
      - `PCL2` MODERATE: an unscoped allow-marker on an email in an unlisted file passes the
        test, the leak scanner and the list scanner (probed). Recommend: count or refuse the
        unscoped form wherever a personal-data rule would fire.
      - `PCL3` MODERATE: the private-repo half of the rule ("ordering the work is permission")
        reaches neither child template, against the changelog's "whole rule" claim.
        Recommend: one sentence in each template, the standard's own.
      - `PCL4` MODERATE: "one list per repo" is in no file set, template or scaffold, and no
        board item carries it to children. Recommend: add it to the file set and scaffold,
        word it as a duty, and open one board item for the children.
      - `PCL5`–`PCL7` minor: the `GUARDS.md` pointer reaches no such rule; PD5's "headers
        only" is already broken in commit bodies, undisclosed; the old boundary still stands
        at `COMMUNICATION.md:172` and `tools/licenscan.py` lines 5 and 10. Recommend: fix each
        as the review's counsel says.
      *Routing:* one atelier session takes the approved fixes; `PCL1` needs his words first;
      `PCL2` also bears on the list scanner's own queued pass (`1340`); `PCL3`/`PCL4` touch
      the stamped child templates. The cycle stays open while a MAJOR stands.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): PCL2 — atelier's own test now
        fails on an unscoped allow-marker over a personal-data shape in a file no entry names,
        save two lines it names as describing no one; `pdlistscan` counts and names the same in
        every public repo (`160/1340` PN6). Making that a finding there is a choice, recorded on
        `160/1340`. No re-check owed: the pass's MAJOR, `PCL1`, is not fixed, and only its
        fix can earn one (`320/1290`).
      - Held 2026-12-27 under 420/060 (approved 2026-12-15): PCL3 — the private-repo sentence
        goes into the child `CLAUDE.md` and `CONTRIBUTING.md` templates, text every repo copies,
        so it waits for the pin-bump batch.
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): PCL4 — the standard's file set
        names `docs/PERSONAL-DATA.md`, when a repo has one, and the shape the scanner reads;
        `skills/repo/create.md` says it is not seeded empty; *"holds no exceptions"* reads
        *"must hold none"*. Whether a public repo must carry a list even when empty stays his
        (`160/1340` PN4). The board item for the children's old sentence is not opened here.
        No re-check owed: the pass's MAJOR, `PCL1`, is not fixed, and only its fix can earn
        one (`320/1290`).
      - Repaired 2026-12-27 under 420/060 (approved 2026-12-15): PCL5 PCL6 PCL7 — the
        `GUARDS.md` pointer names § *Granularity* and says what that file does not hold; PD5
        says some published bodies already break it; `COMMUNICATION.md` and `licenscan`'s
        docstring no longer state the old absolute boundary. No re-check owed: the pass's
        MAJOR, `PCL1`, is not fixed, and only its fix can earn one (`320/1290`).
