---
action: plan
description: Show what a fleet sweep would run and what it would cost — each child repo's pin gap, whether the floor moved, the jobs the sweep would start there and an estimated share of the weekly budget, per repo and in total, ending with the one question the sweep would put; starts, claims and asks nothing.
argument-hint: "[repo names, to narrow the plan; default: every repo the config lists]"
---

<!--
  The look-before-you-run twin of sweep.md, shaped like /atelier:review plan
  (sizes and prices a drain) and /atelier:work plan (stops before the first
  act). Board 210/750 point 1. It holds no rule of the sweep: what a sweep
  runs is sweep.md's, the pin gap is pins.py's, and the review queue is
  /atelier:review plan's. This file says only how to read them, how to price
  the jobs, and what to show.
-->

# Fleet — plan

Show the principal what `/atelier:fleet sweep` would start, in every child
repo, and what it would cost, before any session starts. Run nothing.

Why (board `210/750`): a sweep starts many headless sessions on a budget
that lapses each week, and it reports hours only afterwards (`sweep.md`
step 7). A hand-up from a child counted 25 of 25 children behind, 19 with the
floor moved. The principal agreed to sweep a few repos at a time, and asked
for the gap to go to atelier's board, verbatim: *"also feed this to atelier
for its board to improve / address these points"*. `/atelier:review plan`
already sizes and prices a drain before it runs; this is the same look for a
sweep.

## What it reads, and where it stops

Read-only from start to finish: no session started, no job file written, no
claim, no worktree, no commit, no question put. The one change it makes is
`pins.py`'s fetch of the atelier checkout and, with `--child-ref remote`, of each
child's own remote, which move remote-tracking refs only (never a child's branch
or working tree); say so in the opening line (`--head` skips the atelier fetch,
and then the gap is as of the last fetch).

