- [x] **A scanner's verdict has two states and needs three — "found,
      and all properly accepted" reads as "found nothing".** (Mike,
      2026-08-09, stating the model the guards are meant to follow: find
      everything · report them all · subtract the ones that are
      well-reasoned and fully recorded · then give an honest final verdict.)
      The first three steps are built and good — `GUARDS.md` § *Fail noisy,
      then subtract*, leakscan's find-first-subtract-second order, and the
      2026-08-06 tally work. **The fourth is not.**
      [`render_human`](../../../tools/leakscan.py) branches on `not findings`
      alone, so it prints `✓ leakscan clean` in two materially different
      situations: nothing was found, and things were found but every one
      was forgiven. Measured this session, and it is not a corner case —
      atelier's own live run subtracts **35 findings by allow-marker plus
      7 files by glob** and still headlines `clean`; a permanently-private
      repo scanned with `*` prints `✓ leakscan clean (structural + local)`
      with **99 files never opened**. The `suppressed:` line underneath
      carries the numbers honestly; the *verdict word above it* does not,
      and the verdict is what a tired session and a CI log actually read.
      **Fix shape:** a third headline for the all-accepted state (the
      floor board's own `✅ enforced` / `advisory` / `👁️ warn-only` split,
      applied one level down at the scanner's own verdict). **Exit codes do
      not move** — 0 for both clean and all-accepted, 1 for live findings —
      so no CI behaviour changes and the blast radius is text plus one
      JSON field. **Keep `clean` in `--json` and add beside it** rather
      than redefining it; consumers read that key today.
      Same class as G3: it touches every scanner and every adopting tree,
      so it lands on its own rather than riding a C5 build. Whether the
      third state also belongs in the sibling scanners is the same
      question, one item.
      **No decision owed: build it (2026-11-24, session b95c0d98).** Put to
      him as a yes/no in the first oldest-asks round; he answered, verbatim,
      *"Your question does not follow doctrine rules for asking questions"*.
      Re-read against `COMMUNICATION.md` § *Asking for a ruling*: the first
      rule is to establish there is a decision, and there was none. His own
      model, stated on this item 2026-08-09 (*find everything · report them
      all · subtract … · then give an honest final verdict*), already settles
      it: a headline that says "clean" over excused findings is not an honest
      verdict. So this is work owed, the fix shape above, not an ask; the 🎯
      comes off. Today's measure: atelier's leakscan run subtracts 98
      findings by allow-marker and 7 files by glob and still prints `clean`.
      **Leakscan slice built (2026-11-27-1052, session 9c5fa72c worker).** Three
      verdicts, two exit codes. `report.verdict(blocking, accepted)` and
      `report.accepted_head(name, detail)` are the shared home; leakscan's
      `render_human` prints `✓ leakscan all accepted — nothing live; excused, not
      absent: <n> by allow-marker, <m> file(s) by .leakscanignore, …` when nothing
      blocks and `Tally.accepted_total` (markers + ignored files + manifest
      binaries) is above zero, and the old `✓ leakscan clean` only when nothing was
      excused. `--json` gains `"verdict"` (`clean` | `accepted` | `blocked`) and
      `"accepted"` (the count) beside `clean`, which keeps its meaning. Rules turned
      off (advisory) and coverage gaps (untracked, pruned) do not make a run
      accepted: they already have their own lines. Exit codes untouched. Tests:
      `test_leakscan.ThreeStateVerdict` plus the Tally render cases, and
      `test_report.test_the_three_state_verdict`; documented in `tools/README.md`
      § *Three verdicts, two exit codes*. No other scanner's output changed.
      Review: not warranted — an output-shape change to an already-reviewed tool
      its tests cover; a live finding classifies `blocked` before `accepted` is
      considered (pinned), the findings list and exit code run on the old path, and
      the worst case is a wrong headline word over a tally line that already
      carries the counts, which a test reds on.
      **Remains (not built):** the other scanners adopt `report.verdict` and
      `accepted_head`, one at a time, each its own small change. Recommended order,
      by how many suppressions each carries in practice and how many children run
      it: `secretscan` (same marker-and-glob shape, the credential gate, so the
      most to hide), `pathscan`, `datescan`, `linkscan`, `spellscan`, `sizescan`,
      `licenscan`, then the rest that print a `suppressed:` line (`conflictscan`,
      `wrapscan`, `indexscan`, `pointerscan`, `publishscan`, `reviewscan`,
      `stampscan`, `blockscan`). Also owed: leakscan's `--messages` JSON still has
      only `clean` (it excuses nothing: markers do not apply to commit messages, so
      it can only be clean or findings); and `GUARDS.md` § *Fail noisy, then
      subtract* should state the three-state verdict once a second scanner has
      adopted it, so the doctrine describes what two guards do, not one. Item stays
      `[~]` until the siblings are done.
      *Claim released 2026-11-27 at the close of session 9c5fa72c (`atelier-fa`): the
      leakscan slice is landed (`365d1782`); the other scanners' adoption, in the order
      recorded above, is open for any session.*

      **Thirteen siblings adopted it (2026-12-14-1150 UTC, worker `qr-4817-verdicts`).**
      In the item's order: `secretscan`, `pathscan`, `datescan`, `linkscan`,
      `spellscan`, `sizescan`, `licenscan`, then `conflictscan`, `wrapscan`,
      `indexscan`, `publishscan`, `stampscan`, `blockscan`. Each prints
      `✓ <scanner> all accepted — nothing live; excused, not absent: …` when
      nothing is live and the repo wrote something down to excuse, and its
      `--json` gains `verdict` and `accepted` beside the old keys (`publishscan`,
      which never had `clean`, gets only those two). Shared lines live once in
      `tools/report.py` (`pass_head`, `verdict_fields`, `marker_glob_parts`,
      `accepted_detail`); one mixin, `tools/test_support_verdict.py`, pins the
      same four cases per scanner (clean, all accepted, a live finding, a live
      finding beside excused ones, which wins). `tools/README.md` § *Three
      verdicts, two exit codes* now lists what each scanner counts, and
      `GUARDS.md` § *Fail noisy, then subtract* states the honest final verdict.
      **What counts as accepted, decided from leakscan's rule (only what the repo
      wrote down to excuse):** allow-markers and ignore-file globs everywhere;
      `sizescan:allow` headers on archive stores; indexscan's own `exclude=` and
      `before=` (header hatches, each subtracts entries `match=` took; a call a
      reviewer may overturn); publishscan's glob-exempted paths (no line marker
      exists, on purpose); stampscan and blockscan comparisons an allow-marker
      skipped. **Not accepted, by the same rule:** a scanner's built-in
      exclusions (pathscan's record files, secretscan's public-key fingerprint,
      public-key-line and published-URL carve-outs, spellscan's allowlist,
      sizescan's store-directory roadmaps), rules switched off, inert and
      no-scope markers, and coverage gaps (pruned or truncated files).
      Under `--warn`, and in sizescan without `--check`, a live finding is
      `blocked` in the verdict while the exit stays 0: the verdict says whether
      something is live, the exit whether it stops you.
      **Consumers checked:** `floor.py` reads only the advisory-count line
      (`advisory_count_rx`); `floorfleet.py`, `pins.py`, the instruments, `.githooks`,
      `.github/workflows` and the skills match no headline word (`skills/repo/scan.md`
      told the reader to report "clean or findings", now it names the third state);
      tests that pinned `clean` over an excusing run were two (secretscan's
      suppression render, test_report's datescan line), both updated. Records that
      quote old `clean` lines are history and stay.
      **Measured:** over this repo and 31 local repositories (32 trees, 13 scanners,
      416 runs each side, human and `--json`), exit codes and `clean` are identical
      before and after in all of them; 55 runs moved from a `clean` headline to
      `all accepted` (secretscan 20, linkscan 6, datescan 4, wrapscan 4, spellscan 4,
      licenscan 3, conflictscan 3, indexscan 3, pathscan 3, stampscan 3, publishscan 2),
      and nothing else moved. Counts only; no repo is named. This repo's own run
      reads `all accepted` for secretscan (21 markers), conflictscan, indexscan,
      licenscan, linkscan and stampscan.
      **Noticed, not changed:** `licenscan` walks the tree twice and counts a
      glob-skipped file once per walk, so `file(s) by .licenscanignore` reads about
      double (the verdict does not depend on the number); `blockscan` exits 2 in the
      30 local trees that have no map, as it always has. `secretscan`'s `clean`
      key is false when only advisory findings exist, so `clean: false` with
      `verdict: "accepted"` or `"clean"` is possible there; `verdict` is about what
      blocks and what was excused, advisories keep their own line.
      **Last two adopted (2026-12-14, same worker).** `pointerscan` (the excuse is a
      `pointerscan:allow` marker, one count per exempted item or file, a bar finding's
      `pointerscan:allow:grammar:` included) and `reviewscan` (a `reviewscan:allow` marker that
      exempted a record). Neither ever had a `clean` key, so each gains `verdict` and `accepted`
      only. pointerscan is advisory, so a finding exits 0 and is `blocked` in the verdict; so is
      `--block` with the bar gate unrun (exit 2, "not a pass"), which printed a clean headline
      before and still does, with the stderr note. **reviewscan "not in scope" (zero decision
      records matched):** the human line is unchanged, neither `clean` nor `accepted`. The
      verdict there is `clean`: its three values say what blocks and what was excused, not what
      was read, and a fourth value would break the documented contract every other scanner and
      consumer reads; the scope is carried where it already was (`checked: []`, the coverage
      count and the "not in scope" line).
      I did not add `coverage.in_scope`: it would flip `scanned_nothing` for that run, a change to
      an existing key. A reviewer may prefer it. **Gap, not changed:** a brief's
      `reviewscan:allow:deferral:` marker is not in reviewscan's own suppressed tally, so a run
      excused only by one still reads `clean`; counting it would change the tally line. Probe over
      this repo and 31 local repositories (64 runs each side, human and `--json`): exit codes
      identical in all, no run moved headline (none excuses anything today), pointerscan reads
      `blocked` in the verdict on 7 trees (advisory findings, exit 0), reviewscan `clean` on all 32
      (21 of them "not in scope" in words). Tests: `PointerscanVerdict`, `ReviewscanVerdict`.
      **Nothing is left of the scanner list** except the other worker's (`leakscan`'s `--messages`
      JSON, `pdlistscan`, `allowmarker`, `attribscan`). The state mark is the coordinator's.
      ✅ **Closed 2026-12-14 (queue run 4817868d).** Every scanner on the list prints the third verdict.
      review: not warranted — it changes a headline word and two new `--json` fields, no exit code and no
      finding (identical in every before-and-after run); a miscounted excuse misleads a reader and is put
      right by one edit.
