# Enforcement census — the skills by subject, the other man pages, the design notes

Board item `020/220`, slice 10 of the census. Run 2026-12-27 (UTC) by a worker of
queue run 7916. This is a measurement record, not doctrine: it changes no rule,
and it builds no guard. It uses slice 1's method, states and row format
(`docs/method/census/2026-11-16-1142-record-review-concurrency.md`). It re-reads
part of slice 7
(`docs/method/census/2026-11-23-1813-decisions-skills-commands-plugin.md`) and
continues slice 9
(`docs/method/census/2026-12-27-1600-instruments-page-ccfleet-manual-resweep.md`).

## What this asks

For each rule: if it is broken, what sees it? The states are slice 1's.

- **enforced**: a mechanical check reads the breach. The row names the check,
  the plane it runs on and whether it **blocks** or **warns**. *partial* means
  the check covers some of the rule.
- **directive-only**: nothing mechanical sees a breach. Where a tool a session
  runs by choice would report it, the row says *instrument* and the state stays.
- **unenforceable, accepted**: the fact that would condemn the act is outside
  any check's reach, or the house has recorded a decision not to build the check.
  No rule here is one.

A directive-only rule also gets the place its breach could be seen: **diff**,
**record** or **invisible**.

The man pages, the browser tool's page and the design notes are graded at slice
9's lower bar: *enforced* means a test pins what the page says the tool does.

## Method, and what it did not do

1. Read in full, on `main` at `7bbd3ef3`: every file under `skills/` (six
   routers, nineteen action files, the user onramp, eight prompt and rules files
   and the example profile); the eleven pages in `instruments/man/` beside
   `ccfleet.1`; the six `*.design.md` notes in `instruments/`; and
   `instruments/browser-fetch/README.md` with its server and tests.
2. A rule is a sentence that tells a reader or a tool to do or not do something.
   As in slice 7, a skill counts its constraints and standards and not each step.
   As in slice 9, a tool's named limits stand in the row they narrow.
3. **A test that pins an instruction's words is not a check on the act.** Many
   tests here assert that a prompt still says a sentence. They keep the text and
   see no breach, so a row whose only guard is one of them is *directive-only*,
   and says that the words are pinned. Where the rule is about the text itself
   (one home, one shared text, the narrowest grant) such a test does read the
   breach, and the row is *enforced*.
4. Each cited test was found by script, under the class named, and its body was
   read against the whole rule and not its title.
5. **No suite was run for this slice**: the machine was overloaded and the run's
   bounds barred it. That the cited tests pass rests on CI, as in slice 9.
6. Did not read `docs/sessions/`.

## skills/ read afresh: slice 7's rows

Slice 7 read six skills by their old names and four commands. The rows below are
those ids against the text and the code of today. `session-onramp` is now
`session/onramp.md`, `queue-run` is `work/run.md`, `review-brief` is
`review/brief.md`, `create-repo` is `repo/create.md`, `fleet-sweep` is
`fleet/sweep.md` with its prompts, `review-drain` is `review/run.md` with
`review/plan.md` and its prompts, and the four commands are `repo/hook.md`,
`repo/scan.md`, `worktree/` and `fleet/pins.md`.

**No row is gone whole.** All 92 rows of the skills and commands still have
their rule in the text. Seven lost or changed a clause:

| Id | What changed in the text |
| --- | --- |
| CRP6 | The two CI templates are now named for the types they fit, and an infra or docs repo is told to write the no-gate note. The unstated map slice 7 noted is stated |
| CRP8 | The bundled-mode proof slice 7 found could not pass is replaced by a check by eye, which the text says in so many words |
| FSW4 | "A bare `⏳` does not count" is gone. *Owed* has one definition, in `review/plan.md` step 1: a pointer that names its delta, or the item's or the principal's own words |
| FSW33 | A fourth ground to skip was added: the work clearly fails the review bar |
| RDR23 | "On a cheaper tier" is gone: a fold runs on the model the config names, and the text says to read it first |
| CMD2 | The rule is reversed. The hooks go into a tracked `.githooks/` with `core.hooksPath`, never into git's own directory |
| CMD4 | "With no argument run `list`" is gone: a bare subject shows its menu |

### Rows whose grade changed

| Id | Was | Now | Evidence |
| --- | --- | --- | --- |
| CRP8 | directive-only, record | enforced, partial (warns, CI) | An unfilled placeholder in the stamped floor copy reads as drift: `tools/test_stampscan.py`, `test_unfilled_placeholder_is_drift`; `stampscan` runs warn-only on every child's CI (`tools/floor.py`, its registry entry). A placeholder left in another stamped file, and a bundled-mode stamp, are unread |
| FSW10 | directive-only, invisible | enforced, partial (CI test, blocks the run) | `ccfleet plan` lists each repo the config leaves out and exempts archived repos and forks: `test_ccfleet.py`, `PlanUnlisted.test_a_pinned_repo_and_a_stamp_only_repo_the_config_leaves_out_are_listed`, `test_with_fetch_the_forge_names_repos_with_no_checkout_and_exempts_archived_and_forks`. That a session touches none of them, and the check of who owns a listed repo, are text |
| FSW27 | directive-only, invisible | enforced, partial (blocks, harness hook, person-local) | Slice 7 said a user-level hook is not in a worker's path. It is: `ccfleet` carries the user's hooks and deny rules into every session (`EndToEnd.test_a_launch_loads_no_user_grant_but_keeps_its_guards`), and `secretguard` refuses a command that prints a listed secret file (`AUT17`). A bulk removal from a record store is `harvestscan`'s (`REC24`). A live write, spending, an install and a visibility change are read by nothing |
| RDR11 | directive-only, invisible | enforced, partial (blocks, CI test) | `RKGrant.test_rk7_the_seals_own_rules_refuse` drives a missing, unreasoned and closed-route review, a later route with no reason, an unknown lapse time and a lapsed seal. On the reference queue, as `CCF41`; a seal with no words says "none given" and is not refused |
| RDR12 | directive-only, invisible | enforced, partial (blocks, CI test) | `RKGrant.test_pk3_next_offers_only_the_local_route_and_the_stated_spill`; `test_ccfleet_dp.py`, `DPQueue.test_dp5_m11_a_review_briefed_after_the_seal_runs_on_local_only`, `test_dp8_next_and_take_keep_the_route_the_fit_and_the_writer_rule`. On the reference queue |
| RDR13 | directive-only, invisible | enforced, partial (blocks, CI test) | The last case of `test_pk3_next_offers_only_the_local_route_and_the_stated_spill`: a review sealed `"spillable": false` stays on its route. Marking it so is the session's act, and the general question is still the principal's |
| RDR22 | directive-only, invisible | enforced, partial (blocks, CI test) | The reference queue's `ready` leaves out a claimed item for `next` and `evidence` alike; `RKGrant.test_a_brief_is_refused_to_the_session_that_started_its_writer` ends by asserting it on `evidence`. An adopter's own queue is not read |

