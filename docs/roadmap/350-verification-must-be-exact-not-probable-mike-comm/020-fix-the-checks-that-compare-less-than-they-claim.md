- [~] (claimed 2026-12-14-1243, wt: atelier-qr-4817-closechecks) 🔎 **Fix the checks that compare less than they say they do** `[M][tools]`. Found
      2026-12-14 by the sweep in [`010`](010-decide-the-rule-then-sweep-for-discounted-checks.md)
      (queue run 4817868d), which holds each one with its file and line, what could go wrong
      and how likely. In the order worth fixing:
      1. `leakscan` accepts a binary on a 16-character prefix of its digest. The full digest
         costs nothing: list and compare all 64, and keep reading old short entries only with
         a warning and an end date, since children hold some.
      2. The floor workflow reads the signature trust list at a pin that may be 7 characters,
         where a tag of the same name wins. Resolve it as a commit and refuse an ambiguous one.
      3. `pdlistscan` skips a tracked file over 4 MiB and then says everything was checked. It
         starts blocking on 2027-03-08.
      4. The fleet sweep and plan judge CI from the last three runs of a repo. `ccci` already
         reads every run at one commit: use it.
      5. `ccarchive` counts a live file as unchanged from its time alone. Say so on the line
         it prints.
      6. `ccclose` skips a board file over 1 MiB in silence, and both it and `ccopen` stop at
         100 open pull requests without saying the list was cut.
      7. `allowmarker`'s census skips a file over 3 MB in silence.
      Left alone, with the reason in `010`: ids matched on 8 characters (a board claim
      carries no more), and cut digests used only as file names.
      🔧 **Items 1, 2, 3, 4, 5 and 7 applied, 2026-12-14 UTC (queue run qr-4817, worker
      qr-4817-leakscan).** Not yet landed or closed; the orchestrator closes the item. Item 6 (`ccclose`
      and `ccopen`) is left for the worker that owns those files. Each change has a test that fails without
      it and a control that the neighbouring good case still passes; each scanner was run over this repo
      before and after.
      - **1, `leakscan`:** the whole 64-character digest is listed (`--binary-entries`, findings) and
        compared. A short entry (16 to 63) is read before **2027-03-15** with a warning per line that
        prints the whole digest; from that date it accepts nothing (`binary-changed`). The date is this
        run's choice, labelled so on the constant, the README and the CHANGELOG. Nothing red today: the
        repo's own scan exits 0 before and after with the same findings. `SHORT_DIGEST_UNTIL` is named in
        `test_floor.py`'s list of dated constants that are not a whole check's warning period. 🚩 The cost
        the item called "nothing": each 64-character line is one report-only `secretscan` advisory
        (`low-variety-entropy`, exit 0, reproduced). That is why the old printed form was 16; a child that
        relists its binaries will see them. Left for the principal to rule on whether `secretscan` should
        pass a digest at the start of a `.leakscanbinaries` line; not changed here.
      - **2, floor workflow:** the pin is resolved as a commit (`rev-parse --disambiguate`, commits only,
        exactly one), a tag, branch or `origin/` branch named like it is refused, and the list is read at the
        full id. Tested by running the step's real shell against a scratch atelier: 7, 8, 12 and 40
        characters all still resolve; the tag, branch and ambiguous cases fail the step; a pin that predates
        signing, an unknown pin and no pin still warn and skip. The ambiguous case uses a `git` shim that
        reports two commits, because two commits cannot share seven characters by chance. Probed against a
        clone of this repo: old and new steps agree for 7, 12 and 40.
      - **3, `pdlistscan`:** named, not read. A file over 4 MiB is reported by count and name (text and
        JSON `not_read`), and the clean line stops claiming every place was checked when one went unread.
        Judged unsafe to read: the guard blocks, runs on every commit and reads whatever a repo tracks.
        Before and after on this repo: identical output, exit 0, no file over the cap.
      - **4, fleet skills:** `sweep.md` step 1 and `plan.md` step 3 use `ccci wait --json --timeout 1
        --grace 5 origin/<branch>`, a single reading of every run at the published head (checked live
        against this repo's remote: exit 124 with the one run listed). `tools/test_subject_skills.py` pinned
        none of the old wording; a new test pins the new.
      - **5, `ccarchive`:** the summary line reads `N unchanged by modification time (not content; --audit
        compares the bytes)`; the man page said the audit finds it, and now says the line's count is by
        time (`mandoc -T lint -W style` clean). A test edits a file, keeps its time, and shows the run
        counting it unchanged while `--audit` reports it `REWRITTEN`.
      - **7, `allowmarker --census`:** the last line always says how many files were not read (over 3 MB or
        unreadable) and names them, `0` printed when none.
      - **Left:** number 6, in `ccclose` and `ccopen`.
      🔧 **Item 6 applied, 2026-12-14 UTC (queue run qr-4817, worker qr-4817-closechecks).** Not yet
      landed or closed; the orchestrator closes the item.
      - **Open pull requests:** one reader, `openPrs` in `ccclose`, which `ccopen` loads. It asks for
        1001, so a list of 1000 or fewer is known to be whole; `gh` pages it. Past 1000 both say the list was cut
        and at how many, and `--json` carries `listed` and `listCut`. The identifiers block says it too.
      - **Board files:** `ccclose` names each one it did not read for claims (over 1 MiB, unreadable, a
        folder it could not list, or past the first 5000), with the reason, in the line and under `unread`
        and `unreadTotal`.
      - **Verdicts:** a check that found nothing in a part-read list was a pass and is now ⚠️, since it
        does not prove there is nothing. A fail stays a fail, and a list read whole reads as before.
      - **Left:** nothing in number 6. Whether another read in either tool has a silent cap was not swept.

      - The bar, for 1 and 2 (their pass is `160/2150`). For 3, 4, 5 and 7 no pass is owed:
        each changes what a line says, not what passes.

      Commitment: every child's leak gate and its signature check rest on these two
      comparisons.

      Worst failure: a changed binary is accepted, or a trust list is read at a commit other
      than the pinned one, and both print green.

      Why the floor misses it: both fire only on a digest or a pin shape that no child holds
      today, so ordinary runs never reach the new code.
