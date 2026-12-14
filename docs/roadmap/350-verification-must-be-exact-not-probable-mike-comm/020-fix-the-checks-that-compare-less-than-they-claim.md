- [~] (claimed 2026-12-14-1053, wt: atelier-qr-4817-leakscan) 🔎 **Fix the checks that compare less than they say they do** `[M][tools]`. Found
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
