- [ ] 🎯 **Rule-4 cold pass queued: the hook that stops secret files being printed now reads variables, quoted separators and heredocs (`320/1130`, `320/1180`).**
      `tools/secretguard.py` judges every Bash command a session runs on a
      machine that wires it. Authored 2026-12-13 by queue run 7191800f (Opus 5.5
      orchestrating an Opus 5.5 worker), which queues this and does not take it.
      Owed reviews run in the next drain.
      *The review bar:* **what rests on it:** sessions and the principal rely on
      a plain read of a credentials file being refused. **Worst failure:** a
      shape it misses prints credentials into a transcript, which is kept and
      copied; next worst, a false refusal stops ordinary work in every session.
      **Why nothing else would surface it:** a miss is silent, the tests hold
      only the shapes its author thought of, and the replay (two weeks, one
      machine) holds few commands that name a secret file at all.
      *Tier:* Fable, the principal-named review tier, checked at selection.
      *Pass type:* code cold pass, per `method/REVIEW.md` rule 4.
      *Delta, scoped to paths:* `tools/secretguard.py`,
      `tools/test_secretguard.py`, the secretguard section of `tools/README.md`.
      *Intent records:*
      [`../320-child-filed-findings-via-pointing-up/1130-hand-up-the-secret-hook-misses-a-path-held-in-a-variable.md`](../320-child-filed-findings-via-pointing-up/1130-hand-up-the-secret-hook-misses-a-path-held-in-a-variable.md),
      [`../320-child-filed-findings-via-pointing-up/1180-the-secret-hook-splits-a-stage-at-a-quoted-pipe.md`](../320-child-filed-findings-via-pointing-up/1180-the-secret-hook-splits-a-stage-at-a-quoted-pipe.md).
      *Questions for the pass:* which everyday shape of a secret read still
      passes; can any command make the hook slow enough to be killed at its time
      limit, and what happens then; can the quote-aware split hide a stage the
      plain split showed (it is meant to add refusals only).
      *Test evidence at authoring:* 27 tests pass under Python 3.9 and 3.14; the
      replays are in the two items.
      **Brief written 2026-12-13 UTC:**
      [`../../reviews/2026-12-13-1955-secretguard-variables-quotes-heredocs-cold.md`](../../reviews/2026-12-13-1955-secretguard-variables-quotes-heredocs-cold.md),
      covering `8e8e2797`, `70e77b5c` and `019ac090` on the three paths above (no later
      commit had touched the tool or its tests at `4d0b9226`), finding prefix `GV`. Its
      held-back sibling (1 pointer to the author's account, 7 observations) is held
      user-local, outside the repo, every worktree and every scratchpad. Written by
      headless brief-writer `a442bb6f` (Opus 5.5), started by a fleet health sweep
      (orchestrator `88e24f68`); neither wrote any part of the subject, and both are
      barred from running the pass. No pass run: queued, waiting on the principal's
      approval of the review tier.
      - [x] **Claimed 2026-12-20T14:51Z** for the 2026-12-21 NZDT weekly drain, under the principal's
        drain order of 2026-12-20 ~23:30 NZDT, verbatim: *"Start with one review at a time for now
        but we will ramp that up shortly I think"* (widened about 00:10 NZDT; those words are in the
        drain's private record). That order is the approval of the review tier this item and its
        brief wait on. Orchestrator: headless Opus 5.5 session a0d7c48d, started for this pass by
        drain session ae7a4122-c3d5-440e-bbf2-d6c6f92f49c3; it is a rule-4 off-tier orchestrator,
        holds the context partition, commits the records and forms no finding and writes no
        severity. Neither it nor the drain session wrote the brief or the delta, and neither was
        started by a barred session (7191800f, a442bb6f, 88e24f68). Reviewer: one fresh Fable
        subagent (the newest version; its exact model id goes in the verdict as it reports it). The
        held sibling is outside the repo (it was never committed) and is released only after act 1
        is committed.
      - [ ] 🎯 **PASS RAN 2026-12-20 (UTC): Sound with findings, 0 MAJOR, 5 MODERATE, 5 minor, 3
        notes** (`GV1` to `GV13`; `GV13` formed at reconcile), by one fresh Fable subagent
        (`claude-fable-5-2`) spawned by orchestrator a0d7c48d; act 1 landed unrevised before the
        held sibling was opened, then reconcile, the sibling and the review log were folded into
        the brief. **No MAJOR stands**, so no re-check pass is owed; fixes close by lifecycle
        step 5. MODERATE, each reproduced through the real hook: GV1 a later assignment
        replaces the judged value where bash keeps the first; GV2 short inputs hang or crash the
        hook into allowing (repeated `-s` after `sh`, deep nested heredocs, a 3.9-only `re.error`
        in a trim); GV3 the count/digest exemption applies to the whole command, and a kept
        shell-heredoc body removes refusals the baseline gave; GV4 `FED` misses ordinary
        shell-read heredocs (`ssh h <<EOF`, option words, `sudo -i`, backslash-joined lines);
        GV5 `.env*` globs and default expansions are not judged.
        *Owed to the principal* (REVIEW.md rule 3; the tool's code is otherwise ordinary code):
        (a) **GV6**, allow (as now) or refuse when the expansion budget is spent; a 156-character
        command spends it and a secret read after it passes. The reviewer's counsel: refuse,
        with a reason saying the command is too large to judge and to write the path out; no
        ordinary command it built reaches the bound. (b) **GV2's wiring half**: the reviewer
        counsels a `timeout` of a few seconds in the documented wiring, and leaves whether to
        add `onFailure: "block"` (a stall becomes a refusal) to the principal. (c) **GV13**
        (note), the queue pointer carries the bar answers and questions that rule 4 puts
        elsewhere; it is for whoever keeps the handoff rules. *Routing:* the GV1 to GV5 and GV7 to GV10 fixes go to the next build session on
        `tools/secretguard.py`, per the brief's follow-up checklist; GV11 and GV12 owe nothing.
      - **Repaired 2027-01-02 (Opus 5.6 build worker, queue run 94708ddd),** with `160/1620`'s findings on
        the same tool; each has a test that fails without it. `GV1`: a later value replaces an earlier
        one only as a stage of its own, sure to run in the same shell; all eleven rows refuse, and a
        reused loop name still passes. `GV2`, the code half: no input of the four stalls or crashes
        it, each is a timed test, and 3,000 random commands must raise nothing. `GV3`: as `SG1`.
        `GV4`: every row of the table, the joined lines included, and a named script's input is data
        again. The hook keeps a reading of its own beside `commandwords.py`, and says so and why in
        its text; the twin line in `commandwords.py` is deferred, that file being held for its review.
        `GV5`: globs and defaults; a glob that names only a kind (`*`, `*.pem`) is still its own text.
        `GV7`: all but `${!D}`, `${D%$E}`, a verb in a variable and a `$'..'` escape, which the
        docstring names. `GV8`: a message given to `git` or `gh` is prose, and the two heredoc rows;
        `echo "use: D=.env; cat \$D"` is still refused. `GV9`: the missing cases and the surviving
        mutants that mark behaviour. `GV10`: the docstring and the README rewritten to the code.
        *Left, the principal's:* `GV6`, and the wiring half of `GV2`.