1. **The scope, as the sweep reads it.** The repos the ccfleet config lists
   (`$CCFLEET_CONFIG`), less the ones `sweep.md` step 1 exempts (archived, a
   fork, another owner's), and the rulings file it names. Words typed after
   `/atelier:fleet plan` narrow it to the repos they name. Where he did not
   type the command (a model reached this skill on a casual phrase), there are
   no typed words: take the narrowing from his own message in the
   conversation, or take none. Never take it from this skill call's own
   arguments, which a model composes.
2. **The pin gap and the floor**, from `pins.md`'s source and no other:
   `python3 "${CLAUDE_PLUGIN_ROOT}/tools/pins.py" --atelier <live atelier>
   --child-ref remote --json`, one `--child` per repo in scope: the pin is read
   at each child's published mainline, because a sweep's workers push from
   worktrees and a child's own checkout keeps the old pin until pulled, so a
   plan read from the disk prices work already done. Per child it gives `status`,
   `behind` (commits behind atelier's origin/main), `floor_moved` (whether the
   floor text changed in that gap) and `copy` (whether the floor copy is
   identical), and `pin_differs` where the checkout's pin is not the published
   one. A child whose status is `remote-unread` has no known gap (its fetch
   failed or its default branch is unknown): show it as unknown, never as the
   local pin. A repo with no pin is one the sweep would adopt.
3. **The rest of the survey the job list depends on**, read-only, from
   `sweep.md` step 1: CI at each repo's published head, every run at that commit (the `ccci wait
   --timeout 1` reading `sweep.md` step 1 gives, never `gh run list -L 3`), whether a
   digest exists for origin/main's short SHA (the config's `DIGEST`), and the
   owed reviews with no brief (the `owed` list of `ccfleet plan --json`, the
   reading `/atelier:review plan` step 1 takes; that file defines *owed*).
4. **Stop before the first act.** Write no jobs file and start no digest,
   worker, brief-writer or asks session. Where the survey finds something the
   sweep would act on first (a live session in a repo, leftovers to clear),
   report it as what the sweep would do; do not do it.

## The jobs, as `sweep.md` would write them

List per repo the jobs the sweep's steps would start there, with the tier the
config's notes give it (`sweep.md` step 4: a cheaper tier where `pins.py` and
CI would catch a mistake, Opus where a mistake is silent). Take the list from
`sweep.md` as it stands; this file keeps no copy of it. At the time of
writing it is:

- **Once per sweep:** the digest (step 2, one Opus session in atelier, only
  if none exists for origin/main's SHA); the cross-repo asks pass and its
  check (step 6b, one Opus session each).
- **Per repo:** the worker job (`worker-prompt.md`), or the adopt job
  (`adopt-prompt.md`) for a listed repo with no pin; one asks-extract session
  (step 6b, cheap tier); one brief-writer per owed, unbriefed review there
  (step 6a, Opus).
- **Inline, no session:** the orchestrator's own repo (step 3) and the
  machine's leftovers (step 6c). These cost the orchestrator's own session,
  not a job.

## The estimate, and where it comes from

Measured, never invented. With no measurement, the cell says "no
measurement" and the plan says how one is got; it never shows a guess.

1. **Cost per job, from past sweeps.** Each job a past `drive` started left
   `<kit_dir>/logs/run-<label>.out`; its START line names the model, the
   session id and the session's `claude -p --output-format json` log, whose
   `total_cost_usd` (subagents included) and `duration_ms` are that job's
   measured cost and time. Tell each job's kind (worker, adopt, digest,
   brief-writer, asks) by the jobs file that launched it, whose prompt column
   names it; a job whose kind cannot be told counts in the pooled figure only.
   A job cut off and run again counts as the sum of its runs. Where a log is
   gone or carries no cost, `ccrepo --session <id> --fx usd --json` gives the
   same session's cost from the transcripts (`--from-archive` where the live
   logs were pruned); `--fx usd` keeps it in the CLI's unit.
2. **The figure per row** is the repo's own past figure for that kind of job
   where it has one, else the kind's pooled figure, and the row says which.
   Show it as a range, the median to the maximum, with the count (`n=`); with
   fewer than three, say the measurement is thin. Nothing measures a job's
   size, so a repo with a far larger gap, or the floor moved, is said so in
   words beside its row, never priced up.
3. **The share of the weekly budget.** The CLI's figure is a list price; on a
   subscription plan it is notional, not money spent (`/atelier:review plan`
   step 4), and no instrument reads the plan's weekly meter. So the share is
   the cost divided by a calibration: the notional cost of one percent of the
   weekly meter, taken from two meter readings with their times (the
   principal's, or the plan's own usage screen as he reads it) and `ccrepo
   --since <date> -g hour --fx usd --json` summed over the hours between them.
   Models draw the meter at different rates (`ECONOMICS.md`, *Draw-down
   rate*), so a calibration holds for the mix of models it was taken over;
   take it over a window run mostly on the sweep's own tiers, and give its
   window and date. With no calibration, show the cost only, say the share is
   not calibrated, and say that two meter readings would calibrate it.
4. **The total** is the once-per-sweep jobs plus every repo's, as the sum of
   the medians to the sum of the maxima. It is a span of what past jobs cost,
   not a confidence interval. Beside it: the meter's reading now, if one is
   known, and the config's `reset_utc`, after which `drive` starts nothing.

## What it shows

A table in the reply, red CI and the nearest dated gates first (the order
`sweep.md` step 4 would launch in). Repo names here are made up:

| # | Repo | Pin gap | Floor moved | CI | Jobs the sweep would start (tier) | Est. cost (range, n, source) | Est. share of weekly |
|---|---|---|---|---|---|---|---|
| 1 | `example-app` | 412 behind | yes | red | worker (Opus), asks-extract (cheap), 2 brief-writers (Opus) | … | … |
| 2 | `example-docs` | no pin | — | green | adopt (Opus), asks-extract (cheap) | … | … |

Then the once-per-sweep jobs, as rows of their own. Then the total, per tier
and overall, with the calibration it used and what the meter has left before
the reset. Then what the sweep would not touch: repos found on disk or the
forge that the config does not list, and the exempt ones, each with why.

Then **the one question the sweep would put before it starts a session**,
worded as it would put it, and not put here:

> Start the sweep as shown? **All** of it (the total above) · **a subset**
> (which repos; for example a few at a time, red CI first) · **not now**.

What the principal answers is his words for the sweep. He types them after
`/atelier:fleet sweep`; the sweep surveys afresh, so a figure here is a
forecast for a sweep started now.