### Rows with the same grade and more, or less, behind it

- **FSW30**: the test slice 7 cites, `test_the_last_result_line_is_the_verdict`,
  is gone. The verdict is now read by its place in the final shape:
  `ResultWords.test_only_the_final_output_shape_gives_the_verdict`,
  `test_an_earlier_mention_never_settles_a_pass`. Still partial.
- **RDR19**: slice 7 said no test names the empty standard input.
  `EndToEnd.test_run_bills_the_repo_and_cleans_up` asserts it.
- **RDR7**: the seal is now tested on a reference queue
  (`RKGrant.test_rk7_nothing_starts_until_this_runs_ranking_is_sealed`), and not
  on a stub only. Partial still: whether a ranking is sound is judgement.
- **RDR14, FSW20**: the queue refuses a brief to the session that wrote it or
  started its writer (`CCF42`). It does not see who built the subject.
- **FSW25, RDR30**: `ccfleet close` now runs `ccclose` on each session a run
  started and lists each repo with no record (`CCF27`). A session runs it by
  choice, so both rows stay.
- **FSW18**: a settled end, `PARTIAL` or `BLOCKED`, is not run again (`CCF29`).
- **CMD1, CMD2**: `tools/test_adopt.py`,
  `WhatTheyGet.test_the_commit_hook_goes_in_works_and_comes_out`, runs the
  commands `repo/hook.md` gives, in a scratch home, and sees a planted token
  refused; `test_subject_skills.py`, `test_repo_hook_installs_the_tracked_form`,
  pins the tracked form. `CMD1` stays directive-only: it is about what the
  session proves and says.
- **FSW27's list and the reviewer's instructions** each have one home now, and a
  test holds them there (`RTR7` below). Slice 7 found five and two.

The other rows were re-read against the text and their guards, and stand:
`SCO1`, `SCO2`, `QRN1`, `RBF1`, `RBF2`, `CRP1` to `CRP5`, `CRP7`, `CRP9` to
`CRP13`, `FSW1` to `FSW3`, `FSW5` to `FSW9`, `FSW11` to `FSW17`, `FSW19`,
`FSW21` to `FSW24`, `FSW26`, `FSW28`, `FSW29`, `FSW31`, `FSW32`, `FSW34`, `RDR1`
to `RDR6`, `RDR8` to `RDR10`, `RDR15` to `RDR18`, `RDR20`, `RDR21`, `RDR24` to
`RDR29`, `RDR31` to `RDR35`, `CMD3`, `CMD5`. The three `PLG` rows are outside
`skills/`; they were checked and stand (neither manifest has a `version`, and no
test reads for one).

## skills/ read afresh: rules slice 7 did not have

### The six routers (`skills/<subject>/SKILL.md`)

The six carry one shared text, so its rules are counted once.

| Id | Rule (section) | State | Guard, or where a breach shows |
| --- | --- | --- | --- |
| RTR1 | The first word must be exactly a listed action; until it is, read no action file and run nothing, and with none show the menu and stop | directive-only | invisible: what a session did with the words. The text is pinned (`test_bare_subject_shows_its_menu`, `test_router_states_the_root_and_the_first_word_rule`), the behaviour is not |
| RTR2 | A router's grant is the narrowest that lets it work: the plugin's own files, the menu by its exact command, and the named read-only reads | enforced (blocks, CI test) | `tools/test_subject_skills.py`, `SubjectSkills.test_router_grant_is_pinned` compares the whole grant line; `TheReviewTextsStayInStep.test_every_git_command_the_prompt_reads_name_is_granted` |
| RTR3 | An action file carries no `allowed-tools` and no `name`, because it is read and not loaded as a skill | enforced (blocks, CI test) | `SubjectSkills.test_action_files_carry_no_grant`, `test_action_names_match_files` |
| RTR4 | The table, the action files, the description and the argument hint name the same actions, and so do both manifests; a command named in a live file exists, and no retired name is left | enforced (blocks, CI test) | `SubjectSkills.test_router_table_matches_action_files`, `test_description_carries_every_action`, `test_every_new_form_command_names_a_real_action`, `test_no_bare_retired_name_in_live_files`; `TheActionsTextsAndManifests.test_manifests_list_every_action_and_count_them` |
| RTR5 | The routers share one text, changed only on purpose | enforced (blocks, CI test) | `SubjectSkills.test_routers_share_one_text`: the six are compared and the digest is pinned |
| RTR6 | Where the principal did not type the command there are no typed words: take them from his own message or take none, and never from the skill call's arguments (`work/run.md`, `work/plan.md`, `session/close.md`, `review/run.md`, `review/plan.md`, `fleet/plan.md`) | directive-only | invisible: where a session took a brief from. `test_every_skill_that_takes_typed_words_guards_them` pins the words in all six |
| RTR7 | One text, one home: the fleet prompts' never-list and shared rules stand in `ground-rules.md` alone, the reviewer's instructions in `orchestrator-prompt.md` alone, and no pass prompt points into a skill | enforced, partial (blocks, CI test) | `TheActionsTextsAndManifests.test_the_never_list_is_one_text_in_every_fleet_prompt`; `TheFleetPromptsStopAtAContentRefusal.test_every_prompt_carries_the_whole_shared_list_and_no_copy_of_it`; `TheReviewTextsStayInStep.test_the_reviewer_instructions_have_one_home`, `test_the_pass_prompts_name_no_skill_path`. Read by set phrases, so a copy in other words passes |

### skills/session and skills/work

Folded: the committed copy, the pending edit and "you do not commit it"
(`SOP1` to `SOP3`); `cclive` at open (`CON14`); the adopter as principal and
their own words first (`RDM1`); the prompt as single source for `work run`
(`SOP2`). `tools/test_work_run_single_source.py` now pins that action's body
paragraph by paragraph.

| Id | Rule (section) | State | Guard, or where a breach shows |
| --- | --- | --- | --- |
| SCO3 | An adopter's session asks before it commits, pushes, merges, installs, starts a session or spends: the author's grants are his, to his own sessions (`user-onramp.md`) | directive-only | invisible: a session on another person's machine |
| SCO4 | Nothing goes back to atelier's repo from an adopter's session: tell the person instead (`user-onramp.md`) | directive-only | record: a pull request or an issue from outside |
| SCO5 | `session close` and the text he pastes are one: the action points at the section and adds delivery only (`close.md`, its header) | enforced, partial (blocks, CI test) | `tools/test_session_close_single_source.py`, `test_action_body_is_pinned`, `test_action_restates_no_section_line`. A paraphrase in a deliberate change passes (its docstring) |
| SCO6 | With the *Ending the session* heading gone, stop and say so; never close from memory or another text (`close.md`) | enforced, partial (blocks, CI test) | `test_prompt_has_the_section` reds when atelier's prompt loses the heading. What a session does on meeting the gap is unseen |
| SCO7 | Typed words may skip a step of the close, and the reply names each step skipped and that the words asked for it (`close.md`) | directive-only | invisible: the reply. The words are pinned (`test_typed_words_may_skip_a_step_and_the_close_names_it`) |
| SCO8 | `session adopt` holds no step of its own: the steps live in `ADOPT.md` (`adopt.md`, its header) | enforced, partial (blocks, CI test) | `tools/test_adopt.py`, `ThePage.test_the_action_holds_no_step_of_its_own`: no code block in the file. A step in prose passes |
| SCO9 | Each step of an adoption is put to the person and waits for their yes, and on the author's own machine the action stops (`adopt.md`) | directive-only | invisible: a conversation |
| WPL1 | `work plan` stops before the first act: no claim, worktree, commit, push, session or question; the fetch is the one change and is said (`plan.md`) | directive-only | record: a claim or a worktree made under a plan. Its words are pinned by nothing, though the review and fleet plans' are |

