- [~] (claimed 2026-12-14-1027, wt: atelier-qr-4817-econ) 🎯 **Decide whether this becomes a rule, and where it lives — then sweep
      the house for checks that discount their own primitive.** Two halves, and
      as with `330` the second is what earns the item.
  - [ ] **Where it lives.** It is not a safety floor — nothing catches fire the
        moment a check is weakened, and the floor is already long. It reads as a
        **how we build** rule, so `PRINCIPLES.md` or the conventions surface,
        stated tightly enough to be checkable by a reader:
        **use the full strength of the primitive you chose; never compare a
        truncation of it. Where a failure would be irreversible, verification is
        exact, and any residual that cannot be removed is printed in the output
        rather than reasoned about privately.**
  - [ ] **Then sweep for the pattern, which is broader than hashes.** It is any
        check that is weaker than it presents itself as being. Worth looking for:
    - [ ] a digest compared at reduced width — `cut -c1-N`, `[:8]`, `head -c`,
          short git SHAs used as identity rather than as display
    - [ ] a comparison that samples where it claims to cover — `head`, `| head -n`,
          a `find … | shuf`, "spot check" phrasing in a report
    - [ ] a report whose **verdict** is computed from an abbreviated value it also
          prints, which is the exact shape of the docker-heap defect
    - [ ] size-or-mtime equality standing in for content equality without saying
          so — the cheap check is often right and the claim must still match it
  - [ ] ⚠️ **Do not turn this into a scanner reflexively.** `grep -rn 'cut -c1-'`
        would fire on every legitimate abbreviation-for-display in the estate, and
        the house already carries a lesson about guards that produce more noise
        than signal. **Decide the rule first; decide whether it is mechanically
        checkable second, and separately.**
        🔎 If it *is* made mechanical, the discriminating question is not "is this
        truncated" but **"does a truncated value reach a comparison"** — which is
        a dataflow question, not a grep. That is probably beyond a line-based
        scanner and is a reason to leave it to review rather than to a tool.
  - [ ] 🔑 **Carry the provenance, because it is the strongest part of the case.**
        The docker-heap defect was found by the *owner* reading a report and
        asking why the hashes looked short. The agent had already shipped the
        fix and volunteered the flaw — and then undercut both by defending the
        window with a probability. **A rule written from that story lands better
        than one written from first principles**, and it also records the
        practice he explicitly asked to see continued: find the defect, say so,
        fix it, and re-run everything the defective version touched.
  - 2026-12-14 (worker qr-4817-econ): **the rule is in `docs/method/PRINCIPLES.md`
    §5, *Compare in full***, beside the SHA-2 rule, with a pointer each from
    `EVIDENCE.md` §14 and `DATA-PROTECTION.md`. No scanner: by this item's own
    reasoning it takes a reader. This item says the owner found the defect; the
    section README says the agent did. The rule claims neither.
    **The sweep** covered `tools/`, `instruments/`, `.githooks/`, `skills/` and
    `.github/`, tests left out: every match for a cut digest or id, `head`, a
    result limit, and size or time used as a test. Nothing in code was changed.
    Read, not run, except where it says *reproduced*. Most worth fixing first:
    1. `tools/leakscan.py:1362` (minimum at `:1283`, same test at `:1406`,
       printed at `:3120` and `:3122`): a binary is accepted when its SHA-256
       starts with the listed digest, which may be 16 characters, and 16 is all
       the tool prints to copy. *Reproduced.* A different file sharing them
       would pass into a public repo. Practically impossible by accident and
       2^64 work on purpose, but it is this item's exact shape and the full
       digest is free.
    2. `instruments/ccarchive:195`, used at `:2613`, printed at `:2820`: a live
       file whose time is not newer than its copy is counted "unchanged" with no
       content read. An edit that kept or lowered the time is not archived, and
       is lost if the live file is later pruned. Unlikely. The man page says so
       and `--audit` finds it; the run's own line does not say it.
    3. `.github/workflows/floor.yml:156` and `:160`: the signature trust list is
       read at a pin that may be 7 characters (`skills/repo/create.md:145`
       stamps a short one). A tag in atelier named like the pin wins over the
       commit (*reproduced* in a scratch clone), so the wrong trust list would
       be used; an ambiguous prefix would skip the check and blame an old pin.
       Rare by accident, needs push access on purpose; the step only warns today.
    4. `tools/pdlistscan.py:198`: a tracked file over 4 MiB is not read
       (*reproduced*) and nothing says so, under a line reading "every listed
       place and marker checked". Unlikely; the failure is a publication.
    5. `skills/fleet/sweep.md:84` and `skills/fleet/plan.md:60`: CI at a repo's
       head is judged from `gh run list -L 3`. A red run falls outside the three
       where a repo has several workflows or busy branches. The likeliest here,
       and recoverable.
    6. `instruments/ccclose:1251`: a board file over 1 MiB is skipped silently,
       and the line can then say none of this session's claims is live.
       Unlikely, recoverable.
    7. `instruments/ccclose:1123` and `:3160`, `instruments/ccopen:319`: open
       PRs are read to 100, and a full page is not reported as cut. Unlikely,
       recoverable. `ccclose:1539` (50) and `instruments/ccci:40` (100) do the
       same for the CI runs at one commit, where reaching the limit is remoter.
    8. Session ids matched on 8 characters: `instruments/cclive:356` and `:711`,
       `instruments/ccclose:1248`, `instruments/ccopen:372`. Another session's
       claim could read as live or as this one's. Very unlikely, recoverable;
       board claims carry only those 8, so the fix starts with the claim.
    9. `tools/pins.py:607`: two pins are "the same" if one starts with the other.
       Very unlikely, report only.
    10. Cut digests used as file names: `instruments/ccfleet:4266` (8) and
        `:4697` (12), `instruments/ccarchive:1158` (16). Two keys that collide
        would share a file. Very unlikely; a longer name is free.
    11. `tools/allowmarker.py:1063`: the marker census skips files over 3 MB
        without saying so. A count, not a verdict.
    **Read and cleared**, because the output or the man page names the cheaper
    check: `ccarchive`'s size-and-time test of its own mirrors (`--verify` is the
    exact one), `ccrepo`'s cache, and the line cap in `datescan`, `spellscan`,
    `wrapscan` and `stampscan`. Every other cut value is display.
    **Left:** filing the ones worth a fix. The child repos were not swept.
  - ✅ **Closed 2026-12-14 (queue run 4817868d).** The rule is in doctrine and the sweep
    has run; its hits are filed as [`020`](020-fix-the-checks-that-compare-less-than-they-claim.md).
    The review bar, for the rule (its pass is `160/2110`):
    - **Commitment:** every check that authorises a deletion, an overwrite or a publication
      is judged by this paragraph, here and in the child repos.
    - **Worst failure:** a check is trusted as exact when it is not, or the rule reads as so
      strict that it is ignored.
    - **Why the floor misses it:** no scanner reads it, and a weak check prints the same
      tick as an exact one.