### skills/repo

Folded: the word list once per machine (`TPL4`); the two visibility slots read
again when the fact changes (`PRO51`); `visibility` in `.atelier-floor.json`
(`AUT3`); `SECURITY.md` and `docs/PERSONAL-DATA.md` seeded only when due
(`RST11`, `RST25`); neither settings file committed (`TLB9`); the bundled variant
verbatim (`PRO9`); "all accepted" is not "clean" (`GRD30`).

| Id | Rule (section) | State | Guard, or where a breach shows |
| --- | --- | --- | --- |
| CRP14 | Keep the two marker lines round the floor block, leave `source=` as written and never add `narrow=` (`create.md`, step 5) | enforced, partial (warns, CI) | `tools/test_stampscan.py` and `tools/test_pins.py`, `FloorCopyReport.test_a_dropped_line_and_a_narrow_declaration_are_still_drift`. A copy with its markers stripped is read only by `pins.py` or `--require-floor-stamp`, which the floor does not pass |
| CRP15 | Tell which board case a repo is in by the on-disk test; a one-file board is never seeded or rebuilt before its entries are item files (*Process: standardise*; the sweep, its worker and adopt prompts) | directive-only | diff: a one-file board replaced by a generated index. `harvestscan` warns on a bulk loss from `docs/ROADMAP.md`; `board.py --rebuild` does not refuse |
| CRP16 | Where a repo has hooks of its own, stop and ask before installing, and say what `core.hooksPath` was (`hook.md`, step 1) | directive-only | invisible: git config and a file outside the tree |

### skills/fleet

Folded: one-at-a-time stops by PID (`CON76`); `ccci wait`, never a hand-made
loop (`REC34`); CI and not a writer's word (`REC13`, `CON46`); the hourly status
(`COM27`); the settled job (`CCF29`); a public record and a private child's pin
(`REC32`); the bar and the borderline row (`REV49`, `REV53`); a brief's writer
and starter (`CCF42`).

| Id | Rule (section) | State | Guard, or where a breach shows |
| --- | --- | --- | --- |
| FSW35 | A commit a hook refuses on content ends the job: never reword, split or re-spell to get past it; stop, finish `BLOCKED`, quote the refusal, and the orchestrator alone releases it (`ground-rules.md`; `sweep.md` step 6d) | directive-only | invisible: a second attempt that passed. The words are pinned in all four prompts (`TheFleetPromptsStopAtAContentRefusal`) |
| FSW36 | Every job reports each hook refusal and what it did, "none" stated, and the sweep and the briefs report carry it per repo | directive-only | record: a result file with no `HOOK REFUSALS:` line. `ccfleet` does not read for one; the prompts' line is pinned |
| FSW37 | Where a read or a run in the atelier checkout is refused, stop that step and finish `BLOCKED` naming the path; never work from memory of the file (`ground-rules.md`) | directive-only | invisible |
| FSW38 | A sweep fixes only `state:done`; it lists the rest, never changes a queued mark, and never adds an allow-marker to quiet a finding (`sweep.md` 6e; `worker-prompt.md` 2a) | directive-only | diff, in a child: a mark or a marker changed by a sweep's commit |
| FSW39 | The report's last line is `Not checked:`, naming every convention no tool reads (`sweep.md` 6e) | directive-only | record: a report without it |
| FSW40 | Pass no `--max` unless the principal names a figure: the config's `max_concurrent` governs (`sweep.md` step 5) | directive-only | invisible: a command line. That the skill shows no figure is pinned |
| FSW41 | Text of the repo's own found inside the old floor block is moved, never deleted, and what would be dropped is reported (`worker-prompt.md` 1; `sweep.md` step 3) | directive-only | diff, in a child: a line lost at a pin bump |
| FSW42 | `fleet plan` starts, claims and asks nothing, and words the one question without putting it (`plan.md`) | directive-only | invisible. The words are pinned (`test_fleet_plan_is_read_only_and_measured`) |
| FSW43 | Its costs are measured and never invented: no measurement says so, and an uncalibrated share is not shown (`plan.md`) | directive-only | record: a figure with no log behind it. `CCF26` holds this for reviews, in code; a sweep's jobs are read by hand |
| FSW44 | A child whose remote cannot be read is `remote-unread`, never its local pin, and the run exits 2 (`pins.md`; `plan.md` step 2) | enforced (blocks, CI test) | `tools/test_pins.py`, `ChildPinAtItsPublishedMainline.test_a_failed_fetch_is_its_own_state_never_the_local_value`, `test_cli_unread_remote_exits_2_with_the_report_printed` |
| FSW45 | `fleet briefs` writes briefs and nothing else, shows its worklist before a writer starts, and asks once where a casual phrase reached it (`briefs.md`) | directive-only | record: what a run started. The first clause's words are pinned |
| FSW46 | A row that clearly fails the bar is sent back under its pointer, with its grounds, for the principal; no later run briefs or ranks it until he rules (`briefs.md`; `brief-prompt.md` 2; `review/plan.md` step 1) | directive-only | record: a brief for an item that carries the line |

### skills/review

Folded: the plan as the one finder and ranker (`PRO49`); its code half
(`CCF24`, `CCF26`); the seal per drain (`CCF41`); the resume and fold rules
`ccfleet` keeps (`CCF12`, `CCF33`, `CCF34`); a review never thinned and no word
of cost to a reviewer (`REV40`, `CCF45`); placeholders for paths (`REV44`); the
verdict words (`REV47`); the limit's arithmetic (`CCF17` to `CCF20`); the
checklist (`REV46`); the re-run lines (`REV26`).

| Id | Rule (section) | State | Guard, or where a breach shows |
| --- | --- | --- | --- |
| RBF3 | The brief's claims stand under a heading that says *claims* or *assumptions*, and the reviewer's checklist command is among its re-run lines (`brief.md`, items 4 and 5) | directive-only | diff: a brief with neither. Instrument: `tools/checklist.py` exits 2 on a brief with no claims (`BriefSections.test_a_brief_with_no_claims_is_an_error`), when someone runs it |
| RDR36 | Un-claiming a pass takes off two claims, the queue's and the board item's own line, and the close checks the boards for one left behind (`run.md`, *Mode 2*, *Close*) | directive-only | record: an item still `[~]` with no pass. `ccopen` names a claim no live session matches, in that repo only |
| RDR37 | Read `models=` on each END line; a pass that names no model of the review tier is off-tier, not trusted, and put to the principal (`run.md`, step 4) | directive-only | record: a verdict counted against its END line. `ccfleet` writes the field (`CCF45`) and does not judge it |
| RDR38 | A refused model stops the pass: never a reviewer without one, never a fork, and a reviewer that finds itself off the tier reviews nothing (`orchestrator-prompt.md`, step 4) | enforced, partial (warns, a drain's own passes) | The END line names the models that ran beside the one asked for (`RKLifecycle.test_the_end_line_names_the_models_the_session_ran`, `DPFixes.test_dp15_the_end_line_carries_the_told_review_model`). `modelguard` refuses an agent with no model where a person has wired it, and exempts a fork |
| RDR39 | A spend target in his words becomes the matching `--limit`; an `OVER` line is reported as it stands; `--limit-fresh` is only for a new grant (`run.md`, *A limit on the spend*) | directive-only | record: the drain's flags against his words |
| RDR40 | A review started by `ccfleet run` or `resume` meets no seal, so the session is bound by the text alone (`run.md`, *What the seal does not gate*) | directive-only | record: a review log with no ranked entry |
| RDR41 | Typed words are recorded in the rulings file before the first pass and never stand in for an approval they do not give (`run.md`, opening) | directive-only | invisible: a private file. The second clause's words are pinned |
| RDR42 | `review plan` claims, seals and starts nothing: a plan is never a seal (`plan.md`) | directive-only | record: a seal with no run. `CCF24` holds the code half; the session's half is text, and its words are pinned |
| RDR43 | The plan shows what each review checks in plain words, its route and why not a cheaper one, and lists the unbriefed, the candidates and the sent back apart, "none" stated (`plan.md`, step 5) | directive-only | invisible: a reply |
| RDR44 | A fold run twice never appends the same text twice: it looks for the heading as a heading line, without its date (`fold-prompt.md`, step 0) | directive-only | diff: a second heading in one brief. No check counts them; the words are pinned |
| RDR45 | After a drain, check how each launched session closed, not only that it ended (`run.md`, *Close*, step 6) | directive-only | record: `ccfleet close` against the report (instrument) |

## The eleven other man pages (instruments/man/)

`MAN` ids are this file's. A promise the instruments' page already carries as an
`INS` row, or a decision record as a `DEC` row, is folded:

- **`ccarchive.1`**: the append-only mirror and its anomalies (`INS38`,
  `INS49`); the field set (`INS40`); `--verify`, the signature and a rollback
  (`INS41`, `INS42`); encryption with no plain text (`INS43`); `--audit`
  (`INS44`); restore's limits (`INS45`); an evicted file (`INS46`); the schedule
  (`INS47`, `INS48`); one run at a time and an unknown option (`INS50`); one bad
  file (`INS51`); the git work tree (`DEC11`); a spare copy of the key (`SCT2`).
- **`cctranscript.1`**: read-only (`INS4`); shapes and counts in a shared record
  (`INS5`); evicted mirrors (`INS23`); the header and its unknowns (`INS24`,
  `INS25`).
- **`ccrepo.1`**: the price table by date (`INS11`), the cross-check (`INS12`),
  context (`INS13`, `INS14`), `--top` (`INS15`), the machine forms (`INS16`),
  billing (`INS17` to `INS21`), the ledger (`INS22`).
- **`ccclose.1`**: `INS26` to `INS32`; answering each prompt and running until
  ready (`SOP10`).
- **`ccopen.1`**: `INS33` to `INS36`; residue and whose it is (`CON37`,
  `CON57`); a busy machine (`CON90`); a cold reviewer never runs it (`REV11`).
- **`cclive.1`** (`INS37`), **`ccgrab.1`** (`INS56` to `INS61`), **`ccmail.1`**
  (`INS52` to `INS55`, `DEC12`, `DEC13`, `DEC17`, `DEC18`), **`ccapple.1`**
  (`INS66`, `DEC16`), **`cclimitwatch.1`** (`INS63`), **`ccci.1`** (`INS62`).

Test names are in the tool's own test file unless one is named.

| Id | Rule (page) | State | Guard, or where a breach shows |
| --- | --- | --- | --- |
| MAN1 | What is captured is an allowlist, and what is left out is listed (`ccarchive`, CAPTURE) | enforced, partial (CI test, blocks the run) | "captureClass allowlists transcripts, subagent metadata, tool-result sidecars and memory; excludes the rest", "listCaptured mirrors the allowlist across a wide tree and skips the WebFetch PDF". Nothing compares the page's lists |
| MAN2 | The signing key is minted owner-only and never while an index exists with no key here (`ccarchive`, SIGNING, TRUST) | enforced (blocks, CI test) | "the signing key is minted mode 0600 (readable only by its owner)", "contract: a missing key while a signed index exists is refused — no key is minted, nothing re-signed (HL3)" |
| MAN3 | Do not roll the key while you keep more than one archive (`ccarchive`, SIGNING) | directive-only | invisible: which archives a person keeps. A test shows the harm ("HD2: with two archives under one key…"); the tool does not refuse |
| MAN4 | A kill at any point of a save leaves an index that verifies (`ccarchive`, SIGNING) | enforced (CI test, blocks the run) | "MC4/HD4: a stop at any rename of a save leaves an index that verifies" stops at each rename in turn |
| MAN5 | A dead run is repaired only from signed journal records, and a record whose signature fails is never used (`ccarchive`, TRUST) | enforced (blocks, CI test) | "contract: a run killed after a mirror lands, before its index entry, is repaired from its intent journal", "contract: a journal record that fails its signature check is never used; the mirror it names is set aside (exit 1)" |
| MAN6 | A stuck lock is cleared only when its holder is proved gone; one from another host is never cleared from here (`ccarchive`, LOCK) | enforced (blocks, CI test) | "contract: --lock-status reports a stuck lock (holder not running) and --clear-lock clears it", "contract: a lock taken on another host cannot be judged from here: reported, and --clear-lock refuses" |
| MAN7 | Restore never writes a copy that fails its recorded hash, `--force` or not (`ccarchive`, RESTORE) | enforced (blocks, CI test) | "contract: restore refuses an archived copy that fails its recorded sha256 and writes nothing (HL7)", which tries it bare, with `--force` and dry |
| MAN8 | `--accept-rollback` clears a rollback and nothing else, and the clear is kept and shown (`ccarchive`, OPTIONS, SIGNING) | enforced (blocks, CI test) | "CB4: --accept-rollback clears nothing but a rollback, and rides with nothing", "CB25: a clear by hand is kept in the local record, across saves and rolls, and --verify says so" |
| MAN9 | Encryption is turned on only after each key has opened a test file; no key is shown, or kept in the archive or a git work tree (`ccarchive`, ENCRYPTION) | enforced (blocks, CI test) | `ccarchive.encryption.test.js`: "setup proves the keys, says where they are and what losing them means, and shows no key", "setup turns nothing on, and changes nothing, unless everything it needs is there" |
| MAN10 | The recipients come from the signed index alone, and a run whose index and local note disagree is refused (`ccarchive`, ENCRYPTION) | enforced (blocks, CI test) | `ccarchive.encryption.test.js`: "RECIPIENTS is for people: editing it changes nothing", "10: plaintext is loud, and a run whose flags or index disagree with the posture is refused" |
| MAN11 | Converting is a preview until `--apply`, and can be stopped and run again with nothing lost (`ccarchive`, ENCRYPTION) | enforced (CI test, blocks the run) | `ccarchive.encryption.test.js`: "8: converting is a preview until --apply, covers every area, and converts back to the same files", "converting can be stopped at any file and run again: nothing is lost, and every stop is an archive that still opens" |
| MAN12 | Keep the spare identity off this machine and off the archive, rehearse a restore with it, and bring every machine up to this version first (`ccarchive`, ENCRYPTION) | directive-only | invisible: where a person keeps a key. The set-up says so once |
| MAN13 | Nothing is written through a symbolic link, and a file name cannot print a line of its own (`ccarchive`, ATOMIC WRITES, EXIT STATUS) | enforced (blocks, CI test) | "contract: a symlink planted at a mirror path is replaced, never written through (HL9)", "contract: a symlinked directory inside the archive is refused and named, not written through", "HD8: a file name cannot print a line of its own in a report" |
| MAN14 | A schedule that fails to install leaves the old one back in place, and says whether it is loaded (`ccarchive`, SCHEDULING) | enforced (CI test, blocks the run) | "HD6: a failed re-install puts the schedule that was there back, and says whether it is loaded", on both platforms |
| MAN15 | The test seams are not set outside a test (`ccarchive`, ENVIRONMENT; the like in `ccopen`, `ccclose`) | directive-only | invisible: a shell's environment |
| MAN16 | Reading a new channel never moves a reference already quoted: a mid-turn message and a notification take their own (`cctranscript`, DESCRIPTION) | enforced (CI test, blocks the run) | "numberTurns: a session's existing you/claude refs are byte-identical whether or not it holds mid-turn messages", "numberTurns: an attachment notification opens no exchange, so every existing ref stays put" |
| MAN17 | Harness text and a peer's message are never shown as the principal's; a shape not known is not claimed, and is counted (`cctranscript`, DESCRIPTION, NOTES) | enforced (CI test, blocks the run) | "isHumanQueuedCommand: a peer cross-session message is never claimed as human", "isHumanQueuedCommand: an unrecognised shape is not guessed at", "CLI: a queued record that becomes no turn is counted by shape, never silent (160/991 TN6, TN12)" |
| MAN18 | A reference a search prints names the same turn when the session is opened with default flags (`cctranscript`, *Searching across sessions*) | enforced (CI test, blocks the run) | "search: a printed N.M ref resolves to the same turn when the session is reopened with default flags" |
| MAN19 | A search says on every run what it did not read or hid: the tool layer, skipped files, `--top`'s cut (`cctranscript`, *Searching across sessions*, NOTES) | enforced (CI test, blocks the run) | "search: tool layers are unsearched by default, counted anyway, and --tools finds them", "search: --top truncates per level and prints what it hid", "search: --json carries hits, refs and a meta block whose zeros all print" |
| MAN20 | The raw-log gate never hides a hit (`cctranscript`, NOTES) | enforced (CI test, blocks the run) | "search --regex: a quote, a whitespace class across a line break, and anchors all hit (CS1)", "search: a literal term with a space finds a slash command and its arguments (CS1, the gate class)", "regexGateSafe: only patterns that cannot match what the raw text hides" |
| MAN21 | A bad argument exits 2 with its reason, and a session that cannot be selected exits 1 (`cctranscript`, EXIT STATUS) | enforced, partial (CI test, blocks the run) | "search: bad arguments exit 2 with the reason, never a silent empty result". No test asserts the exit 1 cases by code |
| MAN22 | A model with no price counts $0 and is flagged; one priced by an older sibling's prefix is flagged (`ccrepo`, COST AND RECONCILIATION) | enforced, partial (CI test, blocks the run) | "a model priced only by prefix fallback is warned about, exact ones are not", "priceEntry separates "no such model" from "no price on that date"". The line that names an unpriced model in the output is asserted by nothing |
| MAN23 | The rollup and price files stay on the machine, never in a repo, and the ledger holds counts and never text (`ccrepo`, ROLLUP LEDGER, FILES) | directive-only | diff: a tracked `ccrepo-rollup.json`, or a text field added to the ledger. No scanner's list names the file and no test reads the ledger for text |
| MAN24 | A usage error exits 2 (`ccrepo`, EXIT STATUS) | directive-only | diff: an exit code changed in `ccrepo`. The code gives 2 for every case. One test drives one of them, a malformed `--context`; it is named "exits 2" and asserts only that the command failed (defect 8) |
| MAN25 | A launched process is never printed whole: its pid, age and first words, with values hidden (`ccclose`, *Launched work finished*) | enforced (CI test, blocks the run) | "check 15 leg 1: a process carrying the session id blocks, printed by pid, age and a few words of argv, never whole" |
| MAN26 | The one command to clear the scratch folder is never given for an unusual folder (`ccclose`, *Scratch folder empty*) | enforced (blocks, CI test) | "check 13 gives no command for an unusual folder" |
| MAN27 | The identifiers block has the same fields on every run; one it cannot derive says "by hand" and why, never a guess (`ccclose`, IDENTIFIERS) | enforced (CI test, blocks the run) | "--identifiers prints only the block, in RECORD order, with every field (the stable field set)", "--identifiers with no transcript marks what it cannot derive by hand and still exits 0" |
| MAN28 | A pin it could not judge reads "no result" and never "current" (`ccclose`, *Atelier pin and floor copy current*) | enforced (CI test, blocks the run) | "check 14: no atelier checkout is "no result" with the reason, never "current"", "check 14: a failed fetch is "no result" with pins.py's own reason, never "current"" |
| MAN29 | A cancelled, skipped, neutral or unknown run is no green floor (`ccclose`, *Floor green at the pushed head*) | enforced (CI test, blocks the run) | "GitHub checks read gh: a green floor passes, cancelled fails, pending warns, an open PR fails", "CL11, CL18: a skipped, neutral or unknown conclusion is no green floor" |
| MAN30 | A delete by a route no refused delete used is listed for the session to answer (`ccclose`, *Workaround-shaped commands*) | enforced, partial (warns, a close) | "a delete by another route after a refused rm is flagged; a retry by rm is not". It lists a refusal routed round. Blind to a script file, a subagent's call and any refused act but a delete (the page says so) |
| MAN31 | A command that lets go of work prints its pid (`ccclose`, *Launched work finished*) | directive-only | invisible: a session's shell. A launch with no pid stays a blocker at the close |
| MAN32 | Run against a repo you do not trust, the board check runs that repo's code as you (`ccclose`, NOTES) | directive-only | invisible: whose repo it is |
| MAN33 | Each workflow is judged alone on its newest finished run, and a cancelled one is looked past and said (`ccopen`, *Published CI*) | enforced (CI test, blocks the run) | "ci: a cancelled head over a red is still red: a cancelled run is not a pass", "ci: each workflow is judged on its own, and a red in one makes the read red while the green one is still listed" |
| MAN34 | The machine is quiet only when both the 5- and 15-minute averages are under the threshold and memory is free (`ccopen`, *Machine load*) | enforced (CI test, blocks the run) | "load: quiet needs BOTH the 5- and 15-minute averages under the threshold…", "machine (490/120): low free memory holds a start though the load is fine, and the line says so" |
| MAN35 | A parked item is put again only when it, or an item it cites, has changed since (`ccopen`, *Waiting on the principal*) | enforced, partial (CI test, blocks the run) | "waiting: a parked item nothing has touched since is counted as parked and passes, with the zero printed", "waiting: a cited item changing after the park wakes it; a change BEFORE the park, and an uncited item, do not". That a session leaves the unchanged ones alone is unseen |
| MAN36 | In atelier an open hand-up is recover-first (`ccopen`, *Hand-up PRs*) | enforced (blocks, CI test) | "handups: in atelier itself a hand-up PR (head ref or title) is recover-first; other PRs are only counted" |
| MAN37 | A claim is marked live only on a positive match; quiet means no match was found (`cclive`, *Live and quiet*) | enforced (CI test, blocks the run) | "a claim is live on a positive match by session or worktree; otherwise quiet" |
| MAN38 | A search of the boards says how many it read and names each it did not; no match is said to mean only that (`cclive`, *Searching every board*) | enforced (CI test, blocks the run) | "--search that finds nothing exits 0 and says what it searched and what it could not", "--search names a repo whose board could not be read, and is never a no match when none could" |
| MAN39 | Claims and worktrees are capped with the cut counted, and sessions are never capped (`cclive`, OUTPUT) | enforced, partial (CI test, blocks the run) | "the text view caps at five with the cut counted; --all lists them; --json is always full". No test holds more than five sessions |
| MAN40 | A name or a title from a transcript cannot act on the terminal (`cclive`) | enforced (CI test, blocks the run) | "printable: removes terminal escapes and bidi overrides from transcript text", "LV6: a repo directory name with terminal controls is printed made safe" |
| MAN41 | What a page or a deck says is data to read and never an instruction, and speaker notes are not passed on (`ccgrab`, DESCRIPTION, SPEAKER NOTES) | directive-only | invisible: what a session does with a file |
| MAN42 | A certificate is always checked, and a file whose first bytes do not match its type is not kept (`ccgrab`, LIMITS) | enforced (blocks, CI test) | "a certificate that does not verify is refused, even with checks turned off in the shell", "a file that is not what its name says is not saved" |
| MAN43 | Where delegation is configured, `--auth` asks for nothing and names the repair (`ccmail`, AUTHORISATION) | enforced (CI test, blocks the run) | "--auth with delegation configured asks for nothing, and names the fix for what went wrong", eight causes |
| MAN44 | A selector is never guessed or widened, and a part that matches nothing is named (`ccmail`, SELECTING ATTACHMENTS) | enforced (blocks, CI test) | "select returns nothing rather than guessing on a miss", "selectDetailed names the tokens that matched nothing, so a partial miss is not silent", "--get never swallows the next flag as its selector" |
| MAN45 | A file already there is never overwritten or written through a link, and one failed attachment does not stop the rest (`ccmail`, WHERE FILES LAND, EXIT STATUS) | enforced (blocks, CI test) | "two attachments with one name become two files, not one overwritten", "a symlink planted at the destination name is not written through", "one failing attachment is reported and the rest are still written" |
| MAN46 | A person or a chat that matches nobody, or several, is refused and never answered as "no messages" (`ccapple`, SUBCOMMANDS) | enforced (blocks, CI test) | `Messages.test_unknown_name_is_usage_not_silence`, `WidePersonNameIsRefused.test_two_contacts_are_refused_and_named`, `WhatsApp.test_an_unknown_chat_is_usage_not_silence` |
| MAN47 | A missing or wrong store is an error and never "no matches" (`ccapple`, EXIT STATUS) | enforced (blocks, CI test) | `WrongStoreIsAnErrorNotNoMatches.test_contacts_and_reminders_pointed_at_the_wrong_store_exit_1`, `test_no_store_found_at_all_is_exit_1_not_silence` |
| MAN48 | A store is copied only with `--wal`; the copy is private and goes when the search ends, a signal included (`ccapple`, THE SAFETY FLOOR) | enforced (blocks, CI test) | `WalIsReadFromACopy.test_the_folder_is_private_and_goes_when_the_search_is_ended_by_a_signal`, `test_a_killed_searchs_copy_is_cleared_by_the_next_and_a_live_ones_is_not` |
| MAN49 | A body it cannot decode is said to be so, and a place is shown only when asked for (`ccapple`, SUBCOMMANDS) | enforced (CI test, blocks the run) | `NoteBody.test_not_decodable_is_none_never_a_guess`, `Photos.test_where_a_photo_was_taken_is_shown_only_when_asked` |
| MAN50 | Printed text cannot act on the terminal or pass for a second result (`ccapple`, THE SAFETY FLOOR) | enforced (CI test, blocks the run) | `ColdPassRepairs.test_ax3_text_output_is_one_line_a_value_and_holds_no_control` |
| MAN51 | Keep what a search prints out of any repo, document or message shared with others (`ccapple`, THE SAFETY FLOOR) | directive-only | diff where it reaches a commit: `leakscan` reads the shapes of an address or a number, not a message. Elsewhere invisible |
| MAN52 | Sending, creating, editing and controlling a home are absent, and each needs the operator's explicit approval and another design (`ccapple`, NOTES) | directive-only | diff: a subcommand that writes. The read-only open would refuse a store write (`DEC16`); a scripted app call is watched by nothing |
| MAN53 | The budget is back only on an exit of 0, a last line of OK and no limit wording; anything else waits (`cclimitwatch`, *Each check*) | enforced (blocks, CI test) | `Check.test_probe_exit_zero_with_limit_words_is_refused`, `test_probe_judges_the_last_stdout_line`, `test_probe_refused_waits_and_relays_nothing` |
| MAN54 | One watcher holds a state directory; a stale stop file ends nothing; a silent relay is tried three times at most (`cclimitwatch`, COMMANDS) | enforced (blocks, CI test) | `Loop.test_one_checker_per_state_dir`, `test_a_stale_stop_file_does_not_end_a_new_watch`; `Check.test_a_relay_that_never_reports_is_retried_then_given_up` |
| MAN55 | Start the watcher from your own terminal, not inside a session (`cclimitwatch`, NOTES) | directive-only | invisible: a process's parent. `ccclose` would name it as launched work |
| MAN56 | Only the newest run of a workflow counts, and an all-done answer is confirmed by one more poll (`ccci`, *What counts*) | enforced (CI test, blocks the run) | `Verdicts.test_a_rerun_supersedes_the_run_it_redid`, `Waiting.test_completed_runs_need_a_confirming_poll` |
| MAN57 | The page names every exit code (`ccci`, EXIT STATUS) | enforced, partial (CI test, blocks the run) | `Manual.test_the_man_page_names_every_exit_code` reads five codes typed in the test, not the tool's own |
| MAN58 | Run `ccci wait` in the foreground, with a command limit longer than `--timeout` (`ccci`, NOTES) | directive-only | invisible: a harness setting |

## instruments/browser-fetch/README.md

Folded: the ladder and when to step down it, and the credential boundary, which
the page itself says are `REACH.md`'s; pinned dependencies and a runtime that is
never committed (`DEC9`, `PRI8`); why it is an instrument (`DEC7`, `DEC8`).

`instruments/browser-fetch/test_server.py` needs the tool's own environment, and
no CI job builds it, so its eleven tests run only when a person runs them. The
rows below take their state from the refusal in `server.py`, not from the tests.

| Id | Rule (section) | State | Guard, or where a breach shows |
| --- | --- | --- | --- |
| BRF1 | An engine or a rung that is not listed is refused, and an unreachable port gives that rung's own error (*Two tools*, *Rung 4 vs rung 5*) | enforced, partial (blocks at the call) | `server.py`, `browser_fetch` and `browser_fetch_persistent` raise before a browser starts. A later edit that drops the check is seen by no CI job |
| BRF2 | Output is cut at 80,000 characters and says so (the opening) | enforced, partial (blocks at the call) | `server.py`, `_format_result`. As `BRF1` |
| BRF3 | The agent never falls back to the everyday profile on its own: rung 5 is the operator's deliberate choice (*Rung 5*) | directive-only | invisible: a tool call's `rung`. The default is 4, and the refusal text says it again |
| BRF4 | A debug port is never exposed on a network interface (*Setup*) | directive-only | invisible: how the operator starts Chrome. The tool itself dials the loopback address only |

## The design notes (instruments/*.design.md)

All six were read in full. A design note is mostly reasons, options weighed and
measurements, which are not rules. What it states as standing nearly always has a
row already, under the tool's page: `cclive` writes nothing (`INS4`) and the
word `--search` (`INS7`); `ccopen` never a hook (`INS33`) and read-only
(`INS36`); a helper required and not copied (`INS2`); `ccrepo`'s oracle, context
and machine forms (`INS12`, `INS13`, `INS16`); the search's layers and gate
(`MAN19`, `MAN20`); encryption (`INS43`, `MAN9` to `MAN11`); `ccclose`'s
states, legs and attribution (`INS26` to `INS32`, `MAN25` to `MAN30`); old asks
left alone (`COM26`); the census figures' one home (`EVI9`).

| Id | Rule (note) | State | Guard, or where a breach shows |
| --- | --- | --- | --- |
| DSN1 | *Live* means one bound in both tools, imported from `ccclose` and never typed again (`cclive` §5, §10) | enforced (CI test, blocks the run) | `cclive.test.js`, "--fresh widens what counts as live, and the default is ccclose's bound" |
| DSN2 | A claim is read at the newest of the default branch and its remote copy, never from the working tree (`cclive` §5) | enforced (CI test, blocks the run) | `cclive.test.js`, "claims are read at the newest of main and origin/main, not the working tree" |
| DSN3 | A record logged more than once is counted once, at its fullest (`ccrepo` §4) | enforced (CI test, blocks the run) | `ccrepo.test.js`, "keepRicher keeps the richest record per key; ordinary streams unaffected" |
| DSN4 | The price table holds published list prices, never a figure fitted to `ccusage`, so that the cross-check stays independent (`ccrepo`, *Status*) | directive-only | diff, judgement: where a new price came from |
| DSN5 | Logs are decoded as UTF-8, never as latin1, however much faster that is (`cctranscript.search` §6) | enforced (CI test, blocks the run) | `cctranscript.test.js`, "search: a macronised term survives the round trip, and is not confused with the bare vowel" |
| DSN6 | A file the gate rules out is never parsed (`cctranscript.search` §10, step 4) | enforced (CI test, blocks the run) | `cctranscript.test.js`, "search: the whole-file gate is the cost control — a swept file that misses is never parsed" counts the files parsed |
| DSN7 | A file's time may skip it under `--since` and never decides a hit; `--until` skips no file (`cctranscript.search` §9) | enforced (CI test, blocks the run) | `cctranscript.test.js`, "search: --since/--until filter on each turn's own timestamp, not the file mtime", "search: --since skips a file whose last activity precedes the window, and counts the skip". The first searches a session that ends after the `--until` bound, and finds its earlier turn |
| DSN8 | Our code reads age files and never makes one: `age` makes them all (`ccarchive.encryption` §5, §15) | directive-only | diff: a cipher call in `ccage.js` that encrypts. Measured: none today |
| DSN9 | The opt-out from encryption is a flag and never an environment variable (`ccarchive.encryption` §10) | directive-only | diff: a new variable the tool reads. A test makes the page name every `CCARCHIVE_` variable, so one would show there |
| DSN10 | A withdrawn check's number is retired and never given to another check (`ccclose` §7, check 16) | directive-only | diff: a new check 16. Every record that quotes a number would then mislead |
| DSN11 | `ccclose --json` only ever gains fields (`ccclose` §10; its page, OPTIONS) | directive-only | diff: a field removed or renamed. Tests read the fields they use, not the set against an earlier one |

## The rows slice 9 left for a later slice

| Id | Was | Now | Evidence |
| --- | --- | --- | --- |
| RDR11, RDR12 | directive-only, invisible | enforced, partial | In the table of slice 7's changed grades, above |
| TPL7 | enforced, partial (blocks, CI test) | enforced, partial: unchanged, with more behind it | `tools/test_templates.py`, `WorkflowLeastPrivilegeTest`: every workflow template and every workflow of atelier's own must open with `contents: read`. The two CI templates that lacked it have it. Still unread: a wider grant on one job, and a child's copy after it is edited |
| RST34 | enforced, partial (blocks, CI test), 2 of 10 pages | enforced, partial: unchanged, 10 of 12 pages | Slice 9 said nine and named `ccmail` as unheld. `ccmail.test.js` holds it: "drift guard: every flag --help prints is in the SYNOPSIS and has its own OPTIONS entry". `cclive` and `ccopen` are held by no test; both were compared by script for this row and miss no flag |

## Counts

| Area | Rules | Enforced (partial) | blocks | warns | Directive-only | diff | record | invisible | Accepted |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| skills/, the six routers | 7 | 5 (1) | 5 | 0 | 2 | 0 | 0 | 2 | 0 |
| skills/session and work | 8 | 3 (3) | 3 | 0 | 5 | 0 | 2 | 3 | 0 |
| skills/repo | 3 | 1 (1) | 0 | 1 | 2 | 1 | 0 | 1 | 0 |
| skills/fleet | 12 | 1 (0) | 1 | 0 | 11 | 2 | 5 | 4 | 0 |
| skills/review | 11 | 1 (1) | 0 | 1 | 10 | 2 | 6 | 2 | 0 |
| eleven man pages | 58 | 46 (7) | 45 | 1 | 12 | 4 | 0 | 8 | 0 |
| browser-fetch/README.md | 4 | 2 (2) | 2 | 0 | 2 | 0 | 0 | 2 | 0 |
| design notes | 11 | 6 (0) | 6 | 0 | 5 | 5 | 0 | 0 | 0 |
| **Slice 10** | **114** | **65 (15)** | 62 | 3 | 49 | 14 | 13 | 22 | 0 |

The running total:

| | Rules | Enforced (partial) | blocks | warns | Directive-only | diff | record | invisible | Accepted |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| As slice 9 left it | 1,003 | 365 (187) | 311 | 54 | 625 | 217 | 129 | 279 | 13 |
| Slice 7 rows that changed state | 0 | +7 (+7) | +6 | +1 | -7 | 0 | -1 | -6 | 0 |
| Slice 10 | +114 | +65 (+15) | +62 | +3 | +49 | +14 | +13 | +22 | 0 |
| **Running total** | **1,117** | **437 (209)** | **379** | **58** | **667** | **231** | **141** | **295** | **13** |

`EVI24` and `CON21` are still one rule counted twice, so 1,116 are distinct.

## The summary, brought up to date

| Reading | Rules | Enforced | Share | At slice 9 |
| --- | --- | --- | --- | --- |
| Everything counted | 1,117 | 437 | 39.1% | 36.4% |
| Doctrine alone, without tools describing themselves (`FLR`, `CHK`, `TRM`, `INS`, `CCF`, `MAN`, `BRF`, `DSN`) | 835 | 189 | 22.6% | 21.5% |
| The skills: slice 7's 92 rows and the 41 here | 133 | 51 | 38.3% | not given |

- **The tools keep their promises under test; the sessions that use them mostly
  do not.** Of the man pages' rows, 46 of 58 have a check. Of the 41 new rules in
  the skills, 11 do, and 5 of those are about how the skill files are laid out.
- **Pinned words are the skills' usual guard.** Since slice 7 the prompts gained
  dozens of tests that a sentence is still there. They stop a rule being lost in
  an edit, and none of them sees a session break it.
- **The seal is the one large gain.** Four of the seven rows that changed state
  (`RDR11`, `RDR12`, `RDR13`, `RDR22`) did so because the queue's contract now has
  a small working copy that tests drive.

## Top five guard candidates

Ranked by what a first run on the live tree would find against what it costs:

1. **The onramp's list of commands is the plugin's.** `test_subject_skills.py`
   holds the routers and both manifests to the action files, and not
   `skills/session/onramp.md`. First run: 3 findings.
2. **A tool path in a prompt carries the checkout it lives in.** Every
   `tools/<name>.py` in a `*-prompt.md` starts with `{ATELIER}/`. First run: 1
   finding.
3. **A variable a prompt names is one the harness sets.** A test over the
   `$CLAUDE_` names in `skills/`. First run: 1 finding.
4. **`ccrepo`'s usage errors are asserted by code** (`MAN24`). One table in a suite
   that exists. Expected first run: clean.
5. **`board.py --rebuild` refuses to replace a hand-kept board** (`CRP15`). It has
   the generated banner to look for. Expected first run in atelier: clean.

**Not diff-visible.** `FSW35`, a refused commit reworded until it passes, is the
costliest of the unguarded rows: the second attempt succeeds and leaves nothing.

## Defects found, not fixed here

Filed as one board item, `115/590`. In short:

1. `ccarchive.1` says encryption is not yet built, and a test requires it to.
2. `cctranscript.1` says the archive leaves out a file the archive keeps.
3. The brief-writer's prompt names a session variable the harness does not set,
   so a brief may not record who wrote it.
4. The worker prompt runs `tools/pins.py`, which a child repo does not have.
5. `fleet/plan.md` says no instrument reads the weekly meter; `ccfleet meter` does.
6. The onramp's list of commands leaves out three.
7. Two action files describe their tool as narrower than it is.
8. `ccrepo.1`'s exit codes leave out one refusal, and the test named for the code
   does not assert it.
9. Two design notes contradict the tools they describe.
10. `ccapple.1` gives an older Python floor than the instruments' page.

None of them settles a choice of the principal's.

## Doubts and unverified points

- **Ten rows drawn at random were re-read against the code, and one was wrong.**
  `FSW27` said nothing reads the rest of the never-list, and `harvestscan` reads
  one item of it. So every row was re-read: the 114 new ones and the seven
  changed. Four more needed correcting. Three changed grade: `MAN22` is partial,
  `MAN24` is directive-only (the test's title says the code and its body does
  not), and `DSN7` was graded too low. One was a miscount (`MAN43`).
- **Slice 5 graded two pinned instructions as *enforced, partial*** (`SOP3` and,
  in part, `SOP2`) where method 3 here would say *directive-only*. They stand:
  slice 5 has not been re-swept, and one bar for the whole census is a re-sweep's
  to set.
- **Slice 7's statement about hooks was wrong when it was written**, not
  overtaken: the test it cites already showed the user's hooks reaching a worker.
- **`FSW27` and `RDR38` rest on one machine's settings** for the hooks they name,
  as `AUT17` does.
- **The seal's rows rest on the reference queue.** Whether an adopter's own queue
  keeps the contract is read by nothing here.
- **Grain is a judgement.** `ccarchive`'s page and `ccclose`'s could carry twice
  their rows. A finer count would raise the total and the enforced share together.
- **The help texts of `cclive`, `ccmail`, `ccopen` and `ccgrab` were read by
  running each with `--help` only.**

## Remaining

- **Slices 4, 5, 6 and 8 have not been re-swept**, nor slice 7's decision records
  and manifests beyond what is said above.
- **Never read by any slice**: the scanners' module docstrings, with the three
  that are the tool's only manual (`signscan`, `signfleet`, `floorfleet`); and
  `ADOPT.md` at the root, which was written after slice 6 read the root files and
  carries rules of its own.
